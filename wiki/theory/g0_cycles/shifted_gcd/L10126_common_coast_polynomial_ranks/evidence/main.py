"""Universal-prefix, full local valuation and ordinary physical-edge controls for L10126.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite check, in a few seconds.
Integer/Fraction arithmetic is exact. Infinite assertions have written proofs.
Required inputs resolve relative to this file; no output file is written.
"""

from tools import Checker, evidence_parser

evidence_parser('Universal-prefix, full local valuation and ordinary physical-edge controls for L10126.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

import json
import itertools
from fractions import Fraction as F
from math import lcm
from pathlib import Path
K = 1551848006402113504948370330097145984603738386486617026684794267558205
A, B = (3 ** 266, 2 ** 422)
N, remainder = divmod(K - 50005 * 3 ** 82, 2 ** 17)
require(remainder == 0, 'remainder == 0')

def log_bounds(d, bits):
    scale, lower, terms, power = (1 << bits, 0, 0, d)
    while True:
        lower += 2 * scale // ((2 * terms + 1) * power)
        terms += 1
        power *= d * d
        if 2 * scale * d * d < (2 * terms + 1) * power * (d * d - 1):
            break
    return (F(lower, scale), F(lower + terms + 1, scale))
l2, u2 = log_bounds(3, 9000)
l3, u3 = log_bounds(2, 9000)
la, ua = (422 * l2 - 266 * u3, 422 * u2 - 266 * l3)
lb, ub = (267 * l3 - 423 * u2, 267 * u3 - 423 * l2)
r0, n0, mod = (300, 8580, 5005)
data = json.loads((Path(__file__).resolve().parent / 'assets/universal_word.json').read_text())
r, n = (int(data['A_count']), int(data['B_count']))
rr, r_rem = divmod(r, r0)
ss, n_rem = divmod(n, n0)
require(r_rem == n_rem == 0, 'r_rem == n_rem == 0')
low, high = (r * la - n * ub, r * ua - n * lb)
require(0 < low < high < F(1, 2 ** 4000), '0 < low < high < F(1, 2**4000)')
require(r > 8 and n > 8 and (rr % mod == ss % mod == 1), 'r > 8 and n > 8 and rr % mod == ss % mod == 1')
require(K / high > 2 ** 4229, 'K/high > 2**4229')

def valuation(z, prime):
    require(z, 'z')
    k = 0
    while z % prime == 0:
        z //= prime
        k += 1
    return k

def affine_power(slope, exponent, modulus, intercept=1):
    rp, rt, bp, bt = (1, 0, slope, intercept)
    while exponent:
        if exponent & 1:
            rp, rt = (bp * rp % modulus, (bp * rt + bt) % modulus)
        bp, bt = (bp * bp % modulus, (bp * bt + bt) % modulus)
        exponent //= 2
    return (rp, rt)
local_rows = []
for prime in (5, 7, 11, 13):
    modulus = prime ** 8
    alpha = A * pow(B, -1, modulus) % modulus
    beta = 3 * alpha * pow(2, -1, modulus) % modulus
    ap, at = affine_power(alpha, r, modulus)
    bp, bt = affine_power(beta, n, modulus)
    vd = valuation((1 - ap * bp) % modulus, prime)
    vs = valuation((bp * at + bt) % modulus, prime)
    vk = valuation(K, prime)
    require(vs + vk >= vd, 'vs+vk >= vd')
    local_rows.append([prime, vd, vs, vk])
require(local_rows == [[5, 2, 2, 1], [7, 1, 1, 0], [11, 1, 1, 0], [13, 1, 1, 0]], 'local_rows == [[5, 2, 2, 1], [7, 1, 1, 0],\n                      [11, 1, 1, 0], [13, 1, 1, 0]]')
prefix = tuple(map(int, data['prefix']))
require(set(prefix) == {0, 1}, 'set(prefix) == {0, 1}')
require(len(prefix) == 256 and sum(prefix) == 128, 'len(prefix) == 256 and sum(prefix) == 128')
require(len({tuple((prefix + prefix)[i:i + 8]) for i in range(256)}) == 256, 'len({tuple((prefix+prefix)[i:i+8]) for i in range(256)}) == 256')
repeat = lcm(*(p ** 15 * (p - 1) for p in (5, 7, 11, 13)))
require(repeat == int(data['prefix_repetitions']), 'repeat == int(data["prefix_repetitions"])')
c0 = c1 = 128 * repeat
require(r - c0 == int(data['following_A_count']), 'r-c0 == int(data["following_A_count"])')
require(n - c1 == int(data['following_B_count']), 'n-c1 == int(data["following_B_count"])')
require(data['contains_every_binary_window_of_length'] == 8, 'data["contains_every_binary_window_of_length"] == 8')
require(repeat > 1 and r - c0 > 8 and (n - c1 > 8), 'repeat > 1 and r-c0 > 8 and n-c1 > 8')
universal_local_rows = []
for prime in (5, 7, 11, 13):
    modulus = prime ** 8
    alpha = A * pow(B, -1, modulus) % modulus
    beta = 3 * alpha * pow(2, -1, modulus) % modulus
    pp, pt = (1, 0)
    for bit in prefix:
        slope = (alpha, beta)[bit]
        pp, pt = (slope * pp % modulus, (slope * pt + 1) % modulus)
    pp, pt = affine_power(pp, repeat, modulus, pt)
    require((pp, pt) == (1, 0), '(pp, pt) == (1, 0)')
    require(affine_power(alpha, c0, modulus) == (1, 0), 'affine_power(alpha, c0, modulus) == (1, 0)')
    require(affine_power(beta, c1, modulus) == (1, 0), 'affine_power(beta, c1, modulus) == (1, 0)')
    ap, at = affine_power(alpha, r - c0, modulus)
    bp, bt = affine_power(beta, n - c1, modulus)
    mult, intercept = (bp * ap * pp % modulus, (bp * (ap * pt + at) + bt) % modulus)
    old_ap, old_at = affine_power(alpha, r, modulus)
    old_bp, old_bt = affine_power(beta, n, modulus)
    require((mult, intercept) == (old_bp * old_ap % modulus, (old_bp * old_at + old_bt) % modulus), '(mult, intercept) == (old_bp*old_ap % modulus,\n                                (old_bp*old_at+old_bt) % modulus)')
    vd = valuation((1 - mult) % modulus, prime)
    vs, vk = (valuation(intercept, prime), valuation(K, prime))
    universal_local_rows.append([prime, vd, vs, vk])
require(universal_local_rows == local_rows, 'universal_local_rows == local_rows')

def context(word, j):
    past, future = (word[:j], word[j:])
    rho2, power2 = (1 << future[-1], future[-1] + 1)
    for s in reversed(future[:-1]):
        rho2 = (rho2 - K) * pow(3, -(s - 156), 1 << power2) % (1 << power2) << s
        power2 += s
    modulus2 = 1 << power2
    rho3, modulus3 = (K % A, A)
    for s in past:
        modulus3 *= 3 ** (s - 156)
        rho3 = (K + 3 ** (s - 156) * rho3 * pow(2, -s, modulus3)) % modulus3
    rho = rho2 + modulus2 * ((rho3 - rho2) * pow(modulus2, -1, modulus3) % modulus3)
    return (rho, modulus2 * modulus3)
edge_rows = []
for j in range(4):
    length = 2 * j + 2
    words = tuple(itertools.product((422, 423), repeat=length))
    max_threshold = 0
    for word in words:
        rho, modulus = context(word[:-1], j)
        next_rho, next_modulus = context(word[1:], j)
        ap, bp = (3 ** (word[0] - 156), 2 ** word[-1])
        slope = F(3 ** (word[j] - 156), 2 ** word[j])
        cf = bp * (slope * rho + K - next_rho) / next_modulus
        require(cf.denominator == 1, 'cf.denominator == 1')
        cc = cf.numerator
        require(-bp < cc < ap + F(bp * K, next_modulus), '-bp < cc < ap+F(bp*K, next_modulus)')
        residue = -cc * pow(ap, -1, bp) % bp
        h = residue + 2 * bp
        h_next, remainder = divmod(ap * h + cc, bp)
        z, z_next = (rho + modulus * h, next_rho + next_modulus * h_next)
        require(remainder == 0 and h_next > 0, 'remainder == 0 and h_next > 0')
        require(slope * z + K == z_next, 'slope*z+K == z_next')
        require((z & -z).bit_length() - 1 == word[j], '(z & -z).bit_length()-1 == word[j]')
        require((z_next & -z_next).bit_length() - 1 == word[j + 1], '(z_next & -z_next).bit_length()-1 == word[j+1]')
        physical_u, rem_u = divmod(z - 2 ** 17 * N, 2 ** 17 * 3 ** 82)
        physical_next, rem_next = divmod(z_next - 2 ** 17 * N, 2 ** 17 * 3 ** 82)
        require(rem_u == rem_next == 0 and physical_u > 0 and (physical_next > 0), 'rem_u == rem_next == 0 and physical_u > 0 and physical_next > 0')
        require(physical_u % 243 == physical_next % 243 == 2, 'physical_u % 243 == physical_next % 243 == 2')
        s = word[j]
        require(F(3 ** (s - 238) * (3 ** 82 * physical_u + N), 2 ** s) + F(50005, 2 ** 17) == physical_next, '(F(3**(s-238)*(3**82*physical_u+N), 2**s)\n                +F(50005, 2**17)) == physical_next')
        threshold = 4 * modulus * bp
        require(threshold < 2 ** 4229 < K / high, 'threshold < 2**4229 < K/high')
        max_threshold = max(max_threshold, threshold)
    edge_rows.append({'radius': j, 'realized_extension_windows': len(words), 'maximum_safe_edge_threshold_bits': max_threshold.bit_length()})
raise SystemExit(CHECKER.finish())
