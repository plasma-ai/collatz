"""Exact local image, two-direction lifts, and literal-source controls."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

import itertools
import math
from pathlib import Path

import image as pi
from flint import fmpq_mat, fmpz_mat
from literal_replay import literal

ma, dp, sh, Q = (pi.ma, pi.dp, pi.sh, pi.Q)
HERE = Path(__file__).resolve().parent


def predicted_v2(k, l, eta=dp.gd.eps):
    j, s = divmod(l, 2)
    bit = eta(k + j // 2) if j % 2 == 0 else 1
    B = 5 * j * j + (33 + 5 * s) * j + j // 2 + 11 + 28 * s
    return 20 * k * k + (10 * l + 67) * k + B + bit


def predicted_H(N, a, eta=dp.gd.eps):
    return sum(predicted_v2(a + i, N - 1 - i, eta) for i in range(N)) - sum(
        predicted_v2(a + i, N - 2 - i, eta) for i in range(N - 1)
    )


def primitive(c):
    g = math.gcd(*c)
    c = [x // g for x in c]
    if c[1] < 0:
        c = [-x for x in c]
    return (c, g)


def local_image(z):
    p0, p1 = z['inputs'][:2]
    u, v = ([int(c) for c in r['coefficients']] for r in (p0, p1))
    H, J = (p0['H'], dp.gd.b(p0['a']) + 3)
    delta = u[0] * v[1] - u[1] * v[0]
    check(p1['H'] > H, "saturation.py: p1['H']>H")
    check(
        sh.valuation(delta, 2) == H and sh.valuation(delta, 3) == J,
        'saturation.py: sh.valuation(delta,2)==H and sh.valuation(delta,3)==J',
    )
    free = abs(delta) // ((1 << H) * 3**J)
    check(math.gcd(free, 6) == 1, 'saturation.py: math.gcd(free,6)==1')
    residue = literal(H)
    B = fmpz_mat([[1 << H, 0], [-(3**J) * residue, 3**J]])
    R = B.lll()
    basis = [[int(R[i, j]) for j in range(2)] for i in range(2)]
    lifts = []
    for c, d in basis:
        n0 = free * (c * v[1] - d * v[0])
        n1 = free * (d * u[0] - c * u[1])
        check(
            n0 % delta == n1 % delta == 0, 'saturation.py: n0%delta==n1%delta==0'
        )
        a, b = (n0 // delta, n1 // delta)
        check(
            [a * u[j] + b * v[j] for j in range(2)] == [free * c, free * d],
            'saturation.py: [a*u[j]+b*v[j] for j in range(2)]==[free*c,free*d]',
        )
        lifts.append([str(a), str(b)])
    candidates = []
    for a, b in itertools.product(range(-3, 4), repeat=2):
        if math.gcd(a, b) != 1:
            continue
        raw = [a * basis[0][j] + b * basis[1][j] for j in range(2)]
        c, g = primitive(raw)
        if c[0] % 3 == 0 or c[1] % 3 != 0:
            continue
        norm = sum(abs(t) for t in c)
        bits = max(8192, H + 1024, norm.bit_length() + 1024)
        values = []
        for cutoff in (bits, bits + 257):
            x = literal(cutoff)
            ev = sh.evalmod(sh.Poly(c), x, 1 << cutoff)
            check(ev, 'saturation.py: ev')
            values.append(sh.valuation(ev, 2))
        check(values[0] == values[1], 'saturation.py: values[0]==values[1]')
        check(
            values[0] >= H - sh.valuation(g, 2),
            'saturation.py: values[0]>=H-sh.valuation(g,2)',
        )
        candidates.append(
            dict(
                coefficients=list(map(str, c)),
                H=values[0],
                norm_bits=math.log2(norm),
                gain=values[0] - math.log2(norm),
                positive_gain=norm < 1 << values[0],
                positive_coefficient_guard=all(x >= 0 for x in c),
                mod_three_guard=True,
                lattice_coordinates=[a, b],
                gcd=str(g),
                bits=bits,
            )
        )
    best = max(candidates, key=lambda r: r['gain'])
    return dict(
        N=z['N'],
        a=p0['a'],
        H=H,
        J=J,
        two_input_determinant=str(delta),
        free_index=str(free),
        free_index_bits=math.log2(free),
        basis=[list(map(str, c)) for c in basis],
        basis_lifts=lifts,
        best=best,
    )


def pair_balanced_test(eta, N, a, name):
    r, q = (sh.csk.R, sh.csk.q)
    C = 16 * sh.csk.C7

    def eps(i):
        return eta(i // 2) if i % 2 == 0 else 1 - eta(i // 2)

    def term(k, l):
        j, s = divmod(l, 2)
        n = 2 * k + j
        E = k + j // 2 + (eta(k + j // 2) if j % 2 == 0 else 1)
        return C * r**E * q ** dp.gd.ch2(n) * sh.csk.cs[s] * sh.csk.zs[s] ** n

    alpha = [Q(35)]
    head = Q(35)
    E = 0
    for i in range(2 * (a + N)):
        E += eps(i)
        head += (
            C
            * r**E
            * q ** dp.gd.ch2(i)
            * sum((c * z**i for c, z in zip(sh.csk.cs, sh.csk.zs)))
        )
        if i % 2:
            alpha.append(head)
    modes = [[term(a + i, l) for l in range(N - 1)] for i in range(N)]

    def det(x):
        return fmpq_mat(
            N, N, [y for i in range(N) for y in [27 * x + alpha[a + i]] + modes[i]]
        ).det()

    raw = sh.Poly([det(Q(0)), det(Q(1)) - det(Q(0))])
    poly, den, g = sh.primitive(raw)
    coeff = [int(c) for c in poly]
    check(
        sh.valuation(coeff[0], 3) == 0,
        'saturation.py: sh.valuation(coeff[0],3)==0',
    )
    check(
        sh.valuation(coeff[1], 3) == dp.gd.b(a) + 3,
        'saturation.py: sh.valuation(coeff[1],3)==dp.gd.b(a)+3',
    )
    check(all(c % 2 for c in coeff), 'saturation.py: all(c%2 for c in coeff)')
    H = predicted_H(N, a, eta)
    bits = max(8192, H + 512)

    def source(cutoff):
        modulus = 1 << cutoff
        A, C0, t = (1, 0, 0)

        def word(seq):
            nonlocal A, C0, t
            for parity in seq:
                if parity:
                    C0 = (3 * C0 + (1 << t)) % modulus
                    A = 3 * A % modulus
                t += 1

        word((1, 1, 1, 0))
        i = 0
        while t < cutoff:
            word([1] * (7 + 5 * i + eps(i)) + [0] + [1, 1, 0, 1, 0] * (5 + i))
            i += 1
        return -C0 * pow(A, -1, modulus) % modulus

    for cutoff in (bits, bits + 257):
        val = sh.evalmod(poly, source(cutoff), 1 << cutoff)
        check(
            val and sh.valuation(val, 2) == H,
            'saturation.py: val and sh.valuation(val,2)==H',
        )
    return dict(
        name=name,
        N=N,
        a=a,
        H=H,
        J=dp.gd.b(a) + 3,
        coefficients=list(map(str, coeff)),
        denominator=str(den),
        gcd=str(g),
        bits=bits,
    )


def integer_control(M, V, J=56):
    B = fmpz_mat([[1 << V, 0], [-(3**J) * M, 3**J]]).lll()
    rows = [[int(B[i, j]) for j in range(2)] for i in range(2)]
    zero = []
    vals = []
    for a, b in itertools.product(range(-3, 4), repeat=2):
        if math.gcd(a, b) != 1:
            continue
        c, g = primitive([a * rows[0][j] + b * rows[1][j] for j in range(2)])
        value = c[0] + M * c[1]
        mod_guard = c[0] % 3 != 0 and c[1] % 3 == 0
        norm = sum(abs(t) for t in c)
        if not value:
            check(not mod_guard, 'saturation.py: not mod_guard')
            check(c == [-M, 1], 'saturation.py: c==[-M,1]')
            zero.append(c)
        else:
            H = sh.valuation(value, 2)
            check(
                norm * max(1, abs(M)) >= 1 << H,
                'saturation.py: (1<<H)<=norm*max(1,abs(M))',
            )
            vals.append(
                dict(
                    coefficients=list(map(str, c)),
                    H=H,
                    norm_bits=math.log2(norm),
                    gain=H - math.log2(norm),
                    mod_three_guard=mod_guard,
                )
            )
    check(zero, 'saturation.py: zero')
    return dict(
        M=M,
        V=V,
        J=J,
        primitive_zero=[-M, 1],
        maximum_nonzero_gain=max(z['gain'] for z in vals),
        guarded_count=sum(z['mod_three_guard'] for z in vals),
    )
