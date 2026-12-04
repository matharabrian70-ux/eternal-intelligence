#!/usr/bin/env python3
"""
Project ETERNAL local controller.
Standard-library-only MVP: local chat workspace, evidence ledger, research queue,
skill registry, experiment log, scheduled RSS discovery, and OneDrive archive export.

Important: this process does not contain GPT-6 weights and does not make OpenAI API
calls. It prepares structured prompts for the signed-in ChatGPT website; the user
copies prompts to ChatGPT and pastes responses back. A future browser bridge requires
a supported, explicitly connected browser session.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import os
import re
import sqlite3
import threading
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from cognitive_kernel import COGNITIVE_CHARTER

APP_ROOT = Path(__file__).resolve().parent
WEB_ROOT = APP_ROOT / "web"
DATA_DIR = APP_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)
CONFIG_PATH = APP_ROOT / "config.json"
DEFAULT_CONFIG = {
    "host": "127.0.0.1",
    "port": 8765,
    "worker_interval_minutes": 60,
    "max_feed_items_per_topic": 6,
    "max_feed_bytes": 1500000,
    "archive_dir": r"C:\Users\USER\OneDrive\ETERNAL_MEMORY",
    "archive_interval_hours": 6,
    "start_worker": True
}
if CONFIG_PATH.exists():
    try:
        CONFIG = {**DEFAULT_CONFIG, **json.loads(CONFIG_PATH.read_text(encoding="utf-8"))}
    except Exception:
        CONFIG = DEFAULT_CONFIG.copy()
else:
    CONFIG = DEFAULT_CONFIG.copy()

DB_PATH = DATA_DIR / "eternal.db"
P71_RULES = [
    "Puzzle #71 remains UNSOLVED. Never claim recovery without exact validation.",
    "Preserve separate hypotheses and branches; do not collapse distinct generator families.",
    "A candidate must pass independent full replay against all 81 solved scalar observations.",
    "It must also satisfy all 96 public-key-only point observations and the relevant target checks.",
    "Creator-linked evidence is the permitted evidence boundary for the current P71 research plan.",
    "Record negative results, rejected models, solver failures, resource limits and reproducibility data."
]
DEFAULT_TOPICS = [
    ("P71 cryptographic recovery", "Highest", "Creator-linked evidence, wallet-generation hypotheses, deterministic derivation, PRNG structure, elliptic-curve constraints, and rigorous full replay."),
    ("Cryptography and mathematical methods", "High", "New mathematical techniques, algebraic reasoning, SAT/SMT advances, cryptanalysis methodology, and reproducible computational proofs."),
    ("AI reasoning and research methodology", "High", "Planning, hypothesis generation, adversarial review, scientific reasoning, metacognition, and evaluating novelty."),
    ("Human psychology and decision-making", "Medium", "Cognitive science, learning, motivation, judgment, social psychology, and decision-making from reputable research."),
    ("Revenue skills and software markets", "High", "Verifiable demand for software, automation, websites, data work, AI implementation, and small-business services.")
]

def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=20)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn

def init_db() -> None:
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS events(
          id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL,
          category TEXT NOT NULL, title TEXT NOT NULL, detail TEXT NOT NULL DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS topics(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE NOT NULL,
          priority TEXT NOT NULL, description TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1,
          created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS sources(
          id INTEGER PRIMARY KEY AUTOINCREMENT, topic_id INTEGER, title TEXT NOT NULL,
          url TEXT NOT NULL UNIQUE, publisher TEXT NOT NULL DEFAULT '',
          published_at TEXT NOT NULL DEFAULT '', excerpt TEXT NOT NULL DEFAULT '',
          discovered_at TEXT NOT NULL, review_status TEXT NOT NULL DEFAULT 'discovered',
          sha256 TEXT NOT NULL DEFAULT '',
          FOREIGN KEY(topic_id) REFERENCES topics(id)
        );
        CREATE TABLE IF NOT EXISTS prompts(
          id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL,
          kind TEXT NOT NULL, title TEXT NOT NULL, prompt TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'ready', related_ids TEXT NOT NULL DEFAULT '[]'
        );
        CREATE TABLE IF NOT EXISTS chats(
          id TEXT PRIMARY KEY, title TEXT NOT NULL, created_at TEXT NOT NULL,
          updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS messages(
          id INTEGER PRIMARY KEY AUTOINCREMENT, chat_id TEXT NOT NULL,
          role TEXT NOT NULL, content TEXT NOT NULL, created_at TEXT NOT NULL,
          FOREIGN KEY(chat_id) REFERENCES chats(id)
        );
        CREATE TABLE IF NOT EXISTS knowledge(
          id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
          content TEXT NOT NULL, source_refs TEXT NOT NULL DEFAULT '[]',
          verification_status TEXT NOT NULL DEFAULT 'proposed',
          verification_notes TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS skills(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE,
          domain TEXT NOT NULL, description TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'learning', test_evidence TEXT NOT NULL DEFAULT '',
          created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS experiments(
          id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
          hypothesis TEXT NOT NULL, method TEXT NOT NULL, result TEXT NOT NULL DEFAULT '',
          outcome TEXT NOT NULL DEFAULT 'planned', evidence TEXT NOT NULL DEFAULT '',
          created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS tasks(
          id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
          detail TEXT NOT NULL DEFAULT '', priority TEXT NOT NULL DEFAULT 'Medium',
          status TEXT NOT NULL DEFAULT 'queued', created_at TEXT NOT NULL,
          updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS state(
          key TEXT PRIMARY KEY, value TEXT NOT NULL
        );
        """)
        for name, priority, description in DEFAULT_TOPICS:
            db.execute("INSERT OR IGNORE INTO topics(name,priority,description,created_at) VALUES(?,?,?,?)",
                       (name, priority, description, now_iso()))
        if not db.execute("SELECT 1 FROM state WHERE key='initialised'").fetchone():
            db.execute("INSERT INTO state(key,value) VALUES('initialised',?)", (now_iso(),))
            db.execute("INSERT INTO state(key,value) VALUES('p71_status','UNSOLVED')")
            db.execute("INSERT INTO state(key,value) VALUES('p71_scalar_observations','81')")
            db.execute("INSERT INTO state(key,value) VALUES('p71_public_key_observations','96')")
            db.execute("INSERT INTO state(key,value) VALUES('last_worker_cycle','never')")
            db.execute("INSERT INTO events(created_at,category,title,detail) VALUES(?,?,?,?)",
                       (now_iso(), "system", "Project ETERNAL initialized",
                        "Local-first controller created. No GPT-6 model weights or API key are installed."))

