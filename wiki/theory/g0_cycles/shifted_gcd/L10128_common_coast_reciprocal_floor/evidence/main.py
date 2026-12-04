"""Exact logarithm and continued-fraction consumer for L10128.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical finite coverage. No output file is written.
"""
from tools import Checker, evidence_parser
evidence_parser('Exact logarithm and continued-fraction consumer for L10128.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from fractions import Fraction as F
import json
from pathlib import Path
K = 1551848006402113504948370330097145984603738386486617026684794267558205
a, b = (3 ** 266, 2 ** 422)
C = a * b
sigma = F(256, C ** 3 * (C - 4))
bound = F(3 * K * b, 2 * a) * sigma
require(bound < F(1, 2 ** 3135), 'bound < F(1, 2 ** 3135)')

def log_bounds(d, bits):
    """ln((d+1)/(d-1)), directed integer rounding and geometric tail."""
    scale = 1 << bits
    lower, terms, power = (0, 0, d)
    while True:
        lower += 2 * scale // ((2 * terms + 1) * power)
        terms += 1
        power *= d * d
        if 2 * scale * d * d < (2 * terms + 1) * power * (d * d - 1):
            break
    return (F(lower, scale), F(lower + terms + 1, scale))
l2, u2 = log_bounds(3, 7000)
l3, u3 = log_bounds(2, 7000)
lo, hi = (l3 / u2, u3 / l2)
require(0 < hi - lo < F(1, 2 ** 6980), '0 < hi - lo < F(1, 2 ** 6980)')
original = (lo, hi)
terms = []
while True:
    al, ah = (lo.numerator // lo.denominator, hi.numerator // hi.denominator)
    if al != ah:
        break
    terms.append(al)
    if lo == al or hi == ah:
        break
    lo, hi = (1 / (hi - ah), 1 / (lo - al))
convergents = []
pm2, pm1, qm2, qm1 = (0, 1, 1, 0)
for digit in terms:
    p, q = (digit * pm1 + pm2, digit * qm1 + qm2)
    convergents.append((p, q))
    pm2, pm1, qm2, qm1 = (pm1, p, qm1, q)
indices = [i for i in range(len(convergents) - 1) if convergents[i][1] + convergents[i + 1][1] <= 2 ** 3135]
N = max(indices)
qN, qN1 = (convergents[N][1], convergents[N + 1][1])
require(qN + qN1 <= 2 ** 3135, 'qN + qN1 <= 2 ** 3135')
require(qN1 > 267 * 2 ** 3125, 'qN1 > 267 * 2 ** 3125')
pN = convergents[N][0]
errors = [abs(qN * x - pN) for x in original]
require((qN * original[0] - pN) * (qN * original[1] - pN) > 0, '(qN * original[0] - pN) * (qN * original[1] - pN) > 0')
require(min(errors) > F(1, qN + qN1) > bound, 'min(errors) > F(1, qN + qN1) > bound')
result = {'sigma_exact': '256/(C^3*(C-4)), C=2^422*3^266', 'lambda2_bound': '<2^-3135', 'certified_log_bits': 6980, 'common_cf_terms': len(terms), 'N': N, 'q_N': str(qN), 'q_N_plus_1': str(qN1), 'q_N_plus_1_bits': qN1.bit_length(), 'adjacent_partial_quotients': terms[N + 1:N + 3], 'period_floor': 'm>2^3125'}

witness = json.loads((Path(__file__).resolve().parent/'assets/continued_fraction.json').read_text())
require(N == witness['N'] and qN == int(witness['q_N']) and qN1 == int(witness['q_N_plus_1']), 'retained exact convergent integers')
require(terms[N+1:N+3] == witness['adjacent_partial_quotients'], 'retained adjacent partial quotients')
raise SystemExit(CHECKER.finish())
