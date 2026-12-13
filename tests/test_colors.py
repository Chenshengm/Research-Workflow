"""Run from the repository root with python -m unittest discover -s tests."""

import csv
import unittest
from pathlib import Path

from analysis.visualize import tangerine_sea as ts


class PaletteTest(unittest.TestCase):
    def test_roles(self):
        self.assertEqual(len(set(ts.FULL)), 35)
        self.assertEqual(len(set(ts.TEN)), 10)
        self.assertTrue(set(ts.TEN) <= set(ts.FULL))
        self.assertEqual(ts.FILLS[:2], ("#7BCEC5", "#F5AF82"))
        self.assertEqual(ts.TEN[-3:], (*ts.LINES[:2], ts.INK))
        self.assertEqual(len(ts.MARKERS), len(ts.FILLS))
        self.assertEqual(ts.LINES[2:], tuple(ts.EDGES[i] for i in (2, 3, 0, 4, 1)))

    def test_assets(self):
        root = Path(ts.__file__).parent / "palettes"
        picker = (root / "picker.html").read_text(encoding="utf-8")
        for name, values in (("compact", ts.TEN), ("full", ts.FULL)):
            card = (root / (name + ".svg")).read_text(encoding="utf-8")
            with (root / (name + ".csv")).open(encoding="utf-8-sig", newline="") as fp:
                entries = list(csv.DictReader(fp))
            self.assertEqual(len(entries), len(values))
            for entry, color in zip(entries, values):
                self.assertEqual(color, entry["HEX"])
                self.assertEqual(bytes.fromhex(color[1:]), bytes(int(entry[k]) for k in "RGB"))
                self.assertIn(color, card)
                self.assertIn(f'data-hex="{color}"', picker)
