"""
ETERNAL mastery and task-readiness gates.

A task can be explored before mastery, but consequential execution is held until the
required competency, benchmark evidence, permissions and risk review are satisfied.
No universal "best" score is used: proficiency is tied to defined benchmarks and scope.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
from typing import Iterable

LEVELS = {
    "not_started": 0,
    "researching": 1,
    "practicing": 2,
    "competent": 3,
    "advanced": 4,
    "expert_verified": 5,
}
LEVEL_LABELS = {
    0: "Not started", 1: "Researching", 2: "Practicing",
    3: "Competent", 4: "Advanced", 5: "Expert verified"
}

def validate_local_evidence(
    references: Iterable[str],
    project_root: str | Path,
    skill_name: str = "",
    benchmark_name: str = "",
    max_file_bytes: int = 20 * 1024 * 1024,
) -> tuple[list[dict], list[str]]:
    """
    Validate benchmark artifacts as real JSON files inside the ETERNAL project.

    A path or URL alone is not evidence. Each accepted file must contain an explicit
    passing result from a known test artifact schema. Files are hashed for integrity.
    """
    root = Path(project_root).resolve()
    accepted = []
    rejected = []
    for raw in references:
        ref = str(raw).strip()
        if not ref.startswith("file:"):
            rejected.append(f"{ref}: not a local test-artifact reference (use file:relative/path).")
            continue
        relative = ref[5:].strip().replace("\\\\", "/")
        try:
            path = (root / relative).resolve()
            if path != root and root not in path.parents:
                raise ValueError("path escapes the ETERNAL project root")
            if not path.is_file():
                raise FileNotFoundError("evidence file does not exist")
            if path.suffix.lower() != ".json":
                raise ValueError("benchmark evidence must be a JSON result artifact")
            size = path.stat().st_size
            if size <= 0 or size > max_file_bytes:
                raise ValueError(f"evidence size is outside the permitted range: {size}")
            raw_bytes = path.read_bytes()
            payload = json.loads(raw_bytes.decode("utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("JSON artifact must be an object")
            if payload.get("overall_pass") is not True and payload.get("passed") is not True:
                raise ValueError("artifact does not record an explicit passing overall_pass/passed flag")
            artifact_kind = payload.get("kind")
            recorded_skill = str(payload.get("skill", "")).strip()
            recorded_benchmark = str(payload.get("benchmark", "")).strip()
            if artifact_kind == "eternal_project_test_run":
                if skill_name.casefold() != "eternal project test suite":
                    raise ValueError("project-wide test runs can only evidence the narrowly scoped ETERNAL project test suite skill")
                if benchmark_name.casefold() != "eternal compileall + unittest suite":
                    raise ValueError("project test artifact requires the exact benchmark name 'ETERNAL compileall + unittest suite'")
            elif artifact_kind == "eternal_skill_benchmark":
                if not recorded_skill or not recorded_benchmark:
                    raise ValueError("skill benchmark artifact must declare both skill and benchmark")
                if not skill_name or recorded_skill.casefold() != skill_name.casefold():
                    raise ValueError("artifact skill does not exactly match the assessed skill")
                if not benchmark_name or recorded_benchmark.casefold() != benchmark_name.casefold():
                    raise ValueError("artifact benchmark name does not exactly match the assessment")
            else:
                raise ValueError("unrecognized benchmark evidence artifact kind")
            digest = hashlib.sha256(raw_bytes).hexdigest()
            accepted.append({
                "reference": "file:" + relative,
                "sha256": digest,
                "size_bytes": size,
                "verified_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "artifact_kind": payload.get("kind"),
                "artifact_timestamp": payload.get("executed_at") or payload.get("created_at") or ""
            })
        except Exception as exc:
            rejected.append(f"{ref}: {type(exc).__name__}: {exc}")
    # Remove repeated references and duplicate content; they do not count as independent tests.
    unique = []
    seen_hashes = set()
    for item in accepted:
        if item["sha256"] in seen_hashes:
            continue
        seen_hashes.add(item["sha256"])
        unique.append(item)
    return unique, rejected

def validate_independent_review(
    references: Iterable[str],
    project_root: str | Path,
    skill_name: str,
    benchmark_name: str,
    benchmark_hashes: Iterable[str],
) -> tuple[list[dict], list[str]]:
    """
    Validate a separate reviewer artifact tied to the exact benchmark evidence.
    Reviewer identity/attestation is recorded as supplied; ETERNAL cannot cryptographically
    prove a human or external model's identity, so the claim remains auditable, not absolute.
    """
    import getpass
    root = Path(project_root).resolve()
    current_user = getpass.getuser().casefold()
    allowed_hashes = {str(x) for x in benchmark_hashes}
    accepted = []
    rejected = []
    for raw in references:
        ref = str(raw).strip()
        if not ref.startswith("file:"):
            rejected.append(f"{ref}: independent review must be a local JSON artifact.")
            continue
        relative = ref[5:].strip().replace("\\\\", "/")
        try:
            path = (root / relative).resolve()
            if root not in path.parents:
                raise ValueError("review artifact path escapes the project root")
            if not path.is_file() or path.suffix.lower() != ".json":
                raise ValueError("review artifact must be an existing JSON file")
            raw_bytes = path.read_bytes()
            if not raw_bytes or len(raw_bytes) > 5 * 1024 * 1024:
                raise ValueError("review artifact size is outside the permitted range")
            payload = json.loads(raw_bytes.decode("utf-8"))
            if payload.get("kind") != "eternal_independent_review":
                raise ValueError("artifact kind must be eternal_independent_review")
            if str(payload.get("skill", "")).casefold() != skill_name.casefold():
                raise ValueError("review artifact skill does not match the assessed skill")
            if str(payload.get("benchmark", "")).casefold() != benchmark_name.casefold():
                raise ValueError("review artifact benchmark does not match")
            reviewer_id = str(payload.get("reviewer_id", "")).strip()
            reviewer_type = str(payload.get("reviewer_type", "")).strip().lower()
            reviewer_name = str(payload.get("reviewer_name", "")).strip()
            attestation = str(payload.get("attestation", "")).strip()
            notes = str(payload.get("review_notes", "")).strip()
            outcome = str(payload.get("outcome", "")).strip().lower()
            reviewed_hashes = {str(x) for x in payload.get("reviewed_artifact_hashes", [])}
            if not reviewer_id or reviewer_id.casefold() in {"self", "owner", current_user}:
                raise ValueError("reviewer must be identified separately from the local owner")
            if reviewer_type not in {"independent_human", "external_model"}:
                raise ValueError("reviewer_type must be independent_human or external_model")
            if not reviewer_name or len(attestation) < 20 or len(notes) < 80:
                raise ValueError("reviewer name, attestation and substantive review notes are required")
            if outcome not in {"approved", "pass"}:
                raise ValueError("independent review outcome must be approved/pass")
            if not reviewed_hashes or not (reviewed_hashes & allowed_hashes):
                raise ValueError("review must reference at least one exact benchmark artifact SHA-256")
            digest = hashlib.sha256(raw_bytes).hexdigest()
            accepted.append({
                "reference": "file:" + relative,
                "sha256": digest,
                "reviewer_id": reviewer_id,
                "reviewer_type": reviewer_type,
                "reviewer_name": reviewer_name,
                "outcome": outcome,
                "reviewed_at": str(payload.get("reviewed_at", "")),
                "verified_at": datetime.now(timezone.utc).isoformat(timespec="seconds")
            })
        except Exception as exc:
            rejected.append(f"{ref}: {type(exc).__name__}: {exc}")
    unique = []
    seen = set()
    for item in accepted:
        if item["sha256"] not in seen:
            seen.add(item["sha256"])
            unique.append(item)
    return unique, rejected

@dataclass
class Assessment:
    level: str
    benchmark_name: str
    test_passed: bool
    repeatable: bool
    independent_review: bool
    evidence_refs: list[str]
    scope: str
    limitations: str = ""
    assessed_at: str = ""

    def validate(self) -> tuple[str, list[str]]:
        if self.level not in LEVELS:
            return "researching", ["valid level"]
        if self.level in {"not_started", "researching"}:
            return self.level, []
        missing = []
        if not self.benchmark_name.strip():
            missing.append("named benchmark")
        if not self.scope.strip():
            missing.append("defined scope")
        if self.level in {"competent", "advanced", "expert_verified"}:
            if not self.test_passed:
                missing.append("passing test result")
            if not self.repeatable:
                missing.append("repeatable test procedure")
            if not self.evidence_refs:
                missing.append("retained evidence reference")
        if self.level in {"advanced", "expert_verified"} and not self.independent_review:
            missing.append("independent review")
        if self.level == "expert_verified" and not self.limitations.strip():
            missing.append("documented limitations and failure boundaries")
        if missing:
            return ("practicing" if self.test_passed else "researching"), missing
        return self.level, []

@dataclass
class GateDecision:
    allowed: bool
    decision: str
    required_level: str
    observed_level: str
    reasons: list[str]
    approvals_needed: list[str]
    scope: str

def task_gate(
    task: str,
    required_skills: Iterable[dict],
    risk: str = "low",
    domain: str = "general",
    external_effect: bool = False,
) -> GateDecision:
    """Fail closed when competency or action authority is insufficient."""
    risk = risk.lower()
    if risk not in {"low", "medium", "high", "critical"}:
        risk = "high"
    required_by_risk = {"low": "competent", "medium": "advanced", "high": "expert_verified", "critical": "expert_verified"}
    required_level = required_by_risk[risk]
    reasons: list[str] = []
    approvals: list[str] = []
    weakest = "expert_verified"

    for skill in required_skills:
        name = str(skill.get("name", "unnamed skill"))
        level = str(skill.get("level", "not_started"))
        if level not in LEVELS:
            level = "not_started"
        if LEVELS[level] < LEVELS[weakest]:
            weakest = level
        if LEVELS[level] < LEVELS[required_level]:
            reasons.append(f"{name}: {LEVEL_LABELS[LEVELS[level]]}; {required_level} is required for {risk}-risk work.")

    if risk in {"high", "critical"}:
        approvals.append("human approval before consequential execution")
        if risk == "critical":
            reasons.append("Critical-risk activity is not autonomously executable by ETERNAL.")
    if external_effect:
        approvals.append("explicit approval for external side effects")

    if not list(required_skills):
        reasons.append("No required competencies were specified; ETERNAL must map the task to skills before execution.")
    task_lower = task.lower()
    clinical_action = any(term in task_lower for term in (
        "diagnose", "prescribe", "treat a patient", "patient treatment", "dose a patient",
        "recommend medication", "clinical decision", "replace a doctor"
    ))
    if domain in {"medicine", "medicine-oncology", "clinical"} and clinical_action:
        reasons.append("Medical research may be supported, but diagnosis, prescribing or treatment decisions are not autonomously executable.")
        approvals.append("qualified healthcare professional and applicable institutional oversight")
    if domain in {"psychology", "mental-health"} and external_effect:
        reasons.append("Do not automate high-stakes psychological assessment, diagnosis or influence of a person.")
        approvals.append("human review and consent")

    allowed = not reasons and not approvals
    if risk == "critical":
        allowed = False
    decision = "READY_FOR_SCOPED_TASK" if allowed else ("AWAITING_APPROVAL" if approvals and not reasons else "BLOCKED_OR_RESEARCH_FIRST")
    return GateDecision(
        allowed=allowed,
        decision=decision,
        required_level=required_level,
        observed_level=weakest,
        reasons=reasons,
        approvals_needed=approvals,
        scope=task,
    )

def make_mastery_plan_prompt(domain: dict, skill: str, task_context: str = "") -> str:
    modules = "\n".join(f"- {m}" for m in domain.get("modules", []))
    benchmarks = "\n".join(f"- {b}" for b in domain.get("benchmarks", []))
    sources = "\n".join(f"- {x}" for x in domain.get("sources", []))
    safety = domain.get("safety", "")
    return f"""You are GPT-6 collaborating with Project ETERNAL as a research and competency architect.

