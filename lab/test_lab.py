"""在仓库根目录运行：python3 -m unittest discover -s lab -v"""

import unittest
from itertools import product

from alpha import Region, evaluate
from cer import compare, distance
from wall import calibrate


class WallTests(unittest.TestCase):
    def test_margin_changes_sign(self):
        spans = (212, 786, 457)
        self.assertEqual(calibrate(spans, 1395), (203, 754, 438))
        self.assertEqual(calibrate(spans, 1395, locked=[1]), (193, 786, 416))

    def test_length_and_locked_width_are_conserved(self):
        for left, door, right in product(range(1, 6), repeat=3):
            for extra in range(12):
                spans = left, door, right
                result = calibrate(spans, door + extra, locked=[1])
                self.assertEqual(result[1], door)
                self.assertEqual(sum(result), door + extra)
                self.assertGreaterEqual(min(result), 0)

    def test_ties_and_zero_width(self):
        self.assertEqual(calibrate((1, 1, 1, 0), 5), (2, 2, 1, 0))
        self.assertEqual(calibrate((0, 7), 7, locked=[1]), (0, 7))

    def test_multiple_openings(self):
        self.assertEqual(calibrate((2, 4, 3, 6, 5), 30, locked=[1, 3]), (4, 4, 6, 6, 10))

    def test_rejects_impossible_or_invalid_geometry(self):
        for parts, length, locks in [((5,), 4, [0]), ((0,), 1, []),
                                     ((1,), 1, [-1]), ((-1,), 1, []), ((), 1, [])]:
            with self.subTest(parts=parts), self.assertRaises(ValueError):
                calibrate(parts, length, locked=locks)


class AlphaTests(unittest.TestCase):
    def test_global_improvement_can_hide_edge_regression(self):
        truth = [1.0] * 6 + [0.25, 0.75]
        a = evaluate(truth, [0.90] * 6 + [0.26, 0.74])
        b = evaluate(truth, [0.99] * 6 + [0.35, 0.65])
        self.assertAlmostEqual(a["all"].mae, 0.0775)
        self.assertAlmostEqual(b["all"].mae, 0.0325)
        self.assertGreater(b["translucent"].mae, a["translucent"].mae)

    def test_region_comes_from_truth_and_missing_is_not_perfect(self):
        scores = evaluate(iter([0.0, 0.75]), iter([1.0, 1.0]))
        self.assertEqual(scores["translucent"], Region(1, 0.25))
        self.assertEqual(scores["background"], Region(1, 1.0))
        self.assertEqual(scores["opaque"], Region(0, None))

    def test_invalid_alpha_and_mismatched_arrays(self):
        for x, y in [([], []), ([0], []), ([0], [1.2]), ([float("nan")], [1])]:
            with self.subTest(x=x, y=y), self.assertRaises(ValueError):
                evaluate(x, y)


class SpeechTests(unittest.TestCase):
    def test_operations(self):
        for a, b, n in [("桌", "桌", 0), ("", "桌", 1), ("木纹", "木文", 1),
                        ("客厅", "客", 1), ("a b", "ab", 1), ("kitten", "sitting", 3)]:
            self.assertEqual(distance(a, b), n)
            self.assertEqual(distance(b, a), n)

    def test_aggregation(self):
        result = compare([("木纹", "木文"), ("请把客厅的落地灯调暗", "请把客厅的落地灯调暗")])
        self.assertAlmostEqual(result.corpus_cer, 1 / 12)
        self.assertAlmostEqual(result.mean_utterance_cer, 0.25)

    def test_do_not_align_across_utterances(self):
        self.assertEqual(compare([("甲", ""), ("乙", "甲乙")]).edits, 2)
        self.assertEqual(compare([("灯", "灯灯灯")]).corpus_cer, 2.0)

    def test_empty_corpus_or_reference(self):
        for pairs in [[], [("", "你好")]]:
            with self.assertRaises(ValueError):
                compare(pairs)


if __name__ == "__main__":
    unittest.main()
