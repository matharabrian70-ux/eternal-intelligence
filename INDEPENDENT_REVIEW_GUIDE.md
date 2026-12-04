# ETERNAL Independent Review Artifact Guide

Advanced and Expert Verified status are not granted by a checkbox. They require an independent review artifact tied to the exact benchmark evidence.

## Workflow

1. Run the benchmark and retain the JSON result files inside ETERNAL/data/evidence/.
2. Submit the benchmark paths in the Mastery form. ETERNAL validates recognized artifact types, passing result flags, matching skill/benchmark labels, file size, project-root containment and SHA-256 hashes.
3. After assessment, copy the generated reviewer JSON template and give it, the benchmark specification, the relevant implementation and benchmark artifacts to a separate reviewer.
4. The reviewer must inspect the evidence independently, complete all required fields, provide substantive notes and explicitly pass or approve the benchmark.
5. Save the completed JSON under data/evidence/ and submit its path in the Independent Review Artifacts field.
6. ETERNAL validates that the reviewer is not identified as the local owner, the reviewer type is independent_human or external_model, the skill and benchmark match, the outcome is approved/pass, the attestation and notes are substantive, and at least one reviewed hash matches the exact benchmark evidence.
7. The task gate re-hashes benchmark and review artifacts before allowing the skill to satisfy a readiness requirement. Changed or missing artifacts cause a downgrade.

## Required JSON schema

~~~json
{
  "kind": "eternal_independent_review",
  "skill": "Exact skill name from the mastery record",
  "benchmark": "Exact benchmark name from the mastery record",
  "reviewer_id": "A separate attributable reviewer identifier",
  "reviewer_type": "independent_human",
  "reviewer_name": "Reviewer name or accountable handle",
  "attestation": "A statement confirming that the reviewer inspected the supplied benchmark and evidence independently.",
  "review_notes": "Substantive discussion of the method, inputs, results, edge cases, failure analysis and scope limitations.",
  "outcome": "approved",
  "reviewed_artifact_hashes": [
    "SHA-256 of one or more exact benchmark JSON artifacts"
  ],
  "reviewed_at": "ISO 8601 timestamp"
}
~~~

For an external model, use reviewer_type external_model and identify the model/version in reviewer_id and reviewer_name. The review must be genuinely separate from the assessment process.

## Important limit

ETERNAL validates the structure and cryptographic linkage of the supplied files. A JSON file cannot, by itself, prove the reviewer's real-world identity or sincerity. The reviewer identity and attestation remain auditable claims. A self-authored or self-labelled review is not accepted.