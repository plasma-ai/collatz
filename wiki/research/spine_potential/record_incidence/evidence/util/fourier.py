from support import require
'Exact moment certificates for loss from absolute Fourier summation.'
from fractions import Fraction
import json
from pathlib import Path

def one_b_residue(n, i):
    d = 2 ** (n + 2)
    return -2 ** i * pow(3 ** (i + 2), -1, d) % d

def certify(n, indices, window):
    d = 2 ** (n + 2)
    points = [one_b_residue(n, i) for i in indices]
    pairs = sorted(((points[i] + points[j]) % d for i in range(len(points)) for j in range(i, len(points))))
    if len(pairs) > 1:
        sep = min([y - x for x, y in zip(pairs, pairs[1:])] + [pairs[0] + d - pairs[-1]])
    else:
        sep = d
    m = len(points)
    sufficient = sep > 2 * (window - 1)
    return {'n': n, 'indices': list(indices), 'm': m, 'modulus': d, 'Y': window, 'points': points, 'actual_unshifted_count': sum((1 <= r <= window for r in points)), 'pair_sum_circular_separation': sep, 'disjoint_pair_sum_intervals': sufficient, 'absolute_Fourier_majorant_squared_lower_bound': str(Fraction(3 * m * m * window * window, (2 * m - 1) * (2 * window * window + 1))) if m and sufficient else None}

def main():
    early = []
    stripped = []
    for n in [24, 32, 48, 64, 96, 128, 256, 512]:
        Y = 3 ** n // 2 ** n
        d = 2 ** (n + 2)
        m = n // 8
        require(d > 3 ** (m + 1) * (2 * Y + 1), 'd > 3 ** (m + 1) * (2 * Y + 1)')
        row = certify(n, range(m), Y)
        require(row['disjoint_pair_sum_intervals'], "row['disjoint_pair_sum_intervals']")
        require(row['actual_unshifted_count'] == 0, "row['actual_unshifted_count'] == 0")
        early.append(row)
        keep = [i for i in range(n) if 2 ** i <= Y and d <= 3 ** (i + 2) * (Y + 1)]
        stripped.append(certify(n, keep, Y))
    for n in range(24, 32):
        require(Fraction(2 ** (n + 2), 3 ** (n // 8 + 1)) > 2 * Fraction(3, 2) ** n + 1, 'Fraction(2 ** (n + 2), 3 ** (n // 8 + 1)) > 2 * Fraction(3, 2) ** n + 1')
    result = {'early_family': early, 'after_elementary_peeling': stripped, 'all_n_induction_ratio': str(Fraction(3 ** 9, 2 ** 16))}
    return result
