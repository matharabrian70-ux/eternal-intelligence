# Project ETERNAL

A local-first personal research, memory, skill-verification and Bitcoin Puzzle #71 workspace.

## Dashboard

This repository hosts a static dashboard preview using GitHub Pages. It does not expose or connect to the owner's local database. The complete local controller runs on the owner's Windows laptop at http://127.0.0.1:8765.

## Dashboard\n\nLive dashboard: https://matharabrian70-ux.github.io/eternal-intelligence/\n\n## Architecture

- Local Python controller and SQLite memory on Windows.
- OneDrive receives timestamped compressed memory snapshots through the local OneDrive sync folder.
- Bounded RSS discovery for selected research topics.
- GPT-6 prompt bridge through the signed-in ChatGPT website: copy a generated prompt, submit it in ChatGPT, and paste the result back. No OpenAI API key or API calls are needed by this first version.
- Evidence-based skill registry and experiment ledger.
- Dedicated Puzzle #71 validation workspace.

## Cognitive capabilities

The local controller includes a Cognitive Kernel prompt framework for problem framing,
multi-angle reasoning, explicit hypotheses and falsifiers, adversarial review,
metacognitive checks, information-gain-driven experiments, adaptive persistence and
evidence-based skill acquisition. These are operational reasoning procedures, not a
claim of consciousness or independent neural-network training. Unit tests are under
tests/test_cognitive_kernel.py.

## Honest limitations

This repository does not contain GPT-6 model weights and does not train a frontier model on the local laptop. The system is not conscious and does not read the entire internet. It cannot execute millions of independent tasks per second. It prepares prompts for ChatGPT but does not yet automate the ChatGPT browser session. The local worker performs bounded RSS discovery and stores source leads; it does not promote headlines into verified knowledge.

Puzzle #71 remains UNSOLVED. A recovery claim requires exact independent replay against the project's full relevant evidence and target validation.

## Run locally

Requires Python 3.10+ and Windows PowerShell. The application uses only the Python standard library.

1. Clone this repository to the Windows laptop.
2. Set archive_dir in config.json to the local OneDrive ETERNAL_MEMORY folder.
3. Run powershell -ExecutionPolicy Bypass -File .\Start-ETERNAL.ps1.
4. Open http://127.0.0.1:8765.

After local tests pass, optionally run Install-ETERNAL-Startup.ps1 to register only this app's user-level Windows logon task.

## Safety

The initial build has no arbitrary shell-execution endpoint and does not request administrator privileges. Audit-Autonomous-Engines.ps1 is read-only. Existing agents or scheduled tasks must be reviewed and backed up individually before any removal. Never commit API keys, passwords, wallet seeds, private keys or personal research archives.
