"""Integer and rational checks outside the clock recurrence."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path


U = 65536
root = 4503551994910841
if not (root**U < 2 ** (52 * U - 1) < (root + 1) ** U):
    raise ArithmeticError('root**U < 2**(52*U-1) < (root+1)**U')
L, R = F(4953, 3125), F(317, 200)
if not (2**4953 < 3**3125 and 3**200 < 2**317):
    raise ArithmeticError('2**4953 < 3**3125 and 3**200 < 2**317')
if not (3**22 < 2**35):
    raise ArithmeticError('3**22 < 2**35')

# Bound the shifts used in the fixed-width rows.
headers = {}
for row in (
    (Path(__file__).resolve().parents[1] / 'assets/headers.txt')
    .read_text()
    .splitlines()
):
    q, *widths = map(int, row.split())
    headers[q] = widths
if not (sorted(headers) == list(range(1, 23))):
    raise ArithmeticError('sorted(headers) == list(range(1, 23))')
for h, K in [(132, 11), (70, 2500), (81, 2500)]:
    for q, widths in headers.items():
        for m, w in enumerate(widths, 1):
            if w <= h:
                num = (F(3, 2) ** m - 1) * F(2) ** (w - h) + F(3**q, 2**h)
                if not ((2 + F(2 * 3**q, 2 ** (h + 1)) + num) / 3 < K):
                    raise ArithmeticError('(2 + F(2*3**q, 2**(h+1)) + num)/3 < K')
    if not (2 * K * F(2) ** (h - 155) / (1 - F(1, 2**36)) < F(1, 2**18)):
        raise ArithmeticError('2*K*F(2)**(h-155) / (1-F(1, 2**36)) < F(1, 2**18)')
    if not (2 * (K + 1) * F(2) ** (h - 155) / (1 - F(1, 2**120)) < F(1, 2**18)):
        raise ArithmeticError('2*(K+1)*F(2)**(h-155) / (1-F(1, 2**120)) < F(1, 2**18)')

# ln 2 > .693 and e > 2.718, by their elementary series.
if not (2 * sum(F(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(4)) > F('.693')):
    raise ArithmeticError(
        "2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(4)) > F('.693')"
    )
if not (
    sum([F(1), F(1), F(1, 2), F(1, 6), F(1, 24), F(1, 120), F(1, 720)]) > F('2.718')
):
    raise ArithmeticError(
        "sum([F(1), F(1), F(1,2), F(1,6), F(1,24), F(1,120), F(1,720)]) > F('2.718')"
    )
inv = F(1000, 693)
if not (inv / F('2.718') < F('.532')):
    raise ArithmeticError("inv/F('2.718') < F('.532')")


def bit(s):
    return (s + inv) / 2**s


error = (
    88 * F('.613') * (bit(18) + 2 * (bit(120) + F(12000, 2**120)))
    + inv / 2**17
    + F('.4') * inv / 256
)
if not (error < F('.008') <= F(525, U)):
    raise ArithmeticError("error < F('.008') <= F(525,U)")
if not (F('.197') <= F(12911, U)):
    raise ArithmeticError("F('.197') <= F(12911,U)")
print('Main smoothing error <', ceil(error * 10**6), 'millionths of a bit')

n, C, x = 7108, 170686, 48490392
r, e = n - 2400, F(47, 800)
if not (10400 < L * n + 4 < R * n + 5 < 12000):
    raise ArithmeticError('10400 < L*n+4 < R*n+5 < 12000')
if not (F(x, U) > R * n * e + F('78.016')):
    raise ArithmeticError("F(x,U) > R*n*e+F('78.016')")

# Four shortcut test. Simulating from a representative mod 16 suffices.
weights = []
for v in range(16):
    total = 0
    for k in range(24, 96):
        y = v + k * pow(3, n, 16)
        i = j = 0
        while i < 4:
            if y % 2:
                y = (3 * y + 1) // 2
                i += 1
                j += 1
            elif i == 3:
                break
            elif y % 4 == 0:
                y //= 4
                i += 2
            else:
                y = (3 * y + 2) // 4
                i += 2
                j += 1
            if k * 3**j >= 24 * 2**i:
                break
        if k * 3**j < 24 * 2**i:
            a, b = 0, 10**6
            while b - a > 1:
                m = (a + b) // 2
                if m**16 * k**15 >= 10**96:
                    b = m
                else:
                    a = m
            total += b
    weights.append(total)
if not (max(weights) <= 418000 and 1 - e > F(15, 16)):
    raise ArithmeticError('max(weights) <= 418000 and 1-e > F(15,16)')
if not (F(1, 20) - F(418, 3000 * 8) > F(1, 32)):
    raise ArithmeticError('F(1,20)-F(418,3000*8) > F(1,32)')
if not (96**47 < 2**800):
    raise ArithmeticError('96**47 < 2**800')
if not (96 * 3**2400 < 2**3811):
    raise ArithmeticError('96*3**2400 < 2**3811')
if not (70500 + F('.416') * (r + 120000 + 1) < F('.861') * (C - 2 * r)):
    raise ArithmeticError("70500 + F('.416')*(r+120000+1) < F('.861')*(C-2*r)")
if not (C + 3811 + 399922 <= 769037):
    raise ArithmeticError('C+3811+399922 <= 769037')
price = C - L * r + R * n * e + 81
if not (price + 266 < 164233 and price + 72 < 164039):
    raise ArithmeticError('price+266 < 164233 and price+72 < 164039')
print('Deficit margin above 78:', F(x, U) - R * n * e - 78)
print('Four-step weight at most', max(weights), 'millionths')
print('Timed and limiting upper costs:', price + 266, price + 72)

# Harmonic count. Bound the geometric tails of the two power errors by
# rounding their first terms and ratios upwards, using integer powers.
p = 211308591
total = 0
for power, factor, first, ratio in [
    (41, F('.0014'), F('.000000000000056'), F('.863')),
    (25, F('.00000000112'), F('.00000000000000051'), F('.932')),
]:
    if not (first**10 * (F('.049') * p / 30000) ** power > factor**10):
        raise ArithmeticError("first**10 * (F('.049')*p/30000)**power > factor**10")
    if not (ratio**10 * F('1.049') ** (power - 10) > 1):
        raise ArithmeticError("ratio**10 * F('1.049')**(power-10) > 1")
    total += F('.021') * p * first / (1 - ratio)
if not (total < F('.000002')):
    raise ArithmeticError("total < F('.000002')")
if not (F('.000024') * F('.049') * p > 248):
    raise ArithmeticError("F('.000024')*F('.049')*p > 248")
if not (F('.021') * p * 4 * 10**90 < F('2.718') ** 248):
    raise ArithmeticError("F('.021')*p*4*10**90 < F('2.718')**248")
if not (F('.00798') * 2**72 > 3 * 2**65 * (F('2.01') - L) * F('.694')):
    raise ArithmeticError("F('.00798')*2**72 > 3*2**65*(F('2.01')-L)*F('.694')")
