"""Normalize the actual shadow with full heads, then exhaust its difficult source pool."""
from support import require
from fractions import Fraction
from itertools import product
from pathlib import Path
import importlib.util
import json
HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('af', HERE / 'affine_shadow.py')
af = importlib.util.module_from_spec(sp)
sp.loader.exec_module(af)
RECIPES = {(0, 0): (17, 139, 128, '1100', '111101'), (0, 1): (17, 75, 64, '0', '1110'), (1, 0): (1377, 3143, 4096, '1100', '1'), (1, 1): (17, 87, 64, '0', '1101')}

def check_recipes():
    tests = 0
    samples = []
    for K in range(2, 10):
        for bits in product((0, 1), repeat=K):
            w = ''.join((af.BLOCKS[b] for b in bits))
            M, O, C = af.data(w)
            r = -C * pow(3 ** O, -1, 2 ** M) % 2 ** M
            for extra in (0, 1, 3):
                n = r + extra * 2 ** M
                y = af.replay(n, af.BLOCKS[bits[0]])
                require('(y - 31) % 36 == 0', (y - 31) % 36 == 0)
                h = (y - 31) // 36
                m = 17 * h + 12
                a, b, den, prefix, head = RECIPES[bits[:2]]
                require('(a * n - b) % den == 0', (a * n - b) % den == 0)
                donor = (a * n - b) // den
                endpoint = af.replay(m, prefix)
                require('af.replay(donor, head) == endpoint', af.replay(donor, head) == endpoint)
                MM, PP, CC = af.data(head)
                require('2 ** MM * endpoint - CC == 3 ** PP * donor > 0', 2 ** MM * endpoint - CC == 3 ** PP * donor > 0)
                mm, pp, cc = af.data(prefix)
                ratio = Fraction(459, 512) * Fraction(3 ** pp, 2 ** mm) / Fraction(3 ** PP, 2 ** MM)
                require('ratio == Fraction(a, den)', ratio == Fraction(a, den))
                hh = 0
                for jj, bit in enumerate(head, 1):
                    hh += int(bit)
                    require('3 ** hh > 2 ** jj', 3 ** hh > 2 ** jj)
                incoming = Fraction(3 ** PP, 2 ** MM)
                phase = Fraction(3 ** pp, 2 ** mm)
                current = '1100111' if bits[1] == 0 else '0111110'
                relative = Fraction(1)
                for bit in current[len(prefix):]:
                    relative *= Fraction(3 if bit == '1' else 1, 2)
                    require('incoming * relative > 1', incoming * relative > 1)
                require('incoming / phase * Fraction(243, 128) * Fraction(1, 2) > 1', incoming / phase * Fraction(243, 128) * Fraction(1, 2) > 1)
                require('0 < donor < Fraction(1377, 4096) * n < n', 0 < donor < Fraction(1377, 4096) * n < n)
                tests += 1
                if K == 2 and extra == 0:
                    samples.append({'blocks': bits, 'n': n, 'shadow': m, 'donor': donor, 'endpoint': endpoint, 'head': head, 'P': PP, 'M': MM, 'C': CC, 'completion_ratio': str(ratio)})
    return {'tests': tests, 'samples': samples}

def full_atlas(target):
    hits = []
    states = 0
    max_steps = 0
    max_height = 0
    for m in range(1, target, 2):
        x = m
        t = O = 0
        p3 = 1
        while True:
            if p3 < 2 ** t:
                break
            states += 1
            max_height = max(max_height, x)
            if x == target and p3 > 2 ** t:
                hits.append({'source': m, 'M': t, 'P': O, 'clock': str(Fraction(p3, 2 ** t))})
            if t >= 1000000:
                raise RuntimeError((m, x, t, 'source did not contract within guard'))
            if x % 2:
                x = (3 * x + 1) // 2
                O += 1
                p3 *= 3
            else:
                x //= 2
            t += 1
        max_steps = max(max_steps, t)
    return {'target': target, 'sources': (target - 1) // 2, 'states': states, 'max_first_contraction': max_steps, 'max_height': max_height, 'gaining_heads': hits}

def control_tests():
    out = []
    w = af.BLOCKS[0] * 3
    for a, c in ((3, -1), (5, 1)):
        C = O = 0
        for j, b in enumerate(w):
            if b == '1':
                C = a * C + c * 2 ** j
                O += 1
        n = -C * pow(a ** O, -1, 2 ** len(w)) % 2 ** len(w)
        y = n
        for b in w[:7]:
            require('y % 2 == int(b)', y % 2 == int(b))
            y = (a * y + c) // 2 if y % 2 else y // 2
        num = 17 * y - 95
        require('num % 36 != 0', num % 36 != 0)
        out.append({'multiplier': a, 'constant': c, 'actual_GE_source': n, 'after_first_block': y, 'plus_shadow_numerator': num, 'remainder_mod36': num % 36})
    return out
