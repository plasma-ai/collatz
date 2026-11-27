"""Shared-tail spacing, unequal-order kernels and weighted Newton images.

All coefficient and source congruence checks are exact. Finite searches
provide no asymptotic coefficient supplier or optimal-height certificate.
"""

from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

from flint import fmpz_mat
from util.boundary import require
from util.nonlinear import digits, ev, series_powers

EVID = Path(__file__).resolve().parent.parent
HERE = EVID / 'output' / 'joint_interpolation'


def v2(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1


def contact(code, i, j, cap):
    return next((h for h in range(cap) if code[i + h] != code[j + h]), cap)


def price_order(a, b, y, M, d, K):
    t = b.bit_length() - 1
    require(b == 2**t, 'b == 2 ** t')
    price = a**d * (a * y + M) ** K
    m = (price.bit_length() - 1) // t + 1
    require(b ** (m - 1) <= price < b**m, 'b ** (m - 1) <= price < b ** m')
    return m


def matrix(code, positions, orders, d, K):
    rows = []
    for cut, m in zip(positions, orders):
        fs = series_powers(code[cut : cut + m], K)
        rows.extend(
            [
                [
                    fs[j][n - i] if n >= i else 0
                    for j in range(K + 1)
                    for i in range(d + 1)
                ]
                for n in range(m)
            ]
        )
    return fmpz_mat(rows)


def coefficients(mat):
    trans = mat.transpose()
    H, U = trans.hnf(transform=True)
    require(
        U * trans == H and abs(int(U.det())) == 1,
        'H == U * trans and abs(int(U.det())) == 1',
    )
    ker = [
        [int(U[i, j]) for j in range(U.ncols())]
        for i in range(H.nrows())
        if not any(H[i, j] for j in range(H.ncols()))
    ]
    if not ker:
        return []
    L = fmpz_mat(ker).lll()
    require(
        L * trans == fmpz_mat(L.nrows(), trans.ncols()),
        'L * trans == fmpz_mat(L.nrows(), trans.ncols())',
    )
    return [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]


def one_bank(name, a, b, M, source, code, states, cuts, K, d, counts):
    orders = [price_order(a, b, states[k], M, d, K) for k in cuts]
    if any((k + m > len(code) for k, m in zip(cuts, orders))):
        counts['unavailable'] += 1
        return None
    counts['banks'] += 1
    contacts = [[0] * len(cuts) for _ in cuts]
    for i, j in combinations(range(len(cuts)), 2):
        cap = min(len(code) - cuts[i], len(code) - cuts[j])
        ell = contact(code, cuts[i], cuts[j], cap)
        diff = states[cuts[j]] - states[cuts[i]]
        require(diff and diff % M == 0, 'diff and diff % M == 0')
        require(diff % (M * b**ell) == 0, 'diff % (M * b ** ell) == 0')
        if ell < cap:
            require(
                v2(diff) == (b.bit_length() - 1) * ell,
                'v2(diff) == (b.bit_length() - 1) * ell',
            )
        require(M * b**ell <= abs(diff), 'M * b ** ell <= abs(diff)')
        contacts[i][j] = contacts[j][i] = ell
    Ds = [sum(row) for row in contacts]
    uncensored = all(
        (
            contacts[i][j] < min(len(code) - cuts[i], len(code) - cuts[j])
            for i, j in combinations(range(len(cuts)), 2)
        )
    )
    if uncensored and min((m - D for m, D in zip(orders, Ds))) > d:
        counts['proved_empty'] += 1
        return None
    mat = matrix(code, cuts, orders, d, K)
    dim = (d + 1) * (K + 1) - int(mat.rank())
    counts['rank_checks'] += 1
    if not dim:
        return None
    counts['nonzero'] += 1
    rows = coefficients(mat)
    require(len(rows) == dim, 'len(rows) == dim')
    tests = []
    for row in rows:
        ps = [row[j * (d + 1) : (j + 1) * (d + 1)] for j in range(K + 1)]
        spec = [ev(poly, a, b, d) for poly in ps]
        C = max(sum(map(abs, poly)) for poly in ps)
        records = []
        for k, m in zip(cuts, orders):
            A = a * states[k]
            J = sum((c * (-A) ** j * M ** (K - j) for j, c in enumerate(spec)))
            paid = a**d * sum(
                (sum(map(abs, poly)) * A**j * M ** (K - j) for j, poly in enumerate(ps))
            )
            require(
                J % b**m == 0 and abs(J) <= paid, 'J % b ** m == 0 and abs(J) <= paid'
            )
            records.append(
                dict(cut=k, order=m, J=J, paid=paid, below_price=paid < b**m)
            )
        require(
            not (any(spec) and all(r['below_price'] for r in records)),
            "not (any(spec) and all((r['below_price'] for r in records)))",
        )
        tests.append(dict(coefficients=row, C=C, evaluated=spec, cuts=records))
    rec = dict(
        name=name,
        a=a,
        b=b,
        M=M,
        original_source=source,
        cuts=cuts,
        source_states=[states[k] for k in cuts],
        orders=orders,
        K=K,
        d=d,
        contacts=contacts,
        contact_sums=Ds,
        dimension=dim,
        rows=tests,
    )
    print(
        'NONZERO',
        name,
        cuts,
        orders,
        K,
        d,
        dim,
        'C',
        [r['C'] for r in tests],
        flush=True,
    )
    return rec


def sources():
    out = []
    for y in (1, 2, 3, 5, 7, 11, 19, 31, 81, 243):
        code, states, full = digits(y, 3, 2, 512, 1)
        require(full, 'full')
        out.append((f'T1_{y}', 3, 2, 1, y, code, states))
    for a, b, M, y in (
        (9, 4, 1, 9264),
        (5, 4, 1, 163),
        (7, 4, 3, 562468),
        (15, 8, 7, 54739102071),
        (243, 128, 115, 2608289966896035103518189240573311),
    ):
        code, states, full = digits(y, a, b, 512, M)
        require(not full, 'not full')
        out.append((f'sparse_{a}_{b}', a, b, M, y, code, states))
    return out


def asymmetric():
    all_sources = sources()
    out = []
    summaries = []
    for name, a, b, M, source, code, states in all_sources:
        counts = dict(banks=0, unavailable=0, proved_empty=0, rank_checks=0, nonzero=0)
        n = min(96, len(code))
        pairs = list(combinations(range(n), 2))
        pairs.sort(
            key=lambda ks: contact(code, *ks, min(len(code) - k for k in ks)),
            reverse=True,
        )
        for cuts in pairs[:120]:
            for d in (0, 1, 2, 3, 4, 6, 8, 12):
                rec = one_bank(
                    name, a, b, M, source, code, states, list(cuts), 1, d, counts
                )
                if rec:
                    out.append(rec)
        for K in (2, 3):
            order = sorted(range(n), key=lambda k: tuple(code[k : k + 32]))
            banks = [sorted(order[i : i + K + 1]) for i in range(len(order) - K)]
            banks.sort(
                key=lambda ks: sum(
                    (
                        contact(code, i, j, min(len(code) - i, len(code) - j))
                        for i, j in combinations(ks, 2)
                    )
                ),
                reverse=True,
            )
            for cuts in banks[:20]:
                for d in (0, 1, 2, 3, 4, 6, 8, 12):
                    rec = one_bank(
                        name, a, b, M, source, code, states, cuts, K, d, counts
                    )
                    if rec:
                        out.append(rec)
        print(name, counts, flush=True)
        summaries.append(
            dict(
                name=name,
                source=source,
                a=a,
                b=b,
                M=M,
                code=code,
                states=states,
                counts=counts,
            )
        )
    return dict(summaries=summaries, nonzero=out)


def actual_spacing():
    from util.joint_probes import EVID, boundary, pairs

    data = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    out = []
    for src in data:
        if src['name'] not in ('Thue_Morse', 'lcg_1'):
            continue
        u, v = map(tuple, src['alphabet'])
        fullcode = tuple(map(int, src['code']))
        N = src['fixed_N']
        word = sum((u if e else v for e in fullcode), ())
        pairs.certify_source(N, word)
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b, M = (3**o, 2**t, 3**o - 2**t)
        Delta = Eu - Ev
        code = fullcode[1:-1]
        S, O, E = boundary.data(u if fullcode[0] else v)
        mod = b ** (len(code) + 1)
        z = boundary.source_mod(N, S, O, E, Delta * mod)
        num = M * z + Ev
        require(num % Delta == 0, 'num % Delta == 0')
        ymod = num // Delta % mod
        states = [ymod]
        curmod = mod
        for e in code:
            numerator = a * states[-1] + M * e
            require(numerator % b == 0, 'numerator % b == 0')
            curmod //= b
            states.append(numerator // b % curmod)
        counts = 0
        hist = {}
        for i, j in combinations(range(96), 2):
            ell = contact(code, i, j, min(len(code) - i, len(code) - j))
            if ell == min(len(code) - i, len(code) - j):
                continue
            modulus = b ** (ell + 1)
            diff = (states[j] - states[i]) % modulus
            require(v2(diff) == t * ell, 'v2(diff) == t * ell')
            counts += 1
            hist[ell] = hist.get(ell, 0) + 1
        out.append(
            dict(
                name=src['name'],
                alphabet=src['alphabet'],
                original_N=N,
                original_start_cut=1,
                S=S,
                O=O,
                E=E,
                a=a,
                b=b,
                M=M,
                Delta=Delta,
                exact_pairs=counts,
                contact_histogram=hist,
            )
        )
        print('actual spacing', src['name'], u, counts, hist, flush=True)
    return out


def two_cut_image():
    from util.joint_probes import EVID, boundary, pairs

    data = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    cases = []
    for src in data:
        if src['name'] not in ('Thue_Morse', 'lcg_1'):
            continue
        u, v = map(tuple, src['alphabet'])
        full = tuple(map(int, src['code']))
        word = sum((u if e else v for e in full), ())
        pairs.certify_source(src['fixed_N'], word)
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b, M, Delta = (3**o, 2**t, 3**o - 2**t, Eu - Ev)
        cases.append(
            dict(
                name=src['name'],
                a=a,
                b=b,
                M=M,
                Delta=Delta,
                Ev=Ev,
                alphabet=[u, v],
                full=full,
                code=full[1:-1],
                original_N=src['fixed_N'],
            )
        )
    for y in (1, 81):
        code, states, full = digits(y, 3, 2, 128, 1)
        require(full, 'full')
        cases.append(
            dict(name=f'T1_{y}', a=3, b=2, M=1, source=y, code=code, states=states)
        )
    code, states, full = digits(9264, 9, 4, 20, 1)
    require(not full, 'not full')
    cases.append(
        dict(name='sparse_9_4', a=9, b=4, M=1, source=9264, code=code, states=states)
    )
    out = []
    for case in cases:
        a, b, M, code = (case[k] for k in ('a', 'b', 'M', 'code'))
        for cuts in ((0, 1), (0, 48)):
            for orders in ((8, 8), (8, 16), (16, 32), (32, 32)):
                if any((cut + m > len(code) for cut, m in zip(cuts, orders))):
                    continue
                d, K = (max(orders), 1)
                mat = matrix(code, cuts, orders, d, K)
                rows = coefficients(mat)
                values = [
                    [ev(row[: d + 1], a, b, d), ev(row[d + 1 :], a, b, d)]
                    for row in rows
                ]
                H = fmpz_mat(values).hnf()
                nonzero = [
                    [int(H[i, j]) for j in range(2)]
                    for i in range(H.nrows())
                    if any(H[i, j] for j in range(2))
                ]
                require(len(nonzero) == 2, 'len(nonzero) == 2')
                index = abs(
                    nonzero[0][0] * nonzero[1][1] - nonzero[0][1] * nonzero[1][0]
                )
                ell = contact(code, *cuts, min(orders))
                s = max(0, min(orders) - ell)
                require(
                    index == b ** (max(orders) + s), 'index == b ** (max(orders) + s)'
                )
                source_residues = []
                for cut, m in zip(cuts, orders):
                    modulus = b**m
                    if 'original_N' in case:
                        u, v = case['alphabet']
                        prefix = sum(
                            (u if e else v for e in case['full'][: cut + 1]), ()
                        )
                        S, O, E = boundary.data(prefix)
                        z = boundary.source_mod(
                            case['original_N'], S, O, E, case['Delta'] * modulus
                        )
                        num = M * z + case['Ev']
                        require(num % case['Delta'] == 0, "num % case['Delta'] == 0")
                        y = num // case['Delta'] % modulus
                    else:
                        y = case['states'][cut]
                    A = a * y % modulus
                    require(
                        all(((M * p - A * q) % modulus == 0 for p, q in values)),
                        'all(((M * p - A * q) % modulus == 0 for p, q in values))',
                    )
                    source_residues.append(A)
                rec = {
                    k: case[k]
                    for k in ('name', 'a', 'b', 'M', 'original_N', 'source')
                    if k in case
                }
                rec.update(
                    cuts=cuts,
                    orders=orders,
                    d=d,
                    K=K,
                    ell_capped=ell,
                    residual_order=s,
                    index=index,
                    index_exponent=max(orders) + s,
                    source_A_residues=source_residues,
                    basis=rows,
                    evaluations=values,
                )
                out.append(rec)
        print(
            'two-cut full image',
            case['name'],
            case.get('alphabet'),
            sum(r['name'] == case['name'] and r['a'] == a for r in out),
            flush=True,
        )
    return out


def weighted_newton(code, cuts, orders):
    """Formal interpolation basis, built without dividing an integer coefficient."""
    L, K = (max(orders), len(cuts) - 1)
    ell = [
        [0 if i == j else contact(code, cuts[i], cuts[j], L) for j in range(K + 1)]
        for i in range(K + 1)
    ]
    remaining = list(range(K + 1))
    selected = []
    exponents = []
    rows = []
    N = [[1] + [0] * (L - 1)]
    while remaining:
        chosen = max(
            remaining, key=lambda i: orders[i] - sum(ell[i][j] for j in selected)
        )
        mu = max(0, orders[chosen] - sum(ell[chosen][j] for j in selected))
        row = [0] * ((L + 1) * (K + 1))
        if mu == L:
            row[len(selected) * (L + 1) + L] = 1
        else:
            for j, poly in enumerate(N):
                for n in range(L - mu):
                    row[j * (L + 1) + n + mu] = poly[n]
        rows.append(row)
        exponents.append(mu)
        F = code[cuts[chosen] : cuts[chosen] + L]
        require(len(F) == L, 'len(F) == L')
        nxt = [[0] * L for _ in range(len(N) + 1)]
        for j, poly in enumerate(N):
            for n, c in enumerate(poly):
                if not c:
                    continue
                nxt[j + 1][n] += c
                for h, e in enumerate(F[: L - n]):
                    nxt[j][n + h] -= c * e
        N = nxt
        selected.append(chosen)
        remaining.remove(chosen)
    for j in range(K + 1):
        row = [0] * ((L + 1) * (K + 1))
        row[j * (L + 1) + L] = 1
        rows.append(row)
    mat = matrix(code, cuts, orders, L, K)
    require(
        fmpz_mat(rows) * mat.transpose() == fmpz_mat(len(rows), mat.nrows()),
        'fmpz_mat(rows) * mat.transpose() == fmpz_mat(len(rows), mat.nrows())',
    )
    return (rows, selected, exponents, ell)


def lattice_index(values, dimension):
    H = fmpz_mat(values).hnf()
    nonzero = [
        [int(H[i, j]) for j in range(dimension)]
        for i in range(H.nrows())
        if any(H[i, j] for j in range(dimension))
    ]
    if len(nonzero) != dimension:
        return None
    return abs(int(fmpz_mat(nonzero).det()))


def general_image():
    from util.joint_probes import EVID, boundary, pairs

    out = []
    data = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    for src in data:
        if src['name'] not in ('Thue_Morse', 'lcg_1') or src['alphabet'] != [
            [2, 3],
            [3, 2],
        ]:
            continue
        u, v = map(tuple, src['alphabet'])
        full = tuple(map(int, src['code']))
        N = src['fixed_N']
        pairs.certify_source(N, sum((u if e else v for e in full), ()))
        code = full[:-1]
        a, b, M, Delta, Ev = (243, 128, 115, 36, 136)
        for cuts in ((0, 1, 2), (0, 24, 48), (0, 48, 80, 95), (0, 8, 16, 24, 32)):
            for orders in (
                tuple(24 for k in cuts),
                tuple((8 + 4 * i for i, k in enumerate(cuts))),
            ):
                L, K = (max(orders), len(cuts) - 1)
                require(max(cuts) + L <= len(code), 'max(cuts) + L <= len(code)')
                rows, selected, mus, contacts = weighted_newton(code, cuts, orders)
                V = [
                    [
                        ev(row[j * (L + 1) : (j + 1) * (L + 1)], a, b, L)
                        for j in range(K + 1)
                    ]
                    for row in rows
                ]
                index = lattice_index(V, K + 1)
                require(index == b ** sum(mus), 'index == b ** sum(mus)')
                points = []
                for cut, m in zip(cuts, orders):
                    mod = b**m
                    S, O, E = boundary.data(
                        sum((u if e else v for e in full[:cut]), ())
                    )
                    z = boundary.source_mod(N, S, O, E, Delta * mod)
                    num = M * z + Ev
                    require(num % Delta == 0, 'num % Delta == 0')
                    points.append(a * (num // Delta) % mod)
                Cmat = [
                    [pow(-A, j) * M ** (K - j) for j in range(K + 1)] for A in points
                ]
                for vec in V:
                    require(
                        all(
                            (
                                sum((c * v for c, v in zip(row, vec))) % b**m == 0
                                for row, m in zip(Cmat, orders)
                            )
                        ),
                        'all((sum((c * v for c, v in zip(row, vec))) % b ** m == 0 for row, m in zip(Cmat, orders)))',
                    )
                augmented = [list(row) for row in zip(*Cmat)]
                augmented.extend(
                    [
                        [b ** orders[i] if i == j else 0 for j in range(K + 1)]
                        for i in range(K + 1)
                    ]
                )
                g = lattice_index(augmented, K + 1)
                expected = b ** sum(orders) // g
                require(expected == index, 'expected == index')
                rec = dict(
                    name=src['name'],
                    original_N=N,
                    a=a,
                    b=b,
                    M=M,
                    cuts=cuts,
                    orders=orders,
                    selected=selected,
                    exponents=mus,
                    contacts=contacts,
                    index=index,
                    index_exponent=sum(mus),
                    points_mod=points,
                    rows=rows,
                    evaluations=V,
                )
                out.append(rec)
                print('Newton full image', src['name'], cuts, orders, mus, flush=True)
    low = []
    for obj in json.loads((HERE / 'joint_banks.json').read_text()):
        if not obj['kernel_dimension']:
            continue
        source = next(
            s
            for s in data
            if s['name'] == obj['name'] and s['alphabet'] == [[2, 3], [3, 2]]
        )
        code = tuple(map(int, source['code']))
        rows, selected, mus, contacts = weighted_newton(
            code, obj['positions'], [obj['m']] * (obj['K'] + 1)
        )
        V = obj['evaluated_Y_coefficients']
        idx = lattice_index(V, obj['K'] + 1)
        base = 128 ** sum(mus)
        rec = dict(
            name=obj['name'],
            original_N=source['fixed_N'],
            cuts=obj['positions'],
            m=obj['m'],
            d=obj['d'],
            K=obj['K'],
            rank=obj['evaluated_rank'],
            base_index=base,
            index=idx,
        )
        degree_counts = {}
        for vec in V:
            degree = max((j for j, c in enumerate(vec) if c), default=-1)
            degree_counts[degree] = degree_counts.get(degree, 0) + 1
            if degree == 0:
                require(
                    vec[0] * 115 ** obj['K'] % 128 ** obj['m'] == 0,
                    "vec[0] * 115 ** obj['K'] % 128 ** obj['m'] == 0",
                )
                require(
                    abs(vec[0]) * 115 ** obj['K'] >= 128 ** obj['m'],
                    "abs(vec[0]) * 115 ** obj['K'] >= 128 ** obj['m']",
                )
            elif degree > 0:
                require(
                    source['fixed_N'] >= 7 * obj['m'],
                    "source['fixed_N'] >= 7 * obj['m']",
                )
        rec['evaluated_degree_counts'] = degree_counts
        rec['cancellation_aware_price_excludes_no_original_source'] = True
        if idx:
            require(idx % base == 0, 'idx % base == 0')
            ratio = idx // base
            rec.update(extra_index=ratio, extra_v2=v2(ratio), extra_v3=0)
            while ratio % 3 == 0:
                ratio //= 3
                rec['extra_v3'] += 1
            print(
                'low degree image',
                rec['name'],
                rec['K'],
                'extra v2',
                rec['extra_v2'],
                'extra v3',
                rec['extra_v3'],
                'extra bits',
                (idx // base).bit_length(),
                flush=True,
            )
        else:
            print(
                'low degree image',
                rec['name'],
                rec['K'],
                'rank',
                rec['rank'],
                flush=True,
            )
        low.append(rec)
    return dict(full_degree=out, low_degree=low)
