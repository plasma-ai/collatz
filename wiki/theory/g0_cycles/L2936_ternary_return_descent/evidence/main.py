"""Exact evidence for the ternary return descent.

Default and --quick run the same fixed identities, native open cylinders,
dual negative-unit obstructions, complete window compositions, rational
diagnostic and finite one-turn grammar checks. No cycle census is used.
"""

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P, J, Q = (1, 2), (2, 1), (1, 2, 2)
U = (1, 2, 1, 2, 1, 4, 1, 1, 1, 1, 2)
B, E = (1, 2, 2, 2), (2,)
C1, C2 = P + Q * 2 + P, P * 2 + Q * 2 + P
SOURCES = (U, B, E, C1, C2)
TARGETS = ((1,) * 8 + (4, 2, 3), (1, 1, 1, 4), E,
           (1,) * 6 + (2, 1, 2, 5), (1,) * 9 + (3, 2, 5))
SAVINGS = (1, 2, 0, 3, 4)
L = P + J + P * 2 + Q
LP = (1, 1, 2, 5, 1, 1, 1, 2)
W = P * 3 + Q * 2 + P + Q * 2 + P + Q * 2
R = (2, 1, 1, 2, 1, 2, 2, 1, 2, 1, 4, 1, 1, 2, 1, 2, 1, 8, 1)
WP = (1,) * 12 + R
H, M, G = (F(1, 3), F(2, 3)), (F(1, 2), F(3, 2)), (F(9, 8), F(-11, 8))
LABELS = {
    'S1': (1, 0, 2, 1, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1),
    'S2': (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1),
    'V7': (1, 1, 1, 2, 2, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2),
}


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def data(word):
    a, n = 0, 0
    for e in word:
        n, a = 3 * n + 2**a, a + e
    return len(word), a, n, 2**a - 3**len(word)


def branch(word, multiplier=3, forcing=1):
    slope, offset = F(1), F(0)
    for e in word:
        slope, offset = multiplier * slope / 2**e, (multiplier * offset + forcing) / 2**e
    return slope, offset


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def value(f, x):
    return f[0] * x + f[1]


