# Project ETERNAL — Build and Verification Status

Date: 4 December 2026
Release: 0.4.0

## Implemented

- Local Python controller, SQLite memory, 15-minute bounded worker, RSS lead discovery and timestamped ZIP export.
- 26-domain / 284-module curriculum-discovery cycle. Each worker cycle investigates one module when the queue has capacity.
- Domain-specific catalogue integrations: OpenAlex, Europe PMC, Crossref, Wikimedia Commons, The Met and ChecklistBank / Catalogue of Life.
- Robots-aware public-page reader and browser-based page comprehension. YouTube public caption tracks are extracted when available; absence is recorded as a limitation.
- Cognitive Kernel for structured problem framing, multi-angle reasoning, falsification, red-team review, metacognition and information-gain experiments.
- Mastery engine with Researching / Practicing / Competent / Advanced / Expert Verified levels.
- Manual skill registration cannot self-promote a skill; the Knowledge form downgrades a direct Verified request to Proposed, and cross-checked status requires two tracked sources plus substantive notes.
- Recognized local benchmark JSON artifacts with SHA-256 verification; Advanced and Expert Verified require separate reviewer JSON artifacts tied to benchmark hashes.
- Task gate revalidates artifact contents and hashes, downgrades compromised or missing evidence, requires explicit approval for external effects and blocks critical-risk actions.
- Human-made visual-reference workflow, rights/provenance records and visible ChatGPT image capture to local visual-asset storage. Captures are browser-rendered images, not guaranteed original-resolution downloads.
- Native Windows inventory and project-scoped file/test tools.
- Dedicated Microsoft Edge browser profile using Playwright on a single worker thread.
- Visible ChatGPT prompt submission and response capture, using the signed-in user webpage rather than OpenAI API calls.
- Optional background ChatGPT research autopilot, OFF by default, maximum 3 prompts/day.
- Redesigned ETERNAL Intelligence Studio dashboard with a ChatGPT-familiar conversational layout and updated visual system.
- Local file attachments in chat: up to 6 files, 5 MB each; SHA-256 integrity records; TXT/Markdown/data/code extraction; DOCX XML extraction; PDF extraction via pypdf; common image formats stored for later visual review.
- Dashboard for chat, file attachments, research, curriculum, mastery, visual research, local computer/browser, Puzzle #71, memory and activity.
- User-level logon task Project ETERNAL Personal Intelligence, Limited privileges.
- Previous AdonisAgent folder and four Adonis scheduled tasks removed only after a verified backup; archive retained locally.

## Verification results

- Full Python compilation: passed.
- Unit tests: 37 passed, 5 subtests passed.
- Dashboard JavaScript syntax check with Node: passed.
- Live local health and status endpoints: passed, both report version 0.4.0.
- Curriculum API: 26 domains, 284 modules.
- Database: 289 competency records; 5 are started. One narrowly scoped Competent record exists for the ETERNAL project test suite; no skill is marked Expert Verified.
- Mastery evidence validation: accepted the local ETERNAL test artifact and rejected fabricated expert claims, invalid paths, mismatched skill/benchmark evidence and owner self-review.
- API integration: the ordinary skill form cannot self-verify; the manual knowledge form downgrades a direct Verified request to Proposed; manual discovery returns separate curriculum and RSS results.
- Task-gate integration: a low-risk task inside the verified test-suite scope returned READY_FOR_SCOPED_TASK; the same skill attempting a public release returned AWAITING_APPROVAL.
- Browser route integration: the dedicated Edge profile opened The Met Collection with HTTP 200 after request interception was enabled, extracted visible page text, and closed cleanly.
- Catalogue APIs: tested OpenAlex, Europe PMC, Commons, The Met and ChecklistBank; each returned source records for sample queries.
- Browser control: dedicated Edge profile opened The Met Collection with HTTP 200 and read visible page text. Private-network URL checks have unit coverage and are applied to redirects/subresources. Public video caption parser has unit coverage.
- Upload smoke test: uploaded a text file through the dashboard API, verified local extraction, confirmed extracted text was injected into the prepared research prompt as untrusted source material, fetched the stored file and cleaned the temporary test records.
- Browser image capture code: implemented, but not yet tested with a signed-in image-generation response.
- Uploaded image files are retained locally but are not visually interpreted by ETERNAL itself; they must also be attached to the signed-in multimodal model for image analysis. Scanned PDFs without embedded text require OCR, which is not enabled in this release.
- Latest local test evidence: data/evidence/project-test-run-20261204T134039Z.json (SHA-256: b6f2afbabf5e1c75506888a50ba065af1c59200b56509ca2bf075ce8fb24a300).
- Latest local memory archive: C:\\Users\\USER\\OneDrive\\ETERNAL_MEMORY\\ETERNAL_MEMORY_20261204_164048.zip (SHA-256: 2865794A6E4E7CC145FF38265D96702F5850B6E38825A071982799EC078826D2). Local ZIP creation is confirmed; OneDrive cloud upload/sync remains unverified.

