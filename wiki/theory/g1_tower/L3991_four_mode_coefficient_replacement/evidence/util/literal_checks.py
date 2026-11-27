"""Exact author cross-checks for the four-mode replacement and its fences."""
import json
import math
import random
import sys
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpz_mat
HERE = Path(__file__).resolve().parent
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3990_qualified_derivative_faces/evidence/util'))
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/util'))
import derivative_price as dp
from inverse_bound import D, t, theta, u, v, vq, h4
from inverse_modular import smith_values, smith_values_unscaled
from minors import detval, heads, vp

def mode(k, e):
    w = 3 - e
    return 1 + D * u ** k + t * v ** k * w * (1 + theta * u ** k)

def paired_heads(K, precision, defects):
    q = 3 ** precision
    C, twot = (19, 16)
    out = [(C + twot) % q]
    for n in range(2 * K):
        e = defects(n // 2)
        e = e if n % 2 == 0 else 1 - e
        d, g = (7 + 5 * n + e, 5 + n)
        p3, p2 = (pow(3, d, q), pow(2, d, q))
        C = (p3 * C + twot * (p3 - p2)) % q
        twot = 2 * twot * p2 % q
        p27, p32 = (pow(27, g, q), pow(32, g, q))
        C = (p27 * C + 23 * twot * (p32 - p27) * pow(5, -1, q)) % q
        twot = twot * p32 % q
        if n % 2:
            k = (n + 1) // 2
            out.append((C + twot) * pow(pow(2, 40 * math.comb(k, 2), q), -1, q) % q)
    return out
