"""Two-place first test: Padé contact in the reversed ternary expansion.

All arithmetic is rational. The resulting original-bank affine forms are
replayed at two. A finite margin never supplies a cofinal theorem.
"""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

from util.core import bank
from util.field_descent import ONE, ZERO, monomial, mul, power, project


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vp(x, p):
    x = abs(int(x))
    k = 0
    if not x:
        return None
    while x % p == 0:
        x //= p
        k += 1
    return k


def vpq(x, p):
    return vp(x.p, p) - vp(x.q, p) if x else None


def polyval(cs, x):
    out = fmpq(0)
    for c in reversed(cs):
        out = out * x + c
    return out


def run(m, L, a=3, eta=1, p=None, shared=False, profile=False):
    start = time.monotonic()
    n, s = divmod(m, 10)
    p = L if p is None else p
    r = monomial(26, a)
    zs = [monomial(295, a**11), monomial(275, a**10)]
    b = fmpq(a, 2) ** 10
    e20 = 13 * m * m + 282 * m
    sigma = e20 % 20
    gam = fmpq(2) ** (e20 // 20) / fmpq(a) ** (m * (m + 21) // 2)
    small = fmpq(a**10, 2**13) ** n
    T = fmpq(8) ** n
    ys = fmpq(a, 2) ** s
    coeff = []
    cf = []
    cg = []
    for k in range(p + L + 3):
        one = mul(
            monomial(sigma), mul(power(r, k * (k + 1) // 2 - s * k), power(zs[0], -k))
        )
        val = project(one)
        cf.append(val * fmpq(eta, a**10))
        two0 = mul(
            monomial(sigma), mul(power(r, k * (k + 1) // 2 - s * k), power(zs[1], -k))
        )
        cg.append(project(two0) * fmpq(eta, a**10))
        if k:
            j = k - 1
            two = mul(
                monomial(sigma),
                mul(power(r, j * (j + 1) // 2 - s * j), power(zs[1], -j)),
            )
            val -= b * ys * T * project(two)
        coeff.append(val * fmpq(eta, a**10))
    if shared:
        require(L % 2 == 0 and p >= L - 1, 'L % 2 == 0 and p >= L - 1')
        indices = range(p + 1, p + L // 2 + 1)
        mm = [
            [cs[k - j] if k >= j else fmpq(0) for j in range(1, L + 1)]
            for cs in (cf, cg)
            for k in indices
        ]
        rr = [[-cs[k]] for cs in (cf, cg) for k in indices]
    else:
        mm = [
            [coeff[k - j] if k >= j else fmpq(0) for j in range(1, L + 1)]
            for k in range(p + 1, p + L + 1)
        ]
        rr = [[-coeff[k]] for k in range(p + 1, p + L + 1)]
    M = fmpq_mat(mm)
    rhs = fmpq_mat(rr)
    used_nullspace = False
    try:
        sol = M.solve(rhs)
        den = [fmpq(1)] + [sol[j, 0] for j in range(L)]
    except (ValueError, ZeroDivisionError):
        columns = []
        for row, rhsrow in zip(mm, rr):
            line = [-rhsrow[0]] + row
            clear = math.lcm(*(int(v.q) for v in line))
            columns.append([int(v * clear) for v in line])
        mat = fmpz_mat([[columns[i][j] for i in range(L)] for j in range(L + 1)])
        hh, tt = mat.hnf(transform=True)
        ker = fmpz_mat(
            [
                [tt[i, j] for j in range(L + 1)]
                for i in range(L + 1)
                if not any(hh[i, j] for j in range(L))
            ]
        ).lll()
        choices = [[int(ker[i, j]) for j in range(L + 1)] for i in range(ker.nrows())]
        choices.sort(key=lambda row: (not bool(row[0]), sum(map(abs, row))))
        den = list(map(fmpq, choices[0]))
        used_nullspace = True
        if den[0]:
            den = [v / den[0] for v in den]
    prof = {}
    if profile and (not used_nullspace):
        whole = []
        for row, rhsrow in zip(mm, rr):
            line = [-rhsrow[0]] + row
            clear = math.lcm(*(int(v.q) for v in line))
            vals = [int(v * clear) for v in line]
            content0 = math.gcd(*vals)
            whole.append([v // content0 for v in vals])
        matrix = fmpz_mat(whole)
        minor = fmpz_mat([v[1:] for v in whole])
        det = int(minor.det())
        cof = [int(v * det) for v in den]
        require(
            all((v * det == c for v, c in zip(den, cof))),
            'all((v * det == c for v, c in zip(den, cof)))',
        )
        require(
            matrix * fmpz_mat([[v] for v in cof]) == fmpz_mat(L, 1),
            'matrix * fmpz_mat([[v] for v in cof]) == fmpz_mat(L, 1)',
        )
        content0 = math.gcd(*cof)
        v2 = vp(content0, 2)
        va = vp(content0, a)
        other = content0 // 2**v2 // a**va
        prof = dict(
            raw_cofactor_bits=max(abs(v).bit_length() for v in cof),
            content_two_order=v2,
            content_a_order=va,
            other_content_bits=other.bit_length(),
            primitive_cofactor_bits=max(abs(v // content0).bit_length() for v in cof),
        )

    def convolution(cs, k):
        return sum((den[j] * cs[k - j] for j in range(min(k, L) + 1)), fmpq(0))

    if shared:
        n0 = [convolution(cf, k) for k in range(p + 1)]
        n1 = [convolution(cg, k) for k in range(p + 1)]
        num = n0 + [fmpq(0)]
        for k, v in enumerate(n1):
            num[k + 1] -= b * ys * T * v
        require(
            all(convolution(cs, k) == 0 for cs in (cf, cg) for k in indices),
            'all((convolution(cs, k) == 0 for cs in (cf, cg) for k in indices))',
        )
        contact = p + L // 2 + 1
    else:
        num = [convolution(coeff, k) for k in range(p + 1)]
        require(
            all(convolution(coeff, k) == 0 for k in range(p + 1, p + L + 1)),
            'all((convolution(coeff, k) == 0 for k in range(p + 1, p + L + 1)))',
        )
        contact = p + L + 1
    leading = convolution(coeff, contact)
    Av = polyval(den, small)
    Bv = polyval(num, small)
    sums = []
    for z in zs:
        sums.append(
            sum(
                (mul(power(r, k * (k - 1) // 2), power(z, k)) for k in range(m + 1)),
                ZERO,
            )
        )
    fm = project((sums[0] - b * sums[1] + b * ONE) * fmpq(eta, a**10))
    c1 = Av
    c0 = Av * fm - gam * Bv
    D = math.lcm(int(c1.q), int(c0.q))
    q1 = int(D * c1)
    q0 = int(D * c0)
    content = math.gcd(q1, q0)
    q1 //= content
    q0 //= content
    if q1 < 0:
        q1 = -q1
        q0 = -q0
    k = m + 1
    tail20 = 26 * (k * (k - 1) // 2) + 275 * k - 200
    tail_lower = (tail20 - 3 + 19) // 20
    terms = [vpq(Av, 2) + tail_lower] if Av else []
    if Bv:
        terms.append(vpq(gam * Bv, 2))
    K = min(terms) + vp(D, 2) - vp(content, 2)
    H = (abs(q1) + abs(q0)).bit_length()
    precision = 2 * H + 2 * m * m + 100
    ev = (q1 * bank(a, eta, 10, precision) - q0) % (1 << precision)
    V = vp(ev, 2)
    require(
        V is not None and K <= V < precision - 50,
        'V is not None and K <= V < precision - 50',
    )
    rec = dict(
        m=m,
        L=L,
        p=p,
        shared=shared,
        a=a,
        eta=eta,
        singular=False,
        used_nullspace=used_nullspace,
        H=H,
        V=V,
        K=K,
        margin=K - H,
        leading_contact_v_a=vpq(leading, a),
        raw_c0_v_a=vpq(c0, a),
        raw_A_v_a=vpq(Av, a),
        v_a_leading=vp(q1, a),
        v_a_constant=vp(q0, a),
        negative_root=q0 < 0,
        coefficient_height_bits=max(
            max(abs(int(v.p)).bit_length(), int(v.q).bit_length()) for v in den + num
        ),
        cofactor_profile=prof,
        seconds=time.monotonic() - start,
    )
    rec.update(
        den=[str(v) for v in den],
        num=[str(v) for v in num],
        primitive=[str(q1), str(q0)],
    )
    return rec
