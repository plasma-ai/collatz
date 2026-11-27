"""Finite checks of exact return formulas and the support-based Fourier toll.

No floating comparison is used as a theorem premise. Logarithms are reports
of exact positive integers and rational quantities retained in the JSON.
"""
from local_checks import require, OUT
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import math
import json
import partitions as ch
ex = ch.ex

def root_floor(K):
    target = 1 << 951 * K
    low, high = (1, 1 << K)
    while high - low > 1:
        m = (low + high) // 2
        if m ** 1000 <= target:
            low = m
        else:
            high = m
    require(low ** 1000 <= target < (low + 1) ** 1000, 'return_fourier.py:24')
    return low

def main():
    returns = []
    for name, x, E in ch.histories():
        ms, N, S = ex.hist(E)
        for e in range(len(E)):
            for f in range(e + 1, len(ms)):
                L, T, B = ex.block(ms, N, S, e, f)
                require(ms[f] << L > 3 ** E[e]['D'] * ms[e], 'return_fourier.py:37')
                if ms[f] != ms[e]:
                    continue
                b = ms[e]
                require(1 << L > 3 ** T and B == b * ((1 << L) - 3 ** T), 'return_fourier.py:40')
                require(math.gcd(3 ** T * b, ms[f] << L) == b, 'return_fourier.py:41')
                Q = (1 << L) - 3 ** T
                require(math.gcd(Q, 6) == 1, 'return_fourier.py:43')
                source = 3 ** E[e]['w'] * b
                W = (source + 1) * Q
                returns.append(dict(history=name, window=[e, f], bank=str(b), L=L, T=T, first_D=E[e]['D'], Q=str(Q), restart_source=str(source), zero_center_W=str(W), logW_over_L=ex.lg(W) / L))
    fourier = []
    for K in [20, 30, 40, 50, 60]:
        H = root_floor(K)
        support = (H + 5) // 6 + (H + 1) // 6
        bound = F(1 << K, support)
        fourier.append(dict(K=K, H=H, support=support, L1_lower_exact=str(bound), log2_L1_lower=K - ex.lg(support)))
    data = dict(returns=returns, fourier=fourier)
    (OUT / 'return_fourier.json').write_text(json.dumps(data, indent=2) + '\n')
    print('actual fixed-bank return windows', len(returns))
    for r in returns:
        print(r['history'], r['window'], r['bank'], r['L'], r['T'], r['logW_over_L'])
    for r in fourier:
        print('Fourier', r['K'], r['log2_L1_lower'])
if __name__ == '__main__':
    main()
