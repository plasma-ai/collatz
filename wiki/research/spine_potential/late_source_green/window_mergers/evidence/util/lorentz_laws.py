"""Finite original-source calendar laws: critical Lorentz concentration.

The source cutoff is explicit and no estimate for missing arrivals is made.
States use guarded exact int64 arithmetic; masses and norms are diagnostic
floats. States 1 and 2 cannot return to any queried band, so discarding their
later contributions does not change these laws on H >= 6.
"""

import json
import sys
import numpy as np
from window_core import advance
from math import comb


def weak_fourth(h):
    tail = best = 0
    for k in range(h, -1, -1):
        tail += comb(h, k)
        best = max(best, 3**k * tail)
    return best / 4**h


def run(K, HM):
    ts = [0, 8, 12, 16, 20, 24, 32, 48, 64, 96, 160, 256]
    laws = {h: np.zeros((len(ts), 1 << h)) for h in range(6, HM + 1)}
    x = np.arange(1, 1 << (K + 1), dtype=np.int64)
    u = x + 1
    a = np.ones(len(x))
    while True:
        d = u % 3 == 0
        if not d.any():
            break
        a[d] *= 2
        u[d] //= 3
    w = a / (x.astype(float) + 1) ** 1.25
    time = np.zeros_like(x)
    for gen in range(300):
        keep = (x > 2) & (time <= max(ts))
        x, w, time = x[keep], w[keep], time[keep]
        if not len(x):
            break
        y, H, r = advance(x)
        for h in laws:
            sel = H == h
            if not sel.any():
                continue
            for ti, T in enumerate(ts):
                st = sel & (time <= T)
                if st.any():
                    laws[h][ti] += np.bincount(
                        x[st] - (1 << h), weights=w[st], minlength=1 << h
                    )
        w *= r
        time += H
        x = y
    else:
        raise RuntimeError('generation guard')
    for h in laws:
        rank_weights = np.arange(1, (1 << h) + 1, dtype=float) ** -0.25
        F = weak_fourth(h) ** 0.25
        for ti, T in enumerate(ts):
            aa = laws[h][ti]
            mass = float(aa.sum())
            if not mass:
                continue
            lorentz = 2.0 ** (h / 4) * float(np.dot(np.sort(aa)[::-1], rank_weights))
            print(
                json.dumps(
                    dict(
                        source_max=(1 << (K + 1)) - 1,
                        H=h,
                        L=T,
                        mass=mass,
                        lorentz=lorentz,
                        ratio=lorentz / mass,
                        weak_norm=F,
                        drift_bound=F * lorentz / mass,
                    )
                ),
                flush=True,
            )


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]))
