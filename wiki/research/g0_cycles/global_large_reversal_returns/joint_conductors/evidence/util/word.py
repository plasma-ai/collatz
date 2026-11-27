"""Exact first tests of the product-denominator proposal; author-recorded."""

from fractions import Fraction
from math import gcd
from itertools import combinations
from pathlib import Path
import json
import random
import sys
import time


def pair(f, reversals):
    rho = signed = E = 0
    for i, e in enumerate(f):
        rho = 3 * rho + (1 << E)
        signed = 3 * signed - (1 << E)
        if i in reversals:
            signed = -signed
        E += e
    p = 3 ** len(f)
    D, M = ((1 << E) - p, (1 << E) + p)
    if not (len(reversals) % 2 == 1 and D > 0):
        raise AssertionError("Failed obligation: len(reversals) % 2 == 1 and D > 0")
    q, d = (D // gcd(D, rho), M // gcd(M, signed))
    return (q, d, D, M, rho, signed)


def near():
    t, a = (190537, 301994)
    p = 3**t
    D = (1 << a) - p
    if not 0 < D << 20 < p:
        raise AssertionError("Failed obligation: 0 < (D << 20) < p")
    rng = random.Random(136)
    for L in (3, 8, 32):
        f = [1] * t
        R = {0, t // 3, 2 * t // 3}
        for i in R:
            f[i] = L
        n2 = a - sum(f)
        eligible = [i for i in range(t) if i not in R]
        rng.shuffle(eligible)
        for i in eligible[:n2]:
            f[i] = 2
        if not sum(f) == a:
            raise AssertionError("Failed obligation: sum(f) == a")
        start = time.monotonic()
        q, d, D, M, rho, rr = pair(f, R)
        threshold = 1 << 2 * L - 2
        if not q * d >= threshold:
            raise AssertionError("Failed obligation: q * d >= threshold")
        real_small = []
        crho, crr = (rho, rr)
        for i, e in enumerate(f):
            crho = 3 * crho + D >> e
            crr = 3 * crr - M >> e
            if i in R:
                crr = -crr
                real_small.append(crho * abs(crr) * threshold <= D * M)
        if any(real_small):
            raise AssertionError("Near-cycle real-floor counterexample failed")
        if not (crho == rho and crr == rr):
            raise AssertionError("Failed obligation: crho == rho and crr == rr")
        print(
            json.dumps(
                dict(
                    kind="near",
                    t=t,
                    a=a,
                    L=L,
                    q_bits=q.bit_length(),
                    d_bits=d.bit_length(),
                    gcd_D_bits=(D // q).bit_length(),
                    gcd_M_bits=(M // d).bit_length(),
                    real_sufficient_at_outputs=real_small,
                    seconds=round(time.monotonic() - start, 2),
                )
            ),
            flush=True,
        )


def scalar_cycles(qmax, starts):
    best = None
    checked = cycles_count = 0
    rng = random.Random(912)
    for forcing in range(1, qmax + 1, 2):
        if forcing % 3 == 0:
            continue
        done = set()
        cycles = []
        for x in range(1, starts, 2):
            if x in done:
                continue
            path = []
            local = {}
            while (
                x not in done
                and x not in local
                and (x < 10**18)
                and (len(path) < 10000)
            ):
                local[x] = len(path)
                path.append(x)
                y = 3 * x + forcing
                x = y >> (y & -y).bit_length() - 1
            if x in local:
                cyc = path[local[x] :]
                if gcd(min(cyc), forcing) == 1:
                    f = []
                    for x in cyc:
                        y = 3 * x + forcing
                        f.append((y & -y).bit_length() - 1)
                    j = f.index(max(f))
                    cycles.append(f[j:] + f[:j])
            done.update(path)
        for f in cycles:
            cycles_count += 1
            t, a = (len(f), sum(f))
            M = (1 << a) + 3**t
            D = (1 << a) - 3**t
            for L in range(2, max(f) + 1):
                bound = 1 << 2 * L - 2
                if bound <= forcing:
                    continue
                eligible = [i for i, e in enumerate(f) if e >= L]
                subsets = []
                for k in range(1, min(len(eligible), 7) + 1, 2):
                    if len(eligible) <= 14:
                        subsets.extend(combinations(eligible, k))
                    else:
                        subsets.extend(
                            (tuple(sorted(rng.sample(eligible, k))) for _ in range(100))
                        )
                for rev in subsets:
                    R = set(rev)
                    q, d, _, _, rho, rr = pair(f, R)
                    if not q == forcing:
                        raise AssertionError("Failed obligation: q == forcing")
                    lmin = min((f[i] for i in R))
                    threshold = 1 << 2 * lmin - 2
                    checked += 1
                    ratio = Fraction(q * d, threshold)
                    if best is None or ratio < best:
                        best = ratio
                        print(
                            json.dumps(
                                dict(
                                    kind="record",
                                    q=q,
                                    d=d,
                                    L=lmin,
                                    f=f,
                                    R=rev,
                                    ratio=str(ratio),
                                )
                            ),
                            flush=True,
                        )
                    if q * d < threshold:
                        print("COUNTEREXAMPLE", flush=True)
                        return
        if forcing % 101 == 0:
            print(
                json.dumps(
                    dict(
                        kind="progress",
                        forcing=forcing,
                        cycles=cycles_count,
                        checked=checked,
                        best=str(best),
                    )
                ),
                flush=True,
            )
    print(
        json.dumps(
            dict(
                kind="complete",
                qmax=qmax,
                starts=starts,
                cycles=cycles_count,
                checked=checked,
                best=str(best),
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    if sys.argv[1] == "near":
        near()
    elif sys.argv[1] == "cycles":
        scalar_cycles(int(sys.argv[2]), int(sys.argv[3]))
