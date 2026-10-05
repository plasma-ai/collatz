#!/usr/bin/env python3
"""Constructed-instance test of (ii)'s implication: on a hop with g <= G and
m, m' <= M, C = G + log2 M, d > C/(L3-1) forces d' > d.  Exact form of the
antecedent with G = g, M = max(m, m'): (L3-1) d > g + log2 M <=> 3^d > 2^(d+g) M.
Small m, large d hops are constructed algebraically (x = 2^d m - 1).
Also records the exact f-bracket identity c x' = y - 1 - x' (so f = 1 + c/(2^g x' + 1))."""
def v2(n): return (n & -n).bit_length() - 1
tested = fails = 0
nonvac = 0
fb_bad = 0
for d in range(1, 121):
    for m in range(1, 200, 2):
        y = 3 ** d * m - 1
        g = v2(y)
        xn = y >> g
        dp = v2(xn + 1); mp = (xn + 1) >> dp
        assert mp * 2 ** (dp + g) == 3 ** d * m + 2 ** g - 1
        c = 2 ** g - 1
        if c * xn != 3 ** d * m - 1 - xn:
            fb_bad += 1
        M = max(m, mp)
        if 3 ** d > 2 ** (d + g) * M:
            tested += 1
            if not dp > d:
                fails += 1
                print("FAIL implication:", d, m, g, dp, mp)
            else:
                nonvac += 1
print("implication instances:", tested, " failures:", fails, " f-bracket identity failures:", fb_bad)
# also: does the antecedent ever hold with d' == d+1 exactly (tightness of 'd' > d')?
tight = sum(1 for d in range(1, 121) for m in range(1, 200, 2)
            if (lambda y: (lambda g: (lambda xn: 3**d > 2**(d+g)*max(m, ((xn+1) >> v2(xn+1))) and v2(xn+1) == d+1)(y >> g))(v2(y)))(3**d*m-1))
print("instances with d' == d+1 under the antecedent:", tight)
