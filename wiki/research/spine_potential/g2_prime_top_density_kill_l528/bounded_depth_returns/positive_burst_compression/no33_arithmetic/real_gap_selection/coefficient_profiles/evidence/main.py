"""Exact evidence for coefficient profiles, original prices, and periodic rows.

Checks the finite clauses and counterexamples accompanying L9974--L9982.
Default coverage: 24 period-two, 48 period-three, six undivided period-four,
12 main profile and 42 cross-phase profile cases; ten literal coefficient-body
witnesses; the unchanged center module; charged point recovery and zero-pair
families; original-prefix and finite-tail comparisons; boundary and cycle controls.
Uses integer/rational arithmetic and python-flint with one thread. Successful
full modular rank is used only as a lower certificate for rational rank.
Every mathematical guard survives python -O. Dependencies: python-flint, tools.
Run from the repository root: uv run --no-sync python <this path>.
Expected runtime: a few minutes under a 4 GiB ceiling. No files are written.
Finite checks do not prove a uniform height/span bound, the infinite statements,
or L528. The proofs and all remaining gaps are on the mathematical owner pages.
"""

from __future__ import annotations

import itertools
import json
import math
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

from flint import ctx, fmpz_mat, fmpz_poly as P, nmod_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from core import (
    BASE,
    E_V,
    ONE,
    ZERO,
    boundary,
    center_bits,
    degree,
    delta,
    evaluate,
    full_pair,
    height,
    integer_T,
    mono,
    ordY,
    phi_bits,
    poly_kernel_ok,
    require,
    words,
)
from consumer import check as consumer_check
from fixture import run as fixture_run
from periodic import construct, original_columns, prefix_data, run as periodic_run
from point import L, base, depth, price, recover
from prices import profile
from profile_body import body as profile_body, valuation
from sparse import body, coefficient_rows

ctx.threads = 1
PRIME = 2**61 - 1


def asset(name):
    return json.loads((HERE / "assets" / name).read_text())


def polys(rows):
    return [[P(p) for p in row] for row in rows]


def require_margin(precision, magnitude, floor):
    require(magnitude > 0, "Positive priced magnitude")
    if floor >= 0:
        require(magnitude * 2**floor < 2**precision, "Strict integer surplus")
    else:
        require(magnitude < 2 ** (precision - floor), "Strict negative surplus floor")


def point_recovery():
    for k in (8, 2**64):
        recovered, _ = recover([[P([2 * k]), ONE, ZERO], [P([k]), ZERO, ONE]])
        for row in recovered:
            x, y, z = (int(p[0]) for p in row)
            require(x == k * (2 * y + z), "Actual expensive-lift equation")
            require(z % 2 == 0 or abs(x) >= k, "Unavoidable odd-direction lift price")
    for n in (4, 6, 10, 16):
        bits = [0] * (9 * n + 2)
        ph = phi_bits(n, bits)
        for r in (2, 3):
            basis = [base(n, j) for j in range(r)]
            rows = [basis[0]] + [
                [mono(1) * a + L * b for a, b in zip(basis[0], row)]
                for row in basis[1:]
            ]
            require(all(poly_kernel_ok(n, ph, row) for row in rows), "Input equations")
            require(
                fmpz_mat([evaluate(row) for row in rows]).rank() == 1, "Point defect"
            )
            recovered, _ = recover(rows)
            require(
                all(poly_kernel_ok(n, ph, row) for row in recovered),
                "Recovered equations",
            )
            require(
                fmpz_mat(
                    [full_pair(n, evaluate(row), bits) for row in recovered]
                ).rank()
                == 2,
                "Original pairs for this masked family",
            )
            require(price(n, recovered) > 0, "Recovered complete price")
        if n >= 5:
            a, b = 2 ** (24 * n + 7), 3 ** (16 * n + 5)
            rows = []
            for j in range(3):
                w = depth(n, j)
                require(
                    poly_kernel_ok(n, ph, w, range(n + 1)),
                    "Depth-two Gaussian equations",
                )
                row = [b * x - a * y for x, y in zip([ZERO] + w, w + [ZERO])]
                require(poly_kernel_ok(n, ph, row), "Zero-fibre equations")
                require(
                    full_pair(n, evaluate(row), bits) == (0, 0),
                    "Literal zero original pair",
                )
                rows.append(row)
            require(
                fmpz_mat([evaluate(row) for row in rows]).rank() == 3,
                "Three point directions",
            )
            require(price(n, rows) > 0, "Zero-pair family still paid")


