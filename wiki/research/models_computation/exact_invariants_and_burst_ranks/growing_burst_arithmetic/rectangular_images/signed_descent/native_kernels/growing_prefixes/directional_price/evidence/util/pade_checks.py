"""Exact source-preserving Padé, rational-point and congruence-arc checks.
"""
import json
import os
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import log2, gcd
from functools import reduce
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
from flint import fmpz_mat, ctx
ctx.threads = 1
from ge_checks import realizer, replay, debruijn, native
from util.checks import need

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))

def kernel(matrix):
    """A saturated integral kernel, then LLL; verify the unimodular source."""
    mat = fmpz_mat(matrix)
    h, u = mat.transpose().hnf(transform=True)
    need(h == u * mat.transpose() and abs(u.det()) == 1, 'h == u * mat.transpose() and abs(u.det()) == 1')
    rank = mat.rank()
    rows = [[int(u[j, i]) for i in range(u.ncols())] for j in range(h.nrows()) if all((h[j, k] == 0 for k in range(h.ncols())))]
    need(len(rows) == mat.ncols() - rank, 'len(rows) == mat.ncols() - rank')
    basis = fmpz_mat(rows)
    reduced, change = basis.lll(transform=True)
    need(reduced == change * basis and abs(change.det()) == 1,
         'LLL preserves the full saturated integer kernel')
    rows = [[int(reduced[j, i]) for i in range(reduced.ncols())] for j in range(reduced.nrows())]
    need(all((dot(a, row) == 0 for a in rows for row in matrix)), 'all((dot(a, row) == 0 for a in rows for row in matrix))')
    need(fmpz_mat(rows).rank() == len(rows), 'fmpz_mat(rows).rank() == len(rows)')
    return rows

def ceiling_binary(p, q, y0, count):
    y, bits, states = (y0, [], [y0])
    for _ in range(count):
        bit = -y % q
        need(bit in (0, 1), 'bit in (0, 1)')
        need((p * y + (p - q) * bit) % q == 0, '(p * y + (p - q) * bit) % q == 0')
        y = (p * y + (p - q) * bit) // q
        bits.append(bit)
        states.append(y)
    return (bits, states)

def pade(p, q, y0, word, n):
    m = 7 * n // 4 + 1
    need(len(word) >= m, 'len(word) >= m')
    r = p - q
    actual_word, states = ceiling_binary(p, q, y0, m + 1)
    need(actual_word[:m] == list(word[:m]), 'actual_word[:m] == list(word[:m])')
    rows = [[word[k - i] for i in range(n + 1)] for k in range(n + 1, m)]
    kb = kernel(rows)
    powers = [p ** (n - i) * q ** i for i in range(n + 1)]
    value_row = [p * y0 * powers[i] + r * sum((word[j - i] * powers[j] for j in range(i, n + 1))) for i in range(n + 1)]
    need(value_row == [q ** (n + 1) * states[n + 1 - i] for i in range(n + 1)], 'value_row == [q ** (n + 1) * states[n + 1 - i] for i in range(n + 1)]')
    weight_sum = sum(value_row)
    general_weight_bound = F(p ** (n + 1) * (y0 + 1), 1 - F(q, p))
    need(weight_sum <= general_weight_bound, 'weight_sum <= general_weight_bound')
    certs = []
    for a in kb:
        b = [sum((a[i] * word[k - i] for i in range(k + 1))) for k in range(n + 1)]
        av, bv = (dot(a, powers), dot(b, powers))
        value = p * y0 * av + r * bv
        if (p, q) == (243, 128):
            original = (36 * y0 - 251) // 115
            need(115 * original == 36 * y0 - 251, '115 * original == 36 * y0 - 251')
            need(36 * value == p * (115 * original + 251) * av + 36 * r * bv, '36 * value == p * (115 * original + 251) * av + 36 * r * bv')
        height = max(map(abs, a))
        need(value == dot(a, value_row), 'value == dot(a, value_row)')
        bound = height * weight_sum
        need(value % q ** m == 0, 'value % q ** m == 0')
        need(abs(value) <= bound, 'abs(value) <= bound')
        if value:
            need(bound >= q ** m, 'bound >= q ** m')
        else:
            numerator = [p * y0 * a[i] + r * b[i] for i in range(n + 1)]
            rem = list(numerator)
            quotient = [0] * n
            for k in range(n, 0, -1):
                need(rem[k] % p == 0, 'rem[k] % p == 0')
                quotient[k - 1] = rem[k] // p
                rem[k] = 0
                rem[k - 1] += q * quotient[k - 1]
            need(rem == [0] * (n + 1), 'rem == [0] * (n + 1)')
            for k in range(m):
                coeff = sum((a[i] * states[k - i + 1] for i in range(min(k, n) + 1)))
                coeff += quotient[k] if k < n else 0
                need(coeff == 0, 'coeff == 0')
        certs.append(dict(a=a, b=b, height=height, source_value=str(value), source_direction=bool(value), eval_A=str(F(av, p ** n)), bound_log2=log2(bound), conductor_log2=m * log2(q)))
    useful = [x for x in certs if x['source_direction']]
    content = reduce(gcd, (int(x['source_value']) for x in certs))
    need(content == q**m, 'exact conductor-normalized primitive source image')
    if (p, q, y0) == (3, 2, 1):
        expected = {32: (9, 4, 19), 64: (17, 16, 360),
                    128: (33, 39, 602797), 256: (65, 171, 1161899025559)}
        dimension, zero_height, nonzero_height = expected[n]
        need(len(kb) == dimension and len(useful) == 1,
             'ceiling-control source direction and kernel dimension')
        need(max(x['height'] for x in certs if not x['source_direction']) == zero_height,
             'reported largest zero-direction basis height')
        need(useful[0]['height'] == nonzero_height,
             'reported computed nonzero-direction basis height')
    else:
        need(len(kb) == {16: 5, 32: 9}[n] and len(useful) == len(kb),
             'native finite fixture kernel and nonzero source directions')
        need(min(x['height'] for x in certs) == {16: 1, 32: 4}[n],
             'reported native fixture basis height')
    out = dict(p=p, q=q, y0=str(y0), N=n, M=m, dimension=len(kb), zero_direction_rows=len(kb) - len(useful), useful_rows=len(useful), min_height=min((x['height'] for x in certs)), min_useful_height=min((x['height'] for x in useful), default=None), conductor_lower_log2=m * log2(q) - log2(weight_sum), source_weight_sum=str(weight_sum), image_content=str(reduce(gcd, (int(x['source_value']) for x in certs))), rows=certs)
    print(f'Padé p/q={p}/{q}, N={n}: dimension {len(kb)}, '
          f'useful rows {len(useful)}, source image gcd=q^M.', flush=True)
    return out

