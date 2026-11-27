"""Exact degree-filtered banks and original-state pairing checks."""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from paths import EVID, OUTPUT

from flint import fmpz_mat  # noqa: E402
from util.boundary import require  # noqa: E402
from util.joint_images import contact, matrix, weighted_newton  # noqa: E402
from util.nonlinear import digits, ev  # noqa: E402

OUT = OUTPUT / 'filtration.json'


def kernel(mat, width):
    """Saturated integer kernel of the formal conditions (rows = coefficient vectors)."""
    if mat.nrows() == 0:
        return [[int(i == j) for j in range(width)] for i in range(width)]
    trans = mat.transpose()
    H, U = trans.hnf(transform=True)
    require(U * trans == H and abs(int(U.det())) == 1, 'unimodular HNF')
    ker = [
        [int(U[i, j]) for j in range(U.ncols())]
        for i in range(H.nrows())
        if not any(H[i, j] for j in range(H.ncols()))
    ]
    if ker:
        L = fmpz_mat(ker).lll()
        require(L * trans == fmpz_mat(L.nrows(), trans.ncols()), 'kernel check')
        ker = [[int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())]
    return ker


def hnf_rows(rows, width):
    if not rows:
        return []
    H = fmpz_mat(rows).hnf()
    return [
        [int(H[i, j]) for j in range(width)]
        for i in range(H.nrows())
        if any(H[i, j] for j in range(width))
    ]


def norm1(poly):
    return sum(map(abs, poly))


def two_cut(code, cuts, orders, d, a, b):
    """Check P = X^s Q exactly as lattices at X-degree <= d (K = 1)."""
    c0, c1 = cuts
    m0, m1 = orders
    cap = min(len(code) - c0, len(code) - c1)
    ell = contact(code, c0, c1, cap)
    lo, hi = (0, 1) if m0 <= m1 else (1, 0)
    m_lo, m_hi = orders[lo], orders[hi]
    s = max(0, m_lo - ell)
    if ell == cap and m_lo > ell:
        return None
    W = d + 1
    two = kernel(matrix(code, list(cuts), list(orders), d, 1), 2 * W)
    if d - s < 0:
        one_shift = []
    else:
        w = d - s + 1
        one = kernel(matrix(code, [cuts[hi]], [m_hi - s], d - s, 1), 2 * w)
        one_shift = [[0] * s + row[:w] + [0] * s + row[w:] for row in one]
    same = hnf_rows(two, 2 * W) == hnf_rows(one_shift, 2 * W)
    require(same, f'two-cut reduction {cuts} {orders} d={d}')
    # evaluated images: p = a^d P(x) = b^s * a^(d-s) Q(x)
    imgs = [[ev(r[:W], a, b, d), ev(r[W:], a, b, d)] for r in two]
    for r in imgs:
        require(r[0] % b**s == 0 and r[1] % b**s == 0, 'b^s divides evaluation')
    norms = sorted(max(norm1(r[:W]), norm1(r[W:])) for r in two)
    capped = ell == cap
    return dict(
        cuts=list(cuts),
        orders=list(orders),
        d=d,
        ell=ell,
        ell_capped=capped,
        s=s,
        dimension=len(two),
        reduced_order=m_hi - s,
        reduced_degree=d - s,
        lattice_equal=same,
        witness_norms=norms[:4],
        image_rank=(fmpz_mat(imgs).rank() if imgs else 0),
    )


def fixture(name, alphabet):
    data = json.loads((EVID / 'assets/positive_pairs.json').read_text())[
        'fixed_sources'
    ]
    src = next(s for s in data if s['name'] == name and s['alphabet'] == alphabet)
    return tuple(map(int, src['code'])), src['fixed_N']


def test_two_cut():
    out = []
    a, b = 243, 128
    for name in ('Thue_Morse', 'lcg_1'):
        code, N = fixture(name, [[2, 3], [3, 2]])
        # the brief's bank and its unequal-order variants
        cases = [((0, 48), (32, 32), 19)]
        for orders in (
            (16, 32),
            (24, 32),
            (32, 40),
            (40, 32),
            (32, 64),
            (48, 64),
            (64, 64),
        ):
            for d in (8, 12, 19, 24, 32, 38, 48, 64):
                if max(orders) + 48 <= len(code) and d <= max(orders):
                    cases.append(((0, 48), orders, d))
        # contact-rich pairs (genuine s > 0) among the first 64 cuts
        pairs = sorted(
            combinations(range(64), 2),
            key=lambda ks: -contact(code, ks[0], ks[1], len(code) - ks[1]),
        )[:6]
        for cuts in pairs:
            for orders in ((16, 24), (24, 24), (24, 32)):
                for d in (8, 12, 16, 20, 24):
                    if max(cuts) + max(orders) <= len(code) and d <= max(orders):
                        cases.append((cuts, orders, d))
        for cuts, orders, d in cases:
            rec = two_cut(code, cuts, orders, d, a, b)
            if rec:
                rec.update(name=name, original_N_bits=N.bit_length())
                out.append(rec)
    code, states, full = digits(1, 3, 2, 160, 1)
    require(full, 'T1 full')
    for cuts in ((0, 48), (27, 84), (5, 19)):
        for orders in ((16, 32), (32, 32), (24, 40)):
            for d in (8, 16, 24, 32):
                if max(cuts) + max(orders) <= len(code) and d <= max(orders):
                    rec = two_cut(code, cuts, orders, d, 3, 2)
                    if rec:
                        rec.update(name='T1_w0_1')
                        out.append(rec)
    return out


