"""Exact cyclic gap lattice, unit sign-bracket obstruction, and source-block edits."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from util.arithmetic import require
from util.global_seams import get_cycle, report
from util.lattice_regions import region
from util.pair_graph import step
from util.seam_words import data, trace


def determinant(matrix):
    """Exact fraction-free elimination, with row swaps."""
    a = [list(row) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for j in range(n - 1):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                num = a[i][k] * a[j][j] - a[i][j] * a[j][k]
                require(num % prev == 0, 'exact Bareiss quotient')
                a[i][k] = num // prev
            a[i][j] = 0
        prev = a[j][j]
    return sign * a[-1][-1]


def matrix_for(blocks):
    n = len(blocks)
    out = [[0] * n for _ in range(n)]
    for i, (a, b, q) in enumerate(blocks):
        out[i][i] -= a
        out[i][(i + 1) % n] += q
    return out


def lattice_test():
    # The actual source55 schedule, with deletion represented as an output
    # identity. Its source labels at successive boundaries are all integers.
    source = get_cycle(209, 55)
    target = get_cycle(65, 55)
    ins = [target[(2 + j) % len(target)] % 2 for j in range(12)]
    blocks = [data([1], s=55), data([1], s=55), data(ins, s=55), (1, 0, 1)]
    nlabels = [source[0], source[1], source[2], source[2]]
    xlabels = [65, 125, 215, 65]
    gaps = [n - x for n, x in zip(nlabels, xlabels)]
    mat = matrix_for(blocks)
    rhs = [
        blocks[i][2] * nlabels[(i + 1) % 4] - blocks[i][0] * nlabels[i] - blocks[i][1]
        for i in range(4)
    ]
    require(
        [sum(row[j] * gaps[j] for j in range(4)) for row in mat] == rhs,
        'source relative cyclic integer system',
    )
    require(
        [sum(row[j] * xlabels[j] for j in range(4)) for row in mat]
        == [b for a, b, q in blocks],
        'translated output system',
    )
    require(abs(determinant(mat)) == 9823, 'one odd closure index')
    minor_a = [[mat[i][j] for j in range(3)] for i in range(3)]
    minor_q = [[mat[i][j] for j in range(1, 4)] for i in range(3)]
    da, dq = determinant(minor_a), determinant(minor_q)
    require(
        (abs(da), abs(dq)) == (6561, 16384) and gcd(da, dq) == 1,
        'coprime codimension-one minors; cyclic Smith quotient',
    )
    report(
        'cyclic_gap_lattice',
        {
            'matrix': mat,
            'rhs': rhs,
            'gaps': gaps,
            'output_labels': xlabels,
            'determinant': determinant(mat),
            'coprime_minors': [da, dq],
        },
    )
    # Independent small words/block cuts, including identities, signs and
    # arbitrary integer source-relative origins. Translation must be exact.
    checks = 0
    for m, s in ((3, 1), (3, -1), (5, 1), (3, 13)):
        for bits in range(1, 1 << 7):
            word = [(bits >> j) & 1 for j in range(7)]
            for cut in range(1, 7):
                bs = [data(word[:cut], m, s), (1, 0, 1), data(word[cut:], m, s)]
                mm = matrix_for(bs)
                a, b, q = data(word, m, s)
                require(abs(determinant(mm)) == abs(q - a), 'whole emitted determinant')
                nn = [17, 31, 23]
                gg = [4, -3, 12]
                xx = [n - g for n, g in zip(nn, gg)]
                rhsn = [
                    bs[i][2] * nn[(i + 1) % 3] - bs[i][0] * nn[i] - bs[i][1]
                    for i in range(3)
                ]
                lhs_g = [sum(mm[i][j] * gg[j] for j in range(3)) for i in range(3)]
                lhs_x = [sum(mm[i][j] * xx[j] for j in range(3)) for i in range(3)]
                require(
                    all(lhs_g[i] - rhsn[i] == bs[i][1] - lhs_x[i] for i in range(3)),
                    'unimodular integer translation preserves residual equations',
                )
                checks += 1
    report('cyclic_translation_checks', {'cases': checks})


def unit_sign_test():
    paths = []
    for start in (7, 39):
        x = start
        values = [x]
        word = []
        for _ in range(8):
            word.append(x % 2)
            x = step(x, 1)
            values.append(x)
        require(
            sum(word) == 5 and word[:2] == [1, 1], 'same positive-excess packet type'
        )
        require(
            min(values) >= 3 and max(values) < 153,
            'literal unit nonterminal height range',
        )
        require(sum(2 * e - 1 for e in word[2:]) == 0, 'balanced six-step insertion')
        rr = region(word, [153] * 9)
        require(rr['count'] and rr['first'] == start, 'exact dyadic lattice point')
        a, b, q = data(word)
        paths.append(
            {
                'start': start,
                'end': x,
                'values': values,
                'word': ''.join(map(str, word)),
                'fixed': str(Fraction(b, q - a)),
                'region': rr,
            }
        )
    require(
        paths[0]['end'] > 7 and paths[1]['end'] < 39,
        'opposite residual signs at unit offset',
    )
    integral = []
    residues = set()
    real_valid = 0
    extrema = []
    for ones in combinations(range(8), 5):
        word = [int(i in ones) for i in range(8)]
        a, b, q = data(word)
        require(q - a == 13, 'complete fixed-type divisor')
        residues.add(b % 13)
        rational = trace(word)
        require(
            min(rational) > 2 and max(rational) < 153,
            'every fixed-type rational cycle satisfies the full nonterminal cap',
        )
        real_valid += 1
        extrema.extend(rational)
        if b % 13 == 0:
            integral.append(word)
    require(not integral, 'all 56 words fail integer closure at unit offset')
    report(
        'unit_sign_bracket_failure',
        {
            'paths': paths,
            'all_type_words': 56,
            'numerator_residues_mod13': sorted(residues),
            'integer_cycles': len(integral),
            'real_height_admissible': real_valid,
            'rational_min': str(min(extrema)),
            'rational_max': str(max(extrema)),
        },
    )


def changing_type_source_residual():
    # Two source windings, two unchanged odd letters, then one balanced
    # source block of length8 replaced by a balanced output block of length12.
    source = get_cycle(209, 55) * 2
    target = get_cycle(65, 55)
    source_word = tuple(x % 2 for x in source)
    target_word = tuple(x % 2 for x in target)
    require(source_word[:2] == target_word[:2] == (1, 1), 'retained source prefix')
    U, V = source_word[2:], target_word[2:]
    require(
        len(U) == 8 and len(V) == 12 and 2 * sum(U) == 8 and 2 * sum(V) == 12,
        'unequal balanced source replacement changes complete type',
    )
    ap, bp, qp = data(source_word[:2], s=55)
    au, bu, qu = data(U, s=55)
    av, bv, qv = data(V, s=55)
    a, b, q = data(target_word, s=55)
    n0, entry, exit_label = source[0], source[2], source[0]
    residual = av * entry + bv - qv * exit_label
    require(
        residual == -353628 and residual == -36 * (q - a),
        'whole changed divisor is paid',
    )
    edited = n0 + Fraction(qp * residual, q - a)
    require(
        edited == target[0] == 65,
        'source endpoint formula gives the smaller integer input',
    )
    require(
        gcd(2**5 - 3**3, q - a) == gcd(2**10 - 3**6, q - a) == 1,
        'primitive and repeated source raw divisors are coprime to output divisor',
    )
    require(max(target) == 620 < max(source) == 836, 'complete final height cap')
    report(
        'changing_type_source_endpoint_residual',
        {
            'source_type': [10, 6],
            'source_raw_D': 2**10 - 3**6,
            'target_type': [14, 8],
            'source_entry': entry,
            'source_exit': exit_label,
            'replacement_data': [av, bv, qv],
            'source_residual': residual,
            'output_D': q - a,
            'residual_multiple': residual // (q - a),
            'source_start': n0,
            'output_start': int(edited),
            'output_max': max(target),
        },
    )


def run_checks():
    lattice_test()
    unit_sign_test()
    changing_type_source_residual()