def series_product(a, b, length):
    out = [0] * length
    for i, x in enumerate(a):
        for j, y in enumerate(b[:length - i]):
            out[i + j] += x * y
    return out

def hermite(p, q, y0, word, n, degree, order):
    need(len(word) >= order, 'len(word) >= order')
    powers = [[1] + [0] * (order - 1)]
    for _ in range(degree):
        powers.append(series_product(powers[-1], word[:order], order))
    labels = [(h, i) for h in range(degree + 1) for i in range(n + 1)]
    mat = [[powers[h][k - i] if k >= i else 0 for h, i in labels] for k in range(order)]
    r = p - q
    functional = [p ** (n - i) * q ** i * (-p * y0) ** h * r ** (degree - h) for h, i in labels]
    rank = fmpz_mat(mat).rank()
    joint_rank = fmpz_mat(mat + [functional]).rank()
    kb = kernel(mat)
    nonzero = []
    for row in kb:
        val = dot(row, functional)
        need(val % q ** order == 0, 'val % q ** order == 0')
        if val:
            nonzero.append((max(map(abs, row)), val))
    out = dict(p=p, q=q, y0=str(y0), N=n, D=degree, M=order, coefficient_dimension=len(labels), constraint_rank=rank, kernel_dimension=len(kb), point_rank=joint_rank - rank, zero_point_rows=len(kb) - len(nonzero), nonzero_point_rows=len(nonzero), least_nonzero_height=min((h for h, v in nonzero), default=None))
    if (p, q, y0) == (3, 2, 1):
        dimension, height = {2: (7, 10), 4: (13, 4871),
                             10: (19, 14344021162822974)}[degree]
        need(len(kb) == dimension and len(nonzero) == 1 and nonzero[0][0] == height,
             'reported Hermite ceiling-control dimension and computed direction')
    else:
        need(rank == 37 and len(kb) == 18 and joint_rank == rank+1,
             'reported native Hermite constraint and point-functional ranks')
    print(f'Hermite p/q={p}/{q}, N={n}, D={degree}, M={order}: '
          f'kernel dimension {len(kb)}, point rank {joint_rank-rank}.', flush=True)
    return out

def geometry_and_sign_tests():

    def covering_arc(h):
        a = F(h, 115 * 243)
        if a >= 1:
            return F(1)
        segments = []
        for left in (F(17 * h % 115, 115), F(79 * h % 115, 115) - a):
            left %= 1
            right = left + a
            if right <= 1:
                segments.append((left, right))
            else:
                segments.extend(((left, F(1)), (F(0), right - 1)))
        segments.sort()
        merged = []
        for left, right in segments:
            if merged and left <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
            else:
                merged.append((left, right))
        gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
        gaps.append(1 + merged[0][0] - merged[-1][1])
        return 1 - max(gaps)
    widths = {h: covering_arc(h) for h in range(1, 245)}
    need(all((width > F(1, 243) for width in widths.values())), 'all((width > F(1, 243) for width in widths.values()))')
    need(widths[13] == F(1, 115) and widths[115] == F(2, 243), 'widths[13] == F(1, 115) and widths[115] == F(2, 243)')
    signs = []
    for word in ((0, 1), (1, 0)):
        y0 = realizer(word)
        ys = replay(y0, word)
        det = ys[0] * ys[2] - ys[1] ** 2
        need((det > 0) == (word == (0, 1)) and det != 0, '(det > 0) == (word == (0, 1)) and det != 0')
        signs.append(dict(word=word, y0=str(y0), determinant=str(det)))
    return dict(tested_multipliers=len(widths), sample_hull_widths={str(h): str(widths[h]) for h in (1, 13, 114, 115, 116)}, native_positive_hankel_signs=signs)

