"""Complete rational minimum and cross-depth sign controls for L10125.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite check, in a few seconds.
Integer/Fraction arithmetic is exact. Infinite assertions have written proofs.
Required inputs resolve relative to this file; no output file is written.
"""

from tools import Checker, evidence_parser

evidence_parser('Complete rational minimum and cross-depth sign controls for L10125.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

import json
from fractions import Fraction as F
from pathlib import Path
K = 1551848006402113504948370330097145984603738386486617026684794267558205
A, B = (3 ** 266, 2 ** 422)

def log_bounds(d, bits):
    scale = 1 << bits
    lower, terms, power = (0, 0, d)
    while True:
        lower += 2 * scale // ((2 * terms + 1) * power)
        terms += 1
        power *= d * d
        if 2 * scale * d * d < (2 * terms + 1) * power * (d * d - 1):
            break
    return (F(lower, scale), F(lower + terms + 1, scale))
l2, u2 = log_bounds(3, 7600)
l3, u3 = log_bounds(2, 7600)
la, ua = (422 * l2 - 266 * u3, 422 * u2 - 266 * l3)
lb, ub = (267 * l3 - 423 * u2, 267 * u3 - 423 * l2)
require(0 < la < ua and 0 < lb < ub, '0 < la < ua and 0 < lb < ub')
data = json.loads((Path(__file__).resolve().parents[1] / 'assets/sign_counts.json').read_text())
r, n = (int(data['A_count']), int(data['B_count']))
low, high = (r * la - n * ub, r * ua - n * lb)
require(0 < low < high < F(1, 2 ** 3500), '0 < low < high < F(1, 2**3500)')
require(r > 7 and n > 4, 'r > 7 and n > 4')
require(K / high > 2 ** 3729, 'K/high > 2**3729')
require(30 * K / low < 2 ** 3740, '30*K/low < 2**3740')

def context(j):
    past, future = ((422,) * j, (423,) * (j + 1))
    rr, tt = (1 << future[-1], future[-1] + 1)
    for s in reversed(future[:-1]):
        rr = (rr - K) * pow(3, -(s - 156), 1 << tt) % (1 << tt) << s
        tt += s
    r2, m2 = (rr, 1 << tt)
    rr, mm = (K % A, A)
    for s in past:
        mm *= 3 ** (s - 156)
        rr = (K + 3 ** (s - 156) * rr * pow(2, -s, mm)) % mm
    rho = r2 + m2 * ((rr - r2) * pow(m2, -1, mm) % mm)
    return (rho, m2 * mm)
alpha, beta = (F(A, B), F(3 * A, 2 * B))
u, v = (alpha ** 7, beta ** 4)
require(0 < u * v < 1, '0 < u*v < 1')
small_min = K * ((1 - u) / (1 - alpha) + u * (v - 1) / (beta - 1)) / (1 - u * v)
require(small_min > K / (1 - alpha), 'small_min > K/(1-alpha)')
windows = []
for j in range(4):
    rho, modulus = context(j)
    require(small_min < rho < 2 ** 3729 < K / high, 'small_min < rho < 2**3729 < K/high')
    windows.append({'j': j, 'window': '0' * j + '1' * (j + 1), 'rho_bits': rho.bit_length(), 'small_sign': -1, 'large_sign': 1})
require(alpha < F(4, 5) and beta > F(11, 10) and (high < 1), 'alpha < F(4, 5) and beta > F(11, 10) and high < 1')
rho4, modulus4 = context(4)
require(rho4 > 2 ** 3740 > 30 * K / low, 'rho4 > 2**3740 > 30*K/low')
windows.append({'j': 4, 'window': '000011111', 'rho_bits': rho4.bit_length(), 'large_sign': -1})
raise SystemExit(CHECKER.finish())
