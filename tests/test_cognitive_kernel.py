import unittest

from cognitive_kernel import (
    COGNITIVE_CHARTER,
    Hypothesis,
    build_research_brief,
    hypothesis_review,
    skill_acceptance_check,
)

class CognitiveKernelTests(unittest.TestCase):
    def test_brief_contains_multi_angle_and_adversarial_requirements(self):
        brief = build_research_brief("Find a structural explanation", ["Preserve P71 branches"])
        self.assertIn("at least five independent approaches", brief)
        self.assertIn("adversarial critique", brief)
        self.assertIn("Preserve P71 branches", brief)

    def test_hypothesis_review_marks_missing_falsifier(self):
        reviewed = hypothesis_review([Hypothesis("H1", "A proposed mechanism")])[0]
        self.assertIn("MISSING", reviewed["falsifier"])
        self.assertIn("NOT YET TESTED", reviewed["evidence_against"])

    def test_reading_alone_does_not_verify_a_skill(self):
        status, missing = skill_acceptance_check(
            prerequisites=True,
            implementation=False,
            repeatable_test=False,
            test_passed=False,
            evidence_recorded=False,
        )
        self.assertEqual(status, "learning")
        self.assertGreater(len(missing), 0)

    def test_verified_skill_requires_all_evidence_gates(self):
        status, missing = skill_acceptance_check(True, True, True, True, True)
        self.assertEqual(status, "verified")
        self.assertEqual(missing, [])

    def test_charter_rejects_unverified_consciousness_claims_and_requires_audit(self):
        self.assertIn("Never claim", COGNITIVE_CHARTER)
        self.assertIn("log what changed", COGNITIVE_CHARTER)

if __name__ == "__main__":
    unittest.main()