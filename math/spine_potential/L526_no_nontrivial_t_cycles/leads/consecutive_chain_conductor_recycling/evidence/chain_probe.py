#!/usr/bin/env python3
"""Exhaustive toy probe of [07-CORE]+[07-b]'s conductor-chain reduction.

For each (K,A), exhaust all odd residues 1 <= x < 2^A whose first A
shortcut letters contain K ones.  This is the standard finite 2-adic
signature population; literal positive closing trajectories are counted
separately.  At maximal-one-run starts the script computes u, c, L, every
collision gcd, every consecutive-chain implication, and the 3-part formula.

The inhabited (7,11) 3n-1 cycle is an explicit sign-site control.  All
decisions and moment brackets use integers only.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from math import comb, gcd
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    ans = 0
    while n % 3 == 0:
        n //= 3
        ans += 1
    return ans


def oddpart(n: int) -> int:
    n = abs(n)
    return n >> v2(n) if n else 0


def trajectory(x: int, steps: int, epsilon: int = 1) -> tuple[list[int], list[int]]:
    word, vals = [], [x]
    for _ in range(steps):
        if x & 1:
            word.append(1)
            x = (3 * x + epsilon) // 2
        else:
            word.append(0)
            x //= 2
        vals.append(x)
    return word, vals


def S_word(word: list[int]) -> int:
    f = sum(word)
    ans, after = 0, f
    for q, bit in enumerate(word):
        if bit:
            after -= 1
            ans += pow(3, after) << q
    return ans


def N_word(word: list[int]) -> int:
    return S_word(word) + (1 << len(word)) - pow(3, sum(word))


_factor_cache: dict[int, tuple[int, ...]] = {}


def prime_factors(n: int) -> tuple[int, ...]:
    if n in _factor_cache:
        return _factor_cache[n]
    m, out, p = n, [], 3
    # c is odd; retain p=3 because the 3-part formula is part of the probe.
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0:
                m //= p
        p += 2
    if m > 1:
        out.append(m)
    _factor_cache[n] = tuple(out)
    return _factor_cache[n]


def crossing_rows(word: list[int], vals: list[int]) -> list[dict[str, int]]:
    rows = []
    f_before = 0
    for i, bit in enumerate(word):
        if bit and (i == 0 or not word[i - 1]):
            x = vals[i]
            s = v2(x + 1)
            u = (x + 1) >> s
            b = v3(u)
            c = u // pow(3, min(b, f_before))
            rows.append({"index": i, "f": f_before, "s": s, "u": u, "b": b, "c": c})
        f_before += bit
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True, help="comma-separated K:A")
    ap.add_argument("--max-a", type=int, required=True)
    ap.add_argument("--scale-bits", type=int, default=256)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    cells = [tuple(map(int, item.split(":"))) for item in args.cells.split(",")]
    assert cells and max(a for _, a in cells) <= args.max_a <= 24
    unit = 1 << args.scale_bits
    results = []
    all_pair_ok = all_chain_ok = all_v3_ok = all_composition_ok = True

    for K, A in cells:
        expected = comb(A - 1, K - 1)
        population = closure_count = pair_rows = triple_rows = 0
        shared_pairs = recycling_prime_pairs = recycling_chain_edges = 0
        moments: dict[int, dict[str, int]] = defaultdict(lambda: {
            "n": 0, "sum_floor": 0, "sum_floor_log2": 0, "low_L": 0})
        for start in range(1, 1 << A, 2):
            word, vals = trajectory(start, A, +1)
            if sum(word) != K:
                continue
            population += 1
            closure_count += int(vals[-1] == start)
            cr = crossing_rows(word, vals)
            L = 1
            for row in cr:
                L = L * row["c"] // gcd(L, row["c"])
            rr = len(cr)
            mr = moments[rr]
            mr["n"] += 1
            mr["sum_floor"] += unit // L
            mr["sum_floor_log2"] += L.bit_length() - 1
            mr["low_L"] += int(L <= pow(46, rr))
            want_v3 = max((max(row["b"] - row["f"], 0) for row in cr), default=0)
            if v3(L) != want_v3:
                all_v3_ok = False

            # N1 and all-pairs closure from consecutive hits of each prime.
            prime_hits: dict[int, list[int]] = defaultdict(list)
            for idx, row in enumerate(cr):
                for p in prime_factors(row["c"]):
                    prime_hits[p].append(idx)
            for hits in prime_hits.values():
                if len(hits) >= 2:
                    recycling_prime_pairs += len(hits) * (len(hits) - 1) // 2
                    recycling_chain_edges += len(hits) - 1
                    for ii, jj in zip(hits, hits[1:]):
                        block = word[cr[ii]["index"]:cr[jj]["index"]]
                        pset = set(prime_factors(cr[ii]["c"])) & set(prime_factors(cr[jj]["c"]))
                        if any(N_word(block) % p for p in pset):
                            all_chain_ok = False
                    for hi, ii in enumerate(hits):
                        for jj in hits[hi + 1:]:
                            block = word[cr[ii]["index"]:cr[jj]["index"]]
                            common = gcd(cr[ii]["c"], cr[jj]["c"])
                            if N_word(block) % common:
                                all_chain_ok = False
            for ii in range(len(cr)):
                for jj in range(ii + 1, len(cr)):
                    block = word[cr[ii]["index"]:cr[jj]["index"]]
                    Nu = N_word(block)
                    g = gcd(cr[ii]["u"], cr[jj]["u"])
                    pair_rows += 1
                    shared_pairs += int(g > 1)
                    if Nu and oddpart(Nu) % g:
                        all_pair_ok = False
                    for kk in range(jj + 1, len(cr)):
                        U = word[cr[ii]["index"]:cr[jj]["index"]]
                        V = word[cr[jj]["index"]:cr[kk]["index"]]
                        UV = U + V
                        triple_rows += 1
                        ident = N_word(UV) == pow(3, sum(V)) * N_word(U) + (1 << len(U)) * N_word(V)
                        all_composition_ok &= ident
                        d = gcd(N_word(U), N_word(UV))
                        if oddpart(d) and N_word(V) % oddpart(d):
                            all_chain_ok = False
        assert population == expected

        moment_rows = []
        for r in sorted(moments):
            m = moments[r]
            den = m["n"] * unit
            lo, hi = m["sum_floor"], m["sum_floor"] + m["n"]
            moment_rows.append({
                "crossings": r, "population": m["n"],
                "mean_recip_lower_num": lo, "mean_recip_upper_num": hi,
                "mean_recip_den": den,
                "mean_recip_above_46_minus_r": lo * pow(46, r) > den,
                "quenched_floor_log2_sum": m["sum_floor_log2"],
                "L_le_46_to_r": m["low_L"],
            })
        results.append({
            "K": K, "A": A, "signature_population": population,
            "literal_positive_closures": closure_count,
            "crossing_pairs": pair_rows, "shared_gcd_pairs": shared_pairs,
            "crossing_triples": triple_rows,
            "prime_recycling_pairs": recycling_prime_pairs,
            "prime_chain_edges": recycling_chain_edges,
            "moments_by_crossing_count": moment_rows,
        })

    # Standard twin killer: actual 3n-1 orbit at the inhabited (7,11) cell.
    twin_word, twin_vals = trajectory(17, 11, -1)
    twin_closed = twin_vals[-1] == 17 and sum(twin_word) == 7
    twin_carrier_ok = True
    for n in range(1, 12):
        U = twin_word[:n]
        lhs = (1 << n) * (twin_vals[n] - 1) - pow(3, sum(U)) * (17 - 1)
        if lhs != -N_word(U):
            twin_carrier_ok = False
    # At maximal odd-run starts the twin conductor source is x-1.
    twin_cross = [i for i, b in enumerate(twin_word) if b and (i == 0 or not twin_word[i - 1])]
    twin_gcd_ok = True
    for z, i in enumerate(twin_cross):
        ui = (twin_vals[i] - 1) >> v2(twin_vals[i] - 1)
        for j in twin_cross[z + 1:]:
            uj = (twin_vals[j] - 1) >> v2(twin_vals[j] - 1)
            if N_word(twin_word[i:j]) % gcd(ui, uj):
                twin_gcd_ok = False

    output = {
        "parameters": {k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()},
        "arithmetic": "integer only",
        "cells": results,
        "checks": {
            "N1_pair_law": all_pair_ok,
            "N_composition": all_composition_ok,
            "consecutive_chain_closure": all_chain_ok,
            "v3_lcm_formula": all_v3_ok,
            "twin_closed_7_11": twin_closed,
            "twin_carrier_is_minus_N": twin_carrier_ok,
            "twin_gcd_chain": twin_gcd_ok,
        },
        "twin_word": "".join(map(str, twin_word)),
        "twin_values": twin_vals,
    }
    args.json_out.write_text(json.dumps(output, indent=2) + "\n")
    print("[07-CORE]+[07-b] exhaustive signature/chain probe")
    print(f"bounds: cells={cells}, max_a={args.max_a}, residue x<2^A")
    for row in results:
        print("CELL", {k: v for k, v in row.items() if k != "moments_by_crossing_count"})
        for m in row["moments_by_crossing_count"]:
            print("  MOMENT", m)
    print("TWIN", output["checks"], output["twin_word"], twin_vals)
    assert all(output["checks"].values())
    assert all(row["literal_positive_closures"] == 0 for row in results)
    print("RESULT: PASS (chain identities exhaustive on the bounded populations; twin survives)")


if __name__ == "__main__":
    main()
