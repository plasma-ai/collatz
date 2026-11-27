"""Exact tests of repeated-word admission, carry bounds and valuation fuel.

This is scratch evidence. A composition test enumerates only the stated finite
alphabet and depths; it does not infer an all-word integer-height bound.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

def affine(word):
    p, q, b = (1, 1, 0)
    for bit in word:
        if bit == '1':
            p, b = (3 * p, 3 * b + q)
        q *= 2
    return (p, q, b)

def primitive(word):
    p, q, _ = affine(word)
    if p <= q:
        return False
    return all((affine(word[:j])[0] * q > p * 2 ** j for j in range(1, len(word))))

def literal(n, word):
    x = n
    for bit in word:
        if not (x > 0 and x % 2 == int(bit)):
            raise AssertionError('x > 0 and x % 2 == int(bit)')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    p, q, b = affine(word)
    if not q * x == p * n + b:
        raise AssertionError('q * x == p * n + b')
    return x

def first_endpoint(p, q, b):
    r = b * pow(q, -1, p) % p
    lower = (p + b + q - 1) // q
    z = r + max(0, (lower - r + p - 1) // p) * p
    n = (q * z - b) // p
    if not (n >= 1 and q * z - b == p * n):
        raise AssertionError('n >= 1 and q * z - b == p * n')
    if not z - p < lower:
        raise AssertionError('z - p < lower')
    return (n, z)

def primes_below_length(length):
    found = []

    def visit(rev, p, q):
        if p > q:
            word = rev[::-1]
            if not primitive(word):
                raise AssertionError('primitive(word)')
            found.append(word)
            return
        if len(rev) == length:
            return
        visit(rev + '0', p, 2 * q)
        visit(rev + '1', 3 * p, 2 * q)
    visit('', 1, 1)
    return sorted(found, key=lambda w: (len(w), w))

def repeat_tests(words):
    rows = []
    for word in words:
        p, q, b = affine(word)
        o = word.count('1')
        if not F(b, p) <= F(o, 3) <= F(p - 1, 6):
            raise AssertionError('F(b, p) <= F(o, 3) <= F(p - 1, 6)')
        for r in (1, 2, 3, 4, 8, 16, 32):
            pp, qq, bb = affine(word * r)
            n, z = first_endpoint(pp, qq, bb)
            if not literal(n, word * r) == z:
                raise AssertionError('literal(n, word * r) == z')
            terminal = (p - q) * z + b
            if not (terminal > 0 and terminal % p ** r == 0):
                raise AssertionError('terminal > 0 and terminal % p ** r == 0')
            if not (p - q) * z >= p ** r - b:
                raise AssertionError('(p - q) * z >= p ** r - b')
            if r >= 2:
                if not 6 * z > 5 * p ** (r - 1):
                    raise AssertionError('6 * z > 5 * p ** (r - 1)')
            if not 8 ** r <= 5 ** r * (z + 1):
                raise AssertionError('8 ** r <= 5 ** r * (z + 1)')
            rows.append({'word': word, 'r': r, 'source': str(n), 'endpoint': str(z), 'P': str(p), 'Q': str(q), 'B': str(b), 'terminal_quotient': str(terminal // p ** r)})
    return rows

def bounded_deficit_tests():
    rows = []
    for r in (1, 2, 4, 8, 16, 32, 64, 128):
        n, z = (8 ** r - 5, 9 ** r - 5)
        if not literal(n, '110' * r) == z:
            raise AssertionError("literal(n, '110' * r) == z")
        if not F(z + 5, n + 5) == F(9, 8) ** r:
            raise AssertionError('F(z + 5, n + 5) == F(9, 8) ** r')
        if not 8 ** r <= 5 ** r * (z + 1):
            raise AssertionError('8 ** r <= 5 ** r * (z + 1)')
        if not F(z + 1, n + 1) <= 2 * F(9, 8) ** r:
            raise AssertionError('F(z + 1, n + 1) <= 2 * F(9, 8) ** r')
        rows.append({'r': r, 'source': str(n), 'endpoint': str(z)})
    return rows

def val(x, p):
    if not x:
        raise AssertionError('x')
    x = abs(x)
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r

def charge(x):
    return F(val(x + 1, 3)) + F(val(x + 5, 3), 2) - F(val(x + 1, 2)) - F(val(x + 5, 2), 3)

def finite_bank_tests():
    rows = []
    for k in (6, 12, 24, 48, 96):
        n = 2 * 3 ** k - 5
        z = literal(n, '1')
        if not z == 3 ** (k + 1) - 7:
            raise AssertionError('z == 3 ** (k + 1) - 7')
        if not F(z + 1, n + 1) == F(3, 2):
            raise AssertionError('F(z + 1, n + 1) == F(3, 2)')
        delta = charge(z) - charge(n)
        if not delta == F(7, 3) - F(k, 2) < 0:
            raise AssertionError('delta == F(7, 3) - F(k, 2) < 0')
        rows.append({'family': 'erase_ternary_center', 'k': k, 'source': str(n), 'endpoint': str(z), 'valuation_increment': str(delta)})
        n = (2 ** (k + 1) - 11) // 3
        if not 3 * n == 2 ** (k + 1) - 11:
            raise AssertionError('3 * n == 2 ** (k + 1) - 11')
        z = literal(n, '1')
        if not z == 2 ** k - 5:
            raise AssertionError('z == 2 ** k - 5')
        if not F(z + 1, n + 1) == F(3, 2):
            raise AssertionError('F(z + 1, n + 1) == F(3, 2)')
        delta = charge(z) - charge(n)
        if not delta == F(8 - k, 3):
            raise AssertionError('delta == F(8 - k, 3)')
        if k >= 12:
            if not delta < 0:
                raise AssertionError('delta < 0')
        rows.append({'family': 'create_binary_center', 'k': k, 'source': str(n), 'endpoint': str(z), 'valuation_increment': str(delta)})
    return rows

def compositions(alphabet, max_depth):
    rows = []
    for depth in range(1, max_depth + 1):
        best = None
        counts = 0
        carry_max = F(0)
        for chain in product(alphabet, repeat=depth):
            word = ''.join(chain)
            p, q, b = affine(word)
            n, z = first_endpoint(p, q, b)
            if not literal(n, word) == z:
                raise AssertionError('literal(n, word) == z')
            if not 8 ** depth <= 5 ** depth * (z + 1):
                raise AssertionError('8 ** depth <= 5 ** depth * (z + 1)')
            carry_max = max(carry_max, F(b, p))
            counts += 1
            if best is None or z < best['endpoint']:
                best = {'endpoint': z, 'source': n, 'chain': list(chain), 'P': str(p), 'Q': str(q), 'B': str(b)}
        rows.append({'depth': depth, 'chains': counts, 'least_endpoint': best, 'largest_B_over_P': str(carry_max)})
    return rows

def repeated_blocks(alphabet):
    checked = 0
    for r in range(1, 5):
        for chain in product(alphabet, repeat=r):
            word = ''.join(chain)
            p, q, b = affine(word)
            if not (p >= 3 ** r and F(b, p) <= F(p - 1, 6)):
                raise AssertionError('p >= 3 ** r and F(b, p) <= F(p - 1, 6)')
            for s in (2, 3, 4):
                n, z = first_endpoint(*affine(word * s))
                if not literal(n, word * s) == z:
                    raise AssertionError('literal(n, word * s) == z')
                if not ((p - q) * z + b) % p ** s == 0:
                    raise AssertionError('((p - q) * z + b) % p ** s == 0')
                if not 6 * z > 5 * p ** (s - 1):
                    raise AssertionError('6 * z > 5 * p ** (s - 1)')
                if not 8 ** (r * s) <= 5 ** (r * s) * (z + 1):
                    raise AssertionError('8 ** (r * s) <= 5 ** (r * s) * (z + 1)')
                if not 25 * 3 ** (r * s) <= 36 * (z + 1) ** 2:
                    raise AssertionError('25 * 3 ** (r * s) <= 36 * (z + 1) ** 2')
                checked += 1
    return {'alphabet': alphabet, 'blocks_up_to_primitive_length': 4, 'repeat_counts': [2, 3, 4], 'exact_tests': checked}

def digit_features(n, base, k):
    digs = []
    while n:
        digs.append(n % base)
        n //= base
    digs = tuple(reversed(digs))
    counts = [0] * base ** k
    for j in range(len(digs) - k + 1):
        code = 0
        for e in digs[j:j + k]:
            code = base * code + e
        counts[code] += 1
    left, right = (digs[:k - 1], digs[-(k - 1):]) if k > 1 else ((), ())
    return (len(digs), left, right, tuple(counts))

def digit_collisions():
    rows = []
    inputs = json.loads((Path(__file__).resolve().parents[1] / 'assets/digit_collisions.json').read_text())
    for saved in inputs:
        item = {key: saved[key] for key in ('binary', 'ternary', 'n', 'z', 'u', 'o')}
        n, z, u = (item['n'], item['z'], item['u'])
        x = n
        bits = []
        for _ in range(u):
            bits.append(str(x % 2))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        word = ''.join(bits)
        if not (x == z and word.count('1') == item['o'] and primitive(word)):
            raise AssertionError("x == z and word.count('1') == item['o'] and primitive(word)")
        for base, depth in ((2, item['binary']), (3, item['ternary'])):
            for k in range(1, depth + 1):
                if not digit_features(n + 1, base, k) == digit_features(z + 1, base, k):
                    raise AssertionError('digit_features(n + 1, base, k) == digit_features(z + 1, base, k)')
        if not 5 * (z + 1) < 8 * (n + 1):
            raise AssertionError('5 * (z + 1) < 8 * (n + 1)')
        item['word'] = word
        item['shifted_height_ratio'] = str(F(z + 1, n + 1))
        rows.append(item)
    if not any((r['binary'] == 6 for r in rows)):
        raise AssertionError("any((r['binary'] == 6 for r in rows))")
    if not any((r['binary'] == 2 and r['ternary'] == 3 for r in rows)):
        raise AssertionError("any((r['binary'] == 2 and r['ternary'] == 3 for r in rows))")
    return rows

def avoider_in_primitive_letters():
    evid = Path(__file__).resolve().parents[3] / 'evidence'
    sys.path.insert(0, str(evid))
    from util.repetition import all_repeats
    witness = json.loads((evid / 'assets/repetition_avoider.json').read_text())
    choices = witness['choices']
    seq = tuple((e for bit in choices for e in (('1', '110') if bit == '1' else ('110', '1'))))
    if not len(seq) == 2048:
        raise AssertionError('len(seq) == 2048')
    word = ''.join(seq)
    m = int(witness['moving_source'])
    z = literal(m, word)
    if not 8 ** len(seq) <= 5 ** len(seq) * (z + 1):
        raise AssertionError('8 ** len(seq) <= 5 ** len(seq) * (z + 1)')
    p, q, b = affine(word)
    if not F(p, q) == F(27, 16) ** 1024:
        raise AssertionError('F(p, q) == F(27, 16) ** 1024')
    positions = [0]
    for part in seq:
        positions.append(positions[-1] + len(part))
    count = long_count = 0
    maximum = F(0)
    best = None
    for a, r, s in all_repeats(seq):
        count += 1
        first_bits = positions[a + r]
        if first_bits < 768:
            continue
        long_count += 1
        bbits = positions[a + r] - positions[a]
        t = (s - 1) * r
        N = a + s * r
        if not 6 * (s - 1) * bbits < first_bits:
            raise AssertionError('6 * (s - 1) * bbits < first_bits')
        if not first_bits <= 2 * (a + r) + 1:
            raise AssertionError('first_bits <= 2 * (a + r) + 1')
        if not 8 * t < 2 * N + 1:
            raise AssertionError('8 * t < 2 * N + 1')
        if F(t, N) > maximum:
            maximum = F(t, N)
            best = {'a': a, 'r': r, 's': s, 'N': N, 'first_bits': first_bits}
    return {'primitive_edges': len(seq), 'moving_source_bits': m.bit_length(), 'endpoint_bits': z.bit_length(), 'repeated_primitive_periods': count, 'first_copy_ends_after_cutoff': long_count, 'max_repeat_discount_fraction': str(maximum), 'at': best, 'infinite_source_ordinary': 'not asserted'}

def run():
    return {'repetition_tests': repeat_tests(primes_below_length(12)), 'bounded_deficit_family': bounded_deficit_tests(), 'finite_bank_counterexamples': finite_bank_tests(), 'finite_compositions': compositions(primes_below_length(6), 7), 'repeated_blocks': repeated_blocks(primes_below_length(6)), 'digit_feature_collisions': digit_collisions(), 'primitive_avoider': avoider_in_primitive_letters()}
