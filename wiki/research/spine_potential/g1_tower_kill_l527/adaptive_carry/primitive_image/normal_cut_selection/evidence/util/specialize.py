"""Projected-pair specialization, exact rational polynomials and full prefixes.

The parameter is t=(2/3)^D, D=d_n.  The local increment profile and the
complete preceding prefix are held fixed in each polynomial experiment.
The retained inputs fix the local profile and the complete original prefix.
"""

from __future__ import annotations

import sys
from itertools import permutations
from math import gcd, lcm
from pathlib import Path

from common import require
from flint import fmpq, fmpq_poly as Poly

UTIL = Path(__file__).resolve().parents[3] / 'automatic_interpolation/evidence/util'
sys.path.insert(0, str(UTIL))
import coupled
import forms
import verify_forms

OUT = Path(__file__).resolve().parents[1] / 'output'
q = fmpq(2, 3)
T = Poly([0, 1])


def det(a):
    size = len(a)
    answer = Poly([])
    for perm in permutations(range(size)):
        sign = (-1) ** sum(
            perm[i] > perm[j] for i in range(size) for j in range(i + 1, size)
        )
        prod = Poly([sign])
        for i in range(size):
            prod *= a[i][perm[i]]
        answer += prod
    return answer


def integer_pair(u, v):
    scale = lcm(int(u.denom()), int(v.denom()))
    a, b = (u * scale).numer(), (v * scale).numer()
    content = gcd(abs(int(a.content())), abs(int(b.content())))
    aa = [int(x) // content for x in a.coeffs()]
    bb = [int(x) // content for x in b.coeffs()]
    return Poly(aa), Poly(bb)


def serialize(p):
    require(p.denom() == 1, 'p.denom() == 1')
    return [hex(int(x)) for x in p.coeffs()]


def split23(value):
    value = abs(value)
    if not value:
        return [0, 0, '0x0']
    two = (value & -value).bit_length() - 1
    value >>= two
    three = 0
    while value % 3 == 0:
        three += 1
        value //= 3
    return [two, three, hex(value)]


def case(n, N):
    d = forms.depths('tm', 1000)
    B, degree = 2, 2 * N
    stop = degree + N
    K = forms.clocks(d, n, 4 * B * (stop + 1))
    # e_l(t)=t^(4l) A_l(t), deg A_l<=3.  Factoring t^(8k+4r)
    # from each equation leaves b_i=t^(8i) beta_i and a small matrix.
    aa = [
        Poly(
            [
                2 ** (4 * l + h) * q ** (K[4 * l + h] - (4 * l + h) * d[n])
                for h in range(4)
            ]
        )
        for l in range(B * (stop + 1))
    ]
    matrix = [
        [aa[B * (k - i) + r] for i in range(1, degree + 1)]
        for r in range(B)
        for k in range(degree + 1, stop + 1)
    ]
    rhs = [-aa[B * k + r] for r in range(B) for k in range(degree + 1, stop + 1)]
    delta = det(matrix)
    require(delta, 'delta')
    beta = [delta]
    for col in range(degree):
        changed = [row[:] for row in matrix]
        for row in range(degree):
            changed[row][col] = rhs[row]
        beta.append(det(changed))
    for r in range(B):
        for k in range(degree + 1, stop + 1):
            require(
                sum(
                    (beta[i] * aa[B * (k - i) + r] for i in range(degree + 1)), Poly([])
                )
                == 0,
                'sum((beta[i] * aa[B * (k - i) + r] for i in range(degree + 1)), Poly([])) == 0',
            )
    u = sum((beta[i] * T ** (4 * B * i) for i in range(degree + 1)), Poly([]))
    v = -sum(
        (
            T ** (4 * (B * k + r)) * beta[i] * aa[B * (k - i) + r]
            for r in range(B)
            for k in range(degree + 1)
            for i in range(k + 1)
        ),
        Poly([]),
    )
    u, v = integer_pair(u, v)
    common = u.gcd(v)
    ug, vg = u // common, v // common
    ug, vg = integer_pair(ug, vg)
    # Full y=x+1 prefix, then return to the original x seed.
    s = clock = C = 0
    for h in d[:n]:
        C = 3**h * C + 2 ** (clock + h)
        s += h
        clock += h + 1
    a = -(3**s) * ug
    b = 2**clock * T * vg - (3**s + C) * ug
    a, b = integer_pair(a, b)
    global_common = a.gcd(b)
    # Specialization must agree with the previous numeric solve, including
    # every coefficient gcd and the complete prefix.
    t = q ** d[n]
    U, V, denominator, content = coupled.primitive(ug(t), vg(t))
    old = coupled.fast_coupled(d, n, B, N, True)
    oldU, oldV = int(old['coefficient_u_hex'], 16), int(old['coefficient_v_hex'], 16)
    require(U * oldV == V * oldU, 'U * oldV == V * oldU')
    A, Bv, _, numeric_content = coupled.primitive(a(t), b(t))
    originalA, originalB, original_content, charge = verify_forms.original_pair(
        d, n, U, V
    )
    require(A * originalB == Bv * originalA, 'A * originalB == Bv * originalA')
    require(gcd(A, Bv) == 1, 'gcd(A, Bv) == 1')
    precision = old['global_v'] + 1
    seed = verify_forms.original_seed(d, precision)
    require(
        forms.v2((A * seed + Bv) % (1 << precision)) == old['global_v'],
        "forms.v2((A * seed + Bv) % (1 << precision)) == old['global_v']",
    )
    # For coprime integral u,v and t=a/b with gcd(a,b)=1, the odd primes
    # away from b dividing both specialized numerators divide this resultant.
    resultant = int(ug.resultant(vg))
    require(resultant, 'resultant')
    row = dict(
        anchor=n,
        N=N,
        depth=d[n],
        degree=degree,
        u_coefficients_hex=serialize(ug),
        v_coefficients_hex=serialize(vg),
        original_a_coefficients_hex=serialize(a),
        original_b_coefficients_hex=serialize(b),
        gcd_degree=common.degree(),
        original_gcd_degree=global_common.degree(),
        resultant_split23=split23(resultant),
        resultant_bits=abs(resultant).bit_length(),
        original_specialized_A_hex=hex(A),
        original_specialized_B_hex=hex(Bv),
        original_pullback_gcd=original_content,
        numeric_pair_content_split23=split23(numeric_content),
        valuation=old['global_v'],
        height_bits=(abs(A) + abs(Bv)).bit_length(),
        surplus=old['global_margin'],
        positive_integer_root=old['root_positive_integer'],
    )
    return row
