"""Rebuild complete TM pencils, primitive prices and prime-face checks.

Default: 108 parameter records (repeated witnesses intentional), including
orders 2,4,8,16; shifted starts; phase exponents; and 24 all-start order-two
examples. Rebuilds every determinant and full coefficient gcd, checks an
extra interpolation point, and independently replays literal original banks
and source values at two precisions. Also exhausts 240 small permutation
problems and checks signed/multiplier controls. Exact Python/python-flint
arithmetic; floats only describe logarithms. Runtime: about ten minutes.
--quick uses orders 2,4 in the main grid and starts 1..4 in the local test.
Finite checks support the written proof, not an extrapolation or L527.
Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/main.py
All obligations remain active under python -O; products go to output/.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import deformation as gd
from literal import literal_source
from literal_checks import literal_anchors, tropical_test


def main():
    """Check the full named grid, with exact reusable polynomial construction."""
    args = evidence_parser(__doc__).parse_args()
    cache, rows = {}, []

    def get(n, a, p, ell, gamma=0):
        key = (n, a, p, ell, gamma)
        if key not in cache:
            cache[key] = gd.run(*key)
            print(f"checked N={n}, a={a}, p={p}, ell={ell}, gamma={gamma}", flush=True)
        rows.append(cache[key])
        return cache[key]

    guards = gd.guards()
    half_powers = (-2, 1, 2, 4, 6, 7, 8, 9, 10, 12)
    pairs = [(-5 * w, 4 * w) for w in half_powers]
    pairs += [(-37, 31), (-39, 31), (-40, 31), (-39, 32), (-40, 33)]
    for p, ell in pairs:
        for n in (2, 4) if args.quick else (2, 4, 8, 16):
            get(n, 1, p, ell)
    for gamma in (-2, -1, 1, 2):
        for n in (2, 4) if args.quick else (2, 4, 8):
            get(n, 1, -40, 32, gamma)
    for p, ell in ((-35, 28), (-40, 32), (-45, 36), (-50, 40), (-37, 31), (-39, 31)):
        for n in (2, 4):
            get(n, 2, p, ell)
    for a in range(1, 5 if args.quick else 9):
        e = [gd.eps(a + i) for i in range(3)]
        curvature = e[0] - 2 * e[1] + e[2]
        gd.check(curvature in (-2, -1, 1, 2), "no constant TM triple")
        plain = get(2, a, -40, 32)
        gd.check(
            plain["H"] == 40 * a * a + 214 * a + 236 + min(e[0] + e[2], 2 * e[1]),
            "critical source order",
        )
        gd.check(plain["k3"] == -100 * a - 93, "critical three coefficient face")
        gd.check(
            plain["leading_three_exponent"] == 32 * a * a + 132 * a + 99,
            "critical primitive slope",
        )
        if a >= 3:
            gd.check(not plain["positive_gain"], "critical shifted ceiling")
        adaptive = get(2, a, -40 - curvature, 32 + curvature)
        gd.check(
            adaptive["H"] == 40 * a * a + 224 * a + 264 + e[0] + e[2],
            "adaptive source order",
        )
        gd.check(
            adaptive["leading_three_exponent"]
            == 32 * a * a + 138 * a + 112 - min(curvature, 0),
            "adaptive primitive slope",
        )
        if a >= 4:
            gd.check(not adaptive["positive_gain"], "adaptive shifted ceiling")
        phase = get(2, a, -40, 32, 1)
        gd.check(
            phase["primitive_coefficients"] == adaptive["primitive_coefficients"],
            "projective phase identity",
        )
        if a == 2:
            gd.check(
                adaptive["odd_content"] == "55", "nontrivial full odd content example"
            )
    gd.check(len(rows) == (62 if args.quick else 108), "parameter coverage")

    last = max(row["a"] + 2 * row["N"] - 2 for row in rows)
    alpha = literal_anchors(last)
    gd.check(alpha == gd.heads(last), "every literal bank equals grouped head")
    gd.check(
        literal_anchors(last, eta=-1) == [-x for x in alpha],
        "sign reflects original heads",
    )
    literal_anchors(min(last, 7), multiplier=5)
    bits = max(row["H"] for row in rows) + 1024
    sources = {bits: literal_source(bits), bits + 257: literal_source(bits + 257)}
    gd.check(
        sources[bits + 257] % (1 << bits) == sources[bits], "literal source cutoffs"
    )
    for row in rows:
        coeff = list(map(int, row["primitive_coefficients"]))
        gd.check(math.gcd(*coeff) == 1, "replay full coefficient gcd")
        norm = sum(map(abs, coeff))
        gd.check((norm < (1 << row["H"])) == row["positive_gain"], "exact gain sign")
        for precision, rho in sources.items():
            value = gd.sh.evalmod(gd.sh.Poly(coeff), rho, 1 << precision)
            gd.check(
                value and gd.sh.valuation(value, 2) == row["H"],
                "literal determinant valuation",
            )
        gd.check(
            norm >= 3 ** row["leading_three_exponent"],
            "paid primitive coefficient bound",
        )
        if (
            row["gamma"] == 0
            and 0 < row["ell"] < 32
            and 4 * row["p"] == -5 * row["ell"]
            and row["N"] >= 16
        ):
            gd.check(norm > (1 << row["H"]), "uniform subcritical bound at threshold")
    gd.check(3**12 > 2**19, "exact rational logarithm bound")
    gd.check(-20 * 16 * 16 + 303 * 16 + 89 < 0, "uniform order threshold")
    gd.check(-128 * 3 * 3 + 60 * 3 + 963 < 0, "critical start threshold")
    gd.check(-64 * 4 * 4 + 33 * 4 + 532 < 0, "adaptive start threshold")
    tropical = tropical_test()
    gd.check(tropical == 240, "permutation coverage")
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "pencils.json").write_text(
        json.dumps(
            {
                "guards": guards,
                "rows": rows,
                "permutation_cases": tropical,
                "literal_source_bits": list(sources),
            },
            indent=2,
        )
        + "\n"
    )
    return gd.gp.checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
