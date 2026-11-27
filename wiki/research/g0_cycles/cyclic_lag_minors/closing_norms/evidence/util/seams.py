from support import require

"""An actual 01 transition supplies an index-controlled affine basis.

All arithmetic exact; the full class and paid endpoints are the declared inputs.
This is the wider homogeneous label image, not a graph-balanced subspace.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, floor
import json
import sys
from support import label_numerators, bits_to_word, DATA, OUTPUT, TEMPLATES
sys.set_int_max_str_digits(0)
OUT = OUTPUT
ASSETS = TEMPLATES.parent

def shortcut(w):
    return [b for a in w for b in [1] + [0] * (a - 1)]

def root_class(bits, left, right, mu=3, c=1):
    require(left <= 0 <= right, 'failed obligation: left <= 0 <= right')
    p, s = (1, 0)
    for j in range(right):
        if bits[j % len(bits)]:
            p, s = (mu * p, mu * s + c * (1 << j))
    u = 1 << right
    r2 = -s * pow(p, -1, u) % u if u > 1 else 0
    s = t = 0
    for j in range(-left):
        if bits[(left + j) % len(bits)]:
            s, t = (mu * s + c * (1 << j), t + 1)
    v = mu ** t
    r3 = s * pow(1 << -left, -1, v) % v if v > 1 else 0
    return (r2 + u * ((r3 - r2) * pow(u, -1, v) % v) if v > 1 else r2, u * v)

def rows(bits, left, right, mu, c):
    rs = {0: (F(1), F(0))}
    for j in range(right):
        a, b = rs[j]
        bit = bits[j % len(bits)]
        p = mu if bit else 1
        rs[j + 1] = (p * a / 2, (p * b + c * bit) / 2)
    for j in range(-1, left - 1, -1):
        a, b = rs[j + 1]
        bit = bits[j % len(bits)]
        p = mu if bit else 1
        rs[j] = (2 * a / p, (2 * b - c * bit) / p)
    return rs

def native(n, mu):
    n = abs(n)
    p = 1
    if n == 0:
        return 0
    for q in (2, mu):
        while n % q == 0:
            n //= q
            p *= q
    return p

def run(name, bits, mu, c, L, R, lo, hi, x=None):
    rs = rows(bits, L, R, mu, c)
    r, Q = root_class(bits, L, R, mu, c)
    i = min((j for j in range(L, R - 1) if bits[j % len(bits)] == 0 and bits[(j + 1) % len(bits)] == 1), key=lambda j: (abs(j + 1), j))
    a, b = rs[i + 1]
    U = tuple((rs[i + 1][j] - rs[i][j] for j in (0, 1)))
    V = tuple((rs[i + 2][j] - rs[i + 1][j] for j in (0, 1)))
    require(tuple(((mu - 2) * U[j] + 2 * V[j] for j in (0, 1))) == (0, c), 'failed obligation: tuple(((mu - 2) * U[j] + 2 * V[j] for j in (0, 1))) == (0, c)')
    require(tuple((-U[j] for j in (0, 1))) == (a, b), 'failed obligation: tuple((-U[j] for j in (0, 1))) == (a, b)')
    vecs = [tuple((P[0] * xx + P[1] for xx in (r, r + Q))) for P in (U, V)]
    require(all((x.denominator == 1 for v in vecs for x in v)), 'failed obligation: all((x.denominator == 1 for v in vecs for x in v))')
    det = vecs[0][0] * vecs[1][1] - vecs[0][1] * vecs[1][0]
    require(abs(det) == abs(c * a * Q / 2), 'failed obligation: abs(det) == abs(c * a * Q / 2)')
    J = abs(int(det)) // native(int(det), mu)
    require(J == abs(c) // native(c, mu), 'failed obligation: J == abs(c) // native(c, mu)')
    C = (F(mu - 2, c), F(2, c))
    X = ((-1 - b * C[0]) / a, -b * C[1] / a)
    require(tuple((X[0] * U[j] + X[1] * V[j] for j in (0, 1))) == (1, 0), 'failed obligation: tuple((X[0] * U[j] + X[1] * V[j] for j in (0, 1))) == (1, 0)')
    rleft = r + Q * floor((lo - r) / Q)
    class_empty = lo > rleft and hi < rleft + Q
    rec = {'name': name, 'mu': mu, 'forcing': str(c), 'window': [L, R], 'transition': i, 'pattern': '01', 'nonnative_index': str(J), 'class_empty': class_empty}
    if x is not None:
        require(x.denominator == 1 and (x - r) % Q == 0 and (lo < x < hi), 'failed obligation: x.denominator == 1 and (x - r) % Q == 0 and (lo < x < hi)')
        require(not class_empty, 'failed obligation: not class_empty')
    if class_empty and abs(c) == 1:
        A = tuple((X[j] - rleft * C[j] for j in (0, 1)))
        B = tuple(((rleft + Q) * C[j] - X[j] for j in (0, 1)))
        T = lcm(*(v.denominator for v in A + B))
        require(native(T, mu) == T, 'failed obligation: native(T, mu) == T')
        norms = []
        coeffs = []
        for uv in (A, B):
            uv = tuple((int(T * v) for v in uv))
            coeff = (-uv[0], uv[0] - uv[1], uv[1])
            require(sum(coeff) == 0, 'failed obligation: sum(coeff) == 0')
            P = tuple((sum((coeff[k] * rs[i + k][j] for k in range(3))) for j in (0, 1)))
            vals = [P[0] * xx + P[1] for xx in (r, r + Q)]
            g = gcd(*(int(v) for v in vals))
            require(native(g, mu) == T * Q, 'failed obligation: native(g, mu) == T * Q')
            bound = max((abs(P[0] * xx + P[1]) for xx in (lo, hi))) / (T * Q)
            require(bound < 1, 'failed obligation: bound < 1')
            norms.append(str(bound))
            coeffs.append([str(v) for v in coeff])
        rec.update({'native_lift': str(T), 'native_divisor': str(T * Q), 'actual_label_coefficients': coeffs, 'strict_bounds': norms, 'coefficient_bits': max((abs(int(v)).bit_length() for row in coeffs for v in row)), 'independent': True})
    return rec

def main():
    data = json.loads(DATA.read_text())
    templates = json.loads((ASSETS / 'shift_saturation.json').read_text())['sources']
    words = {n: w for n, w, mu, c in data['sources']}
    words.update({'long trial ' + str(r['trial']): r['word'] for r in data['long']})
    out = {'sources': [], 'controls': []}
    for rec in templates:
        w = words[rec['name']]
        s = rec['source_rotation']
        w = w[s:] + w[:s]
        L, R = rec['full_window']
        lo, hi = map(F, rec['paid_interval'])
        bits = shortcut(w)
        result = run(rec['name'], bits, 3, 1, L, R, lo, hi)
        D, ns = label_numerators(w)
        q = D // gcd(D, ns[0])
        x = F(q * ns[0], D)
        rq, Qq = root_class(bits, L, R, 3, q)
        rold, Qold = root_class(bits, L, R, 3, 1)
        require(Qq == Qold and (rq - q * rold) % Qq == 0, 'failed obligation: Qq == Qold and (rq - q * rold) % Qq == 0')
        cr = rows(bits, L, R, 3, q)
        i = result['transition']
        cleared = []
        for coeff in result['actual_label_coefficients']:
            coeff = list(map(int, coeff))
            P = tuple((sum((coeff[k] * cr[i + k][j] for k in range(3))) for j in (0, 1)))
            vals = [P[0] * xx + P[1] for xx in (rq, rq + Qq)]
            g = gcd(*(int(v) for v in vals))
            require(native(g, 3) == int(result['native_divisor']), "failed obligation: native(g, 3) == int(result['native_divisor'])")
            v = P[0] * x + P[1]
            require(v.denominator == 1 and v, 'failed obligation: v.denominator == 1 and v')
            n = abs(int(v)) // native(int(v), 3)
            require(n >= 1, 'failed obligation: n >= 1')
            cleared.append({'native_norm': str(n), 'value': str(v)})
        result['literal_clearing'] = {'q': str(q), 'forcing': str(q), 'class_is_qr_plus_QZ': True, 'native_divisor_unchanged': True, 'forms': cleared}
        out['sources'].append(result)
    controls = [(n, w, mu, c) for n, w, mu, c in data['sources'] if len(w) <= 10]
    controls += [('interleaving ' + str(i + 1), bits_to_word(list(map(int, b))), 3, 1) for i, b in enumerate(data['controls']['short_interleaved_words'])]
    h = data['controls']['high_control']
    controls += [('offset 5077565', bits_to_word(list(map(int, h['word']))), 3, h['c'])]
    for name, w, mu, c0 in controls:
        D, ns = label_numerators(w, mu, c0)
        q = D // gcd(D, ns[0])
        c = c0 * q
        x = F(ns[0] * q, D)
        bits = shortcut(w)
        if not any((b == 0 for b in bits)):
            out['controls'].append({'name': name, 'no_10_transition': True})
            continue
        for rec in templates:
            L, R = rec['full_window']
            L = min(L, -len(bits))
            R = max(R, len(bits) + 2)
            rr = run(name, bits, mu, c, L, R, x - F(1, 10), x + F(1, 10), x)
            rr['template'] = rec['name']
            out['controls'].append(rr)
    (OUT / 'transition_basis.json').write_text(json.dumps(out, indent=2) + '\n')
    print('TARGETS', [(r['name'], r['transition'], r['nonnative_index'], r['class_empty'], r['coefficient_bits']) for r in out['sources']])
    print('CONTROL CASES', len(out['controls']), 'strict pairs', sum((r.get('independent', False) for r in out['controls'])))
if __name__ == '__main__':
    main()
