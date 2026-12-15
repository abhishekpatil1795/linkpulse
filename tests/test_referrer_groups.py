import unittest

from app.useragent import referrer_host


class ReferrerGroupsTests(unittest.TestCase):
    def test_paths_and_query_strings_do_not_split_a_host(self):
        for url in ("https://WWW.Example.org/a?q=1", "http://example.org/b#section"):
            self.assertEqual(referrer_host(url), "example.org")
        self.assertEqual(referrer_host("https://news.example.org/"), "news.example.org")

    def test_missing_hosts_count_as_direct(self):
        for ref in (None, "", "/local/page"):
            self.assertEqual(referrer_host(ref), "Direct")
