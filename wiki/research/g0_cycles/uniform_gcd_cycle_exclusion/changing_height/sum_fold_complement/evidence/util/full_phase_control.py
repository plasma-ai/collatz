"""Succinct primitive rational control for the repaired phase bounds.

The mechanical word is far too long to expand. A proved Euclidean recursion
evaluates its exact affine product modulo 17. This control is NOT M-integral
and is explicitly outside the constrained-source target class.
"""
from fractions import Fraction as Q
from math import gcd

def log_interval(n, N=500):
    z = Q(n - 1, n + 1)
    lo = 2 * sum((z ** (2 * j + 1) / Q(2 * j + 1) for j in range(N)), Q(0))
    err = 2 * z ** (2 * N + 1) / (Q(2 * N + 1) * (1 - z * z))
    return (lo, lo + err)
MOD = 17
ID = tuple((tuple((int(i == j) for j in range(4))) for i in range(4)))

def mul(A, B):
    return tuple((tuple((sum((A[i][k] * B[k][j] for k in range(4))) % MOD for j in range(4))) for i in range(4)))

def power(A, n):
    out = ID
    while n:
        if n & 1:
            out = mul(out, A)
        A = mul(A, A)
        n //= 2
    return out

def mechanical(n, k, A0, A1, upper=False):
    """Product of floor (lower) or ceil (upper) mechanical binary word.

    Lower word has blocks 0^(gap-1)1; their gaps are governed by the
    upper word of length k and density (n mod k)/k. Upper word has
    blocks 1 0^(gap-1), with the lower word controlling its gaps.
    """
    if not 0 <= k <= n:
        raise RuntimeError('Failed obligation: 0 <= k <= n')
    if k == 0:
        return power(A0, n)
    if k == n:
        return power(A1, n)
    q, rem = divmod(n, k)
    P = power(A0, q - 1)
    if upper:
        B0 = mul(A1, P)
        B1 = mul(B0, A0)
    else:
        B0 = mul(P, A1)
        B1 = mul(A0, B0)
    return mechanical(k, rem, B0, B1, not upper)

def letter(eplus, eminus, swap=False):
    out = [[0] * 4 for _ in range(4)]
    for state, e in enumerate((eplus, eminus)):
        dest = 1 - state if swap else state
        b = pow(pow(2, e, MOD), -1, MOD)
        i, j = (2 * state, 2 * dest)
        out[i][j] = 3 * b % MOD
        out[i + 1][j] = b
        out[i + 1][j + 1] = 1
    return tuple((tuple(row) for row in out))
H = 37
N = letter(1, 1)
R = letter(2 * H + 1, 1, True)
for n in range(1, 81):
    for k in range(n + 1):
        for upper in (False, True):
            out = ID
            for i in range(n):
                if upper:
                    bit = ((i + 1) * k + n - 1) // n - (i * k + n - 1) // n
                else:
                    bit = (i + 1) * k // n - i * k // n
                out = mul(out, R if bit else N)
            if not mechanical(n, k, N, R, upper) == out:
                raise RuntimeError('Failed obligation: mechanical(n, k, N, R, upper) == out')
print('Euclidean word-product recursion: all n<=80 and all densities passed', flush=True)
ln2lo, ln2hi = log_interval(2)
ln3lo, ln3hi = log_interval(3)
Llo, Lhi = (ln3lo / ln2hi, ln3hi / ln2lo)
if not Q(3, 2) < Llo < Lhi < Q(8, 5):
    raise RuntimeError('Failed obligation: Q(3, 2) < Llo < Lhi < Q(8, 5)')
order_half = 17893411524264
p = 7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602
q = 4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163
t, a = (order_half * q, order_half * p)
delta_lo = a - t * Lhi
delta_hi = a - t * Llo
if not 0 < delta_lo < delta_hi < 1:
    raise RuntimeError('Failed obligation: 0 < delta_lo < delta_hi < 1')
r = (a - t) // H
if not r % 2:
    r -= 1
s = a - t - r * H
if not (0 < s < 2 * H and s % 2 and r % 2):
    raise RuntimeError('Failed obligation: 0 < s < 2 * H and s % 2 and r % 2')
if not (0 < r < t and t <= 64 * r):
    raise RuntimeError('Failed obligation: 0 < r < t and t <= 64 * r')
