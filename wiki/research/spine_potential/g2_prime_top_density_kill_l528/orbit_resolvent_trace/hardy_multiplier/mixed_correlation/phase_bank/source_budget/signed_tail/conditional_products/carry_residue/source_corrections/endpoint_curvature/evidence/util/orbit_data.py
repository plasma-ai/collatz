"""Exact orbit and full-pd helpers.

All inequality decisions use integers/Fractions. No quadrature. Finite
completed orbits certify full pd by checking the tail to the 1,2 cycle.
"""


def T(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def depth(x):
    z = x + 1
    return (z & -z).bit_length() - 1


def orbit(n, a=3, c=1, cap=3000):
    xs, seen = ([], {})
    while n not in seen and len(xs) < cap:
        seen[n] = len(xs)
        xs.append(n)
        n = T(n, a, c)
    return (xs, (seen.get(n), n))


def full_pd(xs, cycle_start, k):
    if not cycle_start is not None:
        raise AssertionError('Required check: cycle_start is not None')
    cycle = xs[cycle_start:]
    future = xs[k:] + cycle
    return all((depth(x) <= depth(xs[k]) + 2 * h // 3 for h, x in enumerate(future)))


def packet_labels(xs):
    labels, j = ([], 0)
    for x in xs:
        if x % 2:
            labels.append('B')
            j = 0
        else:
            j += 1
            labels.append('A1' if j % 2 else 'A0')
    return labels
