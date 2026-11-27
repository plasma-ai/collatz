"""Exact anchored successor densities and reset-row transport.

All tests use one original integer history, including both endpoints.
The checks prove finite polynomial identities only, never a log estimate.
"""

from __future__ import annotations

from math import gcd

from source_transport import (
    ONE,
    add,
    bar,
    history,
    mul,
    real,
    root,
    scale,
    shift,
    spatial,
    square,
)


def check(n, N, a=3, c=1):
    xs = history(n, N, a, c)
    ys = [(a - 2) * x + c for x in xs]
    D = {(t, 0): 1 for t in range(N)}
    P = dict.fromkeys(enumerate(ys[:-1]), 1)
    H = add(P, scale(D, -1))
    E = add({(t, y // 2): 1 for t, y in enumerate(ys[:-1]) if y % 2 == 0}, scale(D, -1))
    O = {(t, (y - 1) // 2): 1 for t, y in enumerate(ys[:-1]) if y % 2}
    if add(spatial(E, 2), shift(spatial(O, 2), x=1)) != H:
        raise AssertionError('Anchored parity split lost its ghost')
    left = spatial(E, a)
    right = shift(O, x=(c + 1) // 2)
    Q = shift(add(left, right), t=1)
    eta = add({(0, ys[0]): 1}, {(0, 0): -1})
    Hnew = add(Q, eta)
    direct = add(dict.fromkeys(enumerate(ys), 1), {(t, 0): -1 for t in range(N + 1)})
    terminal = add({(N, ys[-1]): 1}, {(N, 0): -1})
    if Hnew != direct or Hnew != add(H, terminal):
        raise AssertionError('Anchored exact source/terminal identity failed')
    levels = 0
    for q in range(6):
        for r in range(4):
            m = 2**q * a**r
            aa = add(ONE, root(add(square(E), square(O)), m))
            bb = add(ONE, root(add(square(left), square(right)), m))
            jj = root(real(mul(left, bar(right))), m)
            ee = root(add(square(eta), real(mul(Q, bar(eta)))), m)
            if spatial(aa, 2) != add(ONE, root(square(H), 2 * m)):
                raise AssertionError('Anchored predecessor density mismatch')
            if add(bb, jj) != add(ONE, root(square(Q), m)):
                raise AssertionError('Anchored joining denominator mismatch')
            if add(bb, jj, ee) != add(ONE, root(square(Hnew), m)):
                raise AssertionError('Anchored source reinsertion mismatch')
            # The complete zero-row equation. The reset term is selected
            # by the actual predecessor congruence, with no phase average.
            target = {(t, 2 * y): 1 for t, y in enumerate(ys) if y % m == 0}
            oldmod = 2 * m // gcd(a, m)
            row = {(t, a * y): 1 for t, y in enumerate(ys[:-1]) if y % oldmod == 0}
            reset = {
                (t, y + c): 1 for t, y in enumerate(ys[:-1]) if (y + c) % (2 * m) == 0
            }
            source = {(0, 2 * ys[0]): 1} if ys[0] % m == 0 else {}
            if target != add(source, shift(add(row, reset), t=1)):
                raise AssertionError('Reset-row transport failed')
            levels += 1
    return dict(
        n=n,
        N=N,
        a=a,
        c=c,
        levels=levels,
        parity_split=True,
        both_endpoints=True,
        four_true_densities=True,
        complete_zero_row_transport=True,
    )


def collect():
    cases = [
        (27, 70, 3, 1),
        (10, 5, 3, 1),
        (9, 8, 3, 1),
        (1, 12, 3, 1),
        (1024, 16, 3, 1),
        (1, 12, 3, -1),
        (5, 15, 3, -1),
        (17, 23, 3, -1),
        (7, 20, 5, 1),
    ]
    cases += [((4**j - 1) // 3, 2 * j + 3, 3, 1) for j in [2, 4, 8]]
    rows = [check(*case) for case in cases]
    out = dict(originals=rows, standing='Exact finite identities; no signed estimate')
    return out
