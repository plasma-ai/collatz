"""Exact full integer basis at a two-phase reset window, then paid filtering.

For h>=2,m>=2, d=m-1,D=hm,L=2hm. No cofinal height assertion.
"""

from checks import require
from math import lcm, log2
from flint import fmpz_mat, fmpq_mat, fmpz_poly
from source import conv, reset_source, pair_record, v2
from degree_update import raw_kernel, weighted_graph
from prefix_filter import source, matrix_norm, rowlist
from image_fibers import log
from contact_update import vp


def phase_basis(h, m):
    D = h * m
    L = 2 * D
    t = (h - 1) * m
    UA = [0] * (D + 1)
    UB = [0] * (D + 1)
    UA[t] = 1
    UB[t] = 1
    UB[D] = -2
    C = [0] * (D + 2)
    C[0] = 1
    for j in range(1, h + 1):
        C[j * m] += 2**j
        C[j * m + 1] -= 2**j
    E = [0] * (D + 2)
    E[0] = 1
    E[m + 1] = -2
    C[t] -= 1
    E[t] -= 1
    E[D] += 2
    VA, ra = divmod(fmpz_poly(C), fmpz_poly([-1, 1]))
    VB, rb = divmod(fmpz_poly(E), fmpz_poly([-1, 1]))
    require(not ra and (not rb), 'not ra and (not rb)')
    VA = [int(VA[j]) for j in range(D + 1)]
    VB = [int(VB[j]) for j in range(D + 1)]
    require(UB[0] * VB[t] - UB[t] * VB[0] == 1, 'UB[0] * VB[t] - UB[t] * VB[0] == 1')
    require(VA[D] == -(2**h) and VB[D] == 0, 'VA[D] == -2 ** h and VB[D] == 0')
    determinant = fmpz_poly(UA) * fmpz_poly(VB) - fmpz_poly(VA) * fmpz_poly(UB)
    require(
        determinant == -(2 ** (h + 1)) * fmpz_poly([0] * L + [1]),
        'determinant == -2 ** (h + 1) * fmpz_poly([0] * L + [1])',
    )
    c = reset_source('ramp', h, m - 1, 4 * D + 100)
    for A, B in [(UA, UB), (VA, VB)]:
        require(conv(B, c, D + 1) == A, 'conv(B, c, D + 1) == A')
        err = conv(B, c, L + 2)
        require(not any(err[D + 1 : L]), 'not any(err[D + 1:L])')
        require(
            err[L] == (-(2 ** (h + 1)) if B == UB else -(2 ** (h + 1))),
            'err[L] == (-2 ** (h + 1) if B == UB else -2 ** (h + 1))',
        )
    K = fmpz_mat([UB, VB])
    w = [2**j * 3 ** (D - j) for j in range(D + 1)]
    I = fmpz_mat(
        [
            [
                sum((B[j] * w[j] for j in range(D + 1))),
                sum((A[j] * w[j] for j in range(D + 1))),
            ]
            for A, B in [(UA, UB), (VA, VB)]
        ]
    )
    require(
        abs(int(I.det())) == 2 ** (L + h + 1), 'abs(int(I.det())) == 2 ** (L + h + 1)'
    )
    require(int(I[1, 0]) % 2, 'int(I[1, 0]) % 2')
    return (K, c, I)


def small_checks():
    rows = []
    for h in range(2, 8):
        for m in [2, 3, 5, 8]:
            K, c, I = phase_basis(h, m)
            D = h * m
            L = 2 * D
            raw = raw_kernel(c, D, L)
            require(raw.nrows() == 2, 'raw.nrows() == 2')
            t = (h - 1) * m
            square = fmpq_mat([[K[i, j] for j in [0, t]] for i in range(2)])
            trans = (
                fmpq_mat([[raw[i, j] for j in [0, t]] for i in range(2)]) * square.inv()
            )
            require(
                all((x.denominator == 1 for x in trans)) and abs(trans.det()) == 1,
                'all((x.denominator == 1 for x in trans)) and abs(trans.det()) == 1',
            )
            require(
                trans * fmpq_mat(K) == fmpq_mat(raw),
                'trans * fmpq_mat(K) == fmpq_mat(raw)',
            )
            for B in rowlist(K):
                rec = pair_record(B, c, D, L, m - 1)
                require(
                    rec['V'] + v2(int(rec['gcd'])) == L + h + 1,
                    "rec['V'] + v2(int(rec['gcd'])) == L + h + 1",
                )
                A = conv(B, c, D + 1)
                w = [2**j * 3 ** (D - j) for j in range(D + 1)]
                cost = sum((abs(A[j]) * w[j] for j in range(D + 1))) + 3 ** (
                    m - 1
                ) * sum((abs(B[j]) * w[j] for j in range(D + 1)))
                require(
                    cost <= 64 * 3 ** ((h + 1) * m - 1),
                    'cost <= 64 * 3 ** ((h + 1) * m - 1)',
                )
                lower = (2 * h - (h + 1) * log2(3)) * m + h - 5 + log2(3)
                require(
                    rec['paid_margin'] >= lower - 1e-06,
                    "rec['paid_margin'] >= lower - 1e-06",
                )
            wp = [2**j * 5 ** (D - j) for j in range(D + 1)]
            Ip = fmpz_mat(
                [
                    [
                        sum((B[j] * wp[j] for j in range(D + 1))),
                        sum((a * wp[j] for j, a in enumerate(conv(B, c, D + 1)))),
                    ]
                    for B in rowlist(K)
                ]
            )
            require(
                abs(int(Ip.det())) == 2 ** (L + h + 1),
                'abs(int(Ip.det())) == 2 ** (L + h + 1)',
            )
            require(2 * h - (h + 1) * log2(5) < 0, '2 * h - (h + 1) * log2(5) < 0')
            rows.append(
                dict(
                    h=h,
                    m=m,
                    D=D,
                    L=L,
                    saturated=True,
                    evaluation_index=str(abs(int(I.det()))),
                )
            )
    return rows


