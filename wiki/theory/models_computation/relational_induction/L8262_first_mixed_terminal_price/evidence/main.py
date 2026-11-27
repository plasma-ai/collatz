"""Exact author evidence for L8262; no native witness is inferred from rational tests.

uv run --no-sync python wiki/theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence/main.py

Checks exact constants, the full word's affine carry, terminal expressions
for j=64..2000 at four r,t pairs under relaxed necessary size conditions,
and the disjoint cycle controls. Standard-library exact arithmetic and
tools.Checker; below a minute, one CPU, below 1 GiB. No input assets or
output cache. --quick has identical coverage. Infinite quantifiers are in
the proof; the inverted source in the relaxed tests need not be integral.
All failed checks remain nonzero under python -O.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
P = 'OOEOOEEEOOEOEEEO'


def require(ok, label):
    if not CHECK.check(label, bool(ok)):
        raise ValueError(label)


def affine(word):
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 'O':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return a, c, d


def cycle(n, a, c):
    seen, values = {}, []
    while n not in seen:
        require(len(values) < 200, 'control search bound')
        seen[n] = len(values)
        values.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return set(values[seen[n]:])


def main():
    evidence_parser(__doc__).parse_args()
    a, d = 3 ** 36, 2 ** 57
    xi = Q(70 * 3 ** 35 - 17 * d, a - d)
    rho, beta, lam0 = Q(3 ** 7, 2 ** 11), Q(3 ** 252, 2 ** 399), Q(3 ** 10, 2 ** 19)
    require(17 < xi < 200 and rho ** 37 > 4, 'fixed-point and initial expansion constants')
    require(rho ** 100 < 3 ** 7 and beta ** 100 < 3 ** 252, 'coefficient power comparisons')
    require(lam0 ** 100 * 512 * 3 ** 36 < 1, 'combined coefficient bound constant')
    require(3 ** 259 > 16 * 12 * 4 ** 63 and 3 ** 259 > 16 * 2 ** 100,
            'terminal size lower bounds')
    require(Q(133, 131) ** 8 < 2 and 3 ** 5 < 2 ** 8, 'terminal exponent comparisons')
    require(affine(B) == (a, 70 * 3 ** 35 - 17 * d, d), 'complete B affine map')
    require(affine(P) == (6561, 57317, 65536), 'complete departure affine map')
    fixtures = []
    for r, t in ((37, 1), (37, 4), (80, 2), (150, 1)):
        aa, cc, dd = affine('OOE' + V * r + B * (7 * t) + P)
        lam = lam0 * rho ** r * beta ** t
        alpha = Q(47, 3) + Q(8, 9) * (xi - 17) / rho ** r
        tail = Q(57317 - 6561 * xi, 65536)
        require(Q(aa, dd) == lam and Q(cc, dd) == lam * alpha + tail,
                'full word coefficient and unchanged carry')
        require(alpha < 64 and tail < 0, 'source input carry bound')
        fixtures.append((r, t, aa, cc, dd))
    tested = 0
    for j in range(64, 2001):
        b, valuation = 2 * j + 3, 0
        while b % 3 == 0:
            b //= 3
            valuation += 1
        s = 1 + valuation
        if s < 2:
            continue
        num = 2 * 4 ** (j + 1) + 1
        require(num % 3 ** s == 0 and num % 3 ** (s + 1) != 0, 'exact terminal ternary valuation')
        w = num // 3 ** (s - 1)
        k = 2 ** s * w - 1
        z = 2 * 3 ** (j + 2) + 2
        require(z ** 10 < k ** 9, 'terminal source power bound')
        for r, t, aa, cc, dd in fixtures:
            if not (16 * k > 3 ** (7 * r) and 32 * 3 ** 36 * k > 3 ** (252 * t)):
                continue
            rational_source = Q(dd * k - cc, aa)
            require(rational_source > z, 'relaxed necessary conditions suffice for original price')
            require(Q(aa, dd) ** 100 < k * k, 'coefficient power bound on relaxed fixture')
            tested += 1
    require(tested > 1000, 'declared relaxed test domain exercised')
    for a, c, upper in ((3, -1, 7), (5, 1, 13)):
        require(cycle(3, a, c).isdisjoint(cycle(upper, a, c)), 'native control stays unresolved')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