def periodic_families():
    count = 0
    for n in (2, 3, 4, 7, 10, 16):
        for period in itertools.product((0, 1), repeat=2):
            data = periodic_run(n, period, Mfactor=8)
            require(data["strict_surplus"] > 0, "Paid period-two original rectangle")
            count += 1
    require(count == 24, "Complete period-two input grid")
    count = 0
    for n in (1, 2, 4, 7, 8, 12):
        for period in itertools.product((0, 1), repeat=3):
            data = periodic_run(n, period)
            require(
                n < 7 or data["strict_surplus"] > 0,
                "Paid period-three larger rectangle",
            )
            count += 1
    require(count == 48, "Complete period-three input grid")
    for n in (4, 8):
        for period in ((0, 0, 0, 1), (0, 1, 0, 1), (1, 1, 1, 1)):
            data = periodic_run(n, period)
            require(
                data["strict_surplus"] < 0, "Undivided canonical period-four failure"
            )


def profile_families():
    expected = {
        (4, 4): (396, -3721, 396),
        (4, 7): (212, -3938, 212),
        (4, 9): (86, -4090, 86),
        (4, 10): (24, -4165, 27),
        (8, 9): (176, -16030, 184),
        (8, 10): (-46, -16302, -31),
    }
    for (n, p), (ternary, quinary, gcd_price) in expected.items():
        a, b = profile(n, p, 3), profile(n, p, 5)
        require(a["min_strict_surplus"] == ternary, "Exact native-three fixture price")
        require(b["min_strict_surplus"] == quinary, "Exact native-five fixture price")
        require(
            a["min_after_full_gcd"] == gcd_price, "Separately charged complete pair gcd"
        )
    periods = list(itertools.product((0, 1), repeat=4)) + [
        (0, 0, 1, 0, 1),
        (1, 0, 0, 1, 0, 1),
        (0, 1, 1, 0, 1, 0, 0, 1),
        (1,) * 9,
        (1, 0, 1, 1, 0, 0, 1, 0, 1),
    ]
    require(len(periods) == 21, "Cross-phase coverage")
    for period in periods:
        for b in (3, 5):
            data = profile(2, len(period), b, period)
            require(
                b != 5 or data["min_strict_surplus"] < 0,
                "Unpaid native-five cross-phase control",
            )


def unchanged_center():
    # Replay the retained dimension-60/66 and all six quotient constraints.
    cmd = [sys.executable]
    if sys.flags.optimize:
        cmd.append("-O")
    cmd.append(str(BASE / "ghost_recovery/evidence/main.py"))
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    require(
        result.returncode == 0,
        "Retained full center-module evidence: " + result.stdout + result.stderr,
    )
    expected = [616, 511, 196, 59, 618, 622, 557]
    for key in ("reduced", "selected"):
        a = fixture_run("center_six.json", key, center_bits(6), 3)
        b = fixture_run("center_six.json", key, center_bits(6), 5)
        require(
            a["min_profile"] > 0,
            "Unchanged selected module paid after exact native content",
        )
        require(
            all(row["profile_strict_surplus"] < 0 for row in b["rows"]),
            "Every native-five row unpaid",
        )
        if key == "reduced":
            require(
                [row["profile_strict_surplus"] for row in a["rows"]] == expected,
                "Literal seven prices",
            )
            require(
                [row["old_strict_surplus"] for row in a["rows"]]
                == [335, 289, -74, -223, 337, 341, 311],
                "Retain the undivided counterexample",
            )
            require(
                [row["removed_native_exponent"] for row in a["rows"]]
                == [176, 137, 167, 176, 176, 176, 152],
                "Exact native-three factors",
            )


