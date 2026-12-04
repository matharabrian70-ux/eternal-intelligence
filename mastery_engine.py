"""
ETERNAL mastery and task-readiness gates.

A task can be explored before mastery, but consequential execution is held until the
required competency, benchmark evidence, permissions and risk review are satisfied.
No universal "best" score is used: proficiency is tied to defined benchmarks and scope.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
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

AFTER GENERATION
8. Critique the output against the brief: readability, anatomy, perspective, object consistency, color harmony, contrast, hierarchy, composition, originality, cultural accuracy, accessibility and unintended artifacts.
9. Identify concrete defects and generate a targeted revision prompt. Do not regenerate randomly.
10. Compare the revised result with the previous version and retain the strongest composition.
11. Record the prompt, reference provenance, design rationale, iterations and final quality checks.

OUTPUT
- Brief interpretation and success rubric.
- Human-made reference research plan.
- Three distinct art directions with tradeoffs.
- Selected direction and image prompt.
- Critique checklist and revision strategy.
- Rights, cultural and accessibility cautions.

The objective is a visually compelling, purpose-appropriate result, not merely a decorative image. Be honest about which references were actually inspected; do not invent that research was performed.
"""