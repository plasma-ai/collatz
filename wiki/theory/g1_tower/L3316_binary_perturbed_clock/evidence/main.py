"""Exact finite evidence for L3316's variable-gap cancellation.

From the repository root run uv run --no-sync python followed by this path.
Five explicit binary patterns supply fifteen selected indices, the first at
or after 24, 48 and 96 through a horizon of 120. All arithmetic predicates
use integers or fractions; logarithms only report diagnostic margins.
The infinite selection and uniform bounds use the written proof.
Runtime is a few seconds. No cached data or quick mode.
"""

from fractions import Fraction as F
from math import log2
from collections import defaultdict
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(b, name):
    if not CHECKER.check(name, bool(b)):
        raise ArithmeticError(name)


def lg(x):
    x = F(x)
    return log2(abs(x.numerator)) - log2(x.denominator)


def val2(x):
    ck(x != 0, 'nonzero valuation input')
    x = abs(x)
    return (x & -x).bit_length() - 1


def eta(kind, j):
    if kind == 'zero':
        return 0
    if kind == 'thue':
        return j.bit_count() % 2
    if kind == 'alternate':
        return j % 2
    if kind == 'blocks':
        return (j // 7) % 2
    if kind == 'irregular':
        return ((1103515245 * (j * j + 3 * j + 17) + 12345) >> 9) & 1
    raise ValueError(kind)


def literal(kind, count, a=6):
    p = [0]
    for j in range(1, count + 1):
        p.append(p[-1] + j + a + eta(kind, j))
    G = [(3**v).bit_length() - 1 - v - 3 * j for j, v in enumerate(p)]
    g = [G[j + 1] - G[j] for j in range(count)]
    ck(all(v > 0 for v in g), 'positive literal gaps')
    c = [2 ** G[j] * (2 ** g[j] - 1) for j in range(count)]
    ck(
        all(1 + sum(c[:j]) == 2 ** G[j] for j in range(count)),
        'ordinary cumulative powers',
    )
    return p, G, g, c


def run(kind, j, all_data):
    p, G, g, c = all_data
    xi = F(2, 3)
    P = p[j]
    s = p[j] - p[j - 1]
    t = p[j - 1] - p[j - 2]
    u = p[j + 1] - p[j]
    aa, b, cc, d = c[j - 2 : j + 2]
    terms = [
        (0, b * b, 0),
        (s - t, -aa * cc, 0),
        (s, -b * cc, 1),
        (s + u - t, aa * d, 1),
        (2 * s, cc * cc, 2),
        (s + u, -b * d, 2),
    ]
    q = min(2 * G[j - 1], G[j - 2] + G[j])
    B = defaultdict(int)
    for e, v, m in terms:
        ck(e >= 0 and v % (2**q) == 0, 'integral symbolic term')
        B[e] += v // 2**q
    B = {e: v for e, v in B.items() if v}
    ck(B, 'nonzero polynomial')
    E = max(B)
    D = P - s + 8
    N = P + 2 * s
    ck(D >= E, 'actual source degree')
    product = defaultdict(int)
    for k, v in B.items():
        for h, x in zip(p, c):
            if h + k > N + 2 * s + 10:
                break
            product[h + k] += v * x
    product = {e: v for e, v in product.items() if v}
    ck(
        not any(D < e < N for e in product),
        'full formal contact, including earlier supports',
    )
    A = {e: v for e, v in product.items() if e <= D}
    order = min(e for e in product if e > D)
    ck(order >= N, 'contact horizon')
    bv = sum((F(v) * xi**e for e, v in B.items()), F(0))
    av = sum((F(v) * xi**e for e, v in A.items()), F(0))
    bn = sum((abs(v) * xi**e for e, v in B.items()), F(0))
    an = sum((abs(v) * xi**e for e, v in A.items()), F(0))
    # Each shifted source tail has increasing valuation; its first term
    # beyond N is a rigorous lower bound for that full shifted tail.
    vraw = min(
        e + p[i] + val2(v) + G[i]
        for e, v in B.items()
        for i in [next(i for i, h in enumerate(p[: len(c)]) if e + h >= N)]
    )
    V = vraw + 6
    cost = 3 ** (D + 6) * (bn + xi**6 * an)
    ck(cost.denominator == 1, 'ordinary full graph cost')
    ck(4 * 2**V > cost * F(3, 2) ** (j - 8), 'exact claimed paid margin')
    rp = lambda k: F(2) ** g[k] * xi ** (p[k] - p[k - 1])
    r0, rprev, rnext = rp(j), rp(j - 1), rp(j + 1)
    selected = r0 < rprev and rnext >= r0
    r = F(c[j], c[j - 1]) * xi**s
    rr = F(c[j + 1], c[j]) * xi**u
    kap = F(c[j - 2] * c[j], c[j - 1] ** 2) * xi ** (s - t)
    FF = 1 - kap - r + kap * rr + r * r - r * rr
    ck(bv == F(b * b, 2**q) * FF, 'variable-gap evaluation identity')
    if selected and j >= 24:
        ck(bv > 0 and av > 0, 'selected positive image')
        ck(FF > F(7, 288), 'uniform selected sign slack')
    return dict(
        kind=kind,
        j=j,
        s=s,
        t=t,
        u=u,
        D=D,
        N=N,
        actual_contact=order,
        selected=selected,
        positive=bool(bv > 0 and av > 0),
        margin=V - lg(cost),
        V=V,
        cost_log=lg(cost),
        sign_slack=float(FF),
        weighted_condition=float(bn / abs(bv)) if bv else None,
    )


def controls():
    xi = F(2, 3)
    B = 1 - 2 * xi
    A = xi**3 + 4 * xi**4 + 44 * xi**5 - 48 * xi**6
    ck(8 * B + A == 0, 'actual seed-seven root retained')
    ck(4 * (1 - 2 * xi**2) - xi**2 == 0, 'minus-sign cyclic bank retained')
    x5 = F(2, 5)
    ck(4 * (1 - 8 * x5**2) + 7 * x5**2 == 0, 'plus-five cyclic bank retained')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    controls()
    for kind in ('zero', 'thue', 'alternate', 'blocks', 'irregular'):
        data = literal(kind, 130)
        p, G, g, c = data
        xi = F(2, 3)
        rp = lambda k: F(2) ** g[k] * xi ** (p[k] - p[k - 1])
        selected = [
            j for j in range(24, 121) if rp(j) < rp(j - 1) and rp(j + 1) >= rp(j)
        ]
        for threshold in (24, 48, 96):
            candidates = [j for j in selected if j >= threshold]
            ck(bool(candidates), 'finite selected index exists in declared range')
            run(kind, candidates[0], data)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
