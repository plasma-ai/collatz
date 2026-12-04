"""Full native affine replay of the early donor and its canonical clocks."""

from fractions import Fraction as F

from .common import need

A0, DA = (121033243190, 125524238436)
N0, DN = (181549864782, 188286357654)
D = 3**23
JSTAR = 326211293769454532
GUARD = 79740531530516
PERIOD = 3**31
INVERSE = "001000010001110001111100111011101110111111111011110111"
C = 1058673301032856


def valuation3(x):
    need("x", x)
    v = 0
    while not x % 3:
        v += 1
        x //= 3
    return v


def normalization(j, precision=100):
    N = N0 + DN * j
    z = pow(2, N, 3 ** (55 + precision))
    numerator = 2**86 * z - 503098316049809038952223112
    need("numerator % 3 ** 55 == 0", numerator % 3**55 == 0)
    v = valuation3(numerator)
    need("v < 55 + precision", v < 55 + precision)
    return v - 55


def verify(j):
    need("(j - GUARD) % PERIOD == 0", (j - GUARD) % PERIOD == 0)
    A, N = (A0 + DA * j, N0 + DN * j)
    need("N == 3 * (A - 2) // 2", N == 3 * (A - 2) // 2)
    r = normalization(j)
    prec = 60 + r
    z = pow(2, N, 3**prec)
    price = (F(2**36, D), F(17 * 2**30, D) - 4)
    W = (price[0] * F(27, 16), (27 * price[1] + 12) / 16)
    peak = (F(27, 16), F(12, 16))
    rr = (F(27, 16), F(12, 16))
    prices = [rr]
    for i, bit in enumerate(INVERSE):
        den = max(W[0].denominator, W[1].denominator)
        a, b = (int(W[0] * den), int(W[1] * den))
        need("(a * z + b) % den == 0", (a * z + b) % den == 0)
        need(
            "a > 0 and N > abs(b - den).bit_length()",
            a > 0 and N > abs(b - den).bit_length(),
        )
        if bit == "0":
            W = (2 * W[0], 2 * W[1] - 1)
            rr = (2 * rr[0], 2 * rr[1] - 1)
        else:
            need("(a * z + b) // den % 3 == 0", (a * z + b) // den % 3 == 0)
            W = (W[0] * F(2, 3), W[1] * F(2, 3))
            rr = (rr[0] * F(2, 3), rr[1] * F(2, 3))
        if rr[0] > peak[0] or (rr[0] == peak[0] and rr[1] > peak[1]):
            peak = rr
        prices.append(rr)
    need(
        "rr == (F(2 ** 50, 3 ** 32), -F(C, 3 ** 32))",
        rr == (F(2**50, 3**32), -F(C, 3**32)),
    )
    need(
        "W == (F(2 ** 86, 3 ** 55), -F(503098316049809038952223112, 3 ** 55))",
        W == (F(2**86, 3**55), -F(503098316049809038952223112, 3**55)),
    )
    need("rr[0] < 1 and rr[1] < 0", rr[0] < 1 and rr[1] < 0)
    need("exact affine peak", peak == (F(8192, 9), -F(1919, 9)))
    for a, b in prices:
        need(
            "peak dominates for every R >= 28",
            peak[0] >= a and 28 * (peak[0] - a) + peak[1] - b >= 0,
        )
    canonical = (W[0] * F(2, 3) ** r, W[1] * F(2, 3) ** r)
    den = max(canonical[0].denominator, canonical[1].denominator)
    a, b = (int(canonical[0] * den), int(canonical[1] * den))
    need("(a * z + b) % den == 0", (a * z + b) % den == 0)
    need(
        "b % 2 == 0 and (a * z + b) // den % 3 != 0",
        b % 2 == 0 and (a * z + b) // den % 3 != 0,
    )
    V = canonical
    for _ in range(r):
        need("V[1].numerator % 2 == 0", V[1].numerator % 2 == 0)
        V = (V[0] * F(3, 2), V[1] * F(3, 2))
    need("V == W", V == W)
    for bit in reversed(INVERSE):
        den = max(V[0].denominator, V[1].denominator)
        a, b = (int(V[0] * den), int(V[1] * den))
        need("(a * z + b) % den == 0", (a * z + b) % den == 0)
        if bit == "1":
            need("b % 2 == 0", b % 2 == 0)
            V = (V[0] * F(3, 2), V[1] * F(3, 2))
        else:
            need("b % 2 == 1", b % 2 == 1)
            V = (V[0] / 2, (V[1] + 1) / 2)
    need(
        "V == (price[0] * F(27, 16), (27 * price[1] + 12) / 16)",
        V == (price[0] * F(27, 16), (27 * price[1] + 12) / 16),
    )
    return dict(
        j=j,
        A=A,
        N=N,
        normalization=r,
        original_clock=4,
        donor_clock=54 + r,
        terminal_original_clock=N + 36,
        terminal_donor_clock=N + 86 + r,
        terminal_donor_odds=A + 55 + r,
        peak_coefficient=str(peak[0]),
        peak_constant=str(peak[1]),
    )
