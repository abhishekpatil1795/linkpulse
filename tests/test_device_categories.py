import unittest

from app.useragent import parse_ua


class DeviceCategoriesTests(unittest.TestCase):
    def test_tablet_markers_override_mobile_tokens(self):
        for agent in ("iPad Mobile Safari/605", "ANDROID TABLET Chrome/119"):
            with self.subTest(agent=agent):
                self.assertEqual(parse_ua(agent)[1], "Tablet")

    def test_absent_and_unrecognized_agents_are_distinct(self):
        for agent in (None, ""):
            self.assertEqual(parse_ua(agent), ("Unknown", "Unknown"))
        self.assertEqual(parse_ua("ExampleClient/1"), ("Other", "Desktop"))