def main():
    summary = {}
    p, q, r = (243, 128, 115)
    lam, width = (F(q, p), F(13, r * p))
    arc_cases = 0
    for word in product((0, 1), repeat=6):
        y0 = realizer(word)
        ys = replay(y0, word)
        tail = F(r, p) * lam / (1 - lam ** 2)
        c = F(y0) + F(r, p) * sum((e * lam ** j for j, e in enumerate(word))) + lam ** 6 * tail
        hvalues = []
        for j, e in enumerate(word):
            nearest = (ys[j] + e) // q
            need((13 * nearest - 106 - e) % r == 0, '(13 * nearest - 106 - e) % r == 0')
            h = (13 * nearest - 106 - e) // r
            hvalues.append(h)
            frac = 13 * c / (q * r) * F(p, q) ** j - h
            if e == 0:
                need(F(106, r) < frac < F(106, r) + width, 'F(106, r) < frac < F(106, r) + width')
            else:
                need(F(107, r) - width < frac < F(107, r), 'F(107, r) - width < frac < F(107, r)')
        need(all((q * hvalues[j + 1] - p * hvalues[j] == 106 + 2 * word[j] - word[j + 1] for j in range(5))), 'all((q * hvalues[j + 1] - p * hvalues[j] == 106 + 2 * word[j] - word[j + 1] for j in range(5)))')
        arc_cases += 1
    summary['two_arc_cases'] = arc_cases
    summary['two_arc_width_each'] = str(width)
    summary['two_arc_total_width'] = str(2 * width)
    summary['two_arc_hull_width'] = str(F(1, r))
    word = debruijn(6)
    y0 = realizer(word)
    original = (36 * y0 - 251) // 115
    need(115 * original == 36 * y0 - 251 and original > 0, '115 * original == 36 * y0 - 251 and original > 0')
    actual = native(original, 7 * len(word))
    expected = [v for bit in word for v in ((1, 1, 0, 1, 1, 1, 0) if bit else (1, 1, 1, 0, 1, 1, 0))]
    need(actual[4] == expected, 'actual[4] == expected')
    summary['fixed_GE_fixture'] = dict(y0=str(y0), original=str(original), length=len(word), word=''.join(map(str, word)), full_native_parities_checked=True)
    summary['pade_GE'] = [pade(p, q, y0, word, n) for n in (16, 32)]
    word32, ys32 = ceiling_binary(3, 2, 1, 500)
    summary['pade_U_3_2'] = [pade(3, 2, 1, word32, n) for n in (32, 64, 128, 256)]
    summary['hermite_U_3_2'] = [hermite(3, 2, 1, word32, n, d, m) for n, d, m in ((8, 2, 20), (8, 4, 32), (8, 10, 80))]
    summary['hermite_GE'] = [hermite(p, q, y0, word, 4, 10, 44)]
    need(p * F(q, p) - q == 0, 'p * F(q, p) - q == 0')
    need(r * -F(p * y0, r) + p * y0 == 0, 'r * -F(p * y0, r) + p * y0 == 0')
    summary['point_ideal_generators'] = ['243*z-128', f'115*w+{p * y0}']
    n, d = (4, 10)
    labels = [(h, i) for h in range(d + 1) for i in range(n + 1)]
    point = [F(q, p) ** i * (-F(p * y0, r)) ** h for h, i in labels]
    ideal = []
    for h in range(d + 1):
        for i in range(n):
            row = [0] * len(labels)
            row[labels.index((h, i))] = -q
            row[labels.index((h, i + 1))] = p
            ideal.append(row)
    for h in range(d):
        row = [0] * len(labels)
        row[labels.index((h, 0))] = p * y0
        row[labels.index((h + 1, 0))] = r
        ideal.append(row)
    need(all((dot(row, point) == 0 for row in ideal)), 'all((dot(row, point) == 0 for row in ideal))')
    need(fmpz_mat(ideal).rank() == len(labels) - 1, 'fmpz_mat(ideal).rank() == len(labels) - 1')
    summary['point_ideal_rank'] = len(labels) - 1
    summary['total_coefficient_dimension'] = len(labels)
    summary['geometry_and_signs'] = geometry_and_sign_tests()
    return summary
