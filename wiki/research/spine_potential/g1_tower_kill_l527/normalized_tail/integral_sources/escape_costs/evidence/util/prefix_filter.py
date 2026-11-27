"""Full integral source intersected with an original-prefix ternary congruence.

The congruence is a proper sublattice; the rational inverse is valid only
on that image. Complete weighted polynomials are reduced, not just values.
"""

from checks import require
from fractions import Fraction as Q
from math import gcd, lcm, log2
from flint import fmpz_mat
from source import orbit_source, pair_record, reset_source
from degree_update import raw_kernel, weighted_graph
from contact_update import vp
from image_fibers import bounded_source, log
from short_selector import trajectory


def matrix_norm(M):
    return max(
        (
            sum(
                (
                    Q(int(M[i, j].numerator), int(M[i, j].denominator))
                    if M[i, j] >= 0
                    else -Q(int(M[i, j].numerator), int(M[i, j].denominator))
                    for j in range(M.ncols())
                )
            )
            for i in range(M.nrows())
        )
    )


def rowlist(M):
    return [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]


def source(kind, anchor, count):
    if kind == 'ramp':
        require(anchor % 4 == 0, 'anchor % 4 == 0')
        ds = [1 + (j + 3) // 4 for j in range(anchor + 1)]
        o = sum(ds[:-1])
        e = anchor
        d = ds[-1]
        Fpre = [0] * (o + 1)
        s = 0
        for j in range(anchor):
            s += ds[j]
            Fpre[s] = 2**j
        return (reset_source('ramp', 4, d, count), (o, e, d, Fpre, None))
    if kind == 'integer_digits':
        original = bounded_source(count + anchor)
        return (original[anchor:], (anchor - 1, 0, 1, original[:anchor], 3))
    xx = trajectory(27)
    d = vp(xx[anchor] + 1, 2)
    o = sum((x % 2 for x in xx[:anchor]))
    e = anchor - o
    return (
        orbit_source(xx[anchor], count + d)[d:],
        (o, e, d, orbit_source(27, count + o + d)[: o + 1], 28),
    )


def case(kind, anchor, D):
    L = 19 * D // 10 + 1
    c, prefix = source(kind, anchor, L + 3 * D + 120)
    o, e, d, Fpre, Y = prefix
    k = o + d
    R = max(0, k - 1)
    K = raw_kernel(c, D, L)
    G = weighted_graph(K, c, D, prefix)
    r = K.nrows()
    n = D + k
    values = [sum((int(G[i, j]) for j in range(n + 1, 2 * n + 2))) for i in range(r)]
    col = fmpz_mat([[v] for v in values] + [[-(3**R)]])
    H, U = col.hnf(transform=True)
    require(
        U * col == H and abs(int(U.det())) == 1,
        'U * col == H and abs(int(U.det())) == 1',
    )
    inds = [i for i in range(r + 1) if not H[i, 0]]
    require(len(inds) == r, 'len(inds) == r')
    T = fmpz_mat([[int(U[i, j]) for j in range(r)] for i in inds])
    expected = 3**R // gcd(3**R, gcd(*values))
    require(abs(int(T.det())) == expected, 'abs(int(T.det())) == expected')
    for i, j in enumerate(inds):
        require(
            sum((int(T[i, h]) * values[h] for h in range(r))) == 3**R * int(U[j, r]),
            'sum((int(T[i, h]) * values[h] for h in range(r))) == 3 ** R * int(U[j, r])',
        )
    TG = T * G
    red, V = TG.lll(transform=True)
    require(
        V * TG == red and abs(int(V.det())) == 1,
        'V * TG == red and abs(int(V.det())) == 1',
    )
    W = V * T
    Wi = W.inv()
    outK = W * K
    require(W * G == red, 'W * G == red')
    require(
        Wi * W == fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)]),
        'Wi * W == fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])',
    )
    den = lcm(*(int(x.denominator) for x in Wi))
    recs = [pair_record(b, c, D, L, d, prefix) for b in rowlist(outK)]
    nz = [r for r in recs if not r['zero_image']]
    chars = [r for r in nz if vp(r['image'][1]) < vp(r['image'][0])]
    if min((vp(v) for v in values)) <= R:
        require(chars, 'chars')
    for rec in chars:
        if Y is not None:
            require(
                rec['original_value'] != '0' and rec['paid_margin'] <= log2(Y) + 1e-06,
                "rec['original_value'] != '0' and rec['paid_margin'] <= log2(Y) + 1e-06",
            )
    best = max(chars, key=lambda r: r['paid_margin']) if chars else None
    selected = []
    for rec in sorted(nz, key=lambda r: -r['paid_margin']):
        if (
            not selected
            or rec['image'][0] * selected[0]['image'][1]
            != rec['image'][1] * selected[0]['image'][0]
        ):
            selected.append(rec)
        if len(selected) == 2:
            break
    info = dict(
        kind=kind,
        anchor=anchor,
        D=D,
        L=L,
        prefix_k=k,
        prefix_e=e,
        depth=d,
        modulus_power=R,
        source_rank=r,
        source_index_bits=log(expected),
        inclusion_forward_bits=log(matrix_norm(W)),
        inclusion_inverse_bits=log(matrix_norm(Wi)),
        inverse_denominator_bits=den.bit_length(),
        image_rank=len(selected),
        character_margin=best['paid_margin'] if best else None,
        pair_margin=min((r['paid_margin'] for r in selected))
        if len(selected) == 2
        else None,
        best_character=best,
        rows=selected,
    )
    if best:
        B = best['B']
        A = best['A']
        w = [2**j * 3 ** (D - j) for j in range(D + 1)]
        a = sum((x * y for x, y in zip(A, w)))
        b = sum((x * y for x, y in zip(B, w)))
        info.update(
            local_weak_guard=vp(a) < d + vp(b),
            extra_ternary_gcd=vp(int(best['gcd'])) - vp(gcd(a, b)),
            final_ternary_gcd=vp(int(best['gcd'])),
            effective_local_precision=best['V']
            - (e + k)
            + vp(int(best['gcd']), 2)
            - vp(b, 2)
            if b
            else None,
        )
    return info
