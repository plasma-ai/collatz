#!/usr/bin/env python3
"""Independent recomputation of SUST_pd / SUST_T.

Written from L577's card definitions, independently of the instrument
record's own probes:

  a_k = v2(x_k+1);  B_k = 3 a_k - 2k;  pd(k) iff B_k = max_{j>=k} B_j
  anchor r: a_r >= 1 and (r = 0 or a_{r-1} = 0);  e(r) = r + a_r
  Q_r = D3(x_{e(r)}) = max_{j >= e(r)} [3 a_j - 2 (j - e(r))]
  Delta(k) = F_k(1) where F_k is the affine cylinder map, computed by
             running the SHORTCUT MAP ON RATIONALS along the orbit's word.

The infinite tail is handled EXACTLY (analytically), not by extending the
orbit a few steps: once the orbit hits 1 at time t, the tail is 1,2,1,2,...
and the suffix maximum of B from any j >= t equals B_t = 3 - 2t, while
M_t = 3 and M_{t+1} = 1 where M_j = max_{i>=j} [3 a_i - 2(i-j)].

A (B,V)-sustainable pd-index interval [i,j] needs Q > V at every pd anchor
in it and Delta > V at every clock time in [p_i, e(p_j)].
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def orbit(n: int, cap: int) -> list[int]:
    xs = [n]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
        if len(xs) > cap:
            raise RuntimeError(f"seed {n} exceeded {cap} steps")
    return xs


def analyse(n: int, cap: int):
    """Return (pd_anchor rows, Delta list) with the tail handled exactly."""
    xs = orbit(n, cap)
    t = len(xs) - 1  # first hit of 1
    a = [v2(x + 1) for x in xs]
    # M_j = max_{i>=j} [3 a_i - 2 (i-j)], exact on the infinite orbit.
    M = [0] * (t + 2)
    M.append(1)  # M_{t+1} = 1 for the exact 1,2,1,2,... tail
    M[t] = 3  # M_t = 3
    for j in range(t - 1, -1, -1):
        M[j] = max(3 * a[j], M[j + 1] - 2)
    # pd(k) iff B_k = max_{j>=k} B_j iff 3 a_k = M_k.
    pd = [3 * a[k] == M[k] for k in range(t + 1)]
    # Delta by the rational shortcut map driven by the word.
    delta = [Fraction(1)]
    for k in range(t):
        d = delta[-1]
        delta.append((3 * d + 1) / 2 if (xs[k] & 1) else d / 2)
    rows = []
    for r in range(t + 1):
        if a[r] >= 1 and (r == 0 or a[r - 1] == 0) and pd[r]:
            e = r + a[r]
            rows.append({"r": r, "e": e, "d": a[r], "Q": M[e] if e <= t + 1 else 1})
    return rows, delta, t, xs


def sust(n: int, V: int, cap: int) -> tuple[int, int]:
    rows, delta, t, _ = analyse(n, cap)
    # Delta beyond t: the tail values are the seed-1 orbit, i.e. 1 and 2.
    def delta_ok(k: int) -> bool:
        if k < len(delta):
            return delta[k] > V
        return (1 if (k - t) % 2 == 0 else 2) > V

    best_pd = 0
    best_clock = 0
    for i in range(len(rows)):
        for j in range(i, len(rows)):
            if rows[j]["Q"] <= V:
                break
            lo, hi = rows[i]["r"], rows[j]["e"]
            if not all(delta_ok(k) for k in range(lo, hi + 1)):
                continue
            best_pd = max(best_pd, j - i + 1)
            best_clock = max(best_clock, hi - lo)
    return best_pd, best_clock


def check_delta_identity(n: int, cap: int) -> int:
    """Delta(k) must equal (3^{O_k}+C_k)/2^k and satisfy Delta<=x_k<=n*Delta."""
    _, delta, t, xs = analyse(n, cap)
    O = C = 0
    checks = 0
    for k in range(t):
        assert delta[k] == Fraction(3 ** O + C, 1 << k), (n, k)
        assert delta[k] <= xs[k] <= n * delta[k], (n, k)
        w = xs[k] & 1
        C = (3 if w else 1) * C + (w << k)
        O += w
        checks += 1
    return checks


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--b-max", type=int, default=16)
    ap.add_argument("--cap", type=int, default=1_000_000)
    ap.add_argument("--witnesses", type=str, default="")
    args = ap.parse_args()

    delta_checks = sum(check_delta_identity(n, args.cap) for n in range(1, 200))

    per_bit_pd = [0] * (args.b_max + 1)
    per_bit_clock = [0] * (args.b_max + 1)
    wit = [None] * (args.b_max + 1)
    for n in range(1, 1 << args.b_max, 2):
        h, c = sust(n, 1, args.cap)
        b = n.bit_length()
        if h > per_bit_pd[b]:
            per_bit_pd[b], wit[b] = h, n
        per_bit_clock[b] = max(per_bit_clock[b], c)
    rows = []
    mp = mc = 0
    for B in range(1, args.b_max + 1):
        mp = max(mp, per_bit_pd[B])
        mc = max(mc, per_bit_clock[B])
        rows.append({"B": B, "pd_horizon": mp, "clock_horizon": mc})

    # SUST(B,0) = infinity: the exact 1<->2 orbit qualifies at every length.
    rows0, delta0, t0, _ = analyse(1, args.cap)
    zero_level = {
        "seed": 1,
        "pd_anchors_found": len(rows0),
        "all_Q": sorted({r["Q"] for r in rows0}),
        "delta_positive": all(d > 0 for d in delta0),
        "note": "orbit is 1,2,1,2,...; every odd time is a pd anchor with Q=1>0",
    }

    named = {}
    for s in filter(None, args.witnesses.split(",")):
        n = int(s)
        h, c = sust(n, 1, args.cap)
        named[s] = {"pd_horizon": h, "clock_horizon": c, "bits": n.bit_length()}

    out = {
        "delta_identity_checks": delta_checks,
        "rows": rows,
        "pd_sequence": [r["pd_horizon"] for r in rows],
        "zero_level_witness": zero_level,
        "named_witnesses": named,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
