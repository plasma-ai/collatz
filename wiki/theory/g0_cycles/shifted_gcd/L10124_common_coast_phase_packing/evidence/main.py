"""Exact context, packing, constant and shared cyclic-carry checks for L10124-L10125.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick perform the same complete finite check, in a few seconds.
Integer/Fraction arithmetic is exact. Infinite assertions have written proofs.
Required inputs resolve relative to this file; no output file is written.
"""

from tools import Checker, evidence_parser

evidence_parser('Exact context, packing, constant and shared cyclic-carry checks for L10124-L10125.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

import itertools
import math
from fractions import Fraction as F
K = 1551848006402113504948370330097145984603738386486617026684794267558205
A, B = (3 ** 266, 2 ** 422)

def v2(z):
    require(z > 0, 'z > 0')
    return (z & -z).bit_length() - 1

def cls2(future):
    r, exponent = (1 << future[-1], future[-1] + 1)
    for s in reversed(future[:-1]):
        r = (r - K) * pow(3, -(s - 156), 1 << exponent) % (1 << exponent) << s
        exponent += s
    return (r, 1 << exponent)

def cls3(past):
    r, modulus = (K % A, A)
    for s in past:
        modulus *= 3 ** (s - 156)
        r = (K + 3 ** (s - 156) * r * pow(2, -s, modulus)) % modulus
    return (r, modulus)

def context(word, j):
    require(len(word) == 2 * j + 1, 'len(word) == 2 * j + 1')
    r2, m2 = cls2(word[j:])
    r3, m3 = cls3(word[:j])
    rho = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3)
    return (rho, m2 * m3)

def step(z, s):
    return F(3 ** (s - 156), 2 ** s) * z + K

def closed(word):
    p, q, raw = (1, 1, 0)
    for s in word:
        a, b = (3 ** (s - 156), 2 ** s)
        p, q, raw = (a * p, b * q, a * raw + b * q)
    d = q - p
    require(d > 0, 'd > 0')
    z0 = F(K * raw, d)
    values = [z0]
    for s in word:
        values.append(step(values[-1], s))
    require(values.pop() == z0, 'values.pop() == z0')
    return (values, d, raw)

def local_fraction(z, rho, modulus):
    return (z.numerator - z.denominator * rho) % modulus == 0
summary = {'packing': [], 'rational_controls': [], 'carry_edges': [], 'complete_carry_divisors': [], 'ordinary_carry_edges': []}
for j in range(4):
    qmin = 2 ** (422 * (j + 1) + 1) * 3 ** (266 * (j + 1))
    runs, min_rho, steps_min, steps_max = (0, None, 100, 0)
    for word in itertools.product((422, 423), repeat=2 * j + 1):
        rho, modulus = context(word, j)
        require(0 < rho < modulus and modulus >= qmin, '0 < rho < modulus and modulus >= qmin')
        z = rho
        for s in word[j:]:
            require(v2(z) == s, 'v2(z) == s')
            z = step(z, s)
            require(z.denominator == 1, 'z.denominator == 1')
            z = z.numerator
        z = F(rho)
        for s in reversed(word[:j]):
            z = (z - K) * F(2 ** s, 3 ** (s - 156))
            require(z.denominator == 1 and v2(z.numerator) == s, 'z.denominator == 1 and v2(z.numerator) == s')
        require((z.numerator - K) % A == 0, '(z.numerator-K) % A == 0')
        z, count = (rho, 0)
        while v2(z) in (422, 423) and count < 20:
            s = v2(z)
            z = 3 ** (s - 156) * (z >> s) + K
            count += 1
            require(z != rho, 'z != rho')
        require(v2(z) not in (422, 423), 'v2(z) not in (422, 423)')
        min_rho = rho if min_rho is None else min(min_rho, rho)
        steps_min, steps_max = (min(steps_min, count), max(steps_max, count))
        runs += 1
    summary['packing'].append({'j': j, 'windows': runs, 'qmin_floor_log2': qmin.bit_length() - 1, 'min_rho_floor_log2': min_rho.bit_length() - 1, 'in_slice_steps': [steps_min, steps_max]})
for j, row in enumerate(summary['packing']):
    require(row['windows'] == 2 ** (2 * j + 1), 'row["windows"] == 2**(2*j+1)')
    require(row['in_slice_steps'] == [j + 1, j + 1], 'row["in_slice_steps"] == [j+1, j+1]')
    require(row['qmin_floor_log2'] == (844, 1688, 2531, 3375)[j], 'row["qmin_floor_log2"] == (844, 1688, 2531, 3375)[j]')
    require(row['min_rho_floor_log2'] == (844, 1685, 2525, 3369)[j], 'row["min_rho_floor_log2"] == (844, 1685, 2525, 3369)[j]')
