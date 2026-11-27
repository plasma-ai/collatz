"""Exact finite evidence for completion budgets and future guards.

From the repository root:
uv run --no-sync python -O <this evidence/main.py>
Full default: eight exact windows, complete inverse banks through 32,
fourteen full future profiles, and the formal size/parity control.
Uses integers/Fraction, local assets and the retained pole evidence.
No finite result asserts a cofinal supplier or an infinite integer realizer.
"""

import contextlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import projective_windows
import inverse_budget
import pole_guards
import formal_control


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    config = json.loads((HERE / "assets/first_tests.json").read_text())
    expected = {
        "sources": [1173343695007, 938243579647],
        "cuts": [[27, 23], [35, 31], [45, 41], [64, 60],
                 [98, 94], [137, 133], [169, 165], [27, 24]],
        "inverse_horizon": 32, "pole_parameters": [2, 6, 13, 54, 100, 270, 430],
        "binary_lift": 37, "post_guard_search": 512, "source_cap": "9/10",
        "output_depth_cap": 15, "formal_exponent": 4304,
    }
    if not checker.check("exact input domain and coverage", config == expected):
        return checker.finish()
    for name, module in (("eight original-source capped reset windows", projective_windows),
                         ("complete inverse banks through length 32", inverse_budget),
                         ("fourteen ordinary full-depth guard tests", pole_guards),
                         ("formal completion and size control", formal_control)):
        try:
            with contextlib.redirect_stdout(io.StringIO()) as log:
                module.main(config, output)
            (output / (module.__name__ + ".txt")).write_text(log.getvalue())
        except Exception as exc:
            checker.check(name, False, repr(exc))
            return checker.finish()
        checker.check(name, True)
    windows = json.loads((output / "projective_windows.json").read_text())
    checker.check("cycle clocks and eight covered windows",
                  windows["cycle_entries"] == [182, 253] and len(windows["windows"]) == 8)
    checker.check("only two infinite-slope infima",
                  [r["t"] for r in windows["windows"] if not r["infimum_attained"]] == [137, 169])
    inverse = json.loads((output / "inverse_budget_first_test.json").read_text())["results"]
    pins = json.loads((HERE / "assets/inverse_words.json").read_text())
    recomputed = [{"t": r["t"], "r": r["old_r"], "source": r["inverse"]["source"],
                   "word": r["inverse"]["word"], "multiplier": r["inverse"]["multiplier"],
                   "accepted": r["accepted"], "nodes": r["inverse"]["nodes"]} for r in inverse]
    checker.check("retained inverse sources, words and exhaustive node counts", pins == recomputed)
    checker.check("seven affordable banks and six strict multiplier improvements",
                  sum(r["accepted"] for r in inverse) == 7
                  and sum(r["cheaper_than_original"] for r in inverse) == 6)
    failed = [r for r in inverse if not r["accepted"]]
    xs, _ = projective_windows.orbit(config["sources"][0])
    ys, _ = projective_windows.orbit(config["sources"][1])
    row = windows["windows"][2]
    a = projective_windows.F(row["source_cap_9_10"]["slope"])
    known_word = "".join(str(x % 2) for x, _ in ys[:41])
    y = config["sources"][1]
    for bit in known_word:
        if not checker.check("literal known-word branch", y % 2 == int(bit)):
            return checker.finish()
        y = projective_windows.step(y)
    checker.check("length-41 repair of the unique short-bank failure",
                  len(failed) == 1 and failed[0]["t"] == 45 and len(known_word) == 41
                  and y == failed[0]["endpoint"]
                  and a * xs[45][1] / ys[41][1] <= projective_windows.F(9, 10))
    checker.check("imported pole checks retained every failed obligation",
                  pole_guards.pole.CHECKER.finish() == 0)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
