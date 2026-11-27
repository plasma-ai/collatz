"""Ordered single defect intervals: exact finite part and first repairs."""
import json
import math
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source
HERE = OUTPUT

def word_of_profile(a, k, defect):
    B = [a * t // k - int(a * t % k in defect) for t in range(k)] + [a]
    return [v - u for u, v in zip(B, B[1:])]

def gamma(a, k, d):
    if d == 1:
        return 0
    v = pow(a, -1, k)
    u = (1 - a * v) // k
    return pow(2, u, d) * pow(3, v, d) % d

def resultant(k, coeff):
    import sympy as sp
    x = sp.Symbol('x')
    poly = sum((c * x ** i for i, c in coeff.items()))
    return abs(int(sp.resultant(x ** k - 2, poly, x)))

def scan():
    power = 1
    records = []
    best_b = 0
    best_power = 0
    exceptional = []
    for k in range(1, 65536):
        power *= 3
        a = power.bit_length()
        if records and (not best_power << a - best_b < power):
            continue
        best_b, best_power = (a, power)
        d = (1 << a) - power
        require(math.gcd(a, k) == 1, 'math.gcd(a, k) == 1')
        base = word_of_profile(a, k, set())
        n, bits, dd = source(base)
        require(dd == d and math.gcd(n[0], d) == 1, 'dd == d and math.gcd(n[0], d) == 1')
        row = {'A': a, 'K': k, 'baseline_gcd': 1}
        if k > 5:
            require(5 * a < 8 * k, '5 * a < 8 * k')
            require(5 ** k * d * d > 28 ** k, '5 ** k * d * d > 28 ** k')
            row['uniform_interval_norm_bound_below_D'] = True
        elif k > 1:
            s = a - k
            for lo in range(1, s):
                for hi in range(lo, s):
                    defect = set(range(lo, hi + 1))
                    w = word_of_profile(a, k, defect)
                    require(min(w) > 0, 'min(w) > 0')
                    n, bb, dd = source(w)
                    g = gamma(a, k, d)
                    u = hi + 1
                    v = hi + 1 - lo
                    val = (1 - pow(g, v, d) + pow(g, u, d)) % d
                    N = resultant(k, {0: 1, v: -1, u: 1})
                    require(val != 0 and n[0] % d != 0 and (N % d != 0), 'val != 0 and n[0] % d != 0 and (N % d != 0)')
                    exceptional.append({'A': a, 'K': k, 'interval': [lo, hi], 'word': w, 'P_exponents': [v, u], 'norm': N, 'D': d, 'modular_nonzero': True})
            row['finite_interval_cases'] = len([r for r in exceptional if r['K'] == k])
        records.append(row)
        print('record', row, flush=True)
    require(45 ** 3 > 4 * 28 ** 3, '45 ** 3 > 4 * 28 ** 3')
    for r in range(16, 100):
        require(2 ** (r + 1) > 110598 + 34 * (r + 1), '2 ** (r + 1) > 110598 + 34 * (r + 1)')
    return (records, exceptional)

def profile_test():
    total = 0
    for k in range(3, 24):
        a = (3 ** k).bit_length()
        if math.gcd(a, k) != 1:
            continue
        for lo in range(1, k):
            for hi in range(lo, k):
                word = word_of_profile(a, k, set(range(lo, hi + 1)))
                require((min(word) > 0) == (hi < a - k), '(min(word) > 0) == (hi < a - k)')
                total += 1
    return total

def two_intervals():
    out = []
    for a, k in [(8, 5), (27, 17), (46, 29), (65, 41)]:
        s = a - k
        candidates = []
        for a1 in range(1, s):
            for b1 in range(a1, s):
                for a2 in range(b1 + 2, s):
                    for b2 in range(a2, s):
                        shift = b2 + 1
                        coeff = {shift: 1, shift - a1: -1, shift - b1 - 1: 1, shift - a2: -1, 0: 1}
                        energy = sum((c * c * 2 ** (2 * j / k) for j, c in coeff.items()))
                        candidates.append((energy, a1, b1, a2, b2, coeff))
        if not candidates:
            continue
        for which, item in [('least_energy', min(candidates)), ('greatest_energy', max(candidates))]:
            energy, a1, b1, a2, b2, coeff = item
            defect = set(range(a1, b1 + 1)) | set(range(a2, b2 + 1))
            w = word_of_profile(a, k, defect)
            require(min(w) > 0, 'min(w) > 0')
            n, bits, d = source(w)
            N = resultant(k, coeff)
            require(N > 0, 'N > 0')
            g = gamma(a, k, d)
            val = sum((c * pow(g, j, d) for j, c in coeff.items())) % d
            require((val == 0) == (n[0] % d == 0), '(val == 0) == (n[0] % d == 0)')
            out.append({'A': a, 'K': k, 'selection': which, 'intervals': [[a1, b1], [a2, b2]], 'word': w, 'P_coeff': coeff, 'energy_display': energy, 'norm': N, 'D': d, 'norm_below_D': N < d, 'gcd': math.gcd(n[0], d)})
            print('two intervals', out[-1], flush=True)
    return out

def main():
    records, small = scan()
    tests = profile_test()
    two = two_intervals()
    (HERE / 'defect_intervals.json').write_text(json.dumps({'records_K_below_65536': records, 'small_exceptions': small, 'interval_validity_checks': tests, 'two_interval_first_tests': two}, indent=2))
if __name__ == '__main__':
    main()