def actual_controls():
    out = []
    for h, m in [(2, 3), (4, 6)]:
        K, c, J = phase_basis(h, m)
        D = h * m
        L = 2 * D
        V0 = L + h + 1
        d = m - 1
        depths = [d] + [m] * h + [m + 1] * h
        word = []
        for dd in depths:
            word.extend([1] * dd + [0])
        for p, sign in [(3, 1), (3, -1), (5, 1)]:
            residue = 0
            pp = 1
            carry = 0
            for t, bit in enumerate(word):
                if (pp * residue + carry >> t) % 2 != bit:
                    residue += 2**t
                if bit:
                    carry = p * carry + sign * 2**t
                    pp *= p
            seed = residue + 2 ** len(word)
            x = seed
            for bit in word:
                require(x % 2 == bit, 'x % 2 == bit')
                x = (p * x + sign) // 2 if bit else x // 2
                require(x > 0, 'x > 0')
            yy = (p - 2) * seed + sign
            require(v2(yy) == d, 'v2(yy) == d')
            bank = yy // 2**d
            w = [2**j * p ** (D - j) for j in range(D + 1)]
            values = []
            for B in rowlist(K):
                A = conv(B, c, D + 1)
                a = sum((A[j] * w[j] for j in range(D + 1)))
                b = sum((B[j] * w[j] for j in range(D + 1)))
                val = sign * a + p**d * b * bank
                require(val and v2(val) == V0, 'val and v2(val) == V0')
                values.append(str(val))
            out.append(
                dict(
                    h=h,
                    m=m,
                    multiplier=p,
                    sign=sign,
                    seed=str(seed),
                    bank=str(bank),
                    values=values,
                    V=V0,
                )
            )
    return out


def filtered(h, m):
    require(h == 4, 'h == 4')
    anchor = 4 * (m - 2)
    D = h * m
    L = 2 * D
    K, c, J = phase_basis(h, m)
    c2, prefix = source('ramp', anchor, len(c))
    require(c == c2, 'c == c2')
    o, e, d, Fpre, Y = prefix
    k = o + d
    R = k - 1
    require(
        k == 2 * m * (m - 1) - 3 and e == 4 * m - 8,
        'k == 2 * m * (m - 1) - 3 and e == 4 * m - 8',
    )
    G = weighted_graph(K, c, D, prefix)
    n = D + k
    v = [sum((int(G[i, j]) for j in range(n + 1, 2 * n + 2))) for i in range(2)]
    require(vp(v[1]) == 0, 'vp(v[1]) == 0')
    col = fmpz_mat([[v[0]], [v[1]], [-(3**R)]])
    H, U = col.hnf(transform=True)
    inds = [i for i in range(3) if not H[i, 0]]
    T = fmpz_mat([[int(U[i, j]) for j in range(2)] for i in inds])
    require(abs(int(T.det())) == 3**R, 'abs(int(T.det())) == 3 ** R')
    Gr, V = (T * G).lll(transform=True)
    require(
        V * T * G == Gr and abs(int(V.det())) == 1,
        'V * T * G == Gr and abs(int(V.det())) == 1',
    )
    W = V * T
    Wi = W.inv()
    Bnew = W * K
    den = lcm(*(int(x.denominator) for x in Wi))
    vals = []
    records = []
    for i, B in enumerate(rowlist(Bnew)):
        rec = pair_record(B, c, D, L, d, prefix)
        require(
            rec['V'] + v2(int(rec['gcd'])) >= e + k + L + h + 1,
            "rec['V'] + v2(int(rec['gcd'])) >= e + k + L + h + 1",
        )
        records.append(rec)
        uu = sum((int(Gr[i, j]) for j in range(n + 1)))
        vv = sum((int(Gr[i, j]) for j in range(n + 1, 2 * n + 2)))
        require(
            uu % 3**R == 0 and vv % 3**R == 0, 'uu % 3 ** R == 0 and vv % 3 ** R == 0'
        )
        vals.append([uu // 3**R, vv // 3**R])
    ev = fmpz_mat(vals)
    require(
        abs(int(ev.det())) == 3 * 2 ** (e + k + L + h + 1),
        'abs(int(ev.det())) == 3 * 2 ** (e + k + L + h + 1)',
    )
    chars = [r for r in records if vp(r['image'][1]) < vp(r['image'][0])]
    require(chars, 'chars')
    return dict(
        h=h,
        m=m,
        anchor=anchor,
        D=D,
        L=L,
        k=k,
        e=e,
        R=R,
        source_modular_index_bits=log(3**R),
        forward_bits=log(matrix_norm(W)),
        inverse_bits=log(matrix_norm(Wi)),
        inverse_denominator_bits=den.bit_length(),
        image_index_bits=log(abs(int(ev.det()))),
        expected_dyadic_precision=e + k + L + h + 1,
        pair_margin=min((r['paid_margin'] for r in records)),
        character_margin=max((r['paid_margin'] for r in chars)),
        rows=records,
        coordinate_basis=[[str(W[i, j]) for j in range(2)] for i in range(2)],
    )
