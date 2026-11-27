"""Full third-label phase pencil using at most two values per label.

This initial sieve uses a union over phases. If any two uncertain intervals
overlap, it retains both labels for exact norm/phase replay. Empty candidate
lists prove absence, not an independence or random-spacing assertion.
"""

from shared_exact import need, OUTPUT, UTIL
from pathlib import Path
from math import gcd
import argparse
import json
import pickle
import time

from source import strip
from shared_exact import flog

HERE = OUTPUT
M2 = 1 << 192
M3 = 3**96


def normal_interval(L, U, shift, div=1):
    """Outward positive bounds (L,U)*2^shift/div in compact dyadic form."""
    need(0 < L <= U, "phase_union: 0 < L <= U")
    e = flog(L, div)
    s = 96 - e
    if s >= 0:
        lo = (L << s) // div
        hi = ((U << s) + div - 1) // div
    else:
        dd = div << -s
        lo = L // dd
        hi = (U + dd - 1) // dd
    return shift + e - 96, lo, hi


def separated(a, b):
    """All b values exceed all a values by at least two."""
    sa, _, ha = a[:3]
    sb, lb, _ = b[:3]
    diff = sb - sa
    need(diff >= 0, "phase_union: diff >= 0")
    if diff > 256:
        # Every mantissa is between 2^96 and 2^97, up to outward error.
        return sb >= 0 and ha < (1 << 200)
    gap = (lb << diff) - ha
    return gap >= ((2 << -sa) if sa < 0 else (2 if sa == 0 else 1))


def run(path, limit, start_anchor):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    w = json.loads(
        path.with_name(path.stem.removesuffix("_source") + ".json").read_text()
    )
    anchors = [
        i
        for i in low
        if hs[i] < 60
        and w[i] == 1
        and (i + 1) % len(w) in low
        and hs[(i + 1) % len(w)] < 60
    ]
    anchors = (
        anchors[start_anchor : start_anchor + limit]
        if limit
        else anchors[start_anchor:]
    )
    high = [i for i, h in enumerate(hs) if h >= 400]
    db = d.bit_length()
    dm = d >> (db - 128)
    nbits, mlo, mhi = mantissa
    ys = {}
    for k in high:
        m = (mhi[k] << 64) + mlo[k]
        e = nbits[k] - db - hs[k]
        ys[k] = ((m << (128 + e)) // (dm + 1), (((m + 1) << (128 + e)) + dm - 1) // dm)
    powers = [1]
    for _ in range(max(hs) + 2):
        powers.append(2 * powers[-1] % M3)
    result = []
    for i in anchors:
        j = (i + 1) % len(w)
        ni, nj = low[i], low[j]
        hi = hs[i]
        yi_lo = (ni << (128 - hi)) // d
        yi_hi = yi_lo + 1
        yj_lo = (nj << (128 - hi)) // d
        yj_hi = yj_lo + 1
        center = {offset: ((ni + d) << (129 + offset - hi)) // d for offset in (-1, 0)}
        # m0-h_k is -h_i or -h_i-1; a phase change decrements it once.
        center[-2] = ((ni + d) << (127 - hi)) // d
        c2 = (d - ni) % M2
        c3 = (d - ni) % M3
        s3 = (d + ni) % M3
        entries = []
        zeros = []
        unresolved = []
        strict = []
        exact_low = {}
        for k, nk in low.items():
            if k in (i, j):
                continue
            m0 = flog(nk, ni)
            switch = (nk <= nj << m0) if m0 >= 0 else (nk << -m0 <= nj)
            for m in [m0, m0 - 1] if switch else [m0]:
                v = ((2 * nk + d - ni) << max(0, -m - 1)) - ((ni + d) << max(0, m + 1))
                if not v:
                    zeros.append([k, m])
                    continue
                num = strip(v)
                exact_low[k, m] = num
                if num < d:
                    strict.append([k, m])
                entry = normal_interval(num, num, 0, d) + (k, m)
                entries.append(entry)
        for k in high:
            yl, yu = ys[k]
            if yl >= yi_hi:
                offset = 0
            elif yu <= yi_lo:
                offset = -1
            else:
                unresolved.append([k, "initial_phase"])
                continue
            # Boundary b=x_k/2^m0, normalized by 2^h_i.
            bl, bu = yl << -offset, yu << -offset
            if bu <= yj_lo:
                phases = (offset, offset - 1)
            elif bl >= yj_hi:
                phases = (offset,)
            else:
                unresolved.append([k, "switch_phase"])
                continue
            r2 = (2 * residues[k][0] + c2) % M2
            if not r2:
                unresolved.append([k, "valuation2"])
                continue
            v2 = (r2 & -r2).bit_length() - 1
            for off in phases:
                m = hs[k] - hi + off
                r3 = (2 * residues[k][1] + c3 - s3 * powers[m + 1]) % M3
                if not r3:
                    unresolved.append([k, m, "valuation3"])
                    continue
                power3 = 1
                while r3 % 3 == 0:
                    r3 //= 3
                    power3 *= 3
                cc = center[off]
                L, U = 2 * yl - cc - 2, 2 * yu - cc
                if U < 0:
                    L, U = -U, -L
                if L <= 0:
                    unresolved.append([k, m, "real_zero"])
                    continue
                entry = normal_interval(L, U, hs[k] - 128 - v2, power3) + (k, m)
                entries.append(entry)
                if entry[0] < 0 and entry[1] < (1 << -entry[0]):
                    unresolved.append([k, m, "norm_maybe_strict"])
        entries.sort(key=lambda e: e[:2])
        candidates = []
        # A long interval can overlap more than its next neighbour. Keep its
        # maximum upper endpoint active until every subsequent lower bound
        # is at least two beyond it. Usually this list contains one entry.
        active = []
        duplicate_low = low_pairs = 0
        for e in entries:
            active = [a for a in active if not separated(a, e)]
            for a in active:
                ka, kb = (a[3], a[4]), (e[3], e[4])
                if ka in exact_low and kb in exact_low:
                    delta = abs(exact_low[ka] - exact_low[kb])
                    if not delta:
                        duplicate_low += 1
                        continue
                    if delta >= 2 * d:
                        continue
                    low_pairs += 1
                candidates.append([a[3], a[4], e[3], e[4]])
            active.append(e)
        summary = dict(
            anchor=i,
            entries=len(entries),
            zero_entries=zeros,
            unresolved=unresolved,
            strict_entries=strict,
            gap_candidates=candidates,
            low_gap_candidates=low_pairs,
            equal_low_norm_pairs=duplicate_low,
            seconds=time.monotonic() - start,
        )
        result.append(summary)
        print(
            json.dumps(
                dict(
                    anchor=i,
                    entries=len(entries),
                    zeros=len(zeros),
                    unresolved=len(unresolved),
                    strict=len(strict),
                    gap_candidates=len(candidates),
                    low_gap_candidates=low_pairs,
                    seconds=time.monotonic() - start,
                )
            ),
            flush=True,
        )
        out = dict(
            source=info,
            scope="All labels and all phases at the listed low anchors",
            anchors=result,
            seconds=time.monotonic() - start,
        )
        (HERE / f"phase_union_{start_anchor}_{limit}.json").write_text(
            json.dumps(out, indent=2) + "\n"
        )
    return result
