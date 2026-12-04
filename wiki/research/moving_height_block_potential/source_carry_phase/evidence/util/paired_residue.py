'Adjacent-swap factorization and primitive carry resonances.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from itertools import combinations
from math import comb, cos, pi
from pathlib import Path
import json

def carry(positions, k):
    return sum((3 ** (k - 1 - j) * (1 << p) for j, p in enumerate(positions)))

def swap_upper(h, k, a):
    P = 3 ** k
    dp = {1: 1.0}
    for p in range(1, h - 1, 2):
        nd = {}
        for j, val in dp.items():
            for occ in (0, 1, 2):
                if j + occ > k:
                    continue
                if occ == 1:
                    mod = 3 ** (j + 1)
                    r = a * pow(2, p - h, mod) % mod
                    factor = 2 * abs(cos(pi * (r / mod)))
                else:
                    factor = 1.0
                nd[j + occ] = nd.get(j + occ, 0.0) + val * factor
        dp = nd
    if (h - 1) % 2:
        dp = {j: dp.get(j, 0) + dp.get(j - 1, 0) for j in range(1, k + 1)}
    return dp.get(k, 0) / comb(h - 1, k - 1)

def expected_q(h, k):
    """Exact mean C/3^k on the forced-odd fixed-k first word."""
    n = h - 1
    K = k - 1
    N = comb(n, K)
    ans = F(1, 3)
    for i in range(1, h):
        for j in range(max(0, K - 1 - (n - i)), min(i - 1, K - 1) + 1):
            count = comb(i - 1, j) * comb(n - i, K - 1 - j)
            ans += F(count * (1 << i), N * 3 ** (j + 2))
    return ans

def small_exact():
    rows = []
    for h in range(3, 14):
        for k in range(1, h + 1):
            P = 3 ** k
            N = comb(h - 1, k - 1)
            qs = [F(carry((0,) + ps, k), P) for ps in combinations(range(1, h), k - 1)]
            require(sum(qs, F(0)) / N == expected_q(h, k), 'sum(qs, F(0)) / N == expected_q(h, k)')
            a = pow(2, h, P)
            val = sum((complex(cos(2 * pi * float(q)), __import__('math').sin(2 * pi * float(q))) for q in qs)) / N
            require(abs(val) <= swap_upper(h, k, a) + 1e-11, 'abs(val) <= swap_upper(h, k, a) + 1e-11')
            p = F(k - 1, h - 1)
            if p > F(3, 4):
                require(expected_q(h, k) <= (2 * p - 1) / (4 * p - 3), 'expected_q(h, k) <= (2 * p - 1) / (4 * p - 3)')
            rows.append({'h': h, 'k': k, 'resonance_real': val.real, 'swap_upper': swap_upper(h, k, a)})
    return rows

def resonance_certificate(h, k):
    p = F(k - 1, h - 1)
    require(p >= F(19, 20), 'p >= F(19, 20)')
    bound = 1 - F(44, 7) * (2 * (1 - p) / (4 * p - 3) + 2 * F(2, 3) ** k)
    half_bound = 1 - F(22, 7) * (2 * (1 - p) / (4 * p - 3) + 2 * F(2, 3) ** k)
    require(bound > F(1, 5), 'bound > F(1, 5)')
    require(half_bound > F(3, 5), 'half_bound > F(3, 5)')
    require(3 ** k > 2 ** h and 100 * k < 99 * h, '3 ** k > 2 ** h and 100 * k < 99 * h')
    return {'h': h, 'k': k, 'frequency': str(1 << h), 'p': str(p), 'real_lower': str(bound), 'half_frequency_real_lower': str(half_bound), 'swap_magnitude_upper_diagnostic': swap_upper(h, k, 1 << h) if h <= 400 else None}
if __name__ == '__main__':
    rows = small_exact()
    large = []
    for m in (4, 5, 10, 20, 50, 100):
        r = resonance_certificate(20 * m, 19 * m + 1)
        large.append(r)
        print('RESONANCE', r['h'], r['k'], float(F(r['real_lower'])), r['swap_magnitude_upper_diagnostic'], flush=True)
    probes = []
    for h in (20, 40, 80, 120, 200):
        for k in (round(0.634 * h), round(0.8 * h), round(0.95 * h)):
            P = 3 ** k
            aa = sorted({1, 2, 3, 5, 7, (P - 1) // 2, (P + 1) // 2, pow(2, h, P), pow(2, h - 1, P), P // 3 + 1})
            probes.append({'h': h, 'k': k, 'upper': [(str(a), swap_upper(h, k, a)) for a in aa]})
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps({'small': rows, 'resonance': large, 'probes': probes}, indent=2))
    print('PASS exact carry means, finite factor checks, and resonance constants')
