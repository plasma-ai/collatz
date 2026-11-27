"""Exact literal W-return reconstruction and complete boundary mask checks."""

from __future__ import annotations

from .checks import require
from .exact import orbit


def cycle(word):
    """Return the exact rational closed source."""
    return orbit(word)[0]


def exact_rotation_regime(k, a):
    """Certify the small-defect phase regime by integers."""
    left, right = 2 ** (a * k), 3 ** (k * k)
    return max(left, right) <= 2 * min(left, right)


import random
from fractions import Fraction as F
from itertools import product
from math import gcd


def v2(x):
    require(x.denominator % 2, 'x.denominator % 2')
    return (x.numerator & -x.numerator).bit_length() - 1


def mod(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def get_source(macros):
    word = [a for q, s in macros for a in [1, q + 1] + [1] * (s - 2)]
    xs = cycle(word)
    if min(xs) <= 0:
        return None
    cuts = []
    offset = 0
    for q, s in macros:
        cuts.append(xs[offset])
        offset += s
    mx = max(cuts)
    h = mx.numerator.bit_length() - mx.denominator.bit_length()
    if mx < F(2) ** h:
        h -= 1
    if h < 1:
        return None
    b = 2**h

    def hole(x):
        return b <= x < 2 * b and mod(x, 4) == 3 and (3 * x + 1 >= 4 * b)

    if not all((hole(x) for x in cuts)):
        return None
    off = 0
    for q, s in macros:
        if any((x >= 4 * b or hole(x) for x in xs[off + 1 : off + s])):
            return None
        off += s
    ws, es, starts = ([], [], [])
    for i, ((q, s), x) in enumerate(zip(macros, cuts)):
        z = 9 * (x + 1) / 4
        require(v2(z - 1) == q, 'v2(z - 1) == q')
        w = z + 2**q - 1
        require(3 * b <= w < 6 * b, '3 * b <= w < 6 * b')
        starts.append(len(ws))
        local = []
        for _ in range(s):
            ws.append(w)
            e = 1 if w < 4 * b else 2
            es.append(e)
            local.append(e)
            w = 3 * w / 2**e
        require(
            w == 9 * (cuts[(i + 1) % len(cuts)] + 1) / 4,
            'w == 9 * (cuts[(i + 1) % len(cuts)] + 1) / 4',
        )
        require(sum((e - 1 for e in local)) == q, 'sum((e - 1 for e in local)) == q')
        require(local[-1] == 2, 'local[-1] == 2')
    k, a = (len(word), sum(word))
    require(len(ws) == k and sum(es) == a, 'len(ws) == k and sum(es) == a')
    return (word, xs, b, ws, es, starts)


def check_source(macros, src):
    word, xs, b, ws, es, starts = src
    k, a = (len(word), sum(word))
    require(
        gcd(k, a) == 1 and exact_rotation_regime(k, a),
        'gcd(k, a) == 1 and exact_rotation_regime(k, a)',
    )
    order = sorted(range(k), key=lambda j: ws[j])
    ranks = {j: r for r, j in enumerate(order)}
    require(
        all(((ranks[(j + 1) % k] - ranks[j]) % k == a % k for j in range(k))),
        'all(((ranks[(j + 1) % k] - ranks[j]) % k == a % k for j in range(k)))',
    )
    require(
        all((es[j] == 1 + (ranks[j] >= 2 * k - a) for j in range(k))),
        'all((es[j] == 1 + (ranks[j] >= 2 * k - a) for j in range(k)))',
    )
    require(
        all((es[(j - 1) % k] == 2 for j in starts)),
        'all((es[(j - 1) % k] == 2 for j in starts))',
    )
    for ell in range(1, min(k, 24) + 1):
        codes = {}
        for j in range(k):
            physical = tuple((word[(j + t) % k] for t in range(ell)))
            bulk = tuple((es[(j - 2 + t) % k] for t in range(ell + 1)))
            marks = tuple((t for t in range(ell) if physical[t] > 1))
            last = physical[marks[-1]] if marks else 0
            code = (bulk, marks, last)
            if code in codes:
                require(codes[code] == physical, 'codes[code] == physical')
            codes[code] = physical
            for p, nxt in zip(marks, marks[1:]):
                q = sum((bulk[t + 1] - 1 for t in range(p, nxt)))
                require(physical[p] == q + 1, 'physical[p] == q + 1')
    return (k, a, len(macros), b)


def count_masks(es):
    no, yes = (1, 0)
    for e in es:
        no, yes = (no + yes, no if e == 2 else 0)
    return no + yes


def run():
    rng = random.Random(1809)
    accepted = []
    for k, a in [(41, 65), (306, 485)]:
        es = [(j + 1) * a // k - j * a // k for j in range(k)]
        possible = [(j + 1) % k for j, e in enumerate(es) if e == 2]
        found = 0
        for _ in range(300):
            starts = []
            for i in rng.sample(possible, len(possible)):
                if rng.randrange(3) == 0 and all(
                    ((i - j) % k not in (1, k - 1) for j in starts)
                ):
                    starts.append(i)
            starts.sort()
            if len(starts) < 2:
                continue
            macros = []
            for i, j in zip(starts, starts[1:] + [starts[0] + k]):
                s = j - i
                q = sum((es[t % k] - 1 for t in range(i, j)))
                macros.append((q, s))
            src = get_source(macros)
            if src is None:
                continue
            accepted.append(check_source(macros, src))
            found += 1
        print('W literal controls', k, a, found)
    require(accepted, 'accepted')
    for k, a in [(41, 65), (306, 485)]:
        es = [(j + 1) * a // k - j * a // k for j in range(k)]
        for ell in range(1, 81):
            factors = {tuple((es[(j + t) % k] for t in range(ell))) for j in range(k)}
            require(len(factors) <= ell + 1, 'len(factors) <= ell + 1')
            for f in factors:
                d = f.count(2)
                require(
                    (a - k) * ell // k <= d <= ((a - k) * ell + k - 1) // k,
                    '(a - k) * ell // k <= d <= ((a - k) * ell + k - 1) // k',
                )
                require(
                    all((not f[j] == f[j + 1] == 1 for j in range(ell - 1))),
                    'all((not f[j] == f[j + 1] == 1 for j in range(ell - 1)))',
                )
                require(
                    all(
                        (not f[j] == f[j + 1] == f[j + 2] == 2 for j in range(ell - 2))
                    ),
                    'all((not f[j] == f[j + 1] == f[j + 2] == 2 for j in range(ell - 2)))',
                )
                masks = count_masks(f)
                require(
                    F(masks) <= F(4, 3) ** (ell + 1) * F(9, 8) ** d,
                    'F(masks) <= F(4, 3) ** (ell + 1) * F(9, 8) ** d',
                )
                if ell <= 10:
                    brute = sum(
                        (
                            all(
                                (
                                    (not bits[i] or f[i] == 2)
                                    and (i == 0 or not (bits[i] and bits[i - 1]))
                                    for i in range(ell)
                                )
                            )
                            for bits in product((0, 1), repeat=ell)
                        )
                    )
                    require(masks == brute, 'masks == brute')
    require(
        F(16, 15) ** 8 * F(9, 2) ** 3 < 3**5, 'F(16, 15) ** 8 * F(9, 2) ** 3 < 3 ** 5'
    )
    print(
        'mask factors checked through length 80; packing constant exact; controls',
        len(accepted),
    )
    print('first controls', accepted[:8])
