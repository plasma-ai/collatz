"""Exact first tests for width freedom and partial-span separation.

Computed kernel bases certify rational spanning only, after exact checks.
Their largest norms are upper bounds, never lower bounds for successive minima.
"""
import itertools
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
import flint
OUT = Path(__file__).resolve().parents[1] / 'output/width_tools.json'

def matrix(eps, m, d):
    return flint.fmpz_mat([[eps[i + j] - eps[i] for i in range(d + 1)] for j in range(1, m)])

def kernel(eps, m, d):
    M = matrix(eps, m, d)
    n = d + 1
    scale = 2 ** max(200, 4 * m * math.ceil(math.log2(m + 1)))
    rows = [[int(i == k) for k in range(n)] + [scale * int(M[j, i]) for j in range(m - 1)] for i in range(n)]
    B = flint.fmpz_mat(rows).lll()
    K = [[int(B[i, j]) for j in range(n)] for i in range(n) if all((B[i, n + j] == 0 for j in range(m - 1)))]
    if not len(K) == n - M.rank():
        raise AssertionError('exact obligation failed')
    if not flint.fmpz_mat(K).rank() == len(K):
        raise AssertionError('exact obligation failed')
    if not all((M * flint.fmpz_mat([[x] for x in g]) == flint.fmpz_mat(m - 1, 1) for g in K)):
        raise AssertionError('exact obligation failed')
    return (M, K)

def value(g, p=243, q=128):
    d = len(g) - 1
    return F(sum((x * p ** i * q ** (d - i) for i, x in enumerate(g))), q ** d)

def useful(g, m, p=243, q=128, source_floor=106, amplitude=1):
    H = sum(map(abs, g))
    return source_floor * abs(value(g, p, q)) * p ** m > amplitude * H * q ** m

def defect_certificate(a, tail, t=None):
    m = len(a)
    t = 3 * m if t is None else t
    if not t >= 2 * m - 1:
        raise AssertionError('exact obligation failed')
    d = max(2 * m + 1, t - 1)
    eps = [a[i % m] for i in range(t)]
    eps += [1 - a[t % m]] + list(tail)
    if not len(eps) >= d + m:
        raise AssertionError('exact obligation failed')
    M = matrix(eps, m, d)
    s = eps[t] - a[t % m]
    delta = [eps[t + j] - a[(t + j) % m] for j in range(m - 1)]
    inv = [s]
    for j in range(1, m - 1):
        inv.append(-s * sum((delta[k] * inv[j - k] for k in range(1, j + 1))))
        if not abs(inv[-1]) <= 2 ** (j - 1):
            raise AssertionError('exact obligation failed')
    rels = []
    for i in range(d + 1):
        c = [int(M[j, i]) for j in range(m - 1)]
        beta = [sum((inv[j - k] * c[k] for k in range(j + 1))) for j in range(m - 1)]
        if not sum(map(abs, beta)) <= 2 ** (m - 1) - 1:
            raise AssertionError('exact obligation failed')
        g = [int(i == k) for k in range(d + 1)]
        for j, b in enumerate(beta, 1):
            g[t - j] -= b
            g[t - j - m] += b
        if not M * flint.fmpz_mat([[x] for x in g]) == flint.fmpz_mat(m - 1, 1):
            raise AssertionError('exact obligation failed')
        if not sum(map(abs, g)) <= 2 ** m - 1:
            raise AssertionError('exact obligation failed')
        rels.append(g)
    if not M.rank() == m - 1:
        raise AssertionError('exact obligation failed')
    if not flint.fmpz_mat(rels).rank() == d - m + 2:
        raise AssertionError('exact obligation failed')
    return max((sum(map(abs, g)) for g in rels))

