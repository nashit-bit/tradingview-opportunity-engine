import unittest
import json
from pathlib import Path
from decimal import Decimal as D
from audit_demo import Bar, full_bars, find_touch, reaction_race, excursions, reconcile, run_demo


def bar(t, high, low, close):
    return Bar(t, D(str(high)), D(str(low)), D(str(close)))


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.bars = [bar(0, 105, 95, 100), bar(60, 103, 101, 102),
                     bar(120, 102, 99, 101), bar(180, 104, 100, 103)]

    def test_partial_alert_bar_excluded(self):
        self.assertEqual([b.start for b in full_bars(self.bars, 30, 240)], [60, 120, 180])

    def test_partial_end_bar_excluded(self):
        self.assertEqual([b.start for b in full_bars(self.bars, 60, 220)], [60, 120])

    def test_touch_close_not_zone_fill(self):
        t = find_touch(self.bars, 30, D("99"), D("100"), 240)
        self.assertEqual((t["start"], t["close"]), (120, "101"))

    def test_complete_no_contact(self):
        self.assertEqual(find_touch(self.bars, 60, D("90"), D("91"), 240)["status"], "no_observed_touch")

    def test_no_contact_with_gap(self):
        self.assertEqual(find_touch(self.bars[2:], 60, D("90"), D("91"), 240)["status"], "unknown_gap")

    def test_gap_before_contact(self):
        self.assertTrue(find_touch(self.bars[2:], 60, D("99"), D("100"), 240)["preceding_gap"])

    def test_touch_candle_excluded(self):
        self.assertEqual(reaction_race(self.bars, 180, 240, D("101"), D("2"), "LONG"), "favorable_first")

    def test_short_reverses_direction(self):
        self.assertEqual(reaction_race(self.bars, 180, 240, D("101"), D("2"), "SHORT"), "adverse_first")

    def test_both_in_one_bar(self):
        self.assertEqual(reaction_race([bar(60, 103, 97, 100)],60,120,D("100"),D("2"),"LONG"), "ambiguous_same_bar")

    def test_missing_before_resolution(self):
        self.assertEqual(reaction_race(self.bars[2:],60,240,D("101"),D("2"),"LONG"), "gap")

    def test_neither(self):
        self.assertEqual(reaction_race(self.bars,60,240,D("100"),D("10"),"LONG"), "neither")

    def test_excursions(self):
        r = excursions(self.bars, 60, 240, D("101"), "LONG")
        self.assertEqual((r["favorable"], r["adverse"], r["complete"]), ("3", "2", True))

    def test_incomplete_excursions(self):
        r = excursions(self.bars[2:], 60, 240, D("101"), "SHORT")
        self.assertEqual((r["favorable"], r["adverse"], r["complete"]), ("2", "3", False))

    def test_empty_excursions(self):
        self.assertIsNone(excursions([], 60, 240, D("101"), "LONG")["favorable"])

    def test_unsorted_rejected(self):
        with self.assertRaises(ValueError):
            full_bars(list(reversed(self.bars)), 60, 240)

    def test_invalid_ohlc_rejected(self):
        with self.assertRaises(ValueError):
            full_bars([bar(60, 100, 99, 110)], 60, 120)

    def test_invalid_zone_rejected(self):
        with self.assertRaises(ValueError):
            find_touch(self.bars,60,D("110"),D("100"),240)

    def test_zero_threshold_rejected(self):
        with self.assertRaises(ValueError):
            reaction_race(self.bars,60,240,D("100"),D("0"),"LONG")

    def test_timeout_can_be_saved(self):
        r = reconcile([("a","timeout"),("b","success"),("c","timeout")], ["a","a","b"])
        self.assertEqual((r["unique_persisted"], r["missing"], r["timeout_but_persisted"]), (2, ["c"], 1))

    def test_duplicate_export_ids_rejected(self):
        with self.assertRaises(ValueError):
            reconcile([("a","timeout"),("a","success")],["a"])

    def test_reproducible_demo(self):
        self.assertEqual(run_demo(), run_demo())
        self.assertEqual(run_demo(), json.loads((Path(__file__).parents[1]/"docs"/"demo-output.json").read_text()))


if __name__ == "__main__":
    unittest.main()
