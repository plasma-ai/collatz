"""Exact tests of the all-block bound rho < m F 2^(-K/C_m).

C_m=sum_{j<m}(8/5)^j is rational. Raising to its numerator makes the
comparison an integer inequality; the proof uses log_2(3)<8/5.
"""
from .support import require
from fractions import Fraction as F
from itertools import product
from .controls import rho_formula
import json

def main():
    counts = {}
    for K in range(2, 11):
        for w in product((1, 3, 5), repeat=K):
            E = sum(w)
            if not 3 ** K < 2 ** E < 4 ** K:
                continue
            m = sum((e > 1 for e in w))
            C = sum((F(8, 5) ** j for j in range(m)), F(0))
            p, q = (C.numerator, C.denominator)
            rho, D, H, T = rho_formula(w)
            top = m * 2 ** E
            require((rho.numerator * D) ** p * 2 ** (K * q) < (top * rho.denominator) ** p, 'block_bound_test: (rho.numerator * D) ** p * 2 ** (K * q) < (top * rho.denominator) ** p')
            counts[m] = counts.get(m, 0) + 1
    require(F(5) < F(128, 3) * F(1, 8), 'block_bound_test: F(5) < F(128, 3) * F(1, 8)')
    print(json.dumps(dict(counts_by_blocks=counts, total=sum(counts.values())), indent=2))
