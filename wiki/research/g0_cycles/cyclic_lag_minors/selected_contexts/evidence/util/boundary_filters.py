"""Charged two-three unit filters and a many-boundary first test."""
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from flint import fmpz_poly
from pairs import source, core
from balanced_sums import repair
from defect_intervals import word_of_profile, gamma
HERE = OUTPUT

def multiply(a, b, k):
    out = [0] * k
    for i, c in enumerate(a):
        if not c:
            continue
        for j, d in enumerate(b):
            if d:
                q, r = divmod(i + j, k)
                out[r] += c * d * 2 ** q
    return out

def poly_of_defect(k, defect):
    shift = max(defect) + 1
    out = [0] * k
    out[shift] = 1
    for r in defect:
        out[shift - r] -= 1
        out[shift - r - 1] += 1
    return out

def energy_upper(coeff, k):
    from sympy import integer_nthroot
    root, exact = integer_nthroot(1 << 48 * k + 1, k)
    R = F(int(root) + 1, 1 << 48)
    require(R ** k > 2, 'R ** k > 2')
    z = R * R
    E = F(0)
    for c in reversed(coeff):
        E = E * z + c * c
    num = (E.numerator * 10 ** 6 + E.denominator - 1) // E.denominator
    return F(num, 10 ** 6)

def filters(a, k, defect):
    w = word_of_profile(a, k, defect)
    require(min(w) > 0, 'min(w) > 0')
    n, bits, d = source(w)
    require(n[0] == min(n), 'n[0] == min(n)')
    P = poly_of_defect(k, defect)
    mod = fmpz_poly([-2] + [0] * (k - 1) + [1])
    N = abs(int(mod.resultant(fmpz_poly(P))))
    cc, vp = core(N)
    g = gamma(a, k, d)
    val = sum((c * pow(g, j, d) for j, c in enumerate(P))) % d
    require((val == 0) == (n[0] % d == 0), '(val == 0) == (n[0] % d == 0)')
    q = d // math.gcd(d, n[0])
    require(q ** k * N % d == 0, 'q ** k * N % d == 0')
    trials = []
    for u in range(4):
        for v in range(4):
            pp = P
            for _ in range(u):
                pp = multiply(pp, [-1, 1], k)
            for _ in range(v):
                pp = multiply(pp, [1, 1], k)
            index = (3 if k % 2 else 1) ** v
            actual = abs(int(mod.resultant(fmpz_poly(pp))))
            require(actual == N * index, 'actual == N * index')
            E = energy_upper(pp, k)
            bound_pass = E.numerator ** k < (d * index) ** 2 * E.denominator ** k
            trials.append({'u_minus': u, 'v_plus': v, 'full_index': index, 'energy_upper': str(E), 'norm_bound_below_D': bound_pass})
    out = {'A': a, 'K': k, 'word': w, 'defect_residues': sorted(defect), 'boundary_polynomial_coefficients': P, 'raw_norm': str(N), 'core_norm': str(cc), 'norm_valuations': vp, 'D': str(d), 'raw_norm_below_D': N < d, 'core_norm_below_D': cc < d, 'conductor_bits': q.bit_length(), 'unit_minimum': n[0] / d, 'filters': trials}
    if not cc < d:
        out['selected_sum_repair'] = repair(n, d, widths=(1, 2, 3))
        for r in out['selected_sum_repair']:
            value = sum((c * n[i] for i, c in r['coeff']))
            require(value > 0 and q * value % d == 0, 'value > 0 and q * value % d == 0')
            require(core(q * value // d)[0] >= 1, 'core(q * value // d)[0] >= 1')
    print('profile', a, k, 'Nbits', N.bit_length(), 'Dbits', d.bit_length(), 'corestrict', cc < d, 'passingfilters', sum((t['norm_bound_below_D'] for t in trials)), flush=True)
    return out

def main():
    out = []
    inputs = json.loads((EVIDENCE / 'assets/inputs.json').read_text())
    for row in inputs['defect_profiles']:
        require(word_of_profile(row['A'], row['K'], set(row['defect'])) == row['word'], 'retained depth-one profile')
        out.append(filters(row['A'], row['K'], set(row['defect'])))
    (HERE / 'boundary_filters.json').write_text(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
