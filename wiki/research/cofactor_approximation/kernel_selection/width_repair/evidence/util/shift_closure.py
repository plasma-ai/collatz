"""Check retained neighboring-window pairs on ordinary ternary sources.

Only exact polynomial, rank and integer arithmetic is used. These are finite
recovery witnesses, not a universal selector or an exclusion of a source.
"""

import json
from fractions import Fraction
from pathlib import Path

import flint

from width_tools import matrix

HERE = Path(__file__).resolve().parents[1]


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def rank(rows):
    return flint.fmpq_mat(rows).rank()


def check_pairs():
    saved = json.loads((HERE / "assets/shift_pairs.json").read_text())
    results = []
    for row in saved:
        b0, m, d, k = (row[key] for key in ("b0", "m", "d", "shift_budget"))
        seed_m, seed_d = m + k, d - k
        require(m == 2 * k and d == 4 * k + 1, "pair dimensions")
        b, eps = [b0], []
        for _ in range(m + d + 3):
            digit = (-4 * b[-1]) % 3
            eps.append(digit)
            b.append((4 * b[-1] + digit) // 3)
        w = [b[i] + eps[i] for i in range(len(eps))]
        target, seed = matrix(eps, m, d), matrix(eps, seed_m, seed_d)
        target_rows = [[int(x) for x in r] for r in target.tolist()]
        plus_rows = matrix(eps, m + 1, d - 1).tolist()
        derivative_rows = [
            [3 * r[i + 1] - 4 * r[i] for i in range(d)] for r in target_rows
        ] + [[eps[i + 1] - eps[i] for i in range(d)]]
        require(
            rank(plus_rows) == rank(derivative_rows) == rank(plus_rows + derivative_rows),
            "adjacent row identity",
        )
        seed_cutoff = Fraction(3**seed_m) / (
            (b0 + 2) * Fraction(4, 3) ** seed_d + 2
        )
        target_cutoff = Fraction(3**m) / ((b0 + 2) * Fraction(4, 3) ** d + 2)
        pair = row["pair"]
        require(len(pair) == 2, "two seeds")
        shifted = []
        for f in pair:
            require(len(f) == seed_d + 1, "seed length")
            require(sum(map(abs, f)) < seed_cutoff, "affordable seed")
            require(
                seed * flint.fmpz_mat([[x] for x in f]) == flint.fmpz_mat(seed_m - 1, 1),
                "seed membership",
            )
            for j in range(seed_m):
                require(sum(f[i] * w[i + j] for i in range(len(f))) == 0, "zero propagation")
            shifted.extend([0] * a + f + [0] * (k - a) for a in range(k + 1))
        for f in shifted:
            require(
                target * flint.fmpz_mat([[x] for x in f]) == flint.fmpz_mat(m - 1, 1),
                "shifted membership",
            )
        require(target.rank() == m - 1, "full target row rank")
        require(rank(target_rows + [w[: d + 1]]) == m, "source outside row space")
        require(rank(shifted) == m + 2, "full shifted zero-evaluation span")
        f, g = [flint.fmpq_poly(v) for v in pair]
        h, a, c = f.xgcd(g)
        require(h == flint.fmpq_poly([1]) and a * f + c * g == h, "coprime Bezout identity")
        require(f.degree() == g.degree() == seed_m + 1, "seed degrees")
        require(a.degree() == c.degree() == seed_m, "first unproved shift required")
        delta = [
            sum(v[i] * (eps[seed_m + i] - eps[i]) for i in range(len(v)))
            for v in pair
        ]
        require(all(x and x % 3 == 0 for x in delta), "nonzero divisible boundary defects")
        require(
            Fraction(str(a[seed_m])) * delta[0] + Fraction(str(c[seed_m])) * delta[1] == w[0],
            "boundary recovers the positive original source",
        )
        if b0 == 106:
            require(all(sum(map(abs, v)) > target_cutoff for v in pair), "cost exceeds target cutoff")
        results.append({
            "b0": b0, "m": m, "d": d, "shift_budget": k,
            "seed_norms": [sum(map(abs, v)) for v in pair],
            "shifted_rank": rank(shifted), "boundary_defects": delta,
        })
    return results
