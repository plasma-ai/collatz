#!/usr/bin/env python3
"""The MULTI-BLOCK toll and the fixed-look-ahead ceiling on w*.

The toll-transfer seed-lift law (L604) is stated for a general boundary word
`v` and used one block at a time (`v = 0^g`).  Taking `v` to span m+1 blocks
composes the hit recurrence:

    2^{A_j} H_{j+1} = 3^{d_j} H_j + e_j,   e_j = 2^{g_j}-1,  A_j = g_j + d_{j+1}

so with  2^K H_{i+m+1} = P H_i + E  (P = 3^{sum d}, K = sum A_j) integrality of
H_{i+m+1} forces

    H_i ≡ -P^{-1} E  (mod 2^K),        rho_i^{(m)} = floor(log2 of that residue)

and the seed-lift transfer gives  log2(M+1) >= rho_i^{(m)} - delta_i - 2.

Ceiling: rho_i^{(m)} <= K_i^{(m)} - 1 = sum_{j=i}^{i+m}(g_j + d_{j+1}) - 1.  So
the instrument is VACUOUS on any word whose deficit outruns that sum.  This
module measures both the ceiling and the achieved score on w* and w_R, and
prints the margin grid  K_i^{(m)} - 1 - delta_i  at w*'s five deepest anchors
(the table the door's fixed-look-ahead ceiling record transcribes).

m -> infinity at fixed i degenerates to the cylinder identity (H_i is then
pinned 2-adically, and "the residues are unbounded" restates the conclusion),
so the honest reading is: at each fixed look-ahead m the score is a genuine
bounded-look-ahead word functional; the m needed is the datum to report.

The w* builder is THEOREM T's own window rule (bit-identical to the bridge
evidence's rebuild; the published nine-anchor delta series is reproduced) and
the w_R builder is the w_r_rent_witness lead's literal rule.

Gates (exit 0 = green): the anchor deltas equal the published series; every
margin column m <= 8 is negative at the deepest anchor; the d=4096 anchor's
best row reproduces (m=7, K=20357, rho=20356, score=15251) exactly.
Runtime: a few minutes.  Output JSON under output/ beside this script.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def inv3(d: int, e: int) -> int:
    m = 1 << e
    return pow(pow(3, d, m), -1, m)


def toll_r(d: int, g: int, dn: int) -> int:
    e = g + dn
    m = 1 << e
    return ((1 - (1 << g)) * inv3(d, e)) % m


def ats(c: int, d0: int = 24, runs: int = 24):
    depths = [d0]
    for _ in range(runs - 1):
        depths.append(ceil_div(4 * depths[-1], 3))
    gaps = []
    for d, dn in zip(depths, depths[1:]):
        base = ceil_div(d, 4) + c
        gaps.append(base if toll_r(d, base, dn) >= (1 << base) else base + 1)
    return depths, gaps


def w_R(runs: int = 26):
    depths = [8]
    for _ in range(runs - 1):
        depths.append(ceil_div(6 * depths[-1], 5))
    gaps = [ceil_div(3 * d, 10) for d in depths[:-1]]
    return depths, gaps


def wstar_bits(blocks: int = 7):
    """The tower word w*, rebuilt from THEOREM T's own window rule."""
    out: list[int] = []
    for i in range(1, blocks + 1):
        L = 1 << (i + 4)
        kappa = 25 * (i + 1)
        u = 3 * L
        depths = []
        while u > kappa:
            D = (u - 3) // 5
            assert D >= 1
            depths.append(D)
            u = u - 2 * D - 2
        out.append(0)
        for D in reversed(depths):
            out.extend([1] * D)
            out.append(0)
        out.extend([1] * L)
    return out


def bits_from_runs(depths, gaps):
    out = []
    for i, d in enumerate(depths):
        out.extend([1] * d)
        if i < len(gaps):
            out.extend([0] * gaps[i])
    return out


