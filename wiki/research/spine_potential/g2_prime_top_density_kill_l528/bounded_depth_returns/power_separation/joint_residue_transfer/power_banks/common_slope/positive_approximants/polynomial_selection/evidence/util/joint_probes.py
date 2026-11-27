"""Exact saturated-row, digit-array and common-tail tests.

Each fixture keeps its original ordinary source. HNF is exact; LLL only
returns a witness basis, with no assertion of shortest vectors.
"""

from __future__ import annotations

import json
from itertools import combinations
from math import ceil, gcd, log2
from pathlib import Path

from flint import fmpq_poly, fmpz_mat
from util import boundary, pairs
from util.boundary import require
from util.diagonal_support import kernel
from util.nonlinear import digits, ev, evaluate, series_powers

EVID = Path(__file__).resolve().parent.parent
HERE = EVID / 'output' / 'joint_interpolation'


def exact_basis(word, h):
    """Saturated B kernel, then the induced A. HNF transform is unimodular."""
    mat = fmpz_mat([[word[n - i] for n in range(h + 1, 2 * h)] for i in range(h + 1)])
    H, U = mat.hnf(transform=True)
    require(
        U * mat == H and abs(int(U.det())) == 1,
        'H == U * mat and abs(int(U.det())) == 1',
    )
    basis = [
        [int(U[r, c]) for c in range(U.ncols())]
        for r in range(H.nrows())
        if not any(H[r, c] for c in range(H.ncols()))
    ]
    reduced = fmpz_mat(basis).lll()
    require(
        reduced * mat == fmpz_mat(reduced.nrows(), mat.ncols()),
        'reduced * mat == fmpz_mat(reduced.nrows(), mat.ncols())',
    )
    rows = []
    for j in range(reduced.nrows()):
        B = [int(reduced[j, i]) for i in range(h + 1)]
        A = [sum(B[i] * word[n - i] for i in range(n + 1)) for n in range(h + 1)]
        require(
            all(
                sum(B[i] * word[n - i] for i in range(h + 1)) == 0
                for n in range(h + 1, 2 * h)
            ),
            'all((sum((B[i] * word[n - i] for i in range(h + 1))) == 0 for n in range(h + 1, 2 * h)))',
        )
        rows.append((A, B))
    result = {'dimension': len(rows), 'rows': rows}
    if len(rows) == 2:
        u, v = (rows[0][1], rows[1][1])
        minors = [u[i] * v[j] - u[j] * v[i] for i, j in combinations(range(h + 1), 2)]
        g = gcd(*minors)
        require(g == 1, 'g == 1')
        n2 = sum(x * x for x in minors)
        C = max(sum(map(abs, poly)) for row in rows for poly in row)
        result.update(
            pluecker_gcd=g,
            covol_squared=n2,
            floor_bits=log2(n2) / 4,
            C=C,
            C_bits=C.bit_length(),
            C_le_8m=8 ** (2 * h) >= C,
        )
    return result


