"""Native changing-height and fixed-source critical-boundary first tests."""

def emit(**record):
    print(json.dumps(record))
import json
import math
from fractions import Fraction as F
from pathlib import Path
from .relative import relative, native, need, WITNESS

def run():
    original = int(WITNESS['original'])
    T = 24
    first = native(original, T)
    V = first['V']
    k0 = first['word'][0][0]
    beta = 7 * T + 2 - k0
    source_rows = []
    for power in (0, 32, 64):
        shift = 0 if power == 0 else 2 ** (beta + power)
        new_original = original + 2 ** k0 * shift
        data = native(new_original, T)
        need(data['V'] == V + shift, 'unchanged source dictionary')
        need(data['word'][:2 * T] == first['word'][:2 * T], 'shift family retains every complete conductor')
        need(data['q'] == first['q'], 'shift family retains the whole affine image bank')
        rr = relative(data, 20, 3)
        source_rows.append({'power': power, 'original': str(new_original), 'log2_V': math.log2(data['V']), 'log2_h': rr['log2_h'], 'lower_bits': rr['zero_fiber_lower_bits'], 'found_zero_lift_bits': rr['reduced_zero_lift_bits']})
    boundary = native(original + 2**(7*T+1), T)
    need(boundary['word'][:2*T] == first['word'][:2*T], 'endpoint boundary keeps all complete pairs')
    need(boundary['q'] == first['q'], 'endpoint boundary keeps the affine offsets')
    need(boundary['word'][2*T][0] == 1, 'unprescribed final conductor can be one')
    actual_beta = min(7*i+boundary['a'][2*(T-i)] for i in range(T))
    need(actual_beta == 7*T-2, 'unrestricted balanced precision can have offset minus two')
    rows = []
    for v in (1, 3, 7, 17, 115, 1001):
        for b in (20, 40, 80, 160, 320):
            d = 2 ** b
            a, c = divmod(d, v)
            need(a * v + c == d and a > 0, 'same-source nonzero evaluation')
            g = math.gcd(a, c)
            need(g > 0 and g & g - 1 == 0, 'primitive content is a power of two')
            h = a + c
            need(h * v - d == c * (v - 1) >= 0, 'critical price approached from the permitted side')
            ratio = F(h * v, d)
            rows.append({'V': v, 'b': b, 'a': str(a), 'c': c, 'primitive_power2_content': g.bit_length() - 1, 'critical_height_ratio': str(ratio), 'equality': ratio == 1})
    emit(**{'status': 'pass', 'native_shift_family': source_rows, 'fixed_source_rows': rows,
            'endpoint_boundary': {'original': str(boundary['original']), 'final_k': 1, 'beta': actual_beta}})
