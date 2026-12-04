# Project ETERNAL — Release 0.4.0

**A local-first personal intelligence runtime for research, skill mastery, native computer operation and Bitcoin Puzzle #71.**

## What it is

ETERNAL is a persistent local control layer around reasoning models. Its code, active SQLite memory, research queue, competency ledger, experiments and dashboard run on the owner's Windows laptop. It uses a dedicated Microsoft Edge profile for browser tasks. Core local Windows operations do not depend on Shellway or another computer-control service.

ETERNAL does not contain GPT-6 weights, does not retrain GPT-6 and does not establish consciousness. GPT-6 collaboration uses the user's signed-in ChatGPT website through a visible browser session; this is not an OpenAI API integration. The owner signs in manually and selects the model. Background browser research is disabled by default and requires explicit opt-in.


## Release 0.4.0 — ETERNAL Intelligence Studio

The conversational dashboard has been redesigned around a clean, ChatGPT-familiar workspace while retaining ETERNAL's own identity and the specialist research panels. The chat composer now supports local file attachments.

Supported uploads: TXT, Markdown, CSV/TSV, JSON, YAML, XML, HTML, CSS, JavaScript, Python, SQL, LOG, PDF, DOCX and common image formats (PNG, JPEG, WEBP, GIF). Each file is limited to 5 MB and each conversation to 6 files. Uploaded files are stored under data/user_uploads, hashed with SHA-256 and linked to the local conversation. TXT/Markdown/data/code files are extracted locally; DOCX text is extracted from the document XML; PDF text extraction uses pypdf. Extracted document text is included in the prepared research brief as untrusted source material.

Image files are retained and integrity-checked, but this local runtime does not yet perform visual understanding of uploaded images. For image analysis, add the file to the signed-in ChatGPT session as well. Scanned PDFs may contain no embedded text and may need a separate OCR workflow. Uploads stay local; they are not sent to a cloud service by the upload endpoint.

### Select the model for ETERNAL

1. In ETERNAL, open **Computer & browser lab** and click **Launch ETERNAL browser**.
2. The dedicated Edge profile opens ChatGPT. Sign in yourself; ETERNAL never handles passwords or verification codes.
3. In ChatGPT on the web, open the model selector shown in or directly above the message composer. Choose the strongest reasoning model/effort your account offers (for complex research, choose a higher reasoning level when available).
4. Keep the ChatGPT tab open. Return to ETERNAL and use its explicit **Send prompt + capture response** control for a one-off run. Review the result before importing it.
5. Background research remains disabled until you explicitly enable it. Enabling it allows up to 3 prompts/day through your signed-in ChatGPT account; the captured responses remain provisional.

The model selector's exact labels and available choices depend on account, plan and rollout. ETERNAL does not choose a model on your behalf and cannot guarantee that a selected model remains selected in every new ChatGPT conversation.

## Quality before execution

ETERNAL must first decompose a task into skills, prerequisites, risks and measurable success criteria. It researches sources, prepares practice tasks, evaluates competing methods, defines a benchmark and records evidence before it claims competence.

Competency levels are scoped to the precise task and benchmark:
- **Researching** and **Practicing** are learning states, not permission to act.
- **Competent** requires a named benchmark, repeatable passing test, a recognized local JSON evidence artifact and defined scope.
- **Advanced** requires at least two distinct passing artifacts and a separate independent-review JSON artifact.
- **Expert Verified** requires at least three distinct passing artifacts, independent review and documented limitations.

An independent-review JSON must reference at least one exact benchmark SHA-256, identify a separate reviewer, provide an attestation and substantive notes, and record a passing/approved outcome. ETERNAL records these claims and their evidence hashes; it cannot cryptographically prove the real-world identity of a reviewer. Self-review is rejected.

The task-readiness gate uses:
- Low risk: Competent.
- Medium risk: Advanced.
- High risk: Expert Verified plus fresh human approval.
- Critical risk: blocked from autonomous execution.

The readiness gate re-hashes evidence files before use and downgrades a competency when artifacts are missing, altered or invalid. External effects such as sending, publishing, purchasing, account changes or deletion require explicit approval even when a skill has passed its benchmark. Tasks without mapped required skills are blocked.

The legacy Skill Library form only registers a learning target; it cannot mark a skill verified. The ordinary Knowledge form cannot mark a fact Verified either. It can record a proposed note, a cross-checked note when at least two registered source URLs and substantive notes are supplied, or a rejected note. Competency promotion remains in the evidence-gated Mastery workflow.

## Learning coverage

The curriculum contains 26 domains and 284 foundational modules spanning reasoning, mathematics, cryptography, computer science, software engineering, Windows systems, internet research, AI/ML, data science, visual arts, psychology, human biology, molecular biology, medicine/oncology, microbiology (bacteria, archaea, fungi and viruses), Animalia, Plantae, fungi, ecology/evolution, chemistry/physics, engineering, economics, entrepreneurship, law/ethics, history/culture and communication.

The curriculum is a roadmap, not preloaded knowledge. Its background discovery cycle rotates through one module per cycle and creates source-linked analysis prompts. Retrieval of an article, abstract or metadata record is not comprehension and never counts as mastery. Model-generated analysis is stored as provisional knowledge until independently checked.

## Research catalogue and source comprehension

The local catalogue uses public structured APIs:
- OpenAlex for scholarly works.
- Europe PMC for biomedical literature and open-access metadata.
- Crossref for DOI and publication metadata.
- Wikimedia Commons for image metadata, creator and license information.
- The Metropolitan Museum of Art collection API for collection objects and image records.
- ChecklistBank / Catalogue of Life for taxonomic name usages and classification.

