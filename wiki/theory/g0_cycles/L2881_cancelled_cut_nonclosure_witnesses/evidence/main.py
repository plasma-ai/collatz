"""Replay the cancelled-cut counterexamples and native controls exactly.

Checks all ten chords of each retained prime-conductor witness, primality
by trial division, ordinary nondivisibility, the conductor-1805 repair,
and native-forcing controls. Run from the repository root with:
uv run --no-sync python wiki/theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/evidence/main.py

Requires repository tools and gmpy2. Takes a few seconds; no files are written.
Uses the retained L2880 implementation, without reading cached outputs.
"""

from __future__ import annotations

import sys
from pathlib import Path

helper_dir = (
    Path(__file__).resolve().parents[2]
    / "L2880_fixed_block_cut_compression"
    / "evidence"
    / "util"
)
sys.path.insert(0, str(helper_dir))

from checking import CHECKER, require
from construction import deflated_all, deflated_cut
from sign_cut import allcuts, controls
from validation import validate_witnesses

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    witnesses = validate_witnesses()
    require(len(witnesses) == 2, "two prime-conductor witnesses")
    word = (1, 1, 2, 4, 3)
    original = allcuts(word)
    require(len(original) == 10 and all(row["pass"] for row in original))
    reduced = deflated_cut(word, 0, 3)
    require(not reduced["pass"])
    require(reduced["levels"][0]["gcd"] == [19, 19])
    require(reduced["levels"][-1]["modulus"] == 95)
    require(reduced["levels"][-1]["lhs"] == 1)
    require(reduced["levels"][-1]["rhs"] == -1)
    native = deflated_cut(word, 0, 3, c=19)
    require(native["pass"] and native["levels"][-1]["modulus"] == 5)
    for row in controls()["cycles"]:
        repaired = deflated_all(tuple(row["word"]), row["b"], row["c"])
        require(all(chord["pass"] for chord in repaired), row["name"])
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
