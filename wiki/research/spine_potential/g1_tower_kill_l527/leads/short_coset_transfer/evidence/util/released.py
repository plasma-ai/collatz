"""Exact character minima of actual released-order Padé images."""

from itertools import product
from math import gcd, isqrt

from flint import fmpz_mat

from .condensation import shifted_pair

ORDERS = (4, 6, 8, 10, 12, 16)
MARGINS = {
    'alternating': (127, 303, 547, 867, 1256, 2247),
    'binary': (132, 303, 583, 923, 1343, 2418),
}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def gauss(rows, check):
    """Reduce a full-rank two-row basis with an exact unimodular witness."""
    v, w = [list(row) for row in rows]
    tv, tw = [1, 0], [0, 1]
    while True:
        if dot(w, w) < dot(v, v):
            v, w, tv, tw = w, v, tw, tv
        vv = dot(v, v)
        mu = (2 * dot(v, w) + vv) // (2 * vv)
        if mu == 0:
            break
        w = [a - mu * b for a, b in zip(w, v)]
        tw = [a - mu * b for a, b in zip(tw, tv)]
    check('Gauss length ordering', dot(v, v) <= dot(w, w))
    check('Gauss projection bound', 2 * abs(dot(v, w)) <= dot(v, v))
    check('Gauss unimodular witness', abs(tv[0] * tw[1] - tv[1] * tw[0]) == 1)
    check(
        'Gauss witness replay',
        [sum(tv[i] * rows[i][j] for i in range(2)) for j in range(2)] == v
        and [sum(tw[i] * rows[i][j] for i in range(2)) for j in range(2)] == w,
    )
    return [v, w], [tv, tw]


