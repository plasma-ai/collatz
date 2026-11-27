"""Exact rank-two weighted l1 minimization off the zero image line.

LLL chooses a basis; an exact Gram bound and convex line minimization prove
exhaustiveness. Higher-dimensional fibre results are attained upper bounds.
"""

from __future__ import annotations

import math
from fractions import Fraction

from flint import fmpz_mat

from .common import need
from .return_data import data
from .return_image import check_lift, module, shallow_bank


def add(a, b, k):
    return [x + k * y for x, y in zip(a, b)]


def norm(c, w, r):
    return sum(abs(x) * y for x, y in zip(c, w)) + abs(sum(x * y for x, y in zip(c, r)))


def best_on_line(c, z, w, r, excluded=None):
    roots = [Fraction(-a, b) for a, b in zip(c, z) if b]
    mc, mz = sum(a * b for a, b in zip(c, r)), sum(a * b for a, b in zip(z, r))
    if mz:
        roots.append(Fraction(-mc, mz))
    choices = {0}
    for root in roots:
        k = root.numerator // root.denominator
        choices.update((k, k + 1))
    if excluded is not None:
        choices.discard(excluded)
        choices.update((excluded - 1, excluded + 1))
    # A convex piecewise-linear function reaches its integer minimum next to
    # a breakpoint (or at every point of a flat minimizing interval).
    k = min(choices, key=lambda k: norm(add(c, z, k), w, r))
    return add(c, z, k), k


