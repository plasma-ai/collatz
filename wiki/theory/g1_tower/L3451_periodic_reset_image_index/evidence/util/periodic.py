import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def v3(a):
    if not a:
        return math.inf
    n = abs(a)
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def run(r):
    D = r + 1
    L = 2 * D
    t = 2 ** (r - 1)
    cs = [0] * (L + 1)
    j = 0
    while j + j // r <= L:
        cs[j + j // r] = 2**j
        j += 1
    q0 = [1] + [0] * r + [-(2**r)]
    q1 = [0, 1 - t] + [t] * r
    pp = [
        [sum((q[j] * cs[n - j] for j in range(n + 1))) for n in range(D + 1)]
        for q in (q0, q1)
    ]
    check(pp[0] == [2**j for j in range(r)] + [0, 0], 'first numerator')
    check(
        pp[1] == [0] + [2 ** (j - 1) - t for j in range(1, r + 1)] + [t * (2**r - 1)],
        'second numerator',
    )
    check(
        all(
            (
                sum((q[j] * cs[n - j] for j in range(D + 1))) == 0
                for q in (q0, q1)
                for n in range(D + 1, L)
            )
        ),
        'contact',
    )
    C = fmpz_mat([[cs[n - j] for n in range(D + 1, L)] for j in range(D + 1)])
    KR = fmpz_mat([q0, q1])
    check(
        C.rank() == D - 1 and (not any((a for row in (KR * C).tolist() for a in row))),
        'kernel ranks',
    )
    hh = KR.transpose().hnf()
    basis = [row for row in hh.tolist() if any(row)]
    check(abs(int(fmpz_mat(basis).det())) == 1, 'primitive full kernel')
    ev = [
        [sum((a * 2**j * 3 ** (D - j) for j, a in enumerate(p))) for p in pair]
        for pair in zip(pp, (q0, q1))
    ]
    determinant = abs(ev[0][0] * ev[1][1] - ev[0][1] * ev[1][0])
    check(determinant == 2 ** (4 * r + 1) * (2**r - 1), 'all-order determinant formula')
    check(
        all((row[0] % 3 == 0 for row in ev)) == (r % 2 == 0),
        'raw mod-three class empty exactly for even r',
    )
    check(
        ev[0] == [9 * (4**r - 3**r), 3 ** (r + 1) - 2 ** (2 * r + 1)],
        'exact first image',
    )
    bank_content = math.gcd(ev[0][0], 27 * ev[0][1])
    check(bank_content == 9, 'complete original-bank content')
    primitive = [ev[0][0] // 9, 3 * ev[0][1]]
    check(
        primitive[0] % 3 and primitive[1] % 3 == 0,
        'primitive root guard survives raw empty class',
    )
    height = sum((abs(a) for a in primitive))
    check(height == 7 * 4**r - 10 * 3**r, 'complete primitive height')
    check(height < 2 ** (4 * r + 1), 'positive finite bank lower bound')
    coefficient_height = max((abs(a) for a in pp[0] + q0))
    check(coefficient_height == 2**r, 'unique first-pair coefficient lift')
    depths = [3] + [1 + (j % r == 0) for j in range(1, 2 * r + 1)]
    S = T = E = 0
    for j in range(2 * r):
        E = 3 ** depths[j] * E + 2**T
        S += depths[j]
        T += 1 + depths[j + 1]
    check(
        (S, T, E)
        == (2 * r + 3, 4 * r + 2, (4**r - 3**r) * (3 ** (r + 1) + 2 ** (2 * r + 1))),
        'complete two-block clocks and offset',
    )
    double_cost = 28 * 3 ** (r + 2) * 2**r * (2**r - 1)
    check(
        2 ** (4 * r + 1) * 126 * 3**r > double_cost * 4**r,
        'even separately paying odd index and coefficient lift',
    )
    return dict(
        r=r,
        D=D,
        L=L,
        index_2part=4 * r + 1,
        index_oddpart=2**r - 1,
        raw_mod3_empty=r % 2 == 0,
        basis_3valuations=[[v3(a), v3(b)] for a, b in ev],
        complete_bank_content=bank_content,
        primitive_bank_height=height,
        unique_coefficient_lift_height=coefficient_height,
        complete_prefix=[S, T, E],
    )