def runs_from_bits(bits):
    """Maximal one-runs with the zero-run that follows each."""
    out, n, N = [], 0, len(bits)
    while n < N:
        if bits[n] == 0:
            n += 1
            continue
        s = n
        while n < N and bits[n] == 1:
            n += 1
        d = n - s
        z = n
        while n < N and bits[n] == 0:
            n += 1
        out.append((s, d, n - z))
    return out


def prefix_data(bits):
    """(O, C) at every maximal-run start, plus the run list."""
    runs = runs_from_bits(bits)
    C = O = 0
    at = {}
    for n, b in enumerate(bits):
        if b and (n == 0 or bits[n - 1] == 0):
            at[n] = (O, C)
        if b:
            C = 3 * C + (1 << n)
            O += 1
    return runs, at


def scan(name: str, bits, anchor_only=False, max_m=40) -> dict:
    runs, at = prefix_data(bits)
    n = len(runs)
    # deficits at every run start
    info = []
    for idx, (t, d, g) in enumerate(runs):
        O_t, C_t = at[t]
        Lam = pow(3, O_t) + C_t
        info.append({"t": t, "d": d, "g": g,
                     "delta": (Lam.bit_length() - 1) - t - d,
                     "dhat": (pow(3, O_t).bit_length() - 1) - t - d})
    # candidate start indices: the deepest run of each block if anchor_only
    if anchor_only:
        starts = [i for i in range(n - 1)
                  if runs[i][1] >= max(r[1] for r in runs[:i + 1])]
    else:
        starts = list(range(n - 1))
    best_overall = None
    rows = []
    for i in starts:
        K = 0
        P = 1
        E = 0
        d_i = runs[i][1]
        delta = info[i]["delta"]
        first_clear_m = None
        best = None
        for m, j in enumerate(range(i, min(i + max_m + 1, n - 1))):
            d_j, g_j = runs[j][1], runs[j][2]
            A_j = g_j + runs[j + 1][1]
            e_j = (1 << g_j) - 1
            E = pow(3, d_j) * E + (1 << K) * e_j
            P = pow(3, d_j) * P
            K = K + A_j
            mod = 1 << K
            r = (-E * pow(P % mod, -1, mod)) % mod
            rho = r.bit_length() - 1 if r else -1
            score = rho - delta
            if first_clear_m is None and K - 1 > delta:
                first_clear_m = m          # the CEILING clears the deficit
            if best is None or score > best["score"]:
                best = {"m": m, "K": K, "rho": rho, "score": score,
                        "saturation": round(rho / K, 5) if K else 0.0}
        row = {"i": i, "d_i": d_i, "delta": delta, "dhat": info[i]["dhat"],
               "ceiling_clears_at_m": first_clear_m, "best": best}
        rows.append(row)
        if best_overall is None or best["score"] > best_overall["best"]["score"]:
            best_overall = row
    tail = rows[-8:]
    print(f"\n--- {name} ---  {len(rows)} start indices scanned, "
          f"look-ahead up to m={max_m}")
    print("    i     d_i    delta   ceil_clears_m   best_m       K     rho"
          "     score   sat")
    for x in tail:
        b = x["best"]
        print(f" {x['i']:4d} {x['d_i']:7d} {x['delta']:8d} "
              f"{str(x['ceiling_clears_at_m']):>13} {b['m']:8d} {b['K']:7d} "
              f"{b['rho']:7d} {b['score']:9d} {b['saturation']:.4f}")
    bo = best_overall
    print(f"  BEST over all starts: score {bo['best']['score']} at i={bo['i']} "
          f"(d_i={bo['d_i']}, delta={bo['delta']}, m={bo['best']['m']}, "
          f"K={bo['best']['K']})")
    return {"name": name, "starts": len(rows), "max_m": max_m,
            "tail": tail, "best_overall": bo}


PUBLISHED_ANCHOR_DELTAS = {512: 491, 1024: 1125, 2048: 2435,
                           4096: 5105, 8192: 10505}