for bits in ('00011', '0' * 21 + '11', '0011011', '00000001111'):
    word = tuple((422 + int(x) for x in bits))
    values, d, raw = closed(word)
    q = values[0].denominator
    require(all((z.denominator == q for z in values)), 'all(z.denominator == q for z in values)')
    require(math.gcd(q, 6) == 1, 'math.gcd(q, 6) == 1')
    for j in range(4):
        for i, z in enumerate(values):
            w = tuple((word[(i + k) % len(word)] for k in range(-j, j + 1)))
            rho, modulus = context(w, j)
            require(local_fraction(z, rho, modulus), 'local_fraction(z, rho, modulus)')
    qmin = 2 ** 423 * 3 ** 266
    below = sum((z < qmin for z in values))
    complexity = len(set(word))
    require(below <= q * complexity, 'below <= q*complexity')
    require(below > complexity, 'below > complexity')
    summary['rational_controls'].append({'word': bits, 'q_bits': q.bit_length(), 'raw_gcd': math.gcd(d, raw), 'q1_count': below, 'q1_bound': complexity, 'actual_q_bound_passes': True})
for j in range(4):
    signs, min_c, max_c = (set(), None, None)
    zero_carries, negative, positive = (0, 0, 0)
    for ww in itertools.product((422, 423), repeat=2 * j + 2):
        rho, modulus = context(ww[:-1], j)
        next_rho, next_modulus = context(ww[1:], j)
        old_past, new_future, current = (ww[0], ww[-1], ww[j])
        old_r = old_past - 156
        value = 2 ** new_future * (step(F(rho), current) - next_rho) / next_modulus
        require(value.denominator == 1, 'value.denominator == 1')
        carry = value.numerator
        require(F(3 ** old_r, 2 ** new_future) == F(3 ** (current - 156), 2 ** current) * modulus / next_modulus, 'F(3**old_r, 2**new_future) == F(3**(current-156), 2**current)*modulus/next_modulus')
        signs.add((carry > 0) - (carry < 0))
        negative += carry < 0
        positive += carry > 0
        if carry % (1 << new_future) == 0 and carry >= 0:
            zero_carries += 1
        scaled = F(carry, 2 ** new_future)
        min_c = scaled if min_c is None else min(min_c, scaled)
        max_c = scaled if max_c is None else max(max_c, scaled)
    summary['carry_edges'].append({'j': j, 'negative_edges': negative, 'positive_edges': positive, 'edges_from_integer_zero_carry': zero_carries, 'min_scaled_float': float(min_c), 'max_scaled_float': float(max_c)})
for bits in ('00011', '0' * 21 + '11', '0011011', '01011010'):
    word = tuple((422 + int(x) for x in bits))
    values, d, raw = closed(word)
    m = len(word)
    previous = None
    for j in range(4):
        lifted = [context(tuple((word[(i + k) % m] for k in range(-j, j + 1))), j) for i in range(m)]
        complete_carry, denominator = (0, 1)
        for i in range(m):
            rho, modulus = lifted[i]
            next_rho, next_modulus = lifted[(i + 1) % m]
            ap = 3 ** (word[(i - j) % m] - 156)
            bp = 2 ** word[(i + j + 1) % m]
            carry = bp * (step(F(rho), word[i]) - next_rho) / next_modulus
            require(carry.denominator == 1, 'carry.denominator == 1')
            complete_carry = ap * complete_carry + carry.numerator * denominator
            denominator *= bp
        rho, modulus = lifted[0]
        require(complete_carry * modulus == K * raw - d * rho, 'complete_carry*modulus == K*raw-d*rho')
        require(math.gcd(d, complete_carry) == math.gcd(d, K * raw), 'math.gcd(d, complete_carry) == math.gcd(d, K*raw)')
        require(complete_carry != 0, 'complete_carry != 0')
        if previous is not None:
            old_rho, old_modulus, old_carry = previous
            ratio, rem = divmod(modulus, old_modulus)
            digit, rem2 = divmod(rho - old_rho, old_modulus)
            require(rem == rem2 == 0 and 0 <= digit < ratio, 'rem == rem2 == 0 and 0 <= digit < ratio')
            require(ratio * complete_carry == old_carry - d * digit, 'ratio*complete_carry == old_carry-d*digit')
        previous = (rho, modulus, complete_carry)
    summary['complete_carry_divisors'].append({'word': bits, 'all_four_radii_preserve_full_gcd': True, 'full_gcd': math.gcd(d, K * raw)})
for bits in ('01', '10'):
    left, right = (422 + int(x) for x in bits)
    rho, modulus = context((left,), 0)
    next_rho, next_modulus = context((right,), 0)
    ap, bp = (3 ** (left - 156), 2 ** right)
    cf = bp * (step(F(rho), left) - next_rho) / next_modulus
    require(cf.denominator == 1, 'cf.denominator == 1')
    carry = cf.numerator
    h = -carry * pow(ap, -1, bp) % bp + bp
    next_h, remainder = divmod(ap * h + carry, bp)
    require(remainder == 0 and next_h > 0, 'remainder == 0 and next_h > 0')
    z, next_z = (rho + modulus * h, next_rho + next_modulus * next_h)
    require(v2(z) == left and v2(next_z) == right and (step(F(z), left) == next_z), 'v2(z) == left and v2(next_z) == right and step(F(z), left) == next_z')
    require((next_h > h) == (bits == '10'), '(next_h > h) == (bits == "10")')
    summary['ordinary_carry_edges'].append({'word': bits, 'h': str(h), 'next_h': str(next_h), 'increases': next_h > h})
