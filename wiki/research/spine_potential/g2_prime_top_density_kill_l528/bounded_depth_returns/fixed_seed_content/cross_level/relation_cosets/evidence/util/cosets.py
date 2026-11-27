"""Exact first-shift image modulo initially formal balanced identities.

The coefficient-kernel basis is saturated: an integer LLL basis of Z^n
has exactly n-2 rows in the kernel of the two balance/value constraints;
the remaining two rows have independent images. LLL chooses a basis but
does not supply any claim about an optimal height.
"""

from math import gcd, lcm

from sympy import ZZ, Matrix
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix

from .checks import require
from .relations import history, v2


def egcd(a, b):
    r0, r1, s0, s1, t0, t1 = (a, b, 1, 0, 0, 1)
    while r1:
        q = r0 // r1
        r0, r1 = (r1, r0 - q * r1)
        s0, s1 = (s1, s0 - q * s1)
        t0, t1 = (t1, t0 - q * t1)
    if r0 < 0:
        r0, s0, t0 = (-r0, -s0, -t0)
    require(
        s0 * a + t0 * b == r0 == gcd(a, b), 'cosets: s0 * a + t0 * b == r0 == gcd(a, b)'
    )
    return (r0, s0, t0)


def kernel_basis(vals):
    n = len(vals)
    K = 2 ** (max((v.bit_length() for v in vals)) + n + 20)
    rows = [[int(i == j) for j in range(n)] + [K * vals[i], K] for i in range(n)]
    mat = DomainMatrix([[ZZ(x) for x in row] for row in rows], (n, n + 2), ZZ)
    lll = mat.lll().to_Matrix().tolist()
    coeff = Matrix([[int(x) for x in row[:n]] for row in lll])
    require(abs(coeff.det()) == 1, 'cosets: abs(coeff.det()) == 1')
    good = [list(map(int, row[:n])) for row in lll if row[-1] == row[-2] == 0]
    bad = [list(map(int, row[-2:])) for row in lll if row[-1] or row[-2]]
    require(
        len(good) == n - 2 and Matrix(bad).det() != 0,
        'cosets: len(good) == n - 2 and Matrix(bad).det() != 0',
    )
    return good


def image(hist, ts, c, shift):
    N = max(ts) + shift
    return [
        sum((ci * hist[j][t + shift] * 2 ** (N - t - shift) for t, ci in zip(ts, c)))
        for j in (2, 3)
    ]


def probe(z0, ts, shift=1):
    hist = history(z0, steps=max(ts) + shift + 1)
    vals = [hist[0][t] for t in ts]
    C = kernel_basis(vals)
    for c in C:
        require(
            sum(c) == sum((ci * v for ci, v in zip(c, vals))) == 0,
            'cosets: sum(c) == sum((ci * v for ci, v in zip(c, vals))) == 0',
        )
    idx = next((i for i, c in enumerate(C) if image(hist, ts, c, 0)[0]))
    C[0], C[idx] = (C[idx], C[0])
    for j in range(1, len(C)):
        a = image(hist, ts, C[0], 0)[0]
        b = image(hist, ts, C[j], 0)[0]
        if b == 0:
            continue
        g, s, t = egcd(a, b)
        old0, oldj = (C[0], C[j])
        C[0] = [s * x + t * y for x, y in zip(old0, oldj)]
        C[j] = [-(b // g) * x + a // g * y for x, y in zip(old0, oldj)]
    d = image(hist, ts, C[0], 0)[0]
    if d < 0:
        C[0] = [-x for x in C[0]]
        d = -d
    require(
        image(hist, ts, C[0], 0) == [d, -d * z0],
        'cosets: image(hist, ts, C[0], 0) == [d, -d * z0]',
    )
    require(
        all((image(hist, ts, c, 0) == [0, 0] for c in C[1:])),
        'cosets: all((image(hist, ts, c, 0) == [0, 0] for c in C[1:]))',
    )
    f = Matrix(image(hist, ts, C[0], shift))
    J = Matrix.hstack(*(Matrix(image(hist, ts, c, shift)) for c in C[1:]))
    B = hermite_normal_form(J)
    N = max(ts) + shift
    rec = dict(
        z0=z0,
        times=ts,
        shift=shift,
        initial_kernel_generator=d,
        formal_image_rank=B.cols,
        formal_hnf=[list(map(int, B[:, i])) for i in range(B.cols)],
    )
    if B.cols != 2:
        rec['coset_generator_image'] = list(map(int, f))
        rec['generator_evaluation'] = int(f[0] * z0 + f[1])
        if B.cols == 0:
            rec['coset_order'] = 'infinite' if any(f) else 1
        else:
            v = B[:, 0]
            if Matrix.hstack(v, f).det() != 0:
                rec['coset_order'] = 'infinite'
            else:
                i = 0 if v[0] else 1
                rec['coset_order'] = int((f[i] / v[i]).q)
            rec['formal_generator_evaluation'] = int(v[0] * z0 + v[1])
        return rec
    coordinates = B.inv() * f
    order = lcm(*(x.q for x in coordinates))
    det = abs(int(B.det()))
    evs = [int(z0 * B[0, i] + B[1, i]) for i in range(2)]
    ideal = gcd(*evs)
    require(ideal % 2**N == 0, 'cosets: ideal % 2 ** N == 0')
    require(det % ideal == 0, 'cosets: det % ideal == 0')
    kernel_multiplier = det // ideal
    full = hermite_normal_form(Matrix.hstack(J, f))
    full_det = abs(int(full.det()))
    full_ideal = gcd(*(int(z0 * full[0, i] + full[1, i]) for i in range(2)))
    full_kernel = full_det // full_ideal
    require(det // full_det == order, 'cosets: det // full_det == order')
    require(
        ideal // full_ideal * (kernel_multiplier // full_kernel) == order,
        'cosets: ideal // full_ideal * (kernel_multiplier // full_kernel) == order',
    )
    rec.update(
        coset_order=int(order),
        formal_determinant_v2=v2(det),
        formal_determinant_odd=det >> v2(det),
        precision_floor=N,
        formal_evaluation_ideal_multiple=ideal // 2**N,
        formal_kernel_multiplier=kernel_multiplier,
        evaluation_gain=ideal // full_ideal,
        kernel_gain=kernel_multiplier // full_kernel,
        removed_by_odd_saturation=order % 2 == 1,
    )
    return rec
