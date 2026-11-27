"""Test genuine CRT window gain and escape from the window criteria.

The common-backward-word modulus and the full 3-adic difference modulus
are checked separately. The forward binary prefix length is computed
exactly from native differences. All acceptance predicates are exact.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
from windows import data

def tests(w, details=False):
    xs, D = data(w)
    K = len(w)
    H = max(xs) - min(xs)
    bestF = bestB = bestC = 0
    which = None
    local_ok = True
    full_ok = True
    for i in range(K):
        for j in range(i):
            diff = abs(xs[i] - xs[j])
            if not diff:
                return None
            F = diff & -diff
            n = 0
            while w[(i - n - 1) % K] == w[(j - n - 1) % K]:
                n += 1
                if not n < K:
                    raise ValueError('n < K')
            B = 3 ** n
            C = F * B
            bestF = max(bestF, F)
            bestB = max(bestB, B)
            if C > bestC:
                bestC = C
                which = (i, j, n, F.bit_length() - 1)
            if C * D > diff:
                local_ok = False
            u = diff
            Bfull = 1
            while u % 3 == 0:
                u //= 3
                Bfull *= 3
            if F * Bfull * D > diff:
                full_ok = False
    ordered = sorted(xs)
    nearest = min((ordered[i + 1] - ordered[i] for i in range(K - 1)))
    out = dict(forward_ok=bestF * D <= H, backward_ok=bestB * D <= H, combined_ok=bestC * D <= H, local_combined_ok=local_ok, full_2_3_gap_ok=full_ok, odd_spacing_ok=nearest >= 2 * D, forward_modulus=bestF, backward_modulus=bestB, combined_modulus=bestC, combined_pair=which, diameter=str(Q(H, D)), nearest_gap=str(Q(nearest, D)))
    return out
