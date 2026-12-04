"""Exact balanced-width content transitions and unit-index lift control.

Every family keeps one original for every width. Binary sources are finite.
No LLL length is treated as a lower bound.
"""
import functools
import json
import math
from pathlib import Path
import flint
from flatness_checks import binary, kernel, ternary
OUT = Path(__file__).resolve().parents[1] / 'output'

def egcd(a, b):
    oldr, r = (a, b)
    olds, s = (1, 0)
    oldt, t = (0, 1)
    while r:
        q = oldr // r
        oldr, r = (r, oldr - q * r)
        olds, s = (s, olds - q * s)
        oldt, t = (t, oldt - q * t)
    if oldr < 0:
        return (-oldr, -olds, -oldt)
    return (oldr, olds, oldt)

def linear_gcd(values):
    g = 0
    coeff = []
    for x in values:
        h, a, b = egcd(g, x)
        coeff = [a * c for c in coeff] + [b]
        g = h
    if not sum((x * c for x, c in zip(values, coeff))) == g:
        raise AssertionError('exact evidence check failed')
    return (g, coeff)

def family(eps, w, p, q):

    @functools.lru_cache(None)
    def K(m, d):
        return kernel(eps, m, d)[1]

    def source(m, d):
        vals = [sum((f[i] * w[i] for i in range(d + 1))) for f in K(m, d)]
        a = math.gcd(*vals) if vals else 0
        if not a % q ** m == 0:
            raise AssertionError('exact evidence check failed')
        return (a, vals)

    def extend(m, d):
        old, _ = source(m, d)
        L = K(m, d + 1)
        tau, c = linear_gcd([f[-1] for f in L])
        if tau:
            lift = [sum((c[j] * L[j][i] for j in range(len(L)))) for i in range(d + 2)]
            if not lift[-1] == tau:
                raise AssertionError('exact evidence check failed')
            sigma = sum((lift[i] * w[i] for i in range(d + 2)))
            H = sum(map(abs, lift))
        else:
            sigma = H = 0
        actual, _ = source(m, d + 1)
        if not actual == math.gcd(old, sigma):
            raise AssertionError('exact evidence check failed')
        return dict(m=m, d=d, old=old, new=actual, coordinate_index=tau, source_lift=sigma, lift_l1_upper=H)
    rows = []
    for m in range(2, 33):
        d = 2 * m
        a, source_values = source(m, d)
        heights = [sum(map(abs, f)) for f in K(m, d)]
        left = extend(m, d)
        right = extend(m, d + 1)
        mid, u = source(m, d + 2)
        v = [sum((f[i] * (eps[i + m] - eps[i]) for i in range(d + 3))) for f in K(m, d + 2)]
        gamma = math.gcd(*v) if v else 0
        minors = [u[i] * v[j] - u[j] * v[i] for i in range(len(u)) for j in range(i + 1, len(u))]
        D = math.gcd(*minors) if minors else 0
        U = [x // q ** m for x in u]
        F = [p ** m * x + y for x, y in zip(U, v)]
        if not all((x % q == 0 for x in F)):
            raise AssertionError('actual source residual congruence')
        V = [x // q for x in F]
        reduced_minors = [U[i] * V[j] - U[j] * V[i] for i in range(len(U)) for j in range(i + 1, len(U))]
        reduced_D = math.gcd(*reduced_minors) if reduced_minors else 0
        if not D == q ** (m + 1) * reduced_D:
            raise AssertionError('exact evidence check failed')
        nexta, _ = source(m + 1, d + 2)
        if not nexta == (mid if not gamma else D // gamma):
            raise AssertionError('exact evidence check failed')
        row = dict(m=m, d=d, a=a, extended=mid, next_a=nexta, c=a // q ** m, next_c=nexta // q ** (m + 1), extensions=[left, right], gamma=gamma, minor_gcd=D, normalized_minor_gcd=reduced_D)
        row.update(kernel_rank=len(heights), max_basis_l1_upper=max(heights), nonzero_source_basis_vectors=sum((x != 0 for x in source_values)), source_direction_l2_lower_floor=math.isqrt(q ** (2 * m) // sum((x * x for x in w[:d + 1]))) if a else None)
        if gamma:
            if not reduced_D == gamma * row['next_c']:
                raise AssertionError('exact evidence check failed')
        if a and mid and nexta:
            alpha = a // mid
            t = nexta // mid
            if not (a == alpha * mid and nexta == t * mid):
                raise AssertionError('exact evidence check failed')
            if not row['next_c'] * q * alpha == t * row['c']:
                raise AssertionError('exact evidence check failed')
            row.update(width_loss=alpha, row_gain=t)
        rows.append(row)
    return rows

def fibonacci_lift(m):
    eps = [0] * (m - 1) + [1] + [j % 2 for j in range(1, m)]
    M = flint.fmpz_mat([[eps[i + j] - eps[i] for i in range(m)] for j in range(1, m)])
    B = flint.fmpz_mat([[int(M[j, i]) for i in range(m - 1)] for j in range(m - 1)])
    if not abs(int(B.det())) == 1:
        raise AssertionError('exact evidence check failed')
    fib = [0, 1]
    for i in range(2, m + 1):
        fib.append(fib[-1] + fib[-2])
    z = [0] + [(-1) ** (i + 1) * fib[i] for i in range(1, m - 1)]
    f = z[::-1] + [1]
    if not M * flint.fmpz_mat([[x] for x in f]) == flint.fmpz_mat(m - 1, 1):
        raise AssertionError('exact evidence check failed')
    if not (math.gcd(*f) == 1 and sum(map(abs, f)) == fib[m]):
        raise AssertionError('exact evidence check failed')
    return dict(m=m, tape=eps, primitive_relation=f, coordinate_index=1, norm=fib[m])

def main():
    rows = []
    for b0 in (13, 106, 3 ** 8):
        eps, b, w = ternary(b0, 120)
        rows.append(dict(label='ternary_' + str(b0), p=4, q=3, b0=b0, eps=eps, records=family(eps, w, 4, 3)))
    prev = json.loads((OUT / 'flatness_checks.json').read_text())
    for fixture in prev['coherence_binary_finite']:
        eps, b, w = binary(fixture['tape'])
        rows.append(dict(label='finite_binary_' + fixture['label'], p=243, q=128, b0=b[0], eps=eps, records=family(eps, w, 243, 128)))
    fib = [fibonacci_lift(m) for m in (4, 8, 16, 32, 64, 128)]
    out = dict(families=rows, fibonacci_unit_lifts=fib)
    (OUT / 'balanced_width.json').write_text(json.dumps(out, indent=2) + '\n')
    for fam in rows:
        rr = fam['records']
        print(fam['label'], 'nonunit content scales:', [x['m'] for x in rr if x['c'] != 1], 'width loss scales:', [x['m'] for x in rr if x.get('width_loss') != 1], 'non-q row-gain scales:', [x['m'] for x in rr if x.get('row_gain') != fam['q']], flush=True)
    print('exact unit-index lift norms:', [(x['m'], x['norm']) for x in fib], flush=True)
if __name__ == '__main__':
    main()
