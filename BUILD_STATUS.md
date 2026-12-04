# Project ETERNAL — Build and Verification Status

Date: 4 December 2026
Release: 0.2.0

## Implemented locally

- Local controller, SQLite memory, scheduled RSS discovery and timestamped archive export.
- ChatGPT-style dashboard with intelligence chat, learning/research, mastery gates, visual research, computer lab, Puzzle #71 lab, skill registry, experiments, memory and activity views.
- Cognitive Kernel: structured problem framing, multi-angle reasoning, hypothesis falsification, adversarial review, metacognition, information-gain experiments and adaptive persistence.
- Learning map: 26 domains and 284 foundational modules. The active database currently has 285 competency records because one additional Puzzle #71 skill was added through a real mastery-plan request. These are learning targets, not pre-learned knowledge.
- Mastery engine: researching/practicing/competent/advanced/expert-verified levels, evidence requirements and risk-based readiness gates.
- Domain coverage includes mathematics, cryptography, software, AI, human psychology, human biology, molecular biology, medicine/oncology, microbiology (bacteria/archaea/fungi/viruses), Animalia, Plantae, fungi, ecology/evolution, physics/chemistry, engineering, art/design, economics, business, law, history/religion and communication.
- Visual research prompt workflow that prioritizes human-made visual references, provenance, rights, multiple directions and post-generation critique.
- Robots-aware direct page reader and a visible-browser page comprehension path. Direct reader blocks pages disallowed by robots.txt or inaccessible pages.
- Native Windows inventory and project-scoped file/test tools.
- Native Playwright controller using a dedicated Microsoft Edge profile, launched by ETERNAL itself. Browser reads and UI operations run on a single worker thread.
- Visible ChatGPT UI submission and response-capture function. It is not an API call; ChatGPT sign-in and model selection are manual.
- Optional background browser research autopilot, OFF by default. After the owner signs in and selects the desired model, it can be explicitly enabled with a cap of 3 prompts/day. Captured answers remain provisional.
- Local OneDrive-folder ZIP archive export.
- GitHub repository and GitHub Pages dashboard.

## Test results

- Python compileall: passed.
- Unit tests: 18 passed.
- JavaScript syntax check with Node: passed.
- Local HTTP health endpoint: passed, version 0.2.0.
- API curriculum/mastery endpoints: passed; 26 domains, 284 base modules.
- Native test endpoint: returned ok=true.
- Browser control: launched dedicated Edge profile, opened The Met Collection with HTTP 200, listed tabs and extracted 4,113 characters from the visible page.
- Browser comprehension: generated a source-linked prompt (#9) from the visible Met page. This confirms capture and prompt generation, not GPT-6 comprehension.
- Source reader: correctly refused a Google News feed link when robots.txt disallowed direct retrieval.
- Task gate: blocked an untrained parser skill and refused critical-risk or external-effect execution without authorization.

## Current runtime

- Local URL: http://127.0.0.1:8765
- Project directory: C:\Users\<WINDOWS_USER>\projects\ETERNAL
- Active SQLite database: data\eternal.db
- Dedicated Edge profile: data\browser-profile
- OneDrive archive folder: C:\Users\<WINDOWS_USER>\OneDrive\ETERNAL_MEMORY
- Background research interval: 60 minutes
- Browser autopilot: disabled until the owner explicitly enables it after signing into ChatGPT and selecting the intended model.
- Daily background ChatGPT prompt cap: 3.

## Important incomplete items

- The ChatGPT browser prompt-and-response workflow has been implemented but has NOT been tested with a signed-in ChatGPT session. The owner must sign into the dedicated ETERNAL Edge profile manually.
- The automated background research switch is deliberately OFF. It is not enabled until the owner signs in, selects the intended model and explicitly opts in.
- OneDrive archive files were created in the local OneDrive sync folder, but the OneDrive process was not running when checked. Cloud upload/synchronization is therefore NOT verified.
- The optional Windows logon startup task is not yet registered.
- The read-only inventory of all pre-existing autonomous tools, scheduled tasks and startup entries has not been fully reviewed. No existing agent or scheduled task has been deleted or disabled.
- Browser automation works for a dedicated visible Edge profile; it has not been tested for every website, login state or UI version.
- ETERNAL does not contain GPT-6 model weights, does not train a frontier model and does not establish consciousness.
- The worker discovers RSS leads and queues analysis; it does not crawl the whole internet. Article retrieval does not itself count as comprehension or verified learning.
- The current filesystem write boundary is the ETERNAL project directory. Whole-computer, arbitrary administrator and unrestricted shell access are intentionally not enabled.

## Puzzle #71 guardrail

Puzzle #71 remains UNSOLVED. The project record lists 81 solved scalar observations and 96 public-key-only observations. No recovery may be declared without exact independent replay against the full relevant evidence and target validation.

## Next gates

1. Sign into ChatGPT manually in ETERNAL's dedicated Edge profile and verify the intended model label.
2. Test one visible ChatGPT prompt submission and response capture; keep it manual before enabling background autopilot.
3. Confirm OneDrive client sign-in and cloud synchronization.
4. Review the read-only audit of other local agents before deciding whether to remove anything.
5. Install the ETERNAL user-level logon task after the owner accepts the current resource policy.
6. Expand the native tool broker carefully, with least-privilege scopes, confirmations, backups and audit receipts.