## Current local runtime

- Local dashboard: http://127.0.0.1:8765
- Project root: C:\Users\USER\projects\ETERNAL
- Active database: data\eternal.db
- Visual outputs: data\visual_outputs
- Dedicated browser profile: data\browser-profile
- Research worker interval: 15 minutes.
- Queue cap: 32 ready analysis prompts. Current ready queue is at 32; 36 deferred prompts remain preserved in the ledger.
- Resource guard: pauses background work below 1.25 GB free RAM, below 8 GB free disk or above 90% CPU load.
- Browser autopilot: OFF. The dedicated Edge profile is closed and ChatGPT was found signed out. The owner must sign in and select the intended model before visible submission or opt-in autopilot.
- Autopilot daily cap: 3 prompts.
- Startup task: registered, user-level, Limited privilege.

## Not yet verified / remaining

- GPT-6 visible ChatGPT prompt-and-response workflow has not been tested while signed in. No API key or model weights are installed.
- Browser-generated image capture needs a real signed-in image response test. Captured screenshots are not original image downloads.
- OneDrive client/cloud synchronization was not running in the last process check; only local ZIP creation is verified.
- Startup task is registered but has not yet been tested on a subsequent Windows logon.
- A separate human/external reviewer artifact has not been supplied in the live app; Advanced/Expert promotions therefore remain blocked.
- The system does not crawl the whole internet or acquire expertise from article counts. It discovers and queues sources; each claim and skill still needs review, benchmarking and validation.
- ETERNAL does not train GPT-6, contain frontier-model weights or establish consciousness.

## Puzzle #71 guardrail

Puzzle #71 remains UNSOLVED. The project record lists 81 solved scalar observations and 96 public-key-only observations. No recovery is declared without exact independent replay and relevant target validation.

## Source recovery note

The local eternal.py file was found truncated during the continuation. A source reconstruction was made from the repository baseline and the latest compiled v0.3 code state; the truncated file was preserved as data\eternal.py.truncated-backup_20261204_161829. The recovered file compiled, passed the test suite and is serving successfully on the local port.

## Next gates

1. Manually sign into ChatGPT in the ETERNAL Edge profile; test one scoped prompt and one image-generation response.
2. Keep background autopilot disabled until the signed-in model and output quality have been reviewed.
3. Obtain a separate reviewer JSON artifact for any skill proposed for Advanced or Expert Verified.
4. Confirm OneDrive cloud sync and test the registered logon task at next sign-in.
5. Continue curriculum acquisition one module at a time while holding the 32-prompt queue cap.

## Release 0.4.0 launch notes

- The local server and dashboard are available on http://127.0.0.1:8765.
- Background discovery worker is configured ON, subject to the resource guard. It does not call ChatGPT unless the owner separately enables browser research autopilot.
- The ready research queue is at its cap (32); 36 deferred prompts remain preserved. Discovery will hold new curriculum prompts until the queue has room.
- ChatGPT remains signed out in the dedicated ETERNAL Edge profile. The owner must sign in and select the model manually.
- The one-file upload smoke test passed. Temporary upload records and the temporary test conversation were removed.
- Release 0.4.0 adds file attachment and extraction; it does not change the mastery gates or mark any new skill as competent.