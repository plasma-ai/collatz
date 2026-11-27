"""Exact checks for the all-scale constant-code endpoint-ancestry barrier."""

from fractions import Fraction as F


def cycle(D, m):
    start, out = (m, [])
    while not out or m != start:
        if not (m > 0 and m not in out):
            raise ArithmeticError(
                'Certificate obligation failed: m > 0 and m not in out'
            )
        out.append(m)
        m = (3 * m - D) // 2 if m % 2 else m // 2
        if not len(out) <= 1000:
            raise ArithmeticError('Certificate obligation failed: len(out) <= 1000')
    return out


def check(D, m_end, h, b, depth=16):
    cyc = cycle(D, m_end)
    odds = [m for m in cyc if m % 2]
    if not (len(cyc) == b and len(odds) == h):
        raise ArithmeticError(
            'Certificate obligation failed: len(cyc) == b and len(odds) == h'
        )
    r = F(3**h, 2**b)
    prod = F(1)
    for m in odds:
        prod *= F(3 * m, 3 * m - D)
    if not (prod == r and r > 1):
        raise ArithmeticError('Certificate obligation failed: prod == r and r > 1')
    exceptional = []
    m = D // 3 + 1
    if m % 2 == 0:
        m += 1
    while F(3 * m, 3 * m - D) ** h > r:
        if m not in cyc:
            exceptional.append(m)
        m += 2
    cutoff = m
    C = r
    for m in exceptional:
        C *= F(3 * m, 3 * m - D)
    frontier = [(m_end, 0, 0)]
    visits = 0
    for _ in range(depth + 1):
        nxt = []
        for m, H, n in frontier:
            mult = F(3**H, 2**n)
            if not (mult * m / (m_end * C)) ** h <= r**H:
                raise ArithmeticError(
                    'Certificate obligation failed: (mult * m / (m_end * C)) ** h <= r ** H'
                )
            visits += 1
            nxt.append((2 * m, H, n + 1))
            if (2 * m + D) % 3 == 0:
                parent = (2 * m + D) // 3
                if not parent % 2 == 1:
                    raise ArithmeticError(
                        'Certificate obligation failed: parent % 2 == 1'
                    )
                nxt.append((parent, H + 1, n + 1))
        frontier = nxt
    return dict(
        D=D,
        cycle=cyc,
        rate=str(r),
        exceptional_odd_count=len(exceptional),
        first_nonexceptional_odd=cutoff,
        C_binary_size_bound=C.numerator.bit_length() - C.denominator.bit_length() + 1,
        inverse_histories_checked=visits,
        depth=depth,
    )


def sharp_e9(depth=22):
    lam2 = F(9, 8)
    if not (F(27, 26) ** 2 < lam2 and F(21, 20) ** 2 < lam2):
        raise ArithmeticError(
            'Certificate obligation failed: F(27, 26) ** 2 < lam2 and F(21, 20) ** 2 < lam2'
        )
    frontier = [(5, 0, 0)]
    visits = 0
    for _ in range(depth + 1):
        nxt = []
        for m, H, n in frontier:
            if not m >= 5:
                raise ArithmeticError('Certificate obligation failed: m >= 5')
            if not (F(3**H, 2**n) * m / 5) ** 2 <= lam2**H:
                raise ArithmeticError(
                    'Certificate obligation failed: (F(3 ** H, 2 ** n) * m / 5) ** 2 <= lam2 ** H'
                )
            visits += 1
            nxt.append((2 * m, H, n + 1))
            if (2 * m + 1) % 3 == 0:
                nxt.append(((2 * m + 1) // 3, H + 1, n + 1))
        frontier = nxt
    return dict(
        depth=depth,
        histories_checked=visits,
        exact_all_zero_min_slope='2',
        exact_all_zero_best_floor='3',
    )
