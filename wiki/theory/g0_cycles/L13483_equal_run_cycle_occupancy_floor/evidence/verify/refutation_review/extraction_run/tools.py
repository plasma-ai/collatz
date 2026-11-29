"""Minimal stand-in for the repository's tools module (grader's shim).

Used only to run the extracted subject/evidence/main.py outside the frozen
checkout, so that its output can be compared with the checkout's run.
"""

import argparse


def evidence_parser(description):
    """Return a parser with the --quick flag."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--quick", action="store_true")
    return parser


class Checker:
    """Record named checks and print them as the frozen run does."""

    def __init__(self):
        self.failed = 0
        self.count = 0

    def check(self, label, ok, detail=""):
        self.count += 1
        if ok:
            print(f"  [ok] {label}")
        else:
            self.failed += 1
            print(f"  [FAIL] {label}: {detail}")

    def finish(self):
        if self.failed:
            print(f"{self.failed} OF {self.count} CHECKS FAIL")
            return 1
        print(f"ALL CHECKS PASS ({self.count} checks)")
        return 0