def profile_body_witnesses():
    data = asset("profile_body_rows.json")
    require(
        [(x["n"], x["name"]) for x in data]
        == list(itertools.product((4, 6), ("zero", "alt", "center", "tm", "p10"))),
        "All ten body witnesses retained",
    )
    for record in data:
        n, bits = record["n"], record["prefix"]
        expected = (
            [int(j % 10 == 9) for j in range(9 * n + 2)]
            if record["name"] == "p10"
            else words(n, record["name"])
        )
        require(
            bits == expected, "Full fixed prefix or explicitly varying center fixture"
        )
        ph, rows = phi_bits(n, bits), polys(record["polynomials"])
        slack = record["screens"][-1]["delta"]
        bounds = [
            (
                (4 * n * n - k * k + 3) // 4,
                (4 * n * n + 4 * n * k - 3 * k * k) // 4 + slack,
            )
            for k in range(2 * n + 1)
        ]
        require(
            len(rows) == n + 1 and all(len(row) == 2 * n + 1 for row in rows),
            "Literal body dimensions",
        )
        for row in rows:
            for f, (lo, hi) in zip(row, bounds):
                require(
                    f.degree() <= hi and all(f[j] == 0 for j in range(lo)),
                    "Every allowed coefficient interval",
                )
            require(poly_kernel_ok(n, ph, row), "Every original coefficient equation")
        vals = [evaluate(row) for row in rows]
        require(fmpz_mat(vals).rank() == n + 1, "Actual full point span")
        M, d = 8 * n, 2 * n
        counts = prefix_data(bits)
        E, V, ac, bc = original_columns(n, M, d, bits)
        pairs, minima, uniform = [], [], []
        for row, rv, entry in zip(rows, vals, record["rows"]):
            D = degree(row)
            h = max(sum(abs(int(x)) for x in p.coeffs()) for p in row)
            require(
                (D, h) == (entry["D"], entry["l1_height"]),
                "Actual row degree and height",
            )
            er = max(
                (2 * M + 5) * k
                + (M - k) * (M - k - 1)
                + 2 * counts[M - k]
                + 5 * (M - k)
                - valuation(rv[k], 3)
                for k in range(d + 1)
                if rv[k]
            )
            require(er <= E - 2 * D + 2 * slack, "Uniform native exponent")
            a, b = (sum(rv[k] * col[k] for k in range(d + 1)) for col in (ac, bc))
            removed = E - er
            if removed >= 0:
                factor = 3**removed
                require(
                    a % factor == b % factor == 0,
                    "Both original integers divide exactly",
                )
                a, b = a // factor, b // factor
            else:
                a, b = a * 3 ** (-removed), b * 3 ** (-removed)
            ell = M + n + 1
            w = min(
                valuation(rv[k], 2)
                + 3 * M * k
                + 3 * ((ell - k) * (ell - k - 1) // 2 + counts[ell - k])
                + 7 * ell
                for k in range(d + 1)
                if rv[k]
            )
            wlo = V + 3 * n * (n - 1) // 2
            hb = 5 * h * 8 ** (n * n) * 3 ** (E + 2 * slack - 2 * n * n)
            require(
                w >= wlo and max(abs(a), abs(b)) <= hb, "Both uniform profile bounds"
            )
            minima.append(w - max(abs(a), abs(b)).bit_length())
            uniform.append(wlo - hb.bit_length())
            pairs.append([a, b])
        require(fmpz_mat(pairs).rank() == 2, "Original pair rank two")
        require(min(minima) == record["min_strict_surplus"], "Retained exact price")
        require(
            min(uniform) == record["min_uniform_strict_surplus"],
            "Retained uniform price",
        )
    # Replay the rank loss at zero slack in the fixed Thue--Morse word.
    for slack, target in ((0, 5), (5, 7)):
        rows, _ = profile_body(6, words(6, "tm"), slack)
        require(
            fmpz_mat([evaluate(row) for row in rows]).rank() == target,
            "Thue--Morse profile enlargement",
        )


def dense_rows(n, ph, D, depth_two=False):
    equations, nc = coefficient_rows(
        n, ph, D, range(n + 1) if depth_two else None, 2 * n if depth_two else None
    )
    return [[eq.get(j, 0) for j in range(nc)] for eq in equations], nc


def boundary_and_replacements():
    data = asset("alternating_boundary.json")
    n, bits = 7, words(7, "alt")
    require(data["prefix"] == bits, "Unchanged alternating prefix")
    ph, rows = phi_bits(n, bits), polys(data["rows"])
    require([degree(row) for row in rows] == [20, 20], "Lowest-row degrees")
    require(all(poly_kernel_ok(n, ph, row) for row in rows), "Alternating equations")
    c = [[int(p[0]) for p in boundary(n, ph, row)] for row in rows]
    require(c == [[-1, 1], [1, -1]], "Rank-one constant boundary")
    x = [a + b for a, b in zip(*rows)]
    require(
        any(p[0] for p in x) and not any(p[0] for p in boundary(n, ph, x)),
        "Missing depth correction",
    )
    for D, dim in ((19, 0), (20, 2)):
        rows_d, _ = body(n, ph, D)
        require(len(rows_d) == dim, "Exact first two reduced degrees")
    a, nc = dense_rows(n, ph, 31, True)
    require(nmod_mat(a, PRIME).rank() == nc, "No depth-two row through degree 31")
    a, nc = dense_rows(n, ph, 32, True)
    require(fmpz_mat(a).rank() < nc, "Depth-two row exists at degree 32")
    repaired = polys(data["repair_rows"])
    require(
        all(poly_kernel_ok(n, ph, row) for row in repaired),
        "Enlarged-body exact equations",
    )
    require(
        [height(row) for row in repaired] == [2, 2]
        and delta(n, ph, *repaired)[0] == -1,
        "Literal unit boundary repair",
    )
    require(
        fmpz_mat([[int(p(2)) for p in row] for row in rows + repaired]).rank() == 3,
        "New field direction",
    )
    require(price(n, repaired) >= 547, "Complete replacement price")
    de = delta(n, ph, *rows)
    require(ordY(de) == (2, -4), "Nonconstant old boundary germ")
    deval = sum(
        int(de[j]) * 8**j * 9 ** (de.degree() - j) for j in range(de.degree() + 1)
    )
    require(
        valuation(deval, 2) == 8, "Old pair already independent at the original point"
    )
    for filename in (
        "center_replacements.json",
        "period_three_replacements.json",
        "period_four_replacements.json",
    ):
        for record in asset(filename):
            n = record["n"]
            bits = (
                center_bits(n)
                if filename == "center_replacements.json"
                else record["prefix"]
            )
            ph, rows = phi_bits(n, bits), polys(record["rows"])
            require(
                all(poly_kernel_ok(n, ph, row) for row in rows),
                "Whole-body replacement equations",
            )
            vals = [evaluate(row) for row in rows]
            require(
                fmpz_mat([full_pair(n, rv, bits) for rv in vals]).rank() == 2,
                "Replacement original pair rank",
            )
            floor = record.get(
                "strict_surplus", record.get("replacement_strict_surplus")
            )
            require(price(n, rows) >= floor, "Replacement full original price")
            if filename == "center_replacements.json":
                zero = phi_bits(n, words(n, "zero"))
                stacked = integer_T(n, zero, range(1, n + 1), 2 * n + 1) + integer_T(
                    n, ph, range(1, n + 1), 2 * n + 1
                )
                require(
                    fmpz_mat(stacked).rank() == 2 * n,
                    "One-bit intersection dimension one",
                )
                require(
                    any(not poly_kernel_ok(n, zero, row) for row in rows),
                    "Repair leaves old span",
                )
            else:
                require(fmpz_mat(vals).rank() == n + 1, "Full replacement point span")
                cutoff = record["mu_max"]
                dimensions = [
                    len(body(n, ph, D)[0]) for D in range(cutoff - 2, cutoff + 1)
                ]
                require(
                    dimensions[2] - dimensions[1] == n + 1
                    and dimensions[1] - dimensions[0] < n + 1,
                    "Exact largest reduced degree",
                )


def controls():
    require(3**9616 < 2**15241 and 5**500 < 2**1161, "Exact logarithm upper bounds")
    log3, log5 = Fraction(15241, 9616), Fraction(1161, 500)
    require(
        528 - 333 * log3 > Fraction(1037, 5000), "Positive period-nine leading margin"
    )
    require(147 - 133 * log3 > -Fraction(63801, 1000), "Period-nine linear bound")
    require(7 - log5 - 56 * log3 > -Fraction(2102, 25), "Period-nine constant bound")
    n = 309
    require(
        Fraction(1037, 5000) * n * n - Fraction(63801, 1000) * n - Fraction(2102, 25)
        > 0,
        "Exact common positive threshold",
    )
    require(
        Fraction(1037, 5000) * (2 * n + 1) - Fraction(63801, 1000) > 0,
        "Common quadratic increases past the threshold",
    )
    rows = [[P([0, 1]), ZERO, P([0, -1])], [P([0, -1]), P([0, 1]), ZERO]]
    bits = words(1, "alt")
    require(
        all(poly_kernel_ok(1, phi_bits(1, bits), row) for row in rows),
        "n=1 boundary equations",
    )
    require(
        fmpz_mat([evaluate(row) for row in rows]).rank() == 2, "n=1 full point rank"
    )
    require(
        fmpz_mat([full_pair(1, evaluate(row), bits) for row in rows]).rank() == 1,
        "n=1 original image rank one",
    )
    for prime, sign, seed in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ):
        x, seen = seed, set()
        while x not in seen and len(seen) < 100:
            seen.add(x)
            x = x // 2 if x % 2 == 0 else (prime * x + sign) // 2
        require(
            x == seed and min(seen) > 0 and len(seen) < 100,
            "Positive signed-three/quinary cycle retained",
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ("charged point pivots, expensive lifts, paid zero pairs", point_recovery),
        ("literal periodic bases and all original prefixes", periodic_families),
        (
            "native content, coordinate bounds, period-ten and quinary controls",
            profile_families,
        ),
        (
            "unchanged dimension-60/66 center module and all six constraints",
            unchanged_center,
        ),
        (
            "literal profile-body witnesses and Thue--Morse rank enlargement",
            profile_body_witnesses,
        ),
        (
            "lowest-boundary failure and whole-body replacements",
            boundary_and_replacements,
        ),
        ("separate rational-prefix and finite-tail check", consumer_check),
        ("boundary order and positive-cycle controls", controls),
    ):
        try:
            check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, repr(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
