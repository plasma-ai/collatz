"""Exact first tests of congruence closure with unrestricted repetition.

No integer closed source is constructed. All checks use explicit exceptions.
Each lift is one exact paired segment of two ordinary trajectories. Its pair
endpoints close modulo L; membership in one closed ordinary orbit is absent.
"""

from collections import deque
from fractions import Fraction as F
from math import gcd
import json


def must(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(x):
    must(x != 0, 'zero valuation')
    return (x & -x).bit_length() - 1


def val(x, p):
    k = 0
    while x and x % p == 0:
        k += 1
        x //= p
    return k


def affine_power(n, k, q, count, modulus):
    """Power of x -> (n*x+k)/q over an odd modulus."""
    r = n * pow(q, -1, modulus) % modulus
    s = k * pow(q, -1, modulus) % modulus
    ar, br = 1, 0
    while count:
        if count & 1:
            ar, br = ar * r % modulus, (r * br + s) % modulus
        r, s = r * r % modulus, s * (r + 1) % modulus
        count >>= 1
    return ar, br


H, B, d, u0 = 1, 2, 31, 95
A = [(1, False)] * 5 + [(4, False)]
Q = list(
    zip(
        [1, 1, 1, 1, 1, 4, 2, 2, 3, 3, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 2],
        [False] * 5
        + [
            True,
            False,
            False,
            True,
            False,
            False,
            False,
            False,
            False,
            False,
            True,
            False,
            False,
            False,
            False,
            False,
        ],
    )
)
word = A + Q

# Retain both outgoing edges at every reversal-eligible vertex.
todo = deque(range(1, 11, 2))
vertices = set(todo)
edges = {}
while todo:
    u = todo.popleft()
    z = 3 * u - d * (B - 1)
    e = v2(z)
    v = z >> e
    edges[u] = [(v, e, False)] + ([(-v, e, True)] if e > H else [])
    for w, _, _ in edges[u]:
        if w not in vertices:
            vertices.add(w)
            todo.append(w)
must(len(vertices) == 45, 'complete graph size')

u, n, q, k = u0, 1, 1, 0
phases = []
reversals = []
for e, flip in word:
    vv = ((3 * u - d * (B - 1)) >> e) * (-1 if flip else 1)
    must((vv, e, flip) in edges[u], 'edge in complete graph')
    kk = (3 * u + d) // B if flip else d
    if flip:
        must(e > H and (3 * u + d) % B == 0, 'integer reversal forcing')
        reversals.append((u, vv, e))
    phases.append((u, e, flip, kk))
    k = 3 * k + kk * q
    n *= 3
    q <<= e
    u = vv
must(u == u0 and q > n, 'contracting complete return')
D = q - n
ystar = F(k, D)
y = ystar
least = None
for u, e, flip, kk in phases:
    x = B * y + u
    must(1 <= y < x < B * B * y, 'rational ordinary cone')
    must(y.numerator % 2 and y.denominator % 2, 'odd rational phase')
    least = min(y, x) if least is None else min(least, y, x)
    yp = (3 * y + kk) / (1 << e)
    up = ((3 * u - d * (B - 1)) >> e) * (-1 if flip else 1)
    xp = B * yp + up
    if flip:
        must(yp == (3 * x + d) / (1 << (e + H)), 'rational high branch')
        must(xp == (3 * y + d) / (1 << (e - H)), 'rational low branch')
    else:
        must(xp == (3 * x + d) / (1 << e), 'rational normal X')
    y = yp
must(y == ystar and ystar.denominator > 1, 'nonintegral rational closure')
must(ystar.denominator == 43 * 53 * 513600499, 'denominator factors')
must(any(v > 0 and 3 * v >= d * (B - 1) for _, v, _ in reversals), 'large output')
must(any(v < 0 for _, v, _ in reversals), 'negative output')
print(
    json.dumps(
        dict(
            kind='rational_complete_return',
            H=H,
            forcing=d,
            vertices=len(vertices),
            t=len(word),
            a=q.bit_length() - 1,
            n=n,
            q=q,
            k=k,
            Y=str(ystar),
            min_phase=str(least),
            reversals=reversals,
            height_divisibility=False,
        )
    )
)


def lift(L):
    """An exact positive integer paired segment W^N closing modulo L, N odd."""
    odd = L >> v2(L)
    good, bad = odd, 1
    while True:
        g = gcd(good, D)
        if g == 1:
            break
        bad *= g
        good //= g
    repeats = bad
    total_a = (q.bit_length() - 1) * repeats
    precision = total_a + v2(L) + 1
    stable_modulus = (1 << precision) * good
    must(gcd(D, stable_modulus) == 1, 'fixed rational lift exists')
    stable = k * pow(D, -1, stable_modulus) % stable_modulus
    if bad > 1:
        y0 = stable + stable_modulus * (
            (1 - stable) * pow(stable_modulus, -1, bad) % bad
        )
        ar, br = affine_power(n, k, q, repeats, bad)
        must((ar, br) == (1, 0), 'odd repetition is identity at bad primes')
    else:
        y0 = stable
    # Large positive representative: all phases stay above the rational source.
    y0 += stable_modulus * bad * (1 + ystar.numerator // ystar.denominator)
    must(y0 > ystar and y0 % 2, 'positive odd starting phase')
    y, u = y0, u0
    for _ in range(repeats):
        for expected_u, e, flip, kk in phases:
            must(u == expected_u, 'exact integer difference')
            x = B * y + u
            must(1 <= y < x < B * B * y and x % 2 and y % 2, 'positive ordinary cone')
            ax, ay = 3 * x + d, 3 * y + d
            if flip:
                must((v2(ax), v2(ay)) == (e + H, e - H), 'literal reversal valuations')
                xp, yp = ay >> (e - H), ax >> (e + H)
            else:
                must((v2(ax), v2(ay)) == (e, e), 'literal normal valuations')
                xp, yp = ax >> e, ay >> e
            up = ((3 * u - d * (B - 1)) >> e) * (-1 if flip else 1)
            must(
                xp - B * yp == up and yp == ((3 * y + kk) >> e),
                'ordinary coordinate law',
            )
            y, u = yp, up
    must(u == u0 and (y - y0) % L == 0, 'congruence closure')
    must(y < y0, 'open lift descends, never an integer cycle')
    print(
        json.dumps(
            dict(
                kind='one_positive_ordinary_paired_segment',
                modulus=L,
                odd_repetitions=repeats,
                letters=len(word) * repeats,
                exponent_total=total_a,
                initial_Y_bits=y0.bit_length(),
                final_Y_bits=y.bit_length(),
                same_difference=True,
                closed_modulus=True,
                strict_descent=True,
                exact_closure=False,
                membership_in_one_closed_orbit=False,
            )
        )
    )


for modulus in [2**12 * 3**4 * 5 * 7, 2**12 * 3**4 * 43, 2**8 * 3**5 * 43**2]:
    lift(modulus)

# Exact repetition threshold at a denominator prime.
for exponent in range(1, 5):
    modulus = 43**exponent
    r, s = affine_power(n, k, q, 43**exponent, modulus)
    must((r, s) == (1, 0), 'sufficient repetition threshold')
    r, s = affine_power(n, k, q, 43 ** (exponent - 1), modulus)
    must(gcd(1 - r, modulus) > gcd(s, modulus), 'no shorter p-power period')
print(
    json.dumps(
        dict(
            kind='denominator_prime_threshold',
            p=43,
            vp_D=val(D, 43),
            vp_K=val(k, 43),
            tested_k_max=4,
            exact_condition='43^k divides the repetition count',
        )
    )
)

# Unit-forcing H31 word: modular coefficients require no huge integers.
H31, t31, a31 = 31, 11545611, 23091106
c31 = (1 << H31) - 1


def coefficients31(modulus):
    q31, n31 = pow(2, a31, modulus), pow(3, t31, modulus)
    higher = c31 * modulus
    numerator = (pow(2, a31 - H31, higher) + pow(3, t31, higher)) % higher
    must(numerator % c31 == 0, 'H31 integral ordinary affine numerator')
    return n31, numerator // c31, q31


for modulus in (2**64, 3**10 * 5**3 * 7**3 * 11 * 13):
    nn, kk, qq = coefficients31(modulus)
    must(gcd(qq - nn, modulus) == 1, 'H31 fixed residue exists')
    residue = kk * pow(qq - nn, -1, modulus) % modulus
    must(((qq - nn) * residue - kk) % modulus == 0, 'H31 affine fixed congruence')
    if modulus % 2 == 0:
        must(residue % 2, 'H31 odd rational fixed point')
print(
    json.dumps(
        dict(
            kind='H31_unit_word_modular_control',
            t=t31,
            a=a31,
            moduli=[2**64, 3**10 * 5**3 * 7**3 * 11 * 13],
            H31_word_consumed_from_L2002=True,
            large_output=False,
            positive_integer_closed_source=False,
        )
    )
)

# The exact ordinary-coordinate identity is forcing- and multiplier-general.
# It does not exclude any control cycle.
for multiplier, forcing, HH, XX, YY in [
    (3, -1, 1, 91, 55),
    (5, 1, 2, 83, 13),
    (5, 1, 1, 43, 17),
    (3, 1, 1, -91, -55),
]:
    BB = 1 << HH
    uu = XX - BB * YY
    ax, ay = multiplier * XX + forcing, multiplier * YY + forcing
    ex, ey = v2(ax), v2(ay)
    ee = (ex + ey) // 2
    must(ex - ey == 2 * HH and ee > HH, 'control reversal clocks')
    kappa = (multiplier * uu + forcing) // BB
    must((multiplier * uu + forcing) % BB == 0, 'control integer kappa')
    yp, xp = ax >> ex, ay >> ey
    must(yp * (1 << ee) == multiplier * YY + kappa, 'control ordinary Y identity')
    must(
        (xp - BB * yp) * (1 << ee) == -(multiplier * uu - forcing * (BB - 1)),
        'control difference identity',
    )
    print(
        json.dumps(
            dict(
                kind='literal_control_reversal',
                multiplier=multiplier,
                forcing=forcing,
                H=HH,
                X=XX,
                Y=YY,
                X_next=xp,
                Y_next=yp,
                exponent=ee,
                kappa=kappa,
                source_exclusion=False,
            )
        )
    )

print(
    'Exact congruence controls passed; neither a unit large-output component nor an ordinary integer cycle was constructed.'
)
