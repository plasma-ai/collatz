"""Reproduce the finite first tests of full-content Hankel surplus.

From the repository root:
    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/verify/hankel_scope/produce.py

The full calculation uses orders 2--100 for each of the three explicitly
defined prefixes below. It imports the owning evidence's exact Tape helper,
which uses python-flint; it is not an independent arithmetic implementation.
Normally finishes in about ten seconds. JSON goes to stdout, progress to
stderr; no files are written. This is a discovery probe, not an evidence
entry point or a test of an asymptotic assertion.
"""

import json
import sys
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(EVIDENCE))

from util.recurrence_defects import sparse_word
from util.return_minors import Tape


def blocks(depths):
    return [bit for depth in depths for bit in [1] * depth + [0]]


def main():
    sources = {
        "sparse": sparse_word(400)[0],
        "thue_morse_p5": blocks(2 + k.bit_count() % 2 for k in range(130)),
        "increasing_gaps_p5": [
            bit for k in range(1, 20) for bit in [1, 1, 0] * k + [1, 1, 1, 0]
        ],
    }
    rows = []
    for name, word in sources.items():
        tape = Tape(word)
        for order in range(2, 101):
            result = tape.minor(list(range(order)), list(range(order)))
            row = {"source": name, "s": order, "zero": result["zero"]}
            if not result["zero"]:
                row.update({
                    key: result[key]
                    for key in ("A", "B", "M", "mu", "g_v2", "h_bits", "ell", "exact")
                })
                row["displayed_surplus_lower"] = result["M"] - result["h_bits"]
            rows.append(row)
        nontrivial = sum(row["source"] == name and not row["zero"] for row in rows)
        print(f"{name}: orders 2--100, {nontrivial} nontrivial forms", file=sys.stderr, flush=True)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
