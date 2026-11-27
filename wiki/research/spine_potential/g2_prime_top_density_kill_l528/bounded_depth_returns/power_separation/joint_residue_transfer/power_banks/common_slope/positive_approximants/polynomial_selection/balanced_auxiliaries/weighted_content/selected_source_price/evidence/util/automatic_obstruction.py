"""Exact all-order counterexample and its paid short-pin repair.

The 34-digit word, every difference column, a rational separator, the
normal recurrence, and the fixed automatic extension are reconstructed.
Only the explicitly recorded finite CRT source is asserted to realize
the base guard. Longer automatic prefixes are formal, never extensions
of that finite source.
"""

from checks import require
import json
import sys
from fractions import Fraction as F
from math import comb, gcd, log
import pair_tools as pt
from arithmetic import orbit
from flint import fmpq_mat, fmpz_mat

WORD = [
    0,
    0,
    0,
    0,
    0,
    0,
    1,
    1,
    0,
    1,
    0,
    1,
    1,
    1,
    1,
    0,
    1,
    1,
    1,
    1,
    1,
    0,
    1,
    1,
    1,
    1,
    0,
    1,
    0,
    1,
    1,
    0,
    0,
    0,
]
CHAR = [-1, 0, 1, 1, 0, 0, 0, 0, -1, -1, 0, 1]
D = [-z for z in CHAR]
BASE = 34


def evaluate(poly, x):
    t = F(0)
    for c in reversed(poly):
        t = t * x + c
    return t


def reduce(poly):
    poly = list(poly)
    for n in range(len(poly) - 1, 10, -1):
        z = poly[n]
        for i, c in enumerate(CHAR):
            poly[n - 11 + i] -= z * c
    return (poly[:11] + [0] * 11)[:11]


def automatic(N):
    out = []
    for n in range(N):
        bit = 0
        while n:
            bit ^= WORD[n % BASE]
            n //= BASE
        out.append(bit)
    return out


def homogeneous(poly, h, a, b):
    value = 0
    bp = 1
    for i in range(h + 1):
        value = a * value + (poly[i] if i < len(poly) else 0) * bp
        bp *= b
    return value