def cofactor_tests():
    sources = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    out = []
    for src in sources:
        if src['name'] not in ('lcg_1', 'Thue_Morse'):
            continue
        u, v = map(tuple, src['alphabet'])
        code = tuple(map(int, src['code']))
        N = src['fixed_N']
        pairs.certify_source(N, sum((u if e else v for e in code), ()))
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b = (3**o, 2**t)
        Q, M = (a - b, (a - b) * (Eu - Ev))
        tests = []
        for m in (32, 64, 96, 128):
            require(m <= len(code), 'm <= len(code)')
            h = m // 2
            rec = exact_basis(code[:m], h)
            modulus = b**m
            A0 = a * (Q * boundary.source_mod(N, 0, 0, 0, modulus) + Ev) % modulus
            V = [(ev(A, a, b, h), ev(B, a, b, h)) for A, B in rec['rows']]
            require(
                all(((A0 * q + M * p) % modulus == 0 for p, q in V)),
                'all(((A0 * q + M * p) % modulus == 0 for p, q in V))',
            )
            rec.update(
                m=m,
                evaluation_rank=int(fmpz_mat(V).rank()),
                source_A0_mod_bm=A0,
                evaluations=V,
            )
            if rec['dimension'] == 2:
                rec['maximum_source_gain_bits'] = (2 * t - log2(a)) * h - rec[
                    'floor_bits'
                ]
            tests.append(rec)
        out.append(
            {
                'name': src['name'],
                'alphabet': src['alphabet'],
                'original_N': N,
                'a': a,
                'b': b,
                'M': M,
                'tests': tests,
            }
        )
        print(
            'saturated',
            src['name'],
            u,
            [
                (r['m'], r['dimension'], r.get('C_bits'), r.get('C_le_8m'))
                for r in tests
            ],
            flush=True,
        )
    require(len(out) == 6, 'len(out) == 6')
    for nu in (5, 11, 23):
        code, _, full = digits(3 ** (nu - 1), 3, 2, 128)
        require(full, 'full')
        tests = []
        for m in (32, 64, 96, 128):
            h = m // 2
            rec = exact_basis(code[:m], h)
            V = [(ev(A, 3, 2, h), ev(B, 3, 2, h)) for A, B in rec['rows']]
            values = [3**nu * q + p for p, q in V]
            require(
                all(v % 2**m == 0 for v in values),
                'all((v % 2 ** m == 0 for v in values))',
            )
            rec.update(m=m, values=values, evaluation_rank=int(fmpz_mat(V).rank()))
            if rec['dimension'] == 2:
                require(
                    (3**nu + 1) * 3**h * rec['C'] >= 2**m,
                    "(3 ** nu + 1) * 3 ** h * rec['C'] >= 2 ** m",
                )
            tests.append(rec)
        out.append({'name': 'T1_fixed_power', 'nu': nu, 'tests': tests})
    return out


