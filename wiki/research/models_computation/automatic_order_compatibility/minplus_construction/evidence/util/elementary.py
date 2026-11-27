"""Exact scope counterexamples and literal-block calibrations."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
OUT = Path(__file__).resolve().parent

def t(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2

def digits(n, base):
    out = []
    while n:
        n, d = divmod(n, base)
        out.append(d)
    return out[::-1] or [0]

def affine(word, a=3, b=1):
    A, B, C = (1, 1, 0)
    for p in word:
        if p == '1':
            A, C = (a * A, a * C + b * B)
        B *= 2
    return (A, B, C)

def valuation(n, p):
    if not n:
        return 10 ** 6
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s

def depth(n, rho):
    return valuation(n * rho.denominator - rho.numerator, 2)

def rank(n, centres, mode):
    ds = tuple((depth(n, q) for q in centres))
    return (max(ds), n) if mode == 'max' else ds + (n,)

def shadow_tests():
    words = ['1', '110', '1101', '11101', '1110110', '011']
    centres = [F(C, B - A) for A, B, C in map(affine, words)]
    out = {'words': words, 'centres': list(map(str, centres))}
    for mode in ['max', 'lex']:
        bad = [n for n in range(2, 10001) if rank(n, centres, mode) <= rank(t(n), centres, mode)]
        out[mode] = {'failures_through_10000': len(bad), 'first': [[n, t(n), rank(n, centres, mode), rank(t(n), centres, mode)] for n in bad[:8]]}
    exchange = []
    for word, rho in zip(words, centres):
        l, k = (len(word), word.count('1'))
        period = 1
        while ((2 ** period - 1) * rho).denominator != 1:
            period += 1
        for multiplier in [1, 2, 4]:
            M = period * multiplier + 2 * l * period
            x = int(2 ** M * (1 - rho) + rho)
            if not F(x) == 2 ** M * (1 - rho) + rho:
                raise ValueError('Exact elementary obligation failed')
            count = M // l
            y = x
            for p in word * count:
                if not (y > 1 and y % 2 == int(p)):
                    raise ValueError('Exact elementary obligation failed')
                y = t(y)
            expected = 3 ** (k * count) * F(2) ** (M - l * count) * (1 - rho) + rho
            if not y == expected:
                raise ValueError('Exact elementary obligation failed')
            if not (F(y) - rho).numerator % 3 ** (k * count) == 0:
                raise ValueError('Exact elementary obligation failed')
            exchange.append({'word': word, 'M': M, 'blocks': count, 'max_pass': rank(x, centres, 'max') > rank(y, centres, 'max'), 'lex_pass': rank(x, centres, 'lex') > rank(y, centres, 'lex')})
    out['exchange'] = exchange
    cycles = {(3, -1): [[5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]], (5, 1): [[13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]]}
    controls = []
    for (a, b), cs in cycles.items():
        rhos = [F(C, B - A) for A, B, C in [affine(w, a, b) for w in words]]
        for cyc in cs:
            if not [t(n, a, b) for n in cyc] == cyc[1:] + cyc[:1]:
                raise ValueError('Exact elementary obligation failed')
            bad = [(n, t(n, a, b)) for n in cyc if rank(n, rhos, 'max') <= rank(t(n, a, b), rhos, 'max')]
            if not bad:
                raise ValueError('Exact elementary obligation failed')
            controls.append({'a': a, 'b': b, 'cycle': cyc, 'centres': list(map(str, rhos)), 'rejected_edges': bad})
    out['controls'] = controls
    root = next((p for p in OUT.parents if (p / 'pyproject.toml').exists()))
    owner = root / 'wiki/research/models_computation/automatic_order_compatibility'
    fixtures = json.loads((owner / 'ternary_evidence/assets/block_witnesses.json').read_text())
    calibrated = []
    for row in fixtures['calibrations']:
        x = row['n']
        path = [x]
        for p in row['word']:
            if not (x > 1 and x % 2 == (p == 'O')):
                raise ValueError('Exact elementary obligation failed')
            x = t(x)
            path.append(x)
        if not x == row['end']:
            raise ValueError('Exact elementary obligation failed')
        failures = {}
        for mode in ['max', 'lex']:
            bad = [(a, b) for j, a in enumerate(path) for b in path[j + 1:] if rank(a, centres, mode) <= rank(b, centres, mode)]
            failures[mode] = {'count': len(bad), 'first': bad[:1]}
        calibrated.append({'source': row['n'], 'word': row['word'], 'end': row['end'], 'compulsory_comparison_failures': failures})
    if not len(calibrated) == 7:
        raise ValueError('Exact elementary obligation failed')
    out['outside_calibrations'] = calibrated
    return out

def max_repeat(ds, word):
    width = len(word)
    best = 0
    for start in range(len(ds)):
        pos = start
        while tuple(ds[pos:pos + width]) == word:
            pos += width
        best = max(best, (pos - start) // width)
    return best

def features(n):
    ds = digits(n, 3)
    patterns = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
    out = [len(ds)] + [ds.count(d) for d in range(3)]
    out += [max_repeat(ds, p) for p in patterns]
    for d in range(3):
        pre = next((j for j, x in enumerate(ds) if x != d), len(ds))
        suf = next((j for j, x in enumerate(reversed(ds)) if x != d), len(ds))
        out += [pre, suf]
    out += [int(n % 2), n % 8]
    return out

def run_tests():
    failures = {}
    weak_failures = {}
    collision = None
    for n in range(2, 20001):
        if n % 3 == 0:
            continue
        m = t(n)
        fn, fm = (features(n), features(m))
        for label, idx in [('max0', 4), ('max1', 5), ('max2', 6), ('max01', 7), ('max02', 8), ('max12', 10)]:
            if fn[idx] <= fm[idx] and label not in failures:
                failures[label] = [n, m, fn[idx], fm[idx]]
            if fn[0] - fn[idx] <= fm[0] - fm[idx] and 'complement_' + label not in failures:
                failures['complement_' + label] = [n, m, fn[0] - fn[idx], fm[0] - fm[idx]]
            if m > 1 and fn[idx] < fm[idx] and (label not in weak_failures):
                weak_failures[label] = [n, m, fn[idx], fm[idx]]
            if m > 1 and fn[0] - fn[idx] < fm[0] - fm[idx] and ('complement_' + label not in weak_failures):
                weak_failures['complement_' + label] = [n, m, fn[0] - fn[idx], fm[0] - fm[idx]]
        if collision is None and fn == fm:
            collision = [n, m, fn]
    exchange = []
    for N in [10, 20, 40, 80, 160]:
        x, y = (2 ** (N + 1) - 1, 2 * 3 ** N - 1)
        ds, es = (digits(x, 3), digits(y, 3))
        if not len(ds) < N:
            raise ValueError('Exact elementary obligation failed')
        if not max_repeat(es, (2,)) >= N:
            raise ValueError('Exact elementary obligation failed')
        exchange.append({'N': N, 'source_length': len(ds), 'target_length': len(es), 'source_max2': max_repeat(ds, (2,)), 'target_max2': max_repeat(es, (2,))})
    return {'first_strict_failures': failures, 'first_nonterminal_weak_failures': weak_failures, 'feature_collision': collision, 'exchange': exchange}

def elementary_tests():
    masked = []
    for k in [2, 4, 8, 16, 32]:
        n = 2 * (2 ** k - 1)

        def rank_floor(m):
            return (m.bit_length(), m % 2 * m.bit_length())
        a, b = (rank_floor(n), rank_floor(n // 2))
        if not a > b:
            raise ValueError('Exact elementary obligation failed')
        delta = tuple((x - y for x, y in zip(a, b)))
        if not delta == (1, -k):
            raise ValueError('Exact elementary obligation failed')
        masked.append([k, n, n // 2, delta])
    rho = F(-5)
    h = 1
    blocks = 3
    ell = 3
    odd = 2
    M0 = 8
    M = blocks * ell + M0
    x = 2 ** M * (h - rho) + rho
    y = 3 ** (blocks * odd) * 2 ** M0 * (h - rho) + rho
    r = int(x) % 2 ** M0
    qx, qy = (int(x) // 2 ** M0, int(y) // 2 ** M0)
    advanced = int(3 ** (blocks * odd) * (h - rho) + rho)
    if not qy != advanced:
        raise ValueError('Exact elementary obligation failed')
    return {'masked_lex_cycle': masked, 'binary_tail_correction': {'rho': str(rho), 'h': h, 'blocks': blocks, 'M0': M0, 'x': int(x), 'y': int(y), 'common_residue': r, 'actual_tails': [qx, qy], 'incorrect_target_tail': advanced}}
