"""Exact author checks for L10123, with a compressed retained witness.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check ten lifts, four materialized closing words,
and the complete finite-place witness. Runtime is a few seconds. Only
standard-library integer/Fraction arithmetic and tools are required.
No files are written. Infinite constructions have a separate written proof.
"""

import json
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser

evidence_parser("Check L10123 local closing controls.").parse_args()
CHECKER = Checker(quiet=True)
DATA = json.loads((Path(__file__).resolve().parent / "assets" / "controls.json").read_text())
A, B = 3**266, 2**422
K = 1551848006402113504948370330097145984603738386486617026684794267558205


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def valuation(value, prime):
    require(value != 0, "valuation input is nonzero at retained precision")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def slopes(modulus):
    alpha = A*pow(B, -1, modulus) % modulus
    return alpha, 3*alpha*pow(2, -1, modulus) % modulus


def affine_power(slope, exponent, modulus):
    rp, rt, bp, bt = 1, 0, slope, 1
    while exponent:
        if exponent & 1:
            rp, rt = bp*rp % modulus, (bp*rt+bt) % modulus
        bp, bt = bp*bp % modulus, (bp*bt+bt) % modulus
        exponent //= 2
    return rp, rt


require(5*A < 4*B and 3*A > 2*B, "actual contracting and expanding slopes")
require(9*4**5 < 4*5**5, "three A and two B product contracts")
alpha, beta = slopes(49)
require((alpha, beta, pow(alpha, 3, 49), K % 7) == (32, 48, 36, 6), "seven-adic starting data")
s = 0
for k, expected_j in enumerate(DATA["seven_adic_j"], 1):
    modulus = 7**k
    alpha, beta = slopes(modulus)
    target = -pow(beta, -1, modulus) % modulus
    if k > 1:
        candidates = [s+d*7**(k-2) for d in range(7)]
        solutions = [z for z in candidates if pow(alpha, 3*z, modulus) == target]
        require(len(solutions) == 1, "unique next seven-adic digit")
        s = solutions[0]
    j, order = 3*s, 3*7**(k-1)
    require(j == expected_j and pow(alpha, j, modulus) == target, "retained selected-root lift")
    require(pow(alpha, order, modulus) == 1, "claimed unit order")
    require(pow(alpha, order//3, modulus) != 1, "order has factor three")
    if k > 1:
        require(pow(alpha, order//7, modulus) != 1, "order has full seven-part")
    r1, r2 = j+order, j
    require(r1 != r2 and (r1+r2) % 2 == 1, "primitive unequal runs and coprime counts")
    p, intercept = 1, 0
    for slope, count in ((alpha, r1), (beta, 1), (alpha, r2), (beta, 1)):
        pp, tt = affine_power(slope, count, modulus)
        p, intercept = pp*p % modulus, (pp*intercept+tt) % modulus
    require((p, intercept) == (1, 0), "entire word is the affine identity modulo seven power")
    if k <= 4:
        p, q, raw_s = 1, 1, 0
        for bit, count in ((0, r1), (1, 1), (0, r2), (1, 1)):
            pi, qi = A*3**bit, B*2**bit
            pp, qq = pi**count, qi**count
            geometric, remainder = divmod(qi*(qq-pp), qi-pi)
            require(remainder == 0, "exact affine geometric sum")
            p, q, raw_s = pp*p, qq*q, pp*raw_s+geometric*q
        require(r1+r2+2 == DATA["materialized_lengths"][k-1], "retained finite word length")
        require(q > p and gcd(q-p, raw_s) == DATA["materialized_gcds"][k-1], "exact full closing gcd")
        require(K*raw_s % (q-p) != 0, "materialized family is nonordinary")

bound = 3*F(6, 5)**2 / ((1-F(4, 5))*(1-F(4, 5)**3*F(6, 5)**2))
require(bound == F(67500, 821) and bound < 100 and 100*K < 2**422, "uniform fixed-count real exclusion")


def order_mod_prime(value, prime):
    for exponent in range(1, prime):
        if pow(value, exponent, prime) == 1:
            return exponent
    raise ValueError("unit order not found")


primes = DATA["primes"]
require(primes == [5, 7, 11, 13], "finite-place witness domain")
e = lcm(*(order_mod_prime(x, p) for p in primes for x in slopes(p)))
require(e == DATA["unit_order_multiple"], "common base unit order")
r0, n0 = e, e
for prime in primes:
    modulus = prime**8
    alpha, beta = slopes(modulus)
    va, vb = valuation((alpha-1) % modulus, prime), valuation((beta-1) % modulus, prime)
    sa = valuation((pow(alpha, e, modulus)-1) % modulus, prime)
    sb = valuation((pow(beta, e, modulus)-1) % modulus, prime)
    if va == 0:
        n0 *= prime**max(0, max(sa+1, sa+vb)-sb)
    else:
        require(vb == 0, "one run has unit center denominator")
        r0 *= prime**max(0, max(sb+1, sb+va)-sa)
require((r0, n0) == (DATA["zero_count_multiple"], DATA["one_count_multiple"]), "base counts reconstruct")
r, n, m = DATA["zero_count"], DATA["one_count"], DATA["residue_modulus"]
require(m == prod(primes) and r % r0 == n % n0 == 0, "count multiples")
require((r//r0) % m == (n//n0) % m == 1, "simultaneous local residue classes")
require((r.bit_length(), n.bit_length()) == (273, 274), "compressed witness sizes")


def log_interval(z, terms):
    total, power = F(0), z
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= z*z
    tail = 2*power/((2*terms+1)*(1-z*z))
    return total, total+tail


l2, u2 = log_interval(F(1, 3), 330)
l3, u3 = log_interval(F(1, 2), 520)
la, ua = 422*l2-266*u3, 422*u2-266*l3
lb, ub = 267*l3-423*u2, 267*u3-423*l2
require(0 < la < ua and 0 < lb < ub, "positive log intervals")
delta_low, delta_high = r*la-n*ub, r*ua-n*lb
require(0 < delta_low < delta_high < F(1, 2**200), "complete word has tiny positive closing gap")
require(r >= 7 and F(4, 5)**7 < F(1, 4) and 2**229 < K, "minimum-value prerequisites")
require(K/(2*delta_high) > 2**423, "every real phase passes the ordinary valuation floor")

for prime, expected_d, expected_s, expected_k in DATA["valuation_rows"]:
    modulus = prime**8
    alpha, beta = slopes(modulus)
    ap, at = affine_power(alpha, r, modulus)
    bp, bt = affine_power(beta, n, modulus)
    mult, intercept = ap*bp % modulus, (bp*at+bt) % modulus
    vd = valuation((1-mult) % modulus, prime)
    vs, vk = valuation(intercept, prime), valuation(K, prime)
    require((vd, vs, vk) == (expected_d, expected_s, expected_k), "full selected-root multiplicities")
    require(vs+vk >= vd, "local ordinary integrality holds to full required precision")

raise SystemExit(CHECKER.finish())
