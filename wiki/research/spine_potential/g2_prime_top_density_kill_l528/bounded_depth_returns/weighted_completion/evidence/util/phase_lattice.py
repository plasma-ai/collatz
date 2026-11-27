"""Exact tests of full phase-cell lattices and bounded-span parity firing.

Ideal phase columns are not asserted to occur at original pd times.  In
particular full-phase lattice results cannot be substituted for extraction.
"""

from .common import need
import math
from fractions import Fraction as Q
from flint import fmpz_mat


def phase(t):
    p = 1
    while p < 2**t:
        p *= 3
    return Q(p, 2**t)


def row_value(R, h, x):
    return math.floor(R * h * x) if h * x < 3 else 3 * math.floor(R * h * x / 3)


def full_cells(R, m):
    hs = [phase(s) for s in range(m + 1)]
    cuts = {Q(1), Q(3)}
    for h in hs:
        if 1 < 3 / h < 3:
            cuts.add(3 / h)
        for k in range(1, math.ceil(9 * R) + 1):
            x = Q(k) / (R * h)
            if 1 < x < 3 and h * x < 3:
                cuts.add(x)
            x = Q(3 * k) / (R * h)
            if 1 < x < 3 and h * x >= 3:
                cuts.add(x)
    cuts = sorted(cuts)
    points = [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]
    rows = [[row_value(R, h, x) for x in points] for h in hs]
    jumps = [[r[0]] + [r[j] - r[j - 1] for j in range(1, len(r))] for r in rows]
    return (cuts, rows, jumps)


def binary_rank(rows):
    pivots = {}
    for row in rows:
        v = sum((x % 2 << j for j, x in enumerate(row)))
        while v:
            k = v.bit_length() - 1
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)


def image_index(rows):
    rank = len(rows)
    H = fmpz_mat(list(map(list, zip(*rows)))).hnf()
    nonzero = [
        [int(H[i, j]) for j in range(rank)]
        for i in range(H.nrows())
        if any((H[i, j] for j in range(rank)))
    ]
    need(len(nonzero) == rank, 'len(nonzero) == rank')
    B = fmpz_mat(nonzero)
    S = B.snf()
    invariant_factors = [abs(int(S[i, i])) for i in range(rank)]
    return (abs(int(B.det())), invariant_factors)


def lattice_tests():
    out = []
    for R in map(Q, ['1', '6/5', '3/2', '2', '7/3', '17/5', '29']):
        for m in [2, 4, 8, 16, 32]:
            cuts, rows, jumps = full_cells(R, m)
            rank = binary_rank(rows)
            need(rank == m + 1, 'rank == m + 1')
            index, invariant_factors = image_index(jumps)
            rem = index
            power = 0
            while rem % 3 == 0:
                power += 1
                rem //= 3
            need(
                all((d in (1, 3) for d in invariant_factors)),
                'all((d in (1, 3) for d in invariant_factors))',
            )
            out.append(
                dict(
                    R=str(R),
                    m=m,
                    cells=len(cuts) - 1,
                    binary_rank=rank,
                    index=str(index),
                    three_exponent=power,
                    residual_index=str(rem),
                    nonunit_invariant_factors=[d for d in invariant_factors if d != 1],
                    max_row_variation=max((sum((abs(x) for x in r)) for r in jumps)),
                )
            )
    return out


def uniform_firing_tests():
    out = []
    for R in map(Q, ['6/5', '3/2', '2', '7/3', '17/5']):
        for L in [4, 8, 12]:
            for J in [L, 2 * L, 4 * L, 8 * L, 16 * L, 32 * L]:
                cuts, rows, _ = full_cells(R, L + J)
                worst_rank = L + 1
                for c in range(len(cuts) - 1):
                    hankel = [
                        [rows[d + j][c] for j in range(J + 1)] for d in range(L + 1)
                    ]
                    worst_rank = min(worst_rank, binary_rank(hankel))
                if worst_rank == L + 1:
                    break
            need(worst_rank == L + 1, 'worst_rank == L + 1')
            out.append(
                dict(
                    R=str(R),
                    span=L,
                    uniform_odd_horizon=J,
                    phase_cells=len(cuts) - 1,
                    status='every initial phase and every nonzero mask',
                )
            )
    return out


def unit_last_jump_tests():
    out = []
    for R in map(
        Q,
        [
            '1',
            '6/5',
            '3/2',
            '5/3',
            '7/4',
            '2',
            '7/3',
            '17/5',
            '29',
            '9/8',
            '27/16',
            '81/64',
        ],
    ):
        for m in [1, 2, 4, 8, 16, 32]:
            cuts, rows, jumps = full_cells(R, m)
            candidates = [
                (k, jumps[m][k])
                for k in range(1, len(cuts) - 1)
                if all((jumps[s][k] == 0 for s in range(m))) and jumps[m][k] % 2
            ]
            boundary = [3 * r[0] - r[-1] for r in rows]
            boundary_good = all((x == 0 for x in boundary[:-1])) and boundary[-1] % 2
            need(candidates or boundary_good, 'candidates or boundary_good')
            need(
                all((abs(a) in (1, 3) for _, a in candidates)),
                'all((abs(a) in (1, 3) for _, a in candidates))',
            )
            if boundary_good:
                need(abs(boundary[-1]) == 3, 'abs(boundary[-1]) == 3')
            out.append(
                dict(
                    R=str(R),
                    m=m,
                    interior_choices=len(candidates),
                    boundary_choice=bool(boundary_good),
                    coefficient_l1_bound_for_three_target=6,
                )
            )
    return out


def parity_firing_tests():
    out = []
    for R in map(Q, ['6/5', '3/2', '2', '7/3', '17/5']):
        for L in [4, 8, 12]:
            _, rows, _ = full_cells(R, L)
            need(binary_rank(rows) == L + 1, 'binary_rank(rows) == L + 1')
            observations = []
            hs = [phase(s) for s in range(2000 + L)]
            for j in range(2000):
                col = 0
                for d in range(L + 1):
                    col |= math.floor(R * hs[j + d]) % 2 << d
                observations.append(col)
            last_first = 0
            masks = 0
            for mask in range(1, 2 ** (L + 1)):
                first = next(
                    (
                        j
                        for j, c in enumerate(observations)
                        if (mask & c).bit_count() % 2
                    ),
                    None,
                )
                need(first is not None, 'first is not None')
                masks += 1
                last_first = max(last_first, first)
            out.append(
                dict(
                    R=str(R),
                    span=L,
                    masks=masks,
                    max_first_odd_at_phase_one=last_first,
                    status='all masks; one initial phase only',
                )
            )
    return out


def run():
    out = dict(
        lattices=lattice_tests(),
        firing=parity_firing_tests(),
        uniform_firing=uniform_firing_tests(),
        unit_jumps=unit_last_jump_tests(),
    )
    return out
