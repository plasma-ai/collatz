#!/usr/bin/env python3
"""Coordinate identity behind the fold verdict: L592's (O, nu) equals the
posed instrument's (D_0, A_W) exactly, hop-by-hop, so L592 SS1's B_w =
max(O, nu) is the pose's max(D_0, A_W) and the two displays are the same
statement.  500 random windows; every hop walked as d odd steps + g even
steps on the raw T-orbit with the landing anchor verified.  Exit 0 = green.
"""


def v2(n):
    return (n & -n).bit_length() - 1


def hop(d, m):
    y = 3 ** d * m
    g = v2(y - 1)
    k = (y - 1) // (1 << g) + 1
    dp = v2(k)
    mp = k >> dp
    return dp, mp, g


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


import random

random.seed(7)
for trial in range(500):
    d0 = random.randint(1, 12)
    m0 = random.choice(range(1, 32, 2))
    W = random.randint(1, 12)
    d, m = d0, m0
    x = (1 << d0) * m0 - 1
    D0 = AW = N = O = 0
    for _ in range(W):
        dp, mp, g = hop(d, m)
        for _k in range(d):                 # the odd run: d odd steps
            assert x & 1
            x = T(x)
            N += 1
            O += 1
        for _k in range(g):                 # the descent: g even steps
            assert x % 2 == 0
            x = T(x)
            N += 1
        assert x == (1 << dp) * mp - 1      # lands on the predicted anchor
        D0 += d
        AW += dp + g
        d, m = dp, mp
    nu = N + d - d0                         # d is now d_B
    assert O == D0 and nu == AW, (trial, O, D0, nu, AW)
print("500/500 windows: O == D_0 and nu == A_W exactly; "
      "every hop = d odd steps + g even steps, landing verified")
