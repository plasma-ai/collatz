"""Small local source circuits, their lattice index, pd masks and carry rows.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import gcd, prod

from flint import fmpq_mat, fmpz_mat
from util.dyadic_filtration import need
from util.literal_banks import Orbit, int_kernel


def circuit_data(A, exact_index=False):
    n = len(A)
    need(n >= 3, 'at least three source columns')
    d = [A[i + 1] - A[i] for i in range(n - 1)]
    need(all(d), 'distinct consecutive sources')
    gs = [gcd(d[i], d[i + 1]) for i in range(n - 2)]
    numerator = gcd(*d) * prod(map(abs, d[1:-1]))
    denominator = prod(gs)
    need(numerator % denominator == 0, 'integral adjacent circuit index')
    index = numerator // denominator
    circuits = []
    for i, g in enumerate(gs):
        row = [0] * n
        row[i : i + 3] = [d[i + 1] // g, -(d[i] + d[i + 1]) // g, d[i] // g]
        need(
            sum(row) == 0 and sum(a * b for a, b in zip(A, row)) == 0,
            'source and coefficient sum both vanish',
        )
        need(gcd(*row) == 1, 'primitive local circuit')
        circuits.append(row)
    if exact_index:
        K = int_kernel([[1] * n, A], n)
        rr, rk = fmpq_mat(K).rref()
        need(rk == n - 2, 'complete source-sum kernel')
        piv = [next(j for j in range(n) if rr[i, j]) for i in range(rk)]
        KP = fmpq_mat([[row[j] for j in piv] for row in K])
        CP = fmpq_mat([[row[j] for j in piv] for row in circuits])
        U = CP * KP.inv()
        need(
            all(Q(str(U[i, j])).denominator == 1 for i in range(rk) for j in range(rk)),
            'adjacent circuit lattice lies in the saturated integer kernel',
        )
        need(
            abs(Q(str(U.det()))) == index,
            'full-lattice determinant equals index formula',
        )
    return dict(
        index=index,
        circuits=circuits,
        maximum_coefficient=max(abs(x) for row in circuits for x in row),
        maximum_l1=max(sum(map(abs, row)) for row in circuits),
    )


def source_from_clock(word, p=3):
    k = 0
    n = len(word) + 1
    A = []
    for i in range(n):
        A.append(p**k * 2 ** (n - 1 - i))
        if i < len(word):
            k += word[i]
    return A


def exhaustive():
    tested = 0
    for length in range(2, 11):
        for word in product((0, 1), repeat=length):
            D = circuit_data(source_from_clock(word))
            need(
                D['index'] == 1,
                'all legal ternary clocks have saturated local circuits',
            )
            need(
                D['maximum_coefficient'] <= 5 and D['maximum_l1'] <= 10,
                'uniform local circuit cost',
            )
            tested += 1
    quinary = circuit_data(source_from_clock((0, 1, 0), 5), exact_index=True)
    need(quinary['index'] == 3, 'changed multiplier retains an index-three defect')
    v = [1, -2, -1, 2]
    A = source_from_clock((0, 1, 0), 5)
    need(
        sum(v) == 0 and sum(a * b for a, b in zip(v, A)) == 0,
        'quinary missing kernel vector',
    )
    xs = [6]
    w = Q(1)
    weights = [str(w)]
    for _ in range(3):
        x = xs[-1]
        if x % 2:
            w = 5 * w / 2
            xs.append((5 * x + 1) // 2)
        else:
            w = (w + 1) / 2
            xs.append(x // 2)
        need(1 <= w < 5, 'literal quinary canonical level remains zero')
        weights.append(str(w))
    need(
        xs == [6, 3, 8, 4], 'literal quinary control realizes the changed source clock'
    )
    return dict(
        ternary_clock_words=tested,
        quinary_sources=A,
        quinary_index=quinary['index'],
        quinary_circuits=quinary['circuits'],
        quinary_missing_vector=v,
        quinary_literal_orbit=xs,
        quinary_tape_weights=weights,
    )


def pd_gap_test():
    ob = Orbit(8**150 - 5)
    selected = [t for t in ob.pd if 150 <= t <= 249]
    need(
        all(ob.xs[t] % 2 for t in selected),
        'original pd starts lie on odd branches in this block',
    )
    need(
        set(b - a for a, b in zip(selected, selected[1:])) == {1, 2},
        'bounded depth-two gaps',
    )
    lo, hi = selected[0], selected[-1]
    k = [o - a for o, a in zip(ob.O, ob.ell)]

    def sources(times):
        base = k[times[0]]
        return [3 ** (k[t] - base) * 2 ** (times[-1] - t) for t in times]

    full = circuit_data(sources(list(range(lo, hi + 1))), exact_index=True)
    pd = circuit_data(sources(selected), exact_index=True)
    need(full['index'] == 1, 'full consecutive bank saturated')
    vals = []
    for a, b in zip(selected, selected[1:]):
        vals.append(3 ** (k[b] - k[a]) - 2 ** (b - a))
    need(set(map(abs, vals)) <= {1, 5}, 'only unit or five gap numerators')
    count = sum(abs(v) == 5 for v in vals[1:-1])
    need(pd['index'] == 5**count, 'isolated gap factors survive in the circuit index')
    # Repair: retain the saturated consecutive basis and impose the support mask
    # as exact integer equations, instead of selecting primitive pd triples.
    full_times = list(range(lo, hi + 1))
    C = full['circuits']
    outside = [i for i, t in enumerate(full_times) if t not in selected]
    inside = [i for i, t in enumerate(full_times) if t in selected]
    mask_rows = [[c[i] for c in C] for i in outside]
    lifts = int_kernel(mask_rows, len(C))
    images = [
        [sum(g * c[i] for g, c in zip(lift, C)) for i in range(len(full_times))]
        for lift in lifts
    ]
    need(
        all(all(row[i] == 0 for i in outside) for row in images),
        'literal original-pd mask',
    )
    short0 = fmpz_mat([[row[i] for i in inside] for row in images]).lll()
    short = [
        [int(short0[i, j]) for j in range(short0.ncols())]
        for i in range(short0.nrows())
    ]
    K = int_kernel([[1] * len(selected), sources(selected)], len(selected))
    rr, rk = fmpq_mat(K).rref()
    piv = [next(j for j in range(len(selected)) if rr[i, j]) for i in range(rk)]
    X = fmpq_mat([[row[j] for j in piv] for row in short])
    Y = fmpq_mat([[row[j] for j in piv] for row in K])
    relative = X * Y.inv()
    need(
        all(
            Q(str(relative[i, j])).denominator == 1
            for i in range(rk)
            for j in range(rk)
        ),
        'masked lift is an integral source-kernel basis',
    )
    need(abs(Q(str(relative.det()))) == 1, 'exact mask repair is saturated')
    norms = [sum(map(abs, row)) for row in short]
    return dict(
        x0=str(ob.z0 - 1),
        starts=selected,
        original_depths=[(ob.z[t] & -ob.z[t]).bit_length() - 1 for t in selected],
        gap_numerators=vals,
        full_interval=[lo, hi],
        full_interval_index='1',
        pd_circuit_index=str(pd['index']),
        isolated_fives=count,
        pd_maximum_coefficient=pd['maximum_coefficient'],
        repaired_mask_index='1',
        mask_constraint_maximum_entry=max(abs(x) for r in mask_rows for x in r),
        repaired_basis_maximum_l1=max(norms),
        repaired_basis_covering_bound=str(Q(sum(norms), 2)),
        repaired_basis=short,
    )


def actual_aligned_rows():
    ob = Orbit(1980976057694848447)
    b, n, m, h = 167, 18, 8, 6
    times = list(range(b, b + n))
    need(
        all(ob.ell[t + s] >= h for t in times for s in range(m + 1)),
        'one common available refinement',
    )
    k = [o - a for o, a in zip(ob.O, ob.ell)]
    A = [3 ** (k[t] - k[b]) * 2 ** (n - 1 - i) for i, t in enumerate(times)]
    D = circuit_data(A, exact_index=True)
    rows = []
    defects = []
    omega = []
    for s in range(m + 1):
        omega.append(max(k[t + s] - k[t] for t in times))
        row = [3 ** (omega[s] - k[t + s] + k[t]) * ob.column(t, h, s)[2] for t in times]
        rows.append(row)
        if s:
            e = [
                2 * row[i] - 3 ** (omega[s] - omega[s - 1]) * rows[s - 1][i]
                for i in range(n)
            ]
            defects.append(e)
    projected = []
    for s, row in enumerate(rows):
        spread = max(k[t + s] - k[t] for t in times) - min(
            k[t + s] - k[t] for t in times
        )
        out = [sum(g * u for g, u in zip(c, row)) for c in D['circuits']]
        need(
            all(abs(v) <= 6 * 3**spread for v in out),
            'all aligned period rows become bounded',
        )
        # Verify the spatial recurrence and the exact carry-only circuit value.
        eps = []
        for i, t in enumerate(times[:-1]):
            raw = (
                2 * ob.column(t + 1, h, s)[2]
                - 3 ** (k[t + 1 + s] - k[t + s]) * ob.column(t, h, s)[2]
            )
            scaled = 3 ** (omega[s] - k[t + 1 + s] + k[t + 1]) * raw
            need(
                2 * row[i + 1] - 3 ** (k[t + 1] - k[t]) * row[i] == scaled,
                'spatial aligned carry',
            )
            eps.append(scaled)
        for i, c in enumerate(D['circuits']):
            a, c1, c2 = c[i : i + 3]
            mu1 = 3 ** (k[times[i + 2]] - k[times[i + 1]])
            val = Q(2 * c1 + c2 * mu1, 4) * eps[i] + Q(c2, 2) * eps[i + 1]
            need(val == out[i], 'exact carry-only image')
        projected.append(
            dict(s=s, spread=spread, maximum_abs=max(map(abs, out)), row=out)
        )
    # Their initial complete sources vanish; the constants need not vanish.
    image = []
    for c in D['circuits']:
        AA, BB, N = ob.pair(times, [h] * n, c, 0, times[-1])
        need(AA == 0, 'literal complete source annihilation')
        need(2 ** times[-1] * N == BB, 'whole constant image retained')
        if N:
            need((BB // abs(BB)) in (-1, 1), 'primitive image is a constant')
        image.append(str(N))
    P = [r['row'] for r in projected]
    coeff = int_kernel(P, len(D['circuits']))
    lifts = [
        [sum(g * c[i] for g, c in zip(w, D['circuits'])) for i in range(n)]
        for w in coeff
    ]
    reduced = fmpz_mat(lifts).lll()
    lifts = [[int(reduced[i, j]) for j in range(n)] for i in range(reduced.nrows())]
    for g in lifts:
        need(
            sum(g) == 0
            and all(sum(a * v for a, v in zip(g, row)) == 0 for row in rows),
            'all original aligned value and period rows retained',
        )
        AA, BB, NN = ob.pair(times, [h] * n, g, 0, times[-1])
        need(
            (AA, BB, NN) == (0, 0, 0),
            'full-pair zero directions, not source-only constants',
        )
    whole = int_kernel([[1] * n, A] + rows, n)
    rr, rk = fmpq_mat(whole).rref()
    need(rk == len(lifts), 'all full-pair zero directions represented')
    piv = [next(j for j in range(n) if rr[i, j]) for i in range(rk)]
    U = (
        fmpq_mat([[g[j] for j in piv] for g in lifts])
        * fmpq_mat([[g[j] for j in piv] for g in whole]).inv()
    )
    need(abs(Q(str(U.det()))) == 1, 'complete zero-kernel basis is saturated')
    norms = [sum(map(abs, g)) for g in lifts]
    return dict(
        x0=str(ob.z0 - 1),
        times=times,
        m=m,
        refinement=h,
        original_pd_mask=[t in ob.pd for t in times],
        source_kernel_index='1',
        projected_rows=projected,
        source_zero_values=image,
        complete_zero_kernel_rank=len(lifts),
        complete_zero_kernel_basis=lifts,
        complete_zero_kernel_maximum_l1=max(norms),
        complete_zero_kernel_cover_bound=str(Q(sum(norms), 2)),
        scope='interior columns retained; this is not a pd-only supplier',
    )