def check_defects():
    count = 0
    maxima = {}
    for m in range(2, 6):
        top = 0
        for a in itertools.product((0, 1), repeat=m):
            for tail in itertools.product((0, 1), repeat=m - 1):
                top = max(top, defect_certificate(a, tail))
                count += 1
        maxima[m] = top
    rng = random.Random(76521)
    rows = []
    for m in (8, 16, 24, 40, 64):
        for t in (2 * m - 1, 2 * m + 1, 3 * m):
            a = [rng.randrange(2) for _ in range(m)]
            tail = [rng.randrange(2) for _ in range(max(2 * m + 1, t) + m - t - 1)]
            top = defect_certificate(a, tail, t)
            rows.append({'m': m, 'first_defect': t, 'max_l1': top, 'period_bits': ''.join(map(str, a)), 'post_defect_tail': ''.join(map(str, tail)), 'bound': 2 ** m - 1})
    return {'exhaustive_cases': count, 'exhaustive_maxima': maxima, 'larger_cases': rows}

def lfsr(k, L):
    taps = {4: (0, 1), 5: (0, 2), 6: (0, 1), 7: (0, 1), 8: (0, 2, 3, 4)}[k]
    w = [1] + [0] * (k - 1)
    seen = {tuple(w): 0}
    period = None
    while len(w) < max(L, 2 ** k + k + 1):
        i = len(w) - k
        w.append(sum((w[i + j] for j in taps)) % 2)
        state = tuple(w[-k:])
        j = len(w) - k
        if period is None and state in seen:
            if not seen[state] == 0:
                raise AssertionError('exact obligation failed')
            period = j
        seen.setdefault(state, j)
    if not period == 2 ** k - 1:
        raise AssertionError('exact obligation failed')
    f = [0] * (k + 1)
    f[k] = 1
    for j in taps:
        f[j] = 1
    h = [0] * (k + 2)
    for j, x in enumerate(f):
        h[j] ^= x
        h[j + 1] ^= x
    return (w[:L], h, period)

def diagnostic(eps, m, widths, name):
    row = {'name': name, 'm': m, 'tape': ''.join(map(str, eps)), 'widths': []}
    for d in widths:
        M, K = kernel(eps, m, d)
        good = [g for g in K if useful(g, m)]
        if not good:
            raise AssertionError('exact obligation failed')
        g = min(good, key=lambda x: sum(map(abs, x)))
        row['widths'].append({'d': d, 'rank_M': M.rank(), 'rank_kernel': len(K), 'max_l1_upper': max((sum(map(abs, x)) for x in K)), 'useful_l1_upper': sum(map(abs, g)), 'selector': [[i, x] for i, x in enumerate(g) if x]})
    print(json.dumps({'name': name, 'm': m, 'widths': row['widths']}), flush=True)
    return row