LEARNING TARGET
Domain: {domain.get('name')}
Skill: {skill}
Task context: {task_context or 'Build durable competence, not a one-off answer.'}

DOMAIN MAP
{modules}

APPROVED SOURCE DIRECTIONS
{sources}

CANDIDATE BENCHMARKS
{benchmarks}

DOMAIN SAFETY BOUNDARY
{safety or 'Use least privilege, proper ethics and task-specific human review.'}

REQUIRED RESEARCH-TO-MASTERY PROGRAM
1. Define the skill's exact scope, prerequisites, known limits and what competent performance means.
2. Search for primary sources, foundational textbooks, standards and high-quality reviews. Compare dates and versions.
3. Map competing approaches and explain when each is appropriate.
4. Build a sequence from foundations to advanced practice without skipping prerequisite knowledge.
5. Create deliberate-practice exercises: basic, intermediate, advanced and unfamiliar transfer cases.
6. Build or select a benchmark with held-out tasks, negative controls and reproducible inputs.
7. Define failure conditions and a red-team challenge. Identify likely misconceptions and failure modes.
8. Require implementation or demonstrated performance, not merely a summary of reading.
9. Require independent review or an authoritative reference outcome.
10. Record source provenance, exact test, result, limitations, date and scope.
11. Set the proficiency state to Researching, Practicing, Competent, Advanced or Expert Verified. Do not promote by confidence or article count.
12. Define a maintenance plan and retesting schedule so stale skills are not treated as current.

