"""Exact zero-one ceiling coordinates, actual shadows and map controls."""
from support import require
from itertools import product, combinations
from fractions import Fraction
from pathlib import Path
import importlib.util
import json
HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('af', HERE / 'affine_shadow.py')
af = importlib.util.module_from_spec(sp)
sp.loader.exec_module(af)
CASES = [{'words': ('110', '101'), 'p': 9, 'q': 8, 'scale': 2, 'shift': 5}, {'words': ('11110111000', '11110110100'), 'p': 2187, 'q': 2048, 'scale': 128, 'shift': 17}]

def check_case(case):
    ws = case['words']
    p, q = (case['p'], case['q'])
    a, s = (case['scale'], case['shift'])
    tests = 0
    copies = 0
    samples = []
    for K in range(2, 8):
        for bits in product((0, 1), repeat=K):
            w = ''.join((ws[b] for b in bits))
            M, O, C = af.data(w)
            n = -C * pow(3 ** O, -1, 2 ** M) % 2 ** M
            require('n > 0', n > 0)
            y = n
            states = []
            for j, b in enumerate(bits):
                require('(y + s) % a == 0', (y + s) % a == 0)
                z = (y + s) // a
                states.append((y, z))
                y = af.replay(y, ws[b])
            for j in range(K - 1):
                y, z = states[j]
                y1, z1 = states[j + 1]
                require('q * z1 == p * z + bits[j]', q * z1 == p * z + bits[j])
                require('z1 == (p * z + q - 1) // q', z1 == (p * z + q - 1) // q)
                require('y1 == a * z1 - s', y1 == a * z1 - s)
                tests += 1
            if p == 2187:
                x = states[0][1] - 34
                for j in range(K - 1):
                    v = ('01111011100', '11011001110')[bits[j]]
                    x = af.replay(x, v)
                    require('x == states[j + 1][1] - 34', x == states[j + 1][1] - 34)
                    copies += 1
            if K == 2:
                samples.append({'bits': bits, 'n': n, 'z0': states[0][1]})
    r1 = -pow(p, -1, q) % q
    out = {**case, 'zero_one_residues': [0, r1], 'ceiling_transitions': tests, 'shadow_transitions': copies, 'samples': samples}
    controls = []
    for mult, sign in ((3, -1), (5, 1)):
        w = ws[0] * 3
        C = O = 0
        for j, bit in enumerate(w):
            if bit == '1':
                C = mult * C + sign * 2 ** j
                O += 1
        n = -C * pow(mult ** O, -1, 2 ** len(w)) % 2 ** len(w)
        y = n
        for bit in w:
            require('y % 2 == int(bit)', y % 2 == int(bit))
            y = (mult * y + sign) // 2 if y % 2 else y // 2
        y = n
        for bit in ws[0]:
            y = (mult * y + sign) // 2 if y % 2 else y // 2
        if (n + s) % a or (y + s) % a:
            reason = 'coordinate is not integral'
            digit = None
        else:
            z, z1 = ((n + s) // a, (y + s) // a)
            digit = q * z1 - p * z
            require('digit not in (0, 1)', digit not in (0, 1))
            reason = 'digit is outside zero-one set'
        controls.append({'multiplier': mult, 'constant': sign, 'actual_source': n, 'block_endpoint': y, 'reason': reason, 'digit': digit})
    out['map_controls'] = controls
    N, O, _ = af.data(ws[0])
    cs = {}
    for inds in combinations(range(N), O):
        ss = set(inds)
        w = ''.join(('1' if j in ss else '0' for j in range(N)))
        cs[af.data(w)[2]] = w
    maps = []
    for c0 in cs:
        if c0 % (p - q):
            continue
        b = -c0 // (p - q)
        for c1 in cs:
            coeff = c1 - c0
            if coeff <= 0:
                continue
            maps.append({'a': coeff, 'b': b, 'words': [cs[c0], cs[c1]], 'ratio': str(Fraction(coeff, a))})
    maps.sort(key=lambda row: (row['a'], row['b']))
    out['fixed_affine_map_count'] = len(maps)
    out['smallest_fixed_affine_maps'] = maps[:5]
    if p == 2187:
        require("maps[0]['a'] == 1 and maps[0]['b'] == -34", maps[0]['a'] == 1 and maps[0]['b'] == -34)
        mismatch = []
        vs = ('01111011100', '11011001110')
        for i, j in product((0, 1), repeat=2):
            shifted = ws[i][7:] + ws[j][:7]
            require('vs[i] != shifted', vs[i] != shifted)
            mismatch.append({'edge': [i, j], 'shadow': vs[i], 'shifted_original': shifted})
        out['necessary_join_shift_mismatches'] = mismatch
    return out
