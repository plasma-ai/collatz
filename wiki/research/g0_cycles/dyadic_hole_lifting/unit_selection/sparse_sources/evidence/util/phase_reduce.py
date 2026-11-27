"""Resolve phase union candidates using the full-pair theorem, then exact rows."""

from shared_exact import need, OUTPUT, UTIL
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import pickle
import sys
import time

from phase_general import value_interval
from phase_union import M2, M3, HERE
from source import strip
from shared_exact import flog


def run(path):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    scan = json.loads((HERE / "phase_general.json").read_text())
    pair = json.loads(path.with_name(path.stem + "_pairs.json").read_text())
    need(
        pair["pairs_covered"] == len(hs) * (len(hs) - 1) // 2
        and not pair["strict_pairs"],
        "phase_reduce: pair['pairs_covered'] == len(hs) * (len(hs) - 1) // 2 and (not pair['strict_pairs'])",
    )
    # main.py supplies this freshly computed all-pair premise in the same invocation.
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
    remaining = []
    counts = Counter()
    for item in scan["anchors"]:
        i = item["anchor"]
        cache = {}

        def metadata(k, m):
            if (k, m) in cache:
                return cache[k, m]
            t = max(0, -m - 1)
            e = m + 1 + t
            c2 = (d2 - residues[i][0]) % M2
            s2 = (d2 + residues[i][0]) % M2
            c3 = (d3 - residues[i][1]) % M3
            s3 = (d3 + residues[i][1]) % M3
            r2 = (
                (residues[k][0] << (t + 1) if t + 1 < 192 else 0)
                + (c2 << t if t < 192 else 0)
                - (s2 << e if e < 192 else 0)
            ) % M2
            r3 = (powers[t + 1] * residues[k][1] + powers[t] * c3 - powers[e] * s3) % M3
            need(r2 and r3, "phase_reduce: r2 and r3")
            v2 = (r2 & -r2).bit_length() - 1
            v3 = 0
            while r3 % 3 == 0:
                r3 //= 3
                v3 += 1
            L, U, _ = value_interval(ys[i], ys[k], hs[i], hs[k], m)
            need(L > 0 or U < 0, "phase_reduce: L > 0 or U < 0")
            cache[k, m] = (v2, v3, L > 0)
            return cache[k, m]

        for k, m, ell, n in item["gap_candidates"]:
            counts["candidates"] += 1
            if k == ell:
                need(m != n, "phase_reduce: m != n")
                counts["same_label_disjoint_phases"] += 1
                continue
            if m == n and metadata(k, m) == metadata(ell, n):
                counts["ruled_out_by_full_pair_bound"] += 1
                continue
            remaining.append((i, k, m, ell, n))
    needed = {k for i, k, m, ell, n in remaining for k in (i, (i + 1) % len(w), k, ell)}
    saved = {}
    value = low[0]
    for i, a in enumerate(w):
        if i in needed:
            saved[i] = value
        value = (3 * value + d) >> a
    need(value == low[0], "phase_reduce: value == low[0]")
    records = []
    certificates = []
    for i, k, m, ell, n in remaining:
        j = (i + 1) % len(w)
        ni, nj = saved[i], saved[j]
        values = []
        intervals = []
        for kk, mm in ((k, m), (ell, n)):
            nk = saved[kk]
            t = max(0, -mm - 1)
            V = ((2 * nk + d - ni) << t) - ((ni + d) << (mm + 1 + t))
            need(V, "phase_reduce: V")
            values.append(strip(V))
            m0 = flog(nk, ni)
            event = F(nk, 1 << m0) if m0 >= 0 else F(nk << -m0)
            if mm == m0:
                intervals.append((F(ni), min(F(nj), event)))
            else:
                need(mm == m0 - 1, "phase_reduce: mm == m0 - 1")
                intervals.append((event, F(nj)))
        lo = max(v[0] for v in intervals)
        hi = min(v[1] for v in intervals)
        delta = abs(values[0] - values[1])
        outcome = (
            "equal_norms"
            if not delta
            else "nonstrict_gap"
            if delta >= 2 * d
            else "disjoint_phases"
            if lo >= hi
            else "strict_gap"
        )
        counts[outcome] += 1
        record = dict(
            anchor=i,
            thirds=[k, ell],
            exponents=[m, n],
            outcome=outcome,
            compatible=lo < hi,
            gap_upper_millionths=(delta * 10**6 + d - 1) // d,
        )
        records.append(record)
        if outcome != "strict_gap":
            continue
        boundary = (lo + hi) / 2
        ids0 = [i, j, k, ell]
        fs = {
            a: flog(saved[a] * boundary.denominator, boundary.numerator) for a in ids0
        }
        top = max(fs.values())
        ls = {a: 1 << (top - fs[a]) for a in ids0}
        vectors = []
        vals = []
        for kk in (k, ell):
            ids = sorted((i, j, kk), key=lambda a: ls[a] * saved[a])
            a, b, c = [ls[s] for s in ids]
            cs = [b - c, c - a, a - b]
            g = gcd(*cs)
            vec = {s: c // g for s, c in zip(ids, cs)}
            v = sum(c * ls[s] * saved[s] for s, c in vec.items())
            vectors.append(vec)
            vals.append(v)
        ua, ub = [abs(v) // strip(v) for v in vals]
        ca, cb = (ub if vals[0] > 0 else -ub), (-ua if vals[1] > 0 else ua)
        vec = {s: ca * vectors[0].get(s, 0) + cb * vectors[1].get(s, 0) for s in ids0}
        g = gcd(*vec.values())
        vec = {s: c // g for s, c in vec.items() if c}
        value = sum(c * ls[s] * saved[s] for s, c in vec.items())
        need(
            sum(vec.values()) == sum(c * ls[s] for s, c in vec.items()) == 0,
            "phase_reduce: sum(vec.values()) == sum((c * ls[s] for s, c in vec.items())) == 0",
        )
        need(0 < strip(value) < d, "phase_reduce: 0 < strip(value) < d")
        certificate = dict(
            **record,
            weights=ls,
            vector=vec,
            triangles=vectors,
            unit_multipliers=[ca, cb],
            primitive_divisor=g,
            norm_upper_millionths=(strip(value) * 10**6 + d - 1) // d,
        )
        certificates.append(certificate)
    out = dict(
        source=info,
        counts=dict(counts),
        remaining_replays=records,
        certificates=certificates,
        seconds=time.monotonic() - start,
    )
    (HERE / "phase_reduction.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        json.dumps(
            dict(counts=counts, certificates=certificates, seconds=out["seconds"])
        )
    )
