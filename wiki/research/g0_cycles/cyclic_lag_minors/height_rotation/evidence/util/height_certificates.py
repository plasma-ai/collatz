"""Totals-only closed height with actual prefix/affine congruences.

All tests use H0=K*2**A/(3*(2**A-3**K)), never substitute S/D for a
bound. Rational labels are used to replay witnesses and literal clearings.
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from local_lifts import source, core, SOURCES, CTRL, shortcut_from_bits
from algebra import affine_data, v2, v3
from local_lifts import affine
from local_lifts import forward_residue
from local_lifts import DATA
from paths import OUTPUT, ASSETS
HERE = OUTPUT
sys.set_int_max_str_digits(100000)

def first_crossing(bits, H, mu=3, c=1, stop=256):
    r, y, mult = (0, 0, 1)
    for j in range(stop):
        bit = bits[j % len(bits)]
        lift = (bit - y) % 2
        r += lift << j
        y += mult * lift
        if bit:
            y = (mu * y + c) // 2
            mult *= mu
        else:
            y //= 2
        if r > H:
            if not r == forward_residue(bits, j + 1, mu, c):
                raise AssertionError('Failed exact obligation: r == forward_residue(bits, j + 1, mu, c)')
            if not (j == 0 or r % (1 << j) <= H):
                raise AssertionError('Failed exact obligation: j == 0 or r % (1 << j) <= H')
            return (j + 1, r)
    return None

def local_form(bits, H, row):
    data = affine_data(bits)
    coeff, (p, z) = (row['coeff'], row['vp'])
    aa = sum((F(c * 3 ** data[i][0], 2 ** i) for i, c in coeff))
    bb = sum((F(c * data[i][1], 2 ** i) for i, c in coeff))
    if not aa:
        raise AssertionError('Failed exact obligation: aa')
    I = max((i for i, c in coeff))
    h = max(I, I + p - v2((aa * 2 ** I).numerator))
    need3 = max(0, z - v3(aa.numerator))
    r2 = forward_residue(bits, h)
    start, odds = (0, 0)
    while odds < need3:
        start -= 1
        odds += bits[start % len(bits)]
    ar, br = affine(bits, start)
    mod3 = 3 ** need3
    if not (ar * mod3).denominator == (br * mod3).denominator == 1:
        raise AssertionError('Failed exact obligation: (ar * mod3).denominator == (br * mod3).denominator == 1')
    r3 = -int(br * mod3) * pow(int(ar * mod3), -1, mod3) % mod3 if need3 else 0
    mod2 = 1 << h
    R = r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3) if need3 else r2
    Q = mod2 * mod3
    M = 2 ** p * 3 ** z
    if not ((aa * R + bb).denominator == 1 and int(aa * R + bb) % M == 0):
        raise AssertionError('Failed exact obligation: (aa * R + bb).denominator == 1 and int(aa * R + bb) % M == 0')
    if not ((aa * Q).denominator == 1 and int(aa * Q) % M == 0):
        raise AssertionError('Failed exact obligation: (aa * Q).denominator == 1 and int(aa * Q) % M == 0')
    root = -bb / aa
    if not root.denominator > 1:
        raise AssertionError('Failed exact obligation: root.denominator > 1')
    bound = max(abs(33 * aa + bb), abs(H * aa + bb))
    if not bound < M:
        raise AssertionError('Failed exact obligation: bound < M')
    return {'coeff': coeff, 'alpha': str(aa), 'beta': str(bb), 'root': str(root), 'window': [start, h], 'precision': [h, need3], 'modulus': str(M), 'max_over_33_to_H0_div_modulus': str(bound / M), 'max_ratio_display': float(bound / M), 'nonzero_for_integer_minima': True}

def profile_test(word, forms=None):
    n, bits, d = source(word)
    A, K = (len(bits), len(word))
    if not min(n) == n[0]:
        raise AssertionError('Failed exact obligation: min(n) == n[0]')
    H = F(K * 2 ** A, 3 * d)
    hit = first_crossing(bits, H)
    if not hit:
        raise AssertionError('Failed exact obligation: hit')
    h, R = hit
    Q = 1 << h
    theta = F(n[0], d) + Q - R
    if not (0 < theta < Q and theta.numerator % Q == 0):
        raise AssertionError('Failed exact obligation: 0 < theta < Q and theta.numerator % Q == 0')
    q = d // math.gcd(n[0], d)
    clear = q * theta
    if not (clear.denominator == 1 and core(clear.numerator)[0] >= 1):
        raise AssertionError('Failed exact obligation: clear.denominator == 1 and core(clear.numerator)[0] >= 1')
    out = {'A': A, 'K': K, 'H0': str(H), 'H0_display': float(H), 'first_prefix_crossing': h, 'least_residue': str(R), 'modulus': str(Q), 'constant': str(Q - R), 'coefficient_bits': (Q - R).bit_length(), 'less_than_one_period': h < A, 'literal_clearing_floor': True}
    if forms:
        out['paid_forms'] = [local_form(bits, H, row) for row in forms]
    return out

def controls():
    out = []
    for name, w, mu, c in SOURCES:
        if len(w) > 10:
            continue
        n, bits, d = source(w, mu, c)
        if any((x % d for x in n)):
            continue
        x = n[0] // d
        for h in (1, 8, 32, 80):
            R = forward_residue(bits, h, mu, c)
            if not x % (1 << h) == R:
                raise AssertionError('Failed exact obligation: x % (1 << h) == R')
            theta = x + (1 << h) - R
            if theta:
                if not core(theta, (2, mu))[0] >= 1:
                    raise AssertionError('Failed exact obligation: core(theta, (2, mu))[0] >= 1')
            if c > 0 and min(n) > 0:
                H = F(c * len(w) * 2 ** sum(w), mu * (2 ** sum(w) - mu ** len(w)))
                if not R <= x < H:
                    raise AssertionError('Failed exact obligation: R <= x < H')
        out.append({'name': name, 'mu': mu, 'c': c, 'floor': True})
    for bitword in CTRL['short_interleaved_words']:
        bits = list(map(int, bitword))
        xs = shortcut_from_bits(bits, 3, 1)
        q = math.lcm(*(x.denominator for x in xs))
        for h in (8, 32, 80):
            R = forward_residue(bits, h, 3, q)
            x = int(q * xs[0])
            Q = 1 << h
            if not x % Q == R:
                raise AssertionError('Failed exact obligation: x % Q == R')
            theta = x + Q - R
            if theta:
                if not core(theta)[0] >= 1:
                    raise AssertionError('Failed exact obligation: core(theta)[0] >= 1')
        out.append({'word': bitword, 'native_c': q, 'floor': True})
    hc = CTRL['high_control']
    bits = list(map(int, hc['word']))
    xs = shortcut_from_bits(bits, 3, hc['c'])
    for h in (8, 32, 80):
        R = forward_residue(bits, h, 3, hc['c'])
        Q = 1 << h
        x = int(xs[0])
        if not x % Q == R:
            raise AssertionError('Failed exact obligation: x % Q == R')
        if not core(x + Q - R)[0] >= 1:
            raise AssertionError('Failed exact obligation: core(x + Q - R)[0] >= 1')
    out.append({'name': 'native offset 5077565', 'mu': 3, 'c': hc['c'], 'floor': True})
    return out

def main():
    old = json.loads((ASSETS / 'forms.json').read_text())
    profiles = json.loads((ASSETS / 'profiles.json').read_text())
    report = {'first_test_profiles': [], 'long_stress': []}
    for item, oldrow in zip(profiles, old):
        row = profile_test(item['word'], oldrow['width_one_rows'])
        report['first_test_profiles'].append(row)
        print('first', row['A'], row['K'], row['H0_display'], row['first_prefix_crossing'], flush=True)
    for item in DATA['long']:
        row = profile_test(item['word'])
        row['trial'] = item['trial']
        report['long_stress'].append(row)
        print('long', {key: value for key, value in row.items() if key != 'H0'}, flush=True)
    report['controls'] = controls()
    (HERE / 'height_certificates.json').write_text(json.dumps(report, indent=2))
    print('native controls', len(report['controls']), flush=True)
