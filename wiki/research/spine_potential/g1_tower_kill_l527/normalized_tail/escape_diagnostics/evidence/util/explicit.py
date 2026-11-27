"""Finite exact nonvanishing/height tests for two consecutive reset forms and Padé."""
import json
from itertools import product
from math import gcd
from flint import fmpz_mat, fmpz_poly
from util.common import W as C, ck, CHECKER as check
from util.common import C as H3
from util.scalar import pade, form

def reset_forms(depth, count):
    odd, time, offset = (0, 0, 0)
    result = []
    for j in range(count):
        result.append((3 ** odd, offset, time))
        d = depth(j)
        offset = 3 ** d * offset + (1 << time)
        odd += d
        time += 1 + depth(j + 1)
    return result

def primitive(row):
    content = gcd(*row)
    if not content:
        return None
    row = [c // content for c in row]
    while len(row) > 1 and row[-1] == 0:
        row.pop()
    return (row, content)

def two_reset(label, depth, j, degree):
    forms = reset_forms(depth, j + 2)
    a, b, t = forms[j]
    aa, bb, tt = forms[j + 1]
    ck('full reset affine identity', aa == 3 ** depth(j) * a and bb == 3 ** depth(j) * b + (1 << t))
    f, g = (fmpz_poly([b, a]), fmpz_poly([bb, aa]))
    V = degree * tt
    rows = []
    for k in range(degree + 1):
        poly = f ** k * g ** (degree - k)
        w = k * t + (degree - k) * tt
        rows.append([int(poly[z]) << V - w for z in range(degree + 1)])
    B = fmpz_mat(rows)
    R, trans = B.lll(transform=True)
    ck('two-reset exact lattice transformation', trans * B == R and abs(int(trans.det())) == 1)
    primitive_rows = []
    for i in range(degree + 1):
        row = [int(R[i, z]) for z in range(degree + 1)]
        primitive_rows.append(primitive(row)[0])
    candidates = set()
    for coefficients in product(range(-3, 4), repeat=degree + 1):
        row = [sum((coefficients[i] * (primitive_rows[i][z] if z < len(primitive_rows[i]) else 0) for i in range(degree + 1))) for z in range(degree + 1)]
        item = primitive(row)
        if item and len(item[0]) > 1:
            p = item[0]
            if p[-1] < 0:
                p = [-c for c in p]
            candidates.add(tuple(p))
    maxH = max((sum(map(abs, row)).bit_length() for row in candidates))
    precision = max(V + 256, 2 * maxH + 256)
    bank = C.formal_seed(depth, precision)
    modulus = 1 << precision
    values = []
    for row in sorted(candidates):
        value = H3.evaluate(row, bank, modulus)
        ck('finite exact nonvanishing of tested primitive form', value != 0)
        val = C.v2(value)
        height = sum(map(abs, row)).bit_length()
        values.append(dict(H=height, V=val, margin=val - height, degree=len(row) - 1, positive_coefficients=all((c >= 0 for c in row)), coefficients=list(row)))
    best = max(values, key=lambda r: r['margin'])
    positive = [r for r in values if r['positive_coefficients']]
    positive_best = max(positive, key=lambda r: r['margin']) if positive else None

    def brief(row):
        return {k: v for k, v in row.items() if k != 'coefficients'} if row else None
    print(json.dumps(dict(test='two_reset', label=label, j=j, degree=degree, original_precision=V, time=t, next_time=tt, count=len(values), best=brief(best), positive_best=brief(positive_best), best_coefficients=best['coefficients'])), flush=True)

def pade_test(n, A=3):
    for l in (n - 1, n):
        pq = pade(l, n, A)
        ck('nonsingular tested Padé system', pq is not None)
        shifts = sorted(set(range(-2 * n, 2 * n + 1, max(1, n // 7))) | {n // 4, n // 3})
        results = [form(l, n, m, A, *pq) for m in shifts]
        ck('Padé all tested nonzero values', all((r.get('nonzero') for r in results)))
        best = max(results, key=lambda r: r['margin'])
        print(json.dumps(dict(test='pade', l=l, n=n, A=A, count=len(results), best=best)), flush=True)

def main():
    for label, depth in [('h3', lambda j: 1 + (j + 2) // 3), ('automatic', lambda j: 1 + j + j.bit_count() % 2)]:
        for j in (7, 14, 28, 56):
            for degree in (1, 2):
                two_reset(label, depth, j, degree)
    for n in (14, 28, 56):
        pade_test(n)
    pade_test(14, 5)
    return check.finish()
