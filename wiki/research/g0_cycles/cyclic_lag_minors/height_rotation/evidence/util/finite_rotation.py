"""Complete finite remainder of the conditional three-component theorem."""
import itertools
from paths import require
import json
import math
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT
HERE = OUTPUT
HERE.mkdir(exist_ok=True)

def source(word, mu=3, c=1):
    k, a = (len(word), sum(word))
    d = 2 ** a - mu ** k
    s, b = (0, 0)
    for e in word:
        s = mu * s + 2 ** b
        b += e
    n, bits = ([], [])
    x = c * s
    for e in word:
        n.append(x)
        bits.append(1)
        y = mu * x + c * d
        for r in range(1, e):
            if not y % 2 ** r == 0:
                raise AssertionError('Failed exact obligation: y % 2 ** r == 0')
            n.append(y >> r)
            bits.append(0)
        if not y % 2 ** e == 0:
            raise AssertionError('Failed exact obligation: y % 2 ** e == 0')
        x = y >> e
    if not x == c * s:
        raise AssertionError('Failed exact obligation: x == c * s')
    if not all((y % 2 == bit for y, bit in zip(n, bits))):
        raise AssertionError('Failed exact obligation: all((y % 2 == bit for y, bit in zip(n, bits)))')
    if d < 0:
        d, n = (-d, [-y for y in n])
    return (n, bits, d)

def core(n, primes=(2, 3)):
    n = abs(n)
    if not n:
        raise AssertionError('Failed exact obligation: n')
    val = []
    for p in primes:
        v = 0
        if p == 2:
            v = (n & -n).bit_length() - 1
            n >>= v
        else:
            powers = [p]
            while n % powers[-1] ** 2 == 0:
                powers.append(powers[-1] ** 2)
            for j in reversed(range(len(powers))):
                if n % powers[j] == 0:
                    n //= powers[j]
                    v += 1 << j
        val.append(v)
    return (n, val)

