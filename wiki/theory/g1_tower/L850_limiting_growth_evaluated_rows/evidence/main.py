"""Exact finite algebra for L850, using integers and Fraction arithmetic.

Run from the repository root with uv run --no-sync python. Default and
--quick have identical coverage and finish in a few seconds. The runtime
closure is this file, tools.Checker, tools.evidence_parser and stdlib.
There are no external inputs, parallel jobs or private dependencies.
Checks root removal, odd content, integral chronological reconstruction,
formal contact, coefficient height, weighted price and an excess-content
mutation. Guards remain active under optimized Python. The limiting-growth
existence theorem is a proof, not an inference from these finite cases.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from functools import reduce

from tools import Checker, evidence_parser


def guard(ok, label):
    if not ok:
        raise ValueError(label)


def trim(p):
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def add(p, q):
    return trim(
        [
            (p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
            for i in range(max(len(p), len(q)))
        ]
    )


def scale(p, a):
    return trim([a * x for x in p])


def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    out[i + j] += a * b
    return trim(out)


def ev(p):
    return sum(a * 2**i for i, a in enumerate(p))


def divroot(p):
    if not any(p):
        return [F(0)]
    guard(len(p) > 1 and ev(p) == 0, 'exact root required')
    out = [F(-p[0], 2)]
    for a in p[1:-1]:
        out.append((out[-1] - a) / 2)
    guard(out[-1] == p[-1], 'highest coefficient')
    return trim(out)


def data(word, seed=1):
    odd, x = [0], [F(seed)]
    for bit in word:
        odd.append(odd[-1] + bit)
        x.append((3 * x[-1] + 1) / 2 if bit else x[-1] / 2)
    series = [F(bit, 3 ** odd[i + 1]) for i, bit in enumerate(word)]
    return odd, x, series


def matrix(word, u):
    odd, _, _ = data(word)
    out = []
    for h in range(len(word) - u):
        active = [b for b in range(1, u + 1) if word[b + h]]
        top = max((odd[b + h + 1] - odd[b] for b in active), default=0)
        out.append(
            [
                3 ** (top - odd[b + h + 1] + odd[b]) if b in active else 0
                for b in range(1, u + 1)
            ]
        )
    return out


def nullspace(rows, u):
    rows = [[F(x) for x in r] for r in rows]
    pivots = []
    for c in range(u):
        chosen = next((i for i in range(len(pivots), len(rows)) if rows[i][c]), None)
        if chosen is None:
            continue
        k = len(pivots)
        rows[k], rows[chosen] = rows[chosen], rows[k]
        a = rows[k][c]
        rows[k] = [x / a for x in rows[k]]
        for i in range(len(rows)):
            if i != k and rows[i][c]:
                a = rows[i][c]
                rows[i] = [x - a * y for x, y in zip(rows[i], rows[k])]
        pivots.append(c)
    basis = []
    for f in range(u):
        if f in pivots:
            continue
        w = [F(0)] * u
        w[f] = 1
        for i, c in enumerate(pivots):
            w[c] = -rows[i][f]
        den = lcm(*(x.denominator for x in w))
        w = [int(x * den) for x in w]
        content = reduce(gcd, w)
        basis.append([x // content for x in w])
    return basis


def reconstruct(word, u, w):
    odd, _, series = data(word)
    q = [3 ** odd[u - j] * w[u - j - 1] for j in range(u)]
    qf = mul(q, series)
    guard(not any(qf[u : len(word)]), 'contact')
    p = trim(qf[:u])
    guard(all(F(x).denominator == 1 for x in p), 'integer numerator')
    return p, trim(q)


def weights(word, u, q):
    odd, _, _ = data(word)
    guard(len(q) <= u, 'degree bound')
    w = [F(0)] * u
    for j, a in enumerate(q):
        w[u - j - 1] = F(a, 3 ** odd[u - j])
    guard(all(x.denominator == 1 for x in w), 'integer weights')
    return [int(x) for x in w]


def price(word, u, q):
    _, x, _ = data(word)
    return 2**u * sum(abs(a) * x[b + 1] for b, a in enumerate(weights(word, u, q)))


def literal_check(word, u, p, q):
    """Recompute the actual error after normalization by inverse transport."""
    odd, _, series = data(word)
    budget = price(word, u, q)
    for endpoint in (F(1), F(2), F(5, 7)):
        seed = endpoint
        for bit in reversed(word):
            seed = (2 * seed - 1) / 3 if bit else 2 * seed
        a, c = seed.numerator, seed.denominator
        form = c * ev(p) + a * ev(q)
        error = ev(q) * ev(series) - ev(p)
        tail = 2 ** len(word) * c * ev(q) * endpoint / 3 ** odd[-1]
        if not (
            form.denominator == 1
            and int(form) % 2 ** len(word) == 0
            and form == tail - c * error
            and abs(form) <= max(abs(a), c) * budget
        ):
            return False
    return True


def root_checks(checks):
    count = 0
    for bits in product((0, 1), repeat=7):
        word = list(bits) + [1, 1, 1, 1, 1]
        v = 7
        basis = nullspace(matrix(word, v), v)
        if not basis:
            continue
        for base in basis[:2]:
            p0, q0 = reconstruct(word, v, base)
            for g in (1, 2, 3):
                t = [1]
                for _ in range(g):
                    t = mul(t, [-2, 1])
                p, q = scale(mul(t, p0), 3**g), scale(mul(t, q0), 3**g)
                u = v + g
                w = weights(word, u, q)
                content = reduce(gcd, w)
                p, q = scale(p, F(1, content)), scale(q, F(1, content))
                before = price(word, u, q)
                pp, qq = p, q
                for _ in range(g):
                    pp, qq = divroot(pp), divroot(qq)
                odd, _, _ = data(word)
                m = min(odd[t + g] - odd[t] for t in range(u - g + 1))
                pp, qq = scale(pp, F(1, 3**m)), scale(qq, F(1, 3**m))
                ww = weights(word, v, qq)
                pcheck, qcheck = reconstruct(word, v, ww)
                checks.check(
                    f'row {count}: reconstruction and weighted content bound',
                    pp == pcheck
                    and qq == qcheck
                    and price(word, v, qq) * 2**g * 3**m <= comb(u - 1, g) * before
                    and max(map(abs, pp + qq)) <= max(map(abs, p + q)),
                )
                pg, qg, actual_g = p, q, 0
                while ev(pg) == ev(qg) == 0:
                    pg, qg = divroot(pg), divroot(qg)
                    actual_g += 1
                vv = u - actual_g
                mm = min(odd[t + actual_g] - odd[t] for t in range(vv + 1))
                pg, qg = scale(pg, F(1, 3**mm)), scale(qg, F(1, 3**mm))
                wg = weights(word, vv, qg)
                checks.check(
                    f'row {count}: maximal cancellation has nonzero evaluated pair',
                    (bool(ev(pg)) or bool(ev(qg)))
                    and reconstruct(word, vv, wg) == (pg, qg)
                    and price(word, vv, qg) * 2**actual_g * 3**mm
                    <= comb(u - 1, actual_g) * before,
                )
                checks.check(
                    f'row {count}: actual literal error, precision and height after removal',
                    literal_check(word, vv, pg, qg),
                )
                count += 1
    word = [1] * 20
    p0, q0 = reconstruct(word, 2, [-1, 1])
    g = 3
    t = mul(mul([-2, 1], [-2, 1]), [-2, 1])
    pp, qq = scale(mul(t, p0), 3**g), scale(mul(t, q0), 3**g)
    for _ in range(g):
        pp, qq = divroot(pp), divroot(qq)
    try:
        weights(word, 2, scale(qq, F(1, 3 ** (g + 1))))
    except ValueError:
        rejected = True
    else:
        raise ValueError('one excess factor of three mutation survived')
    checks.check(
        '768 primitive mixed-word rows: contact, content, height and price',
        count == 768,
    )
    checks.check('one excess factor of three mutation is rejected', rejected)
    checks.check(
        'strict rational exponent bounds', 7**6 < 2**17 and 3**3 < 2**5 and 5**3 < 2**7
    )


if __name__ == '__main__':
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    root_checks(checker)
    raise SystemExit(checker.finish())
