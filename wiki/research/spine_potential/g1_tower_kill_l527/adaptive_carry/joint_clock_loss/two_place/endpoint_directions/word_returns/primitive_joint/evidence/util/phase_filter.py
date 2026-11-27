"""Necessary phase filter; actual membership is checked separately."""
from local_checks import require, OUT
import math
A = math.log2(3)
P3 = [3 ** i for i in range(1001)]

def phase(zin, D, K, C):
    G = K - 2
    ell = int(math.log(C, 3))
    while P3[ell + 1] <= C:
        ell += 1
    while P3[ell] > C:
        ell -= 1
    hi = min(K - 1 - ell, K + zin - D - 2)
    lo = max(2, zin - D + 2)
    if hi < lo or (D >= zin and C < P3[D - zin]):
        return None
    hi = min(hi, math.floor(K + (A - 1) * (D - zin) - math.log2(C)) + 1)
    for zout in range(hi, lo - 1, -1):
        even = K + zin - D - zout
        w = zout - 2
        o = G - even
        if o < 0 or even < 2:
            continue
        toll = P3[w] * C
        if toll < 1 << G - 1 or toll > P3[G - 1] or toll < P3[o]:
            continue
        if toll * 2 ** o >= (1 << G) * P3[o]:
            continue
        require(D == zin + o - w and zout == w + 2, 'phase_filter.py:28')
        return (zout, G, o, w)
    return None
