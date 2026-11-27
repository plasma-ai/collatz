"""Primitive degree complements reduced in the quotient, with exact lifts.

Only the old source is used for rounding. The full new source is formed by
integer HNF, never reduced before its quotient complements are constructed.
All matrices and their inverses, contact restrictions, and original costs
are charged. Finite tests do not supply a cofinal estimate.
"""

from checks import require
from fractions import Fraction as Q
import json
from flint import fmpq_mat, fmpz_mat
from source import conv, controls, orbit_source, pair_record, reset_source
from degree_update import raw_kernel, reduce, add_contact, weighted_graph
from contact_update import norm, vp
from image_fibers import log, nearest, dot


def rows(M):
    return [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]


def identity(n):
    return fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])


def gs(rr):
    orth = []
    for r in rr:
        s = list(map(Q, r))
        for z in orth:
            a = dot(r, z) / dot(z, z)
            s = [x - a * y for x, y in zip(s, z)]
        require(any(s), 'any(s)')
        orth.append(s)
    return orth


def projected_extension(K, c, D, L, prefix):
    raw = raw_kernel(c, D, L)
    old = fmpz_mat([r + [0] for r in rows(K)])
    rr, rank = fmpq_mat(raw).rref()
    cols = [next((j for j in range(rr.ncols()) if rr[i, j])) for i in range(rank)]
    square = fmpq_mat([[raw[i, j] for j in cols] for i in range(rank)])
    E = fmpq_mat([[old[i, j] for j in cols] for i in range(old.nrows())]) * square.inv()
    require(
        all((x.denominator == 1 for x in E)), 'all((x.denominator == 1 for x in E))'
    )
    E = fmpz_mat([[int(E[i, j]) for j in range(E.ncols())] for i in range(E.nrows())])
    require(E * raw == old, 'E * raw == old')
    H, U = E.transpose().hnf(transform=True)
    require(
        U * E.transpose() == H and abs(int(U.det())) == 1,
        'U * E.transpose() == H and abs(int(U.det())) == 1',
    )
    require(
        all(
            (H[i, j] == int(i == j) for i in range(H.nrows()) for j in range(H.ncols()))
        ),
        'all((H[i, j] == int(i == j) for i in range(H.nrows()) for j in range(H.ncols())))',
    )
    Ct = U.transpose().inv()
    require(
        all((x.denominator == 1 for x in Ct)), 'all((x.denominator == 1 for x in Ct))'
    )
    C = fmpz_mat(
        [[int(Ct[i, j]) for j in range(Ct.ncols())] for i in range(Ct.nrows())]
    )
    basis = C * raw
    m = old.nrows()
    q = basis.nrows() - m
    require(0 <= q <= 2, '0 <= q <= 2')
    graph = rows(weighted_graph(basis, c, D, prefix))
    require(
        graph[:m] == rows(weighted_graph(old, c, D, prefix)),
        'graph[:m] == rows(weighted_graph(old, c, D, prefix))',
    )
    orth = gs(graph[:m])
    proj = []
    for r in graph[m:]:
        s = list(map(Q, r))
        for z in orth:
            a = dot(r, z) / dot(z, z)
            s = [x - a * y for x, y in zip(s, z)]
        proj.append(s)
    F = identity(basis.nrows())
    iterations = 0
    if q == 2:
        while True:
            iterations += 1
            require(iterations < 10000, 'iterations < 10000')
            if dot(proj[1], proj[1]) < dot(proj[0], proj[0]):
                proj[0], proj[1] = (proj[1], proj[0])
                for j in range(F.ncols()):
                    F[m, j], F[m + 1, j] = (F[m + 1, j], F[m, j])
            a = nearest(dot(proj[0], proj[1]) / dot(proj[0], proj[0]))
            if not a:
                break
            proj[1] = [x - a * y for x, y in zip(proj[1], proj[0])]
            for j in range(F.ncols()):
                F[m + 1, j] -= a * F[m, j]
        require(
            dot(proj[0], proj[0]) <= dot(proj[1], proj[1]),
            'dot(proj[0], proj[0]) <= dot(proj[1], proj[1])',
        )
        require(
            2 * abs(dot(proj[0], proj[1])) <= dot(proj[0], proj[0]),
            '2 * abs(dot(proj[0], proj[1])) <= dot(proj[0], proj[0])',
        )
    rounding = sum((sum((abs(x) for x in z)) for z in orth)) / 2
    newdata = []
    for ii in range(q):
        i = m + ii
        r = [
            sum((int(F[i, j]) * graph[j][k] for j in range(len(graph))))
            for k in range(len(graph[0]))
        ]
        for j in reversed(range(m)):
            a = nearest(dot(r, orth[j]) / dot(orth[j], orth[j]))
            r = [x - a * y for x, y in zip(r, graph[j])]
            F[i, j] -= a
        pnorm = sum((abs(x) for x in proj[ii]))
        require(
            sum((abs(x) for x in r)) <= pnorm + rounding,
            'sum((abs(x) for x in r)) <= pnorm + rounding',
        )
        newdata.append(
            dict(
                projected_l1_bits=log(pnorm),
                rounding_bound_bits=log(rounding),
                lift_l1_bits=log(sum((abs(x) for x in r))),
                proved_l1_bound_bits=log(pnorm + rounding),
            )
        )
    T = F * C
    Ti = T.inv()
    require(
        abs(int(T.det())) == 1 and all((x.denominator == 1 for x in Ti)),
        'abs(int(T.det())) == 1 and all((x.denominator == 1 for x in Ti))',
    )
    new = T * raw
    require(rows(new)[:m] == rows(old), 'rows(new)[:m] == rows(old)')
    for i, r in enumerate(rows(new)[m:]):
        A = conv(r, c, D + 1)
        rec = pair_record(r, c, D, L, prefix[2], prefix)
        newdata[i].update(character=A[D] % 3, paid=rec)
    return (
        new,
        dict(
            added=q,
            quotient_iterations=iterations,
            old_rank=m,
            raw_completion_bits=norm(C).bit_length(),
            raw_completion_inverse_bits=norm(U.transpose()).bit_length(),
            combined_forward_bits=norm(T).bit_length(),
            combined_inverse_bits=norm(Ti).bit_length(),
            complement_shear_bits=norm(F).bit_length(),
            complement_shear_inverse_bits=norm(F.inv()).bit_length(),
            new_directions=newdata,
        ),
    )


