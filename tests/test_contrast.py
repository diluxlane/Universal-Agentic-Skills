"""Tests for scripts/contrast.py. Standard library only."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import contrast  # noqa: E402


class TestContrast(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(contrast.contrast_ratio("#000000", "#ffffff"), 21.0, places=4)

    def test_equal_colours_is_1(self):
        self.assertAlmostEqual(contrast.contrast_ratio("#3366cc", "#3366cc"), 1.0, places=6)

    def test_order_does_not_change_ratio(self):
        a = contrast.contrast_ratio("#777777", "#ffffff")
        b = contrast.contrast_ratio("#ffffff", "#777777")
        self.assertAlmostEqual(a, b, places=10)

    def test_short_hex_expands(self):
        self.assertEqual(contrast.parse_hex("#fff"), (255, 255, 255))
        self.assertEqual(contrast.parse_hex("000"), (0, 0, 0))

    def test_near_threshold_uses_unrounded_value(self):
        # 4.48:1 fails AA for normal text; rounding to 4.5 would wrongly pass it.
        r = contrast.report("#777777", "#ffffff")
        self.assertFalse(r["aa_normal"])
        self.assertTrue(r["aa_large"])
        self.assertAlmostEqual(r["ratio"], 4.48, places=2)

    def test_invalid_string_raises(self):
        for bad in ("", "#12", "#12345", "gggggg", "#zzzzzz", "rgb(0,0,0)"):
            with self.assertRaises(ValueError):
                contrast.parse_hex(bad)

    def test_non_string_raises(self):
        for bad in (None, 123, b"#fff", ["#fff"]):
            with self.assertRaises(ValueError):
                contrast.parse_hex(bad)

    def test_aaa_thresholds(self):
        r = contrast.report("#000000", "#ffffff")
        self.assertTrue(r["aaa_normal"] and r["aaa_large"])
        r2 = contrast.report("#595959", "#ffffff")  # 7.0:1 boundary
        self.assertTrue(r2["aaa_normal"])

    def test_report_states_scope_limit(self):
        self.assertIn("not WCAG conformance", contrast.report("#000", "#fff")["note"])


if __name__ == "__main__":
    unittest.main()
