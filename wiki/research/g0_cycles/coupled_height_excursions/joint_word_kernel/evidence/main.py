"""First test of a positive-kernel half-cell supplier; exact arithmetic only.

At a zero-height cut, joint closure is D|(p+q), M|(p-q).
The M equality kernel is Gram; the D reflection kernel need not be.
"""
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path
import json
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(test, msg):
    if not CHECKER.check(msg, bool(test)):
        raise RuntimeError(msg)


def rho(w):
    c, E = 0, 0
    for e in w:
        c = 3 * c + 2**E
        E += e
    return c


def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        cuts = (0,) + cuts + (a,)
        yield tuple(cuts[i + 1] - cuts[i] for i in range(t))


def inspect(t, a):
    D, M = 2**a - 3**t, 2**a + 3**t
    table = [(w, rho(w)) for w in words(t, a)]
    require(len({p for w, p in table}) == len(table), "repeated numerator")
    diagonal = [(w, p) for w, p in table if p % D == 0]
    reflection = {}
    negative_minor = None
    for w, p in table:
        r = p % D
        if r and (-r) % D in reflection and negative_minor is None:
            negative_minor = (reflection[(-r) % D], (w, p))
        reflection[r] = (w, p)
    Mclasses = defaultdict(list)
    jointclasses = defaultdict(list)
    fullpairs = []
    for w, p in table:
        for v, q in jointclasses[(p % M, (-p) % D)]:
            fullpairs.append((v, w, q, p))
        jointclasses[(p % M, p % D)].append((w, p))
        Mclasses[p % M].append((w, p))
    Mcollisions = sum(len(v) * (len(v) - 1) // 2 for v in Mclasses.values())
    expected = {(3, 5): (6, 0), (5, 8): (35, 0), (8, 13): (792, 8), (10, 16): (5005, 77)}
    require((len(table), Mcollisions) == expected[(t, a)], "declared complete word and collision counts")
    print("CELL", (t, a), "words", len(table), "diagonal", len(diagonal),
          "M collisions", Mcollisions, "full offdiagonal", len(fullpairs))
    if negative_minor:
        (v, q), (w, p) = negative_minor
        require(p % D and q % D and (p + q) % D == 0, "not negative minor")
        print("REFLECTION MINOR determinant -1", v, w, "numerators", q, p,
              "D", D, "M-filter passes", (p - q) % M == 0)
    require(not diagonal and not fullpairs, "unexpected occupied unit cell")


def control_zero_cut(d, w, start):
    K, t, a = len(w), len(w) // 2, sum(w) // 2
    D, M = 2**a - 3**t, 2**a + 3**t
    x, values = start, []
    for e in w:
        values.append(x)
        y = 3 * x + d
        require(y % 2**e == 0 and (y // 2**e) % 2, "inexact control valuation")
        x = y // 2**e
    require(x == start and len(set(values)) == K, "nonprimitive control")
    for i in range(K):
        v = w[i:] + w[:i]
        P, Q = v[:t], v[t:]
        if sum(P) != a:
            continue
        p, q = rho(P), rho(Q)
        ds, ms = D // gcd(D, d), M // gcd(M, d)
        require((p + q) % ds == (p - q) % ms == 0, "missing ordinary control")
        require(p % ds != 0 and q % ds != 0, "not zero-diagonal minor")
        require(a < 2*t and min(values) > 0, "order/slope control")
        require(((p - q) % M == 0) == (d != 59), "declared ordinary unit U status")
        require(((p + q) % D == 0) == (d == 59), "declared ordinary unit S status")
        print("CONTROL negative joint minor", "d", d, "cut", i, "cell", (t, a),
              "p", p, "q", q, "D/d", ds, "M/gcd", ms,
              "unit U", (p - q) % M == 0,
              "unit S", (p + q) % D == 0)
        return
    raise RuntimeError("control has no zero-height cut")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for cell in [(3, 5), (5, 8), (8, 13), (10, 16)]:
        inspect(*cell)
    control_zero_cut(59, [1, 2, 2, 2, 2, 1], 361)
    controls = json.loads((Path(__file__).resolve().parents[5] / "theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/assets/controls.json").read_text())
    for c in controls:
        control_zero_cut(c["d"], c["exponents"], c["values"][0])
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