def summarize(K, c, D, L, prefix):
    records = [pair_record(r, c, D, L, prefix[2], prefix) for r in rows(K)]
    nz = sorted(
        (r for r in records if not r['zero_image']), key=lambda r: -r['paid_margin']
    )
    selected = []
    for r in nz:
        if (
            not selected
            or r['image'][0] * selected[0]['image'][1]
            != r['image'][1] * selected[0]['image'][0]
        ):
            selected.append(r)
        if len(selected) == 2:
            break
    chars = [r for r in nz if vp(r['image'][1]) < vp(r['image'][0])]
    return dict(
        rank=K.nrows(),
        image_rank=len(selected),
        pair_margin=min((r['paid_margin'] for r in selected))
        if len(selected) == 2
        else None,
        character_margin=max((r['paid_margin'] for r in chars), default=None),
        rows=selected,
        character_row=max(chars, key=lambda r: r['paid_margin']) if chars else None,
    )


def run(kind, maxD):
    count = 5 * maxD + 150
    if kind in ['ramp', 'persistent']:
        c = reset_source(kind, 4 if kind == 'ramp' else 1, 1, count)
        prefix = (0, 0, 1, [], None)
    elif kind == 'seed27':
        c = orbit_source(31, count + 5)[5:]
        prefix = (2, 1, 5, [0, 0, 1], 28)
    else:
        from short_selector import trajectory

        xx = trajectory(27)
        s = 26
        d = 3
        o = sum((x % 2 for x in xx[:s]))
        e = s - o
        c = orbit_source(xx[s], count + d)[d:]
        Fpre = orbit_source(27, count + o + d)[: o + 1]
        prefix = (o, e, d, Fpre, 28)
    D = 8
    L = 19 * D // 10 + 1
    K, initial = reduce(raw_kernel(c, D, L), c, D, prefix)
    out = []
    for degree in range(D, maxD + 1):
        steps = []
        if degree > D:
            K, ex = projected_extension(K, c, degree, L, prefix)
            steps.append(dict(kind='degree', data=ex))
            newL = 19 * degree // 10 + 1
            for contact in range(L, newL):
                K, record = add_contact(K, c, degree, contact, prefix)
                steps.append(dict(kind='contact', data=record))
            D, L = (degree, newL)
        final = summarize(K, c, D, L, prefix)
        M = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
        require(not any(K * M.transpose()), 'not any(K * M.transpose())')
        rec = dict(kind=kind, D=D, L=L, steps=steps, **final)
        out.append(rec)
        if D in [8, 20, 32, 48, 64, 80]:
            display = {
                k: v
                for k, v in rec.items()
                if k not in ['steps', 'rows', 'character_row']
            }
            if steps:
                display['complements'] = [
                    {k: v for k, v in r.items() if k != 'paid'}
                    for r in steps[0]['data']['new_directions']
                ]
                display['combined_changes'] = [
                    steps[0]['data']['combined_forward_bits'],
                    steps[0]['data']['combined_inverse_bits'],
                ]
            print(json.dumps(display), flush=True)
    return dict(controls=controls(), kind=kind, updates=out)
