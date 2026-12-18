#!/usr/bin/env python3
"""Checks for margin.py. Run: python3 test_margin.py"""
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name("margin.py")
EXAMPLE = ["--price", "29.90", "--cost", "8", "--pay-pct", "2.1", "--pay-fixed", "0.30",
           "--compliance", "0.30", "--return-rate", "10", "--return-loss", "20"]


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


def value(out, label):
    for line in out.splitlines():
        if line.startswith(label):
            return line[len(label):].strip()
    raise AssertionError(f"{label!r} not in output:\n{out}")


class MarginTest(unittest.TestCase):
    def test_margin_md_example(self):
        r = run(*EXAMPLE)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(value(r.stdout, "Contribution before ads"), "13.90")
        self.assertEqual(value(r.stdout, "Break-even CPA"), "13.90")
        self.assertEqual(value(r.stdout, "Break-even ROAS (gross)"), "2.15")

    def test_cpa_is_after_fixed_costs(self):
        r = run(*EXAMPLE, "--monthly-fixed", "60", "--orders", "100")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(value(r.stdout, "Fixed costs per order"), "-0.60")
        self.assertEqual(value(r.stdout, "Contribution after fixed costs"), "13.30")
        self.assertEqual(value(r.stdout, "Break-even CPA"), "13.30")

    def test_monthly_fixed_needs_orders(self):
        for extra in ([], ["--orders", "0"], ["--orders", "-5"]):
            with self.subTest(extra=extra):
                r = run(*EXAMPLE, "--monthly-fixed", "60", *extra)
                self.assertEqual(r.returncode, 2)
                self.assertIn("--monthly-fixed needs --orders", r.stderr)
                self.assertNotIn("Break-even CPA", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
