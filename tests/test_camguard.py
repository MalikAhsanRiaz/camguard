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


    def test_fake_trusted_suffix_flagged(self):
        # youtube.com.evil.com asal YouTube nahi hai
        r = score_url("https://youtube.com.evil.example.xyz", "allow camera")
        self.assertGreaterEqual(r["score"], 60)
        self.assertEqual(r["verdict"], "BLOCK")

    def test_readme_scores_exact(self):
        self.assertEqual(score_url("https://youtube.com/watch?v=abc")["score"], 0)
        self.assertEqual(
            score_url("http://bit.ly/free",
                      "Win iPhone click allow camera")["score"], 100)
        self.assertEqual(
            score_url("https://youtube-free-gift.example.xyz")["score"], 35)
        self.assertEqual(
            score_url("https://youtube-free-gift.example.xyz",
                      "free followers - verify age, camera permission")["score"],
            95)


if __name__ == "__main__":
    unittest.main()
