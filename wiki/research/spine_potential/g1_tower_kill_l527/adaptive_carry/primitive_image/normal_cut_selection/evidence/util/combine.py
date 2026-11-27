"""Odd saturation with the exact cost of lifting through two original rows.

Every computation is at the original x seed.  The lifted norm below charges
the two image rows by their ordinary l1 heights; it is NOT asserted to be the
complete carry quotient norm or the cost of a Padé-to-carry embedding.
The 2D shortest-vector search uses an exact Gauss reduction and an exhaustive
bound on the second coordinate, not a sample of short combinations.
"""

from __future__ import annotations

import sys
from math import gcd, isqrt
from pathlib import Path

from common import require
from flint import fmpq

OUT = Path(__file__).resolve().parents[1] / 'output'
UTIL = Path(__file__).resolve().parents[3] / 'automatic_interpolation/evidence/util'
sys.path.insert(0, str(UTIL))
import forms
import verify_forms


def add(x, y, m=1):
    return (x[0] + m * y[0], x[1] + m * y[1])


def scale(x, m):
    return (x[0] * m, x[1] * m)


def dot(x, y):
    return x[0] * y[0] + x[1] * y[1]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def l1(x):
    return abs(x[0]) + abs(x[1])


def apply(T, x):
    return (dot(T[0], x), dot(T[1], x))


def near(a, b):
    require(b > 0, 'b>0')
    return (2 * a + b) // (2 * b)


def gauss(v1, v2, z1, z2):
    steps = 0
    while True:
        if dot(v2, v2) < dot(v1, v1):
            v1, v2, z1, z2 = v2, v1, z2, z1
        mu = near(dot(v1, v2), dot(v1, v1))
        if not mu:
            require(
                2 * abs(dot(v1, v2)) <= dot(v1, v1) <= dot(v2, v2),
                '2*abs(dot(v1,v2))<=dot(v1,v1)<=dot(v2,v2)',
            )
            return v1, v2, z1, z2, steps
        v2 = add(v2, v1, -mu)
        z2 = add(z2, z1, -mu)
        steps += 1


