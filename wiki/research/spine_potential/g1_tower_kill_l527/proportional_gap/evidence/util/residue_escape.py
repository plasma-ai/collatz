"""Constant nonzero residue certificates for lower-aligned centered minors.

No exact packet value is used for alignment or integer nonvanishing.
The separate bank evaluation is a diagnostic, not an input to construction.
"""

from __future__ import annotations

import itertools
import math

from flint import fmpq_mat, fmpz_mat

from .centered import extension
from .centered_packets import G, S, least
from .core import bank, evalmod, vp
from .exact import require
from .rectangular import hermite_basis


def span_constant(rows, p):
    """Return symmetric coefficients expressing (1,0,...,0) modulo p."""
    count = len(rows)
    width = len(rows[0])
    pivots = {}
    for i, original in enumerate(rows):
        v = [x % p for x in original]
        w = [int(j == i) for j in range(count)]
        for j in range(width):
            if not v[j]:
                continue
            if j in pivots:
                b, c = pivots[j]
                r = v[j]
                v = [(x - r * y) % p for x, y in zip(v, b)]
                w = [(x - r * y) % p for x, y in zip(w, c)]
            else:
                inv = pow(v[j], -1, p)
                pivots[j] = ([x * inv % p for x in v], [x * inv % p for x in w])
                break
    target = [1] + [0] * (width - 1)
    answer = [0] * count
    for j in range(width):
        if not target[j]:
            continue
        if j not in pivots:
            return (None, len(pivots))
        v, w = pivots[j]
        r = target[j]
        target = [(x - r * y) % p for x, y in zip(target, v)]
        answer = [(x + r * y) % p for x, y in zip(answer, w)]
    require(not any(target), 'Exact obligation: not any(target)')
    answer = [x if x <= p // 2 else x - p for x in answer]
    require(
        [sum(answer[i] * rows[i][j] for i in range(count)) % p for j in range(width)]
        == [1] + [0] * (width - 1),
        'Exact obligation: [sum((answer[i] * rows[i][j] for i in range(count))) % p for j in range(width)] == [1] + [0] * (width - 1)',
    )
    return (answer, len(pivots))


def run(n, a=3, eta=1):
    centers = (0, -n, -2 * n, -3 * n)
    shifts = sorted({c + 10 * s for c in centers for s in range(n + 1)})
    A, B = extension(min(shifts), max(shifts) + 11 * n, a, eta)
    gen = []
    for z in shifts:
        am = fmpq_mat([[A[z + i + 10 * j] for j in range(n)] for i in range(n)])
        bm = fmpq_mat([[B[z + i + 10 * j] for j in range(n)] for i in range(n)])
        f = (-am.solve(bm)).charpoly()
        den = math.lcm(*(int(c.q) for c in f))
        raw = [int(c * den) for c in f]
        content = math.gcd(*raw)
        co = [c // content for c in raw]
        detA = am.det()
        detA2 = vp(detA.p, 2) - vp(detA.q, 2)
        expected = 10 * n - sum(S(z + 11 * i) + G(z + 11 * i) for i in range(n))
        require(detA2 == expected, 'Exact obligation: detA2 == expected')
        tropical, ways, _nodes = least(n, z)
        lower = tropical - detA2 + vp(co[-1], 2)
        gen.append(dict(shift=z, co=co, L=lower, tropical=tropical, packets=ways))
    K = max(g['L'] for g in gen)
    rows = [[c << K - g['L'] for c in g['co']] for g in gen]
    H = fmpz_mat(hermite_basis(rows))
    require(H.rank() == n + 1, 'Exact obligation: H.rank() == n + 1')
    red, U = H.lll(transform=True)
    require(
        red == U * H and abs(int(U.det())) == 1,
        'Exact obligation: U * H == red and abs(int(U.det())) == 1',
    )
    redrows = [[int(red[i, j]) for j in range(n + 1)] for i in range(n + 1)]
    combination, rank = span_constant(redrows, a)
    rec = dict(
        n=n,
        a=a,
        eta=eta,
        generator_count=len(gen),
        K=K,
        residue_rank=rank,
        constant_available=combination is not None,
        alignments=[{k: v for k, v in g.items() if k != 'co'} for g in gen],
    )
    per_class = []
    selected = set()
    for residue in range(a):
        eligible = [
            i
            for i, row in enumerate(redrows)
            if sum((c * pow(residue, j, a) for j, c in enumerate(row))) % a
        ]
        require(eligible, ('common residue root', n, a, eta, residue))
        i = min(eligible, key=lambda i: sum(map(abs, redrows[i])).bit_length())
        selected.add(i)
        row = redrows[i]
        content = math.gcd(*row)
        p = [c // content for c in row]
        require(
            sum((c * pow(residue, j, a) for j, c in enumerate(p))) % a,
            'Exact obligation: sum((c * pow(residue, j, a) for j, c in enumerate(p))) % a',
        )
        height = sum(map(abs, p)).bit_length()
        loss = vp(content, 2)
        per_class.append(
            dict(
                residue=residue,
                row=i,
                H=height,
                lower_value=K - loss,
                margin=K - loss - height,
                coefficients_hex=[hex(c) for c in p],
            )
        )
    rec['per_class'] = per_class
    selected = sorted(selected)
    rootfree = None
    lifts = list(range(-(a // 2), a // 2 + 1))
    for cc in itertools.product(lifts, repeat=len(selected)):
        if all(
            any(
                (
                    cc[j]
                    * sum((c * pow(r, k, a) for k, c in enumerate(redrows[i])))
                    % a
                    for j, i in enumerate(selected)
                )
            )
            for r in range(a)
        ):
            vals = [
                sum(
                    (
                        cc[j]
                        * sum((c * pow(r, k, a) for k, c in enumerate(redrows[i])))
                        for j, i in enumerate(selected)
                    )
                )
                % a
                for r in range(a)
            ]
            if all(vals):
                row = [
                    sum((cc[j] * redrows[i][k] for j, i in enumerate(selected)))
                    for k in range(n + 1)
                ]
                content = math.gcd(*row)
                p = [c // content for c in row]
                height = sum(map(abs, p)).bit_length()
                loss = vp(content, 2)
                item = dict(
                    rows=selected,
                    coefficients=cc,
                    H=height,
                    lower_value=K - loss,
                    margin=K - loss - height,
                    residue_values=[
                        sum((c * pow(r, k, a) for k, c in enumerate(p))) % a
                        for r in range(a)
                    ],
                    coefficients_hex=[hex(c) for c in p],
                )
                if rootfree is None or item['margin'] > rootfree['margin']:
                    rootfree = item
    require(rootfree is not None, 'Exact obligation: rootfree is not None')
    rec['rootfree'] = rootfree
    if combination is not None:
        raw = [
            sum((c * row[j] for c, row in zip(combination, redrows)))
            for j in range(n + 1)
        ]
        content = math.gcd(*raw)
        co = [c // content for c in raw]
        require(
            co[0] % a and all(c % a == 0 for c in co[1:]),
            'Exact obligation: co[0] % a and all((c % a == 0 for c in co[1:]))',
        )
        height = sum(map(abs, co)).bit_length()
        vbound = K - vp(content, 2)
        precision = max(K + 1024, 2 * height + 1024)
        rho = bank(a, eta, 10, precision)
        for g in gen:
            actual = evalmod(g['co'], rho, 1 << precision)
            require(
                actual and vp(actual, 2) >= g['L'],
                "Exact obligation: actual and vp(actual, 2) >= g['L']",
            )
        value = evalmod(co, rho, 1 << precision)
        require(
            value and vp(value, 2) >= vbound,
            'Exact obligation: value and vp(value, 2) >= vbound',
        )
        rec.update(
            combination=combination,
            content_v2=vp(content, 2),
            lower_value=vbound,
            diagnostic_value=vp(value, 2),
            H=height,
            margin=vbound - height,
            constant_residue=co[0] % a,
            coefficients_hex=[hex(c) for c in co],
        )
    summary = {
        k: v
        for k, v in rec.items()
        if k not in ('coefficients_hex', 'alignments', 'per_class', 'rootfree')
    }
    summary['class_margins'] = [r['margin'] for r in per_class]
    summary['class_rows'] = [r['row'] for r in per_class]
    summary['rootfree_margin'] = rootfree['margin']
    return rec


def controls():
    for a, eta, d, g in ((3, -1, 2, 1), (5, 1, 2, 3)):
        from flint import fmpq

        h = fmpq(a**d, 2 ** (d + g))
        A = [fmpq(4) * h**j for j in range(20)]
        B = [fmpq(4) - v for v in A]
        polys = []
        for shift in (0, 1, 2, 3):
            am = [[A[shift + i + j] for j in range(2)] for i in range(2)]
            bm = [[B[shift + i + j] for j in range(2)] for i in range(2)]
            co = [
                bm[0][0] * bm[1][1] - bm[0][1] * bm[1][0],
                am[0][0] * bm[1][1]
                + bm[0][0] * am[1][1]
                - am[0][1] * bm[1][0]
                - bm[0][1] * am[1][0],
                am[0][0] * am[1][1] - am[0][1] * am[1][0],
            ]
            den = math.lcm(*(int(c.q) for c in co))
            raw = [int(c * den) for c in co]
            content = math.gcd(*raw)
            row = [c // content for c in raw]
            require(sum(row) == 0, 'Exact obligation: sum(row) == 0')
            polys.append(row)
        answer, rank = span_constant(polys, a)
        require(answer is None and rank == 1, 'cyclic residue rank and no escape')
        require((2**d - eta) % (a - 2) == 0, 'integer cyclic chart')
