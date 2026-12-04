"""First tests for fixed-support substitution and one-source inverse lifts.
Checks finite residue coverage exactly; does not certify the asymptotic theorem.
"""
import json, math
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def wordval(w):
    return sum((int(c) << i for i, c in enumerate(w)))

def perm(w, q=3, mod=2):
    out = []
    for phase in range(2):
        for r in range(q):
            for s in range(mod):
                pp, rr, ss = (phase, r, s)
                for digit in map(int, w):
                    rr = (rr + digit * pow(2, pp, q)) % q
                    pp = (pp + 1) % 2
                    ss = (ss + digit) % mod
                out.append((pp, rr, ss))
    return out

def reach(B, q, t):
    mask = (1 << q) - 1
    bits = 1
    layers = [bits]
    p = 1 % q
    for _ in range(t):
        shifted = (bits << p | bits >> q - p) & mask if p else bits
        bits |= shifted
        layers.append(bits)
        p = p * B % q
    return layers

def recover(B, q, layers, r):
    chosen = []
    for j in range(len(layers) - 2, -1, -1):
        if layers[j] >> r & 1:
            chosen.append(0)
        else:
            chosen.append(1)
            r = (r - pow(B, j, q)) % q
            if not layers[j] >> r & 1:
                raise ValueError('Exact obligation failed: layers[j] >> r & 1')
    if not r == 0:
        raise ValueError('Exact obligation failed: r == 0')
    return chosen[::-1]

def S(n):
    x = 3 * n + 1
    k = (x & -x).bit_length() - 1
    return (x >> k, k)
out = {'collisions': [], 'coverage': [], 'paths': []}
for a, b in [('00', '11'), ('0000', '1111'), ('0011', '1100')]:
    out['collisions'].append({'a': a, 'b': b, 'difference': wordval(b) - wordval(a), 'same_TM': sum(map(int, a)) % 2 == sum(map(int, b)) % 2, 'same_residue_TM_permutation': perm(a) == perm(b)})
a, b = ('0000', '1111')
if not perm(a) == perm(b):
    raise ValueError('Exact obligation failed: perm(a) == perm(b)')
for B in [2, 4, 16]:
    for h in range(1, 10):
        q = 3 ** h
        t = 12 * h + 12
        layers = reach(B, q, t)
        if not layers[-1].bit_count() == q:
            raise ValueError('Exact obligation failed: layers[-1].bit_count() == q')
        first = next((i for i, bits in enumerate(layers) if bits.bit_count() == q))
        ell = 2
        power = 1
        while power < q:
            power *= B
            ell += 1
        contractions = 2 * B * B * (2 * h + 1)
        theorem_t = ell * contractions
        if not (q - 1) * (2 * B * B - 1) ** contractions < (2 * B * B) ** contractions:
            raise ValueError('Exact Fourier contraction threshold failed')
        for x in range(1, q):
            vals = [x * pow(B, j, q) % q for j in range(ell)]
            if not any((2 * B * min(v, q - v) >= q for v in vals)):
                raise ValueError('Exact obligation failed: any((2 * B * min(v, q - v) >= q for v in vals))')
        out['coverage'].append({'base': B, 'modulus': q, 'first_full_t': first, 'tested_t': t, 'analytic_sufficient_t': theorem_t})
for e in range(2, 11):
    q = 3 ** (e - 1)
    t = 12 * e + 12
    layers = reach(16, q, t)
    if not layers[-1].bit_count() == q:
        raise ValueError('Exact obligation failed: layers[-1].bit_count() == q')
    y0 = 3 + 2 ** (4 * t + 2)
    K = 2
    residue = (-pow(2, 1 - K, 3 ** e) - y0) % 3 ** e
    if not residue % 3 == 0:
        raise ValueError('Exact obligation failed: residue % 3 == 0')
    target = residue // 3 * pow(20, -1, q) % q
    choices = recover(16, q, layers, target)
    w = '11' + ''.join((b if bit else a for bit in choices)) + '1'
    y = wordval(w)
    if not y == y0 + 60 * sum((bit * 16 ** j for j, bit in enumerate(choices))):
        raise ValueError('Exact obligation failed: y == y0 + 60 * sum((bit * 16 ** j for j, bit in enumerate(choices)))')
    if not (y % 3 and y % 2 and (y.bit_length() == 4 * t + 3)):
        raise ValueError('Exact obligation failed: y % 3 and y % 2 and (y.bit_length() == 4 * t + 3)')
    if not (2 * y + 1) % 3 ** e == 0:
        raise ValueError('Exact obligation failed: (2 * y + 1) % 3 ** e == 0')
    u = (2 * y + 1) // 3 ** e
    n = 2 ** e * u - 1
    start = n
    x = n
    vals = []
    for i in range(e):
        x, k = S(x)
        vals.append(k)
        if i == 0 and n % 3 == 0:
            start = x
        if not (x % 3 and x % 2 and (x > 1)):
            raise ValueError('Exact obligation failed: x % 3 and x % 2 and (x > 1)')
    if not (x == y and vals == [1] * (e - 1) + [K]):
        raise ValueError('Exact obligation failed: x == y and vals == [1] * (e - 1) + [K]')
    if not start.bit_length() < y.bit_length():
        raise ValueError('Exact obligation failed: start.bit_length() < y.bit_length()')
    if not sum(map(int, w)) % 2 == 1:
        raise ValueError('Exact obligation failed: sum(map(int, w)) % 2 == 1')
    out['paths'].append({'e': e, 'block_count': t, 'K': K, 'source': str(start), 'target': str(y), 'source_bits': start.bit_length(), 'target_bits': y.bit_length(), 'odd_edges': e - (n % 3 == 0), 'valuations': vals})
(D / 'support_collision_test.json').write_text(json.dumps(out, indent=2) + '\n')
print({'support_collisions': out['collisions'], 'exact_coverage_cases': len(out['coverage']), 'literal_paths': len(out['paths']), 'max_residue_modulus': 3 ** 9, 'max_target_bits': max((r['target_bits'] for r in out['paths']))})
