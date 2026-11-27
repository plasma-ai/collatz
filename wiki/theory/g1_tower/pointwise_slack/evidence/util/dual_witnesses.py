"""Replay retained short rows without repeating their candidate search."""

import json

import gmpy2 as gp
from gmpy2 import mpz

from util.model import IntegerPath, log2, outside, product, require, valuation


def run(checker, here, fixtures):
    results = []
    data = json.loads((here / "assets/short_dual_rows.json").read_text())
    for entry in data:
        original = fixtures[entry["fixture"]]
        p = IntegerPath(checker, original.M, original.seq[:entry["count"]], "dual_prefix")
        z = [p.M] + [c for _, _, c in p.seq]
        Q = mpz(1) << p.N
        aa = [mpz(1)] + [(mpz(1) << p.B[i]) *
                         gp.invert(mpz(3)**p.E[i + 1], Q) % Q for i in range(p.n)]
        require(checker, "whole prefix congruence", sum(a*x for a, x in zip(aa, z)) % Q == 0)
        for row in entry["rows"]:
            b = [mpz(x) for x in row["numerators"]]
            require(checker, "retained row dimension", len(b) == len(z))
            require(checker, "retained row denominator", row["denominator_exponent"] == p.N)
            require(checker, "unit source phase", b[0] % 2 == 1)
            require(checker, "exact dual membership",
                    all((x - b[0]*a) % Q == 0 for x, a in zip(b, aa)))
            require(checker, "exact strict weighted shortness",
                    sum(abs(x)*w for x, w in zip(b, z)) < Q)
            require(checker, "short row vanishes", sum(x*w for x, w in zip(b, z)) == 0)
            require(checker, "full prefix support", all(b))
            for i, B in enumerate(p.B[:-1], 1):
                require(checker, "exact toll-coordinate valuation", valuation(b[i], 2) == B)
            common = gp.gcd(*b)
            primitive = [x // common for x in b]
            results.append({"n": p.n, "N": p.N,
                            "source_outside_bits": log2(outside(abs(primitive[0]))),
                            "coefficient_outside_bits": log2(product(
                                outside(abs(x)) for x in primitive)),
                            "complete_denominator_bits": p.N})
    return results
