"""Exact finite certificates for UP on all horizons in a bounded scale sector.

This uses only the original sources m <= J**3.  An eight-step cycle identity
proves the infinite tail; a finite census alone is not the conclusion.
"""

from collections import Counter
from fractions import Fraction as F

from .model import window, two_step_price




def short_horizon_bases():
    """Complete positive endpoint progressions, independent of a source cutoff."""
    words = [(1, 1, 0)]
    rows = []
    for n in range(1, 11):
        children = []
        for r, q, o in words:
            children.append(((r + q * (r % 2)) // 2, q, o))
            children.append(((3 * (r + q * (1 - r % 2)) + 1) // 2,
                             3 * q, o + 1))
        words = children
        for h in range(n + 1):
            w = window(n, h)
            if w is None:
                continue
            j, A, D = w
            value = 0
            for r, q, o in words:
                head = A - D * r
                count = 0 if head <= 0 else (head + D * q - 1) // (D * q)
                value += 6**o * (count * head - D * q * count * (count - 1) // 2)
            ratio = F(value, A * 6**h)
            if ratio >= F(1, 2):
                raise AssertionError(("short-horizon S6", n, h, ratio))
            rows.append(dict(N=n, h=h, j=j, ratio=str(ratio)))
    return rows


def run():
    J = 32
    M = J**3
    x = list(range(M + 1))
    o = [0] * (M + 1)
    first = [None] * (M + 1)
    first[1] = first[2] = 0
    remaining = M - 2
    maxima = [(1, 0)] * (M + 1)  # lambda maximum as numerator / 2**time
    t = 0
    T = None
    rows = []
    tails = {}
    for j in range(1, J + 1):
        # A rational upper bound for j**(-1/5), certified by integers.
        a, b = 0, 10**6
        while a + 1 < b:
            mid = (a + b) // 2
            if j * mid**5 >= 10**30:
                b = mid
            else:
                a = mid
        tails[j] = F(5 * b, 16 * 10**6)
        if j * b**5 < 10**30:
            raise AssertionError("tail fifth-power certificate")

    base = []
    while t <= 200:
        N = t + 2
        if N >= 11:
            windows = [(h, *window(N, h)) for h in range(N + 1)
                       if window(N, h) is not None and window(N, h)[0] <= J]
            buckets = Counter()
            filled = 0
            for h, j, A, D in windows:
                if j**3 > 1 << (N - 1):
                    raise AssertionError("head is not in the first source period")
                while filled < j**3:
                    filled += 1
                    buckets[(x[filled], o[filled])] += 1
                price = 0
                for (y, p), count in buckets.items():
                    value, _, _ = two_step_price(y, p, A, D, N - 1)
                    price += count * value
                upper = F(price, A * 6**h) + tails[j]
                if upper >= F(1, 2):
                    raise AssertionError(("UP counterexample", N, h, j, upper))
                rows.append(dict(N=N, h=h, j=j, sources=j**3,
                                 upper=str(upper)))

        if T is not None:
            if any(y not in (1, 2) for y in x[1:]):
                raise AssertionError("a certified cycle source left its cycle")
            hmin = next(h for h in range(N + 1) if 3**h > 1 << N)
            weights = sum(6**p for p in o[1:])
            envelope = F(36 * weights, 6**hmin)
            if envelope >= F(3, 16):
                raise AssertionError(("infinite-tail base is unpaid", N, envelope))
            base.append(dict(N=N, t=t, hmin=hmin, weight_sum=str(weights),
                             envelope=str(envelope)))

        t += 1
        powers3 = [3**p for p in range(max(o) + 2)]
        for m in range(1, M + 1):
            if x[m] & 1:
                x[m] = (3 * x[m] + 1) // 2
                o[m] += 1
            else:
                x[m] //= 2
            old_q, old_t = maxima[m]
            q = powers3[o[m]]
            if q << old_t > old_q << t:
                maxima[m] = (q, t)
            if first[m] is None and x[m] <= 2:
                first[m] = t
                remaining -= 1
        if T is None and remaining == 0:
            T = t

    if T != 193:
        raise AssertionError("cycle entrance horizon certificate")
    # Exact inequalities used to lift the eight bases to every later N.
    if 3**5 >= 2**8 or len(base) != 8:
        raise AssertionError("eight-step contraction premises")
    # The cycle identity lambda_(t+2)=(3/4)lambda_t certifies each
    # maximum forever.  Bound its alpha power by max(1,lambda**2).
    square_budget = sum((q*q + (1 << (2*b)) - 1) >> (2*b)
                        for q, b in maxima[1:])
    if square_budget * 50 >= 1 << 48:
        raise AssertionError("fixed-source head does not pay scales 33..64")
    if 3**5 * 512**3 < 125**5:
        raise AssertionError("rational tail for scales 33..64")
    # At j>=33: known head < B/2**48.  At j<=64: unknown source tail
    # < (5/16)j(j/M)**(3/5) <= 12/25.  No more sources are tested.
    band_upper = F(square_budget, 1 << 48) + F(12, 25)
    if band_upper >= F(1, 2):
        raise AssertionError("all-horizon band extension")
    prefix_budgets = {}
    cumulative = 0
    for m in range(1, M + 1):
        q, b = maxima[m]
        cumulative += (q*q + (1 << (2*b)) - 1) >> (2*b)
        if m & (m - 1) == 0:
            prefix_budgets[m] = cumulative
    short = short_horizon_bases()
    worst = max(rows, key=lambda r: F(r["upper"]))
    result = dict(J=J, M=M, cycle_entry_horizon=T,
                  last_sources=[m for m in range(1, M + 1) if first[m] == T],
                  tested_child_horizons=[11, T + 9], finite_windows=len(rows),
                  worst=worst, infinite_tail_bases=base, square_budget=square_budget,
                  prefix_square_budgets=prefix_budgets, analytic_band=[33, 64],
                  band_upper=str(band_upper), short_horizon_bases=short, rows=rows)
    return result