def word_of_profile(a, k, defect):
    B = [a * t // k - int(a * t % k in defect) for t in range(k)] + [a]
    return [v - u for u, v in zip(B, B[1:])]

def gamma(a, k, d):
    if d == 1:
        return 0
    v = pow(a, -1, k)
    u = (1 - a * v) // k
    return pow(2, u, d) * pow(3, v, d) % d

def power_threshold(bound):
    h = max(0, bound.numerator.bit_length() - bound.denominator.bit_length())
    while F(2) ** h <= bound:
        h += 1
    if not (F(2) ** h > bound and (h == 0 or F(2) ** (h - 1) <= bound)):
        raise AssertionError('Failed exact obligation: F(2) ** h > bound and (h == 0 or F(2) ** (h - 1) <= bound)')
    return h

def gf_records(cutoff):
    best_a, best_power, power = (0, 0, 1)
    rows = []
    for k in range(1, cutoff):
        power *= 3
        a = power.bit_length()
        if not rows or best_power << a - best_a < power:
            rows.append((a, k))
            best_a, best_power = (a, power)
    return rows

def finite_polynomials(a, k):
    d = 2 ** a - 3 ** k
    if not (d > 1 and math.gcd(a, k) == 1):
        raise AssertionError('Failed exact obligation: d > 1 and math.gcd(a, k) == 1')
    g, s = (gamma(a, k, d), a - k)
    powers = [pow(g, i, d) for i in range(k + 1)]
    rows = []
    for beta in [1, 2, 3]:
        left = {}
        for exps in itertools.combinations(range(1, k + 1), beta):
            value = sum(((-1) ** j * powers[e] for j, e in enumerate(exps))) % d
            left.setdefault(value, []).append(exps)
        witnesses = []
        invalid_zeros, first_invalid = (0, None)
        for exps in itertools.combinations(range(1, k + 1), beta):
            value = sum(((-1) ** j * powers[e] for j, e in enumerate(exps))) % d
            target = (1 - (-1) ** beta * value) % d
            for half in left.get(target, []):
                if half[-1] >= exps[0]:
                    continue
                full = half + exps
                if not (1 + sum(((-1) ** (j + 1) * powers[e] for j, e in enumerate(full)))) % d == 0:
                    raise AssertionError('Failed exact obligation: (1 + sum(((-1) ** (j + 1) * powers[e] for j, e in enumerate(full)))) % d == 0')
                top = full[-1]
                boundary = [top] + list(reversed(full[:-1])) + [0]
                I = set()
                for j in range(0, len(boundary) - 1, 2):
                    lo = top - boundary[j + 1]
                    hi = top - boundary[j + 2] - 1
                    I.update(range(lo, hi + 1))
                w = word_of_profile(a, k, I)
                valid = min(w) >= 1
                if not valid == all((j - s in I for j in I if j >= s)):
                    raise AssertionError('Failed exact obligation: valid == all((j - s in I for j in I if j >= s))')
                if valid:
                    witnesses.append(full)
                else:
                    invalid_zeros += 1
                    if first_invalid is None:
                        first_invalid = {'exponents': full, 'I': sorted(I), 'word': w}
        if not not witnesses:
            raise AssertionError((a, k, beta, witnesses))
        rows.append({'beta': beta, 'covered_polynomials': math.comb(k, 2 * beta) if k >= 2 * beta else 0, 'half_tuples': math.comb(k, beta) if k >= beta else 0, 'positive_word_zero_residues': 0, 'nonpositive_word_zero_residues': invalid_zeros, 'first_nonpositive_zero': first_invalid})
    return {'A': a, 'K': k, 'D': str(d), 'gamma': str(g), 's': s, 'coverage': rows}

def rotation_test(a, k, I):
    s = a - k
    if not (math.gcd(a, k) == 1 and 1 < F(a, k) < 2):
        raise AssertionError('Failed exact obligation: math.gcd(a, k) == 1 and 1 < F(a, k) < 2')
    if not I <= set(range(1, k)):
        raise AssertionError('Failed exact obligation: I <= set(range(1, k))')
    if not all((j - s in I for j in I if j >= s)):
        raise AssertionError('Failed exact obligation: all((j - s in I for j in I if j >= s))')
    word = word_of_profile(a, k, I)
    n, bits, d = source(word)
    if not (n[0] == min(n) and len(set(n)) == a):
        raise AssertionError('Failed exact obligation: n[0] == min(n) and len(set(n)) == a')
    J = set(range(k)) - I | {(k + r) % a for r in I}
    code = [int(-k * i % a in J) for i in range(a)]
    if not bits == code:
        raise AssertionError('Failed exact obligation: bits == code')
    beta = sum((r - 1 not in I for r in I))
    boundary = [r for r in range(a) if (r in J) != ((r - 1) % a in J)]
    if not len(boundary) <= 4 * beta + 2:
        raise AssertionError('Failed exact obligation: len(boundary) <= 4 * beta + 2')
    H = F(k * 2 ** a, 3 * d)
    L = power_threshold(7 * H)
    seen = {}
    first = None
    for i in range(a):
        w = tuple((bits[(i + j) % a] for j in range(L)))
        if w in seen and first is None:
            first = (seen[w], i)
        seen.setdefault(w, i)
    if not len(seen) <= len(boundary) * L:
        raise AssertionError('Failed exact obligation: len(seen) <= len(boundary) * L')
    q = d // math.gcd(n[0], d)
    Lclear = power_threshold(7 * q * H)
    if not a <= len(boundary) * Lclear:
        raise AssertionError('Failed exact obligation: a <= len(boundary) * Lclear')
    result = {'A': a, 'K': k, 'components': beta, 'boundary_count': len(boundary), 'L': L, 'distinct_windows': len(seen), 'uniform_bound': (4 * beta + 2) * L, 'actual_boundary_bound': len(boundary) * L, 'period': a, 'uniform_exclusion': a > (4 * beta + 2) * L, 'cleared_L': Lclear, 'cleared_exclusion_fails': True}
    if first:
        i, j = first
        difference = F(n[j] - n[i], d)
        if not (difference != 0 and (n[j] - n[i]) % 2 ** L == 0):
            raise AssertionError('Failed exact obligation: difference != 0 and (n[j] - n[i]) % 2 ** L == 0')
        result['repeated_pair'] = [i, j]
        result['difference'] = str(difference)
        result['v2_difference'] = core(difference.numerator)[1][0]
    return result

def local_coding_checks():
    checked, positive = (0, 0)
    for k in range(3, 13):
        a = (3 ** k).bit_length()
        if math.gcd(a, k) != 1 or not 3 * k < 2 * a < 4 * k:
            continue
        s, d = (a - k, 2 ** a - 3 ** k)
        g = gamma(a, k, d)
        for mask in range(1 << k - 1):
            I = {r for r in range(1, k) if mask & 1 << r - 1}
            w = word_of_profile(a, k, I)
            valid = min(w) >= 1
            if not valid == all((r - s in I for r in I if r >= s)):
                raise AssertionError('Failed exact obligation: valid == all((r - s in I for r in I if r >= s))')
            checked += 1
            if not valid:
                continue
            positive += 1
            J = set(range(k)) - I | {(k + r) % a for r in I}
            bits = []
            for e in w:
                bits.extend([1] + [0] * (e - 1))
            if not bits == [int(-k * i % a in J) for i in range(a)]:
                raise AssertionError('Failed exact obligation: bits == [int(-k * i % a in J) for i in range(a)]')
            beta = sum((r - 1 not in I for r in I))
            boundary = sum(((r in J) != ((r - 1) % a in J) for r in range(a)))
            if not boundary <= 4 * beta + 2:
                raise AssertionError('Failed exact obligation: boundary <= 4 * beta + 2')
            for L in (1, 2, 3, 5):
                count = len({tuple((bits[(i + j) % a] for j in range(L))) for i in range(a)})
                if not count <= boundary * L:
                    raise AssertionError('Failed exact obligation: count <= boundary * L')
            S, B = (0, 0)
            for e in w:
                S, B = (3 * S + 2 ** B, B + e)
            Fval, B = (0, 0)
            for t, e in enumerate(w):
                Fval += pow(g, k * B - a * t, d)
                B += e
            if not S % d == pow(3, k - 1, d) * Fval % d:
                raise AssertionError('Failed exact obligation: S % d == pow(3, k - 1, d) * Fval % d')
            C = 2 * (g - 1) * pow(g, -1, d) % d
            boundary_value = (1 - sum((pow(g, -r, d) - pow(g, -r - 1, d) for r in I))) % d
            if not C * Fval % d == boundary_value:
                raise AssertionError('Failed exact obligation: C * Fval % d == boundary_value')
    return {'profiles_checked': checked, 'positive_profiles': positive, 'validity_rotation_factor_and_modular_identities': True}

def main():
    records = gf_records(2 ** 18)
    residual, repeated = ([], [])
    for a, k in records:
        if not math.gcd(a, k) == 1:
            raise AssertionError('Failed exact obligation: math.gcd(a, k) == 1')
        if k == 1:
            if not a == 2:
                raise AssertionError('Failed exact obligation: a == 2')
            continue
        H = F(k * 2 ** a, 3 * (2 ** a - 3 ** k))
        L = power_threshold(7 * H)
        if k >= 17 and a > 14 * L:
            repeated.append({'A': a, 'K': k, 'L': L, '14L': 14 * L})
        else:
            residual.append(finite_polynomials(a, k))
    if not 20 * 2 ** 27 < 21 * 3 ** 17:
        raise AssertionError('Failed exact obligation: 20 * 2 ** 27 < 21 * 3 ** 17')
    if not F(63, 5) + F(1, 33) < 14:
        raise AssertionError('Failed exact obligation: F(63, 5) + F(1, 33) < 14')
    if not 7 * 2 ** 18433 < 3 * 2 ** 18435:
        raise AssertionError('Failed exact obligation: 7 * 2 ** 18433 < 3 * 2 ** 18435')
    if not 14 * (18441 + 6 * 18) < 3 * 2 ** 17:
        raise AssertionError('Failed exact obligation: 14 * (18441 + 6 * 18) < 3 * 2 ** 17')
    descents = []
    for start in range(3, 33, 2):
        value, steps = (start, 0)
        while value >= start:
            value = 3 * value + 1
            value //= value & -value
            steps += 1
            if not steps <= 100:
                raise AssertionError('Failed exact obligation: steps <= 100')
        descents.append([start, steps, value])
    require(len(records)==37 and records[-1]==(301994,190537), 'complete record scope')
    require(len(repeated)==30, 'thirty finite repetition cases')
    require([(r['A'],r['K']) for r in residual]==[(5,3),(8,5),(27,17),(46,29),(65,41),(149,94)], 'complete modular remainder')
    exact_profiles = [(485, 306, set(range(8, 24)) | set(range(28, 52)) | set(range(72, 179))), (485, 306, set(range(2, 6)) | set(range(7, 13)) | set(range(18, 179)))]
    for a, k in [(27, 17), (46, 29), (65, 41)]:
        exact_profiles.append((a, k, {1} | set(range(3, a - k))))
    exact_profiles.append((65, 41, {1, 25}))
    checks = [rotation_test(a, k, I) for a, k, I in exact_profiles]
    report = {'GF_records_K_below_262144': records, 'finite_modular_cases': residual, 'finite_repetition_cases': repeated, 'rotation_and_clearing_tests': checks, 'small_ordinary_descents': descents, 'local_coding_checks': local_coding_checks(), 'large_range_constants_pass': True, 'height_standing': 'Conditional only on the displayed global L2921 minimum bound; no independent promotion.'}
    (HERE / 'finite_rotation.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
if __name__ == '__main__':
    main()
