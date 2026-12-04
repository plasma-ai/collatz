"""Exact residual-polynomial and crossover-limit checks."""

from fractions import Fraction as Q
from math import gcd

from .arithmetic import affine, cycle, encode, require


def log_bounds(value, terms=50):
    """Rational enclosure using log x = 2 atanh((x-1)/(x+1))."""
    value, scale = Q(value), 0
    while value >= 2:
        value /= 2
        scale += 1
    while value < 1:
        value *= 2
        scale -= 1

    def series(x):
        z = (x-1)/(x+1)
        lower = sum((2*z**(2*j+1)/(2*j+1) for j in range(terms)), Q(0))
        tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
        return lower, lower+tail

    lower, upper = series(value)
    lo2, hi2 = series(Q(2))
    if scale >= 0:
        return lower+scale*lo2, upper+scale*hi2
    return lower+scale*hi2, upper+scale*lo2


def crossover():
    lo2, _ = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    delta = 2-(hi3+Q(1, 15))/lo2
    _, log_cost = log_bounds(540*728**14)
    margin = 728*delta-log_cost*(1/lo2+1/lo3)
    derivative = delta-Q(14, 728)*(1/lo2+1/lo3)
    require(margin > Q(233219, 1000000) and derivative > Q(273609, 1000000))
    # The derivative lower bound increases for k>=728, proving the full tail.
    intervals = 0
    for offset, start in ((235, 893), (13, 131), (71, 3985),
                          (149, 667), (991, 6481), (2617, 10339)):
        phases = cycle(start, offset)
        word = "".join(str(n % 2) for n in phases)
        p, k = len(word), word.count("1")
        for i in range(p):
            for j in range(i+1, p):
                row_a, row_b = word[i:]+word[:i], word[j:]+word[:j]
                cuts, difference = [0], 0
                for t in range(p):
                    difference += int(row_a[t])-int(row_b[t])
                    if difference == 0:
                        cuts.append(t+1)
                require(cuts[-1] == p)
                for first, last in zip(cuts, cuts[1:]):
                    if row_a[first:last] == row_b[first:last]:
                        continue
                    def phi(t):
                        return (2**t*3**(k-row_a[:t].count("1"))
                                *(phases[(i+t) % p]-phases[(j+t) % p]))
                    changed = row_a[:first]+row_b[first:last]+row_a[last:]
                    defect = affine(row_a)[1]-affine(changed)[1]
                    require(offset*defect == phi(last)-phi(first))
                    intervals += 1
    require(intervals == 15028, "balanced-interval domain coverage")
    return dict(intervals=intervals, conditional_block_threshold=728)


def residuals():
    import sympy as sp

    x = sp.Symbol("x")
    cases = [
        ("11100", 3, 5, 9, 7, None),
        ("".join(str(n % 2) for n in cycle(3985, 71)), 3, 5077565,
         -192861129725955, -27823140646528257325, 71515),
        ("".join(str(n % 2) for n in cycle(17, -1)), 3, -139,
         -54905, -104389, 139),
        ("10011011001100111", 3, 72023, 155575, 187621, None),
    ]
    for word, m, divisor, first, second, common in cases:
        word, height, data = encode(word)
        p, k, g, _, _, u, v = data
        require(g == 1)
        hpoly = sp.Poly(sum(x**h for h, _ in height), x)
        geometric = sp.Poly(sum(x**j for j in range(k)), x)
        residual = hpoly.exquo(geometric)
        require(2**p-m**k == divisor)
        require(int(sp.resultant(residual.as_expr(), x**k-2, x)) == first)
        require(int(sp.resultant(residual.as_expr(), x**p-m, x)) == second)
        if common is not None:
            require(gcd(divisor, first) == gcd(divisor, second) == common)
        modulus = abs(divisor)
        theta = pow(2, v, modulus)*pow(m, u, modulus) % modulus
        require(gcd(int(geometric.eval(theta)), modulus) == 1)
        if divisor == 5077565:
            expected = (x**37-x**36+x**33-x**32+x**27-x**26+x**24-x**22
                        +x**20-x**19+x**17-x**15+x**14-x**12+x**10-x**9
                        +x**7-x**2+1)
            require(residual.as_expr() == expected and residual.is_irreducible)
            require(hpoly.degree() == 53 and Q(3985, 71) > 5)
    return dict(exact_resultant_pairs=len(cases), irreducible_degree=37)
