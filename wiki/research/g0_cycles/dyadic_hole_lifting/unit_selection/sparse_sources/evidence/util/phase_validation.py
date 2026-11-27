"""Full integer replay of phase-union interval values and primitive triangles."""

from shared_exact import need, OUTPUT, UTIL
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import pickle
import random
import sys
import time

from phase_union import normal_interval, separated, M2, M3, HERE
from source import strip
from shared_exact import flog


def run(path):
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
    rng = random.Random(230513)
    sample = set(rng.sample([i for i, h in enumerate(hs) if h >= 400], 60))
    saved = {}
    n = low[0]
    for i, a in enumerate(w):
        if i in sample:
            saved[i] = n
        n = (3 * n + d) >> a
    need(n == low[0], "phase_validation: n == low[0]")
    cases = 0
    db = d.bit_length()
    dm = d >> (db - 128)
    nbits, mlo, mhi = mantissa
    for i in anchors[::5]:
        ni, nj = low[i], low[(i + 1) % len(w)]
        for k, nk in saved.items():
            m0 = flog(nk, ni)
            need(m0 > 192, "phase_validation: m0 > 192")
            switch = nk < nj << m0
            for m in [m0, m0 - 1] if switch else [m0]:
                V = 2 * nk + d - ni - ((ni + d) << (m + 1))
                need(V, "phase_validation: V")
                r2 = (2 * residues[k][0] + d - ni) % M2
                r3 = (2 * residues[k][1] + d - ni - pow(2, m + 1, M3) * (ni + d)) % M3
                need(r2 and r3, "phase_validation: r2 and r3")
                v2 = (r2 & -r2).bit_length() - 1
                unit3 = 1
                while r3 % 3 == 0:
                    r3 //= 3
                    unit3 *= 3
                need(
                    strip(V) == abs(V) // ((1 << v2) * unit3),
                    "phase_validation: strip(V) == abs(V) // ((1 << v2) * unit3)",
                )
                mm = (mhi[k] << 64) + mlo[k]
                e = nbits[k] - db - hs[k]
                yl = (mm << (128 + e)) // (dm + 1)
                yu = (((mm + 1) << (128 + e)) + dm - 1) // dm
                cc = ((ni + d) << (129 + m - hs[k])) // d
                L, U = 2 * yl - cc - 2, 2 * yu - cc
                if U < 0:
                    L, U = -U, -L
                need(L > 0, "phase_validation: L > 0")
                entry = normal_interval(L, U, hs[k] - 128 - v2, unit3)
                ss, lo, hi = entry
                exact = strip(V)
                if ss >= 0:
                    need(
                        (lo * d) << ss <= exact <= (hi * d) << ss,
                        "phase_validation: lo * d << ss <= exact <= hi * d << ss",
                    )
                else:
                    need(
                        lo * d <= exact << -ss <= hi * d,
                        "phase_validation: lo * d <= exact << -ss <= hi * d",
                    )
                # Actual primitive determinant on the literal phase weights.
                ls = {i: 1 << (m + 1), (i + 1) % len(w): 1 << m, k: 1}
                ns = {i: ni, (i + 1) % len(w): nj, k: nk}
                ids = sorted(ls, key=lambda t: ls[t] * ns[t])
                a, b, c = (ls[t] for t in ids)
                cs = [b - c, c - a, a - b]
                common = gcd(*cs)
                cs = [c // common for c in cs]
                value = sum(c * ls[t] * ns[t] for c, t in zip(cs, ids))
                need(
                    strip(value) == strip(V),
                    "phase_validation: strip(value) == strip(V)",
                )
                need(
                    sum(cs) == sum(c * ls[t] for c, t in zip(cs, ids)) == 0,
                    "phase_validation: sum(cs) == sum((c * ls[t] for c, t in zip(cs, ids))) == 0",
                )
                cases += 1
    interval_cases = 0
    for _ in range(3000):
        L = rng.randrange(1, 1 << 140)
        U = L + rng.randrange(1000)
        shift = rng.randrange(-300, 300)
        div = 3 ** rng.randrange(90)
        e = normal_interval(L, U, shift, div)
        need(
            F(e[1]) * F(2) ** e[0] <= F(L, div) * F(2) ** shift,
            "phase_validation: F(e[1]) * F(2) ** e[0] <= F(L, div) * F(2) ** shift",
        )
        need(
            F(e[2]) * F(2) ** e[0] >= F(U, div) * F(2) ** shift,
            "phase_validation: F(e[2]) * F(2) ** e[0] >= F(U, div) * F(2) ** shift",
        )
        L2 = rng.randrange(1, 1 << 140)
        U2 = L2 + rng.randrange(1000)
        f = normal_interval(L2, U2, rng.randrange(-300, 300), 3 ** rng.randrange(90))
        a, b = sorted((e, f), key=lambda t: t[:2])
        truth = F(b[1]) * F(2) ** b[0] - F(a[2]) * F(2) ** a[0] >= 2
        # The large exponent-gap shortcut is deliberately conservative.
        need(
            not separated(a, b) or truth,
            "phase_validation: not separated(a, b) or truth",
        )
        interval_cases += 1
    out = dict(
        source=info,
        full_integer_phase_values=cases,
        outward_interval_and_gap_cases=interval_cases,
        passed=True,
        seconds=time.monotonic() - start,
    )
    (HERE / "phase_validation.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))
