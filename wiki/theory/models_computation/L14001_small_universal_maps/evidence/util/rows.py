"""Exact arithmetic for the two residue allocations and small scalar runs.

The fixed parameters stay symbolic. The runs substitute M=C=S=1 only to
exercise individual paths. They do not simulate a universal input.
"""

from fractions import Fraction
from math import gcd


def _states(d):
    # (K, o) in z = K u^X v^Y + o. The two exceptional states omit u^X.
    if d == 35:
        return {
            'L': (7, 13),
            'H': (7, 19),
            'F': (7, 15),
            'D': (7, 27),
            'R': (5, 5),
            'U': (5, 24),
            'E': (5, 1),
            'A': (49, -31),
            'B': (2401, -26),
            'A!': (7**3852, -31 * 35**6),
            'B!': (7**62, -26 * 35**30),
            **{f'C{i}': (5, o) for i, o in enumerate((3, 12, 11, 2, 23))},
        }
    return {
        'L': (18, 8),
        'H': (18, 10),
        'F': (18, 4),
        'D': (18, 14),
        'R': (4, 3),
        'U': (12, 23),
        'E': (12, 9),
        'A': (9, 2),
        'B': (9, 16),
        **{f'C{i}': (12, o) for i, o in enumerate((5, 15, 12, 6, 1))},
    }


def _moves(d, prime, stride):
    # Source, local residue, destination, dx, dy, extra factor.
    odd = 6 if d == 35 else 2
    yield 'L', 0, 'L', -1, 0, 'alpha'
    yield 'L', 1, 'R', 0, 0, 1
    yield 'R', 0, 'R', 2, -1, 1
    yield 'R', 1, 'H', 0, 0, 1
    for w in (4,) if d == 35 else (4, 7):
        yield 'R', w, 'F', 0, 0, 1
    for s, p, t in [('D', 2, 'E'), ('H', 3, 'R'), ('F', stride, 'C0')]:
        yield s, 0, s, -p, 1, 1
        yield s, 1, t, 0, 0, 1
    for i, t in enumerate('FAABB'):
        yield f'C{i}', 0, f'C{(i + 1) % 5}', 3, -1, 1
        yield f'C{i}', 1, t, 0, 0, 1
    yield 'C0', odd, 'H', 0, 0, 1
    yield 'C3', odd, 'halt', 0, 0, 1
    for s, p, delta, h in [('A', 7, prime**2, prime**3), ('B', prime, 7, 49)]:
        yield s, 0, s, -p, delta, 1
        yield s, 1, 'E', 0, 0, 1
        if d == 35:
            yield s + '!', 1, 'U', 0, 0, f'beta^{h}'
        else:
            yield s, 2, 'U', -1, 0, f'beta^{h}'
    yield 'U', 0, 'U', 0, -1, f'beta^{7 * prime}'
    yield 'U', 1, 'D', 0, 0, 1
    yield 'E', 0, 'E', 1, -1, 1
    yield 'E', 1, 'D', 0, 0, 1
    yield 'E', odd, 'L', 0, 0, 1


def _table(check, d, states, moves, u, v):
    # Each entry represents (A*q+B)*factor+c. At 35 clear the denominator
    # of the slope in z. At 36 clear only that of the affine rule in q.
    rows = {0: (1, 0, 1, 0)}
    for s, w, t, dx, dy, factor in moves:
        k, o = states[s]
        r = (k * w + o) % d
        if r in rows:
            check(f'{d} collision at {r} from {s}', False)
            return {}
        if t == 'halt':
            rows[r] = (0, 0, 1, 0)
            continue
        h, c = states[t]
        ratio = Fraction(h, k) * Fraction(u) ** dx * Fraction(v) ** dy
        denominator = ratio.denominator
        if d == 36:
            denominator //= gcd(denominator, d, r - o)
        padding = 1
        while denominator > 1:
            g = gcd(d, denominator)
            if g == 1:
                check(f'{d} cannot clear denominator at {r}', False)
                return {}
            denominator //= g
            padding *= d
        scale = ratio * padding
        rows[r] = (d * scale, (r - o) * scale, factor, c * padding)

    stop = 32 if d == 35 else 30
    check(f'{d} complete residue allocation', set(rows) == set(range(d)))
    check(f'{d} halt residue {stop}', rows.get(stop) == (0, 0, 1, 0))
    # All symbolic factors are positive integers. The lower bound 1
    # suffices even for the negative offsets and for uniqueness of slope 1/d.
    check(
        f'{d} integral and positive on all continuing nonzero progressions',
        all(
            a.denominator == b.denominator == 1 and a > 1 and b >= 0 and b + c > 0
            for r, (a, b, _, c) in rows.items()
            if r not in (0, stop)
        ),
    )
    return rows


