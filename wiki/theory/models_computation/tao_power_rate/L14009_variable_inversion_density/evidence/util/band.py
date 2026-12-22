"""Check the rational arithmetic for band.md."""

from fractions import Fraction as F


# k, exponent times 10,000, three lower coefficients, max c/c(5),
# mass cost, terminal entropy range (in thousandths of a bit),
# minimum slack (in the same units), weight, starting credit.
params = [
    (11, 8400, 81810, 205869, 368516, 35, 11, 4512, 36, 1, 500),
    (19, 9092, 74327, 201811, 379002, 732, 15, 24234, 17, F(5, 2), 475),
    (20, 9148, 73752, 201486, 379864, 64, 12, 25423, 12, F(5, 2), 475),
]
B = 2**18
beta = F(484, 1000)
lo = F(1584, 1000)
hi = F(1585, 1000)
if not (2**1584 < 3**1000 < 2**1585):
    raise ArithmeticError('2**1584 < 3**1000 < 2**1585')
if not (160 < 3 * 2**6):
    raise ArithmeticError('160 < 3*2**6')
if not (5**3 < 2**7):
    raise ArithmeticError('5**3 < 2**7')
# Since 3/32 + 2^-256 < 1/10, the entropy is at most h - 3.
if not (F(3, 32) + F(1, 2**256) < F(1, 10)):
    raise ArithmeticError('F(3, 32) + F(1, 2**256) < F(1, 10)')
for k, a, p, long, short, ratio, loss, span, slack, w, b in params:
    if not (p**10000 * 4**a <= B**10000):
        raise ArithmeticError('p**10000 * 4**a <= B**10000')
    if not (long**10000 * 4**a <= B**10000 * 3**a):
        raise ArithmeticError('long**10000 * 4**a <= B**10000 * 3**a')
    if not (short**10000 * 2**a <= B**10000 * 3**a):
        raise ArithmeticError('short**10000 * 2**a <= B**10000 * 3**a')
    if not (ratio**10000 * 160**a < 2 ** (loss * 10000) * 3**a):
        raise ArithmeticError('ratio**10000 * 160**a < 2**(loss * 10000) * 3**a')
    if not (b + slack >= 484):
        raise ArithmeticError('b + slack >= 484')
    # 160/3 < 2^6, and there are at most Q+1 possible crossing sites.
    if not (-3 * (1 + w) + 6 * w + F(span, 1000) < 31):
        raise ArithmeticError('-3 * (1 + w) + 6 * w + F(span, 1000) < 31')
    # Q a power of 3, log Q >= 2000.
    if not (w * F(7, 3) + F(span, 1000) < 32):
        raise ArithmeticError('w * F(7, 3) + F(span, 1000) < 32')
    if not (1 + F(32, 2000) < F(7, 8) * beta * F(24, 10)):
        raise ArithmeticError('1 + F(32, 2000) < F(7, 8) * beta * F(24, 10)')
    loss_rate = 1 - F(a, 10000)
    print(
        f'k={k}, cost {loss + 3}, through heights',
        [int((e - loss - 3) / loss_rate) for e in (256, 65536)],
    )
    if k == 20:
        if not (2000 * loss_rate + loss + 6 < 256):
            raise ArithmeticError('2000 * loss_rate + loss + 6 < 256')
        if not ((6 * ratio) ** 10000 * 160**a < 2 ** (14 * 10000) * 3**a):
            raise ArithmeticError(
                '(6 * ratio)**10000 * 160**a < 2**(14 * 10000) * 3**a'
            )
        scale = F(24, 10) * beta
        if not (6 * (scale - 1 - F(69, 4000)) > scale - F(7, 2) * loss_rate > 0):
            raise ArithmeticError(
                '6 * (scale - 1 - F(69, 4000)) > scale - F(7, 2)*loss_rate > 0'
            )
        if not (2840 * loss_rate + 14 < 256):
            raise ArithmeticError('2840 * loss_rate + 14 < 256')
        if not (769037 * loss_rate + 14 < 65536):
            raise ArithmeticError('769037 * loss_rate + 14 < 65536')
        print(
            'Conditioning on time reduces k=20 cost to 14, through heights 2840 and 769037.'
        )

# ln 2 > 0.693 by the first three positive terms of 2 atanh(1/3).
log2_lower = F(693, 1000)
if not (sum(F(2, i * 3**i) for i in (1, 3, 5)) > log2_lower):
    raise ArithmeticError('sum(F(2, i*3**i) for i in (1, 3, 5)) > log2_lower')
for h, t, retained, ln_bound in [
    (256, F(237, 100), F(1, 64), 7),
    (2000, F(24, 10), F(1, 8), 9),
]:
    if not (1 + F(31, h) < (1 - retained) * beta * t):
        raise ArithmeticError('1 + F(31, h) < (1-retained) * beta * t')
    j = t * h + 3
    if not (F(27, 10) ** ln_bound > j):
        raise ArithmeticError('F(27, 10)**ln_bound > j')
    # e > 2.7 from the first six terms.
    if not (1 + 1 + F(1, 2) + F(1, 6) + F(1, 24) + F(1, 120) > F(27, 10)):
        raise ArithmeticError(
            '1 + 1 + F(1, 2) + F(1, 6) + F(1, 24) + F(1, 120) > F(27, 10)'
        )
    syr = F('3.47606') * log2_lower
    ordinary = F('10.42818') * log2_lower - 1
    if not (syr * (h - hi) > j and syr > t):
        raise ArithmeticError('syr * (h-hi) > j and syr > t')
    if not (ordinary * (h - hi) > (1 + hi) * j + (1 + ln_bound) / (3 * log2_lower)):
        raise ArithmeticError(
            'ordinary*(h-hi) > (1+hi)*j + (1+ln_bound)/(3*log2_lower)'
        )
    if not (ordinary > (1 + hi) * t + 1 / (3 * h * log2_lower)):
        raise ArithmeticError('ordinary > (1+hi)*t + 1/(3*h*log2_lower)')
