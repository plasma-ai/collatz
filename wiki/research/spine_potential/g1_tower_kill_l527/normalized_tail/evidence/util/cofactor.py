"""Exact first test of the h=3 sampled-tail cofactor size argument.

No finite numerical profile is used as an asymptotic premise. The script
checks the identities and explicit inequalities in L3163 and the mixed-phase note.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod

from .core import data, det, v2
from .harness import check

q = F(3, 2)
r = q**-3
x = F(8, 9) ** 3
c = F(1, 3)
z = F(8, 9)
kappa_lower = F(11, 19)


def fdet(matrix):
    denominators = [lcm(*(entry.denominator for entry in row)) for row in matrix]
    integer = [
        [int(entry * d) for entry in row] for row, d in zip(matrix, denominators)
    ]
    return F(det(integer), prod(denominators))


def delta(j):
    return (
        c * x**j * r ** (j * (j - 1) // 2) * sum(z**s * q ** (-s * j) for s in range(3))
    )


def node_sum(m):
    result = F(0)
    for labels in product(range(3), repeat=m):
        total = sum(labels)
        weight = (z * q ** (-(m - 1))) ** total
        weight *= prod(
            1 - q ** (-(3 * (j - i) + labels[j] - labels[i]))
            for i in range(m)
            for j in range(i + 1, m)
        )
        check(weight > 0, 'positive disjoint-node summand')
        result += weight
    return result


def run():
    depths = [1 + (j + 2) // 3 for j in range(200)]
    S, T, E = data(depths, [1] * (len(depths) - 1))
    u = [F(E[3 * j], 3 ** S[3 * j]) for j in range(65)]
    for j in range(60):
        check(u[j + 1] - u[j] == delta(j), 'three-phase increment formula')
    rows = []
    previous = None
    for n in range(2, 21):
        m = n - 1
        sign = (-1) ** (m * (m - 1) // 2)
        J = fdet([[delta(i + j) for j in range(m)] for i in range(m)])
        base = c**m * x ** (m * (m - 1)) * r ** (m * (m - 1) * (m - 2) // 2)
        factor = sign * J / base
        check(factor > 0, 'Hankel sign')
        check(
            kappa_lower**m
            <= factor
            <= (1 + z * q ** (-(m - 1)) + z * z * q ** (-2 * (m - 1))) ** m,
            'all-order node-sum bounds',
        )
        if m <= 5:
            check(factor == node_sum(m), 'Vandermonde expansion')
        if n <= 8:
            minors = []
            for omitted in range(m + 1):
                columns = [j for j in range(m + 1) if j != omitted]
                minor = fdet([[delta(i + j) for j in columns] for i in range(m)])
                minors.append(minor)
                k = m - omitted
                ratio = minor / J
                check(ratio > 0, 'common sign of all deletion minors')
                if k:
                    check(
                        ratio <= (x * r ** (m - 1)) ** k / kappa_lower,
                        'elementary-symmetric minor ratio',
                    )
            a_minor = sum((-1) ** j * minors[j] for j in range(m + 1))
            b_minor = sum((-1) ** j * u[j] * minors[j] for j in range(m + 1))
        # Independently recover both coefficients by determinants at M=0,1.
        b = fdet([[u[i + j] for j in range(n)] for i in range(n)])
        a = fdet([[1 + u[i + j] for j in range(n)] for i in range(n)]) - b
        check(
            a
            == fdet(
                [[delta(i + j + 1) - delta(i + j) for j in range(m)] for i in range(m)]
            ),
            'slope equals the second-difference determinant',
        )
        if n <= 8:
            check((a, b) == (a_minor, b_minor), 'cofactor expansions')
        if previous is not None:
            ap, bp, jp = previous
            check(a * bp - ap * b == jp * jp, 'neighboring-pencil resultant square')
        Jnext = fdet([[delta(i + j) for j in range(n)] for i in range(n)])
        previous = (a, b, Jnext)
        D = n * (n - 1) * (4 * n + 5) // 2
        check(sum(S[6 * i] for i in range(n)) == D, 'minimal odd denominator exponent')
        aa, bb = a * 3**D, b * 3**D
        check(aa.denominator == bb.denominator == 1, 'minimal-denominator integrality')
        aa, bb = int(aa), int(bb)
        check(aa % 3 != 0 and bb % 3 == 0, 'exact denominator and 3-adic separation')
        content = gcd(aa, bb)
        e = 3 * (n - 1) * (n - 2) * (n + 3) // 2
        check(v2(content) == e, 'exact dyadic content')
        G = content // 2**e
        Q = prod((3**k - 2**k) ** (m - k) for k in range(1, m))
        check(G % Q == 0, 'universal odd Vandermonde divisor')
        surplus = G // Q
        boundary = prod(3**k - 2**k for k in range(1, m + 1))
        Qnext = Q * boundary
        Jodd = abs(J.numerator) // 2 ** v2(J.numerator)
        Jnext_odd = abs(Jnext.numerator) // 2 ** v2(Jnext.numerator)
        check(
            Jodd % Q == 0 and Jnext_odd % Qnext == 0,
            'moment determinants retain the universal divisor',
        )
        neighbor_gcd = gcd(Jodd // Q, Jnext_odd // Qnext)
        upper = boundary * neighbor_gcd**2
        check(
            upper % surplus == 0, 'neighboring reduced moments bound the pencil surplus'
        )
        A, B = aa // content, bb // content
        height = abs(A) + abs(B)
        Z = (n**3 + 7 * n * n - 4 * n - 4) // 2
        check(F(3**D, 2**e) * base == 3**Z, 'exact monomial cancellation')
        theta = (abs(a) + abs(b)) / abs(J)
        check(height == F(3**Z, G) * factor * theta, 'exact primitive norm identity')
        if m >= 2:
            X = x * r ** (m - 1)
            eta = X / ((1 - X) * kappa_lower)
            check(eta < 1, 'positive lower slope bound')
            check(1 - eta <= abs(a) / abs(J) <= 1 + eta, 'ordinary slope bound')
            check(1 - eta <= theta <= 4 * (1 + eta), 'ordinary coefficient norm bound')
        V = 9 * (n - 1) * (n + 2) // 2
        rows.append(
            {
                'n': n,
                'V': V,
                'H': height.bit_length(),
                'odd_content_bits': G.bit_length(),
                'known_divisor_bits': Q.bit_length(),
                'surplus_bits': surplus.bit_length(),
                'surplus': str(surplus),
                'neighbor_reduced_gcd': str(neighbor_gcd),
                'neighbor_reduced_gcd_bits': neighbor_gcd.bit_length(),
                'surplus_upper_bits': upper.bit_length(),
                'theta_numerator': str(theta.numerator),
                'theta_denominator': str(theta.denominator),
            }
        )
    return rows
