"""Primitive directions, mixed halvings and exact dual certificates."""

import json
import random
from fractions import Fraction as F
from math import gcd
from common import c, fast_lattice, lg2, require, check
from propagation import member, index


def primitive(z, S):
    g = gcd(*z)
    check(g > 0 and c.odd(g) == 1, 'basis vector has only binary scalar content')
    w = [x // g for x in z]
    k = 0
    while not member(w, S):
        k += 1
        w = [2 * x for x in w]
    return (w, k - c.v2(g))


def primitive_reduce(B, S, Q):
    B = c.gauss(B, Q)
    paid = 0
    while True:
        moved = []
        exps = []
        for z in B:
            w, e = primitive(z, S)
            check(e <= 0, 'member direction can only decrease in primitive reduction')
            moved.append(w)
            exps.append(e)
        if not sum(exps):
            return (B, paid)
        before = index(B, S)
        B = c.gauss(moved, Q)
        check(index(B, S) == before + sum(exps), 'bulk line divisions exact index')
        paid -= sum(exps)


def mixed_step(B, S, Q):
    check(index(B, S) > 0, 'proper sublattice')
    check(all((primitive(z, S)[1] == 0 for z in B)), 'directions are primitive')
    sg = -1 if c.quadratic(B[0], B[1], Q) > 0 else 1
    z = [B[0][i] + sg * B[1][i] for i in range(2)]
    check(all((x % 2 == 0 for x in z)), 'mixed half is integral')
    z = [x // 2 for x in z]
    check(member(z, S), 'mixed half belongs to full lattice')
    out = c.gauss([B[0], z], Q)
    check(index(out, S) == index(B, S) - 1, 'mixed step removes one binary factor')
    return out


def cycle(B, S, Q, cap=2):
    old2 = c.quadratic(B[1], B[1], Q)
    B, pure = primitive_reduce(B, S, Q)
    used = 0
    for _ in range(cap):
        if not index(B, S):
            break
        B = mixed_step(B, S, Q)
        B, paid = primitive_reduce(B, S, Q)
        pure += paid
        used += 1
    if cap == 2 and used == 2:
        check(
            2 * c.quadratic(B[1], B[1], Q) <= old2,
            'two mixed steps halve second norm squared',
        )
    return (B, pure, used)


def random_test():
    rng = random.Random(303)
    total = halves = 0
    for _ in range(500):
        k = rng.randrange(1, 31)
        u = rng.randrange(k + 1)
        S = (1, 0, 1)
        B = [[2**u, rng.randrange(2 ** (k - u))], [0, 2 ** (k - u)]]
        p, q, r, s = [rng.randrange(-100, 101) for _ in range(4)]
        if p * s == q * r:
            s += 1
        if p * s == q * r:
            continue
        W = c.qm([[p, q], [r, s]])
        Q = W * W.transpose()
        B = c.gauss(B, Q)
        full = c.gauss([[1, 0], [0, 1]], Q)
        full2 = c.quadratic(full[1], full[1], Q)
        while index(B, S):
            B, pure, mixed = cycle(B, S, Q)
            halves += mixed
            total += 1
        check(c.quadratic(B[1], B[1], Q) == full2, 'exact full recovery')
    print(
        json.dumps(
            dict(test='random_binary_lattices', cycles=total, mixed=halves, passed=True)
        )
    )
    Q = c.qm([[1, 0], [0, 1]])
    B = c.gauss([[1, 679536967323], [0, 2**40]], Q)
    B, pure, mixed = cycle(B, (1, 0, 1), Q)
    require(index(B, (1, 0, 1)) == 31, 'index(B, (1, 0, 1)) == 31')
    require(
        c.quadratic(B[1], B[1], Q) == 4769517722,
        'c.quadratic(B[1], B[1], Q) == 4769517722',
    )
    print(
        json.dumps(
            dict(
                test='fixed_two_step_counterexample',
                basis=B,
                index_bits=31,
                second_squared=4769517722,
                full_second_squared=1,
            )
        ),
        flush=True,
    )


def run(f, J, ns, label, a=3, Y=0, adaptive=False):
    B = None
    prev = None
    for n in ns:
        if not c.hankel(f, n):
            continue
        _, _, Q, S = fast_lattice(f, n, a)
        full = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
        if B is None:
            B = full
            prev = n
            continue
        base = a**n * 2 ** J[n - 1]
        rate = lambda v: (lg2(v) / 2 - lg2(base)) / n
        full2 = c.quadratic(full[1], full[1], Q)
        moved = []
        exps = []
        for z in B:
            w, e = primitive(z, S)
            moved.append(w)
            exps.append(e)
        B = c.gauss(moved, Q)
        before = c.quadratic(B[1], B[1], Q)
        before_index = index(B, S)
        B, pure, mixed = cycle(B, S, Q)
        if adaptive:
            while index(B, S) and c.quadratic(B[1], B[1], Q) ** 5 > base**10 * 2 ** (
                4 * n
            ):
                B, pp, mm = cycle(B, S, Q)
                pure += pp
                mixed += mm
        after = c.quadratic(B[1], B[1], Q)
        check(after >= full2, 'supplier is upper bound')
        check(index(B, S) == before_index - pure - mixed, 'all index accounting exact')
        dual = None
        if not index(B, S):
            u = B[0]
            scalar = gcd(*u)
            check(
                c.odd(scalar) == 1,
                'shortest primitive lattice vector has binary scalar',
            )
            A, b = (-u[1] // scalar, u[0] // scalar)
            if b < 0 or (not b and A < 0):
                A, b = (-A, -b)
            V = c.v2(S[0] * S[2]) - c.v2(scalar)
            value_gcd = gcd(A * S[0] + b * S[1], b * S[2])
            check(value_gcd == 2**V, 'exact dual-character value spacing')
            pi2 = c.quadratic([A, b], [A, b], Q.inv())
            h2 = F(2 ** (2 * V), pi2)
            check(h2 <= after <= F(4, 3) * h2, 'dual witness brackets second minimum')
            dual = dict(
                A=str(A),
                b=str(b),
                V=V,
                pi2=str(pi2),
                h2=str(h2),
                same_bank=A == Y * b,
                height_bits=max(abs(A), abs(b)).bit_length(),
            )
        if adaptive:
            check(
                (after**5 <= base**10 * 2 ** (4 * n))
                == (full2**5 <= base**10 * 2 ** (4 * n)),
                'adaptive pass precisely matches full second-minimum pass',
            )
        print(
            json.dumps(
                dict(
                    label=label,
                    n=n,
                    previous=prev,
                    rate=rate(after),
                    passes=after**5 <= base**10 * 2 ** (4 * n),
                    full_rate=rate(full2),
                    index_left=index(B, S),
                    binary_exponents=exps,
                    pure=pure,
                    mixed=mixed,
                    contraction=str(after / before),
                    before_rate=rate(before),
                    root_first=Y * B[0][0] + B[0][1] == 0,
                    dual=dual,
                )
            ),
            flush=True,
        )
        prev = n
