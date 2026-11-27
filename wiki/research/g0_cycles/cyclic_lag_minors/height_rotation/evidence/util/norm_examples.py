"""Declared exact norm counterexamples; no numerical search is replayed."""
import json
import math
from fractions import Fraction as F
from flint import fmpz_poly
from local_lifts import source, core
from finite_rotation import word_of_profile, gf_records
from algebra import poly_of_defect, monomial_add, norm, snorm
from height_certificates import local_form
from paths import OUTPUT, require

def finite(pos, cases):
    results = []
    for a, k in cases:
        s = a - k
        exponents = [s - pos[-1] + j for j in pos]
        if not exponents[0] > 0:
            raise AssertionError('Failed exact obligation: exponents[0] > 0')
        coeff = {0: 1}
        for e, c in zip(exponents, [-1, 1, -1, 1, -1, 1]):
            coeff[e] = c
        I = set()
        for lo, hi in [(s - exponents[4], s - exponents[3] - 1), (s - exponents[2], s - exponents[1] - 1), (s - exponents[0], s - 1)]:
            if not 1 <= lo <= hi < s:
                raise AssertionError('Failed exact obligation: 1 <= lo <= hi < s')
            I.update(range(lo, hi + 1))
        P = poly_of_defect(k, I)
        if not {i: c for i, c in enumerate(P) if c} == coeff:
            raise AssertionError('Failed exact obligation: {i: c for i, c in enumerate(P) if c} == coeff')
        w = word_of_profile(a, k, I)
        if not min(w) >= 1:
            raise AssertionError('Failed exact obligation: min(w) >= 1')
        n, bits, d = source(w)
        if not n[0] == min(n):
            raise AssertionError('Failed exact obligation: n[0] == min(n)')
        M = fmpz_poly([-2] + [0] * (k - 1) + [1])
        N = abs(int(M.resultant(fmpz_poly(P))))
        cc = core(N)[0]
        row = {'A': a, 'K': k, 'exponents': exponents, 'components': sum((r - 1 not in I for r in I)), 'norm_bits': N.bit_length(), 'D_bits': d.bit_length(), 'core_below_D': cc < d, 'gap_per_K': (math.log2(cc) - math.log2(d)) / k}
        results.append(row)
        print(row, flush=True)
    return results

def positive_component(word):
    A, K = (sum(word), len(word))
    g = math.gcd(A, K)
    a, k = (A // g, K // g)
    n, bits, D = source(word)
    xs = [F(x, D) for x, b in zip(n, bits) if b]
    FF, GG = ({}, {})
    B = 0
    for t, e in enumerate(word):
        monomial_add(FF, k * B - a * t, F(1), k)
        monomial_add(GG, k * B - a * t, xs[t], k)
        B += e
    lhs = {}
    for j, v in GG.items():
        monomial_add(lhs, j + a, v, k)
        monomial_add(lhs, j, -3 * v, k)
    if not lhs == FF:
        raise AssertionError('Failed exact obligation: lhs == FF')
    value = norm(GG, k)
    if not value:
        raise AssertionError('Failed exact obligation: value')
    q = math.lcm(*(x.denominator for x in xs))
    if not snorm(value * q ** k, 3) >= 1:
        raise AssertionError('Failed exact obligation: snorm(value * q ** k, 3) >= 1')
    return {'word': word, 'degree': k, 'norm': str(value), 'two_three_norm': str(snorm(value, 3))}

def main():
    require({(65,41),(485,306),(1539,971),(24727,15601)} <= set(gf_records(15602)), "declared norm totals are gap-free records")
    clusters = finite([0, 20, 44, 48, 64, 72], [(485, 306), (1539, 971), (24727, 15601)])
    if not all((not r['core_below_D'] for r in clusters)):
        raise AssertionError("Failed exact obligation: all((not r['core_below_D'] for r in clusters))")
    simplified = finite([0, 5, 11, 12, 16, 18], [(65, 41), (485, 306), (1539, 971)])
    if not simplified[0]['core_below_D']:
        raise AssertionError("Failed exact obligation: simplified[0]['core_below_D']")
    if not all((not r['core_below_D'] for r in simplified[1:])):
        raise AssertionError("Failed exact obligation: all((not r['core_below_D'] for r in simplified[1:]))")
    I = set(range(8, 24)) | set(range(28, 52)) | set(range(72, 179))
    w = word_of_profile(485, 306, I)
    n, bits, D = source(w)
    gap = F(n[244] - n[160], D)
    cc, vp = core(gap.numerator)
    if not (vp == [167, 9] and F(cc, gap.denominator) < 1):
        raise AssertionError('Failed exact obligation: vp == [167, 9] and F(cc, gap.denominator) < 1')
    H0 = F(306 * 2 ** 485, 3 * D)
    pair = local_form(bits, H0, {'coeff': [[244, 1], [160, -1]], 'vp': vp})
    q = D // math.gcd(n[0], D)
    if not ((q * gap).denominator == 1 and core((q * gap).numerator)[0] >= 1):
        raise AssertionError('Failed exact obligation: (q * gap).denominator == 1 and core((q * gap).numerator)[0] >= 1')
    words = [[1, 3], [1, 1, 3, 1, 1, 2, 1, 1, 3, 1, 1, 4], [1, 1, 1, 1, 4, 1, 1, 1, 1, 3, 1, 1, 1, 1, 4, 1, 1, 1, 1, 5]]
    components = [positive_component(w) for w in words]
    if not [r['norm'] for r in components] == ['3/2', '243/80', '583443/53248']:
        raise AssertionError("Failed exact obligation: [r['norm'] for r in components] == ['3/2', '243/80', '583443/53248']")
    if not [r['two_three_norm'] for r in components] == ['1', '1/5', '2401/13']:
        raise AssertionError("Failed exact obligation: [r['two_three_norm'] for r in components] == ['1', '1/5', '2401/13']")
    (OUTPUT / 'norm_examples.json').write_text(json.dumps({'cluster': clusters, 'simplified': simplified, 'selected_pair': pair, 'components': components}, indent=2))
