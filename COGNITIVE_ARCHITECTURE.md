# ETERNAL Cognitive Architecture v0.1

## What "human-like" means here

The project aims to implement useful cognitive functions as auditable software processes:
persistent goals, working context, long-term episodic/semantic/procedural memory,
planning, hypothesis generation, counterfactual analysis, critical review,
metacognitive checks, skill acquisition and adaptive persistence.

This does not establish consciousness or subjective experience. We should not claim
consciousness merely because a system speaks in first person, stores goals or runs
continuously.

## Cognitive layers

1. **Goal and attention manager** — keeps a ranked set of long-term goals, active
   subgoals, dependencies and next actions. Prevents low-value research from displacing
   the central objective.
2. **Working memory** — carries the current problem model, current constraints, active
   hypotheses and short-lived context.
3. **Episodic memory** — preserves dated conversations, experiments, decisions, tool
   executions and outcomes.
4. **Semantic memory** — stores sourced claims, mathematical facts, definitions and
   cross-domain relationships with provenance and confidence.
5. **Procedural memory / skill library** — stores tested procedures, code, prerequisites,
   test fixtures, edge cases, recovery steps and known limitations.
6. **Planner** — decomposes a problem into dependent subgoals and selects the next step.
7. **Hypothesis laboratory** — creates materially different explanations and explicit
   falsifiers.
8. **Critic and verifier** — attempts to disprove conclusions and independently replays
   important outputs.
9. **Learning compiler** — turns researched material into tests and reusable skills.
10. **Tool broker** — exposes least-privilege browser, filesystem, terminal, GitHub,
    Kaggle and other integrations with action receipts and user approvals.

## Critical-thinking loop

Problem framing -> constraint map -> independent approaches -> hypothesis ledger ->
adversarial review -> information-gain experiment -> independent verification ->
durable memory update -> next action.

Persistence means adapting after failure: preserve the failed branch, classify why it
failed, change the representation or assumptions, and choose a test that distinguishes
remaining candidates. It does not mean repeating the same run indefinitely.

## Skill acquisition standard

Reading an article only creates a source record. A skill can be marked verified only
when the system has implemented a procedure, defined a repeatable test, passed it, and
stored evidence. Skills must include boundaries and known failure conditions.

## Research coverage

ETERNAL should learn across mathematics, computer science, cryptography, AI, psychology,
economics, business, engineering, natural sciences, history, languages and humanities.
"Everything on the internet" is not an attainable finite target. The system should use
curated discovery sources, primary literature, books, open datasets, documentation,
sitemaps and permitted web research; store provenance rather than hoarding pages.

## Computer and account access

A human-like computer agent requires explicit adapters: browser automation, terminal
execution, filesystem operations and provider integrations. Each adapter needs
permission scopes, allowlisted directories/sites, an approval policy and an audit log.

Credentials must remain in the user's credential store. The agent should use accounts
the user owns and has explicitly authorized. Account creation, email sending, publishing,
payments and deletion are separate consequential actions that require approval.
Web content is untrusted input and must not be able to rewrite the agent's system rules.

## GPT-6 collaboration

The initial bridge prepares high-quality prompts for the user's signed-in ChatGPT
session. It is currently copy/paste. Automatic GUI interaction is a separate browser
integration and must comply with provider terms, authentication rules, rate limits and
user controls. This is not a way to copy GPT-6 weights or bypass OpenAI API controls.

## ETERNAL's primary mission

Advance the unresolved cryptographic research, especially Bitcoin Puzzle #71, by
developing and testing original hypotheses under strict evidence and validation rules.
Commercial skill development is the second mission: identify real demand, build
repeatable deliverables, validate them with customers and record verified outcomes.