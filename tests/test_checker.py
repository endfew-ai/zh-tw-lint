import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from zh_tw_lint import check_text, fix_text, load_terms


class CheckTextTest(unittest.TestCase):
    def test_finds_terms_with_line_numbers(self):
        terms = load_terms()
        findings = check_text("這個軟件很好。\n用戶可以線上觀看影片。", terms)
        self.assertIn((1, "軟件", "軟體"), findings)
        self.assertIn((2, "用戶", "使用者"), findings)

    def test_clean_text_has_no_findings(self):
        terms = load_terms()
        self.assertEqual(check_text("這個軟體很好，使用者可以線上觀看影片。", terms), [])

    def test_fix_and_ignore(self):
        terms = load_terms()
        self.assertEqual(fix_text("這個軟件很好。", terms), "這個軟體很好。")
        self.assertEqual(check_text("這個軟件很好。", terms, {"軟件"}), [])

if __name__ == "__main__":
    unittest.main()
