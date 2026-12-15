import unittest

from app.useragent import parse_ua


class BrowserTokensTests(unittest.TestCase):
    def test_specific_browser_wins_over_compatibility_tokens(self):
        base = "Mozilla/5.0 Chrome/120 Safari/537.36"
        for suffix, expected in [("", "Chrome"), (" Edg/120", "Edge"),
                                 (" EdgA/120", "Edge"), (" OPR/106", "Opera")]:
            with self.subTest(suffix=suffix):
                self.assertEqual(parse_ua(base + suffix)[0], expected)

    def test_ios_browsers_with_safari_token(self):
        for name, expected in [("CriOS", "Chrome"), ("FxiOS", "Firefox")]:
            self.assertEqual(parse_ua(f"iPhone {name}/120 Safari/605"), (expected, "Mobile"))
