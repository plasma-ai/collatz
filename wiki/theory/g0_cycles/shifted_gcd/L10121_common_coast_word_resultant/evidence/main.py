"""Exact finite checks for L10121; no files are written.

Run from the repository root with uv run --no-sync python and this path.
Both modes check the entire stated finite domain in a few seconds.
Dependencies: standard library, SymPy, and tools.Checker. The universal
identities and nonvanishing argument have a written proof, not a census.
"""

from fractions import Fraction
from math import gcd

from sympy import Poly, Symbol, resultant
from sympy import gcd as polynomial_gcd

from tools import Checker, evidence_parser

evidence_parser("Check L10121 whole-word polynomial controls.").parse_args()
CHECKER = Checker(quiet=True)
X = Symbol("X")
A, B = 3**266, 2**422
K = 1551848006402113504948370330097145984603738386486617026684794267558205


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def core(value):
    value = abs(int(value))
    require(value != 0, "nonzero input to stripped resultant")
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def homogenize(poly, a, b):
    degree = poly.degree()
    return sum(int(c) * a**j * b ** (degree-j) for (j,), c in poly.terms())


def word_data(word, a=A, b=B):
    m, n = len(word), sum(word)
    count = 0
    coeff = []
    for j in range(m):
        if j:
            count += word[-j]
        coeff.append(2**(n-count) * 3**count)
    f = Poly(sum(c * X**j for j, c in enumerate(coeff)), X)
    h = Poly(2**n - 3**n * X**m, X)
    return f, h, homogenize(f, a, b), homogenize(h, a, b)


def closing(word):
    p, q, s = 1, 1, 0
    for bit in word:
        pi, qi = A * 3**bit, B * 2**bit
        p, q, s = pi*p, qi*q, pi*s+qi*q
    return q-p, s


for word in ((0, 0, 0, 1, 1), (0, 1, 0, 0, 1, 1, 0),
             (0, 0, 1, 0, 1, 1, 1), (0,)*5+(1,)*9):
    f, h, p, d = word_data(word)
    raw_d, raw_s = closing(word)
    require(d == raw_d, "same whole closing denominator")
    require(Fraction(K*B*p, d) == Fraction(K*raw_s, d), "whole closing value")
    require(core(resultant(f, h, X)) % gcd(d, p) == 0, "resultant divisor")
    beta = tuple(reversed(word))
    count, boundary = 0, 0
    for j in range(len(word)):
        boundary += (beta[j]-beta[j-1]) * 2**(sum(word)-count) * 3**count * X**j
        count += beta[j]
    difference = f*Poly((1-X)*(2-3*X), X)-Poly(X*boundary, X)
    require(difference.rem(h).is_zero, "whole cyclic boundary identity")

for r, n in ((3, 2), (4, 3), (5, 9), (7, 12)):
    f, h, _, _ = word_data((0,)*r+(1,)*n)
    formula, remainder = divmod(3**(r*n)-2**(r*n), (3**r-2**r)*(3**n-2**n))
    require(remainder == 0, "two-run norm quotient integral")
    require(core(resultant(f, h, X)) == formula, "independent polynomial resultant")

r, n = 500, 1001
d = 2**634423-3**400267
norm, remainder = divmod(3**(r*n)-2**(r*n), (3**r-2**r)*(3**n-2**n))
require(gcd(r, n) == 1 and remainder == 0 and d > 0, "large control domain")
require((d.bit_length(), norm.bit_length()) == (634423, 790895), "large exact sizes")
require(norm > d, "resultant size supplier false")
require(gcd(d, norm) == 1 and K < d, "actual norm intersection repairs size failure")

f, h, p, d = word_data((0,)*3+(1,)*7, 9, 32)
c = gcd(d, core(resultant(f, h, X)))
require((d, c, gcd(d, p)) == (144107562478370885, 43, 1), "norm loses selected root")
k_control = d//43
require(k_control == 3351338662287695, "changed constant")
require(k_control*c % d == 0 and k_control*p % d != 0, "necessary condition is not equivalent")
fp, hp = Poly(f.as_expr(), X, modulus=43), Poly(h.as_expr(), X, modulus=43)
selected = 9 * pow(32, -1, 43) % 43
require(polynomial_gcd(fp, hp) == Poly(X+7, X, modulus=43), "other common root")
require(selected == 7 and int(fp.eval(selected)) % 43 == 21, "actual root does not vanish")
require(int(fp.eval(-selected)) % 43 == 0, "norm selected the opposite root")

word = (0, 1, 0, 1, 1, 0, 1, 0)
require(all(word != word[:d]*(8//d) for d in (1, 2, 4)), "primitive zero-resultant word")
f, h, p, d = word_data(word)
common = polynomial_gcd(f, h)
require(common == Poly(3*X**2+2, X), "formal common factor")
require(resultant(f, h, X) == 0, "primitive word has zero resultant")
fr, hr = f.exquo(common), h.exquo(common)
require(fr == Poly(27*X**5+18*X**4+8*X+8, X), "reduced numerator polynomial")
require(hr == Poly(-27*X**6+18*X**4-12*X**2+8, X), "reduced denominator polynomial")
p0, d0 = homogenize(fr, A, B), homogenize(hr, A, B)
require(Fraction(K*B*p0, d0) == Fraction(K*B*p, d), "factor cancellation retains closure")
require(resultant(fr, hr, X) == 2**15*3**12, "reduced resultant is a 2,3-unit")
require(gcd(d0, p0) == 1 and d0 > K, "reduced denominator excludes ordinary closure")

for word, gaps in (((0, 0, 0, 1, 1), (3,)), ((0, 0, 1, 1, 0, 1, 1), (2, 1))):
    d, s = closing(word)
    require(d > 0 and gcd(d, s) == 7 and gcd(len(word), sum(word)) == 1, "coprime counts with raw gcd seven")
    if len(gaps) > 1:
        residues = [(B**r-A**r) % 7 for r in gaps]
        require(residues == [5, 2] and residues[0]*residues[1] % 7 == 3, "run gaps and their product fail")

_, _, p, d = word_data((1, 0), 3, 8)
require((d, p) == (101, 22) and 101*8*p//d == 176, "positive shape-cycle closing value")
require(9*176//16+101 == 200 and 3*200//8+101 == 176, "positive shape cycle survives")
raise SystemExit(CHECKER.finish())
