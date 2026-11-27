"""First test: low-degree polynomial syzygies before q=8/9 specialization.

All coefficient equations have entries zero or one. The evaluated vectors
retain their complete primitive integer height; no polynomial-degree bound
is treated as an arithmetic coefficient-height theorem.
"""

import time
from flint import fmpz_mat, fmpq_mat
from checks import require
from rectangular import word, cumulative, primitive, matrix, kernel_basis


def span_index(rows, full):
    pivots = []
    for k in range(full.ncols()):
        cols = pivots + [k]
        a = fmpz_mat([[full[i, j] for j in cols] for i in range(full.nrows())])
        if a.rank() > len(pivots):
            pivots = cols
        if len(pivots) == full.nrows():
            break
    base = fmpq_mat([[full[i, k] for k in pivots] for i in range(full.nrows())])
    vals = fmpq_mat([[r[k] for k in pivots] for r in rows])
    coord = vals * base.inv()
    if any(
        (
            coord[i, j].denominator != 1
            for i in range(coord.nrows())
            for j in range(coord.ncols())
        )
    ):
        raise ValueError('Nonintegral coordinates in the saturated kernel')
    determinant = coord.det()
    if determinant.denominator != 1:
        raise ValueError('Nonintegral lattice index')
    index = abs(int(determinant))
    rem = index
    valuations = {}
    for p in (2, 3):
        v = 0
        while rem % p == 0:
            v += 1
            rem //= p
        valuations[str(p)] = v
    return {
        'bits': index.bit_length(),
        'v2': valuations['2'],
        'v3': valuations['3'],
        'core_bits': rem.bit_length(),
        'index_one': index == 1,
    }