require(2 ** 229 < K < 2 ** 230, '2**229 < K < 2**230')
require(F(A, B) > F(3, 4), 'F(A, B) > F(3, 4)')
require(A + K < B and 3 * A > 2 * B, 'A+K < B and 3*A > 2*B')
require(K * 521 * 267 ** 14 * F(B, A) < 2 ** 353, 'K*521*267**14 * F(B, A) < 2**353')
require(3 ** 1330 > 2 ** 2108, '3**1330 > 2**2108')
require((3 * A + K) ** 200 < (2 * B) ** 200 * 2 ** 37, '(3*A + K)**200 < (2*B)**200 * 2**37')
summary['constants'] = {'qualified_ymin_upper': '353+15*log2(m)', 'down_step_bound': '2/5', 'up_step_bound': '37/200', 'range_per_step_bound': '74/585', 'j3_ymin_lower': 3375}
gamma = F(74, 585)
require(5906 - gamma * (8192 + 3) > 353 + 15 * 301, '5906-gamma*(8192+3) > 353+15*301')
epsilon = F(4218, 10 * 3334) - gamma
require(epsilon > 0, 'epsilon > 0')
require(epsilon * 2 ** 32 > 353 + 15 * 33 + F(4218, 10), 'epsilon*2**32 > 353+15*33+F(4218, 10)')
summary['constants']['packing_length_floor'] = 'm>2^301 (qualified)'
summary['constants']['excluded_uniform_complexity_slope'] = 3334
summary['constants']['excluded_run_pairs'] = 1667
summary['constants']['complexity_slope_epsilon'] = str(epsilon)

def odd_context(multiplier, offset, exponents, j):
    future, past = (exponents[j:], exponents[:j])
    rr, mm = (1, 2)
    for exponent in reversed(future):
        mm *= 2 ** exponent
        rr = (2 ** exponent * rr - offset) * pow(multiplier, -1, mm) % mm
    r2, m2 = (rr, mm)
    rr, mm = (0, 1)
    for exponent in past:
        mm *= multiplier
        rr = (multiplier * rr + offset) * pow(2, -exponent, mm) % mm
    r3, m3 = (rr, mm)
    rho = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3)
    return (rho, m2 * m3)
controls = [('unit', 3, 1, (1,), (2,), 1), ('q5', 3, 1, (19, 31, 49), (1, 1, 3), 5), ('q13', 3, 1, (211, 323, 491, 743, 1121), (1, 1, 1, 1, 4), 13), ('q47', 3, 1, (65, 121, 205, 331), (1, 1, 1, 4), 47), ('offset5', 3, 5, (23, 37, 29), (1, 2, 2), 1), ('offset59', 3, 59, (217, 355, 281, 451, 353, 559), (1, 2, 1, 2, 1, 3), 1), ('negative_offset', 3, -1, (5, 7), (1, 2), 1), ('multiplier5', 5, 1, (13, 33, 83), (1, 1, 5), 1)]
summary['changed_map_controls'] = []
for label, multiplier, offset, numerators, exponents, q in controls:
    zs = tuple((F(n, q) for n in numerators))
    require(all((z.denominator == q for z in zs)), 'all(z.denominator == q for z in zs)')
    if multiplier == 3 and offset == 1:
        expected_g = {'unit': 2, 'q5': 6, 'q13': 14, 'q47': 14}[label]
        require(math.gcd(*(n + q for n in numerators)) == expected_g, 'math.gcd(*(n+q for n in numerators)) == expected_g')
    for i, z in enumerate(zs):
        require((multiplier * z + offset) / 2 ** exponents[i] == zs[(i + 1) % len(zs)], '(multiplier*z+offset)/2**exponents[i] == zs[(i+1) % len(zs)]')
    for j in range(4):
        seen = {}
        for i, z in enumerate(zs):
            w = tuple((exponents[(i + k) % len(zs)] for k in range(-j, j + 1)))
            rho, modulus = odd_context(multiplier, offset, w, j)
            require(local_fraction(z, rho, modulus), 'local_fraction(z, rho, modulus)')
            seen.setdefault(w, []).append((z, modulus))
        for rows in seen.values():
            require(sum((z < modulus for z, modulus in rows)) <= q, 'sum(z < modulus for z, modulus in rows) <= q')
    summary['changed_map_controls'].append(label)
prefix = (169, 32, 48, 72, 108, 162, 243)
for u, nxt, exponent in zip(prefix, prefix[1:], (4, 1, 1, 1, 1, 1)):
    require(3 * (14 * u - 5) + 5 == 2 ** exponent * (14 * nxt - 5), '3*(14*u-5)+5 == 2**exponent*(14*nxt-5)')
require(prefix[-1] != prefix[0] and v2(3 * (14 * prefix[-1] - 5) + 5) % 3 != 1, 'prefix[-1] != prefix[0] and v2(3*(14*prefix[-1]-5)+5) % 3 != 1')
summary['nonclosed_prefix_preserved'] = True
raise SystemExit(CHECKER.finish())
