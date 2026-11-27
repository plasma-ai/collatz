"""Exact bounded checks for the adjacent EE/OO normal form, not a completeness proof."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import itertools
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
ROOT = OUT

def val(n, p):
    if not n > 0:
        raise AssertionError
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def kap(n):
    k = val(n, 3)
    return 2 ** k * (n // 3 ** k)

def affine(word):
    D, r = (-1, 0)
    for j, c in enumerate(word):
        if c == 'O':
            D = 3 * D + 2 ** j
            r += 1
    return (r, D)

def replay(n, word):
    for c in word:
        if not (n % 2 == 0) == (c == 'E'):
            raise AssertionError((n, c, word))
        n = n // 2 if c == 'E' else (3 * n + 1) // 2
    return n

def formal(n, word):
    n = Fraction(n)
    for c in word:
        n = n / 2 if c == 'E' else (3 * n + 1) / 2
    return n

def u_residue(word):
    u, D, r = (0, -1, 0)
    for j, c in enumerate(word):
        n = (3 ** r * u + D) // 2 ** j
        if (n % 2 == 0) != (c == 'E'):
            u += 2 ** j
        if c == 'O':
            D = 3 * D + 2 ** j
            r += 1
    if not replay(u - 1, word) == (3 ** r * u + D) // 2 ** len(word):
        raise AssertionError
    return u

def payments(n):
    odd = n // 2 ** val(n, 2)
    rho = kap(odd + 1)
    q = kap(n + 1)
    return {'rho': rho, 'odd_only': q if q % 2 == 0 else None}
counts = Counter()
examples = {}
for ell in range(1, 17):
    for tail in itertools.product('EO', repeat=ell - 1):
        A = 'E' + ''.join(tail)
        r, D = affine(A)
        num = 8 * D + 5 * 2 ** ell
        counts['formal_prefixes'] += 1
        if num % 3 ** r:
            continue
        c = num // 3 ** r
        if c % 3:
            continue
        counts['integral_c_multiple_3'] += 1
        if ell < 4:
            if not (A == 'EE' and c == 12):
                raise AssertionError
        else:
            if not c % 8 == 0:
                raise AssertionError
            a = c // 8
            if not (a > 0 and a % 6 == 3):
                raise AssertionError
            if not formal(-a - 1, A) == Fraction(-5, 8):
                raise AssertionError
            B, C = (A[:-3], A[-3:])
            if not C in ('EEE', 'OEE'):
                raise AssertionError
            b = 5 if C == 'EEE' else 2
            if not replay(-a - 1, B) == -b:
                raise AssertionError
            q = B.count('O')
            e = len(B) - q
            if not a + 1 <= b * 2 ** e:
                raise AssertionError
            counts['boundary_' + str(b)] += 1
        for original in ('EE', 'OO'):
            W = A + original
            residue = u_residue(W)
            modulus = 2 ** len(W)
            for i in range(1, 13):
                w0 = residue * pow(3 ** i, -1, modulus) % modulus
                for t in range(4):
                    w = w0 + modulus * t
                    if w == 0 or w % 3 == 0:
                        continue
                    U, R = (3 ** i * w, 2 ** i * w)
                    numer = U - c if original == 'EE' else 9 * U + c
                    if original == 'EE':
                        if numer <= 0 or numer % 9:
                            continue
                        Up = numer // 9
                    else:
                        Up = numer
                    if Up % 6 != 3:
                        continue
                    Q = kap(Up)
                    V = A + ('OO' if original == 'EE' else 'EE')
                    meeting = replay(U - 1, W)
                    if not replay(Up - 1, V) == meeting:
                        raise AssertionError
                    counts['native_canonical_lifts'] += 1
                    if ell >= 4:
                        k = val(a, 3)
                        h = a // 3 ** k
                        if original == 'EE':
                            if k > i:
                                if not i >= 3:
                                    raise AssertionError
                                expected = 2 ** (i - 2) * (w - 8 * 3 ** (k - i) * h)
                                paying = True
                                regime = 'k>i'
                            elif k == i:
                                z = w - 8 * h
                                v = val(z, 3)
                                if not i - 2 + v >= 1:
                                    raise AssertionError
                                expected = 2 ** (i - 2 + v) * (z // 3 ** v)
                                paying = True
                                regime = 'k=i'
                            else:
                                if not k >= 3:
                                    raise AssertionError
                                d = i - k
                                expected = 2 ** (k - 2) * (3 ** d * w - 8 * h)
                                paying = (3 ** d - 4 * 2 ** d) * w < 8 * h
                                regime = 'k<i'
                        elif k < i + 2:
                            expected = 2 ** k * (3 ** (i + 2 - k) * w + 8 * h)
                            paying = False
                            regime = 'k<i+2'
                        elif k > i + 2:
                            expected = 2 ** (i + 2) * (w + 8 * 3 ** (k - i - 2) * h)
                            paying = False
                            regime = 'k>i+2'
                        else:
                            v = val(w + 8 * h, 3)
                            expected = 2 ** (i + 2 + v) * ((w + 8 * h) // 3 ** v)
                            paying = 4 * 2 ** v * (w + 8 * h) < 3 ** v * w
                            if paying:
                                if not v >= 4:
                                    raise AssertionError
                            regime = 'k=i+2'
                        if not Q == expected:
                            raise AssertionError
                        if not (Q < R) == paying:
                            raise AssertionError
                        counts['regime_' + original + '/' + regime] += 1
                        if Q < R:
                            key = f'{original}/boundary{b}/{regime}/i{min(i, 3)}'
                            counts['paying_lifts'] += 1
                            n, smallest = (U - 1, R)
                            for ch in W:
                                p = payments(n)
                                smallest = min(smallest, p['rho'], p['odd_only'] or R)
                                n = replay(n, ch)
                            if smallest >= R:
                                counts['paying_lifts_without_earlier_payment'] += 1
                            if key not in examples:
                                y = replay(U - 1, B)
                                X = (U + a) // 2 ** len(B)
                                if not U + a == 2 ** len(B) * X:
                                    raise AssertionError
                                if not y == 3 ** q * X - b:
                                    raise AssertionError
                                gamma = (5 if original == 'EE' else 29) if b == 5 else 23 if original == 'EE' else 31
                                if not 3 ** q * X % 32 == gamma:
                                    raise AssertionError
                                examples[key] = {'A': A, 'B': B, 'b': b, 'a': a, 'k': k, 'i': i, 'w': w, 'R': R, 'U': U, 'Q': Q, 'Up': Up, 'X': X, 'y': y, 'virtual_kappa_y_plus_b': kap(y + b), 'payments_at_B': payments(y), 'meeting': meeting}
reverse = {'A': 'EEOEEEE', 'i': 1, 'w': 33607, 'a': 27}
reverse['R'] = 2 ** reverse['i'] * reverse['w']
reverse['U'] = 3 ** reverse['i'] * reverse['w']
reverse['Up'] = 9 * reverse['U'] + 8 * reverse['a']
reverse['Q'] = kap(reverse['Up'])
reverse['t'] = val(reverse['w'] + 8, 3)
if not reverse['Q'] == 53120 < reverse['R'] == 67214:
    raise AssertionError
if not replay(reverse['U'] - 1, reverse['A'] + 'OO') == replay(reverse['Up'] - 1, reverse['A'] + 'EE') == 5318:
    raise AssertionError
B0 = 'EEOE'
B = B0 + 'OOE' * 80
A = B + 'EEE'
W = A + 'EE'
modulus = 2 ** (len(W) + 1)
w = u_residue(W + 'O') * pow(27, -1, modulus) % modulus
while w <= 8 or w % 3 == 0:
    w += modulus
R, U, a = (8 * w, 27 * w, 27)
Up = (U - 8 * a) // 9
if not replay(-a - 1, B) == -5:
    raise AssertionError
if not replay(U - 1, W) == replay(Up - 1, A + 'OO'):
    raise AssertionError
if not kap(Up) < R:
    raise AssertionError
y0, y = (replay(U - 1, B0), replay(U - 1, B))
if not payments(y0)['rho'] < R <= payments(y)['rho']:
    raise AssertionError
if not payments(y)['odd_only'] is None:
    raise AssertionError
padded = {'negative_a': a, 'cycle_repetitions': 80, 'B0': B0, 'B_length': len(B), 'R': R, 'U': U, 'w': w, 'Q': kap(Up), 'payment_at_B0': payments(y0), 'payment_at_final_B': payments(y)}

def actual(n, length, multiplier, constant):
    word = ''
    for _ in range(length):
        if n % 2:
            n = (multiplier * n + constant) // 2
            word += 'O'
        else:
            n //= 2
            word += 'E'
    return {'value': n, 'word': word}
controls = []
for m, c in ((3, 1), (3, -1), (5, 1)):
    left, right = (actual(1664, 6, m, c), actual(176, 6, m, c))
    if not (left['value'] == right['value']) == (m == 3 and c == 1):
        raise AssertionError
    controls.append({'map': [m, c], 'original': left, 'incoming': right})
result = {'prefix_length_bound': 16, 'i_range': [1, 12], 'lifts_per_guard': 4, 'counts': dict(counts), 'examples': examples, 'literal_controls': controls, 'reverse_fixture': reverse, 'final_boundary_price_obstruction': padded}
(ROOT / 'adjacent_algebra.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
