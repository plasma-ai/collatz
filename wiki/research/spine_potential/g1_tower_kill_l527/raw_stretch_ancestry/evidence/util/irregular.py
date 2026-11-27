"""Exact finite checks for complete-word ancestry and its scoped repairs."""

from .checks import require
from fractions import Fraction as F
from math import comb, gcd, lcm, log2
import json
from flint import fmpq, fmpq_mat
from .gaussian import ev, gaussian, general_coeff, source_residue, val2
from .words import v2, vp
from .companions import realize


def sparse_two_phase():
    q = F(2, 3)
    d = 4
    depth = lambda i: d + i + i % 2
    rows = []
    for m, n in ((6, 2), (9, 3), (12, 4), (18, 5), (24, 7), (36, 10)):
        g = gaussian(n, q * q)
        B = [F(0)] * (2 * n + 1)
        for j in range(n + 1):
            B[2 * j] = (-1) ** j * 4**j * q ** ((2 * m + 3 + 2 * d) * j - j * j) * g[j]
        c = general_coeff(depth, m + n + 4)
        P = [
            sum((B[j] * c[k - j] for j in range(min(k, 2 * n) + 1)))
            for k in range(m + 1)
        ]
        for k in range(m + 1, m + n + 1):
            require(
                sum((B[j] * c[k - j] for j in range(2 * n + 1))) == 0,
                'sum((B[j] * c[k - j] for j in range(2 * n + 1))) == 0',
            )
        k = m + n + 1
        ck = sum((B[j] * c[k - j] for j in range(2 * n + 1)))
        S = lambda j: d * j + comb(j + 1, 2) + (j + 1) // 2
        V = k + S(k) - n * (n + 1)
        require(val2(ck) == V, 'val2(ck) == V')
        E = S(m) + n * n + n
        pp, qq = (sum(P), sum(B))
        require((3**E * pp).denominator == 1, '(3 ** E * pp).denominator == 1')
        require((3**E * qq).denominator == 1, '(3 ** E * qq).denominator == 1')
        bits = V + 100
        err = (int(3**E * qq) * source_residue(depth, bits) - int(3**E * pp)) % (
            1 << bits
        )
        require(v2(err) == V, 'v2(err) == V')
        rows.append(dict(m=m, n=n, E=E, V=V, margin=V - log2(3) * E))
    return rows


def pencil(depth, n, stride, a=3, row_step=1, offset=0):
    q = fmpq(a, 2)
    aa, bb = ([fmpq(-(a ** depth(0)))], [fmpq(-1)])
    for j in range(1, (stride + row_step) * (n - 1) + offset + 1):
        ratio = q ** depth(j)
        aa.append(aa[-1] * ratio)
        bb.append(bb[-1] * ratio - 2**j)
    am = fmpq_mat(
        [[aa[offset + row_step * i + stride * j] for j in range(n)] for i in range(n)]
    )
    bm = fmpq_mat(
        [[bb[offset + row_step * i + stride * j] for j in range(n)] for i in range(n)]
    )
    lead = am.det()
    if not lead:
        return None
    poly = (-am.solve(bm)).charpoly() * lead
    require(poly(0) == bm.det(), 'poly(0) == bm.det()')
    require(poly(2) == (bm + 2 * am).det(), 'poly(2) == (bm + 2 * am).det()')
    den = lcm(*(int(c.denominator) for c in poly))
    require(den == 1 << v2(den), 'den == 1 << v2(den)')
    cs = [int(c * den) for c in poly]
    content = gcd(*cs)
    cs = [c // content for c in cs]
    require(gcd(*cs) == 1, 'gcd(*cs) == 1')
    H = sum((abs(c) for c in cs)).bit_length()
    bits = 2 * H + 200
    while True:
        modulus = 1 << bits
        rho = -source_residue(depth, bits) * pow(3, -depth(0), modulus) % modulus
        value = ev(cs, rho) % modulus
        if value:
            V = v2(int(value))
            break
        bits *= 2
        require(bits < 1000000, 'bits < 1000000')
    return (
        dict(
            n=n,
            stride=stride,
            row_step=row_step,
            offset=offset,
            V=V,
            H=H,
            margin=V - H,
            ternary_content=vp(content, 3),
            degree=len(cs) - 1,
        ),
        cs,
    )


def determinant_tests():
    families = {
        'ramp': lambda i: 4 + i,
        'alternating': lambda i: 4 + i + i % 2,
        'popcount': lambda i: 4 + i + i.bit_count() % 2,
        'three_phase_control': lambda i: 1 + (i + 2) // 3,
    }
    rows = []
    witness = None
    for name, depth in families.items():
        for n in (3, 6, 9):
            for stride in (1, 2, 3):
                ans = pencil(depth, n, stride)
                if ans is None:
                    rows.append(
                        dict(family=name, n=n, stride=stride, leading_singular=True)
                    )
                    continue
                row, cs = ans
                row['family'] = name
                rows.append(row)
                if name == 'three_phase_control' and stride == 3 and (n in (6, 9)):
                    require(
                        (row['V'], row['H']) == {6: (411, 314), 9: (1224, 963)}[n],
                        "(row['V'], row['H']) == {6: (411, 314), 9: (1224, 963)}[n]",
                    )
                if name == 'popcount' and n == 6 and (stride == 2):
                    precision = row['V'] + 1
                    depths = [depth(0)]
                    clock = 0
                    while clock <= precision:
                        depths.append(depth(len(depths)))
                        clock += depths[-1] + 1
                    xs, an, ds, ms, es, letters = realize(
                        depths, [[0]] * (len(depths) - 1)
                    )
                    val = int(ev(cs, ms[0]))
                    require(
                        val and v2(abs(val)) == row['V'],
                        "val and v2(abs(val)) == row['V']",
                    )
                    require(
                        all((e['A'] == 1 for e in es)), "all((e['A'] == 1 for e in es))"
                    )
                    witness = dict(
                        depths=depths,
                        source_bank=ms[0],
                        source_bits=ms[0].bit_length(),
                        V=row['V'],
                        polynomial_coefficients=cs,
                    )
    return dict(rows=rows, fixed_source_witness=witness)


def parity_selected_tests():
    depth = lambda i: 4 + i + i.bit_count() % 2
    rows = []
    for n in (3, 6, 9):
        for rs, cs, offset in (
            (2, 2, 1),
            (2, 4, 1),
            (4, 4, 1),
            (4, 4, 3),
            (2, 2, 0),
            (4, 2, 3),
        ):
            ans = pencil(depth, n, cs, row_step=rs, offset=offset)
            if ans is None:
                rows.append(
                    dict(
                        n=n,
                        row_step=rs,
                        stride=cs,
                        offset=offset,
                        leading_singular=True,
                    )
                )
            else:
                rows.append(ans[0])
    return rows
