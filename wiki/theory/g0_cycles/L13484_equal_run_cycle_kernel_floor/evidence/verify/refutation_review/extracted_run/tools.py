"""Grader's stand-in for the repository helper the evidence imports.

It lets the extracted evidence/main.py run without any repository code, so
that its check lines can be compared with those of the frozen checkout.
"""

import argparse


class Checker:
    def __init__(self) -> None:
        self.failed = 0
        self.total = 0

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.total += 1
        if ok:
            print(f"  [ok] {name}")
        else:
            self.failed += 1
            print(f"  [FAIL] {name}: {detail}")

    def finish(self) -> int:
        if self.failed:
            print(f"{self.failed} OF {self.total} CHECKS FAILED")
            return 1
        print(f"ALL CHECKS PASS ({self.total} checks)")
        return 0


def evidence_parser(description: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--quick", action="store_true")
    return parser
