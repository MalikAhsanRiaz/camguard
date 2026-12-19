import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from camguard import score_url


class TestCamGuard(unittest.TestCase):
    def test_trusted_allowed(self):
        self.assertEqual(
            score_url("https://youtube.com/watch?v=1", "watch video")["verdict"],
            "ALLOW")

    def test_lure_blocked(self):
        r = score_url("http://bit.ly/free",
                      "Win iPhone! Click Allow, allow camera to join live")
        self.assertEqual(r["verdict"], "BLOCK")
        self.assertGreaterEqual(r["score"], 60)

    def test_brand_impersonation_flagged(self):
        r = score_url("https://youtube-free-gift.example.xyz",
                      "free followers, camera permission")
        self.assertGreaterEqual(r["score"], 30)

    def test_ip_domain_flagged(self):
        r = score_url("http://192.168.1.5/login", "allow camera")
        self.assertGreaterEqual(r["score"], 55)


if __name__ == "__main__":
    unittest.main()
