"""Exact finite checks for L10122; default and --quick have equal coverage.

Run from the repository root with uv run --no-sync python and this path.
Runtime is a few seconds; dependencies are the standard library and tools.
No files are written. The published logarithm theorem is not numerically
verified: its explicit qualification belongs to the written infinite proof.
"""

from math import gcd

from tools import Checker, evidence_parser

evidence_parser("Check L10122 word defects and exact tail constants.").parse_args()
CHECKER = Checker(quiet=True)
K = 1551848006402113504948370330097145984603738386486617026684794267558205


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def affine(word):
    p, q, s = 1, 1, 0
    for t in word:
        pi, qi = 3**(107+t), 2**(263+t)
        p, q, s = pi*p, qi*q, pi*s+qi*q
    return p, q, s


count = 0
for m in range(2, 81):
    for n in range(1, m):
        if gcd(m, n) != 1:
            continue
        word = tuple(159+(i+1)*n//m-i*n//m for i in range(m))
        p, q, s = affine(word)
        require(gcd(q-p, s) == 1, "mechanical complete-rotation gcd one")
        count += 1
require(count == 1965, "complete stated mechanical domain")

for a, b in ((0, 1), (158, 159), (159, 160), (159, 161), (0, 400)):
    p1, q1, s1 = affine((a, b))
    p2, q2, s2 = affine((b, a))
    require((p1, q1) == (p2, q2), "commutator has common multiplier")
    expected = 2**(263+a)*3**(107+a)*(3**(b-a)-2**(b-a))
    require(s1-s2 == expected, "whole affine commutator")

a, b = 3**266, 2**422
for r, n in ((3, 2), (4, 3), (5, 9), (7, 12), (500, 1001)):
    p, q, s = affine((159,)*r+(160,)*n)
    d, g = q-p, gcd(q-p, s)
    x, y = b**r-a**r, (3*a)**n-(2*b)**n
    require(d > 0 and x > 0 and y > 0, "two-run positive-closing domain")
    require(x % g == y % g == 0, "whole-divisor run-gap consequences")
    require(K*s % d != 0, "finite two-run nonintegrality control")

p, q, s = affine((159, 159, 159, 160, 160))
require(q > p and gcd(q-p, s) == 7, "nonmechanical coprime-count control")
require(0 < K < 2**230, "actual constant bound")
require(3**266 > 2**230*521*266**14, "D greater than K base")
require(3*266**14 > 267**14, "D greater than K monotone ratio")
require(3**266 > 2**230*521*534**14, "two-run exponential base")
require(3**133*2**14 > 3**14, "two-run monotone ratio")
raise SystemExit(CHECKER.finish())
