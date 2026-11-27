"""Residual image and actual-value quotients, paid jets and finite pd controls.

Exact integer/rational checks; guards remain active under Python -O.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt
from flint import fmpz_mat
from .exact import (
    source,
    cols_of,
    matrix,
    Acoef,
    kernel,
    powers,
    v2,
    basis,
    contact_image,
    odd_sat,
)


def im(row, cols, D, p=3):
    return [(-1) ** j * a for j, a in enumerate(Acoef(row, cols, D, p))]


def ev(a, C):
    return sum((x * C**j for j, x in enumerate(a)))


def jets(v, cols, D, C, p):
    a = im(v, cols, D, p)
    k1 = sum((j * a[j] * C ** (j - 1) for j in range(1, 5)))
    k2 = sum((t * h * 2**h * p ** (D - h) * (-C) ** j for t, (j, h) in zip(v, cols)))
    return (a, k1, k2)


def rows_apply(A, rows):
    return [[sum((x * y for x, y in zip(a, row))) for a in A] for row in rows]


def residual_update(label, x, p, bands, n0, n1):
    """Recover I_(n1) from a section of I_(n0) and residuals of ker J."""
    c = source(x, n1 + 5, p)
    C = (p - 2) * x + 1
    D = max(bands)
    B, lifts, cols, M0 = contact_image(c, bands, n0, p)
    M1 = matrix(powers(c, n1), cols, n1)
    if not M1[:n0] == M0:
        raise ArithmeticError('Failed exact obligation: M1[:n0] == M0')
    new_rows = M1[n0:]
    E = [
        [(-1) ** j * 2**h * p ** (D - h) if j == jj else 0 for j, h in cols]
        for jj in range(5)
    ]
    Z = kernel(M0 + E)
    R_I = rows_apply(new_rows, lifts)
    R_Z = rows_apply(new_rows, Z)
    q = len(new_rows)
    joined = R_I + R_Z
    K = kernel([[row[i] for row in joined] for i in range(q)])
    recovered = basis(
        [[sum((t[i] * B[i][j] for i in range(len(B)))) for j in range(5)] for t in K]
    )
    direct, _, _, _ = contact_image(c, bands, n1, p)
    if not recovered == direct:
        raise ArithmeticError('Failed exact obligation: recovered == direct')
    sections = lifts + Z
    for t in K:
        v = [
            sum((t[i] * sections[i][a] for i in range(len(t))))
            for a in range(len(cols))
        ]
        if not all((sum((x * y for x, y in zip(v, r))) == 0 for r in M1)):
            raise ArithmeticError(
                'Failed exact obligation: all((sum((x * y for x, y in zip(v, r))) == 0 for r in M1))'
            )
        if not im(v, cols, D, p) == [
            sum((t[i] * B[i][j] for i in range(len(B)))) for j in range(5)
        ]:
            raise ArithmeticError(
                'Failed exact obligation: im(v, cols, D, p) == [sum((t[i] * B[i][j] for i in range(len(B)))) for j in range(5)]'
            )
    rz_basis = basis(R_Z) if R_Z else []
    if rz_basis:
        smith = fmpz_mat(rz_basis).snf()
        diag = [
            abs(int(smith[i, i]))
            for i in range(min(smith.nrows(), smith.ncols()))
            if smith[i, i]
        ]
    else:
        diag = []
    same_image_witness = None
    for z, rz in zip(Z, R_Z):
        if any(rz):
            if not im(z, cols, D, p) == [0] * 5:
                raise ArithmeticError(
                    'Failed exact obligation: im(z, cols, D, p) == [0] * 5'
                )
            same_image_witness = dict(contact=z, residual=rz)
            break
    value_gcd = gcd(*(ev(b, C) for b in odd_sat(B)))
    value_gcd_new = gcd(*(ev(b, C) for b in odd_sat(direct)))
    vals = [ev(b, C) for b in B] + [0] * len(Z)
    actual_root_coeff = kernel([vals])
    actual_root_residual = [
        [sum((t[i] * joined[i][j] for i in range(len(t)))) for j in range(q)]
        for t in actual_root_coeff
    ]
    rk = basis(joined)
    ra = basis(actual_root_residual)
    old_full_value_gcd = gcd(*(ev(b, C) for b in B))
    new_full_value_gcd = gcd(*(ev(b, C) for b in direct))
    if len(rk) == len(ra):
        if rk:
            ka, aa = (fmpz_mat(rk), fmpz_mat(ra))
            den = int((ka * ka.transpose()).det())
            num = int((aa * aa.transpose()).det())
            if not num % den == 0:
                raise ArithmeticError('Failed exact obligation: num % den == 0')
            order = isqrt(num // den)
            if not order**2 == num // den:
                raise ArithmeticError(
                    'Failed exact obligation: order ** 2 == num // den'
                )
        else:
            order = 1
        if not new_full_value_gcd == order * old_full_value_gcd:
            raise ArithmeticError(
                'Failed exact obligation: new_full_value_gcd == order * old_full_value_gcd'
            )
    else:
        if not (len(rk) == len(ra) + 1 and new_full_value_gcd == 0):
            raise ArithmeticError(
                'Failed exact obligation: len(rk) == len(ra) + 1 and new_full_value_gcd == 0'
            )
        order = None
    return dict(
        label=label,
        C=C,
        p=p,
        bands=bands,
        old_order=n0,
        new_order=n1,
        coefficient_kernel_rank=len(cols) - fmpz_mat(M0).rank(),
        old_image_rank=len(B),
        zero_image_rank=len(Z),
        residual_zero_image_smith=diag,
        obstruction_free_rank=q - len(diag),
        new_image_rank=len(direct),
        old_W=v2(value_gcd) if value_gcd else None,
        new_W=v2(value_gcd_new) if value_gcd_new else None,
        actual_value_obstruction_order=order,
        actual_value_obstruction_v2=v2(order) if order else None,
        actual_value_obstruction_odd=order // (order & -order) if order else None,
        old_full_value_gcd=old_full_value_gcd,
        new_full_value_gcd=new_full_value_gcd,
        old_image=B,
        new_image=direct,
        residual_image_sections=R_I,
        residual_zero_image_basis=rz_basis,
        same_image_different_residual=same_image_witness,
    )


def jet_test(label, x, p, bands, N):
    C = (p - 2) * x + 1
    D = max(bands)
    c = source(x, N + 10, p)
    cols = cols_of(bands)
    M = matrix(powers(c, N), cols, N)
    K = kernel(M, [2**h * p ** (D - h) for j, h in cols])
    modulus = 2**N
    q = 2 * pow(p, -1, modulus) % modulus
    theta = sum((i * a * pow(q, i, modulus) for i, a in enumerate(c[:N]))) % modulus
    checks = []
    for v in K:
        a, k1, k2 = jets(v, cols, D, C, p)
        if not (k2 - theta * k1) % modulus == 0:
            raise ArithmeticError(
                'Failed exact obligation: (k2 - theta * k1) % modulus == 0'
            )
        if not ev(a, C) % modulus == 0:
            raise ArithmeticError('Failed exact obligation: ev(a, C) % modulus == 0')
        checks.append((a, k1, k2, v))
    E = [
        [(-1) ** j * 2**h * p ** (D - h) if j == jj else 0 for j, h in cols]
        for jj in range(5)
    ]
    Z = kernel(M + E)
    witness = None
    for v in Z:
        a, k1, k2 = jets(v, cols, D, C, p)
        if not (a == [0] * 5 and k1 == 0):
            raise ArithmeticError('Failed exact obligation: a == [0] * 5 and k1 == 0')
        if k2:
            if not k2 % modulus == 0:
                raise ArithmeticError('Failed exact obligation: k2 % modulus == 0')
            witness = dict(contact=v, K2=k2, image=a)
            break
    captured = [r for r in checks if ev(r[0], C) == 0 and any(r[0])]
    pairs = [(r[1], r[2]) for r in captured]
    determinants = []
    for (a, b), (c, d) in combinations(pairs, 2):
        delta = a * d - b * c
        if not delta % modulus == 0:
            raise ArithmeticError('Failed exact obligation: delta % modulus == 0')
        if delta:
            determinants.append(delta)
    return dict(
        label=label,
        C=C,
        p=p,
        bands=bands,
        N=N,
        kernel_rank=len(K),
        nonzero_captured_images=len(captured),
        captured_first_jet_rank=fmpz_mat(pairs).rank() if pairs else 0,
        nonzero_pair_determinants=len(determinants),
        smallest_nonzero_determinant=min(map(abs, determinants), default=None),
        fixed_image_unbounded_K2_witness=witness,
    )


def word_realizer(word, p=3):
    A, B = (1, 0)
    for t, o in enumerate(word):
        if o:
            A *= p
            B = p * B + 2**t
    mod = 2 ** len(word)
    x = -B * pow(A, -1, mod) % mod
    x = x or mod
    y = x
    for o in word:
        if not y % 2 == o:
            raise ArithmeticError('Failed exact obligation: y % 2 == o')
        y = (p * y + 1) // 2 if o else y // 2
    return x


def nonprefix_pade(p=3):
    block = [1] * 9 + [0, 1, 0, 0]
    x = word_realizer(block * 3, p)
    C = (p - 2) * x + 1
    n = 12
    N = 22
    D = 11
    c = source(x, 35, p)
    if not c[:21] == [0] * 9 + [1, 6] + [0] * 8 + [8, 48]:
        raise ArithmeticError(
            'Failed exact obligation: c[:21] == [0] * 9 + [1, 6] + [0] * 8 + [8, 48]'
        )
    cols = cols_of([D, n - 2, -1, -1, -1])
    v = [0] * len(cols)
    for key, val in {(0, 9): -1, (0, 10): -6, (1, 0): 1, (1, 10): -8}.items():
        v[cols.index(key)] = val
    M = matrix(powers(c, N), cols, N)
    if not all((sum((a * b for a, b in zip(row, v))) == 0 for row in M)):
        raise ArithmeticError(
            'Failed exact obligation: all((sum((a * b for a, b in zip(row, v))) == 0 for row in M))'
        )
    a = im(v, cols, D, p)
    if not a == [-p * (2**9 * p + 6 * 2**10), -p * (p**10 - 8 * 2**10), 0, 0, 0]:
        raise ArithmeticError(
            'Failed exact obligation: a == [-p * (2 ** 9 * p + 6 * 2 ** 10), -p * (p ** 10 - 8 * 2 ** 10), 0, 0, 0]'
        )
    val = ev(a, C)
    if not (val and val % 2**N == 0):
        raise ArithmeticError('Failed exact obligation: val and val % 2 ** N == 0')
    q_at = 1 - 8 * Q(2, p) ** 10
    p_at = Q(2, p) ** 9 + 6 * Q(2, p) ** 10
    prefix_at = sum((c[i] * Q(2, p) ** i for i in range(N)))
    if not p_at / q_at != prefix_at:
        raise ArithmeticError('Failed exact obligation: p_at / q_at != prefix_at')
    g = gcd(*a)
    return dict(
        p=p,
        x=x,
        C=C,
        n=n,
        N=N,
        coefficient_cap=D,
        current_prefix_degree=20,
        Q=[[0, 1], [10, -8]],
        P=[[9, 1], [10, 6]],
        original_polynomial=a,
        content=g,
        primitive=[t // g for t in a],
        value=val,
        value_v2=v2(val),
        formal_primitive_precision=N - v2(g),
        primitive_norm=sum((abs(a[j] // g) * C**j for j in range(5))),
        actual_source_prefix=c[:N],
    )


def explicit_jet_ambiguity():
    block = [1] * 9 + [0, 1, 0, 0]
    x = word_realizer(block * 3)
    C = x + 1
    D = 11
    N = 22
    cols = cols_of([D] * 5)
    R = {(1, 0): 1, (1, 10): -8, (0, 9): -1, (0, 10): -6}

    def product(A, B):
        out = {}
        for (j, h), u in A.items():
            for (k, l), v in B.items():
                key = (j + k, h + l)
                out[key] = out.get(key, 0) + u * v
        return out

    def vector(A):
        return [A.get(c, 0) for c in cols]

    zero = vector(product(R, {(0, 1): 3, (0, 0): -2}))
    root = vector(product(R, {(1, 0): 1, (0, 0): C}))
    double = vector(product(product(R, {(1, 0): 1, (0, 0): C}), {(1, 0): 1, (0, 0): C}))
    M = matrix(powers(source(x, N + 5), N), cols, N)
    for v in [zero, root, double]:
        if not all((sum((a * b for a, b in zip(v, row))) == 0 for row in M)):
            raise ArithmeticError(
                'Failed exact obligation: all((sum((a * b for a, b in zip(v, row))) == 0 for row in M))'
            )
    iz, a, b = jets(zero, cols, D, C, 3)
    ir, c, d = jets(root, cols, D, C, 3)
    idouble, e, f = jets(double, cols, D, C, 3)
    if not (iz == [0] * 5 and a == 0 and (b != 0)):
        raise ArithmeticError(
            'Failed exact obligation: iz == [0] * 5 and a == 0 and (b != 0)'
        )
    if not (any(ir) and ev(ir, C) == 0 and (c != 0) and (d == 0)):
        raise ArithmeticError(
            'Failed exact obligation: any(ir) and ev(ir, C) == 0 and (c != 0) and (d == 0)'
        )
    if not (any(idouble) and ev(idouble, C) == 0 and (e == f == 0)):
        raise ArithmeticError(
            'Failed exact obligation: any(idouble) and ev(idouble, C) == 0 and (e == f == 0)'
        )
    for t in [0, 1, 10**6]:
        ii, j1, j2 = jets([u + t * v for u, v in zip(root, zero)], cols, D, C, 3)
        if not (ii == ir and j1 == c and (j2 == t * b)):
            raise ArithmeticError(
                'Failed exact obligation: ii == ir and j1 == c and (j2 == t * b)'
            )
    return dict(
        C=C,
        N=N,
        D=D,
        zero_image_K2=b,
        captured_image=ir,
        captured_K1=c,
        double_captured_image=idouble,
        identity='S_t=(Y+C)R+t(3z-2)R; R=(1-8z^10)Y-z^9-6z^10',
    )


def depth(x):
    if not x >= 1:
        raise ArithmeticError('Failed exact obligation: x >= 1')
    return v2(x + 1)


def below(C, t, b):
    L = 27**t * C**3
    R = 32**t
    return L < R << b if b >= 0 else L << -b < R


def pd_certificate(x):
    d = depth(x)
    b = 3 * d
    y = x
    t = 0
    seen = []
    while True:
        if t and below(x + 1, t, b):
            return (True, t, seen)
        a = 3 * depth(y) - 2 * t
        if a > b:
            return (False, t, [(t, y, depth(y), a)])
        seen.append((t, y, depth(y), a))
        y = (3 * y + 1) // 2 if y % 2 else y // 2
        t += 1


def first_pd(x, V=1, max_k=2000):
    y = x
    rejected = []
    for k in range(max_k):
        if depth(y) <= V:
            ok, t, proof = pd_certificate(y)
            if ok:
                if not all((a <= 3 * depth(y) for _, _, _, a in proof)):
                    raise ArithmeticError(
                        'Failed exact obligation: all((a <= 3 * depth(y) for _, _, _, a in proof))'
                    )
                return dict(
                    x=x,
                    V=V,
                    L=k,
                    state=y,
                    certification_horizon=t,
                    earlier_shallow_rejections=rejected,
                )
            rejected.append((k, y, t, proof[0]))
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    raise AssertionError('test horizon insufficient')
