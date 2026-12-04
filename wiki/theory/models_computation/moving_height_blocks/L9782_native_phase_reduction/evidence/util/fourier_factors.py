"""First tests for the common-interval count-group Fourier factorization.

The residue factorization, convolution counts and dyadic resonance are exact.
Complex DP values at large heights are diagnostics, not certified estimates.
"""
from util.require import require
from collections import Counter
from itertools import combinations
from math import comb, cos, sin, pi
from pathlib import Path
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def positions(n, k):
    return combinations(range(1, n + 1), k)

def factor_hist(n, k, M):
    inv = [pow(3, -i - 1, M) for i in range(k + 1)]
    return Counter((-sum(((1 << p) * inv[i] for i, p in enumerate(ps, 1))) % M for ps in positions(n, k)))

def phase(r, M):
    r %= M
    if 2 * r > M:
        r -= M
    a = 2 * pi * (r / M)
    return complex(cos(a), sin(a))

def normalized_factor(n, k, ell, M):
    dp = [0j] * (k + 1)
    dp[0] = 1 + 0j
    inv = [pow(3, -i - 1, M) for i in range(k + 1)]
    for p in range(1, n + 1):
        for i in range(min(p, k), 0, -1):
            dp[i] += phase(-ell * (1 << p) * inv[i], M) * dp[i - 1]
    return dp[k] / comb(n, k)

def factorized(h, t, A, H, u, D, ell):
    K = t + u
    E = A + D
    M = 1 << E + 1
    const = ((1 << E) * pow(3, -K, M) - pow(3, -1, M) - (1 << A) * pow(3, -t - 1, M)) % M
    f = normalized_factor(h, t - 1, ell, M)
    g = normalized_factor(H, u - 1, ell * (1 << A) * pow(3, -t, M), M)
    return phase(ell * const, M) * f * g
small = []
for h, t, A, H, u, D in ((3, 3, 4, 4, 4, 5), (5, 4, 6, 6, 5, 7), (8, 6, 9, 9, 8, 10)):
    K = t + u
    E = A + D
    M = 1 << E + 1
    const = ((1 << E) * pow(3, -K, M) - pow(3, -1, M) - (1 << A) * pow(3, -t - 1, M)) % M
    f = factor_hist(h, t - 1, M)
    g = factor_hist(H, u - 1, M)
    dilation = (1 << A) * pow(3, -t, M) % M
    convolution = Counter()
    for r, n in f.items():
        for s, m in g.items():
            convolution[(const + r + dilation * s) % M] += n * m
    direct = Counter()
    for first in positions(h, t - 1):
        for second in positions(H, u - 1):
            ps = (0,) + first + (A,) + tuple((A + p for p in second))
            C = sum((3 ** (K - 1 - i) * (1 << p) for i, p in enumerate(ps)))
            r = ((1 << E) - C) * pow(3, -K, M) % M
            direct[r] += 1
    require(convolution == direct, 'fourier_factors.py:60 convolution == direct')
    M1 = 1 << A + 1
    projected = Counter()
    for r, n in direct.items():
        projected[r % M1] += n
    first_residues = Counter()
    for ps in positions(h, t - 1):
        Cp = sum((3 ** (t - 1 - i) * (1 << p) for i, p in enumerate((0,) + ps)))
        rp = ((1 << A) - Cp) * pow(3, -t, M1) % M1
        first_residues[rp] += comb(H, u - 1)
    require(projected == first_residues, 'fourier_factors.py:71 projected == first_residues')
    N = comb(h, t - 1) * comb(H, u - 1)
    require(sum(direct.values()) == N and max(direct.values()) == 1, 'fourier_factors.py:73 sum(direct.values()) == N and max(direct.values()) == 1')
    diff = Counter({1: 0, 3: 0})
    for r, n in direct.items():
        diff[r % 4] += n
    require(diff[1] * h == N * (h - (t - 1)) and diff[3] * h == N * (t - 1), 'fourier_factors.py:76 diff[1] * h == N * (h - (t - 1)) and diff[3] * h == N * (t - 1)')
    maxerr = 0.0
    for ell in (0, 1, 2, 3, 17, M // 4, M // 4 + 1, M // 2, M // 2 + 1, M - 1):
        actual = sum((n * phase(ell * r, M) for r, n in direct.items())) / N
        pred = factorized(h, t, A, H, u, D, ell)
        maxerr = max(maxerr, abs(actual - pred))
    require(maxerr < 1e-11, 'fourier_factors.py:82 maxerr < 1e-11')
    small.append({'h': h, 't': t, 'A': A, 'H': H, 'u': u, 'D': D, 'modulus_bits': E + 1, 'word_pairs': N, 'exact_convolution': True, 'exact_first_projection': True, 'distinct_residues': len(direct), 'exact_mod4_counts': dict(diff), 'floating_DP_max_error': maxerr})

def B(x):
    n = x
    h = x.bit_length() - 1
    t = A = 0
    while A <= h:
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        n = z >> a
        t += 1
        A += a
    return (n, t, A)
large = []
for x in (50781706253437442251879, 2174656603859814802187746871):
    h = x.bit_length() - 1
    y, t, A = B(x)
    z, u, D = B(y)
    H = y.bit_length() - 1
    require(H == (3 ** t * x).bit_length() - 1 - A and y >= x and (z >= x), 'fourier_factors.py:97 H == (3 ** t * x).bit_length() - 1 - A and y >= x and (z >= x)')
    E = A + D
    M = 1 << E + 1
    freqs = sorted({1, 2, 3, 5, 7, 17, 257, 1 << h, (1 << h) - 1, (1 << h) + 1, 1 << A, (1 << A) - 1, (1 << A) + 1, M // 8, M // 4, M // 4 - 1, M // 4 + 1, M // 2})
    vals = []
    for ell in freqs:
        val = factorized(h, t, A, H, u, D, ell)
        vals.append({'ell': str(ell), 'magnitude': abs(val), 'real': val.real, 'imag': val.imag})
    resonance = factorized(h, t, A, H, u, D, M // 4)
    expected = complex(0, 1 - 2 * (t - 1) / h)
    require(abs(resonance - expected) < 1e-11, 'fourier_factors.py:107 abs(resonance - expected) < 1e-11')
    large.append({'x': str(x), 'h': h, 't': t, 'A': A, 'H': H, 'u': u, 'D': D, 'modulus_bits': E + 1, 'word_pairs': str(comb(h, t - 1) * comb(H, u - 1)), 'exact_quarter_resonance_numerator': h - 2 * (t - 1), 'exact_quarter_resonance_denominator': h, 'diagnostic_frequencies': vals})
    print('HIGH', h, 'group', (t, A, H, u, D), 'quarter magnitude', abs(resonance), flush=True)
(OUT / 'fourier_factors.json').write_text(json.dumps({'small_exact_tests': small, 'large_diagnostics': large, 'standing': 'Residue factorization proved; normalized DP samples are not a uniform bound.'}, indent=2) + '\n')
print('PASS exact convolution/resonance and DP consistency', flush=True)
