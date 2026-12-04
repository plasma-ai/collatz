"""Check ordered source cones, sharp saturation, and native pole identities.

Full domain: 22 retained exact rational cone rows; source 31 at M=8,h=14;
27/31 at H=22,55,100,200 with M=1,2,3; nine native pattern graphs and
their 51 simple-cycle rows; 12 native Bellman graphs; the declared residue,
Vandermonde, dyadic-sign, minus-cycle, five-map, and translated-source tests.
All arithmetic is integer/Fraction. Python standard library and tools only.
Run from repository root: uv run --no-sync python <this file>.
Expected runtime: under one minute. No solver, network, or private input.
Finite CRT sources vary between native fixtures. No infinite realization,
universal strict-price supplier, optimal cone price, or independent tier is
checked. Proofs, not these finite tests, warrant universal author statements.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from util import congruence, cycles, potentials, saturation
from util.checks import CHECKER, check

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
FAMILIES = ((9, 8, (5, 7)), (243, 128, (251, 287)), (2187, 2048, (2363, 2491)))
WORDS = {
    9: {5: "110", 7: "101"},
    243: {251: "1110110", 287: "1101110"},
    2187: {2363: "11110111000", 2491: "11110110100"},
}


def validate_cone(row):
    m, M, h = (row[k] for k in ("m", "M", "h"))
    f = row["f"]
    z = list(map(F, row["z"]))
    check(m > 0 and M > 0 and h > 0, "positive cone domain")
    check(len(f) == h + 1 and len(z) == h, "exact row dimensions")
    check(all(isinstance(v, int) for v in f), "integer row")
    check(all(v >= 0 for v in z), "nonnegative cone coefficients")
    if "P" in row:
        P, Q, tape = row["P"], row["Q"], row["carries"]
        check(len(tape) >= M + h, "full native carry prefix")
        xs = [m]
        for c in tape[: M + h]:
            check((P * xs[-1] + c) % Q == 0, "native integer endpoint")
            xs.append((P * xs[-1] + c) // Q)
        parity = "".join(WORDS[P][c] for c in tape)
        guarded = cycles.orbit(m, len(parity))
        check(
            "".join(str(x % 2) for x in guarded[:-1]) == parity,
            "all native internal guards",
        )
        lam = [F(P, Q) ** j for j in range(M + h + 1)]
        phase = [1] * (h + 1)
        weights = [[1] * (h + 1) for _ in range(M + 1)]
        carries = [[tape[i + j] for j in range(h + 1)] for i in range(M)]
        mults = [P] * M
    else:
        p, c, Q = row["p"], row["c"], 2
        xs = cycles.orbit(m, M + h, p, c)
        es = [x % 2 for x in xs[:-1]]
        odds = [0]
        for e in es:
            odds.append(odds[-1] + e)
        lam = [F(p**o, 2**j) for j, o in enumerate(odds)]
        ss = [
            max(odds[i + j] - odds[j] - odds[i] for i in range(M + 1))
            for j in range(h + 1)
        ]
        phase = [p**s for s in ss]
        weights = [
            [p ** (ss[j] + odds[i] - odds[i + j] + odds[j]) for j in range(h + 1)]
            for i in range(M + 1)
        ]
        carries = [
            [c * es[i + j] * weights[i + 1][j] for j in range(h + 1)] for i in range(M)
        ]
        mults = [p ** es[i] for i in range(M)]
    theta = [F(x) / ell for x, ell in zip(xs, lam)]
    inj = [theta[j + 1] - theta[j] for j in range(M + h)]
    check(
        all(
            sum(z[j] * (inj[i + j] - inj[i + j + 1]) for j in range(h)) == inj[i + h]
            for i in range(M)
        ),
        "every rational cone equation",
    )
    u = [-z[0]] + [z[j - 1] - z[j] for j in range(1, h)] + [1 + z[-1]]
    up = [f[j] * phase[j] * lam[j] for j in range(h + 1)]
    alpha = sum(up)
    check(alpha > 0 and up == [alpha * v for v in u], "whole normalized row")
    check(all(sum(up[: j + 1]) <= 0 for j in range(h)), "all proper ordered prefixes")
    check(
        all(sum(a * b for a, b in zip(carry, f)) == 0 for carry in carries),
        "every actual carry equation",
    )
    W = [
        sum(f[j] * weights[i][j] * xs[i + j] for j in range(h + 1))
        for i in range(M + 1)
    ]
    check(
        all(Q * W[i + 1] == mults[i] * W[i] for i in range(M)),
        "all filtered endpoint recurrences",
    )
    check(W[0] % Q**M == 0, "integer divisibility")
    check(
        F(W[0]) == alpha * (theta[h] + sum(z[j] * inj[j] for j in range(h))),
        "terminal value retained",
    )
    A = Q**h * alpha
    B = Q**h * sum(up[j] * (theta[j] - m) for j in range(h + 1))
    check(A.denominator == B.denominator == 1, "integer full source pair")
    A, B = int(A), int(B)
    check([A, B] == row["source_pair"], "full source pair recomputed")
    content = gcd(A, B)
    check(content == row["source_content"], "whole content recomputed")
    check(
        [A // content, B // content] == row["primitive_source_pair"],
        "primitive pair recomputed",
    )
    check(A * m + B == Q**h * W[0], "original source endpoint identity")
    if row.get("c", 1) > 0:
        check(W[0] > 0 and A > 0 and B >= 0, "plus-map nonvanishing")
    return xs, lam, phase, alpha


def full_cone_exchange():
    data = json.loads((HERE / "assets/source31_exchange.json").read_text())
    rows = data["rows"]
    for row in rows:
        check(
            (row["m"], row["M"], row["h"]) == (31, 8, 14),
            "fixed source31 repair domain",
        )
        validate_cone(row)
    (A1, B1), (A2, B2) = [row["primitive_source_pair"] for row in rows]
    check(cycles.vp(A1 * B2 - A2 * B1, 2) == 22, "sharp full-cone determinant")
    eta = list(map(F, data["mixture"]))
    check(
        all(n >= 0 and n.denominator % 2 for n in eta),
        "positive odd-denominator mixture",
    )
    fs = [
        sum(eta[i] * F(rows[i]["f"][j], rows[i]["source_content"]) for i in range(2))
        for j in range(15)
    ]
    clear = lcm(*(f.denominator for f in fs))
    check(
        clear % 2 == 1 and clear == data["odd_clearing"],
        "exact odd clearing multiplier",
    )
    ints = [int(clear * f) for f in fs]
    check(ints == data["integer_row"], "full integer witness reconstructed")
    a, b = data["primitive_source_pair"]
    check((a, b) == (128491, 211083), "retained source31 unit pair")
    check(
        eta[0] * A1 + eta[1] * A2 == a and eta[0] * B1 + eta[1] * B2 == b,
        "full source exchange",
    )
    check(
        a * 31 + b == 2**22 and gcd(a, b) == 1, "unit evaluation and primitive content"
    )
    xs, _, odds, lam, _, phase, _ = saturation.phase_data(31, 8, 14)
    up = [ints[j] * phase[j] * lam[j] for j in range(15)]
    check(all(sum(up[: j + 1]) <= 0 for j in range(14)), "exchanged ordered prefixes")
    for i in range(8):
        check(
            sum(
                ints[j]
                * (xs[i + j] % 2)
                * 3
                ** (cycles.vp(phase[j], 3) + odds[i + 1] - odds[i + j + 1] + odds[j])
                for j in range(15)
            )
            == 0,
            "exchanged phase carry equation",
        )
    check(
        sum(ints[j] * phase[j] * xs[j] for j in range(15)) == clear * 2**8,
        "unprojected integer value",
    )
    check(
        ints[-1] * phase[-1] * xs[14] == data["terminal_charge"],
        "terminal source31 charge",
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    witnesses = json.loads((HERE / "assets/cone_rows.json").read_text())
    check(len(witnesses) == 22, "complete feasible witness set")
    for row in witnesses:
        validate_cone(row)
    full_cone_exchange()

    native = [
        cycles.native_case(P, Q, cs, M, offset=M)
        for P, Q, cs in FAMILIES
        for M in (1, 2, 3)
    ]
    check(sum(row["cycle_count"] for row in native) == 51, "51 exact native cycles")
    example = next(row for row in native if row["P"] == 9 and row["M"] == 2)
    mix = example["absolute_best_mixture"]
    check(
        mix["primitive_source_pair"] == [12393729, 72912917],
        "cycle mixture source pair",
    )
    check(
        F(mix["gain_over_best_single"]) == F(105705, 1889),
        "gain over all simple cycles through state",
    )

    units = []
    for m in (27, 31):
        for H in (22, 55, 100, 200):
            for M in (1, 2, 3):
                units.append(saturation.case(m, M, H - M))
    check(
        sum("primitive_source_pair" in row for row in units) == 21,
        "21 graph unit certificates",
    )
    for row in units:
        if "primitive_source_pair" in row:
            a, b = row["primitive_source_pair"]
            check(a * row["m"] + b == 2 ** row["H"], "fixed-source unit value")
    for M in (1, 2, 3):
        repair = saturation.case(31, M, 21 - M, tail=(1, 0, 1))
        check(
            repair["standing"] == "extra common phase is not the actual source phase",
            "graph repair fails at actual terminal phase",
        )
    chosen = {
        (row["m"], row["H"]): row for row in units if "primitive_source_pair" in row
    }
    for m in (27, 31):
        horizons = sorted(H for mm, H in chosen if mm == m)
        for H, K in zip(horizons, horizons[1:]):
            a, b = chosen[m, H]["primitive_source_pair"]
            aa, bb = chosen[m, K]["primitive_source_pair"]
            check(
                bb - 2 ** (K - H) * b == -m * (aa - 2 ** (K - H) * a),
                "projected telescope is zero-valued",
            )

    for P, Q, cs in FAMILIES:
        for M in (2, 3):
            for kind in ("full", "thue"):
                potentials.fixture(P, Q, cs, M, kind)
    minus = cycles.shortcut_case(5, 8, 14, 3, -1)
    check(
        any(
            r["primitive_source_pair"] == [1, -5] and r["value"] == 0
            for r in minus["rows"]
        ),
        "minus-cycle defeats positive supplier",
    )
    cycles.shortcut_case(7, 8, 14, 5, 1)
    odd = cycles.shortcut_case(2**55 - 1, 8, 14)
    check(
        any(r["primitive_source_pair"] == [1, 1] for r in odd["rows"]),
        "translated all-odd source pays m+1",
    )
    # AM-GM: the fair quarter-power factor is at least (5/4)^(1/8)>1.
    check(F(5, 4) > 1, "five-map lacks fair-reference decay")
    congruence.wrong_r_counterexample()
    congruence.rational_projective_fixtures()
    congruence.fixed_source_tests()
    congruence.synthetic_pole_tests()
    congruence.translated_all_odd()
    congruence.ordered_vandermonde_tests()
    congruence.normalized_vandermonde_test()
    congruence.dyadic_sign_suffix_test()
    return CHECKER.finish()


if __name__ == "__main__":
    sys.exit(main())
