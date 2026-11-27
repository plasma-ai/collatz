"""Replay the finite gap, canonical-direction and prefix-quadratic tests.

Default: all documented cases, using exact integers, Fractions, Flint and
SymPy. Floating logarithms describe results but never decide a check.
Expected runtime: a few minutes, depending on the host. No cofinal H1
supplier, cluster selector or integer realization of a formal word is checked.
Run from the repository root with uv run --no-sync python and this file path.
"""

import contextlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import gaps
import crosscuts
import direct
import clusters


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--suite", choices=("all", "contact", "direct", "clusters"), default="all")
    args = parser.parse_args()
    checker = Checker(quiet=True)
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    cases = json.loads((HERE / "assets" / "witnesses.json").read_text())
    records = {}

    def run(name, function, *values):
        print("Checking", name, flush=True)
        captured = io.StringIO()
        with contextlib.redirect_stdout(captured):
            result = function(*values)
        text = captured.getvalue()
        (output / f"{name}.jsonl").write_text(text)
        records[name] = [json.loads(line) for line in text.splitlines() if line.strip()]
        if not checker.check(name + " executed", bool(records[name]) and result in (None, 0)):
            raise AssertionError(name)

    if args.suite in ("all", "contact"):
        for mode in ("audit", "paired", "alternating", "critical", "plateau"):
            run("gaps_" + mode, gaps.main, mode)
        for mode in ("control", "paired", "alternating", "critical", "actual"):
            run("crosscuts_" + mode, crosscuts.main, mode)
        checker.check("gap guards ran", gaps.CHECKER.passed)
        checker.check("canonical guards ran", crosscuts.CHECKER.passed)
    if args.suite in ("all", "direct"):
        for mode in ("checks", "actual", "formal", "controls"):
            run("direct_" + mode, getattr(direct, mode))
        checker.check("direct guards ran", direct.CHECKER.passed)
    if args.suite in ("all", "clusters"):
        run("clusters", clusters.main)
        checker.check("cluster guards ran", clusters.CHECKER.passed)

    for sample in cases:
        name = sample["suite"]
        if name not in records:
            continue
        matches = [row for row in records[name]
                   if all(row.get(k) == v for k, v in sample["input"].items())]
        checker.check(name + " witness located uniquely", len(matches) == 1)
        if len(matches) == 1:
            checker.check(name + " exact witness outcome",
                          all(matches[0].get(k) == v for k, v in sample["expected"].items()))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
