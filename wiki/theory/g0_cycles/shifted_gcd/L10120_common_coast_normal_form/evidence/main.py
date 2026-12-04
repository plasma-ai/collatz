"""Exact author checks. Run from the repository root:

uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/evidence/main.py

Full coverage is used in both modes. Standard-library arithmetic
and the repository Checker are required. No files are written.
This is author evidence, not an independent examination.
"""
from tools import Checker, evidence_parser

evidence_parser("Check L10120 exact obligations.").parse_args()
CHECKER = Checker(quiet=True)

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
L10117 = HERE.parents[1]/'L10117_universal_boundary_rank'/'evidence'/'assets'
N = 11839660693375499763094865902530833059878748532867040171455559530
K = 50005*3**82+2**17*N


def require(ok, why):
    if not CHECKER.check(why, bool(ok)):
        raise ValueError(why)


def v2(n):
    return (n & -n).bit_length()-1


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def R(t, u):
    return F(3**(107+t), 2**(263+t))*(u+F(N, 3**82))+F(50005, 2**17)


def psi(Z, c=156, k=K):
    e = v2(Z)
    return 3**(e-c)*(Z >> e)+k


require(K % 2 == 1 and K.bit_length() == 230 and gcd(K, 15) == 5, 'constant K')
require(N % 3 != 0 and K % 3 == 1, 'units at three')

# Parts 1 and 2: the integrality class is one class modulo 2^(263+t).
for t in list(range(200))+[400, 1000]:
    mod = 2**(263+t)
    Y0 = (-K*pow(3**(107+t), -1, 2**17)) % 2**17
    u0 = ((2**(246+t)*Y0-N)*pow(3**82, -1, mod)) % mod
    for u in (u0, u0+mod, u0+7*mod):
        r = R(t, u)
        Z = 2**17*(3**82*u+N)
        require(r.denominator == 1 and v2(Z) == 263+t, 'integral output on the class')
        require(psi(Z) == 2**17*(3**82*r.numerator+N), 'Psi normal form')
        require(v3(psi(Z)-K) == v2(Z)-156, 'valuation coupling')
    for d in (1, 2**(250+t), 2**(262+t)):
        require(R(t, u0+d).denominator != 1, 'off-class input is not integral')

# The physical witnesses and repetitions of L10117 follow Psi exactly.
bridge = json.loads((L10117/'bridge.json').read_text())
require(bridge['H_numerator'] == N and bridge['K'] == K, 'same family constants')
for c in bridge['certificates']:
    Z = 2**17*(3**82*c['input']+N)
    require(v2(Z) == 263+c['coast'], 'physical coast equals forced valuation')
    require(psi(Z) == 2**17*(3**82*c['output']+N), 'physical return equals Psi')
for rec in json.loads((L10117/'repetitions.json').read_text()):
    Z = 2**17*(3**82*rec['input']+N)
    for out in rec['outputs']:
        require(v2(Z) == 263+160, 'each repeated return has the forced coast 160')
        Z = psi(Z)
        require(Z == 2**17*(3**82*out+N), 'repeated physical returns follow Psi')

# Part 3: shape cycles with valuation floor above c.
for c, e0, k, cyc in ((2, 4, 59, (320, 464)), (3, 4, 95, (128, 176)), (2, 3, 101, (176, 200))):
    require(all(v2(z) >= e0 > c for z in cyc), 'valuation floor above c')
    require(psi(cyc[0], c, k) == cyc[1] and psi(cyc[1], c, k) == cyc[0], 'explicit shape cycle')

# Part 4: the convergent construction, checked on the first upper convergents.
require(3**266 < 2**422 and 3**267 > 2**423, '423/267 < log2(3) < 422/266')
p0, r0, p1, r1 = 1, 0, 1, 1        # convergents of log2(3)=[1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,...]
upper = []
for a in (1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1):
    p0, r0, p1, r1 = p1, r1, a*p1+p0, a*r1+r0
    if 2**p1 > 3**r1 and 266*p1 < 422*r1:
        upper.append((p1, r1))
require(len(upper) >= 5, 'several upper convergents below 422/266')
for p, r in upper:
    j = 156//gcd(156, p-r)
    B, A = j*p, j*r
    m, n = (B-A)//156, A-266*((B-A)//156)
    require((B-A) % 156 == 0 and 0 < n < m and B == 422*m+n and A == 266*m+n, 'coast word counts')
    # 2^B>3^A is the j-th power of the checked 2^p>3^r.
print('PASS: normal form, physical identification, shape cycles and', len(upper), 'convergent words')
print('No exclusion of a Psi-cycle is inferred.')

raise SystemExit(CHECKER.finish())
