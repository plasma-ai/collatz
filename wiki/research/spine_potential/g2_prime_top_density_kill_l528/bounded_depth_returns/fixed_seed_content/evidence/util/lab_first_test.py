"""Replay retained actual histories and modular family occurrences."""
from .checks import require
from fractions import Fraction
from pathlib import Path
from math import gcd, log2
import json
import sys
from .attack_checks import v_p
sys.set_int_max_str_digits(0)

def data(word, q=3):
    t = o = e = 0
    for d in map(int, word):
        e = q ** d * e + 2 ** (t + d)
        t += d + 1
        o += d
    return (t, o, e)

def check_history(row):
    q, c, z0 = (row['q'], row['c'], row['z0'])
    require((z0 - c) % (q - 2) == 0, 'lab_first_test.py:44: (z0 - c) % (q - 2) == 0')
    x = (z0 - c) // (q - 2)
    require(x == row['x0'] > 0, "lab_first_test.py:46: x == row['x0'] > 0")
    word = row['word']
    for i, state in enumerate(row['states']):
        z = (q - 2) * x + c
        require(z == state['z'], "lab_first_test.py:50: z == state['z']")
        t, o, e = data(word[:i], q)
        require((t, o, e) == (state['T'], state['O'], state['E']), "lab_first_test.py:52: (t, o, e) == (state['T'], state['O'], state['E'])")
        require(2 ** t * z == q ** o * z0 + c * e, 'lab_first_test.py:53: 2 ** t * z == q ** o * z0 + c * e')
        terminal = Fraction(2 ** t * z, q ** o)
        require(terminal == Fraction(*state['terminal']) != 0, "lab_first_test.py:55: terminal == Fraction(*state['terminal']) != 0")
        if i == len(word):
            break
        d = int(word[i])
        require(v_p(z, 2) == d, 'lab_first_test.py:59: v_p(z, 2) == d')
        for _ in range(d):
            require(x % 2 == 1, 'lab_first_test.py:61: x % 2 == 1')
            x = (q * x + c) // 2
        require(x % 2 == 0, 'lab_first_test.py:63: x % 2 == 0')
        x //= 2
        require(x > 0, 'lab_first_test.py:65: x > 0')
    results = []
    for occurrence in row['occurrences']:
        i, j = (occurrence['start'], occurrence['end'])
        w = word[i:j]
        require(w == occurrence['word'], "lab_first_test.py:70: w == occurrence['word']")
        t, r, ev = data(word[:i], q)
        length, o, ew = data(w, q)
        delta = q ** o - 2 ** length
        aa, bb = (delta * q ** r, c * (delta * ev + 2 ** t * ew))
        gg = gcd(aa, bb)
        a, b = (aa // gg, bb // gg)
        value = a * z0 + b
        require([aa, bb] == occurrence['raw'], "lab_first_test.py:78: [aa, bb] == occurrence['raw']")
        require(gg == occurrence['gcd'] and [a, b] == occurrence['primitive'], "lab_first_test.py:79: gg == occurrence['gcd'] and [a, b] == occurrence['primitive']")
        require(gg * value == 2 ** (t + length) * (row['states'][j]['z'] - row['states'][i]['z']), "lab_first_test.py:80: gg * value == 2 ** (t + length) * (row['states'][j]['z'] - row['states'][i]['z'])")
        require(value == occurrence['evaluation'] != 0, "lab_first_test.py:81: value == occurrence['evaluation'] != 0")
        precision, height = (v_p(value, 2), abs(a) + abs(b))
        require((precision, height) == (occurrence['precision'], occurrence['height']), "lab_first_test.py:83: (precision, height) == (occurrence['precision'], occurrence['height'])")
        require(2 ** precision <= abs(value) <= z0 * height, 'lab_first_test.py:84: 2 ** precision <= abs(value) <= z0 * height')
        results.append(dict(q=q, c=c, z0=z0, word=w, start=i, full_prefix=word[:i], precision=precision, height=height, surplus=precision - log2(height), log2_seed=log2(z0)))
    return results

def check_modular_root(row):
    a = row['a']
    require(type(a) is int and a >= 6 and a % 5 == 1 and a % 2 == 0,
            'actual ancestry parameter domain')
    w = row['word']
    bits = row['evaluation_bits']
    modulus = 2 ** bits
    seed = 7 * (pow(3, 3 * a + 2, 2 * modulus) - 1) // 2 * pow(11, -1, modulus) % modulus
    require(seed == row['seed_residue'], "lab_first_test.py:97: seed == row['seed_residue']")
    for i in range(len(w) + 1):
        t, o, e = data(w[:i])
        num = 3 ** o * seed + e
        require(num % 2 ** t == 0, 'lab_first_test.py:101: num % 2 ** t == 0')
        z = num // 2 ** t % 2 ** (bits - t)
        require(v_p(z, 2) == (int(w[i]) if i < len(w) else row['terminal_depth']), "lab_first_test.py:103: v_p(z, 2) == (int(w[i]) if i < len(w) else row['terminal_depth'])")
    local = row['pullback']
    alpha, beta = local['primitive']
    require(row['scope'] == 'modular_prefix_only' and local['evaluation'] is None,
            'large family evaluation remains explicitly modular')
    begin, end = local['start'], local['end']
    require(w[begin:end] == row['candidate'], 'modular occurrence word and cuts')
    before_t, before_o, before_e = data(w[:begin])
    length, odds, deposit = data(w[begin:end])
    delta = 3**odds-2**length
    raw_a = delta*3**before_o
    raw_b = delta*before_e+2**before_t*deposit
    content = gcd(raw_a, raw_b)
    require(local['raw'] == [raw_a, raw_b] and local['gcd'] == content,
            'modular occurrence complete prefix and content')
    require([alpha, beta] == [raw_a//content, raw_b//content],
            'modular coefficients are the form of this actual occurrence')
    require(gcd(alpha, beta) == 1 and alpha % 2 == 1, 'lab_first_test.py:106: gcd(alpha, beta) == 1 and alpha % 2 == 1')
    value_mod = (alpha * seed + beta) % modulus
    require(value_mod == local['evaluation_residue'], "lab_first_test.py:108: value_mod == local['evaluation_residue']")
    m = v_p(value_mod, 2)
    require(m == local['precision'] < bits, "lab_first_test.py:110: m == local['precision'] < bits")
    C = 88 * beta - 28 * alpha
    require(C > 0, 'lab_first_test.py:112: C > 0')
    extra_three = min(3 * a + 2 + v_p(alpha, 3), v_p(C, 3))
    require(Fraction(171 * alpha, 11 * 3 ** extra_three) >= 1, 'lab_first_test.py:114: Fraction(171 * alpha, 11 * 3 ** extra_three) >= 1')
    require(27 ** 4 > 2 ** 19, 'lab_first_test.py:120: 27 ** 4 > 2 ** 19')
    upper = Fraction(m + 3) - Fraction(3 * a, 4)
    require(upper < 0, 'lab_first_test.py:122: upper < 0')
    return dict(a=a, candidate=row['candidate'], root_prefix='3^a 2 23', za_pair=[alpha, beta], za_precision=m, za_surplus=m - log2(alpha + beta), extra_v3=extra_three, C=C, root_precision=4 * a + 3 + m, root_surplus_strict_upper=[upper.numerator, upper.denominator], evaluation_scope='exact symbolic identity and modular valuation; no giant integer evaluation materialized')
