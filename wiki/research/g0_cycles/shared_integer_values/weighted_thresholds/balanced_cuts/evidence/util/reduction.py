"""Exact balanced row-kernel rounding, individually or by exponent class."""

from __future__ import annotations

from math import gcd

from .arithmetic import cycle, egcd, need


def reduce_word(word, grouped=False):
    origin = word.index(1)
    w = word[origin:] + word[:origin]
    K = len(w)
    j = w.index(2)
    n, D = cycle(w)
    g = gcd(n[0], D)
    P = n[1] - n[0]
    h, a, beta = egcd(P, 2 * D)
    need(h == 2 * g, 'initial gcd value')
    c = [0] * K

    def row(k, scale):
        c[k] += 3 * scale
        c[(k + 1) % K] -= (1 << w[k]) * scale

    # w_k = 3 delta_k - 2^e_k delta_(k+1); J=-w_0-w_j=2.
    c[1] += a
    c[0] -= a
    row(0, -beta)
    row(j, -beta)
    before_bits = max(abs(x).bit_length() for x in c)
    v = 2 * 3 ** (K - 2)  # v_k=2^S_k 3^(K-k-1), beginning at k=1.
    sum0 = sumj = 0
    coord_bounds = [0] * K
    rounding = {}
    classes = {}
    nonintegral = {}
    remainders = {}

    def bound_row(k, scale):
        coord_bounds[k] += 3 * abs(scale)
        coord_bounds[(k + 1) % K] += (1 << w[k]) * abs(scale)

    for k in range(1, K):
        if k != j:
            # beta_k=beta*v_k/P; exact nearest integer, ties upward.
            num = beta * v
            if grouped:
                rounded, rem = divmod(num, P)
                classes.setdefault(w[k], []).append(k)
                if rem:
                    nonintegral.setdefault(w[k], []).append(k)
                remainders[w[k]] = remainders.get(w[k], 0) + rem
            else:
                rounded = (2 * num + P) // (2 * P)
                need(abs(num - rounded * P) * 2 <= P, 'rounding error')
            rounding[k] = rounded
        if k < K - 1:
            v, rem = divmod(v << w[k], 3)
            need(rem == 0, 'smooth monomial update')
    if grouped:
        for exponent, indices in classes.items():
            up = (2 * remainders[exponent] + P) // (2 * P)
            eligible = nonintegral.get(exponent, [])
            need(0 <= up <= len(eligible), 'group rounding count')
            need(2 * abs(remainders[exponent] - up * P) <= P, 'group rounding error')
            for k in eligible[:up]:
                rounding[k] += 1
            A = 2 - (1 << (exponent - 1))
            B = (1 << (exponent - 1)) - 1
            bound_row(0, A)
            bound_row(j, B)
    for k, rounded in rounding.items():
        A = 2 - (1 << (w[k] - 1))
        B = (1 << (w[k] - 1)) - 1
        row(k, -rounded)
        sum0 += rounded * A
        sumj += rounded * B
        if grouped:
            bound_row(k, 2)
        else:
            bound_row(k, 1)
            bound_row(0, A)
            bound_row(j, B)
    row(0, sum0)
    row(j, sumj)
    need(sum(c) == 0, 'lost balance')
    need(sum(x * y for x, y in zip(c, n)) == 2 * g, 'lost exact cut value')
    # Reference vector (2g/P)*(delta_1-delta_0) has each coordinate <=1.
    need(P >= 2 * g, 'reference size')
    need(all(2 * abs(x) <= 2 + b for x, b in zip(c, coord_bounds)), 'coordinate bound')
    H = 1 << max(w)
    Bnd = 6 * H if grouped else 1 + 3 * K * H
    need(max(map(abs, c)) <= Bnd, 'uniform coefficient bound')
    result = dict(
        grouped=grouped,
        K=K,
        E=sum(w),
        origin=origin,
        row_two=j,
        q_bits=(D // g).bit_length(),
        before_bits=before_bits,
        after_bits=max(abs(x).bit_length() for x in c),
        max_weight=max(map(abs, c)),
        bound=Bnd,
        support=sum(x != 0 for x in c),
        value='2/q',
        core_is_subunit=(g < D),
        coefficients=c,
    )
    return result
