"""Exact finite unit paths and the slope-only phase filter."""

from .core import need, valuation


def slope_candidates(w):
    """Every proper preceding arc must have slope below one."""
    n = len(w)
    out = []
    for i in range(n):
        k = e = 0
        for d in range(1, n):
            a = w[(i - d) % n]
            k += a + 4
            e += a + 8
            if 3**k >= 2**e:
                break
        else:
            out.append(i)
    return out


def finite_path(depth):
    """One actual integer minimum through 0^d to its past and 3^d future."""
    m2, m3 = (2 ** (11 * depth + 1), 3 ** (4 * depth + 4))
    r2 = -2203 * pow(139, -1, m2) % m2
    r3 = 83 * pow(175, -1, m3) % m3
    x = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3)
    if x < 131:
        x += m2 * m3
    before = []
    v = x
    for _ in range(depth):
        top = 256 * v - 83
        need(top % 81 == 0, 'exact obligation: top % 81 == 0')
        v = top // 81
        before.append(v)
        need(
            v > x and v % 2 == 1 and (v % 81 == 50),
            'exact obligation: v > x and v % 2 == 1 and (v % 81 == 50)',
        )
    before.reverse()
    after = []
    v = x
    for _ in range(depth):
        top = 2187 * v + 2203
        need(top % 2048 == 0, 'exact obligation: top % 2048 == 0')
        v = top // 2048
        after.append(v)
        need(
            v > x and v % 2 == 1 and (v % 81 == 50),
            'exact obligation: v > x and v % 2 == 1 and (v % 81 == 50)',
        )
    path = before + [x] + after
    w = [0] * depth + [3] * depth
    actual = path[0] if depth % 2 == 0 else 2 * path[0] + 1
    actual_start = actual
    physical_values = []
    for i, a in enumerate(w):
        sheet = (i + depth) % 2
        need(
            actual == (path[i] if sheet == 0 else 2 * path[i] + 1),
            'exact obligation: actual == (path[i] if sheet == 0 else 2 * path[i] + 1)',
        )
        word = [1] * a + ([3, 1, 2, 1] if sheet == 0 else [1, 2, 1, 5])
        for e in word:
            physical_values.append(actual)
            need(
                actual > 0 and actual % 2 == 1,
                'exact obligation: actual > 0 and actual % 2 == 1',
            )
            top = 3 * actual + 1
            need(valuation(top, 2) == e, 'exact obligation: valuation(top, 2) == e')
            actual = top // 2**e
    need(
        actual == (path[-1] if depth % 2 == 0 else 2 * path[-1] + 1),
        'exact obligation: actual == (path[-1] if depth % 2 == 0 else 2 * path[-1] + 1)',
    )
    need(actual != actual_start, 'exact obligation: actual != actual_start')
    need(min(path) == x, 'exact obligation: min(path) == x')
    need(
        min(physical_values + [actual]) == x,
        'exact obligation: min(physical_values + [actual]) == x',
    )
    need(
        len(set(physical_values + [actual])) == len(physical_values) + 1,
        'exact obligation: len(set(physical_values + [actual])) == len(physical_values) + 1',
    )
    return dict(
        depth=depth,
        minimum=str(x),
        bits=x.bit_length(),
        start=str(actual_start),
        end=str(actual),
        modulus=str(m2 * m3),
        odd_physical_steps=len(physical_values),
    )
