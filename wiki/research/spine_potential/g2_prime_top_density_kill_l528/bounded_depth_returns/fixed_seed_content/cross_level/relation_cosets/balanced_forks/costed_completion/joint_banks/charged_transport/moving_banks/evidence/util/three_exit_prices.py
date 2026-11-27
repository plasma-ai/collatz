"""Complete original-prefix price enumeration in the three-exit leading-zero dictionary."""

from math import gcd
from fractions import Fraction
import arithmetic as mb


def ck(ok, s):
    if not ok:
        raise AssertionError(s)


def rat(q):
    return [q.numerator, q.denominator]


def coeff(ex, z):
    n = ex['a'] * z + ex['b']
    j = ex['a'] * z + 2 * ex['b']
    c1 = -n - ex['b'] * ex['y']
    c0 = j - c1
    ck(c1 == n * n // 2 ** ex['T'] - j * ex['y'], 'two-prefix coefficient')
    return (c0, c1)


def shifted_rows(z, bank, H, j):
    out = []
    for e in bank:
        c0, c1 = coeff(e, z)
        T = e['T']
        out.append(tuple((c0 * H[T + j][k] + c1 * H[T + j + 1][k] for k in (1, 2))))
    return out


def mix(w, rows):
    return tuple((sum((wi * r[k] for wi, r in zip(w, rows))) for k in (0, 1)))


def val(r, z):
    return r[0] * z + r[1]


def det(r, s):
    return r[0] * s[1] - r[1] * s[0]


def original_price_scan(z, k, budget):
    H = mb.history(z, 20000)
    bank = mb.exits(z, H)[k : k + 3]
    tp = mb.bank_tuple(z, bank)
    prices = [sum(map(abs, coeff(e, z))) for e in bank]
    c = tp['Cs'][1] ** 2
    R = (tp['Cs'][2] // tp['Cs'][1]) ** 2
    tmax = int(
        Fraction(budget) / (prices[0] * c + min(prices[1], Fraction(prices[2], R)))
    )
    ck(tmax < 100000, 'finite-test cost ceiling')
    rows = shifted_rows(z, bank, H, 0)
    best = Fraction(0)
    win = None
    tested = 0
    enclosed = 0
    for t in range(tmax + 1):
        bound = (budget - prices[0] * c * t + prices[1] * t) // (
            prices[1] * R + prices[2]
        )
        for j in range(-bound, bound + 1):
            enclosed += 1
            ck(enclosed < 2000000, 'finite-test enumeration ceiling')
            if t == 0 and j <= 0 or gcd(t, j) != 1:
                continue
            w = (-c * t, t - R * j, j)
            cost = sum((p * abs(wi) for p, wi in zip(prices, w)))
            if cost > budget:
                continue
            row = mix(w, rows)
            if not val(row, z):
                continue
            tested += 1
            q = mb.Qfrac(row, z)
            if q > best:
                best = q
                g = gcd(*row)
                win = dict(
                    weights=w,
                    original_cost=cost,
                    raw_cost=sum(map(abs, w)),
                    primitive=[r // g for r in row],
                    value=val(row, z) // g,
                    Q=rat(q),
                )
    return dict(
        z=z,
        k=k,
        times=tp['times'],
        q=tp['q'][0],
        budget=budget,
        tested=tested,
        enclosed=enclosed,
        best_Q=rat(best),
        winner=win,
    )