def dictionary():
    out = []
    for z, e in ((3164, 1), (680, 0)):
        zp, rem = divmod(243 * z + 136 + 36 * e, 128)
        require(rem == 0, 'rem == 0')
        w, wp = (115 * z + 136, 115 * zp + 136)
        require(w % 36 == 0 and wp % 36 == 0, 'w % 36 == 0 and wp % 36 == 0')
        y, yp = (w // 36, wp // 36)
        Y, Yp, s = (2 * y + 1, 2 * yp + 1, 2 * e - 1)
        require(128 * yp == 243 * y + 115 * e, '128 * yp == 243 * y + 115 * e')
        require(128 * Yp == 243 * Y + 115 * s, '128 * Yp == 243 * Y + 115 * s')
        require(y % 115 == yp % 115 == 106, 'y % 115 == yp % 115 == 106')
        require(Y % 115 == Yp % 115 == 98, 'Y % 115 == Yp % 115 == 98')
        require((Y + s) % 256 == 0, '(Y + s) % 256 == 0')
        out.append(
            dict(
                z=z,
                e=e,
                y=y,
                yp=yp,
                Y=Y,
                Yp=Yp,
                s=s,
                unshifted_signed_error=128 * yp - 243 * y - 115 * s,
            )
        )
    return out


def residue_tree(a, b, c, modulus, depth):
    """All 2^m finite words, root residues only; changing roots is disclosed."""
    M = a - b
    residues = [0]
    bm = 1
    summaries = []
    for m in range(1, depth + 1):
        bm *= b
        inva = pow(a, -1, bm)
        residues = [(b * r - M * e) * inva % bm for r in residues for e in (0, 1)]
        require(len(residues) == 2**m, 'len(residues) == 2 ** m')
        if m <= 10:
            require(
                len(set(residues)) == len(residues),
                'len(set(residues)) == len(residues)',
            )
        invbm = pow(bm, -1, modulus) if modulus > 1 else 0

        def first_positive(r):
            k = (c - r) * invbm % modulus if modulus > 1 else 0
            y = r + bm * k
            return y if y else bm * modulus

        best = min(map(first_positive, residues))
        code, states, full = digits(best, a, b, m + 100, M)
        require(len(code) >= m, 'len(code) >= m')
        summaries.append(
            dict(
                m=m,
                minimum_source=best,
                source_bits=best.bit_length(),
                lifetime=len(code),
                censored=full,
                excess_over_heuristic=m - log2(best) / (log2(b) - 1),
            )
        )
        if m in (4, 8, 12, 16, depth):
            print(
                'residues',
                a,
                b,
                m,
                best,
                'lifetime',
                len(code),
                'censored',
                full,
                flush=True,
            )
    return dict(a=a, b=b, M=M, coset=c, coset_modulus=modulus, tests=summaries)


def digit_array():
    a, b, M, m = (243, 128, 115, 10)
    bm = b**m
    inva = pow(a, -1, bm)
    checks = 0
    example = None
    for mask in range(2**m):
        code = [mask >> j & 1 for j in range(m)]
        root = (
            -M * sum((e * b**j * pow(inva, j + 1, bm) for j, e in enumerate(code))) % bm
        )
        root += bm * ((106 - root) * pow(bm, -1, 115) % 115)
        if root == 0:
            root += 115 * bm
        actual, states, _ = digits(root, a, b, m, M)
        require(actual == code, 'actual == code')
        for k in range(m):
            for ell in range(1, m - k + 1):
                mod = b**ell
                r = (
                    -M
                    * sum(code[k + j] * b**j * pow(a, -j - 1, mod) for j in range(ell))
                    % mod
                )
                require(states[k] % mod == r, 'states[k] % mod == r')
                require(states[k] % 115 == 106, 'states[k] % 115 == 106')
                checks += 1
        if mask == 311:
            example = dict(source=root, code=code, states=states)
    return dict(words=2**m, triangular_constraints=checks, example=example)


def nonlinear_test(name, code, a, b, A0, M, d, K):
    m = len(code)
    mons = [(i, j) for j in range(K + 1) for i in range(d + 1)]
    rows = kernel(code, mons)
    tests = []
    common = None
    for row in rows:
        ps = [row[j * (d + 1) : (j + 1) * (d + 1)] for j in range(K + 1)]
        J = evaluate(ps, a, b, A0, M)
        require(J % b**m == 0, 'J % b ** m == 0')
        paid = a**d * sum(
            (
                sum(map(abs, p)) * abs(A0) ** j * abs(M) ** (K - j)
                for j, p in enumerate(ps)
            )
        )
        require(abs(J) <= paid, 'abs(J) <= paid')
        short = paid < b**m
        if short:
            require(J == 0, 'J == 0')
            coeffs = [ev(p, a, b, d) for p in ps]
            poly = fmpq_poly(coeffs)
            if poly:
                common = poly if common is None else common.gcd(poly)
        tests.append(
            dict(
                coefficients=row,
                J=J,
                paid=paid,
                below_price=short,
                max_coefficient=max(map(abs, row)),
            )
        )
    rec = dict(
        name=name,
        m=m,
        d=d,
        K=K,
        a=a,
        b=b,
        A0=A0,
        M=M,
        code=code,
        rows=tests,
        short_count=sum(r['below_price'] for r in tests),
        zero_count=sum(r['J'] == 0 for r in tests),
        common_specialized_factor=str(common),
        price_bits_even_at_C1=d * log2(a) + K * log2(abs(A0) + abs(M)),
        precision_bits=m * log2(b),
    )
    print(
        'nonlinear',
        {k: v for k, v in rec.items() if k not in ('code', 'rows')},
        flush=True,
    )
    return rec


def nonlinear():
    sparse, _, full = digits(9264, 9, 4, 20)
    require(not full and len(sparse) == 19, 'not full and len(sparse) == 19')
    t1, _, full = digits(9264, 3, 2, 19)
    require(full, 'full')
    out = [
        nonlinear_test('sparse_same_fixed_source', sparse, 9, 4, 83376, 1, 4, 7),
        nonlinear_test('complete_same_fixed_source', t1, 3, 2, 27792, 1, 4, 7),
    ]
    t1, _, full = digits(1, 3, 2, 128)
    require(full, 'full')
    out.append(nonlinear_test('complete_Siegel_regime', t1, 3, 2, 3, 1, 42, 5))
    candidates = [(ceil(38 / (K + 1)) - 1, K) for K in range(1, 38)]
    costs = [(d * log2(9) + K * log2(83377), d, K) for d, K in candidates]
    out.append(dict(finite_sparse_best_C1_price=min(costs), available_precision=38))
    return out


def joint_tail_test():
    """One polynomial for K+1 actual tails; all positions share one source."""
    sources = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    cases = [
        (s['name'], tuple(map(int, s['code'])), s['fixed_N'])
        for s in sources
        if s['alphabet'] == [[2, 3], [3, 2]] and s['name'] in ('Thue_Morse', 'lcg_1')
    ]
    code, _, full = digits(1, 3, 2, 128)
    require(full, 'full')
    cases.append(('T1_w0_1', code, None))
    out = []
    for name, code, original_N in cases:
        for m in (32, 64):
            for K in (1, 2, 3):
                r, d = (K + 1, 3 * m // 5)
                suffixes = sorted(
                    range(len(code) - m + 1), key=lambda k: tuple(code[k : k + m])
                )

                def contact(i, j):
                    return next((n for n in range(m) if code[i + n] != code[j + n]), m)

                def bank_D(positions):
                    return max(
                        sum(contact(i, j) for j in positions if j != i)
                        for i in positions
                    )

                cluster = max(
                    (suffixes[i : i + r] for i in range(len(suffixes) - r + 1)),
                    key=bank_D,
                )
                for label, positions in (
                    ('consecutive', list(range(r))),
                    ('cluster', sorted(cluster)),
                ):
                    matrix_rows = []
                    for start in positions:
                        fs = series_powers(code[start : start + m], K)
                        matrix_rows.extend(
                            [
                                [
                                    fs[j][n - i] if n >= i else 0
                                    for j in range(K + 1)
                                    for i in range(d + 1)
                                ]
                                for n in range(m)
                            ]
                        )
                    mat = fmpz_mat(matrix_rows)
                    dim = (d + 1) * (K + 1) - int(mat.rank())
                    D = bank_D(positions)
                    if d < m - D:
                        require(dim == 0, 'dim == 0')
                    rec = dict(
                        name=name,
                        original_N=original_N,
                        m=m,
                        d=d,
                        K=K,
                        positions=positions,
                        choice=label,
                        contact_sum=D,
                        kernel_dimension=dim,
                        degree_floor=max(0, m - D),
                        pair_contacts=[
                            [i, j, contact(i, j)] for i, j in combinations(positions, 2)
                        ],
                    )
                    if dim:
                        trans = mat.transpose()
                        H, U = trans.hnf(transform=True)
                        require(
                            U * trans == H and abs(int(U.det())) == 1,
                            'H == U * trans and abs(int(U.det())) == 1',
                        )
                        rows = [
                            [int(U[i, j]) for j in range(U.ncols())]
                            for i in range(H.nrows())
                            if not any(H[i, j] for j in range(H.ncols()))
                        ]
                        L = fmpz_mat(rows).lll()
                        require(
                            L * trans == fmpz_mat(dim, trans.ncols()),
                            'L * trans == fmpz_mat(dim, trans.ncols())',
                        )
                        a, b = (3, 2) if original_N is None else (243, 128)
                        rows = [
                            [int(L[i, j]) for j in range(L.ncols())] for i in range(dim)
                        ]
                        evaluated = [
                            [
                                ev(row[j * (d + 1) : (j + 1) * (d + 1)], a, b, d)
                                for j in range(K + 1)
                            ]
                            for row in rows
                        ]
                        rec.update(
                            rows=rows,
                            evaluated_Y_coefficients=evaluated,
                            evaluated_rank=int(fmpz_mat(evaluated).rank()),
                            C=min(
                                max(
                                    sum(map(abs, row[j * (d + 1) : (j + 1) * (d + 1)]))
                                    for j in range(K + 1)
                                )
                                for row in rows
                            ),
                        )
                    out.append(rec)
                    print(
                        'joint',
                        name,
                        label,
                        m,
                        K,
                        'cuts',
                        positions,
                        'D',
                        D,
                        'dimension',
                        dim,
                        flush=True,
                    )
    return out
