"""Check four complete P5 futures, coefficient heights, and binary factors.

Run from the repository root with uv run --no-sync python <this file>.
Typical runtime is below one minute; peak memory is below 160 MiB.
All guards use exact integers or fractions. Floating logarithms are report-only
approximations, never evidence decisions. This does not verify the literature
proofs, the all-rational certificates of L4051, or a universal future bound.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parents[2] / 'terminal_bank'


def require(ok, why):
    if not ok:
        raise ValueError(why)


def v2(n):
    require(n != 0, 'finite valuation')
    return (n & -n).bit_length() - 1


def small_vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def log2(n):
    n = abs(n)
    b = n.bit_length()
    return math.log2(n >> max(b - 52, 0)) + max(b - 52, 0)


def complexity(n, length, width=None):
    # All factors of the complete canonical binary word; reversal preserves counts.
    s = bin(n)[2:] if width is None else format(n, f'0{width}b')
    seen = bytearray(1 << length)
    mask = (1 << length) - 1
    x = 0
    for i, c in enumerate(s):
        x = ((x << 1) | (c == '1')) & mask
        if i + 1 >= length:
            seen[x] = 1
    return sum(seen)


def digit3_count(n):
    # Divide into base-3^30 chunks to avoid millions of giant divisions.
    count = 0
    base = 3**30
    while n:
        n, chunk = divmod(n, base)
        while chunk:
            chunk, d = divmod(chunk, 3)
            count += d != 0
    return count


def row_at(u, y, t, o, e, p3, d, exact_power):
    dw = 22 * e - 7 * p3
    require(dw != 0, 'nonzero D')
    require(math.gcd(dw, 6) == 1, 'D is a 2- and 3-adic unit')
    # Reduced hyperplane coefficients (7,-22*y).
    gcd = math.gcd(7, 22 * y)
    lh = (22 * y) // gcd
    xh = u * p3  # true powers give 3^(k+O), witnesses retain their own U.
    require(xh > 1 << t, 'larger homogeneous coordinate')
    c, hh = (1, 4) if d == 2 else (11, 8)
    alpha = Fraction(7 * c * p3 - 22 * (c * e + hh * (1 << t)), 7 * c * p3)
    terminal = u - alpha
    require(
        Fraction(9, 7) <= terminal - u <= Fraction(81, 7), 'positive terminal interval'
    )
    require(terminal > 0, 'positive terminal')
    prec = v2(u * alpha.denominator - alpha.numerator)
    h_alpha = math.log(max(abs(alpha.numerator), alpha.denominator))
    k = log2(u) / math.log2(3)
    bp = k / h_alpha + 1 / math.log(3)
    bl = (
        (48 / math.log(2) ** 4)
        * max(math.log(bp) + math.log(math.log(2)) + 0.4, 10) ** 2
        * math.log(3)
        * h_alpha
    )
    alpha3 = Fraction(dw, 22 * y)
    require(alpha3.numerator % 3 and alpha3.denominator % 3, '3-adic units')
    require(
        dw % 11 != 0 and alpha3.denominator % 11 == 0, 'independence from 2 at prime 11'
    )
    h3 = math.log(max(abs(alpha3.numerator), alpha3.denominator))
    bp3 = t / h3 + 1 / math.log(3)
    bl3 = (
        (72 / math.log(3) ** 4)
        * max(math.log(bp3) + math.log(math.log(3)) + 0.4, 10 * math.log(3), 10) ** 2
        * math.log(3)
        * h3
    )
    require(lh * lh > xh, 'coefficient height exceeds half point height')
    return {
        'T': t,
        'O': o,
        'D_bits': abs(dw).bit_length(),
        'y_bits': y.bit_length(),
        'point_h2': log2(xh),
        'coefficient_h2': log2(lh),
        'coefficient_over_point': log2(lh) / log2(xh),
        'D_h2': log2(dw),
        'endpoint_outside_2_3_h2': log2(y) - v2(y),
        'target_h2': h_alpha / math.log(2),
        'target_precision2': prec,
        'BL2_upper_if_exact_power': bl if exact_power else None,
        'alpha3_h2': h3 / math.log(2),
        'alpha3_gcd': math.gcd(dw, 22 * y),
        'BL3_upper_approx': bl3,
        'BL3_RHS_rigorous_lower': 3600
        * (max(abs(alpha3.numerator), alpha3.denominator).bit_length() - 1),
    }


def replay(label, a, u, expected=None):
    k = 3 * a + 2
    power = 3**k
    require(a >= 6 and a % 5 == 1, 'admissible parameter scale')
    require(power <= u < 3 * power, 'complete ordinary size window')
    is_power = u == power
    vu = k if is_power else small_vp(u, 3)
    z, rem = divmod(7 * (u - 1), 22)
    require(rem == 0 and z > 0 and v2(z) in (2, 3), 'integer start')
    y = z
    t = o = e = 0
    p3 = 1
    rhs = 7 * u
    word = []
    run_lengths = []
    prefix_rows = []
    while True:
        d = v2(y)
        require(d in (2, 3), 'departure depth')
        yn, r = divmod(3**d * y + 2**d, 2 ** (d + 1))
        require(r == 0, 'integral block')
        dn = v2(yn)
        if dn not in (2, 3):
            break
        e = 3**d * e + (1 << (t + d))
        p3 *= 3**d
        rhs *= 3**d
        t += d + 1
        o += d
        y = yn
        dw = 22 * e - 7 * p3
        require(
            (22 * y << t) - dw == rhs, 'exact power/ordinary-U identity at every prefix'
        )
        require(0 <= e < 4 * p3, 'positive endpoint interval at every prefix')
        require(y % 3 == 2 and dw % 3 != 0 and dw % 2 != 0, 'local units')
        if word and word[-1] == d:
            run_lengths[-1] += 1
        else:
            run_lengths.append(1)
        word.append(d)
        if is_power:
            prefix_rows.append(row_at(u, y, t, o, e, p3, dn, is_power))
        require(len(word) < 100000, 'fixture bound, no census')
    word_s = ''.join(map(str, word))
    if expected:
        require(
            word_s == expected['word'] and t == expected['fut'], 'entire retained word'
        )
        require(z == int(expected['Z_hex'], 16), 'retained Z')
        require(z.bit_length() == expected['seed_bits'], 'retained seed scale')
        require(
            t >= (z.bit_length() if expected['kind'] == 'weak' else 4 * a),
            'witness reaches its stated threshold',
        )
    if is_power:
        require(
            (word_s, t, z.bit_length())
            == {40806: ('3232', 14, 194030), 1778076: ('2232232', 23, 8454553)}[a],
            'true full history',
        )
    end = row_at(u, y, t, o, e, p3, v2(y), is_power)
    # The exact equality distinguishes the controls by precisely this deficit.
    require(rhs == 7 * u * p3, 'terminal equality without accumulated recurrence')
    require(
        vu == (k if is_power else expected['v3_U']), '3-adic distinguishing hypothesis'
    )
    require(
        end['BL3_RHS_rigorous_lower'] > o + vu,
        '3-adic bound cannot exclude this history',
    )
    if is_power:
        require(end['alpha3_gcd'] in (1, 7), 'complete reduced height cost')
    # Binary residue at the complete cylinder precision, including endpoint depth.
    precision = t + v2(y) + 2  # Z-cylinder is one bit shorter; U=1+22Z/7 adds one.
    low = u % (1 << precision)
    p8 = complexity(u, 8)
    p12 = complexity(u, 12)
    result = {
        'label': label,
        'a_scale': a,
        'k_scale': k,
        'power': is_power,
        'v3_U': vu,
        'seed_bits': z.bit_length(),
        'U_bits': u.bit_length(),
        'full_word': word_s if len(word) < 30 else 'retained asset word',
        'blocks': len(word),
        'runs': len(run_lengths),
        'max_run': max(run_lengths),
        'future': t,
        'exit_depth': dn,
        'terminal_depth': v2(y),
        'full_equation_terms': len(word) + 3,
        'carry_polynomial_degree': t - 1,
        'ESS_variables': len(word) + 2,
        'ESS_ambient_rank': 2 * (len(word) + 2),
        'exact3_order': o + vu,
        'required_power3_order': o + k,
        'binary_ones_U': u.bit_count(),
        'binary_ones_y': y.bit_count(),
        'binary_ones_D': abs(22 * e - 7 * p3).bit_count(),
        'ternary_nonzero_U': 1 if is_power else digit3_count(u),
        'binary_complexity_8': p8,
        'binary_complexity_12': p12,
        'linear_complexity_C_lower': p12 / 12,
        'low_binary_precision': precision,
        'low_binary_ones': low.bit_count(),
        'low_binary_complexity_8': complexity(low, 8, precision),
        'low_binary_complexity_12': complexity(low, 12, precision),
        'end': end,
        'prefix_rows': prefix_rows,
    }
    print(json.dumps(result), flush=True)
    return result


def controls():
    require((9 * 4 - 4) // 8 == 4 and 4 - 4 == 0, '3x-1 cycle and zero terminal factor')
    z = 14743768
    for d in (3, 3, 2, 2, 2, 3):
        require(
            z % 3 == 1 and (z - 1) // 3 > 0 and v2(z) == d, '5x+1 positive root lattice'
        )
        z, rem = divmod(5**d * z + 2**d, 2 ** (d + 1))
        require(rem == 0 and z % 3 == 1, '5x+1 lattice preserved')
    require(v2(z) == 2, '5x+1 terminal depth')
    require(4 * (16 - 3**2 * (3 - 2)) == 28, 'positive base-three root coefficient')
    require(
        4 * (16 - 5**2 * (5 - 2)) == -236 and (-236) % 3 == 1,
        'base-five normalization loses positivity and lattice',
    )
    # Elementary sensitivity controls for the new digit and equation checks.
    require(complexity(1 << 40, 8) == 2, 'sparse binary control')
    require(complexity(int('01' * 24, 2), 8) == 2, 'periodic binary control')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    cases = [(f'power_{a}', a, None) for a in (40806, 1778076)]
    for label in ('strong', 'weak'):
        raw = json.loads((BASE / 'evidence/assets' / f'{label}_fake.json').read_text())
        cases.append((label + '_nonpower', raw['a_scale'], raw))
    expected = {
        'power_40806': (4, 4, 14, 10, 97194, 4096),
        'power_1778076': (7, 5, 23, 16, 4228284, 4096),
        'strong_nonpower': (46590, 23456, 163224, 116634, 97116, 4096),
        'weak_nonpower': (1362, 696, 4786, 3424, 2389, 2856),
    }
    for label, a, raw in cases:
        try:
            u = 3 ** (3 * a + 2) if raw is None else int(raw['U_hex'], 16)
            result = replay(label, a, u, raw)
            observed = tuple(result[key] for key in ('blocks', 'runs', 'future')) + (
                result['end']['O'],
                result['binary_ones_U'],
                result['binary_complexity_12'],
            )
            require(
                observed == expected[label], 'reported full-history and digital table'
            )
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(label, True)
    try:
        controls()
    except Exception as error:
        checker.check(
            'affine and digital controls', False, f'{type(error).__name__}: {error}'
        )
    else:
        checker.check('affine and digital controls', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