def margin_grid(max_m: int = 8) -> dict:
    """K_i^{(m)} - 1 - delta_i at w*'s anchors d = 512..8192, m = 0..max_m.

    Built on ten blocks so the deepest tabulated anchor has max_m+1 forward
    windows.  Gates: the anchor deltas are the published nine-anchor series'
    last five entries, and every column is negative at the deepest anchor.
    """
    bits = wstar_bits(10)
    runs, at = prefix_data(bits)
    grid = []
    seen_max = 0
    for i, (t, d, g) in enumerate(runs):
        if d <= seen_max:
            continue
        seen_max = d
        if d not in PUBLISHED_ANCHOR_DELTAS:
            continue
        O_t, C_t = at[t]
        delta = ((pow(3, O_t) + C_t).bit_length() - 1) - t - d
        assert delta == PUBLISHED_ANCHOR_DELTAS[d], (d, delta)
        K = 0
        margins = []
        for m, j in enumerate(range(i, i + max_m + 1)):
            K += runs[j][2] + runs[j + 1][1]        # g_j + d_{j+1}
            margins.append(K - 1 - delta)
        grid.append({"L": d, "delta": delta, "margins": margins})
    assert [row["L"] for row in grid] == sorted(PUBLISHED_ANCHOR_DELTAS)
    print(f"\n--- w* margin grid  K_i^(m) - 1 - delta_i  (10-block build) ---")
    print("    L    delta " + "".join(f"    m={m}" for m in range(max_m + 1)))
    for row in grid:
        print(f" {row['L']:5d} {row['delta']:7d} "
              + " ".join(f"{v:7d}" for v in row["margins"]))
    # the wall: at the deepest anchor every fixed look-ahead is under water
    for m in range(max_m + 1):
        assert grid[-1]["margins"][m] < 0, (m, grid[-1])
    print(f"  every column m<=8 is NEGATIVE at the deepest anchor (L=8192): "
          f"the ceiling sits under the deficit at every fixed look-ahead.")
    return {"anchors": grid, "max_m": max_m}


def main() -> int:
    rep = {}
    rep["margin_grid"] = margin_grid()
    rep["wstar_9blocks"] = scan("w* (9 blocks, deepest-run starts)",
                                wstar_bits(9), anchor_only=True, max_m=40)
    rep["wstar_9blocks_all"] = scan("w* (9 blocks, ALL starts)",
                                    wstar_bits(9), anchor_only=False, max_m=25)
    dr, gr = w_R(20)
    rep["w_R"] = scan("w_R (20 runs, all starts)", bits_from_runs(dr, gr),
                      anchor_only=False, max_m=8)
    d0, g0 = ats(0, runs=16)
    rep["ATS0"] = scan("ATS0 (16 runs, all starts)", bits_from_runs(d0, g0),
                       anchor_only=False, max_m=6)

    # ---- gates: the facts the door record cites ----
    # dead-by-tautology datum: at the d=4096 anchor the ceiling clears the
    # deficit at m=7 and the growing look-ahead returns a huge, fully
    # saturated score (rho = K - 1) -- the record's i=44 row
    d4096 = [x for x in rep["wstar_9blocks"]["tail"] if x["d_i"] == 4096]
    assert len(d4096) == 1 and d4096[0]["ceiling_clears_at_m"] == 7 \
        and d4096[0]["best"] == {"m": 9, "K": 20357, "rho": 20356,
                                 "score": 15251, "saturation": 0.99995}, d4096
    # the terminal anchor (d=4914 staircase row is NOT it; the deepest run of
    # the 9-block build, d=8192, is terminal and takes no forward window) --
    # the last scanned deepest-run start never clears the ceiling at all
    assert rep["wstar_9blocks"]["tail"][-1]["ceiling_clears_at_m"] is None

    out = Path(__file__).parent / "output" / "multiblock_toll_probe.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2, sort_keys=True) + "\n")
    print(f"\nwrote {out}")
    print("RESULT GREEN multiblock_toll_probe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
