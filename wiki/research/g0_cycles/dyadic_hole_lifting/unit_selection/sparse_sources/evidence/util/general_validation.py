"""Literal integer replay for arbitrary-anchor phase intervals and controls."""

from shared_exact import need, OUTPUT, UTIL
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import pickle
import random
import sys
import time

from phase_general import value_interval, shifted
from phase_union import normal_interval, M2, M3, HERE
from source import strip
from shared_exact import flog, CONTROLS, control_word, norm


def run(path):
    start = time.monotonic()
    with path.open("rb") as fp:
        d, low, hs, residues, mantissa, info = pickle.load(fp)
    w = json.loads(
        path.with_name(path.stem.removesuffix("_source") + ".json").read_text()
    )
    rng = random.Random(21702171)
    anchors = rng.sample([i for i, a in enumerate(w) if a == 1], 12)
    thirds = rng.sample(range(len(w)), 60)
    needed = set(thirds + anchors + [(i + 1) % len(w) for i in anchors])
    saved = {}
    n = low[0]
    for i, a in enumerate(w):
        if i in needed:
            saved[i] = n
        n = (3 * n + d) >> a
    need(n == low[0], "general_validation: n == low[0]")
    db = d.bit_length()
    dm = d >> (db - 128)
    nbits, mlo, mhi = mantissa
    ys = {}
    for k in needed:
        mm = (mhi[k] << 64) + mlo[k]
        e = nbits[k] - db - hs[k]
        ys[k] = (
            (mm << (128 + e)) // (dm + 1),
            (((mm + 1) << (128 + e)) + dm - 1) // dm,
        )
    cases = 0
    for i in anchors:
        j = (i + 1) % len(w)
        ni, nj = saved[i], saved[j]
        for k in thirds:
            if k in (i, j):
                continue
            nk = saved[k]
            m0 = flog(nk, ni)
            switch = (nk < nj << m0) if m0 >= 0 else (nk << -m0 < nj)
            for m in [m0, m0 - 1] if switch else [m0]:
                t = max(0, -m - 1)
                e = m + 1 + t
                W = ((2 * nk + d - ni) << t) - ((ni + d) << e)
                L, U, z = value_interval(ys[i], ys[k], hs[i], hs[k], m)
                if U < 0:
                    L, U = -U, -L
                need(L > 0 and W, "general_validation: L > 0 and W")
                r2 = (
                    pow(2, t + 1, M2) * residues[k][0]
                    + pow(2, t, M2) * (d - ni)
                    - pow(2, e, M2) * (d + ni)
                ) % M2
                r3 = (
                    pow(2, t + 1, M3) * residues[k][1]
                    + pow(2, t, M3) * (d - ni)
                    - pow(2, e, M3) * (d + ni)
                ) % M3
                need(r2 and r3, "general_validation: r2 and r3")
                v2 = (r2 & -r2).bit_length() - 1
                p3 = 1
                while r3 % 3 == 0:
                    r3 //= 3
                    p3 *= 3
                num = strip(W)
                need(
                    num == abs(W) // ((1 << v2) * p3),
                    "general_validation: num == abs(W) // ((1 << v2) * p3)",
                )
                ss, lo, hi = normal_interval(L, U, z + t - 128 - v2, p3)
                if ss >= 0:
                    need(
                        (lo * d) << ss <= num <= (hi * d) << ss,
                        "general_validation: lo * d << ss <= num <= hi * d << ss",
                    )
                else:
                    need(
                        lo * d <= num << -ss <= hi * d,
                        "general_validation: lo * d <= num << -ss <= hi * d",
                    )
                ls = {i: 1 << (max(m, 0) + 1), j: 1 << max(m, 0), k: 1 << max(-m, 0)}
                ns = {i: ni, j: nj, k: nk}
                ids = sorted(ls, key=lambda s: ls[s] * ns[s])
                a, b, c = [ls[s] for s in ids]
                cs = [b - c, c - a, a - b]
                g = gcd(*cs)
                value = sum((c // g) * ls[s] * ns[s] for c, s in zip(cs, ids))
                need(strip(value) == num, "general_validation: strip(value) == num")
                cases += 1
    controls = []
    for q, c, xs0 in CONTROLS:
        xs = list(map(F, xs0))
        ww = control_word(q, c, xs0)
        count = zeros = 0
        for i, a in enumerate(ww):
            if a != 1:
                continue
            j = (i + 1) % len(xs)
            left = max(2 * xs[i], xs[j]) / 2
            right = min(2 * xs[i], xs[j])
            if left >= right:
                continue
            events = {left, right}
            for k, x in enumerate(xs):
                if k in (i, j):
                    continue
                for s in range(-10, 11):
                    b = x * F(2) ** s
                    if left < b < right:
                        events.add(b)
            events = sorted(events)
            for lo, hi in zip(events, events[1:]):
                boundary = (lo + hi) / 2
                norms = set()
                for k, x in enumerate(xs):
                    if k in (i, j):
                        continue
                    m = flog(
                        x.numerator * boundary.denominator,
                        x.denominator * boundary.numerator,
                    )
                    r = F(2) ** -m
                    val = (
                        (2 - q) * xs[i]
                        - c
                        + r * (xs[k] + F(q - 4, 2) * xs[i] + F(c, 2))
                    )
                    raw = (1 - r) * 2 * xs[i] + (r - 2) * xs[j] + r * xs[k]
                    need(raw == val, "general_validation: raw == val")
                    if val:
                        need(norm(val) >= 1, "general_validation: norm(val) >= 1")
                        norms.add(norm(val))
                    else:
                        zeros += 1
                    count += 1
                norms = sorted(norms)
                need(
                    all(b - a >= 2 for a, b in zip(norms, norms[1:])),
                    "general_validation: all((b - a >= 2 for a, b in zip(norms, norms[1:])))",
                )
        controls.append(dict(q=q, c=c, start=xs0[0], presentations=count, zeros=zeros))
    out = dict(
        source=info,
        arbitrary_anchor_integer_replays=cases,
        controls=controls,
        passed=True,
        seconds=time.monotonic() - start,
    )
    (HERE / "general_validation.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))