def character_minimum(rows, check):
    """Minimize L1 exactly among rows whose first coordinate is nonzero mod 3."""
    reduced, transform = gauss(rows, check)
    v, w = reduced
    escapes = [r for r in reduced if r[0] % 3]
    check('nonzero character', bool(escapes))
    radius = min(sum(map(abs, r)) for r in escapes)
    determinant = abs(v[0] * w[1] - v[1] * w[0])
    bound = isqrt(radius * radius * dot(v, v) // (determinant * determinant))
    check('certified coefficient range', bound <= 1)
    best = None
    for y in range(-bound, bound + 1):
        candidates = {-2, -1, 0, 1, 2}
        for i in range(2):
            if v[i]:
                q = (-y * w[i]) // v[i]
                candidates.update(range(q - 2, q + 4))
        for x in sorted(candidates):
            value = [x * v[j] + y * w[j] for j in range(2)]
            if value[0] % 3 == 0:
                continue
            norm = sum(map(abs, value))
            if best is None or norm < best['norm']:
                best = {
                    'norm': norm,
                    'value': value,
                    'coefficients': [
                        x * transform[0][j] + y * transform[1][j] for j in range(2)
                    ],
                }
    check('minimum within initial radius', best is not None and best['norm'] <= radius)
    best.update(basis=reduced, determinant=determinant)
    return best


def check_released(checker, bits, coefficients, bank_mod, quick=False):
    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    for p, q, r, s in product(range(-2, 3), repeat=4):
        if p * s == q * r or p % 3 == r % 3 == 0:
            continue
        result = character_minimum([[p, q], [r, s]], check)
        direct = min(
            abs(u * p + v * r) + abs(u * q + v * s)
            for u, v in product(range(-12, 13), repeat=2)
            if (u * p + v * r) % 3
        )
        check('small character census', result['norm'] == direct)

    # A released-order combination is not exhausted by modified-tape normal pairs.
    def pair(tape, m, n):
        return shifted_pair(tape, m, n, coefficients, bank_mod, check)[1]

    tape = [0, 0, 1, 0, 0] + [0] * 30
    high, low = pair(tape, 3, 2), pair(tape, 3, 1)
    check('nonexhaustion high pair', high == (997681239807257729, 948022194625003649))
    check('nonexhaustion low pair', low == (2669583109097, 2536706047977))
    a, b = (high[i] + low[i] for i in range(2))
    content = gcd(a, b)
    mixed = (a // content, b // content)
    check('nonexhaustion mixed pair', mixed == (498841954695183413, 474012365665525813))
    modified = {pair([0, *word] + [0] * 30, 3, 2) for word in product((0, 1), repeat=4)}
    check('all sixteen normal pairs considered', len(modified) == 16)
    check('released pair outside modified normal family', mixed not in modified)

    for name, tape in (
        ('alternating', [j % 2 for j in range(len(bits))]),
        ('binary', bits),
    ):
        cumulative = []
        total = 0
        for bit in tape:
            total += bit
            cumulative.append(total)

        def t(j):
            return 2 * j * j + 8 * j + cumulative[j]

        def u(j):
            return 2 * j * j + 7 * j + cumulative[j]

        for pos, n in enumerate(ORDERS[:1] if quick else ORDERS):
            m = 4 * n
            pairs = [pair(tape, m, k) for k in range(n - 2, n + 1)]
            matrix = fmpz_mat([[a, 243 * b] for a, b in pairs])
            h, transform = matrix.hnf(transform=True)
            check(
                'weighted Hermite witness',
                transform * matrix == h and abs(int(transform.det())) == 1,
            )
            keep = [i for i in range(3) if h[i, 0] or h[i, 1]]
            rows = [[int(h[i, j]) for j in range(2)] for i in keep]
            result = character_minimum(rows, check)
            a, weighted_b = result['value']
            check('weight retained', weighted_b % 243 == 0)
            b = weighted_b // 243
            combination = [
                sum(
                    result['coefficients'][i] * int(transform[keep[i], j])
                    for i in range(2)
                )
                for j in range(3)
            ]
            check(
                'minimizer in actual image',
                [sum(combination[i] * pairs[i][j] for i in range(3)) for j in range(2)]
                == [a, b],
            )
            error, ternary = t(m) + (n - 2) * (t(m) - t(m - 1)), u(m - n - 1)
            check(
                'original bank error',
                (b * bank_mod(tape, error + 64) - a) % (1 << error) == 0,
            )
            check('all integer residues escaped', a % 3 != 0)
            index = result['determinant'] // 243
            omega = index // (2**error * 3**ternary)
            check(
                'complete index',
                index == 2**error * 3**ternary * omega and gcd(omega, 6) == 1,
            )
            for i in range(3):
                for j in range(i + 1, 3):
                    delta = abs(pairs[i][0] * pairs[j][1] - pairs[j][0] * pairs[i][1])
                    e = t(m) + (n - 2 + i) * (t(m) - t(m - 1))
                    v = u(m - (n - 2 + j) - 1)
                    check(
                        'pairwise exact valuations',
                        delta % (2**e * 3**v) == 0
                        and gcd(delta // (2**e * 3**v), 6) == 1,
                    )
            margin = error - result['norm'].bit_length()
            check('retained character minimum', margin == MARGINS[name][pos])
            v, w = result['basis']
            kernel_line = v[0] % 3 == 0 and dot(v, v) < dot(w, w)
            expected_kernel = n in ((12, 16) if name == 'alternating' else (6, 10))
            check('shortest-line character failure', kernel_line == expected_kernel)
            control = [
                [1 << error, 0],
                [-243 * 3**ternary * omega, 243 * 3**ternary * omega],
            ]
            counter = character_minimum(control, check)
            check(
                'control has same full index',
                counter['determinant'] == result['determinant'],
            )
            check(
                'control minimum exactly dyadic precision',
                counter['norm'] == 1 << error,
            )
            if name == 'alternating':
                product_a = 1
                for j in range(1, n // 2):
                    product_a *= (3 ** (8 * j) - 2 ** (8 * j)) // 5
                extra = 1 if n <= 8 else 7
                check('finite sharper periodic index', omega * extra == product_a)
            print(
                f'character {name} n={n}: E={error}, norm_bits={result["norm"].bit_length()}, margin={margin}, omega={omega}'
            )
