"""
ETERNAL native Windows tools with a strict local boundary.
This replaces dependence on an external computer-control agent for core operations.
"""
from __future__ import annotations

import os
import json
import hashlib
from datetime import datetime, timezone
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

try:
    import psutil
except Exception:
    psutil = None

APP_ROOT = Path(__file__).resolve().parent
ALLOWED_ROOTS = [APP_ROOT.resolve()]
MAX_READ_BYTES = 1_000_000
MAX_WRITE_BYTES = 1_000_000

class PermissionDenied(RuntimeError):
    pass

def _safe_path(path: str | Path) -> Path:
    target = Path(path)
    if not target.is_absolute():
        target = APP_ROOT / target
    target = target.resolve()
    if not any(target == root or root in target.parents for root in ALLOWED_ROOTS):
        raise PermissionDenied("File access is restricted to the ETERNAL project directory.")
    return target

def system_snapshot() -> dict[str, Any]:
    result = {
        "platform": platform.platform(),
        "python": sys.version.split()[0],
        "hostname": platform.node(),
        "processor": platform.processor(),
        "cpu_percent": None,
        "logical_cores": os.cpu_count(),
        "memory_total_gb": None,
        "memory_available_gb": None,
        "disk_free_gb": round(shutil.disk_usage(APP_ROOT).free / (1024**3), 2),
        "disk_total_gb": round(shutil.disk_usage(APP_ROOT).total / (1024**3), 2),
        "processes_sample": []
    }
    if psutil:
        result["cpu_percent"] = psutil.cpu_percent(interval=0.2)
        vm = psutil.virtual_memory()
        result["memory_total_gb"] = round(vm.total / (1024**3), 2)
        result["memory_available_gb"] = round(vm.available / (1024**3), 2)
        procs = []
        for proc in psutil.process_iter(["pid", "name", "memory_info"]):
            try:
                info = proc.info
                mem = info.get("memory_info")
                procs.append({
                    "pid": info.get("pid"),
                    "name": info.get("name"),
                    "rss_mb": round(mem.rss / (1024**2), 1) if mem else None
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        result["processes_sample"] = sorted(procs, key=lambda x: x["rss_mb"] or 0, reverse=True)[:20]
    return result

def list_project_files(relative: str = ".", limit: int = 500) -> list[dict[str, Any]]:
    root = _safe_path(relative)
    if not root.exists():
        return []
    output = []
    for path in sorted(root.rglob("*")):
        if any(part in {".git", "__pycache__", "node_modules", ".venv"} for part in path.parts):
            continue
        if len(output) >= min(max(1, int(limit)), 500):
            break
        try:
            output.append({
                "path": str(path.relative_to(APP_ROOT)),
                "type": "directory" if path.is_dir() else "file",
                "size": path.stat().st_size if path.is_file() else None
            })
        except OSError:
            continue
    return output

def read_project_file(relative: str) -> str:
    path = _safe_path(relative)
    if not path.is_file():
        raise FileNotFoundError(str(path))
    if path.stat().st_size > MAX_READ_BYTES:
        raise PermissionDenied("File exceeds the 1 MB read limit.")
    return path.read_text(encoding="utf-8", errors="replace")

def write_project_file(relative: str, content: str, overwrite: bool = False) -> str:
    path = _safe_path(relative)
    if len(content.encode("utf-8")) > MAX_WRITE_BYTES:
        raise PermissionDenied("File exceeds the 1 MB write limit.")
    if path.exists() and not overwrite:
        raise FileExistsError("File already exists. Explicit overwrite permission is required.")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and overwrite:
        import datetime
        backup = path.with_name(path.name + ".backup-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
        shutil.copy2(path, backup)
    temp = path.with_suffix(path.suffix + ".eternal-tmp")
    temp.write_text(content, encoding="utf-8")
    os.replace(temp, path)
    return str(path)

def run_project_tests(timeout_seconds: int = 120) -> dict[str, Any]:
    """Run only the project's fixed, non-destructive compile and unit-test commands."""
    python = sys.executable
    commands = [
        [python, "-m", "compileall", "-q", "eternal.py", "cognitive_kernel.py",
         "curriculum.py", "mastery_engine.py", "research_reader.py", "research_catalog.py",
         "native_tools.py", "browser_manager.py", "tests"],
        [python, "-m", "unittest", "discover", "-s", "tests", "-v"]
    ]
    results = []
    for command in commands:
        completed = subprocess.run(
            command, cwd=APP_ROOT, capture_output=True, text=True,
            timeout=max(5, min(timeout_seconds, 180)), shell=False
        )
        results.append({
            "command": command,
            "exit_code": completed.returncode,
            "stdout": completed.stdout[-12000:],
            "stderr": completed.stderr[-12000:]
        })
        if completed.returncode != 0:
            break
    report = {
        "kind": "eternal_project_test_run",
        "executed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "project_root": str(APP_ROOT),
        "python": sys.version,
        "overall_pass": all(x["exit_code"] == 0 for x in results),
        "results": results
    }
    evidence_dir = APP_ROOT / "data" / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    evidence_path = evidence_dir / f"project-test-run-{stamp}.json"
    encoded = json.dumps(report, ensure_ascii=False, indent=2).encode("utf-8")
    temp = evidence_path.with_suffix(".tmp")
    temp.write_bytes(encoded)
    os.replace(temp, evidence_path)
    digest = hashlib.sha256(encoded).hexdigest()
    return {
        "ok": report["overall_pass"],
        "results": results,
        "evidence_file": str(evidence_path.relative_to(APP_ROOT)).replace("\\\\", "/"),
        "evidence_sha256": digest,
        "evidence_size_bytes": len(encoded)
    }