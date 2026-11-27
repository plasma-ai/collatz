"""Literal signed auxiliary certificates and symbolic coefficient rules.

No lattice package or discovery search is used by this checker.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import json
from .exact import check

def path(a, n, m=3, c=1):
    states, word = ([a], [])
    for _ in range(n):
        bit = a % 2
        word.append(bit)
        a = (m * a + c) // 2 if bit else a // 2
        states.append(a)
    return (states, tuple(word))

def numerator(w, m=3):
    out = 0
    for i, bit in enumerate(w):
        if bit:
            out = m * out + 2 ** i
    return out

def nearest(value):
    return (value + Fraction(1, 2)).numerator // (value + Fraction(1, 2)).denominator

def symbolic_run(a, n, k, m=3, forcing=1):
    states, w = path(a, n, m, forcing)
    check(sum(w) == k, 'sum(w) == k')
    delta = states[-1] - a
    d = 2 ** n - m ** k
    top = 2 ** (n - k) * (m ** k - 2 ** k) // (m - 2)
    b = top // abs(d) + 1
    r = top // 2 ** n
    j = r.bit_length()
    modulus = 2 ** (n + j)
    raw = [forcing * numerator(w[i:] + w[:i], m) for i in range(n)]
    check(raw[0] == d * a + 2 ** n * delta, 'raw[0] == d * a + 2 ** n * delta')
    xmax = Fraction(max(map(abs, raw)), abs(d))
    odd = w.index(1)
    local = [0] * n
    local[odd] -= forcing * m
    local[(odd + 1) % n] += forcing * 2
    check(sum((c * x for c, x in zip(local, raw))) == d, 'sum((c * x for c, x in zip(local, raw))) == d')
    v = (abs(delta) & -abs(delta)).bit_length() - 1 if delta else j
    check(0 <= v <= j, '0 <= v <= j')
    scale = 2 ** (j - v)
    direct = [-scale * a * x for x in local]
    direct[0] += scale
    direct_value = sum((c * x for c, x in zip(direct, raw)))
    check(direct_value == scale * 2 ** n * delta, 'direct_value == scale * 2 ** n * delta')
    check(direct_value % modulus == 0, 'direct_value % modulus == 0')
    direct_norm = sum(map(abs, direct))
    wrap = 2 ** v
    if delta:
        residue = -d * pow(delta // wrap, -1, scale) % scale
    else:
        residue = 0
    t = residue + scale * nearest((Fraction(wrap * 2 ** n, a) - residue) / scale)
    beta = wrap * 2 ** n - a * t
    cs = [beta * x for x in local]
    cs[0] += t
    value = sum((c * x for c, x in zip(cs, raw)))
    check(value == 2 ** n * (d * wrap + delta * t) and value % modulus == 0, 'value == 2 ** n * (d * wrap + delta * t) and value % modulus == 0')
    norm = sum(map(abs, cs))
    bound = norm * xmax
    weighted = sum((abs(c) * abs(Fraction(x, d)) for c, x in zip(cs, raw)))
    if delta:
        check(all((0 < x < b for x in states)), 'all((0 < x < b for x in states))')
        check(gcd(abs(d), delta) == 1, 'gcd(abs(d), delta) == 1')
        check(direct_norm <= scale * (1 + 5 * a), 'direct_norm <= scale * (1 + 5 * a)')
        check((b - 1) * (5 * b - 4) == 133885328766336 < 2 ** (n + 1), '(b - 1) * (5 * b - 4) == 133885328766336 < 2 ** (n + 1)')
        check(v >= 1, 'v >= 1')
        check(direct_value != 0 and direct_norm * (b - 1) < modulus, 'direct_value != 0 and direct_norm * (b - 1) < modulus')
        check(value != 0 and norm * (b - 1) < modulus and (bound < modulus), 'value != 0 and norm * (b - 1) < modulus and (bound < modulus)')
    else:
        check(direct_value == 0, 'direct_value == 0')
        check(value == modulus * d and bound >= modulus and (weighted >= modulus), 'value == modulus * d and bound >= modulus and (weighted >= modulus)')
    record = {'a': a, 'N': n, 'K': k, 'multiplier': m, 'forcing': forcing, 'D': d, 'B': b, 'J': j, 'delta': delta, 'word': ''.join(map(str, w)), 'v': v, 'M': modulus, 'X': str(xmax), 'odd_row': odd, 'direct': {'scale': scale, 'coefficients': direct, 'rho_dot_over_M': direct_value // modulus, 'l1': direct_norm, 'global_bound_ratio': str(Fraction(direct_norm * (b - 1), modulus))}, 'wrapped': {'wrap': wrap, 't': t, 'beta': beta, 'coefficients': cs, 'rho_dot_over_M': value // modulus, 'l1': norm, 'global_bound_ratio': str(Fraction(norm * (b - 1), modulus)), 'word_bound_ratio': str(bound / modulus), 'weighted_bound_ratio': str(weighted / modulus)}}
    return record

def egcd(a, b):
    old_r, r = (a, b)
    old_s, s = (1, 0)
    old_t, t = (0, 1)
    while r:
        quotient = old_r // r
        old_r, r = (r, old_r - quotient * r)
        old_s, s = (s, old_s - quotient * s)
        old_t, t = (t, old_t - quotient * t)
    if old_r < 0:
        old_r, old_s, old_t = (-old_r, -old_s, -old_t)
    check(old_s * a + old_t * b == old_r, 'old_s * a + old_t * b == old_r')
    return (old_r, old_s, old_t)

def bezout(nums):
    g, coeffs = (0, [0] * len(nums))
    for i, value in enumerate(nums):
        g, alpha, beta = egcd(g, value)
        coeffs = [alpha * x for x in coeffs]
        coeffs[i] += beta
        if g == 1:
            break
    check(g == 1 and sum((c * x for c, x in zip(coeffs, nums))) == 1, 'g == 1 and sum((c * x for c, x in zip(coeffs, nums))) == 1')
    return coeffs

def limit_run(a, n, k, multiplier=3, forcing=1):
    _, word = path(a, n, multiplier, forcing)
    d = 2 ** n - multiplier ** k
    raw = [forcing * numerator(word[i:] + word[:i], multiplier) for i in range(n)]
    g = gcd(abs(d), abs(raw[0]))
    q, sign = (abs(d) // g, 1 if d > 0 else -1)
    nums = [sign * x // g for x in raw]
    check(all((sign * x == g * y for x, y in zip(raw, nums))), 'all((sign * x == g * y for x, y in zip(raw, nums)))')
    check(gcd(*nums) == 1, 'gcd(*nums) == 1')
    for i, bit in enumerate(word):
        check(2 * nums[(i + 1) % n] - multiplier ** bit * nums[i] == forcing * q * bit, '2 * nums[(i + 1) % n] - multiplier ** bit * nums[i] == forcing * q * bit')
    bc = bezout(nums)
    size = sum(map(abs, bc))
    maximum = max(map(abs, nums))
    chosen = next((i for i, x in enumerate(nums) if abs(x) == maximum))
    baseline = n + ((multiplier ** k - 2 ** k) // ((multiplier - 2) * 2 ** k)).bit_length()
    if q > 1:
        threshold = maximum ** 2 * size // (q - 1)
        exponent = max(baseline, threshold.bit_length())
        check(2 ** exponent * (q - 1) > maximum ** 2 * size, '2 ** exponent * (q - 1) > maximum ** 2 * size')
    else:
        threshold = None
        exponent = baseline
    modulus = 2 ** exponent
    quotient, remainder = divmod(modulus, maximum)
    coeffs = [remainder * x for x in bc]
    coeffs[chosen] += quotient * (1 if nums[chosen] > 0 else -1)
    value = sum((c * x for c, x in zip(coeffs, nums)))
    raw_value = sum((c * x for c, x in zip(coeffs, raw)))
    norm = sum(map(abs, coeffs))
    check(value == modulus and raw_value == sign * g * modulus, 'value == modulus and raw_value == sign * g * modulus')
    check((norm * maximum < modulus * q) == (q > 1), '(norm * maximum < modulus * q) == (q > 1)')
    check(norm * maximum <= modulus + maximum ** 2 * size, 'norm * maximum <= modulus + maximum ** 2 * size')
    record = {'a': a, 'cell': [n, k, multiplier, forcing], 'reduced_denominator': q, 'max_reduced_numerator': maximum, 'bezout_coefficients': bc, 'bezout_l1': size, 'baseline_exponent': baseline, 'used_exponent': exponent, 'threshold_floor': threshold, 'coefficients': coeffs, 'rho_dot_over_M': raw_value // modulus, 'word_height_short': q > 1}
    return record


def sparse_rho(w):
    positions = [i for i, bit in enumerate(w) if bit]
    return sum(3**(len(positions)-1-j)*2**p for j, p in enumerate(positions))


def finite_certificates():
    wiki = Path(__file__).resolve().parents[5]
    asset = wiki/'theory/g0_cycles/L1113_auxiliary_height_criterion/evidence/assets/auxiliary_separators.json'
    records = json.loads(asset.read_text())
    check(len(records) == 106, '106 retained coefficient vectors')
    totals = []
    for n, k, number in ((8,5,7), (13,8,99)):
        expected = set()
        for odd in combinations(range(n), k):
            word = tuple(int(i in odd) for i in range(n))
            expected.add(min(word[i:]+word[:i] for i in range(n)))
        found, norms = set(), []
        for record in records:
            w = tuple(map(int, record['word']))
            if len(w) != n:
                continue
            check(sum(w) == k and all(bit in (0,1) for bit in w), 'certificate word domain')
            key = min(w[i:]+w[:i] for i in range(n))
            check(key not in found, 'unique necklace certificate')
            found.add(key)
            d = 2**n-3**k
            b = 2**(n-k)*(3**k-2**k)//d+1
            modulus = 2**(n+((3**k)//2**k-1).bit_length())
            nums = [sparse_rho(w[i:]+w[:i]) for i in range(n)]
            cs = record['coefficients']
            check(len(cs) == n and all(type(x) is int for x in cs), 'integer coefficient vector')
            dot = sum(c*x for c, x in zip(cs, nums))
            check(dot != 0 and dot % modulus == 0, 'nonzero exact modular relation')
            norm = sum(map(abs, cs))
            check(norm*(b-1) < modulus, 'strict global height budget')
            norms.append(norm)
        check(found == expected and len(found) == number, 'complete necklace coverage')
        totals.append({'N': n, 'K': k, 'necklaces': number, 'norm_range': [min(norms), max(norms)]})
    return totals


def auxiliary():
    starts = [75870,76664,76746,77112,77193,77621,80595]
    controls = [(1,2,1,3,1), (5,3,2,3,-1), (17,11,7,3,-1),
                (13,7,3,5,1), (17,7,3,5,1), (-17,11,7,3,1)]
    symbolic = [symbolic_run(a,46,29) for a in starts]
    symbolic += [symbolic_run(*args) for args in controls]
    limits = [limit_run(a,46,29) for a in starts]
    limits += [limit_run(*args) for args in controls]
    return {'finite_certificates': finite_certificates(),
            'symbolic_cases': len(symbolic), 'limit_cases': len(limits),
            'direct_nonzero_quotients': [x['direct']['rho_dot_over_M'] for x in symbolic[:7]],
            'wrapped_nonzero_quotients': [x['wrapped']['rho_dot_over_M'] for x in symbolic[:7]],
            'limit_modulus_exponents': [x['used_exponent'] for x in limits[:7]],
            'controls_preserved': len(controls)}
