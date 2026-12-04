# Project ETERNAL

**A local-first personal intelligence runtime for research, skill mastery, computer operation and Puzzle #71.**

## What it is

ETERNAL is a persistent local control layer around reasoning models. Its code, active SQLite memory, research queue, competency ledger, experiments and dashboard run on the owner's Windows laptop. It uses its own dedicated Microsoft Edge profile for browser tasks. Core Windows operations do not depend on Shellway or another computer-control service.

ETERNAL does not contain GPT-6 weights, does not retrain GPT-6 and does not establish consciousness. GPT-6 collaboration uses the user's signed-in ChatGPT website through a visible browser session, not OpenAI API calls. The owner signs in manually and selects the model. Background browser research is disabled by default and can only be enabled explicitly in the local dashboard.

## Quality-before-execution standard

ETERNAL must research a task, map prerequisites, create practice work and define a benchmark before it treats a skill as acquired. A skill can be marked Competent only with a named benchmark, a passing repeatable test, evidence and defined scope. Advanced and Expert Verified require independent review; Expert Verified also requires known limitations. The level is scoped to the benchmark, not a claim of universal mastery.

The task-readiness gate uses:
- Low risk: Competent.
- Medium risk: Advanced.
- High risk: Expert Verified plus explicit human approval.
- Critical risk: blocked from autonomous execution.

Untrained skills can be researched and practiced in isolated, reversible workspaces. External actions such as sending, publishing, purchasing, account changes or deletion require explicit authorization.

## Learning coverage

The seeded curriculum contains 26 domains and 284 foundational modules spanning reasoning, mathematics, cryptography, computer science, software engineering, Windows systems, internet research, AI/ML, visual design, psychology, human biology, molecular biology, medicine/oncology, microbiology, Animalia, Plantae, fungi, ecology/evolution, chemistry/physics, engineering, economics, entrepreneurship, law/ethics, history/culture and communication.

The curriculum is a roadmap, not preloaded knowledge. Research is tracked as discovered, fetched, analyzed, proposed, tested and verified. Article retrieval does not count as comprehension; model-generated analysis remains provisional until independently checked.

## Visual research

Before image generation, the visual workflow asks for a clear brief, studies human-made references from museum/library/public-domain or openly licensed collections, records provenance and rights, compares distinct visual directions, then generates and critiques against composition, hierarchy, craft, anatomy, perspective, color, accessibility and intended emotional effect. It aims to study principles, not copy a specific artist's composition or living artist's signature style.

## Health and psychology boundaries

ETERNAL may study medical literature, biological systems, cancer mechanisms, clinical evidence and research design. It must not diagnose, prescribe, recommend an unvalidated treatment or present a speculative cancer cure as safe or effective. Real clinical discoveries require independent replication, appropriate preclinical work, ethics review, clinical trials and regulatory evaluation.

Psychology learning must respect individual variation, consent and privacy. Population-level findings do not determine an individual's motives or feelings; psychological techniques must not be used for coercion or exploitation.

## Local installation

Requires Python 3.10+ and Windows PowerShell. Core services use the Python standard library; psutil supports system inventory and playwright supports the dedicated Edge browser.

1. Open PowerShell in this directory.
2. Run: powershell -ExecutionPolicy Bypass -File .\Start-ETERNAL.ps1
3. Open http://127.0.0.1:8765.

For browser control, launch Computer Lab → Launch ETERNAL browser. Sign into ChatGPT manually in that separate Edge profile. Do not enter passwords into ETERNAL.

To enable bounded background ChatGPT research, first select the intended model in the visible ChatGPT page, then explicitly enable Research autopilot in Computer Lab. It is capped at 3 prompts per day by default. Results are stored as provisional knowledge, never marked verified automatically. It uses your ChatGPT account and may consume its usage allowance.

## Windows login

After verifying the local app, run:

powershell -ExecutionPolicy Bypass -File .\Install-ETERNAL-Startup.ps1

This registers only the ETERNAL user-level logon task, without administrator privileges. Remove it with powershell -ExecutionPolicy Bypass -File .\Remove-ETERNAL-Startup.ps1.

## Memory

- Active database: data\eternal.db (local SQLite).
- Archive: timestamped ZIP snapshots in the local OneDrive sync folder.
- Research evidence: source URLs, publication metadata, extracted page hashes, prompts and model analysis.
- Knowledge: provisional notes remain separate from tested/verified facts.
- Competencies: evidence-backed and scoped to explicit benchmarks.
- Experiments: hypotheses, methods, outcomes and reproducibility evidence.

The OneDrive folder only syncs to cloud when the OneDrive desktop client is signed in and running. Do not store passwords, API keys, wallet seeds, private keys or other secrets in the archive or GitHub.

## Computer-control boundary

The native runtime uses Python/Windows APIs and a dedicated Edge profile. Filesystem read/write is restricted to the ETERNAL project directory by default; arbitrary PowerShell execution is not exposed to the model. The audit script is read-only. The browser refuses private-network URLs and does not automate passwords, CAPTCHA bypass, paywalls, purchases, email sends or public posting.

## Puzzle #71

Puzzle #71 remains **UNSOLVED**. ETERNAL must preserve separate hypotheses and historical branches. No recovery may be claimed without exact independent replay against all 81 solved scalar observations, the 96 public-key-only observations and the relevant target validation.

## Key modules

- eternal.py — local HTTP server, SQLite memory, RSS discovery, research queue and OneDrive archive.
- cognitive_kernel.py — structured critical thinking, falsification and metacognition.
- curriculum.py — learning map across 26 domains and 284 foundational modules.
- mastery_engine.py — competence assessment, task gates and visual research prompts.
- research_reader.py — robots-aware, bounded public HTML reading.
- native_tools.py — local Windows inventory and project-scoped file/test tools.
- browser_manager.py — dedicated Edge browser automation on a single worker thread.
- web/index.html — local ChatGPT-style dashboard.
- PowerShell scripts — start, optional login startup, stop and read-only audit.