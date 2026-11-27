"""Complete pencils at arbitrary literal anchors, with outward intervals.

Every unresolved prime or real cancellation is retained for full integer
replay. Close norms in the phase union still require compatible phases.
"""

from shared_exact import need, OUTPUT, UTIL
from pathlib import Path
import argparse
import json
import pickle
import random
import time

from phase_union import normal_interval, separated, M2, M3, HERE


def shifted(bounds, e):
    L, U = bounds
    if e >= 0:
        return L << e, U << e
    if e < -256:
        return 0, 1
    r = -e
    return L >> r, (U + (1 << r) - 1) >> r


def power(e):
    return (1 << e, 1 << e) if e >= 0 else (0, 1)


def value_interval(yi, yk, hi, hk, m):
    z = max(hk + 1, hi, hi + m + 1, 0, m + 1)
    a, b = shifted(yk, hk + 1 - z)
    c, d = shifted(yi, hi - z)
    e, f = shifted(yi, hi + m + 1 - z)
    g, h = power(128 - z)
    ii, j = power(128 + m + 1 - z)
    return a - d - f + g - j, b - c - e + h - ii, z


def run(path, anchors):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    w = json.loads(
        path.with_name(path.stem.removesuffix("_source") + ".json").read_text()
    )
    nbits, mlo, mhi = mantissa
    db = d.bit_length()
    dm = d >> (db - 128)
    ys = []
    for k in range(len(w)):
        mant = (mhi[k] << 64) + mlo[k]
        e = nbits[k] - db - hs[k]
        ys.append(
            (
                (mant << (128 + e)) // (dm + 1),
                (((mant + 1) << (128 + e)) + dm - 1) // dm,
            )
        )
    powers = [1]
    for _ in range(max(hs) + 2):
        powers.append(2 * powers[-1] % M3)
    d2, d3 = d % M2, d % M3
    results = []
    for i in anchors:
        need(w[i] == 1, "phase_general: w[i] == 1")
        j = (i + 1) % len(w)
        yi = ys[i]
        yj = shifted(ys[j], hs[j] - hs[i])
        c2 = (d2 - residues[i][0]) % M2
        s2 = (d2 + residues[i][0]) % M2
        c3 = (d3 - residues[i][1]) % M3
        s3 = (d3 + residues[i][1]) % M3
        entries = []
        unresolved = []
        strict = []
        for k in range(len(w)):
            if k in (i, j):
                continue
            yk = ys[k]
            if yk[0] >= yi[1]:
                off = 0
            elif yk[1] <= yi[0]:
                off = -1
            else:
                unresolved.append([k, "initial_phase"])
                continue
            bl, bu = shifted(yk, -off)
            if bu <= yj[0]:
                offs = (off, off - 1)
            elif bl >= yj[1]:
                offs = (off,)
            else:
                unresolved.append([k, "switch_phase"])
                continue
            for off in offs:
                m = hs[k] - hs[i] + off
                t = max(0, -m - 1)
                e = m + 1 + t
                r2 = (
                    (residues[k][0] << (t + 1) if t + 1 < 192 else 0)
                    + (c2 << t if t < 192 else 0)
                    - (s2 << e if e < 192 else 0)
                ) % M2
                if not r2:
                    unresolved.append([k, m, "valuation2"])
                    continue
                v2 = (r2 & -r2).bit_length() - 1
                r3 = (
                    powers[t + 1] * residues[k][1] + powers[t] * c3 - powers[e] * s3
                ) % M3
                if not r3:
                    unresolved.append([k, m, "valuation3"])
                    continue
                p3 = 1
                while r3 % 3 == 0:
                    r3 //= 3
                    p3 *= 3
                L, U, z = value_interval(yi, yk, hs[i], hs[k], m)
                if U < 0:
                    L, U = -U, -L
                if L <= 0:
                    unresolved.append([k, m, "real_zero"])
                    continue
                entry = normal_interval(L, U, z + t - 128 - v2, p3) + (k, m)
                entries.append(entry)
                if entry[0] < 0 and entry[1] < (1 << -entry[0]):
                    strict.append([k, m])
        entries.sort(key=lambda e: e[:2])
        active = []
        candidates = []
        for e in entries:
            active = [a for a in active if not separated(a, e)]
            candidates.extend([a[3], a[4], e[3], e[4]] for a in active)
            active.append(e)
        result = dict(
            anchor=i,
            height=hs[i],
            entries=len(entries),
            unresolved=unresolved,
            possible_strict=strict,
            gap_candidates=candidates,
            seconds=time.monotonic() - start,
        )
        results.append(result)
        print(
            json.dumps(
                {k: (len(v) if isinstance(v, list) else v) for k, v in result.items()}
            ),
            flush=True,
        )
        out = dict(source=info, anchors=results, seconds=time.monotonic() - start)
        (HERE / "phase_general.json").write_text(json.dumps(out, indent=2) + "\n")
    return results
