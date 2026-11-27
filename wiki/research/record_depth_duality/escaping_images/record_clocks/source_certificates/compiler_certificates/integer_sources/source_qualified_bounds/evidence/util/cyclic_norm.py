"""First test of the cyclic-norm route to the actual source multiplier.

Autocorrelations and residue multipliers are exact. The norm upper bound
is shown to admit v=1; this is not a claim that v=1 is an ordinary source.
"""
from .check_support import need, output_path
from math import gcd, isqrt
import json
from .native import register, original

def panel(d, taps, N):
    word = register(d, taps)
    p = len(word)
    m = N - p + 1
    q = 9 ** p - 8 ** p
    r = 9 * pow(8, -1, q) % q
    need(pow(r, p, q) == 1 and (r - 1) * 8 % q == 1, 'pow(r, p, q) == 1 and (r - 1) * 8 % q == 1')
    k = (p + 1) // 2
    corr = (p + 1) // 4
    for shift in range(p):
        c = sum((word[t] * word[(t + shift) % p] for t in range(p)))
        need(c == (k if shift == 0 else corr), 'c == (k if shift == 0 else corr)')
    E = sum((e * pow(r, j, q) for j, e in enumerate(word))) % q
    Er = sum((e * pow(r, -j, q) for j, e in enumerate(word))) % q
    need(E * Er % q == corr and gcd(E, q) == 1, 'E * Er % q == corr and gcd(E, q) == 1')
    values = []
    for s in range(p):
        w = [word[(s + j) % p] for j in range(N)]
        G = original(w)[0]
        K = sum((word[(s + j) % p] * 9 ** (p - 1 - j) * 8 ** j for j in range(p)))
        need((q * G + K) % 8 ** N == 0, '(q * G + K) % 8 ** N == 0')
        v = (q * G + K) // 8 ** N
        need(0 < v < q and v == K * pow(8, -N, q) % q, '0 < v < q and v == K * pow(8, -N, q) % q')
        need(gcd(v, q) == 1, 'gcd(v, q) == 1')
        F = sum((word[(s + j) % p] * pow(r, -j - 1, q) for j in range(p))) % q
        need(8 ** m * v % q == F, '8 ** m * v % q == F')
        values.append((v, s, G))
    B = 8 ** m
    C = (isqrt(p + 1) + 2) // 2
    need(4 * C * C >= p + 1 and B - k > 9 and (B + C > 9), '4 * C * C >= p + 1 and B - k > 9 and (B + C > 9)')
    upper = (B - k) * (B + C) ** (p - 1)
    need(upper > 9 ** p > q, 'upper > 9 ** p > q')
    least = min(values)
    need(least[2] == min((G for v, s, G in values)), 'least[2] == min((G for v, s, G in values))')
    if d == 7 and N == 189:
        need(all((G >= 8 ** 63 for v, s, G in values)), 'all((G >= 8 ** 63 for v, s, G in values))')
    return dict(d=d, period=p, N=N, m=m, least_multiplier=least[0], least_phase=least[1], least_source=least[2], modulus=q, all_multipliers_coprime=True, norm_bound_admits_v1=True, norm_upper_bit_length=upper.bit_length(), formal_norm_power_of_two=d - 1 + (d - 2) * (p - 1) // 2)

def main():
    rows = [panel(5, [0, 2], 55), panel(7, [0, 1], 189)]
    need(rows[1]['least_source'] >= 8 ** 63, "rows[1]['least_source'] >= 8 ** 63")
    with open(output_path(__file__), 'w') as stream:
        json.dump(rows, stream, indent=2)
