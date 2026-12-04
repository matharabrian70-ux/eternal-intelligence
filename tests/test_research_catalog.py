import unittest

from browser_manager import NativeBrowser, parse_caption_xml
from research_catalog import (
    _abstract_from_inverted,
    _clean,
    search_catalog,
    research_prompt,
)

class ResearchCatalogueTests(unittest.TestCase):
    def test_abstract_inverted_index_restores_word_order(self):
        abstract = _abstract_from_inverted({
            "evidence": [2], "method": [0], "supports": [3], "new": [1]
        })
        self.assertEqual(abstract, "method new evidence supports")

    def test_clean_removes_markup_and_normalizes_whitespace(self):
        self.assertEqual(_clean("<b>Human</b>   decision &amp; choice"), "Human decision & choice")

    def test_native_browser_rejects_local_and_non_http_targets(self):
        browser = NativeBrowser()
        for url in ("http://127.0.0.1:8765", "https://localhost", "file:///C:/Windows/win.ini",
                    "https://user:pass@example.com/", "ftp://example.com"):
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    browser._validate_url(url)

    def test_native_browser_route_guard_aborts_private_subresource(self):
        class FakeRequest:
            url = "http://127.0.0.1:8765/api/private"
        class FakeRoute:
            request = FakeRequest()
            aborted = False
            continued = False
            def abort(self, reason=None):
                self.aborted = True
            def continue_(self):
                self.continued = True
        route = FakeRoute()
        NativeBrowser()._guard_request(route)
        self.assertTrue(route.aborted)
        self.assertFalse(route.continued)

    def test_public_video_caption_xml_is_decoded(self):
        xml='<transcript><text start="0">Human &amp; animal biology</text><text start="2">Evidence first.</text></transcript>'
        self.assertEqual(parse_caption_xml(xml), "Human & animal biology Evidence first.")

    def test_unknown_provider_is_rejected(self):
        with self.assertRaises(ValueError):
            search_catalog("not-a-provider", "human decision making")

    def test_empty_search_is_rejected(self):
        with self.assertRaises(ValueError):
            search_catalog("openalex", " ")

    def test_prompt_distinguishes_metadata_from_full_text(self):
        prompt = research_prompt({
            "provider":"OpenAlex","title":"Test study","publisher":"Journal",
            "published_at":"2026","url":"https://example.org/study",
            "doi":"10.0000/test","rights":"Open access status: gold",
            "excerpt":"An abstract with a limited result.",
            "extra":{"cited_by_count":4}
        }, "psychology")
        self.assertIn("abstract-level review from full-text review", prompt)
        self.assertIn("An abstract with a limited result.", prompt)
        self.assertIn("provisional", prompt.lower())

if __name__ == "__main__":
    unittest.main()