def test_three_cut():
    """Weighted Newton selection and degree-filtered slices for cuts 0/24/48, orders 8/12/16."""
    out = []
    a, b = 243, 128
    for name in ('Thue_Morse', 'lcg_1'):
        full, N = fixture(name, [[2, 3], [3, 2]])
        code = full[:-1]
        cuts, orders = [0, 24, 48], [8, 12, 16]
        rows, selected, mus, ell = weighted_newton(code, cuts, orders)
        L, K = max(orders), 2
        slices = []
        for d in range(0, L + 1):
            mat = matrix(code, cuts, orders, d, K)
            W = d + 1
            ker = kernel(mat, 3 * W)
            imgs = [
                [ev(r[j * W : (j + 1) * W], a, b, d) for j in range(3)] for r in ker
            ]
            rank = fmpz_mat(imgs).rank() if imgs else 0
            index = None
            if rank == 3:
                H = hnf_rows(imgs, 3)
                index = abs(int(fmpz_mat(H).det()))
            rec = dict(d=d, dimension=len(ker), image_rank=rank)
            if index is not None:
                base = b ** sum(mus)
                require(index % base == 0, 'image inside congruence lattice')
                extra = index // base
                rec.update(
                    extra_index_bits=extra.bit_length() - 1 if extra else None,
                    extra_index=str(extra),
                )
            # degenerate reduction: if mu_1 = mu_2 = 0, only the first selected
            # tail's condition remains
            if mus[1] == 0 and mus[2] == 0:
                s0 = selected[0]
                one = kernel(matrix(code, [cuts[s0]], [orders[s0]], d, K), 3 * W)
                require(
                    hnf_rows(one, 3 * W) == hnf_rows(ker, 3 * W),
                    'degenerate three-cut bank = one tail',
                )
                rec['equals_one_tail'] = True
            if ker:
                rec['witness_norm'] = min(
                    max(norm1(r[j * W : (j + 1) * W]) for j in range(3)) for r in ker
                )
            slices.append(rec)
        out.append(
            dict(
                name=name,
                original_N_bits=N.bit_length(),
                cuts=cuts,
                orders=orders,
                selected=selected,
                mu=mus,
                contacts=ell,
                slices=slices,
            )
        )
    return out


def lcg_low_rank():
    """The retained lower-rank LCG bank: cuts 23,27,46,94, m=32, d=19, K=3."""
    a, b = 243, 128
    code, N = fixture('lcg_1', [[2, 3], [3, 2]])
    cuts, m, d, K = [23, 27, 46, 94], 32, 19, 3
    W = d + 1
    ker = kernel(matrix(code, cuts, [m] * 4, d, K), (K + 1) * W)
    recs = []
    for r in ker:
        ps = [r[j * W : (j + 1) * W] for j in range(K + 1)]
        spec = [ev(p, a, b, d) for p in ps]
        ydeg = max((j for j, c in enumerate(spec) if c), default=-1)
        xdeg = [max((i for i, c in enumerate(p) if c), default=-1) for p in ps]
        low = [min((i for i, c in enumerate(p) if c), default=None) for p in ps]
        recs.append(
            dict(
                spec_Ydegree=ydeg,
                Xdegree=xdeg,
                Xorder=low,
                norm=max(norm1(p) for p in ps),
            )
        )
    contacts = {f'{i},{j}': contact(code, i, j, m) for i, j in combinations(cuts, 2)}
    return dict(cuts=cuts, m=m, d=d, K=K, contacts=contacts, rows=recs)


def pairing_identity():
    """J(B) = b^(d+1) sum_i beta_i y_(d+1-i) for A = (BF)_<=d, exactly, on actual orbits."""
    out = []
    srcs = [
        ('T1_1', 3, 2, 1, 1, 64),
        ('T1_81', 3, 2, 1, 81, 64),
        ('sparse_9_4', 9, 4, 1, 9264, 19),
        ('GE_bin_root18', 243, 128, 115, 2608289966896035103518189240573311, 18),
    ]
    import random

    rng = random.Random(20261028)
    for name, a, b, M, y0, cap in srcs:
        code, states, _ = digits(y0, a, b, cap, M)
        n = len(code)
        A0 = a * y0
        checks = 0
        for d in range(0, n - 1):
            for _ in range(6):
                beta = [rng.randint(-50, 50) for _ in range(d + 1)]
                # A = truncation of B*F to degree d
                BF = [
                    sum(beta[i] * code[h - i] for i in range(d + 1) if 0 <= h - i < n)
                    for h in range(d + 1)
                ]
                J = ev(BF, a, b, d) * M + A0 * ev(beta, a, b, d)
                pair = b ** (d + 1) * sum(
                    beta[i] * states[d + 1 - i] for i in range(d + 1)
                )
                require(J == pair, f'pairing identity {name} d={d}')
                checks += 1
        out.append(
            dict(name=name, a=a, b=b, M=M, source=str(y0), length=n, checks=checks)
        )
    return out


def main():
    res = {}
    res['two_cut'] = test_two_cut()
    print(
        'two-cut cases',
        len(res['two_cut']),
        'all lattice-equal',
        all(r['lattice_equal'] for r in res['two_cut']),
        flush=True,
    )
    for r in res['two_cut'][:3]:
        print(' ', r, flush=True)
    res['three_cut'] = test_three_cut()
    for r in res['three_cut']:
        print(
            'three-cut',
            r['name'],
            'selected',
            r['selected'],
            'mu',
            r['mu'],
            'contacts',
            r['contacts'],
            flush=True,
        )
        for s in r['slices']:
            print('   ', s, flush=True)
    res['lcg_low_rank'] = lcg_low_rank()
    print('lcg low rank', json.dumps(res['lcg_low_rank']), flush=True)
    res['pairing'] = pairing_identity()
    print('pairing', res['pairing'], flush=True)
    OUT.write_text(json.dumps(res, indent=1, default=str) + '\n')


if __name__ == '__main__':
    main()
