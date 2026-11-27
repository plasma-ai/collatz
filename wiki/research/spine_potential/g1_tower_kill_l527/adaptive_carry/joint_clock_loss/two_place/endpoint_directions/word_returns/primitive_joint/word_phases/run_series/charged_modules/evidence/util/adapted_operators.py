"""Fully paid tests of an actual-ratio repair and a stronger defect repair.

The first repair uses exact local annihilators; it loses its source.
The stronger one extracts run defects against a reference ladder and
builds masked source determinants. These are new polynomials, rather than
row operations on the old determinant. Every prefix and the full content
are paid. A finite passing row does not imply a cofinal saving.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction as F
import itertools
import json
import math
import sys
HERE = Path(__file__).resolve().parent
from normalized_hankel import det, interpolate, value, shifted, uniform_valuation
sys.set_int_max_str_digits(0)

def arrays(runs, n, base=3, toll=1):
    S = T = 0
    aa, bb, ss, vv = ([], [], [], [])
    for j in range(2 * n - 1):
        S += runs[j]
        T = base ** runs[j] * T + toll * (1 << j + S - runs[0])
        aa.append(base ** S)
        bb.append(T)
        ss.append(S)
        vv.append(j + 1 + S + runs[j + 1] - runs[0])
    return (aa, bb, ss, vv)

def certificate(runs, n, labels, row_targets, base=3, toll=1):
    aa, bb, ss, vv = arrays(runs, n, base, toll)
    exps = [ss[i + n - 1] for i in range(n)]

    def mat(x):
        return [[aa[i + j] * x + bb[i + j] << exps[i] - ss[i + j] if row_targets is None or labels[i + j] == row_targets[i] else 0 for j in range(n)] for i in range(n)]
    pp = interpolate([det(mat(x)) for x in range(n + 1)])
    g = math.gcd(*pp)
    if not g:
        return dict(identically_zero=True)
    P = [x // g for x in pp]
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    require(value(P, n + 2) * g == det(mat(n + 2)), 'adapted_operators: value(P, n + 2) * g == det(mat(n + 2))')
    K = vv[-1] + 1
    r = ((1 << vv[-1]) - bb[-1]) * pow(aa[-1], -1, 1 << K) % (1 << K)
    nu, _ = uniform_valuation(P, r, K)
    H = sum(map(abs, P))
    shifts = shifted(P, r)
    signs = {1 if x > 0 else -1 for x in shifts if x}
    nz = value(P, r) != 0 and len(signs) == 1
    degree = len(P) - 1
    if nz:
        require(1 << nu <= H * r ** degree, 'adapted_operators: 1 << nu <= H * r ** degree')
    return dict(degree=degree, nu=nu, height=str(H), content=str(g), coefficients=list(map(str, P)), source_residue=str(r), K=K, nonzero_on_positive_source_class=nz, total_margin=nu - math.log2(H), margin_per_degree=(nu - math.log2(H)) / max(1, degree))

def operator_tests():
    out = []
    for name, runs in schedules().items():
        n = 4
        aa, bb, ss, _ = arrays(runs, n)
        for j in range(1, 2 * n - 1):
            q = F(3, 2) ** runs[j]
            require(F(aa[j], 1 << ss[j]) - q * F(aa[j - 1], 1 << ss[j - 1]) == 0, 'adapted_operators: F(aa[j], 1 << ss[j]) - q * F(aa[j - 1], 1 << ss[j - 1]) == 0')
            require(F(bb[j], 1 << ss[j]) - q * F(bb[j - 1], 1 << ss[j - 1]) == F(2) ** (j - runs[0]), 'adapted_operators: F(bb[j], 1 << ss[j]) - q * F(bb[j - 1], 1 << ss[j - 1]) == F(2) ** (j - runs[0])')
        toll_matrix = [[1 << i + j for j in range(n)] for i in range(n)]
        require(det(toll_matrix) == 0, 'adapted_operators: det(toll_matrix) == 0')
        for x in range(n + 2):
            A = [[aa[i + j] * x + bb[i + j] << ss[i + n - 1] - ss[i + j] for j in range(n)] for i in range(n)]
            B = [row[:] for row in A]
            denominators = 1
            for i in range(n - 1, 0, -1):
                q = F(3, 2) ** runs[i]
                denominators *= q.denominator
                B[i] = [q.denominator * A[i][j] - q.numerator * A[i - 1][j] for j in range(n)]
            require(det(B) == denominators * det(A), 'adapted_operators: det(B) == denominators * det(A)')
        out.append(dict(schedule=name, source_coefficient_after_exact_operator=0, exact_toll_hankel_rank=1, elementary_row_operation_invariant=True))
    return out

def schedules():
    return {'ladder': [4 + j for j in range(40)], 'single_defect': [4 + j + (j == 7) for j in range(40)], 'thue_morse_error': [4 + j + j.bit_count() % 2 for j in range(40)], 'mechanical_error': [4 + j + (3 * j % 7 >= 4) for j in range(40)], 'slow_sqrt': [4 + math.isqrt(j) for j in range(40)], 'p3_staircase': [4 + j // 3 for j in range(40)], 'p4_staircase': [4 + j // 4 for j in range(40)]}

def defect_tests():
    allrows, summaries = ([], [])
    for name, runs in schedules().items():
        labels = [(runs[j + 1] - (4 + j + 1)) % 2 for j in range(len(runs) - 1)]
        for n in (3, 4, 5, 6, 8):
            basic = certificate(runs, n, labels, None)
            targets = list(itertools.product((0, 1), repeat=n)) if n <= 6 else [(0,) * n, (1,) * n, tuple((i % 2 for i in range(n))), tuple((1 - i % 2 for i in range(n)))]
            kept = []
            for target in targets:
                row = certificate(runs, n, labels, target)
                row.update(schedule=name, n=n, row_targets=target)
                allrows.append(row)
                if row.get('nonzero_on_positive_source_class') and row.get('degree', 0) > 0:
                    kept.append(row)
            best = max(kept, key=lambda r: r['margin_per_degree']) if kept else None
            summary = dict(schedule=name, n=n, rows=len(targets), nonzero_certificates=len(kept), original_margin=basic.get('margin_per_degree'), best_margin=None if best is None else best['margin_per_degree'], best_targets=None if best is None else best['row_targets'])
            summaries.append(summary)
            print(summary, flush=True)
            (OUT / 'adapted_operators.json').write_text(json.dumps(dict(schedules=schedules(), operators=operator_tests_cache, actual_controls=actual_control_cache, summaries=summaries, masked_rows=allrows), indent=1))
    return summaries

def actual_controls():
    controls = []
    for seed, base, toll in ((7, 3, 1), (5, 3, -1), (1, 5, 1)):
        x = seed
        runs = []
        banks = []
        for _ in range(24):
            y = (base - 2) * x + toll
            require(y > 0, 'adapted_operators: y > 0')
            d = (y & -y).bit_length() - 1
            runs.append(d)
            banks.append(y >> d)
            for _ in range(d):
                require(x % 2, 'adapted_operators: x % 2')
                x = (base * x + toll) // 2
            require(x % 2 == 0, 'adapted_operators: x % 2 == 0')
            x //= 2
        for j in range(len(runs) - 1):
            require(banks[j + 1] << runs[j + 1] + 1 == base ** runs[j] * banks[j] + toll, 'adapted_operators: banks[j + 1] << runs[j + 1] + 1 == base ** runs[j] * banks[j] + toll')
        labels = [runs[j + 1] % 2 for j in range(len(runs) - 1)]
        nonzero = zeros = 0
        for n in (3, 4, 5, 6):
            for target in itertools.product((0, 1), repeat=n):
                r = certificate(runs, n, labels, target, base, toll)
                if r.get('identically_zero'):
                    zeros += 1
                    continue
                P = list(map(int, r['coefficients']))
                z = value(P, banks[0])
                require((banks[0] - int(r['source_residue'])) % (1 << r['K']) == 0, "adapted_operators: (banks[0] - int(r['source_residue'])) % (1 << r['K']) == 0")
                if z:
                    require(z % (1 << r['nu']) == 0, "adapted_operators: z % (1 << r['nu']) == 0")
                    require(1 << r['nu'] <= int(r['height']) * banks[0] ** r['degree'], "adapted_operators: 1 << r['nu'] <= int(r['height']) * banks[0] ** r['degree']")
                    nonzero += 1
                else:
                    require(not r['nonzero_on_positive_source_class'], "adapted_operators: not r['nonzero_on_positive_source_class']")
                    zeros += 1
        controls.append(dict(seed=seed, base=base, toll=toll, runs=runs, source_bank=banks[0], nonzero_values=nonzero, zero_values_or_polynomials=zeros))
    return controls
if __name__ == '__main__':
    operator_tests_cache = operator_tests()
    actual_control_cache = actual_controls()
    defect_tests()
