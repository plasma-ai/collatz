"""Exact finite checks for L2449 from the repository root with uv run --no-sync.

Default and --quick check the same four macro identities, all source and
target vertices in two guarded ordinary windows, and four comparison cycles.
Runtime is a few seconds; arithmetic is integral or rational. Infinite cyclic
composition, integrality and primitive descent are proved in _proof.md.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P, J, Q = (1, 2), (2, 1), (1, 2, 2)
V = P * 3 + Q * 2 + P + Q * 2 + P + Q * 2
R = (2, 1, 1, 2, 1, 2, 2, 1, 2, 1, 4, 1, 1, 2, 1, 2, 1, 8, 1)
H = F(9, 8), F(-11, 8)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def data(word):
    n, a = 0, 0
    for exponent in word:
        n, a = 3 * n + 2**a, a + exponent
    return len(word), a, n, 2**a - 3 ** len(word)


def branch(word, multiplier=3, sign=1):
    u, v = F(1), F(0)
    for exponent in word:
        u, v = multiplier * u / 2**exponent, (multiplier * v + sign) / 2**exponent
    return u, v


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def literal(x, word, multiplier=3, sign=1):
    for exponent in word:
        require(x > 0 and x % 2 == 1, 'ordinary positive odd vertex')
        z = multiplier * x + sign
        require(z % 2**exponent == 0 and (z // 2**exponent) % 2 == 1, 'exact valuation')
        x = z // 2**exponent
    require(x > 0 and x % 2 == 1, 'ordinary positive odd endpoint')
    return x


def main():
    evidence_parser(__doc__).parse_args()
    rows = [(P, J, (2, 3, 0)), (Q, (1, 1, 3), (3, 5, 1))]
    for j, expected in ((2, (39, 62, 11)), (3, (41, 65, 12))):
        source = P + J + P * j + Q + V
        target = (1, 1, 2, 5) + (1,) * (3 * j - 3) + (j,) + (1,) * (14 - j) + R
        rows.append((source, target, expected))
        full = source + P
        k, a, n, _ = data(full)
        modulus = 2 ** (a + 1)
        start = ((2**a - n) * pow(3**k, -1, modulus)) % modulus + modulus
        literal(start, full)
        end = literal(start, source)
        initial = F(9 * start - 11, 8)
        require(initial.denominator == 1, 'ordinary initial fold')
        require(literal(int(initial), target) == F(9 * end - 11, 8), 'complete ordinary window')
    for source, target, (k, a, saving) in rows:
        ks, a_s, ns, ds = data(source)
        kt, at, nt, dt = data(target)
        require((ks, a_s) == (kt, at) == (k, a), 'separate macro totals')
        require(ds == dt and 8 * nt == 9 * ns - 11 * ds, 'whole numerator identity')
        require(compose(H, branch(source)) == compose(branch(target), H), 'affine identity')
        require(sum(e > 1 for e in source) - sum(e > 1 for e in target) == saving, 'presented exit saving')
    for q, sign, start, word in (
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
    ):
        require(literal(start, word, q, sign) == start, 'comparison cycle retained')
    require(compose(H, branch(P, 5)) != compose(branch(J, 5), H), 'multiplier distinction')
    require(compose(H, branch(P, 3, -1)) != compose(branch(J, 3, -1), H), 'forcing distinction')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
