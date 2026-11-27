"""Exact local CRT compression and paid source-growing residue tests."""
import json
import math
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source, core
from affine_contexts import affine
from control_sources import SOURCES, CTRL, shortcut_from_bits
HERE = OUTPUT

def forward_residue(bits, h, mu=3, c=1):
    r, y, a = (0, 0, 1)
    for j in range(h):
        bit = bits[j % len(bits)]
        lift = (bit - y) % 2
        r += lift << j
        y += a * lift
        require(y % 2 == bit, 'y % 2 == bit')
        if bit:
            y = (mu * y + c) // 2
            a *= mu
        else:
            y //= 2
    return r

def joint(bits, h, z):
    r2 = forward_residue(bits, h)
    start, odds = (0, 0)
    while odds < z:
        start -= 1
        odds += bits[start % len(bits)]
    a, b = affine(bits, start)
    mod3 = 3 ** z
    require((a * mod3).denominator == (b * mod3).denominator == 1, '(a * mod3).denominator == (b * mod3).denominator == 1')
    r3 = -int(b * mod3) * pow(int(a * mod3), -1, mod3) % mod3
    mod2 = 2 ** h
    r = r2 + mod2 * ((r3 - r2) * pow(mod2, -1, mod3) % mod3)
    return (r, mod2 * mod3, start)

def above_height(r, k):
    return 27 * r ** 3 > 2 ** 55299 * k ** 17

def growing(bits, k):
    stop = 18436 + 6 * (k - 1).bit_length()
    r, y, a = (0, 0, 1)
    threshold = 2 ** 55299 * k ** 17
    first = None
    for j in range(stop):
        bit = bits[j % len(bits)]
        lift = (bit - y) % 2
        r += lift << j
        y += a * lift
        if bit:
            y = (3 * y + 1) // 2
            a *= 3
        else:
            y //= 2
        if r.bit_length() >= 18433 and 27 * r ** 3 > threshold:
            first = j + 1
            break
    require(first is not None, 'first is not None')
    require(above_height(r, k), 'above_height(r, k)')
    require(first == 1 or not above_height(r % (1 << first - 1), k), 'first == 1 or not above_height(r % (1 << first - 1), k)')
    require(r == forward_residue(bits, first), 'r == forward_residue(bits, first)')
    return {'first_forward_rows': first, 'root_bits': r.bit_length(), 'constant_bits': ((1 << first) - r).bit_length(), 'charged_denominator_bits': first, 'same_minimum_height_exceeded': True, 'less_than_one_period': first < len(bits)}

def main():
    words = {str(r['trial']): r['word'] for r in json.loads((HERE / 'pairs.json').read_text())}
    charges = json.loads((HERE / 'affine_contexts.json').read_text())
    out = {'large': {}, 'native_controls': []}
    for name, word in words.items():
        n, bits, d = source(word)
        h, z = charges[name]['precision']
        r, mod, start = joint(bits, h, z)
        require((n[0] - r * d) % mod == 0, '(n[0] - r * d) % mod == 0')
        require(r > charges[name]['integer_exclusion_ceiling'], "r > charges[name]['integer_exclusion_ceiling']")
        theta = n[0] + (mod - r) * d
        require(0 < theta < mod * d, '0 < theta < mod * d')
        require(theta % mod == 0, 'theta % mod == 0')
        g = math.gcd(d, n[0])
        q = d // g
        cleared = q * theta // d
        require(q * theta % d == 0 and core(cleared)[0] >= 1, 'q * theta % d == 0 and core(cleared)[0] >= 1')
        row = {'CRT_window': [start, h], 'modulus_bits': mod.bit_length(), 'CRT_ceiling_bits': (r - 1).bit_length(), 'sparse_ceiling': charges[name]['integer_exclusion_ceiling'], 'paid_constant_bits': (mod - r).bit_length(), 'ordinary_fixed_divisor': True, 'nonzero_for_positive_minimum': True, 'literal_clearing_floor': True, 'growing': growing(bits, len(word))}
        out['large'][name] = row
        print(name, row, flush=True)
    for name, word, mu, c in SOURCES:
        if len(word) > 10:
            continue
        n, bits, d = source(word, mu, c)
        if any((x % d for x in n)):
            continue
        x = n[0] // d
        for h in (1, 5, 20):
            r = forward_residue(bits, h, mu, c)
            require(x % (1 << h) == r, 'x % (1 << h) == r')
            theta = x + (1 << h) - r
            if theta:
                require(core(theta, (2, mu))[0] >= 1, 'core(theta, (2, mu))[0] >= 1')
        out['native_controls'].append({'name': name, 'mu': mu, 'c': c, 'floor': True})
    hc = CTRL['high_control']
    bits = [int(x) for x in hc['word']]
    lab = shortcut_from_bits(bits, 3, hc['c'])
    for h in (10, 40, 80):
        r = forward_residue(bits, h, 3, hc['c'])
        require(int(lab[0]) % (1 << h) == r, 'int(lab[0]) % (1 << h) == r')
        theta = int(lab[0]) + (1 << h) - r
        require(theta > 0 and theta % (1 << h) == 0 and (core(theta)[0] >= 1), 'theta > 0 and theta % (1 << h) == 0 and (core(theta)[0] >= 1)')
    out['native_controls'].append({'name': 'offset 5077565', 'mu': 3, 'c': hc['c'], 'floor': True})
    (HERE / 'residue_lifts.json').write_text(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
