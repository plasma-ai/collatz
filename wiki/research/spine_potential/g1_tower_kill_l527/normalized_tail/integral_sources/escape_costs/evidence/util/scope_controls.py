"""Exact checks of scope counterexamples and multiplier/jet corrections."""

from checks import require
from fractions import Fraction as Q
from math import log2
from flint import fmpz_poly, nmod_poly


def lacunary(n):
    f = [0] * n
    r = 0
    while (m := (2**2**r)) < n:
        for j in range(m, n, 2 * m):
            require(f[j] == 0, 'f[j] == 0')
            f[j] = 1
        r += 1
    phi = [int(j == 0) - 2 * f[j] + (3 * f[j - 1] if j else 0) for j in range(n)]
    return (f, phi)


def tail_scope(r):
    ms = [2**2**j for j in range(r + 1)]
    factors = [fmpz_poly([1] + [0] * (2 * m - 1) + [-1]) for m in ms]
    B = factors[-1]
    C = fmpz_poly([])
    for j, m in enumerate(ms):
        part = fmpz_poly([0] * m + [1])
        quotient, remainder = divmod(B, factors[j])
        require(not remainder, 'not remainder')
        part *= quotient
        C += part
    A = B + fmpz_poly([-2, 3]) * C
    D = B.degree()
    L = 19 * D // 10 + 1
    require(2**2 ** (r + 1) >= L, '2 ** 2 ** (r + 1) >= L')
    _, c = lacunary(L)
    rem = B * fmpz_poly(c) - A
    require(
        all((rem[k] == 0 for k in range(L))), 'all((rem[k] == 0 for k in range(L)))'
    )
    w = [2**j * 3 ** (D - j) for j in range(D + 1)]
    a = sum((int(A[j]) * w[j] for j in range(D + 1)))
    b = sum((int(B[j]) * w[j] for j in range(D + 1)))
    require(a == b != 0, 'a == b != 0')
    require(int(A[D]) % 3 and int(B[D]) % 3, 'int(A[D]) % 3 and int(B[D]) % 3')
    norm = sum((abs(int(x)) for x in B))
    require(norm == 2, 'norm == 2')
    reduced_degree = (
        D
        - nmod_poly(list(map(int, A)), 3).gcd(nmod_poly(list(map(int, B)), 3)).degree()
    )
    rank_two = reduced_degree >= L - D
    return dict(
        r=r,
        D=D,
        L=L,
        character=int(A[D]) % 3,
        Bnorm=norm,
        bank=1,
        root_exact=True,
        reduced_degree_mod3=reduced_degree,
        rank_two_mod3=rank_two,
        SC_margin=(1.9 - log2(3)) * D - log2(norm),
    )


def balanced_numerator(p, D, b=1):
    a = b
    coeff = [0] * (D + 1)
    for j in range(D, 0, -1):
        r = a * pow(2**j, -1, p) % p
        if r > p // 2:
            r -= p
        coeff[j] = r
        a = (a - r * 2**j) // p
    coeff[0] = a
    require(
        sum((x * 2**j * p ** (D - j) for j, x in enumerate(coeff))) == b,
        'sum((x * 2 ** j * p ** (D - j) for j, x in enumerate(coeff))) == b',
    )
    return fmpz_poly(coeff)


def five_control(D):
    C = balanced_numerator(5, D - 2)
    A = fmpz_poly([1, 0, 1]) * C
    B = fmpz_poly([1, 0, -2]) * C
    a = sum((int(A[j]) * 2**j * 5 ** (D - j) for j in range(D + 1)))
    b = sum((int(B[j]) * 2**j * 5 ** (D - j) for j in range(D + 1)))
    require(
        (a, b) == (29, 17) and int(A[D]) % 5, '(a, b) == (29, 17) and int(A[D]) % 5'
    )
    L = 19 * D // 10 + 1
    tstar = Q(3 * 2 ** ((L + 1) // 2) * 25, 17)
    norm = sum((abs(int(x)) for x in B))
    remainder_bound = Q(2**L, 5 ** (L - D)) * tstar * norm
    require(a + 5 * b == 114 > 0, 'a + 5 * b == 114 > 0')
    return dict(
        D=D,
        L=L,
        A_D_mod5=int(A[D]) % 5,
        a=a,
        b=b,
        Bnorm=norm,
        SCinf_flat_ok=norm <= Q(5 ** (L - D), 2 * tstar),
        ARCH_upper_closes=Q(b) * (Q(29, 17) + 5) + remainder_bound < 2**L,
        exact_remainder=0,
        value=114,
    )


def formal_h1(j):
    d = 3**j
    g = 2 * d
    time = 3 * (3**j - 1) // 2
    support = (3 ** (j + 1) - 3) // 2
    gap_clock = 3**j - 1
    coeff = (2**g - 1) * 2**gap_clock
    order = 0
    z = coeff
    while z % 3 == 0:
        z //= 3
        order += 1
    require(
        3 * d - 2 * time == 3 and order == j + 1,
        '3 * d - 2 * time == 3 and order == j + 1',
    )
    return dict(
        j=j,
        depth=d,
        gap=g,
        pd_score=3,
        support=support,
        v3_coefficient=order,
        log2_real_term_lower=gap_clock + g - 1 + support * (1 - log2(3)),
    )


def factorial_h1(count):
    from math import factorial

    d, time, support, G = (1, 0, 0, 0)
    out = []
    score = 3
    for j in range(count):
        g = factorial(j + 2)
        new_d = (5 * d + 2 * g) // 3
        new_time = time + d + g
        new_score = 3 * new_d - 2 * new_time
        require(score - 2 <= new_score <= score, 'score - 2 <= new_score <= score')
        require(new_score > 3 * d - 2 * time - 5, 'new_score > 3 * d - 2 * time - 5')
        require(new_score > -2 * (time + d), 'new_score > -2 * (time + d)')
        primes = [3, 5, 7, 11, 13]
        zero_mod = {str(p): (pow(2, g, p) - 1) % p == 0 for p in primes}
        out.append(
            dict(
                j=j,
                depth=d,
                gap=g,
                pd_score=score,
                support=support,
                coefficient_zero_mod=zero_mod,
                real_term_binary_lower=G + g - 1 - support,
                gap_over_odd_prefix=g / (support + 1),
            )
        )
        time = new_time
        d = new_d
        score = new_score
        support += d
        G += g
    return out