def shortest(T, rho, H, excluded_root=None):
    """Minimize ||Tz||_1 over a odd, a*rho+b == 0 mod 2^H.

    Optionally exclude the SINGLE line a*excluded_root+b=0.  A positive
    integer root of a reported formal-word minimum is flagged separately.
    """
    modulus = 1 << H
    z1 = (1, -rho)
    z2 = (0, modulus)
    v1, v2, z1, z2, steps = gauss(apply(T, z1), apply(T, z2), z1, z2)
    require(det(z1, z2) in (modulus, -modulus), 'det(z1,z2) in (modulus,-modulus)')

    def candidates(k2):
        # On a line k2 fixed the norm is a convex sum of two absolute linear
        # functions. Its integer/parity minimum is beside one of its breaks.
        centers = {0}
        for x, y in zip(v1, v2):
            if x:
                centers.add((-y * k2) // x)
        for center in centers:
            for k1 in range(center - 3, center + 4):
                z = add(scale(z1, k1), z2, k2)
                if not z[0] & 1:
                    continue
                if excluded_root is not None and z[0] * excluded_root + z[1] == 0:
                    continue
                v = add(scale(v1, k1), v2, k2)
                require(v == apply(T, z), 'v==apply(T,z)')
                yield l1(v), z, k1, k2

    initial = [row for k2 in range(-2, 3) for row in candidates(k2)]
    require(initial, 'initial')
    best = min(initial)
    R = best[0]
    kmax = isqrt(R * R * dot(v1, v1) // (det(v1, v2) ** 2))
    # The reduced basis and the initial parity candidate give a small bound
    # in these cases. This assertion protects against an accidental long job;
    # it is not used as a mathematical truncation of the exhaustive search.
    require(kmax <= 100, 'kmax<=100' + ': ' + str(kmax))
    for k2 in range(-kmax, kmax + 1):
        for row in candidates(k2):
            if row < best:
                best = row
    cost, z, _, _ = best
    if z[0] < 0:
        z = scale(z, -1)
    require(gcd(*z) == 1, 'gcd(*z)==1')
    require((z[0] * rho + z[1]) % modulus == 0, '(z[0]*rho+z[1])%modulus==0')
    require(
        apply(T, z) == scale(apply(T, best[1]), -1 if best[1][0] < 0 else 1),
        'apply(T,z)==scale(apply(T,best[1]),-1 if best[1][0]<0 else 1)',
    )
    return z, cost, dict(gauss_steps=steps, exhaustive_second_coordinate_bound=kmax)


def lgq(x):
    return forms.lg(int(x.numerator)) - forms.lg(int(x.denominator))


def floorlogq(x):
    a, b = int(x.numerator), int(x.denominator)
    require(a > 0 and b > 0, 'a>0 and b>0')
    k = a.bit_length() - b.bit_length()
    if (a < (b << k)) if k >= 0 else ((a << (-k)) < b):
        k -= 1
    require(
        (a >= (b << k)) if k >= 0 else ((a << (-k)) >= b),
        '(a>=(b<<k)) if k>=0 else ((a<<(-k))>=b)',
    )
    require(
        (a < (b << (k + 1))) if k + 1 >= 0 else ((a << (-k - 1)) < b),
        '(a<(b<<(k+1))) if k+1>=0 else ((a<<(-k-1))<b)',
    )
    return k


def hx(z):
    return [hex(v) for v in z]


def vp(x, p):
    x = abs(x)
    require(x, 'x')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def read_pair(row):
    return (int(row['A_hex'], 16), int(row['B_hex'], 16))


def run_case(name, d, first, second):
    z1, z2 = read_pair(first), read_pair(second)
    v1, v2 = first['valuation'], second['valuation']
    require(v1 != v2 and z1[0] & 1 and z2[0] & 1, 'v1!=v2 and z1[0]&1 and z2[0]&1')
    H = max(v1, v2)
    rho = verify_forms.original_seed(d, H + 64)
    require(
        forms.v2((dot(z1, (rho, 1))) % (1 << (H + 64))) == v1,
        'forms.v2((dot(z1,(rho,1)))%(1<<(H+64)))==v1',
    )
    require(
        forms.v2((dot(z2, (rho, 1))) % (1 << (H + 64))) == v2,
        'forms.v2((dot(z2,(rho,1)))%(1<<(H+64)))==v2',
    )
    u1 = scale(z1, 1 << (H - v1))
    u2 = scale(z2, 1 << (H - v2))
    D = det(u1, u2)
    require(forms.v2(D) == H, 'forms.v2(D)==H')
    J = D // (1 << H)
    # No further seed digits are needed for the search: either row of exact
    # maximal valuation already encodes the whole H-bit residue.
    terminal = z1 if v1 == H else z2
    require(
        -terminal[1] * pow(terminal[0], -1, 1 << H) % (1 << H) == rho % (1 << H),
        '-terminal[1]*pow(terminal[0],-1,1<<H)%(1<<H)==rho%(1<<H)',
    )
    W1, W2 = l1(u1), l1(u2)
    T = ((u2[1] * W1, -u2[0] * W1), (-u1[1] * W2, u1[0] * W2))
    ordinary, oh, oc = shortest(((1, 0), (0, 1)), rho % (1 << H), H)
    lifted, rawcost, lc = shortest(T, rho % (1 << H), H)
    rows = []
    for kind, z, search in [('ordinary', ordinary, oc), ('lifted', lifted, lc)]:
        # The Bezout lift is integral, and its full image content is J.
        a, b = det(z, u2), det(u1, z)
        require(a % (1 << H) == b % (1 << H) == 0, 'a%(1<<H)==b%(1<<H)==0')
        coeff = (a // (1 << H), b // (1 << H))
        raw = add(scale(u1, coeff[0]), u2, coeff[1])
        require(
            raw == scale(z, J) and gcd(*raw) == abs(J),
            'raw==scale(z,J) and gcd(*raw)==abs(J)',
        )
        h = fmpq(abs(coeff[0]) * W1 + abs(coeff[1]) * W2, abs(J))
        require(h == fmpq(l1(apply(T, z)), abs(D)), 'h==fmpq(l1(apply(T,z)),abs(D))')
        require(h >= l1(z), 'h>=l1(z)')
        val = forms.v2((z[0] * rho + z[1]) % (1 << (H + 64)))
        require(val is not None and val >= H, 'val is not None and val>=H')
        root = (-z[1] // z[0]) if -z[1] % z[0] == 0 else None
        rows.append(
            dict(
                kind=kind,
                pair_hex=hx(z),
                bezout_coefficients_hex=hx(coeff),
                odd_content_hex=hex(abs(J)),
                valuation=val,
                primitive_height_bits=l1(z).bit_length(),
                capped_ordinary_surplus=H - forms.lg(l1(z)),
                lift_cost_num_den_hex=[hex(int(h.numerator)), hex(int(h.denominator))],
                capped_paid_surplus=H - lgq(h),
                capped_paid_log2_floor=floorlogq(fmpq(1 << H) / h),
                distortion_log2=lgq(h) - forms.lg(l1(z)),
                positive_integer_root=root is not None and root > 0,
                root_sign=-1 if z[0] * z[1] > 0 else 1,
                **search,
            )
        )
        if name.startswith('tm_'):
            n = int(name.split('_')[1])
            S = c = C = 0
            for depth in d[:n]:
                C = 3**depth * C + 2 ** (c + depth)
                S += depth
                c += depth + 1
            require(raw[0] % (3**S) == 0, 'raw[0]%(3**S)==0')
            X = raw[0] // (3**S)
            require(
                (raw[1] - (3**S + C) * X) % (1 << c) == 0,
                '(raw[1]-(3**S+C)*X)%(1<<c)==0',
            )
            V = (raw[1] - (3**S + C) * X) // (1 << c)
            local_content = gcd(X, V)
            require(abs(J) % local_content == 0, 'abs(J)%local_content==0')
            extra = abs(J) // local_content
            e = vp(extra, 3)
            require(extra == 3**e and e <= S, 'extra==3**e and e<=S')
            rows[-1]['original_prefix_three_exponent'] = S
            rows[-1]['extra_prefix_content_three_exponent'] = e
            rows[-1]['primitive_slope_three_exponent'] = vp(z[0], 3)
            rows[-1]['local_y_combination_hex'] = hx((X, V))
            rows[-1]['local_y_content_hex'] = hex(local_content)
    require(
        rows[1]['capped_paid_surplus'] >= rows[0]['capped_paid_surplus'] - 1e-8,
        "rows[1]['capped_paid_surplus']>=rows[0]['capped_paid_surplus']-1e-8",
    )
    return dict(
        name=name,
        H=H,
        first=first,
        second=second,
        odd_index_bits=abs(J).bit_length(),
        scaled_rows_hex=[hx(u1), hx(u2)],
        rows=rows,
    )


def controls():
    # Brute-force several small cosets to audit the minimization, including
    # an excluded actual positive root and an anisotropic oblique norm.
    count = 0
    for H in range(3, 8):
        for rho in (1, 3, 7):
            for T in (((1, 0), (0, 1)), ((3, -2), (1, 4)), ((1, -5), (0, 2))):
                for root in (None, rho):
                    z, cost, _ = shortest(T, rho, H, root)
                    require(cost == l1(apply(T, z)), 'cost==l1(apply(T,z))')
                    modulus = 1 << H
                    # For ||Tz||_1<=cost, adj(T) bounds both coordinates.
                    dd = abs(det(T[0], T[1]))
                    aa = cost * max(abs(T[1][1]), abs(T[0][1])) // dd
                    bb = cost * max(abs(T[1][0]), abs(T[0][0])) // dd
                    for a in range(-aa, aa + 1):
                        if not a & 1:
                            continue
                        for b in range(-bb, bb + 1):
                            if (a * rho + b) % modulus or (
                                root is not None and a * root + b == 0
                            ):
                                continue
                            require(
                                l1(apply(T, (a, b))) >= cost, 'l1(apply(T,(a,b)))>=cost'
                            )
                    count += 1
    return count


def capture_controls():
    rows = []
    for H in (32, 64, 128):
        h = H // 2
        M = 7
        first = (1, (1 << h) - M)
        second = (1, (1 << H) - M)
        u1 = scale(first, 1 << (H - h))
        u2 = second
        D = det(u1, u2)
        W1, W2 = l1(u1), l1(u2)
        T = ((u2[1] * W1, -u2[0] * W1), (-u1[1] * W2, u1[0] * W2))
        row = dict(H=H, source=M, root_pair_hex=hx((1, -M)))
        for label, root in [('unguarded', None), ('guarded', M)]:
            z, cost, search = shortest(T, M, H, root)
            paid = fmpq(cost, abs(D))
            if root is None:
                require(z == (1, -M), 'z==(1,-M)')
            else:
                require(z[0] * M + z[1] != 0, 'z[0]*M+z[1]!=0')
                require(
                    abs(z[0] * M + z[1]) % (1 << H) == 0, 'abs(z[0]*M+z[1])%(1<<H)==0'
                )
                require(paid >= l1(z), 'paid>=l1(z)')
                require(fmpq(1 << H) / paid <= M + 1, 'fmpq(1<<H)/paid<=M+1')
            row[label] = dict(
                pair_hex=hx(z),
                paid_cost_num_den_hex=[
                    hex(int(paid.numerator)),
                    hex(int(paid.denominator)),
                ],
                capped_paid_surplus=H - lgq(paid),
                **search,
            )
        rows.append(row)
    return rows
