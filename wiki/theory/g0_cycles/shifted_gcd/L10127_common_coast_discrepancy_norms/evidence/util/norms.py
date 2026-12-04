"""Exact whole-word norm valuations and retained controls for L10127.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite check, in a few seconds.
Integer/Fraction arithmetic is exact. Infinite assertions have written proofs.
Required inputs resolve relative to this file; no output file is written.
"""

from tools import Checker, evidence_parser

evidence_parser('Exact whole-word norm valuations and retained controls for L10127.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from math import gcd
from sympy import Poly, Symbol, resultant
X = Symbol('X')
A, B = (3 ** 266, 2 ** 422)
K = 1551848006402113504948370330097145984603738386486617026684794267558205

def valuation(z, p):
    require(z, 'z')
    count = 0
    while z % p == 0:
        z //= p
        count += 1
    return count

def data(bits):
    word = tuple(map(int, bits))
    m, n, count = (len(word), sum(word), 0)
    coeff, ds = ([], [])
    for j in range(m):
        if j:
            count += word[-j]
        coeff.append(2 ** (n - count) * 3 ** count)
        ds.append(m * count - n * j)
    f = Poly(sum((c * X ** j for j, c in enumerate(coeff))), X)
    h = Poly(2 ** n - 3 ** n * X ** m, X)
    p = sum((c * A ** j * B ** (m - 1 - j) for j, c in enumerate(coeff)))
    d = B ** m * 2 ** n - A ** m * 3 ** n
    return (f, h, p, d, ds)
rows = []
for bits in ('00011', '0010110', '0010111', '00000111111111', '0000111', '0011011', '00000001111', '01010100111'):
    f, h, p, d, ds = data(bits)
    m, n = (len(bits), bits.count('1'))
    require(gcd(m, n) == 1, 'gcd(m, n) == 1')
    require(len({x % m for x in ds}) == m, 'len({x % m for x in ds}) == m')
    norm = abs(int(resultant(f, h, X)))
    u2, u3 = (m * n - max(ds), n * (m - 1) + min(ds))
    require(valuation(norm, 2) == u2, 'valuation(norm, 2) == u2')
    require(valuation(norm, 3) == u3, 'valuation(norm, 3) == u3')
    core = norm // (2 ** u2 * 3 ** u3)
    delta = max(ds) - min(ds)
    require(core ** 2 <= 3 ** (2 * delta) * m ** m, 'core**2 <= 3**(2*delta)*m**m')
    for shift in (1, m // 2):
        ff, hh, _, _, dd = data(bits[shift:] + bits[:shift])
        nn = abs(int(resultant(ff, hh, X)))
        vv2, vv3 = (m * n - max(dd), n * (m - 1) + min(dd))
        require(nn // (2 ** vv2 * 3 ** vv3) == core, 'nn//(2**vv2*3**vv3) == core')
        require(max(dd) - min(dd) == delta, 'max(dd)-min(dd) == delta')
    if d > 0:
        require(core % gcd(d, p) == 0, 'core % gcd(d, p) == 0')
    rows.append({'word': bits, 'm': m, 'n': n, 'd_min': min(ds), 'd_max': max(ds), 'discrepancy_span': delta, 'v2_resultant': u2, 'v3_resultant': u3, 'stripped_resultant': str(core), 'positive_closure': d > 0, 'selected_root_gcd': str(gcd(d, p)), 'norm_intersection': str(gcd(d, core))})
r, n = (500, 1001)
m = r + n
norm, rem = divmod(3 ** (r * n) - 2 ** (r * n), (3 ** r - 2 ** r) * (3 ** n - 2 ** n))
require(rem == 0 and gcd(r, n) == 1 and (gcd(norm, 6) == 1), 'rem == 0 and gcd(r, n) == 1 and gcd(norm, 6) == 1')
d = 2 ** 634423 - 3 ** 400267
require(norm > d > K and gcd(d, norm) == 1, 'norm > d > K and gcd(d, norm) == 1')
require((d.bit_length(), norm.bit_length()) == (634423, 790895), '(d.bit_length(), norm.bit_length()) == (634423, 790895)')
f, h, _, _, ds = data('01011010')
require(resultant(f, h, X) == 0, 'resultant(f, h, X) == 0')
require(len(set(ds)) < len(ds), 'len(set(ds)) < len(ds)')
raise SystemExit(CHECKER.finish())
