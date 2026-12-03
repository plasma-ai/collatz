"""Falsification probe of the imported bound (42), as the premise page states it, at small moduli.

For m = 3^h, every unit a is 2^j mod m, so every sum of e(a 2^n / m) over
1 <= n <= T is a window of length T of the periodic sequence e(2^n / m).
A full period sums to zero (h >= 2), so T <= period covers every T. The
probe computes the largest window sum for each T in floating point and
compares it with the right side of (42) for k = 0, 1, 2 with the true
coefficients of the recursion. It cannot certify the bound; a violation
would show the transcription false.
"""
import math

import numpy as np


def coefficients(kmax):
    c = lambda t: 1 / (1 - 3 ** (-t))
    alpha, gamma, nu, a_co, b_co = 0.5, 0.0, 1.0, 1.0, 3.0
    rows = []
    for k in range(kmax + 1):
        rows.append((alpha, gamma, nu, a_co, b_co))
        a_co, b_co = (math.sqrt(24 * (a_co + b_co) * c(alpha) + 6 + 6 * a_co * c(1 + alpha)),
                      math.sqrt(2 ** (1 + alpha) * b_co * 3 ** (1 + alpha) * c(1 - alpha)))
        gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                     (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
        alpha = 1 / (2 ** (k + 3) - 2)
    return rows


ROWS = coefficients(2)
print(f'{"h":>3} {"period":>7} {"max window":>11} {"at T":>7} ' + ' '.join(f'{"min bound/max, k=" + str(k):>22}' for k in range(3)))
for h in range(2, 11):
    m = 3 ** h
    period = 2 * 3 ** (h - 1)
    powers = np.array([pow(2, n, m) for n in range(1, 2 * period + 1)], dtype=np.float64)
    terms = np.exp(2j * np.pi * powers / m)
    prefix = np.concatenate([[0], np.cumsum(terms)])
    best_ratio = [math.inf] * 3
    top, top_t = 0.0, 0
    for t in range(1, period + 1):
        window = np.abs(prefix[t:t + period] - prefix[:period]).max()
        if window > top:
            top, top_t = window, t
        for k, (alpha, gamma, nu, a_co, b_co) in enumerate(ROWS):
            bound = (a_co * m ** alpha * t ** gamma + b_co * m ** (-alpha) * t ** nu) * (1 + math.log(m)) ** (2 ** -k)
            best_ratio[k] = min(best_ratio[k], bound / max(window, 1e-12))
    print(f'{h:>3} {period:>7} {top:>11.3f} {top_t:>7} ' + ' '.join(f'{r:>22.3f}' for r in best_ratio))
    if min(best_ratio) <= 1:
        raise SystemExit(f'violation at h = {h}')
print('no violation found')