def base_certificate():
    h, K = (22, 11)
    H = fmpz_mat([WORD[j : j + K] for j in range(K)])
    require('automatic_obstruction: H.det() == 1', H.det() == 1)
    inv = fmpq_mat(H).inv()
    v = [[int(inv[j, k]) for k in range(K)] for j in range(K)]
    require(
        'automatic_obstruction: all((inv[j, k].q == 1 for j in range(K) for k in range(K)))',
        all((inv[j, k].q == 1 for j in range(K) for k in range(K))),
    )
    require(
        'automatic_obstruction: all((WORD[n] == sum((-CHAR[i] * WORD[n - K + i] for i in range(K))) for n in range(K, len(WORD))))',
        all(
            (
                WORD[n] == sum((-CHAR[i] * WORD[n - K + i] for i in range(K)))
                for n in range(K, len(WORD))
            )
        ),
    )
    for m in range(h + 2):
        lhs = [sum((WORD[m + j] * v[j][k] for j in range(K))) for k in range(K)]
        require(
            'automatic_obstruction: lhs == reduce([0] * m + [1])',
            lhs == reduce([0] * m + [1]),
        )
    lo, hi = (F(147, 125), F(1177, 1000))
    require(
        'automatic_obstruction: evaluate(CHAR, lo) < 0 < evaluate(CHAR, hi)',
        evaluate(CHAR, lo) < 0 < evaluate(CHAR, hi),
    )
    for _ in range(140):
        mid = (lo + hi) / 2
        if evaluate(CHAR, mid) < 0:
            lo = mid
        else:
            hi = mid
    approx = [evaluate(p, (lo + hi) / 2) for p in v]
    columns = []
    for d in range(1, h + 1):
        for m in range(1, h + 2 - d):
            col = [
                sum(
                    ((-1) ** i * comb(d, i) * WORD[m + k + d - i] for i in range(d + 1))
                )
                for k in range(K)
            ]
            left = [sum((col[j] * v[j][k] for j in range(K))) for k in range(K)]
            right = [0] * m + [(-1) ** (d - i) * comb(d, i) for i in range(d + 1)]
            require(
                'automatic_obstruction: left == reduce(right)', left == reduce(right)
            )
            columns.append(col)
    for power in (20, 24, 28, 32, 40, 60):
        sep = [round(x * 10**power) for x in approx]
        if min((sum((x * y for x, y in zip(sep, col))) for col in columns)) > 0:
            break
    else:
        raise AssertionError('rational separator recovery')
    g = gcd(*sep)
    sep = [x // g for x in sep]
    minimum = min((sum((x * y for x, y in zip(sep, col))) for col in columns))
    require('automatic_obstruction: minimum > 0', minimum > 0)
    A = [sum((D[i] * WORD[n - i] for i in range(min(n, 11) + 1))) for n in range(11)]
    require(
        'automatic_obstruction: A == [0, 0, 0, 0, 0, 0, 1, 1, -1, -1, -1]',
        A == [0, 0, 0, 0, 0, 0, 1, 1, -1, -1, -1],
    )
    require(
        'automatic_obstruction: all((sum((D[i] * WORD[n - i] for i in range(min(n, 11) + 1))) == 0 for n in range(11, 34)))',
        all(
            (
                sum((D[i] * WORD[n - i] for i in range(min(n, 11) + 1))) == 0
                for n in range(11, 34)
            )
        ),
    )
    P = [1 - 2 * z for z in WORD]
    require(
        'automatic_obstruction: sum(P) == -4 and sum(range(34)) == 561',
        sum(P) == -4 and sum(range(34)) == 561,
    )
    require(
        'automatic_obstruction: F(199, 200) ** 34 < F(1000, 1177)',
        F(199, 200) ** 34 < F(1000, 1177),
    )
    require(
        'automatic_obstruction: -4 + F(561, 200) == F(-239, 200) < 0',
        -4 + F(561, 200) == F(-239, 200) < 0,
    )
    rec = dict(
        test='all_order_counterexample',
        h=h,
        K=K,
        word=WORD,
        characteristic=CHAR,
        denominator=D,
        numerator=A,
        normal_hankel_determinant=1,
        growing_root_interval=['147/125', '1177/1000'],
        separator=sep,
        minimum_pairing=str(minimum),
        verified_columns=len(columns),
        automatic_prefix_nonzero_factor_bound='P(t)<=-239/200 for 199/200<=t<=1',
    )
    print(json.dumps(rec), flush=True)
    return A


def finite_source():
    a, b, M = (243, 128, 115)
    y, _ = pt.realizer(WORD, a, b, M)
    modulus = b ** len(WORD)
    y += modulus * ((106 - y) * pow(modulus, -1, 115) % 115)
    ys, e = orbit(y, a, b, M, len(WORD))
    require(
        'automatic_obstruction: e == WORD and y % 115 == 106',
        e == WORD and y % 115 == 106,
    )
    eligibility = [
        sum(((-1) ** i * comb(d, i) * ys[1 + d - i] for i in range(d + 1)))
        for d in range(1, 23)
    ]
    require('automatic_obstruction: min(eligibility) > 0', min(eligibility) > 0)
    require(
        'automatic_obstruction: all((sum(((-1) ** i * comb(d, i) * ys[m + d - i] for i in range(d + 1))) > 0 for d in range(1, 23) for m in range(1, 24 - d)))',
        all(
            (
                sum(((-1) ** i * comb(d, i) * ys[m + d - i] for i in range(d + 1))) > 0
                for d in range(1, 23)
                for m in range(1, 24 - d)
            )
        ),
    )
    h = 11
    K = 22
    q, p = pt.qp(D, e, h, a, b)
    S = sum((D[i] * ys[h + 1 - i] for i in range(h + 1)))
    price = pt.price(D, q, F(y + 1), a, b, M, h, K)
    require(
        'automatic_obstruction: a * y * q + M * p == b ** (h + 1) * S',
        a * y * q + M * p == b ** (h + 1) * S,
    )
    require(
        'automatic_obstruction: S % b ** K == 0 and price >= F(abs(S), b ** K) >= 1',
        S % b**K == 0 and price >= F(abs(S), b**K) >= 1,
    )
    print(
        json.dumps(
            dict(
                test='new_finite_GE_counterfixture',
                source=str(y),
                guard=34,
                coset=y % 115,
                all_orders_1_to_22_source_positive=True,
                minimum_actual_diagonal_difference=str(min(eligibility)),
                repaired_h=h,
                repaired_K=K,
                primitive_beta=D,
                repaired_charge=str(S // b**K),
                repaired_price=str(price),
                repaired_price_log=log(price.numerator) - log(price.denominator),
            )
        ),
        flush=True,
    )


def family(A):
    partial = 0
    Ag = []
    for i in range(11):
        partial += D[i]
        Ag.append(partial - 2 * A[i])
    for L in (1, 34, 1156):
        e = automatic(34 * L)
        prefix = [1 - 2 * z for z in e[:L]]
        B = [0] * (11 * L + 1)
        for i, z in enumerate(D):
            B[i * L] = z
        AL = []
        partial = 0
        for n in range(11 * L):
            partial += B[n]
            value = partial - prefix[n % L] * Ag[n // L]
            require('automatic_obstruction: value % 2 == 0', value % 2 == 0)
            AL.append(value // 2)
        require(
            'automatic_obstruction: gcd(*B) == 1 and pt.Qcost(B) == 3',
            gcd(*B) == 1 and pt.Qcost(B) == 3,
        )
        for k in range(34 * L):
            coeff = sum((z * e[k - i * L] for i, z in enumerate(D) if z and i * L <= k))
            require(
                'automatic_obstruction: coeff == (AL[k] if k < len(AL) else 0)',
                coeff == (AL[k] if k < len(AL) else 0),
            )
        h = 11 * L
        K = 23 * L - 1
        for a, b, M in (
            (243, 128, 115),
            (9, 8, 1),
            (2187, 2048, 1),
            (3, 2, 1),
            (5, 2, 1),
        ):
            q = homogeneous(B, h, a, b)
            p = homogeneous(AL, h, a, b)
            require('automatic_obstruction: q and F(p, q) > 0', q and F(p, q) > 0)
            Xi = F(2)
            price = pt.price(B, q, Xi, a, b, M, h, K)
            bound = 6 * Xi * a * F(a**11, b**34) ** L + 3 * F(M, a - b) / F(a) ** K
            require(
                'automatic_obstruction: price <= bound and a ** 11 < b ** 34 and (price < 1)',
                price <= bound and a**11 < b**34 and (price < 1),
            )
            pin = F(-M * p, a * q)
            require('automatic_obstruction: pin < 0', pin < 0)
            print(
                json.dumps(
                    dict(
                        test='automatic_same_word_formal_price',
                        L=L,
                        h=h,
                        K=K,
                        a=a,
                        b=b,
                        M=M,
                        guard_claimed=False,
                        xi_fixture=2,
                        price_log=log(price.numerator) - log(price.denominator),
                        bound_log=log(bound.numerator) - log(bound.denominator),
                        positive_ratio_A_over_B=True,
                        pin_negative=True,
                        coefficient_l1=6,
                        primitive_content=1,
                        q_bits=abs(q).bit_length(),
                    )
                ),
                flush=True,
            )


def wider_period_face():
    for L in (1, 34, 1156):
        P = 34 * L
        K = 11 * L
        h = P
        ell = P + K + 1
        e = automatic(ell)
        require(
            'automatic_obstruction: all((e[P + k] == e[k] for k in range(1, K + 1)))',
            all((e[P + k] == e[k] for k in range(1, K + 1))),
        )
        for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
            q = a**P - b**P
            price = F(2) * a * q / F(b) ** ell + F(M, (a - b) * a**K)
            factor = F(a**34, b**45)
            bound = F(2 * a, b) * factor**L + F(M, (a - b) * a**K)
            require(
                'automatic_obstruction: q > 0 and 0 < price <= bound < 1 and (factor < 1)',
                q > 0 and 0 < price <= bound < 1 and (factor < 1),
            )
            print(
                json.dumps(
                    dict(
                        test='same_word_wider_positive_period_face',
                        L=L,
                        h=h,
                        K=K,
                        ell=ell,
                        a=a,
                        b=b,
                        M=M,
                        guard_claimed=False,
                        xi_fixture=2,
                        primitive_content=1,
                        coefficient_l1=2,
                        Q=1,
                        full_first_difference_coefficient_mass=P,
                        value_geometric_factor=str(factor),
                        price_log=log(price.numerator) - log(price.denominator),
                        bound_log=log(bound.numerator) - log(bound.denominator),
                    )
                ),
                flush=True,
            )


if __name__ == '__main__':
    A = base_certificate()
    finite_source()
    family(A)
    wider_period_face()