def literal(x, word, multiplier=3, forcing=1):
    for e in word:
        need(x > 0 and x.denominator == 1 and x.numerator % 2 == 1, 'positive ordinary vertex')
        z = multiplier * x.numerator + forcing
        need(z > 0 and z % 2**e == 0 and (z // 2**e) % 2 == 1, 'native exact valuation')
        x = F(z // 2**e)
    need(x > 0 and x.denominator == 1 and x.numerator % 2 == 1, 'ordinary endpoint')
    return x


def cylinder(word, ternary=False):
    k, a, n, _ = data(word)
    modulus = 2**(a + 1)
    x = ((2**a - n) * pow(3**k, -1, modulus)) % modulus
    if ternary:
        x += modulus * (((1 - x) * pow(modulus, -1, 3)) % 3)
    return F(x + 3 * modulus)


def minus_step(x):
    n = 3 * x.numerator - x.denominator
    need(n > 0, 'positive dual numerator')
    e = (n & -n).bit_length() - 1
    need(e >= 1, 'odd dual input')
    return F(n // 2**e, x.denominator), e


def dual_seed(source):
    k, _, n, d = data(source)
    return 1 + F(n + 5 * d, 3**(k + 1))


def cycle(word):
    _, _, n, d = data(word)
    x = F(n, d)
    initial, values = x, []
    for e in word:
        values.append(x)
        x = (3 * x + 1) / 2**e
    need(x == initial, 'exact rational closure')
    return values


def pair(source, target, saving):
    k, a, n, d = data(source)
    kt, at, nt, dt = data(target)
    need((k, a, d) == (kt, at, dt), 'separate word counts')
    need(3 * nt == n + 2 * d, 'whole ternary numerator identity')
    need(compose(H, branch(source)) == compose(branch(target), H), 'direct affine identity')
    need(sum(e > 1 for e in source) - sum(e > 1 for e in target) == saving, 'original block saving')


def member(word):
    """Complete finite one-turn membership in the displayed three-chart grammar."""
    n = len(word)
    for cut in range(n):
        w = word[cut:] + word[:cut]

        def at(i, s):
            return i + len(s) <= n and w[i:i + len(s)] == s

        dp = [{} for _ in range(n + 1)]
        dp[0]['G'] = False
        for i in range(n + 1):
            if 'H' in dp[i]:
                dp[i]['M'] = dp[i].get('M', False) or dp[i]['H']
            for state, strict in tuple(dp[i].items()):
                if state == 'G':
                    edges = [(P, 'G', False), (Q, 'G', True), (L, 'H', True)]
                elif state == 'H':
                    edges = [(s, 'H', j != 2) for j, s in enumerate(SOURCES)] + [(W, 'G', True)]
                else:
                    edges = [(Q, 'M', True), (W, 'G', True)]
                    edges += [(s, 'H', True) for j, s in enumerate(SOURCES) if j != 2]
                for source, end, saving in edges:
                    if at(i, source):
                        j = i + len(source)
                        dp[j][end] = dp[j].get(end, False) or strict or saving
        if dp[n].get('G', False):
            return cut
    return None


def main():
    evidence_parser(__doc__).parse_args()
    expected = ((11, 17, 695783, -46075), (4, 7, 101, 47), (1, 2, 1, 1),
                (10, 16, 171469, 6487), (12, 19, 1666997, -7153))
    for source, target, saving, row in zip(SOURCES, TARGETS, SAVINGS, expected):
        need(data(source) == row, 'retained integer row')
        pair(source, target, saving)
        x = cylinder(source, ternary=True)
        end = literal(x, source)
        need(literal(value(H, x), target) == value(H, end), 'ordinary open ternary window')
    need(compose(branch((1,)), H) == M, 'free first target one')
    need(compose(M, branch(Q)) == compose(branch((1, 1, 3)), M), 'unbounded Q dwell identity')
    for source, target, saving in zip(SOURCES, TARGETS, SAVINGS):
        if target[0] != 1:
            continue
        for r in (0, 1, 2, 10):
            pair(Q * r + source, (1,) + (1, 1, 3) * r + target[1:], r + saving)
    need(compose(H, branch(L)) == compose(branch(LP), G), 'entry identity')
    need(compose(G, branch(W)) == compose(branch(WP), H), 'exit identity')
    need(compose(G, branch(W)) == compose(branch(WP[1:]), M), 'M exit identity')
    need(compose(G, branch(P)) == compose(branch(J), G), 'main P loop')
    need(compose(G, branch(Q)) == compose(branch((1, 1, 3)), G), 'main Q loop')
    for tokens in ((3,), (4,), (4, 3), (0, 4, 2, 3, 1), (4,) * 7 + (3,)):
        source = L + tuple(e for j in tokens for e in SOURCES[j]) + W
        target = LP + tuple(e for j in tokens for e in TARGETS[j]) + WP
        k, a, n, d = data(source)
        kt, at, nt, _ = data(target)
        need((k, a) == (kt, at) and 8 * nt == 9 * n - 11 * d, 'complete window counts and conductor')
        need(sum(e > 1 for e in source) - sum(e > 1 for e in target) == 11 + sum(SAVINGS[j] for j in tokens), 'complete window rank')
        x = cylinder(source + P)
        literal(x, source + P)
        end = literal(x, source)
        need(literal(value(G, x), target) == value(G, end), 'ordinary complete inserted window')
        need(member(source) is not None, 'grammar accepts inserted window')
    for r, seed, end in ((1, 7, 7), (2, 19, 7), (3, 55, 55), (4, 163, 61)):
        z = dual_seed(P * r + Q)
        for _ in range(3 * r + 3):
            z, e = minus_step(z)
            need(e == 1, 'forced dual prefix exponent')
        need(z == seed == 1 + 2 * 3**r, 'uniform dual seed')
        if r in (2, 4):
            z, _ = minus_step(z)
        need(z == end, 'exact entry into obstructing cycle')
    for r, suffix in ((1, (2, 1, 2, 5)), (2, (3, 2, 5))):
        source = P * r + Q * 2
        target = (1,) * (3 * r + 3) + suffix
        z = dual_seed(source)
        for e in target:
            z, actual = minus_step(z)
            need(actual == e, 'repaired dual exact word')
        need(z == 1, 'second Q reaches dual one')
        mu = F(1, 3) * F(3**len(target), 3**len(source)) * F(2**sum(source), 2**sum(target))
        need(mu == F(3, 8), 'repaired chart slope')
    need(compose(H, branch(P)) == (F(3, 8), F(7, 8)), 'empty-output repayment')
    need(compose((F(4), F(13)), branch(P + Q)) == compose(branch((1,) * 6), H), 'different-beta exit survives')
    source, target = C2 * 7 + C1, TARGETS[4] * 7 + TARGETS[3]
    xs, ys = cycle(source), cycle(target)
    need(data(source)[:2] == (94, 149) and gcd(94, 149) == 1, 'primitive rational diagnostic counts')
    need(min(xs) > 2239 and min(ys) > 0, 'high positive rational source')
    need(xs[0].denominator > 1 and xs[0].denominator == ys[0].denominator, 'nonordinary full denominator equality')
    need(ys[0] == value(H, xs[0]), 'diagnostic target value')
    for name, labels in LABELS.items():
        word = tuple(e for s in labels for e in (1,) * s + (2, 2))
        need(data(word)[:2] == (58, 92), f'{name} declared counts')
        need(cycle(word)[0].denominator > 1, f'{name} rational scope')
        need(member(word) is None, f'{name} complete one-turn rejection')
    for multiplier, forcing, start, word in (
        (3, -1, 5, (1, 2)), (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, 13, (1, 1, 5)), (5, 1, 17, (1, 3, 3)), (3, 1, 1, (2,)),
    ):
        need(literal(F(start), word, multiplier, forcing) == start, 'native comparison cycle')
        need(member(word) is None, 'comparison has no strict accepted parsing')
    for source, target in ((C1, TARGETS[3]), (C2, TARGETS[4])):
        hm = (F(1, 3), F(-2, 3))
        need(compose(hm, branch(source, 3, -1)) == compose(branch(target, 3, -1), hm), 'correct sign-conjugate identity')
        need(compose(H, branch(source, 5)) != compose(branch(target, 5), H), 'multiplier-five distinction')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
