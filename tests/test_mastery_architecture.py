import unittest

from curriculum import CURRICULUM, DOMAIN_SOURCE_GUIDES, SAFETY_NOTES, get_domain
from mastery_engine import Assessment, make_mastery_plan_prompt, make_visual_research_prompt, task_gate
from research_reader import _safe_url, PageExtractor
from native_tools import _safe_path, PermissionDenied

class MasteryArchitectureTests(unittest.TestCase):
    def test_curriculum_covers_user_requested_major_domains(self):
        ids = {x["id"] for x in CURRICULUM}
        for item in ("cryptography", "psychology", "medicine-oncology", "animalia",
                     "plant-life", "microbiology", "fungi", "visual-arts",
                     "business-sales", "windows-automation"):
            self.assertIn(item, ids)
        self.assertGreaterEqual(sum(len(x["modules"]) for x in CURRICULUM), 180)

    def test_medical_curriculum_has_explicit_clinical_boundary(self):
        self.assertIn("must not diagnose", SAFETY_NOTES["medicine-oncology"].lower())
        self.assertTrue(DOMAIN_SOURCE_GUIDES["medicine-oncology"])

    def test_reading_without_benchmark_does_not_create_expert_skill(self):
        item = Assessment(
            level="expert_verified", benchmark_name="", test_passed=False,
            repeatable=False, independent_review=False, evidence_refs=[],
            scope="", limitations=""
        )
        level, missing = item.validate()
        self.assertNotEqual(level, "expert_verified")
        self.assertTrue(missing)

    def test_expert_level_requires_test_review_evidence_scope_and_limitations(self):
        item = Assessment(
            level="expert_verified", benchmark_name="Held-out benchmark v1",
            test_passed=True, repeatable=True, independent_review=True,
            evidence_refs=["tests/report.json"], scope="Python debugging on ETERNAL project",
            limitations="Not evaluated on other languages or production incident response"
        )
        level, missing = item.validate()
        self.assertEqual(level, "expert_verified")
        self.assertEqual(missing, [])

    def test_visual_prompt_requires_human_made_reference_research_and_critique(self):
        prompt = make_visual_research_prompt("Create a historical festival poster")
        self.assertIn("human-made references", prompt)
        self.assertIn("museum and library collections", prompt)
        self.assertIn("critique the output", prompt.lower())
        self.assertIn("rights", prompt.lower())

    def test_mastery_prompt_includes_practice_and_independent_benchmark(self):
        domain = dict(get_domain("cryptography"))
        domain["sources"] = DOMAIN_SOURCE_GUIDES["cryptography"]
        prompt = make_mastery_plan_prompt(domain, "Elliptic curve analysis", "Puzzle #71 research")
        self.assertIn("held-out tasks", prompt)
        self.assertIn("independent validation", prompt)
        self.assertIn("Puzzle #71", prompt)

    def test_task_gate_blocks_untrained_low_risk_skill(self):
        result = task_gate("Write a tested parser", [{"name":"Parser design","level":"not_started"}], "low")
        self.assertFalse(result.allowed)
        self.assertIn("competent", " ".join(result.reasons))

    def test_task_gate_requires_approval_for_external_effects(self):
        result = task_gate("Send a customer email", [{"name":"Email drafting","level":"expert_verified"}],
                           "low", external_effect=True)
        self.assertFalse(result.allowed)
        self.assertTrue(result.approvals_needed)

    def test_task_gate_blocks_critical_risk(self):
        result = task_gate("Critical operation", [{"name":"Relevant skill","level":"expert_verified"}],
                           "critical")
        self.assertFalse(result.allowed)

    def test_task_gate_blocks_autonomous_clinical_treatment(self):
        result = task_gate("Diagnose a patient and prescribe a cancer treatment",
                           [{"name":"Oncology research","level":"expert_verified"}],
                           "high", domain="medicine-oncology")
        self.assertFalse(result.allowed)
        self.assertTrue(result.approvals_needed)

class ResearchReaderTests(unittest.TestCase):
    def test_only_https_public_web_pages_allowed(self):
        ok, _ = _safe_url("http://example.com")
        self.assertFalse(ok)
        ok, _ = _safe_url("https://127.0.0.1/private")
        self.assertFalse(ok)
        ok, _ = _safe_url("file:///C:/Windows/win.ini")
        self.assertFalse(ok)

    def test_html_extractor_removes_script_and_navigation(self):
        parser = PageExtractor()
        parser.feed("<html><head><title>Test Paper</title></head><body><nav>menu</nav><article><h1>Finding</h1><p>Evidence sentence.</p><script>bad()</script></article></body></html>")
        text = " ".join(parser.parts)
        self.assertIn("Finding", text)
        self.assertIn("Evidence sentence", text)
        self.assertNotIn("bad()", text)
        self.assertNotIn("menu", text)

class NativeToolsTests(unittest.TestCase):
    def test_file_access_is_confined_to_project(self):
        with self.assertRaises(PermissionDenied):
            _safe_path("..\\..\\Windows\\win.ini")

if __name__ == "__main__":
    unittest.main()