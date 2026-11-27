"""First test: a block raises the rational denominator and also the A price."""

import json
from fractions import Fraction
from pathlib import Path

from util import boundary
from util.boundary import require

from .nonlinear import basis

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def main():
    out = []
    code = [i.bit_count() % 2 for i in range(128)]
    a, b = (243, 128)
    for block in (2, 4, 8):
        seq = [
            sum(
                (
                    code[block * j + i] * a ** (block - 1 - i) * b**i
                    for i in range(block)
                )
            )
            for j in range(128 // block)
        ]
        m = len(seq)
        d = (85 * m + 99) // 100
        rows = basis(seq, d, 1)
        norms = []
        require(seq[0] > 0, "seq[0] > 0")
        for A, B in rows:
            s = next((i for i, v in enumerate(B) if v))
            require(A[s] == -seq[0] * B[s], "A[s] == -seq[0] * B[s]")
            C = max(sum(map(abs, A)), sum(map(abs, B)))
            require(C >= seq[0], "C >= seq[0]")
            norms.append(C)
        out.append(
            {
                "block": block,
                "m": m,
                "d": d,
                "denominator": a**block,
                "first_digit": seq[0],
                "min_norm": min(norms),
                "forced_norm_at_least": seq[0],
                "first_digit_squared_over_denominator": str(
                    Fraction(seq[0] ** 2, a**block)
                ),
            }
        )
    (HERE / "block_cost.json").write_text(json.dumps(out, indent=2) + "\n")
