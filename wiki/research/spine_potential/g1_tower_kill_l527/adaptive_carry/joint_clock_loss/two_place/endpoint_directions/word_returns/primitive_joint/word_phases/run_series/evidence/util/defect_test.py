"""Bounded word defects and the exact rank toll of one run change."""
from checks import OUT, ROOT, require
from fractions import Fraction as F
from pathlib import Path
import json, math, random
from normalized_hankel import det, test
from sparse_positive import arrays

def rank_toll(n):
    L = n - 1
    r = [3 + j for j in range(2 * n + 2)]
    rp = r[:]
    rp[L] += 1
    A, B, ss, V = arrays(r)
    Ap, Bp, sp, Vp = arrays(rp)
    base = [[F(A[i + j] * 7 + B[i + j], 1 << ss[i + j]) for j in range(n)] for i in range(n)]
    pert = [[F(Ap[i + j] * 7 + Bp[i + j], 1 << sp[i + j]) for j in range(n)] for i in range(n)]
    diff = [[pert[i][j] - base[i][j] for j in range(n)] for i in range(n)]
    E = F(1, 2) * F(A[L - 1] * 7 + B[L - 1], A[L - 1])
    for i in range(n):
        for j in range(n):
            expected = E * F(A[i + j], 1 << ss[i + j]) if i + j >= L else 0
            require(diff[i][j] == expected, 'defect_test: diff[i][j] == expected')
    denominator = math.lcm(*(x.denominator for row in diff for x in row))
    determinant = F(det([[int(x * denominator) for x in row] for row in diff]), denominator ** n)
    expected = (-1) ** (n * (n - 1) // 2) * (E * F(A[L], 1 << ss[L])) ** n
    require(determinant == expected and determinant != 0, 'defect_test: determinant == expected and determinant != 0')
    return {'n': n, 'defect_at': L, 'exact_rank': n, 'base': test(r, n), 'single_defect': test(rp, n)}

def main():
    out = {'single_defects': [], 'bounded_defects': []}
    for n in (2, 4, 6, 8, 12, 16, 24):
        row = rank_toll(n)
        out['single_defects'].append(row)
        print('single', n, row['base']['margin_per_degree'], row['single_defect']['margin_per_degree'], flush=True)
    R = random.Random(473)
    T = 100
    e = [R.randrange(2) for j in range(T)]
    e[0] = 0
    th = [j.bit_count() % 2 for j in range(T)]
    periodic = [j % 2 for j in range(T)]
    mech = [math.isqrt(2 * (j + 1) ** 2) - math.isqrt(2 * j * j) - 1 for j in range(T)]
    require(all((x in (0, 1) for x in mech)), 'defect_test: all((x in (0, 1) for x in mech))')
    for name, err in (('random binary depth error', e), ('Thue-Morse depth error', th), ('periodic binary depth error', periodic), ('mechanical depth error', mech)):
        runs = [3 + j + err[j] for j in range(T)]
        for n in (4, 8, 12, 16, 24):
            row = {'name': name, 'n': n, 'depths': runs[:2 * n], **test(runs, n)}
            out['bounded_defects'].append(row)
            print(name, n, row['margin_per_degree'], row['coefficient_content_v3'], flush=True)
    (OUT / 'defect_test.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