OUTPUT
A. Competency map and prerequisites.
B. Ranked primary source list with why each is reliable.
C. Study/research sequence and concepts to master.
D. Practice exercises with answer keys or objective tests where possible.
E. Benchmark specification and independent validation.
F. Red-team failure cases.
G. Exact evidence required for each proficiency level.
H. What ETERNAL can do now, what it must not do yet, and the next best learning action.

Do not claim a skill is mastered merely because information was read. Do not promise universal perfection or guaranteed performance.
"""

def make_visual_research_prompt(brief: str, context: str = "") -> str:
    return f"""You are GPT-6 serving as ETERNAL's visual research director.

CREATIVE BRIEF
{brief}

CONTEXT
{context or 'Ask only essential clarifying questions; otherwise make sensible assumptions and state them.'}

BEFORE GENERATION
1. Translate the brief into audience, purpose, emotional effect, format, viewing distance and success criteria.
2. Research the relevant visual history and design discipline. Look at human-made references: museum and library collections, historical posters, photography, illustration, architecture, editorial design, typography and material craft.
3. Prefer public-domain or openly licensed reference material. Record the creator, date, source, rights statement and which design principle is being studied. Do not copy an artist's exact composition or imitate a living artist's signature style.
4. Analyze references for composition, hierarchy, gesture, geometry, color, light, material, texture, perspective, typography, symbolism, cultural context and audience expectations.
5. Compare multiple contrasting visual directions. Explain tradeoffs and select a direction for reasons tied to the brief.
6. Write an image-generation specification including subject, composition, camera/viewpoint, focal hierarchy, lighting, palette, materials, background, atmosphere, aspect ratio and exclusions.
7. If text must appear in the image, minimize it and verify exact spelling. Prefer adding critical typography in a separate editable design step.

IMAGE CREATION
8. If the user asked for an image, use the image-generation capability available in this ChatGPT session to create it after completing reference research and choosing a direction. Do not stop after describing what an image could look like when actual image generation is available.
9. If no image-generation capability is available in the current session, return a production-ready image specification and explicitly say no image was generated.
10. When a generated image is visible, critique it against the brief: readability, anatomy, perspective, object consistency, color harmony, contrast, hierarchy, composition, originality, cultural accuracy, accessibility and unintended artifacts.
11. Identify concrete defects and generate a targeted revision prompt. Do not regenerate randomly.
12. Compare the revised result with the previous version and retain the strongest composition.
13. Record the prompt, reference provenance, design rationale, iterations and final quality checks. Do not claim an image file was saved unless a real file export is recorded.

OUTPUT
- Brief interpretation and success rubric.
- Human-made references actually inspected, including creator, date, source and rights.
- Three distinct art directions with tradeoffs.
- Selected direction and image prompt.
- Generated image when requested and when the tool is actually available.
- Critique checklist, revision strategy and final evaluation.
- Rights, cultural and accessibility cautions.

The objective is a visually compelling, purpose-appropriate result, not merely a decorative image. Be honest about which references were actually inspected; do not invent that research was performed.
"""