B = 1 << H
gd = gcd(B + 1, pow(2, a, B + 1) - pow(3, t, B + 1))
gm = gcd(B - 1, pow(2, a, B - 1) + pow(3, t, B - 1))
if not (gd, gm) == (45812984491, 616318177):
    raise RuntimeError('Failed obligation: (gd, gm) == (45812984491, 616318177)')
G = gd * gm
Amax = 64 + H + s
exponent = H + s + 1 + Amax
D = [list(row) for row in ID]
D[0][0] = D[2][2] = pow(pow(2, s, MOD), -1, MOD)
D = tuple((tuple(row) for row in D))
half = mul(mechanical(t, r, N, R), D)
full = mul(half, half)
if not pow(2, a, MOD) + pow(3, t, MOD) == MOD:
    raise RuntimeError('Failed obligation: pow(2, a, MOD) + pow(3, t, MOD) == MOD')
if not (full[0][0] == 1 and full[1][1] == 1):
    raise RuntimeError('Failed obligation: full[0][0] == 1 and full[1][1] == 1')
if not (full[0][1] == 0 and full[0][2] == full[0][3] == 0):
    raise RuntimeError('Failed obligation: full[0][1] == 0 and full[0][2] == full[0][3] == 0')
residue = full[1][0]
if not residue == 14:
    raise RuntimeError('Failed obligation: residue == 14')
if not G * t > 9 * (1 << exponent):
    raise RuntimeError('Failed obligation: G * t > 9 * (1 << exponent)')
if not t > 9 * (1 << H + s + 1):
    raise RuntimeError('Failed obligation: t > 9 * (1 << H + s + 1)')
chosen = dict(H=H, t=t, a=a, r=r, s=s, p=p, q=q, gD=gd, gM=gm, G=G, F=(B * B - 1) // G, run_total_upper=Amax, profile_width_upper=H + s, lower_c_power_denominator=exponent, modulus=MOD, affine_return_offset=residue, word='mechanical, final extra s')
print(chosen, flush=True)
print('Certified: primitive positive rational source; every original phase >1;')
print('all normalized c_k>1; both residual gcd guards; NOT M-integral (mod 17).')
print('The sum and every inverse phase are specified exactly by the word formula.')

def inverse(A):
    rows = [list(A[i]) + list(ID[i]) for i in range(4)]
    for j in range(4):
        pivot = next((i for i in range(j, 4) if rows[i][j] % MOD))
        rows[pivot], rows[j] = (rows[j], rows[pivot])
        unit = pow(rows[j][j], -1, MOD)
        rows[j] = [x * unit % MOD for x in rows[j]]
        for i in range(4):
            if i != j:
                c = rows[i][j]
                rows[i] = [(x - c * y) % MOD for x, y in zip(rows[i], rows[j])]
    out = tuple((tuple(row[4:]) for row in rows))
    if not mul(A, out) == ID:
        raise RuntimeError('Failed obligation: mul(A, out) == ID')
    return out
small_factors = [p for p in range(5, 1000, 2) if all((p % d for d in range(2, 1 + __import__('math').isqrt(p)))) and (pow(2, a, p) + pow(3, t, p)) % p == 0]
live = set(range(1, 65))
for modulus in small_factors:
    MOD = modulus
    N = letter(1, 1)
    R = letter(2 * H + 1, 1, True)
    whole = mechanical(t, r, N, R)
    DD = [list(row) for row in ID]
    DD[0][0] = DD[2][2] = pow(pow(2, s, MOD), -1, MOD)
    DD = tuple((tuple(row) for row in DD))
    prefix = ID
    passes = []
    for j in range(1, 65):
        gap = (j * t + r - 1) // r - ((j - 1) * t + r - 1) // r
        prefix = mul(prefix, mul(power(N, gap - 1), R))
        suffix = mul(inverse(prefix), whole)
        half = mul(mul(prefix, DD), suffix)
        full = mul(half, half)
        if not (full[0][0] == 1 and full[1][1] == 1):
            raise RuntimeError('Failed obligation: full[0][0] == 1 and full[1][1] == 1')
        if full[1][0] == 0:
            passes.append(j)
    live.intersection_update(passes)
    print('exception-position repair: modulus', MOD, 'passing positions', passes, flush=True)
print('positions passing every checked small M factor', sorted(live), flush=True)
print('Scope: exact small-factor tests only; full M-divisibility remains unproved.')
if not not live:
    raise RuntimeError('Failed obligation: not live')
