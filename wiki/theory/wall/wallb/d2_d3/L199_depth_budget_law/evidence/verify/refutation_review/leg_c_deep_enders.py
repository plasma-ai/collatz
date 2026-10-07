#!/usr/bin/env python3
"""Leg C of the L199 refutation review: horizon deep-enders of every depth.

Exact integer arithmetic only. This leg is the witness for findings 1
and 2 of the report.

Theorem (proved in the report; this leg instantiates and checks it).
For every D >= 1 there is a start x0 whose c = 1 horizon window
k0 = floor(log2 x0) ends at an endpoint y = T^k0(x0) with
nu2(y + 1) >= D. Construction: pick o with an integer y in
[5*3^o/4, 2*3^o) such that y == -1 mod 2^D and 3 does not divide y;
walk backward from y through o odd preimages (w = (2v - 1)/3 when
v == 2 mod 3), inserting a doubling v -> 2v before each odd preimage
as needed, and keeping every intermediate odd preimage prime to 3. If
the walk has j steps and its forward odd letters sit at positions
p_1 < ... < p_o, then 2^j y = 3^o x0 + c with
c = sum_r 3^(o-r) 2^(p_r), and
x0 / 2^j = y / 3^o - sum_r 3^(-r) 2^(p_r - j),
where the subtracted sum is below 1/4 (p_r <= j - 1 - (o - r)).
So x0 / 2^j lies in (1, 2): floor(log2 x0) = j, and the window of
length j from x0 is exactly the walk.

Consequences checked here:
- deep-enders of depth >= D for D = 1..80 (forward exact replay);
- the same with target residue 0, giving nu2(T^k0(x0)) >= D (the read
  of the +e_x direction) for D = 1..80;
- doubling: x -> 2^a x keeps the horizon endpoint, so the maximum
  horizon depth M(n) is nondecreasing and, by the theorem, unbounded;
  a start of depth >= D exists at every scale n >= j_D + 1;
- the residue-class family: at each scale n the class of a deep-ender
  x_n mod 2^((n-1)+d_n) class-guarantees (on every member, the same
  length-(n-1) word and) endpoint == -1 mod 2^(d_n), and holds exactly
  one member, x_n, of [2^(n-1), 2^n); with d_n -> infinity this is a
  residue-class family realizing horizon endpoint depth growing with
  the scale, of exactly the anchor family's form (anchor: d = 1).

Run from the repository root (seconds):
    uv run --no-sync python \
      wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/leg_c_deep_enders.py
"""

import sys

from tools import Checker


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def window(x, k):
    w = []
    for _ in range(k):
        w.append(x % 2)
        x = step(x)
    return w, x


def horizon(x):
    k0 = x.bit_length() - 1
    return k0, window(x, k0)[1]


def construct(D, target=-1):
    """Return (x0, j, y, o) with T^j(x0) = y == target mod 2^D, j = k0."""
    mod = 1 << D
    o = 1
    while True:
        lo = -(-5 * 3 ** o // 4)
        hi = 2 * 3 ** o
        y = lo + ((target - lo) % mod)
        while y < hi and y % 3 == 0:
            y += mod
        if y < hi:
            break
        o += 1
    v, j = y, 0
    for i in range(o):
        a = 0
        while True:
            u = v << a
            if u % 3 == 2:
                w = (2 * u - 1) // 3
                if i == o - 1 or w % 3:
                    break
            a += 1
            assert a <= 6
        v, j = w, j + a + 1
    return v, j, y, o


def main():
    checker = Checker()
    table = []
    ok = True
    for D in range(1, 81):
        x0, j, y, o = construct(D)
        k0, end = horizon(x0)
        word, _ = window(x0, k0)
        good = (k0 == j and end == y and nu2(end + 1) >= D
                and sum(word) == o
                and (1 << j) * y - 3 ** o * x0 >= 0)
        ok = ok and good
        table.append((D, o, j, nu2(end + 1), x0))
    checker.check('for every D = 1..80 the constructed start x0 has horizon '
                  'window k0 = floor(log2 x0) = j and endpoint depth '
                  'nu2(T^k0(x0) + 1) >= D (forward exact replay)', ok)
    for D, o, j, dep, x0 in table:
        if D in (1, 2, 5, 10, 15, 20, 30, 40, 60, 80):
            print(f'  D = {D}: o = {o}, scale n = {j + 1}, k0 = {j}, '
                  f'exact depth {dep}, x0 = {x0}')

    # the same construction with target 0 gives nu2(x_k) >= D, the
    # endpoint read of the +e_x direction
    ok = True
    for D in range(1, 81):
        x0, j, y, o = construct(D, target=0)
        k0, end = horizon(x0)
        ok = ok and k0 == j and end == y and nu2(end) >= D
    checker.check('target 0: for every D = 1..80 a start has horizon '
                  'endpoint with nu2(T^k0(x0)) >= D (the x read)', ok)

    # doubling keeps the horizon endpoint
    ok = True
    for D in (10, 40, 80):
        x0, j, y, o = construct(D)
        for a in range(0, 30):
            k0, end = horizon(x0 << a)
            ok = ok and k0 == j + a and end == y
    checker.check('doubling: 2^a x0 has horizon window j + a and the same '
                  'endpoint (a < 30, D in {10, 40, 80})', ok)

    # a depth-growing residue-class family at every scale n = 2..120
    best = {}
    for D, o, j, dep, x0 in table:
        best[j + 1] = max(best.get(j + 1, (0, 0)), (dep, x0))
    fam = {}
    cur = (0, None)
    cur_n = None
    for n in range(2, 121):
        if n in best and best[n][0] > cur[0]:
            cur, cur_n = best[n], n
        if cur[1] is not None:
            fam[n] = (cur[0], cur[1] << (n - cur_n))
    ok = True
    for n, (d, xn) in fam.items():
        lo, hi = 1 << (n - 1), 1 << n
        k0 = n - 1
        ok = ok and lo <= xn < hi
        wn, en = window(xn, k0)
        ok = ok and nu2(en + 1) >= d
        mod = 1 << (k0 + d)
        # exactly one member of the class in the block
        ok = ok and (xn % mod == xn)
        # the class guarantees word and endpoint == -1 mod 2^d on lifts
        for t in (1, 2, 3, 17, 1 << 40):
            w, e = window(xn + t * mod, k0)
            ok = ok and w == wn and (e + 1) % (1 << d) == 0
    depths = [fam[n][0] for n in sorted(fam)]
    checker.check('residue-class family: for each scale n the class of x_n '
                  'mod 2^((n-1)+d_n) holds exactly one block member x_n and '
                  'guarantees horizon depth >= d_n on every checked lift '
                  '(n = ' + f'{min(fam)}..{max(fam)})', ok)
    checker.check('the family depth d_n is nondecreasing and grows with the '
                  f'scale (d_n from {depths[0]} to {depths[-1]})',
                  all(depths[i] <= depths[i + 1]
                      for i in range(len(depths) - 1))
                  and depths[-1] >= 60)
    print('  family depth d_n at n = 10, 20, 40, 60, 80, 100, 120: '
          + ', '.join(str(fam[n][0]) for n in (10, 20, 40, 60, 80, 100, 120)))
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
