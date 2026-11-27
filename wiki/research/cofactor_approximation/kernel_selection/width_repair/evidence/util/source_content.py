"""Exact tests of the first-discrepancy divisibility and primitive repair.

Finite ordinary chains are kept separate from arbitrary binary test words.
No search result here certifies a uniform or infinite source statement.
"""
import json
import math
from fractions import Fraction as F
from pathlib import Path
import flint
from width_tools import kernel, matrix, value
OUT = Path(__file__).resolve().parents[1] / 'output/source_content.json'

def v2(n):
    if not n:
        raise AssertionError('exact obligation failed')
    n = abs(n)
    return (n & -n).bit_length() - 1

def actual_binary_prefix(eps):
    p, q = (243, 128)
    modulus = q ** len(eps)
    v0 = sum(((9 - e) * q ** j * pow(p, -j - 1, modulus) for j, e in enumerate(eps))) % modulus
    if not v0:
        v0 = modulus
    v = [v0]
    for e in eps:
        numerator = p * v[-1] - 9 + e
        if not numerator % q == 0:
            raise AssertionError('exact obligation failed')
        v.append(numerator // q)
    if not all((x > 0 for x in v)):
        raise AssertionError('exact obligation failed')
    x = 36 * v0 - 5
    for j, e in enumerate(eps):
        word = '1101110' if e else '1110110'
        for bit in word:
            if not x % 2 == int(bit):
                raise AssertionError('exact obligation failed')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        if not x == 36 * v[j + 1] - 5:
            raise AssertionError('exact obligation failed')
    return v

def clear_certificate(eps, m, f, j0, source=None, p=243, q=128):
    r = m - 1
    ell = len(f) - 1
    d = max(2 * m + 1, ell + j0 - 1)
    if not (j0 >= m and len(eps) >= d + m):
        raise AssertionError('exact obligation failed')
    s = [sum((x * eps[i + k] for k, x in enumerate(f))) for i in range(j0 + r)]
    t = s[0]
    if not all((x == t for x in s[:j0])):
        raise AssertionError('exact obligation failed')
    delta = [x - t for x in s[j0:]]
    a = delta[0]
    if not a:
        raise AssertionError('exact obligation failed')
    M = matrix(eps, m, d)
    out = []
    if source is not None:
        w = [source[i] + eps[i] for i in range(d + 1)]
        if not sum((f[i] * w[i] for i in range(ell + 1))) == 0:
            raise AssertionError('exact obligation failed')
        if not a % q == 0:
            raise AssertionError('exact obligation failed')
    for i in range(d + 1):
        c = [int(M[j, i]) for j in range(r)]
        beta = []
        for j in range(r):
            beta.append((F(c[j]) - sum((F(delta[j - k]) * beta[k] for k in range(j)))) / a)
        z = [a ** r * x for x in beta]
        if not all((x.denominator == 1 for x in z)):
            raise AssertionError('exact obligation failed')
        g = [a ** r * int(i == k) for k in range(d + 1)]
        for j, coef in enumerate(z, 1):
            for k, x in enumerate(f):
                g[j0 - j + k] -= int(coef) * x
        if not M * flint.fmpz_mat([[x] for x in g]) == flint.fmpz_mat(r, 1):
            raise AssertionError('exact obligation failed')
        content = math.gcd(*g)
        if not content:
            continue
        prim = [x // content for x in g]
        H = sum(map(abs, prim))
        row = {'i': i, 'content': content, 'primitive_l1': H, 'source_evaluation': None}
        if source is not None:
            N = sum((g[k] * w[k] for k in range(d + 1)))
            if not N == a ** r * w[i]:
                raise AssertionError('exact obligation failed')
            if not N // content % q ** m == 0:
                raise AssertionError('exact obligation failed')
            if not N % content == 0:
                raise AssertionError('exact obligation failed')
            row['source_evaluation'] = N // content
            if not H * max(map(abs, w)) >= abs(N // content) >= q ** m:
                raise AssertionError('exact obligation failed')
        if i == 0:
            if not g[0] == a ** r:
                raise AssertionError('exact obligation failed')
            row['first_coefficient'] = prim[0]
        out.append(row)
    return {'m': m, 'degree_f': ell, 'norm_f': sum(map(abs, f)), 'j0': j0, 'd': d, 'first_discrepancy': a, 'residuals': delta, 'residual_content': math.gcd(*delta), 'columns': out, 'polynomial': [[i, x] for i, x in enumerate(f) if x]}

def binary_pulse():
    rows = []
    for m in (4, 8, 12):
        eps = [0] * (4 * m + 5)
        eps[m + 1] = 1
        v = actual_binary_prefix(eps)
        b = [115 * x - 9 for x in v]
        f = [-243, 128]
        row = clear_certificate(eps, m, f, m, b)
        if not row['first_discrepancy'] == 128:
            raise AssertionError('exact obligation failed')
        if not row['residuals'][:2] == [128, -243]:
            raise AssertionError('exact obligation failed')
        if not row['residual_content'] == 1:
            raise AssertionError('exact obligation failed')
        increment = v[1] - v[0]
        if not b[0] + eps[0] == 128 * increment:
            raise AssertionError('exact obligation failed')
        row.update({'v0': v[0], 'v1_minus_v0': increment, 'increment_v2': v2(increment), 'tape': ''.join(map(str, eps)), 'literal_guard_replay': True})
        g0 = next((x for x in row['columns'] if x['i'] == 0))
        if not abs(g0['first_coefficient']) * 2 ** v2(increment) >= 128 ** (m - 1):
            raise AssertionError('exact obligation failed')
        rows.append(row)
        print(json.dumps({k: v for k, v in row.items() if k not in ('columns', 'v0', 'v1_minus_v0')}), flush=True)
    return rows

def ternary_traps():
    b = [106]
    eps = []
    for _ in range(250):
        e = -4 * b[-1] % 3
        eps.append(e)
        b.append((4 * b[-1] + e) // 3)
    rows = []
    for m in (12, 20, 28):
        d = 2 * m + 1
        M, K = kernel(eps, m, d)
        choices = []
        for f in K:
            if sum((f[i] * (b[i] + eps[i]) for i in range(d + 1))):
                continue
            ss = [sum((f[i] * eps[j + i] for i in range(d + 1))) for j in range(3 * m)]
            j0 = next((j for j, x in enumerate(ss) if x != ss[0]), None)
            if j0 is not None and j0 >= m:
                choices.append((sum(map(abs, f)), j0, f))
        if not choices:
            raise AssertionError('exact obligation failed')
        _, j0, f = min(choices)
        row = clear_certificate(eps, m, f, j0, b, p=4, q=3)
        row['b0'] = 106
        row['tape'] = eps[:row['d'] + m]
        rows.append(row)
        heights = [x['primitive_l1'] for x in row['columns']]
        print(json.dumps({'control': 'ternary', 'm': m, 'j0': j0, 'first_discrepancy': row['first_discrepancy'], 'residual_content': row['residual_content'], 'min_primitive': min(heights), 'max_primitive': max(heights)}), flush=True)
    return rows

def increment_runs():
    eps = [int(x) for x in '000011001011110100010101']
    v = actual_binary_prefix(eps)
    count = 0
    for i in range(len(eps)):
        for r in range(len(eps) - i):
            same = len(set(eps[i:i + r + 1])) == 1
            if not ((v[i + 1] - v[i]) % 128 ** r == 0) == same:
                raise AssertionError('exact obligation failed')
            count += 1
    return {'tape': ''.join(map(str, eps)), 'v0': v[0], 'checked_pairs': count}

def source_factor_control():
    eps = [int(x) for x in '111100000010110001']
    gamma = [-21884509439, -10950369203, -1940841847, 12838803096, 46344884148, 8292690286, 26805459550, 9230180655, -39356694626, -23297673840, 103093708, 36239570644, -14015085231]
    v0 = 389961010600340513669297705657816
    if not actual_binary_prefix(eps)[0] == v0:
        raise AssertionError('exact obligation failed')
    v = [v0]
    for e in eps:
        if not (243 * v[-1] - 9 + e) % 128 == 0:
            raise AssertionError('exact obligation failed')
        v.append((243 * v[-1] - 9 + e) // 128)
    columns = [sum((gamma[i] * eps[j + i] for i in range(13))) for j in range(6)]
    if not columns == [-35848908916] * 6:
        raise AssertionError('exact obligation failed')
    homogeneous = sum((x * 243 ** i * 128 ** (12 - i) for i, x in enumerate(gamma)))
    N = sum((x * (115 * v[i] - 9 + eps[i]) for i, x in enumerate(gamma)))
    if not (homogeneous == 1 and N == 0):
        raise AssertionError('exact obligation failed')
    x = 36 * v0 - 5
    steps = 0
    while x != 1 and steps < 1000:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        steps += 1
    if not (x == 1 and steps == 887):
        raise AssertionError('exact obligation failed')
    return {'source': 'L4292', 'v0': v0, 'tape': ''.join(map(str, eps)), 'gamma': gamma, 'column': columns[0], 'homogeneous': homogeneous, 'N': N, 'shortcut_steps_to_one': steps}

def main():
    result = {'binary_pulse': binary_pulse(), 'ternary_traps': ternary_traps(), 'increment_runs': increment_runs(), 'source_factor_control': source_factor_control()}
    OUT.write_text(json.dumps(result, indent=2) + '\n')
    print('complete', flush=True)
if __name__ == '__main__':
    main()