def families():
    rows = []
    rng = random.Random(928372)
    for m in (24, 40, 64):
        L = 4 * m
        widths = (2 * m + 1, 5 * m // 2, 3 * m)
        a = [rng.randrange(2) for _ in range(m)]
        fam = {}
        for k in (2, 5, m // 3):
            fam[f'phase_slip_{k}'] = [a[(i + i // k) % m] for i in range(L)]
        fam['period_change'] = [a[i % m] if i < 2 * m else a[i % (m - 1)] for i in range(L)]
        fam['two_markers'] = [a[i % m] for i in range(L)]
        fam['two_markers'][m] ^= 1
        fam['two_markers'][2 * m + m // 2] ^= 1
        fam['repeated_defects'] = [a[i % m] for i in range(L)]
        for i in range(m, L, max(2, m // 5)):
            fam['repeated_defects'][i] ^= 1
        for name, eps in fam.items():
            rows.append(diagnostic(eps, m, widths, name))
        k = {24: 6, 40: 7, 64: 8}[m]
        eps, h, per = lfsr(k, L)
        for j in range(L - len(h) + 1):
            if not sum((h[i] * eps[j + i] for i in range(len(h)))) % 2 == 0:
                raise AssertionError('exact obligation failed')
        row = diagnostic(eps, m, widths, 'mod2_recurrence')
        row['mod2_annihilator'] = h
        row['period'] = per
        for d in widths:
            M = matrix(eps, m, d)
            lam = h[1:] + [0] * (m - len(h))
            if not (len(lam) == m - 1 and any(lam)):
                raise AssertionError('exact obligation failed')
            if not all((sum((lam[j] * int(M[j, i]) for j in range(m - 1))) % 2 == 0 for i in range(d + 1))):
                raise AssertionError('exact obligation failed')
            if not M.rank() == m - 1:
                raise AssertionError('exact obligation failed')
        rows.append(row)
    return rows

def ternary_extract():
    p, q = (4, 3)
    b = [1]
    eps = []
    for _ in range(180):
        e = -p * b[-1] % q
        eps.append(e)
        b.append((p * b[-1] + e) // q)
    rows = []
    for m in (20, 28, 36):
        ds = (2 * m + 1, 5 * m // 2, 3 * m)
        budget = F(q ** m, 1) / (3 * F(p, q) ** (3 * m) + 2)
        prev_S = None
        for d in ds:
            M, K = kernel(eps, m, d)
            short = [g for g in K if sum(map(abs, g)) < budget]
            w = [b[i] + eps[i] for i in range(d + 1)]
            if not all((sum((g[i] * w[i] for i in range(d + 1))) == 0 for g in short)):
                raise AssertionError('exact obligation failed')
            S = flint.fmpq_mat(short)
            extra = len(K) - len(short)
            row = {'m': m, 'd': d, 'fixed_budget': str(budget), 'computed_short_rank': len(short), 'kernel_rank': len(K), 'missing_directions_upper': extra, 'w_outside_rowspace': flint.fmpz_mat(M.tolist() + [w]).rank() > M.rank()}
            if short:
                _, nz = S.rref()
                Z, nullity = flint.fmpz_mat(short).nullspace()
                ann = [[int(Z[i, j]) for i in range(d + 1)] for j in range(nullity)]
                prim = []
                for z in ann:
                    g = math.gcd(*z)
                    prim.append([x // g for x in z])
                red = flint.fmpz_mat(prim).lll()
                zz = [list(map(int, r)) for r in red.tolist() if flint.fmpz_mat(M.tolist() + [r]).rank() > M.rank()]
                z = min(zz, key=lambda r: max(map(abs, r)))
                row['extracted_vector'] = z
                row['extracted_height'] = max(map(abs, z))
                row['defects_4_3'] = [3 * z[i + 1] - 4 * z[i] for i in range(d)]
            if prev_S is not None:
                padded = [g + [0] * (d + 1 - len(g)) for g in prev_S]
                if not all((sum((g[i] * w[i] for i in range(d + 1))) == 0 for g in padded)):
                    raise AssertionError('exact obligation failed')
                row['previous_short_vectors_still_trapped'] = True
            prev_S = short
            rows.append(row)
            print(json.dumps({k: v for k, v in row.items() if k not in ('extracted_vector', 'defects_4_3')}), flush=True)
    return rows

def residual_certificate(eps, m, f, j0):
    """First nonzero discrepancy gives a rational spanning certificate."""
    r = m - 1
    ell = len(f) - 1
    if not j0 >= r:
        raise AssertionError('exact obligation failed')
    d = max(2 * m + 1, ell + j0 - 1)
    if not len(eps) >= d + m:
        raise AssertionError('exact obligation failed')
    ss = [sum((x * eps[i + k] for k, x in enumerate(f))) for i in range(j0 + r)]
    t = ss[0]
    if not all((x == t for x in ss[:j0])):
        raise AssertionError('exact obligation failed')
    a = ss[j0] - t
    if not a:
        raise AssertionError('exact obligation failed')
    A = abs(a)
    B = max((abs(x - t) for x in ss[j0:]))
    Fnorm = sum(map(abs, f))
    bound = A ** r + Fnorm * r * (A + B) ** (r - 1)
    M = matrix(eps, m, d)
    rels = []
    for i in range(d + 1):
        c = [int(M[j, i]) for j in range(r)]
        beta = []
        for j in range(r):
            beta.append((F(c[j]) - sum((F(ss[j0 + j - k] - t) * beta[k] for k in range(j)))) / a)
        z = [a ** r * x for x in beta]
        if not all((x.denominator == 1 for x in z)):
            raise AssertionError('exact obligation failed')
        g = [a ** r * int(i == k) for k in range(d + 1)]
        for j, coef in enumerate(z, 1):
            for k, x in enumerate(f):
                g[j0 - j + k] -= int(coef) * x
        if not M * flint.fmpz_mat([[x] for x in g]) == flint.fmpz_mat(r, 1):
            raise AssertionError('exact obligation failed')
        if not sum(map(abs, g)) <= bound:
            raise AssertionError('exact obligation failed')
        rels.append(g)
    if not M.rank() == r:
        raise AssertionError('exact obligation failed')
    if not flint.fmpz_mat(rels).rank() == d - r + 1:
        raise AssertionError('exact obligation failed')
    return {'m': m, 'degree_f': ell, 'norm_f': Fnorm, 'first_discrepancy': j0, 'constant_column': t, 'd': d, 'leading_discrepancy': a, 'residual_bound': B, 'height_bound': bound, 'max_actual_height': max((sum(map(abs, g)) for g in rels))}

def residual_tests():
    rows = []
    rng = random.Random(84171)
    for m in (8, 16, 24, 40):
        a = [rng.randrange(2) for _ in range(m)]
        for k in (1, m // 2, m - 1):
            eps = [a[i % m] for i in range(6 * m)]
            eps[m] ^= 1
            eps[2 * m + k] ^= 1
            sigma = (1 - 2 * a[0]) * (1 - 2 * a[k])
            Q = [0] * (m + 1)
            Q[0] = 1
            for j in range((m - 1) // k + 1):
                Q[m - j * k] = sigma ** j
            f = Q + [0] * m
            for j, x in enumerate(Q):
                f[j + m] -= x
            while f and f[-1] == 0:
                f.pop()
            ss = [sum((x * eps[j + i] for i, x in enumerate(f))) for j in range(3 * m)]
            j0 = next((j for j, x in enumerate(ss) if x))
            row = residual_certificate(eps, m, f, j0)
            row['phase'] = k
            row['period_bits'] = ''.join(map(str, a))
            row['polynomial'] = [[i, x] for i, x in enumerate(f) if x]
            if not (row['residual_bound'] <= 2 and row['d'] < 5 * m):
                raise AssertionError('exact obligation failed')
            rows.append(row)
            print(json.dumps(row), flush=True)
    for m, k in ((6, 2), (9, 3)):
        a = [0] * m
        a[k] = 1
        eps = [a[i % m] for i in range(6 * m)]
        eps[m] ^= 1
        eps[2 * m + k] ^= 1
        Q = [0] * (m + 1)
        Q[0] = 1
        for j in range((m - 1) // k + 1):
            Q[m - j * k] = (-1) ** j
        f = Q + [0] * m
        for j, x in enumerate(Q):
            f[j + m] -= x
        row = residual_certificate(eps, m, f, m)
        if not row['leading_discrepancy'] == 2:
            raise AssertionError('exact obligation failed')
        row.update({'phase': k, 'period_bits': ''.join(map(str, a)), 'polynomial': [[i, x] for i, x in enumerate(f) if x], 'test': 'nonunit leading discrepancy'})
        rows.append(row)
        print(json.dumps(row), flush=True)
    m = 8
    a = [1, 0, 0, 1, 0, 1, 1, 0]
    eps = [a[i % m] for i in range(6 * m)]
    eps[3 * m] ^= 1
    f = [1] * m
    row = residual_certificate(eps, m, f, 2 * m + 1)
    if not row['constant_column'] == 4:
        raise AssertionError('exact obligation failed')
    row.update({'period_bits': ''.join(map(str, a)), 'first_defect': 3 * m, 'polynomial': [[i, 1] for i in range(m)], 'test': 'nonzero constant column'})
    rows.append(row)
    print(json.dumps(row), flush=True)
    return rows

def main():
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    result = json.loads(OUT.read_text()) if OUT.exists() else {}
    jobs = {'defects': check_defects, 'families': families, 'extract': ternary_extract, 'residuals': residual_tests}
    for name, job in jobs.items():
        if mode in ('all', name):
            result[name] = job()
            OUT.write_text(json.dumps(result, indent=2) + '\n')
            print('completed', name, flush=True)
if __name__ == '__main__':
    main()