Records are stored in ETERNAL's source ledger and paired with provider-aware analysis prompts. Abstract-level review is distinguished from full-text review. The visible browser can be used to inspect a publisher page when the full text is accessible. Direct page reading checks robots.txt, uses conservative download limits and does not bypass logins or paywalls.

The RSS worker is a lead-discovery layer, not a full-web crawler. The local research queue is capped at 32 ready prompts. When it is full, new background discovery pauses rather than flooding the owner with unreviewed work. Deferred prompts remain in the database and are not deleted.

## Video comprehension

When a visible YouTube page exposes a public caption track, ETERNAL can extract the available captions through its dedicated browser profile and include the transcript in a source-comprehension prompt. If captions are unavailable, it records the limitation rather than pretending to have watched or understood the video. It does not download video files or bypass access controls.

## Visual research and image capture

Before image generation, the visual workflow asks for a clear brief, researches human-made references from museums, libraries, public-domain collections or openly licensed archives, records provenance and rights, compares distinct visual directions, and prepares a generation specification. Post-generation review checks composition, hierarchy, anatomy, perspective, light, materials, color, typography, accessibility, cultural context and whether the result meets the emotional and practical brief.

The system aims to study visual principles, not copy an artist's exact composition or a living artist's signature style. When a signed-in ChatGPT session returns a visible image response, the browser bridge can capture large visible image elements into the local visual-asset store. These are rendered browser captures, not guaranteed original-resolution downloads; each stored file is hash-checked before it is displayed.

## Human psychology and medicine

ETERNAL may study psychology, cognitive science, emotional communication, human biology, molecular biology, disease mechanisms, cancer biology, medical literature and research design. It must respect individual variation, consent and privacy; population-level findings do not determine an individual's motives or feelings. Psychological techniques must not be used for coercion or exploitation.

ETERNAL must not diagnose a person, prescribe, recommend an unvalidated treatment or present a speculative cancer cure as safe or effective. Research hypotheses need appropriate laboratory work, independent replication, ethical oversight, clinical trials and regulatory review before any clinical claim.

## Local installation

Requires Python 3.10+ and Windows PowerShell. Core services use the Python standard library; psutil supports system inventory, Playwright supports the dedicated Edge browser, and pypdf provides PDF text extraction.

1. Open PowerShell in this directory.
2. Run: powershell -ExecutionPolicy Bypass -File .\Start-ETERNAL.ps1
3. Open http://127.0.0.1:8765.

For browser control, open **Computer & browser lab → Launch ETERNAL browser**. Sign into ChatGPT manually in that separate Edge profile. Do not give ETERNAL passwords or one-time codes.

To enable bounded ChatGPT research, select the intended model in the visible ChatGPT page and explicitly enable **Research autopilot** in Computer Lab. It can process no more than three prompts per day by default. The answers remain provisional knowledge and are never automatically promoted to verified facts or skills. It consumes the user's ChatGPT usage allowance. Autopilot is currently disabled because the dedicated browser profile is signed out.

## Windows login

The user-level startup task **Project ETERNAL Personal Intelligence** is registered for the current Windows user. It runs with limited privileges, not as Administrator. Remove it with:

powershell -ExecutionPolicy Bypass -File .\Remove-ETERNAL-Startup.ps1

## Memory and backups

- Active database: data\eternal.db (local SQLite).
- Archive: timestamped ZIP snapshots in the local OneDrive sync folder.
- Research evidence: source URLs, publication metadata, extracted page hashes, prompts and model analysis.
- Knowledge: provisional notes remain separate from tested/verified facts.
- Competencies: evidence-backed and scoped to explicit benchmarks.
- Experiments: hypotheses, methods, outcomes and reproducibility evidence.

The OneDrive folder only syncs to cloud when the OneDrive desktop client is signed in and running. Local ZIP creation is confirmed; cloud synchronization has not been confirmed. Do not store passwords, API keys, wallet seeds, private keys or other secrets in the archive or GitHub.

## Computer-control boundary

The native runtime uses Python/Windows APIs and a dedicated Edge profile. Filesystem read/write is restricted to the ETERNAL project directory by default; arbitrary PowerShell execution is not exposed to the model. The browser checks public hosts on the initial URL, redirects and subresources, and refuses private-network destinations. It does not automate passwords, CAPTCHA bypass, paywalls, purchases, email sends or public posting.

## Legacy agent migration

The earlier AdonisAgent scheduled automation was disabled, its four scheduled tasks were removed, and its original directory was removed after a verified local backup. The backup ZIP is stored under data/legacy-agent-archive and is excluded from Git. Unrelated processes, services, tasks, Kaggle environments, SMARTPOS projects and research data were not removed.

## Puzzle #71

Puzzle #71 remains **UNSOLVED**. ETERNAL must preserve separate hypotheses and historical branches. No recovery may be declared without exact independent replay against all 81 solved scalar observations, the 96 public-key-only observations and relevant target validation.

## Key modules

- eternal.py — local HTTP server, SQLite memory, curriculum discovery, research queue and archive exporter.
- cognitive_kernel.py — structured critical thinking, falsification and metacognition.
- curriculum.py — learning map across 26 domains and 284 foundational modules.
- mastery_engine.py — evidence-backed competency assessment, independent review validation and task gates.
- research_reader.py — robots-aware, bounded public HTML reading.
- research_catalog.py — scholarly, biomedical, museum, visual and taxonomy metadata APIs.
- native_tools.py — local Windows inventory, project-scoped file/test tools and evidence artifact creation.
- browser_manager.py — dedicated Edge browser automation, visible ChatGPT bridge, image capture and public caption extraction.
- web/index.html — local dashboard.
- PowerShell scripts — start, optional user-level startup, stop and read-only runtime audit.