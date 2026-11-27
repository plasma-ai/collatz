"""Floating joint coefficients on one dyadic frequency line.

The truncated recursion omits at most n*2**(-amax) of probability.
This bound concerns truncation only; complex floating roundoff is not certified.
"""
import sys, json, math
import numpy as np

def family(n, u, R, taus, amax=56):
    base = u * pow(2, R, 3 ** n)
    smax_top = R + n * amax
    out = {}
    prev = None
    for k in range(0, n + 1):
        S = R + (n - k) * amax
        if k == 0:
            cur = {t: np.ones(S + 1, dtype=complex) for t in taus}
            prev = cur
            continue
        M = 3 ** k
        inv2 = pow(2, -1, M)
        L = S + amax + 1
        ph = np.empty(L, dtype=complex)
        x = base % M
        fM = float(M)
        for t in range(L):
            q = x / M
            ph[t] = complex(math.cos(2 * math.pi * q), -math.sin(2 * math.pi * q))
            x = x * inv2 % M
        cur = {}
        for tau in taus:
            P = prev[tau]
            acc = np.zeros(S + 1, dtype=complex)
            for a in range(1, amax + 1):
                w = 0.5 ** a * complex(math.cos(tau * a), math.sin(tau * a))
                acc += w * ph[a:a + S + 1] * P[a:a + S + 1]
            cur[tau] = acc
        prev = cur
    return {tau: prev[tau][::-1] for tau in taus}
