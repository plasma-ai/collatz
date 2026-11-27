"""Exact core graph; floating original-price incoming law diagnostics.

All native positive core cycles are retained. The sampled {1,2} cycle is
reported separately; the diagnostic stops tracking it only after paying its
closed-form future. Use a memory ceiling for array diagnostics.
"""

import json
import sys
from fractions import Fraction
import numpy as np

S = 0.25
C0, C1 = 0.5**S, 1.5**S


def window(x):
    h = max(1, x.bit_length() - 1)
    z, o = x, 0
    for _ in range(h):
        if z & 1:
            o += 1
            z = (3 * z + 1) // 2
        else:
            z //= 2
    return z, h, o


def core(H):
    n = 1 << H
    # State maps and all multipliers are exact. No guessed trajectory cap.
    data = {y: window(y) for y in range(3, n)}
    exits = {1: (Fraction(0), 1, 0), 2: (Fraction(0), 2, 0)}
    paths = {}
    cycles = []
    for y in data:
        if y in exits:
            continue
        path, seen, z = [], {}, y
        while z in data and z not in exits and z not in seen:
            seen[z] = len(path)
            path.append(z)
            z = data[z][0]
        if z in seen:
            cyc = path[seen[z] :]
            lam = Fraction(1)
            for a in cyc:
                _, h, o = data[a]
                lam *= Fraction(3**o, 2**h)
            if lam >= 1:
                raise RuntimeError(('noncontracting positive cycle', cyc, lam))
            cycles.append((cyc, str(lam)))
            for a in cyc:
                exits[a] = (Fraction(0), a, 0)
            path = path[: seen[z]]
        elif z not in exits:
            exits[z] = (Fraction(1), z, 0)
        for a in reversed(path):
            b, h, o = data[a]
            q, e, t = exits[b]
            exits[a] = (Fraction(3**o, 2**h) * q, e, t + h)
    X = np.zeros(n)
    for y in range(3, n):
        X[y] = float(exits[y][0]) ** S
    y = int(X.argmax())
    q, e, t = exits[y]
    p = []
    z = y
    while 3 <= z < n:
        p.append(z)
        z = data[z][0]
    print(
        json.dumps(
            dict(
                test='exact_core',
                H=H,
                maximum_source=y,
                maximum_X4=str(q),
                maximum_X=float(q) ** S,
                exit=e,
                ordinary_time=t,
                generation_path=p,
                expanding_count=int((X > 1).sum()),
                other_core_cycles=cycles,
            )
        ),
        flush=True,
    )
    return X


def advance(x):
    H = np.floor(np.log2(x.astype(float))).astype(np.int64)
    H[(np.int64(1) << H) > x] -= 1
    steps = np.maximum(H, 1)
    y, o = x.copy(), np.zeros_like(x)
    for k in range(int(steps.max())):
        active = steps > k
        odd = active & ((y & 1) != 0)
        even = active & ~odd
        if odd.any() and y[odd].max() > (np.iinfo(np.int64).max - 1) // 3:
            raise RuntimeError('integer overflow guard')
        y[odd] = (3 * y[odd] + 1) // 2
        y[even] //= 2
        o += odd
    r = np.exp((o * np.log(3.0) - steps * np.log(2.0)) * S)
    return y, H, r


def run(K, Hs=(12, 14, 16)):
    Xs = {h: core(h) for h in Hs}
    n = 1 << (K + 1)
    x = np.arange(1, n, dtype=np.int64)
    u, a = x + 1, np.ones(len(x))
    while True:
        mask = u % 3 == 0
        if not mask.any():
            break
        a[mask] *= 2
        u[mask] //= 3
    w = a / (x.astype(float) + 1) ** 1.25
    inital = float(w.sum())
    totalA, totalB = {}, {}
    loads = {h: 0.0 for h in Hs}
    entrymass = {h: 0.0 for h in Hs}
    born = {
        h: float(np.dot(w[2 : (1 << h) - 1], np.maximum(Xs[h][3:] - 1, 0))) for h in Hs
    }
    cycle_cost = 0.0
    F1 = (1 + C1) / (1 - (3 / 4) ** S)
    F2 = 1 + C0 * F1
    for g in range(200):
        cyc = x <= 2
        cycle_cost += float(np.dot(w[cyc], np.where(x[cyc] == 1, F1, F2)))
        x, w = x[~cyc], w[~cyc]
        if not len(x):
            break
        y, H, r = advance(x)
        out = w * r
        for h in np.unique(H):
            sel = H == h
            totalA[int(h)] = totalA.get(int(h), 0) + float(w[sel].sum())
            totalB[int(h)] = totalB.get(int(h), 0) + float(out[sel].sum())
        for h in Hs:
            nn = 1 << h
            sel = (x >= nn) & (y >= 3) & (y < nn)
            entrymass[h] += float(out[sel].sum())
            loads[h] += float(np.dot(out[sel], np.maximum(Xs[h][y[sel]] - 1, 0)))
        ux, inv = np.unique(y, return_inverse=True)
        w = np.bincount(inv, weights=out)
        x = ux
    else:
        raise RuntimeError('generation guard exhausted; no tail omitted silently')
    for h in Hs:
        Al = sum(a for hh, a in totalA.items() if hh >= h)
        rho = max(totalB[hh] / a for hh, a in totalA.items() if hh >= h)
        print(
            json.dumps(
                dict(
                    test='finite_source_core_entry',
                    source_max=n - 1,
                    H=h,
                    large_mass=Al,
                    max_large_rho=rho,
                    core_entry=entrymass[h],
                    excess=loads[h],
                    excess_per_large=loads[h] / Al,
                    slack=1 - rho,
                    born_core_excess=born[h],
                    generations=g,
                    paid_cycle_future=cycle_cost,
                    original_source_mass=inital,
                )
            ),
            flush=True,
        )


if __name__ == '__main__':
    run(int(sys.argv[1]))