def run(n, name, allspan=False):
    start = time.monotonic()
    M, d, L = (8 * n, 2 * n, 2 * n * n)
    bits = word(name, M + n + 100, M)
    C = cumulative(bits)
    exps = []
    for i in range(1, n + 1):
        e = [-k * i + k * (k + 1) // 2 + C[M + i - k] - C[M + i] for k in range(d + 1)]
        low = min(e)
        exps.append([v - low for v in e])
    heights = [L + max(e) + 1 for e in exps]
    N = (d + 1) * (L + 1)
    A = fmpz_mat(sum(heights), N)
    offset = 0
    for i, e in enumerate(exps):
        for k, ek in enumerate(e):
            for j in range(L + 1):
                A[offset + ek + j, k * (L + 1) + j] = 1
        offset += heights[i]
    K, nullity = A.nullspace()
    weights = [8**j * 9 ** (L - j) for j in range(L + 1)]
    candidates = []
    zero = 0
    for col in range(nullity):
        coeff = primitive([K[i, col] for i in range(N)])
        for e in exps:
            sums = [0] * (L + max(e) + 1)
            for k, ek in enumerate(e):
                for j in range(L + 1):
                    sums[ek + j] += coeff[k * (L + 1) + j]
            require(
                not any(sums),
                'Every polynomial relation satisfies its coefficient identities',
            )
        val = [
            sum((coeff[k * (L + 1) + j] * weights[j] for j in range(L + 1)))
            for k in range(d + 1)
        ]
        if not any(val):
            zero += 1
            continue
        r = primitive(val)
        candidates.append((max(map(abs, r)), r, coeff))
    candidates.sort(key=lambda row: row[0])
    selected = []
    original = matrix(bits, M, d, range(1, n + 1))
    for R, r, coeff in candidates:
        if fmpz_mat([row['r'] for row in selected] + [r]).rank() == len(selected):
            continue
        if any(
            (sum((int(original[i, k]) * r[k] for k in range(d + 1))) for i in range(n))
        ):
            raise ValueError('Specialized local equation failed')
        for e in exps:
            sums = [0] * (L + max(e) + 1)
            for k, ek in enumerate(e):
                for j in range(L + 1):
                    sums[ek + j] += coeff[k * (L + 1) + j]
            if any(sums):
                raise ValueError('Polynomial coefficient identity failed')
        selected.append(
            {
                'r': r,
                'polynomial_coefficients': coeff,
                'height_bits': R.bit_length(),
                'polynomial_height_bits': max(map(abs, coeff)).bit_length(),
                'loose_paid': R <= 3 ** (4 * n * n + 4 * n),
                'uniform_margin': 120 * n * n
                + 75 * n
                + 7
                - (5 * R * 3 ** (68 * n * n + 46 * n)).bit_length(),
            }
        )
        if len(selected) == n + 1:
            break
    reduced = []
    if selected:
        reduced_matrix = fmpz_mat([row['r'] for row in selected]).lll()
        if reduced_matrix.rank() != len(selected):
            raise ValueError('Reduced spanning family lost rank')
        for j in range(reduced_matrix.nrows()):
            r = primitive([reduced_matrix[j, k] for k in range(d + 1)])
            if any(
                (
                    sum((int(original[i, k]) * r[k] for k in range(d + 1)))
                    for i in range(n)
                )
            ):
                raise ValueError('Reduced specialized local equation failed')
            R = max(map(abs, r))
            reduced.append(
                {
                    'r': r,
                    'height_bits': R.bit_length(),
                    'loose_paid': R <= 3 ** (4 * n * n + 4 * n),
                    'uniform_margin': 120 * n * n
                    + 75 * n
                    + 7
                    - (5 * R * 3 ** (68 * n * n + 46 * n)).bit_length(),
                }
            )
    extra = {}
    if allspan and len(selected) == n + 1:
        full, _ = kernel_basis(original)
        hh = fmpz_mat([r for R, r, coeff in candidates]).hnf()
        nonzero = [
            [int(hh[i, k]) for k in range(hh.ncols())]
            for i in range(hh.nrows())
            if any((hh[i, k] for k in range(hh.ncols())))
        ]
        reduced_all = fmpz_mat(nonzero).lll()
        allrows = [
            primitive([reduced_all[i, k] for k in range(d + 1)])
            for i in range(reduced_all.nrows())
        ]
        if len(allrows) != n + 1 or original * fmpz_mat(
            allrows
        ).transpose() != fmpz_mat(n, n + 1):
            raise ValueError('All-polynomial-span kernel failure')
        maxnorm = max((abs(x) for row in allrows for x in row))
        extra = {
            'selected_span_index': span_index([row['r'] for row in selected], full),
            'reduced_span_index': span_index([row['r'] for row in reduced], full),
            'all_polynomial_span_index': span_index(allrows, full),
            'all_polynomial_span_bits': maxnorm.bit_length(),
            'all_polynomial_span_paid': maxnorm <= 3 ** (4 * n * n + 4 * n),
            'all_polynomial_span_margin': 120 * n * n
            + 75 * n
            + 7
            - (5 * maxnorm * 3 ** (68 * n * n + 46 * n)).bit_length(),
            'all_polynomial_span_rows': allrows,
        }
    return {
        'class': name,
        'n': n,
        'M': M,
        'd': d,
        'degree': L,
        'rows': A.nrows(),
        'columns': A.ncols(),
        'nullity': nullity,
        'zero_specializations': zero,
        'evaluated_span_rank': len(selected),
        'max_selected_bits': max((row['height_bits'] for row in selected), default=0),
        'max_polynomial_bits': max(
            (row['polynomial_height_bits'] for row in selected), default=0
        ),
        'all_selected_paid': all((row['loose_paid'] for row in selected)),
        'min_selected_margin': min(
            (row['uniform_margin'] for row in selected), default=0
        ),
        'max_reduced_bits': max((row['height_bits'] for row in reduced), default=0),
        'min_reduced_margin': min(
            (row['uniform_margin'] for row in reduced), default=0
        ),
        'all_reduced_paid': all((row['loose_paid'] for row in reduced)),
        'selected': selected,
        'reduced': reduced,
        'seconds': round(time.monotonic() - start, 3),
        **extra,
    }
