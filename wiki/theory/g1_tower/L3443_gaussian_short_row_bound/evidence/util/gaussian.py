"""Exact first tests: shifted Gaussian transport, common content, and scope.

The finite checks support the written size and transport arguments.
They do not prove an escaping-height estimate.
"""

from __future__ import annotations

import importlib.util
import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from flint import fmpz_mat

ROOT = Path(__file__).resolve().parents[6]
SOURCE = ROOT / 'wiki/theory/g1_tower/L3442_gaussian_pencil_height/evidence/main.py'
SPEC = importlib.util.spec_from_file_location('gaussian_claim', SOURCE)
pc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pc)
H, Z, C = pc.H, pc.Z, pc.C
CHECKER = None
SHARED = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence'
)
sys.path.insert(0, str(SHARED))
from util.released import character_minimum


def check(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def coefficient(k):
    return Z**k * H ** (k * (k - 1)) * (1 + C * H**k)


def prefix(s):
    if s >= 0:
        return sum((coefficient(k) for k in range(s)), F(0))
    return -sum((coefficient(k) for k in range(s, 0)), F(0))


def pairs(n, m):
    bs = [pc.basis(n, m, t) for t in range(3)]
    return [
        pc.evaluate(*pc.combine(bs[i], bs[j]), m) for i, j in ((0, 1), (0, 2), (1, 2))
    ]


def odd_content(pair):
    den = lcm(*(x.denominator for x in pair))
    value = gcd(*(int(x * den) for x in pair))
    for p in (2, 3):
        while value and value % p == 0:
            value //= p
    return value


def shifted_transport():
    results = []
    for n in (3, 4, 6):
        for s in (-n, n, 2 * n):
            m = 3 * n
            effective = m + s
            old = pairs(n, effective)
            pc.Z, pc.C = Z * H ** (2 * s), C * H**s
            new = pairs(n, m)
            pc.Z, pc.C = Z, C
            factor = Z**s * H ** (s * (s - 1))
            correction = prefix(s)
            for j, ((a, b), original) in enumerate(zip(new, old)):
                transported = (correction * b + factor * a, b)
                check(
                    transported == tuple(H ** (-2 * s) * x for x in original),
                    'complete raw shifted transport',
                )
                check(
                    pc.primitive(transported) == pc.primitive(original),
                    'primitive shifted transport',
                )
            results.append(
                {
                    'N': n,
                    'm': m,
                    's': s,
                    'effective_m': effective,
                    'all_three_identical': True,
                }
            )
    return results


def content_test():
    results = []
    for n in (3, 4, 6, 8):
        m = 2 * n
        cs = [odd_content(p) for p in pairs(n, m)]
        common = gcd(*cs)
        ak = 3 ** (8 * (2 * n + 1)) - 2 ** (8 * (2 * n + 1))
        product = 1
        for j in range(1, 2 * n + 1):
            product *= 3 ** (8 * j) - 2 ** (8 * j)
        check(all(x % ak == 0 for x in cs), 'known common divisor')
        check(
            common % product != 0,
            'whole index product is not common content on this input',
        )
        results.append(
            {
                'N': n,
                'm': m,
                'content_bits': [x.bit_length() for x in cs],
                'common_bits': common.bit_length(),
                'common_over_AK': str(common // ak),
                'index_product_bits': product.bit_length(),
                'index_divides_common': False,
            }
        )
    return results


def finite_lattice_counterexamples():
    # Rank-two lattice <(2^E,0),(f,1)> with f=1.  An escaping shortest
    # weighted row (1,243) is present at every precision.  Its length is
    # bounded while its character margin tends to infinity.
    results = []
    for e in (16, 32, 64):
        # For b != 0, height >=243+1, unless a=0; then b is a
        # nonzero multiple of 2^E.  For b=0, height >=2^E.
        check(2**e > 244, 'character-minimum comparison')
        for b in range(-20, 21):
            for j in range(-2, 3):
                a = b + j * 2**e
                if a % 3:
                    check(
                        abs(a) + 243 * abs(b) >= 244,
                        'small-coordinate check of exact minimum',
                    )
        results.append(
            {'E': e, 'f': 1, 'character_minimum': 244, 'bounded_first_vector': [1, 1]}
        )
    return results


def actual_images():
    result = []
    adapt_check = lambda label, condition: check(condition, label)
    for n in (3, 4, 6, 8, 12):
        m = 2 * n
        e = 112 * n * n - 4 * n - 9
        u = 8 * n * n - 9 * n - 4
        generators = [pc.primitive(pair) for pair in pairs(n, m)]
        mat = fmpz_mat([[a, 243 * b] for a, b in generators])
        hh, transform = mat.hnf(transform=True)
        check(
            transform * mat == hh and abs(int(transform.det())) == 1, 'actual image HNF'
        )
        keep = [i for i in range(3) if hh[i, 0] or hh[i, 1]]
        check(len(keep) == 2, 'actual image rank')
        reduced = character_minimum(
            [[int(hh[i, j]) for j in range(2)] for i in keep], adapt_check
        )
        det = reduced['determinant'] // 243
        k = det // 2**e
        check(det == 2**e * k and k % 2 == 1, 'actual odd index')
        # This bound retains G through G <= numerator(delta_2).
        bound = 100 * 2**11 * 3 ** (64 * n * n + 6 * n - 20)
        check(k < bound, 'all-order elementary bound for full odd index')
        a, bb = reduced['basis'][0]
        check(bb % 243 == 0, 'weighted coordinate')
        b = bb // 243
        height = abs(a) + abs(bb)
        check(
            height < 2 ** (e - 4 * n * n + 8 * n), 'all-order shortest-row height bound'
        )
        content = gcd(a, b)
        pa, pb = a // content, b // content
        if pb < 0:
            pa, pb = -pa, -pb
        root = F(-pa, 243 * pb) if pb else None
        inadmissible = root is None or root.denominator != 1 or root <= 0
        precision = e + 64
        f = pc.bank_mod(precision)
        error = (a - b * f) % 2**precision
        check(error != 0, 'finite exact valuation of actual first row')
        exact = (error & -error).bit_length() - 1
        check(exact >= e, 'actual first-row common precision')
        check(exact == e, 'finite-grid first-row exact precision')
        check(a % 3 != 0, 'finite-grid first row escapes')
        check(inadmissible, 'finite-grid primitive row has no positive integer root')
        control = character_minimum([[2**e, 0], [-243 * k, 243 * k]], adapt_check)
        check(control['determinant'] == reduced['determinant'], 'full-index control')
        check(control['norm'] == 2**e, 'control character obstruction')
        result.append(
            {
                'N': n,
                'E': e,
                'U': u,
                'odd_index_bits': k.bit_length(),
                'shortest_raw_margin': e - height.bit_length(),
                'shortest_exact_error': exact,
                'raw_first_character': a % 3,
                'primitive_first_character': pa % 3,
                'primitive_b_bits': abs(pb).bit_length(),
                'positive_integer_root': not inadmissible,
                'character_margin': e - reduced['norm'].bit_length(),
                'unconditional_short_margin_lower_bound': 4 * n * n - 8 * n,
            }
        )
    return result


def theta_completion():
    # Both tails are convergent in Q_2; finite symmetric sums already
    # give the exact completion identity, so no analytic theorem is used.
    y = 6 * H**2
    out = []
    for length in (2, 4, 8):

        def psi(point):
            return sum((H ** (k * k) * point**k for k in range(length + 1)), F(0))

        def theta(point):
            return sum(
                (H ** (k * k) * point**k for k in range(-length, length + 1)), F(0)
            )

        left = psi(y) + C * psi(H * y)
        right = theta(y) + C * theta(H * y) - psi(1 / y) - C * psi(1 / (H * y)) + 1 + C
        check(left == right, 'bilateral completion')
        out.append({'symmetric_cutoff': length, 'identity': True})
    check(pc.valuation(y, 2) + pc.valuation(y, 3) == 2, 'forward orbit invariant')
    check(
        pc.valuation(1 / y, 2) + pc.valuation(1 / y, 3) == -2, 'reverse orbit invariant'
    )
    return out


def affine_window_pullback():
    result = []
    slope, initial, gap = 4, 5, 1
    for start in (1, 2, 4):
        n = 10 * start
        m = 2 * n
        depth = slope * start + initial
        q = F(2, 3) ** slope
        z = F(2 ** (slope + depth + gap), 3 ** (slope + depth))
        gs = pc.gaussian(n, q)
        qs = [(-1) ** j * q ** ((m - 1) * j) * gs[j] for j in range(n + 1)]
        qvalue = sum(qs[j] * z**j for j in range(n + 1))
        pvalue = sum(
            z**k
            * sum(
                qs[j] * q ** ((k - j) * (k - j - 1) // 2) for j in range(min(k, n) + 1)
            )
            for k in range(m)
        )
        jclear = slope * n * (5 * n - 1) // 2 + (2 * n - 1) * depth
        aa, bb = pvalue * 3**jclear, qvalue * 3**jclear
        check(aa.denominator == bb.denominator == 1, 'local affine integral clearing')
        local_a = -(2**gap - 1) * int(aa)
        local_b = 3**depth * int(bb)
        sclock = tclock = offset = 0
        for j in range(start):
            dj = slope * j + initial
            offset = 3**dj * offset + (2**gap - 1) * 2**tclock
            sclock += dj
            tclock += gap + slope * (j + 1) + initial
        a = 2**tclock * local_a - local_b * offset
        b = 3**sclock * local_b
        error = 4 * slope * n * n + (slope + 3 * depth + 3 * gap) * n + tclock
        height = abs(a) + abs(b)
        # Independent reset expansion for rho at one more bit than the
        # predicted exact error; the tail starts at increasing clocks.
        modulus = 2 ** (error + 1)
        ss = tt = rho = j = 0
        while tt < error + 1:
            ss += slope * j + initial
            rho -= 2**tt * pow(3**ss, -1, modulus)
            j += 1
            tt += gap + slope * j + initial
        check(
            (a - b * rho) % modulus == 2**error,
            'original affine-bank exact pullback valuation',
        )
        check(
            error > height.bit_length(),
            'linear-length affine window has positive margin',
        )
        result.append(
            {
                'prefix_start': start,
                'n': n,
                'prefix_T': tclock,
                'window_length': 3 * n,
                'original_error': error,
                'original_height_bits': height.bit_length(),
                'raw_original_margin': error - height.bit_length(),
            }
        )
    check(3**17 < 2**27, 'strict sign bound for affine asymptotic gain')
    return result
