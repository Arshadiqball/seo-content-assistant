import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_content_assistant as m
class SeoTests(unittest.TestCase):
    def test_lengths_and_faq(self):
        result = m.page("Airport parking", ["Gatwick parking", "meet and greet"])
        self.assertLessEqual(len(result["title"]), 60)
        self.assertLessEqual(len(result["meta"]), 160)
        self.assertEqual(len(result["faqs"]), 2)
        self.assertIn("Gatwick parking", result["faqs"][1])

    def test_a_missing_keyword_is_rejected(self):
        with self.assertRaises(ValueError):
            m.page("Parking", [])
        with self.assertRaises(ValueError):
            m.page("  ", ["gatwick"])