def _failures(check, d, states, rows, prime):
    # Address and jump exponents are multiples of 30. The untested
    # counter at failure is fixed modulo 60 by the two passes.
    m, b, a = (21, 24, 27) if d == 35 else (1, 4, 7)
    for s, p, other, exponent in [('A', 7, prime, b), ('B', prime, 7, a)]:
        check(
            f'{d} {s} failure remainder 1',
            pow(2, 30, p) == pow(3, 30, p) == pow(other, 60, p) == 1
            and 2**m * other**exponent % p == 1,
        )
        if d == 35:
            # Compare coefficients of v^Y and constants after the ordinary
            # high row at X=1. Exactly one division leads to the extra row.
            k, o = states[s]
            h, c = states[s + '!']
            slope, intercept, factor, offset = rows[o % d]
            r = 21 if s == 'A' else 14
            check(
                f'35 {s} overshoot through 0 to {r}',
                factor == 1
                and slope * k * 5 == d**2 * h
                and slope * (o // d) + intercept + offset == d * c
                and h + c > 0
                and (h + c) % d == r
                and h * (7**4 - 1) % d == 0,
            )


def _runs(check, d, states, rows, u, v, prime, stride):
    # Substitute small factors in the reconstructed rows and run literal
    # scalar steps, including each intermediate visit to the division row.
    factors = {1: 1, 'alpha': v ** (stride // 2)}
    for h in (prime**3, 49, 7 * prime):
        factors[f'beta^{h}'] = u ** (9 * h)
    table = {
        r: (int(a) * factors[f], int(b) * factors[f] + c)
        for r, (a, b, f, c) in rows.items()
    }

    def encode(s, x, y=0):
        k, o = states[s]
        return k * u**x * v**y + o

    seen = set()
    cases = [
        ('L', 9, 'B', 12),
        ('D', 12, 'L', 3),
        ('F', 10 * stride, 'F', 30),
        ('F', 5 * stride, 'H', 15),
        ('F', 3 * stride, 'halt', 0),
        ('F', 6 * stride, 'A', 18),
        ('F', 2 * stride, 'A', 6),
        ('F', 8 * stride, 'B', 24),
        ('A', 7, 'E', 0, prime**2),
        ('B', 6 * prime, 'D', 42),
        ('A', 8, 'U', 9 * prime**3, prime**2),
        ('B', prime + 1, 'D', 9 * 49 * (prime + 1)),
    ]
    if d == 36:
        cases.append(('L', 3, 'F', 20))
    for s, x, t, *target in cases:
        z = encode(s, x)
        end = 0 if t == 'halt' else encode(t, *target)
        for _ in range(10000):
            q, r = divmod(z, d)
            seen.add(r)
            a, b = table[r]
            z = a * q + b
            if z == end or z == 0 or z.bit_length() > 1_000_000:
                break
        check(f'{d} scalar path from {s}({x}) to {t}', z == end)
    check(f'{d} scalar paths use every residue', seen == set(range(d)))


def check_rows(check):
    """Run the finite row checks with the shared Checker's check method."""
    for d, u, v, prime, stride in ((35, 5, 7**4, 31, 50), (36, 2, 9, 11, 10)):
        states = _states(d)
        rows = _table(check, d, states, _moves(d, prime, stride), u, v)
        if rows:
            _failures(check, d, states, rows, prime)
            _runs(check, d, states, rows, u, v, prime, stride)