def exact_rank_two_nonzero(c, z, w, r, selector):
    """Exact l1 optimum off the zero image line in this rank-two lattice.

    LLL only selects a basis. An exact orthogonal-projection bound makes the
    finite enumeration exhaustive; convex line minimization handles its
    unbounded other coordinate, with the source-zero point excluded.
    """
    E = [
        [x * y for x, y in zip(v, w)] + [sum(x * y for x, y in zip(v, r))]
        for v in (c, z)
    ]
    R = fmpz_mat(E).lll()
    basis = [[int(R[i, j]) // w[j] for j in range(len(w))] for i in range(2)]
    need(
        all(int(R[i, j]) % w[j] == 0 for i in range(2) for j in range(len(w))),
        'exact inverse weighted lattice basis',
    )
    need(
        all(
            int(R[i, len(w)]) == sum(x * y for x, y in zip(basis[i], r))
            for i in range(2)
        ),
        'residue constant preserved by the lattice embedding',
    )
    sel = [selector(v) for v in basis]
    candidates = [v for v, k in zip(basis, sel) if k]
    need(candidates, 'nonzero image in the rank-two preimage')
    best = min(candidates, key=lambda v: norm(v, w, r))
    H = norm(best, w, r)
    e0, e1 = ([int(R[i, j]) for j in range(R.ncols())] for i in range(2))
    g00 = sum(x * x for x in e0)
    g01 = sum(x * y for x, y in zip(e0, e1))
    g11 = sum(x * x for x in e1)
    determinant = g00 * g11 - g01 * g01
    need(determinant > 0, 'rank-two positive Gram determinant')
    bound = math.isqrt((H * H * g00) // determinant)
    for b in range(-bound, bound + 1):
        if not sel[0] and not b * sel[1]:
            continue
        forbidden = None
        if sel[0] and (-b * sel[1]) % sel[0] == 0:
            forbidden = (-b * sel[1]) // sel[0]
        candidate, _ = best_on_line(
            [b * x for x in basis[1]], basis[0], w, r, forbidden
        )
        need(selector(candidate) != 0, 'zero image excluded during exact minimization')
        if norm(candidate, w, r) < norm(best, w, r):
            best = candidate
    return best, dict(
        second_coordinate_bound=bound,
        lines_checked=2 * bound + 1,
        initial_upper_bound=str(H),
        gram_determinant=str(determinant),
    )


def lift(D, starts, m, target, metric):
    L, rows, K, im, transport = module(D, starts, m)
    if not im or fmpz_mat(im).rank() != 2:
        return dict(map=D['tag'], seed=D['seed'], m=m, rank_two=False)
    H, U = fmpz_mat(im).hnf(transform=True)
    a, b = target
    A, B, C, E = (int(H[0, 0]), int(H[0, 1]), int(H[1, 0]), int(H[1, 1]))
    det = A * E - B * C
    x, y = Fraction(a * E - b * C, det), Fraction(A * b - B * a, det)
    scalar = math.lcm(x.denominator, y.denominator)
    x, y = int(x * scalar), int(y * scalar)
    KB = [
        [sum(int(U[i, j]) * K[j][k] for j in range(len(K))) for k in range(len(starts))]
        for i in range(len(K))
    ]
    initial = [x * v + y * w for v, w in zip(KB[0], KB[1])]
    need(math.gcd(*initial) == 1, 'least scalar lift is primitive in coefficient space')
    null = KB[2:]
    scale = 1
    if metric == 'full_source':
        T = max(starts)
        scale = 2**T
        weights = [
            (D['P'][t] + abs(D['E'][t] - 2**t * L['r'][t])) * 2 ** (T - t)
            for t in starts
        ]
        residues = [scale * L['r'][t] for t in starts]
    else:
        weights = [D['p'] ** L['a'][t] for t in starts]
        residues = [L['r'][t] for t in starts]
    if null:
        embedded = [
            [c * w for c, w in zip(z, weights)]
            + [sum(c * r for c, r in zip(z, residues))]
            for z in null
        ]
        reduced = fmpz_mat(embedded).lll()
        null = [
            [int(reduced[i, j]) // weights[j] for j in range(len(starts))]
            for i in range(reduced.nrows())
        ]
        need(
            all(
                int(reduced[i, j]) % weights[j] == 0
                for i in range(reduced.nrows())
                for j in range(len(starts))
            ),
            'integer inverse of the weighted embedding',
        )
    c = initial
    iterations = 0
    for iteration in range(30):
        before = norm(c, weights, residues)
        for z in null:
            c, _ = best_on_line(c, z, weights, residues)
        iterations = iteration + 1
        if norm(c, weights, residues) == before:
            break
    all_scalar = None
    if len(null) == 1:
        other, _ = best_on_line(c, null[0], weights, residues)
        need(
            norm(other, weights, residues) == norm(c, weights, residues),
            'global optimum in the one-dimensional integral fibre',
        )
        s = m + 1
        O = transport[s][0]
        T = max(starts)
        source = [D['p'] ** O * D['P'][t] * 2 ** (T - t) for t in starts]

        def selector(v):
            value = sum(x * y for x, y in zip(v, source))
            need(
                value % (scalar * a) == 0, 'target scalar is an integer image multiple'
            )
            return value // (scalar * a)

        best, certificate = exact_rank_two_nonzero(
            c, null[0], weights, residues, selector
        )
        best_k = selector(best)
        best_cost = norm(best, weights, residues)
        exact = check_lift(D, L, starts, m, best, target, scalar * best_k, transport)
        all_scalar = dict(
            complete=True,
            best_multiplier=str(best_k),
            certificate=certificate,
            cost=str(Fraction(best_cost, scale)),
            scaled_cost=str(best_cost),
            cost_bits=math.log2(best_cost) - math.log2(scale),
            full_image=exact,
            standing='exact minimum over all nonzero image scalars',
        )
    result = check_lift(D, L, starts, m, c, target, scalar, transport)
    return dict(
        map=D['tag'],
        seed=D['seed'],
        m=m,
        metric=metric,
        rank_two=True,
        target=target,
        scalar=str(scalar),
        fibre_rank=len(null),
        passes=iterations,
        metric_scale=str(scale),
        least_scalar_cost=str(Fraction(norm(c, weights, residues), scale)),
        initial_cost_bits=math.log2(norm(initial, weights, residues))
        - math.log2(scale),
        reduced_cost_bits=math.log2(norm(c, weights, residues)) - math.log2(scale),
        all_scalar=all_scalar,
        cost_standing='exact minimum at the least positive scalar'
        if len(null) <= 1
        else 'attained upper bound at the least positive scalar',
        full_image=result,
    )


def run():
    out = []
    for tag, seed in [('collatz', 27), ('collatz', 77671), ('V', 27), ('quinary', 7)]:
        D = data(tag, seed, 1600)
        z0 = D['vals'][0]
        targets = [(1, 2 ** z0.bit_length() - z0)]
        if seed == 77671:
            targets.append((27, 8))
        for m in (2, 4, 8):
            for target in targets:
                for metric in ('coefficient', 'full_source'):
                    out.append(lift(D, shallow_bank(D, m), m, target, metric))
    return out
