"""Exact periodic filters and deeper finite-anticipation recoding tests.

No failure here is a uniform bound in anticipation length.  Periodic words
are necessary constraints for a universal finite-state transformation.
"""

from .obligations import require
from fractions import Fraction
from itertools import product
from math import gcd
from .scale_constraints import DEPOSITS, solve

p, q = (243, 128)


def deposit(es):
    E = 0
    for j, e in enumerate(es):
        E = p * E + q**j * e
    return E


def periodic_residues(word):
    n = len(word)
    D = p**n - q**n
    C = deposit([172 - 36 * s for s in word])
    g = gcd(C, D)
    modulus = D // g
    inverse = pow(C // g, -1, modulus)
    return (
        modulus,
        {
            E // g * inverse % modulus
            for es in product(sorted(DEPOSITS), repeat=n)
            if (E := deposit(es)) % g == 0
        },
    )


def compatible_pairs(m, rs, n, ss):
    g = gcd(m, n)
    inv = pow(m // g, -1, n // g)
    buckets = {}
    for s in ss:
        buckets.setdefault(s % g, []).append(s)
    modulus = m * (n // g)
    out = set()
    for r in rs:
        for s in buckets.get(r % g, []):
            out.add((r + m * ((s - r) // g * inv % (n // g))) % modulus)
    return (modulus, out)


def run():
    m1, r1 = periodic_residues((0,))
    m, r = periodic_residues((1,))
    require(m == m1, "m == m1")
    r1 &= r
    m2, r2 = periodic_residues((0, 1))
    m2, r2 = compatible_pairs(m1, r1, m2, r2)
    m3, r30 = periodic_residues((0, 0, 1))
    m, r31 = periodic_residues((0, 1, 1))
    m3, r3 = compatible_pairs(m3, r30, m, r31)
    m3, r3 = compatible_pairs(m1, r1, m3, r3)
    m23, r23 = compatible_pairs(m2, r2, m3, r3)
    rows = []
    for d in range(1, 6):
        M = q**d
        bound = 17 * M // 32
        residues = sorted({M * r % m23 for r in r23})
        candidates = []
        for r in residues:
            lo = r if r else m23
            candidates.extend(range(lo, bound, m23))
        candidates.sort()
        print("d", d, "period<=3 candidates", len(candidates), flush=True)
        results = []
        for A in candidates:
            ans = solve(d, A)
            results.append({k: v for k, v in ans.items() if v is not None})
            if ans["status"] == "feasible" or ans["status"].startswith("unresolved"):
                print("  result", A, ans["status"], flush=True)
        print(
            "d",
            d,
            "feasible",
            sum((r["status"] == "feasible" for r in results)),
            flush=True,
        )
        rows.append(dict(d=d, denominator=M, candidates=candidates, results=results))
    return dict(
        periodic_residue_counts=[
            (m1, len(r1)),
            (m2, len(r2)),
            (m3, len(r3)),
            (m23, len(r23)),
        ],
        rows=rows,
    )