def event(category: str, title: str, detail: str = "") -> None:
    with connect() as db:
        db.execute("INSERT INTO events(created_at,category,title,detail) VALUES(?,?,?,?)",
                   (now_iso(), category, title, detail[:4000]))

def json_text(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)

def rows(sql: str, args: tuple = ()) -> list[dict]:
    with connect() as db:
        return [dict(r) for r in db.execute(sql, args).fetchall()]

def get_state(key: str, default: str = "") -> str:
    with connect() as db:
        row = db.execute("SELECT value FROM state WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default

def set_state(key: str, value: str) -> None:
    with connect() as db:
        db.execute("INSERT INTO state(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                   (key, value))

def compact_html(value: str, limit: int = 1200) -> str:
    value = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", value or "")
    value = re.sub(r"(?s)<[^>]+>", " ", value)
    value = html.unescape(value)
    value = re.sub(r"\s+", " ", value).strip()
    return value[:limit]

def feed_url(topic: str) -> str:
    query = urllib.parse.quote(topic + " research")
    return f"https://news.google.com/rss/search?q={query}&hl=en-US&gl=US&ceid=US:en"

def fetch_feed(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "ProjectETERNAL/0.1 (+local research tool)"})
    with urllib.request.urlopen(req, timeout=12) as response:
        data = response.read(int(CONFIG["max_feed_bytes"]) + 1)
    if len(data) > int(CONFIG["max_feed_bytes"]):
        raise ValueError("Feed exceeded configured size limit")
    return data

def scan_topic(topic: dict) -> int:
    url = feed_url(topic["name"])
    try:
        root = ET.fromstring(fetch_feed(url))
    except Exception as exc:
        event("research", "Feed scan failed", f"{topic['name']}: {type(exc).__name__}: {exc}")
        return 0
    found = 0
    for item in root.findall(".//item")[:int(CONFIG["max_feed_items_per_topic"])]:
        title = compact_html(item.findtext("title") or "", 500)
        link = (item.findtext("link") or "").strip()
        published = (item.findtext("pubDate") or "").strip()
        desc = compact_html(item.findtext("description") or "", 1200)
        source_node = item.find("source")
        publisher = compact_html(source_node.text if source_node is not None else "", 200)
        if not title or not link or not link.startswith("https://"):
            continue
        digest = hashlib.sha256((title + link + desc).encode("utf-8")).hexdigest()
        try:
            with connect() as db:
                cur = db.execute("""INSERT OR IGNORE INTO sources
                  (topic_id,title,url,publisher,published_at,excerpt,discovered_at,sha256)
                  VALUES(?,?,?,?,?,?,?,?)""",
                  (topic["id"], title, link, publisher, published, desc, now_iso(), digest))
                found += cur.rowcount
        except sqlite3.Error as exc:
            event("research", "Source insert failed", str(exc))
    return found

def research_prompt(topic: dict, sources: list[dict]) -> str:
    refs = "\n".join(
        f"- {s['title']} | {s['publisher']} | {s['published_at']} | {s['url']}\n  Feed excerpt: {s['excerpt']}"
        for s in sources
    )
    p71 = ""
    if "P71" in topic["name"]:
        p71 = "\nP71 HARD RULES:\n" + "\n".join(f"- {x}" for x in P71_RULES)
    return f"""You are GPT-6 acting as the senior research analyst for Project ETERNAL.
Research topic: {topic['name']}
Research objective: {topic['description']}

{COGNITIVE_CHARTER}

Treat the links below as discovery leads, not automatically reliable facts. Open sources where possible; prefer primary papers, original datasets, official specifications, and creator-authored evidence. Compare publication dates with event dates. Cite every factual claim with a source. Distinguish established facts, plausible hypotheses, speculation, and unknowns.

Deliver:
1. A concise evidence map with source quality and dates.
2. The strongest new ideas and why they differ from familiar approaches.
3. At least three independent attack angles, including cross-domain analogies.
4. Counterarguments and failure modes for each promising idea.
5. Experiments that could falsify the ideas, with exact inputs and expected outputs.
6. What should be stored as durable knowledge versus kept as an unverified hypothesis.
7. The next highest-value research action.

Do not claim novelty merely because a search did not find something. Do not invent sources or results.
{p71}

Discovery leads:
{refs}
"""

def run_research_cycle() -> dict:
    topics = rows("SELECT * FROM topics WHERE active=1 ORDER BY CASE priority WHEN 'Highest' THEN 0 WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,id")
    added = 0
    prompts_created = 0
    for topic in topics:
        added += scan_topic(topic)
        pending = rows("SELECT * FROM sources WHERE topic_id=? AND review_status='discovered' ORDER BY discovered_at DESC LIMIT 6", (topic["id"],))
        if pending:
            prompt = research_prompt(topic, pending)
            with connect() as db:
                db.execute("INSERT INTO prompts(created_at,kind,title,prompt,related_ids) VALUES(?,?,?,?,?)",
                           (now_iso(), "research", "Research: " + topic["name"], prompt,
                            json_text([s["id"] for s in pending])))
                db.execute("UPDATE sources SET review_status='queued_for_analysis' WHERE id IN (" +
                           ",".join("?" for _ in pending) + ")", tuple(s["id"] for s in pending))
            prompts_created += 1
    set_state("last_worker_cycle", now_iso())
    event("research", "Discovery cycle completed",
          f"Topics scanned: {len(topics)}; new source leads: {added}; GPT-6 prompts queued: {prompts_created}. No model/API call was made.")
    return {"topics_scanned": len(topics), "new_sources": added, "prompts_created": prompts_created}

def snapshot_archive() -> str:
    archive_dir = Path(str(CONFIG.get("archive_dir", "")))
    archive_dir.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    target = archive_dir / f"ETERNAL_MEMORY_{stamp}.zip"
    tables = ["events", "topics", "sources", "prompts", "chats", "messages",
              "knowledge", "skills", "experiments", "tasks", "state"]
    with connect() as db:
        snapshot = {table: [dict(r) for r in db.execute(f"SELECT * FROM {table}").fetchall()] for table in tables}
    snapshot["exported_at_utc"] = now_iso()
    snapshot["notice"] = "Evidence and memory archive. Not a model-weight checkpoint."
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("memory_snapshot.json", json.dumps(snapshot, ensure_ascii=False, indent=2))
        zf.writestr("README.txt",
          "Project ETERNAL memory snapshot. The live SQLite database remains local.\n"
          "This archive stores research records, prompts, skills, experiments and audit events.\n"
          "It does not contain GPT-6 weights or create consciousness.\n")
    event("memory", "Memory snapshot exported", str(target))
    return str(target)

def worker_loop() -> None:
    interval = max(15, int(CONFIG.get("worker_interval_minutes", 60))) * 60
    last_archive = 0.0
    while True:
        try:
            if CONFIG.get("start_worker", True):
                run_research_cycle()
            archive_hours = max(1, int(CONFIG.get("archive_interval_hours", 6)))
            if time.time() - last_archive >= archive_hours * 3600:
                snapshot_archive()
                last_archive = time.time()
        except Exception as exc:
            event("system", "Background worker error", f"{type(exc).__name__}: {exc}")
        time.sleep(interval)

def make_gpt_prompt(user_text: str, context: dict) -> str:
    recent = context.get("recent_memory", "")
    p71 = ""
    if re.search(r"puzzle\s*#?\s*71|bitcoin puzzle 71|p71", user_text, re.I):
        p71 = "\nPUZZLE #71 CONTEXT AND VALIDATION BOUNDARY:\n" + "\n".join(f"- {x}" for x in P71_RULES)
        p71 += "\nKnown observation counts in the current project record: 81 solved scalar observations and 96 public-key-only observations. Treat these counts as supplied project context, not proof of a recovery."
    return f"""You are GPT-6 serving as the reasoning engine for Project ETERNAL.
Act as an original, persistent, evidence-driven research partner. Do not simply produce a list of generic ideas.

{COGNITIVE_CHARTER}

USER OBJECTIVE:
{user_text}

OPERATING METHOD:
- First restate the problem precisely and identify what success would look like.
- Build a plan that attacks it from at least five genuinely different angles.
- Separate facts, assumptions, hypotheses, unknowns and constraints.
- Brainstorm unconventional cross-domain ideas; explain the mechanism rather than using novelty language.
- Search for counterexamples and actively try to disprove promising hypotheses.
- Rank leads by evidence strength, expected information gain, cost, testability and relevance.
- Prefer the next experiment that most sharply distinguishes competing explanations.
- Specify tools, inputs, commands or calculations needed, without claiming to have executed them.
- Record failed approaches and explain what they rule out.
- Finish with a durable knowledge note, an experiment proposal and the next action.
- Never imply subjective consciousness, unverified capability or results you did not actually obtain.

PERSISTENT PROJECT MEMORY:
{recent or "No relevant local memory has been indexed yet."}
{p71}

Return clear sections: Problem Model; Evidence; Multi-Angle Plan; Novel Hypotheses; Adversarial Checks; Experiments; Knowledge to Retain; Next Action.
"""

def read_json(handler: BaseHTTPRequestHandler) -> dict:
    length = int(handler.headers.get("Content-Length", "0"))
    if length > 2_000_000:
        raise ValueError("Request body too large")
    raw = handler.rfile.read(length) if length else b"{}"
    data = json.loads(raw.decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("JSON body must be an object")
    return data

def send_json(handler: BaseHTTPRequestHandler, payload: Any, status: int = 200) -> None:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.send_header("Cache-Control", "no-store")
    handler.end_headers()
    handler.wfile.write(body)

def relevant_memory(query: str) -> str:
    terms = [t for t in re.findall(r"[A-Za-z0-9#-]{4,}", query.lower()) if t not in
             {"that", "this", "with", "from", "what", "when", "where", "which", "about"}][:8]
    if not terms:
        return ""
    notes = rows("SELECT title,content,verification_status FROM knowledge ORDER BY id DESC LIMIT 30")
    hits = []
    for note in notes:
        blob = (note["title"] + " " + note["content"]).lower()
        score = sum(term in blob for term in terms)
        if score:
            hits.append((score, note))
    hits.sort(key=lambda x: x[0], reverse=True)
    return "\n".join(
        f"- [{n['verification_status']}] {n['title']}: {n['content'][:1200]}"
        for _, n in hits[:5]
    )

class Handler(BaseHTTPRequestHandler):
    server_version = "ETERNAL/0.1"
    def log_message(self, fmt, *args):
        # Keep local console output quiet; the event ledger records application events.
        pass

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path == "/api/health":
            return send_json(self, {"ok": True, "name": "Project ETERNAL", "version": "0.1.0", "mode": "local-first"})
        if path == "/api/status":
            data = {
                "name": "Project ETERNAL",
                "version": "0.1.0",
                "mode": "local-first",
                "model_bridge": "manual ChatGPT website bridge; no OpenAI API calls",
                "last_worker_cycle": get_state("last_worker_cycle", "never"),
                "p71_status": get_state("p71_status", "UNSOLVED"),
                "p71_scalar_observations": int(get_state("p71_scalar_observations", "81")),
                "p71_public_key_observations": int(get_state("p71_public_key_observations", "96")),
                "counts": {
                    "sources": rows("SELECT COUNT(*) AS n FROM sources")[0]["n"],
                    "knowledge": rows("SELECT COUNT(*) AS n FROM knowledge")[0]["n"],
                    "verified_knowledge": rows("SELECT COUNT(*) AS n FROM knowledge WHERE verification_status='verified'")[0]["n"],
                    "skills": rows("SELECT COUNT(*) AS n FROM skills")[0]["n"],
                    "verified_skills": rows("SELECT COUNT(*) AS n FROM skills WHERE status='verified'")[0]["n"],
                    "experiments": rows("SELECT COUNT(*) AS n FROM experiments")[0]["n"],
                    "open_tasks": rows("SELECT COUNT(*) AS n FROM tasks WHERE status NOT IN ('done','rejected')")[0]["n"],
                    "pending_prompts": rows("SELECT COUNT(*) AS n FROM prompts WHERE status='ready'")[0]["n"]
                },
                "recent_events": rows("SELECT * FROM events ORDER BY id DESC LIMIT 12")
            }
            return send_json(self, data)
        if path == "/api/data":
            return send_json(self, {
                "topics": rows("SELECT * FROM topics ORDER BY id"),
                "sources": rows("SELECT * FROM sources ORDER BY id DESC LIMIT 100"),
                "prompts": rows("SELECT id,created_at,kind,title,status,related_ids FROM prompts ORDER BY id DESC LIMIT 40"),
                "knowledge": rows("SELECT * FROM knowledge ORDER BY id DESC LIMIT 40"),
                "skills": rows("SELECT * FROM skills ORDER BY id DESC"),
                "experiments": rows("SELECT * FROM experiments ORDER BY id DESC LIMIT 40"),
                "tasks": rows("SELECT * FROM tasks ORDER BY id DESC LIMIT 60"),
                "chats": rows("SELECT * FROM chats ORDER BY updated_at DESC LIMIT 30")
            })
        if path.startswith("/api/prompts/"):
            try:
                prompt_id = int(path.rsplit("/", 1)[1])
                found = rows("SELECT * FROM prompts WHERE id=?", (prompt_id,))
                return send_json(self, found[0] if found else {"error": "Prompt not found"}, 200 if found else 404)
            except ValueError:
                return send_json(self, {"error": "Invalid prompt id"}, 400)
        if path.startswith("/api/chats/"):
            chat_id = path.rsplit("/", 1)[1]
            return send_json(self, {"messages": rows("SELECT * FROM messages WHERE chat_id=? ORDER BY id", (chat_id,))})
        if path == "/" or path == "/index.html":
            file_path = WEB_ROOT / "index.html"
        else:
            relative = urllib.parse.unquote(path.lstrip("/"))
            file_path = (WEB_ROOT / relative).resolve()
            if WEB_ROOT.resolve() not in file_path.parents and file_path != WEB_ROOT.resolve():
                return send_json(self, {"error": "Forbidden"}, 403)
        if not file_path.exists() or not file_path.is_file():
            return send_json(self, {"error": "Not found"}, 404)
        mime = "text/html; charset=utf-8" if file_path.suffix == ".html" else "text/plain; charset=utf-8"
        body = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        path = urllib.parse.urlparse(self.path).path
        try:
            data = read_json(self)
            if path == "/api/chat":
                text = str(data.get("message", "")).strip()
                if not text:
                    return send_json(self, {"error": "Message is required"}, 400)
                chat_id = str(data.get("chat_id") or hashlib.sha256((text + now_iso()).encode()).hexdigest()[:16])
                title = text[:72] + ("…" if len(text) > 72 else "")
                with connect() as db:
                    db.execute("INSERT OR IGNORE INTO chats(id,title,created_at,updated_at) VALUES(?,?,?,?)",
                               (chat_id, title, now_iso(), now_iso()))
                    db.execute("UPDATE chats SET updated_at=? WHERE id=?", (now_iso(), chat_id))
                    db.execute("INSERT INTO messages(chat_id,role,content,created_at) VALUES(?,?,?,?)",
                               (chat_id, "user", text, now_iso()))
                prompt = make_gpt_prompt(text, {"recent_memory": relevant_memory(text)})
                with connect() as db:
                    cur = db.execute("INSERT INTO prompts(created_at,kind,title,prompt) VALUES(?,?,?,?)",
                                     (now_iso(), "chat", "Chat prompt: " + title, prompt))
                    prompt_id = cur.lastrowid
                event("chat", "Prompt prepared for GPT-6", f"Chat {chat_id}; prompt {prompt_id}. No API call was made.")
                return send_json(self, {"chat_id": chat_id, "prompt_id": prompt_id, "prompt": prompt,
                                        "bridge": "copy prompt to ChatGPT, then paste its reply back here"})
            if path == "/api/import-response":
                chat_id = str(data.get("chat_id", "")).strip()
                response = str(data.get("response", "")).strip()
                if not chat_id or not response:
                    return send_json(self, {"error": "chat_id and response are required"}, 400)
                with connect() as db:
                    db.execute("INSERT INTO messages(chat_id,role,content,created_at) VALUES(?,?,?,?)",
                               (chat_id, "assistant", response, now_iso()))
                    db.execute("UPDATE chats SET updated_at=? WHERE id=?", (now_iso(), chat_id))
                event("chat", "GPT-6 response imported", f"Chat {chat_id}; {len(response)} characters.")
                return send_json(self, {"ok": True})
            if path == "/api/knowledge":
                title = str(data.get("title", "")).strip()
                content = str(data.get("content", "")).strip()
                refs = data.get("source_refs", [])
                notes = str(data.get("verification_notes", "")).strip()
                status = str(data.get("verification_status", "proposed"))
                if status not in ("proposed", "tested", "verified", "rejected"):
                    status = "proposed"
                if status == "verified" and (not refs or not notes):
                    status = "tested"
                if not title or not content:
                    return send_json(self, {"error": "title and content are required"}, 400)
                with connect() as db:
                    cur = db.execute("INSERT INTO knowledge(title,content,source_refs,verification_status,verification_notes,created_at) VALUES(?,?,?,?,?,?)",
                                     (title, content, json_text(refs), status, notes, now_iso()))
                event("memory", "Knowledge note saved", f"{title} [{status}]")
                return send_json(self, {"ok": True, "id": cur.lastrowid, "verification_status": status})
            if path == "/api/skills":
                name = str(data.get("name", "")).strip()
                domain = str(data.get("domain", "General")).strip()
                desc = str(data.get("description", "")).strip()
                evidence = str(data.get("test_evidence", "")).strip()
                status = "verified" if bool(data.get("tests_passed")) and evidence else "learning"
                if not name:
                    return send_json(self, {"error": "Skill name is required"}, 400)
                with connect() as db:
                    db.execute("""INSERT INTO skills(name,domain,description,status,test_evidence,created_at,updated_at)
                      VALUES(?,?,?,?,?,?,?) ON CONFLICT(name) DO UPDATE SET domain=excluded.domain,
                      description=excluded.description,status=excluded.status,test_evidence=excluded.test_evidence,
                      updated_at=excluded.updated_at""",
                      (name, domain, desc, status, evidence, now_iso(), now_iso()))
                event("skills", "Skill registry updated", f"{name}: {status}")
                return send_json(self, {"ok": True, "status": status})
            if path == "/api/experiments":
                title = str(data.get("title", "")).strip()
                hypothesis = str(data.get("hypothesis", "")).strip()
                method = str(data.get("method", "")).strip()
                result = str(data.get("result", "")).strip()
                outcome = str(data.get("outcome", "planned"))
                evidence = str(data.get("evidence", "")).strip()
                if outcome not in ("planned", "running", "supported", "refuted", "inconclusive", "failed"):
                    outcome = "planned"
                if not title or not hypothesis or not method:
                    return send_json(self, {"error": "title, hypothesis and method are required"}, 400)
                with connect() as db:
                    cur = db.execute("INSERT INTO experiments(title,hypothesis,method,result,outcome,evidence,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?)",
                                     (title,hypothesis,method,result,outcome,evidence,now_iso(),now_iso()))
                event("experiments", "Experiment recorded", f"{title}: {outcome}")
                return send_json(self, {"ok": True, "id": cur.lastrowid})
            if path == "/api/tasks":
                title = str(data.get("title", "")).strip()
                detail = str(data.get("detail", "")).strip()
                priority = str(data.get("priority", "Medium"))
                if not title:
                    return send_json(self, {"error": "Task title is required"}, 400)
                with connect() as db:
                    cur = db.execute("INSERT INTO tasks(title,detail,priority,created_at,updated_at) VALUES(?,?,?,?,?)",
                                     (title,detail,priority,now_iso(),now_iso()))
                event("tasks", "Research task queued", title)
                return send_json(self, {"ok": True, "id": cur.lastrowid})
            if path == "/api/topics":
                name = str(data.get("name", "")).strip()
                description = str(data.get("description", "")).strip()
                priority = str(data.get("priority", "Medium"))
                if not name or not description:
                    return send_json(self, {"error": "name and description are required"}, 400)
                with connect() as db:
                    db.execute("INSERT OR IGNORE INTO topics(name,priority,description,created_at) VALUES(?,?,?,?)",
                               (name,priority,description,now_iso()))
                event("research", "Learning topic registered", name)
                return send_json(self, {"ok": True})
            if path == "/api/tick":
                return send_json(self, {"ok": True, **run_research_cycle()})
            if path == "/api/export":
                target = snapshot_archive()
                return send_json(self, {"ok": True, "archive": target})
            if path == "/api/prompts/mark-used":
                prompt_id = int(data.get("id", 0))
                with connect() as db:
                    db.execute("UPDATE prompts SET status='sent_to_chatgpt' WHERE id=?", (prompt_id,))
                return send_json(self, {"ok": True})
            return send_json(self, {"error": "Unknown endpoint"}, 404)
        except Exception as exc:
            event("system", "API request failed", f"{path}: {type(exc).__name__}: {exc}")
            return send_json(self, {"error": str(exc)}, 500)

def main() -> None:
    init_db()
    host = str(CONFIG.get("host", "127.0.0.1"))
    if host not in ("127.0.0.1", "localhost"):
        raise SystemExit("Safety guard: Project ETERNAL only binds to localhost in this MVP.")
    port = int(CONFIG.get("port", 8765))
    if CONFIG.get("start_worker", True):
        threading.Thread(target=worker_loop, name="eternal-research-worker", daemon=True).start()
    server = ThreadingHTTPServer((host, port), Handler)
    event("system", "Local dashboard started", f"http://{host}:{port}")
    print(f"Project ETERNAL is running at http://{host}:{port}")
    print("Localhost only. Press Ctrl+C to stop.")
    try:
        server.serve_forever(poll_interval=0.5)
    except KeyboardInterrupt:
        print("\nStopping Project ETERNAL...")
    finally:
        server.server_close()
        event("system", "Local dashboard stopped", "Clean shutdown.")

if __name__ == "__main__":
    main()