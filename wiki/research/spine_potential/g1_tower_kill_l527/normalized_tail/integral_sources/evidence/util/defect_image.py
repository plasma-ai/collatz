"""Directive test: full-kernel single-point image on resonance_transport's tapes.

Tapes (their conventions): d_i = 2+i (ramp), the same with d_2 = 3 (one
defect), and 2+i+(popcount(i) mod 2) (persistent defects); d_0 = 2.
t_l = 2^(l+s_l)/3^s_l, s_l = d_1+...+d_l, F(z) = sum t_l z^l, and an
integer realizer has F(1) = -3^d_0 M.  Kernel: deg Q <= n, deg P <= m=n-1,
coefficients m+1..m+K of QF vanish (K=n is their diagonal kernel, dim 1).
Image: (A,B)=(P(1),Q(1)) for the whole integer kernel, cleared and divided
jointly; coordinates (A, 3^d_0 B) carry the original prefix weight.
V = min over the image of v2(B F(1) - A), certified by the tail bound.
Margins in bits: m_J = V - log2 lambda_2(J) (realized escape),
m_D = V - log2 lambda_2(D_V) (Dirichlet lattice of F(1) mod 2^V, same
weights; m_J <= m_D since J is a sublattice), m_S = V - log2 max over the
LLL source basis of its image norm (an M-independent certificate).
"""

from checks import require
import json, sys
from fractions import Fraction
from math import gcd, lcm, log2
from pathlib import Path
from flint import fmpz_mat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lattice2 import minima1, n1
from residue import odd_divide


def depth(family, i):
    if family == 'defect':
        return 3 if i == 2 else 2 + i
    if family == 'thue_morse':
        return 2 + i + i.bit_count() % 2
    return 2 + i


def v2(x):
    return (abs(x) & -abs(x)).bit_length() - 1


def tape(family, L):
    s, terms, vals = (0, [Fraction(1)], [0])
    for i in range(1, L + 1):
        s += depth(family, i)
        terms.append(Fraction(2 ** (i + s), 3**s))
        vals.append(i + s)
    return (terms, vals)


def F1_mod(family, prec):
    """Exact backward Horner sum with decreasing retained precision.

    Successive terms have ratio 2**(1+d_i)/3**d_i. A term whose
    binary order reaches prec and all subsequent terms vanish modulo
    2**prec. Odd division uses a small odd denominator, avoiding repeated
    inverses modulo the much larger power of two.
    """
    valuations, depths = [0], []
    i = 1
    while True:
        d = depth(family, i)
        next_order = valuations[-1] + 1 + d
        if next_order >= prec:
            break
        depths.append(d)
        valuations.append(next_order)
        i += 1
    tail = 1
    for j in range(len(depths) - 1, -1, -1):
        d = depths[j]
        bits = prec - valuations[j]
        tail = (1 + odd_divide(tail << (1 + d), 3**d, bits)) % (1 << bits)
    return tail % (1 << prec)


def check_residue():
    """Compare backward Horner with direct inverse-power sums on small domains."""
    for family in ('ramp', 'defect', 'thue_morse'):
        for bits in (1, 2, 3, 7, 16, 64, 127, 256, 512):
            s = i = total = 0
            modulus = 1 << bits
            while i + s < bits:
                total = (total + pow(2, i + s, modulus) * pow(3, -s, modulus)) % modulus
                i += 1
                s += depth(family, i)
            require(
                F1_mod(family, bits) == total,
                'backward sum equals independent inverse-power sum',
            )


def int_kernel(rows):
    a = fmpz_mat(rows)
    hn, u = a.transpose().hnf(transform=True)
    require(u * a.transpose() == hn, 'exact obligation: u * a.transpose() == hn')
    ker = [
        [int(u[i, j]) for j in range(u.ncols())]
        for i in range(hn.nrows())
        if not any((hn[i, j] for j in range(hn.ncols())))
    ]
    red = fmpz_mat(ker).lll()
    require(
        not any(red * a.transpose()), 'exact obligation: not any(red * a.transpose())'
    )
    return [[int(red[i, j]) for j in range(red.ncols())] for i in range(red.nrows())]


def run(family, n, K):
    m = n - 1
    terms, vals = tape(family, m + K + 2)
    rows = []
    for k in range(m + 1, m + K + 1):
        row = [terms[k - j] for j in range(n + 1)]
        den = lcm(*(x.denominator for x in row))
        z = [int(x * den) for x in row]
        g = gcd(*z)
        rows.append([x // g for x in z])
    ker = int_kernel(rows)
    pairs = []
    for Q in ker:
        P = [
            sum((Q[j] * terms[k - j] for j in range(min(k, n) + 1)))
            for k in range(m + 1)
        ]
        pairs.append((sum(P), Fraction(sum(Q))))
    den = lcm(*(x.denominator for pr in pairs for x in pr))
    w = 3 ** depth(family, 0)
    zz = [(int(A * den), int(B * den)) for A, B in pairs]
    c = gcd(*(x for pr in zz for x in pr))
    zz = [(A // c, B // c) for A, B in zz]
    hn = fmpz_mat([[A, w * B] for A, B in zz]).hnf()
    basis = [
        tuple((int(hn[i, j]) for j in range(2)))
        for i in range(hn.nrows())
        if hn[i, 0] or hn[i, 1]
    ]
    require(len(basis) in (1, 2), 'exact obligation: len(basis) in (1, 2)')
    prec = 4 * max((x.bit_length() for pr in zz for x in pr)) + 64
    F1 = F1_mod(family, prec)
    mod = 1 << prec
    vs = [v2((B * F1 - A) % mod) for A, B in zz if (B * F1 - A) % mod]
    V = min(vs)
    require(V < prec - 64, 'exact obligation: V < prec - 64')
    srcmax = max((abs(A) + w * abs(B) for A, B in zz))
    if len(basis) == 1:
        return dict(
            family=family,
            n=n,
            K=K,
            rank=len(ker),
            V=V,
            det_bits=None,
            index_bits=None,
            l1_bits=n1(basis[0]).bit_length(),
            l2_bits=None,
            m_J=round(V - log2(n1(basis[0])), 1),
            m_D=None,
            m_S=round(V - log2(srcmax), 1),
            source_bits=max((abs(x) for q in ker for x in q)).bit_length(),
        )
    det = abs(basis[0][0] * basis[1][1] - basis[0][1] * basis[1][0])
    l1, l2, x1, x2 = minima1(*basis)
    d1, d2, _, _ = minima1((F1 % (1 << V), w), (1 << V, 0))
    require(d1 <= l1 and d2 <= l2, 'exact obligation: d1 <= l1 and d2 <= l2')
    odd = det >> V
    return dict(
        family=family,
        n=n,
        K=K,
        rank=len(ker),
        V=V,
        det_bits=det.bit_length(),
        index_bits=odd.bit_length() if odd << V == det else None,
        l1_bits=l1.bit_length(),
        l2_bits=l2.bit_length(),
        m_J=round(V - log2(l2), 1),
        m_D=round(V - log2(d2), 1),
        m_S=round(V - log2(srcmax), 1),
        source_bits=max((abs(x) for q in ker for x in q)).bit_length(),
    )
