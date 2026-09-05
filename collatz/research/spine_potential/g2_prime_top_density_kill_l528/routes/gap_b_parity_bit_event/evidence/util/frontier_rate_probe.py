#!/usr/bin/env python3
"""CONVERGE 126.1 frontier probe: the (1') rate that T9's census measures.

gap_a's reopening condition (1') asks for a WORD-UNIFORM pointwise lower bound
on the cylinder minimum of a supercritical corner word.  The route's (T9)
census reports one number at one horizon (971 bits at 400 blocks among
density >= 9/20 survivors).  This probe turns that single number into a
measured RATE: at every sampled horizon it records the least cylinder minimum
among survivors above a density floor, so the growth can be read off.

Computational evidence only, at one onset and one horizon family; used in no
proof.  Own code path (no attack module import), exact integer arithmetic.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def extend(N: int, D: int, c: int, n: int, d: int):
    """Append 1^d 0 to a gap-one prefix; return (N', D', c', n', t, s)."""
    c2, D2 = c, D
    for off in range(d):
        c2 = 3 * c2 + (1 << (N + off))
        D2 += 1
    N2 = N + d + 1
    mod = 1 << N2
    n2 = (-c2 * pow(pow(3, D2), -1, mod)) % mod
    if n2 == 0:
        n2 = mod
    u = (n2 - n) >> N
    return N2, D2, c2, n2, u & ((1 << d) - 1), u >> d


def census(depth: int, sample_every: int, floors: list[tuple[int, int]], all_odd: bool):
    """Walk the fixed-origin corner tree; report least minima per density floor."""
    # state: (N, D, c, n, twos)
    frontier = [(0, 0, 0, 1, 0, (), ())]
    rows = []
    for level in range(1, depth + 1):
        nxt = []
        for (N, D, c, n, twos, ts, Ns) in frontier:
            for d in (1, 2):
                N2, D2, c2, n2, t, s = extend(N, D, c, n, d)
                if all_odd and s != 0:
                    continue
                nxt.append((N2, D2, c2, n2, twos + (d == 2), ts + (t,), Ns + (N,)))
        frontier = nxt
        if level % sample_every:
            continue
        row = {"blocks": level, "width": len(frontier),
               "max_twos": max(st[4] for st in frontier),
               "least_minimum_bits_any": min(st[3].bit_length() for st in frontier)}
        for num, den in floors:
            band = [st for st in frontier if den * st[4] >= num * level]
            key = f"least_minimum_bits_density_ge_{num}_{den}"
            if band:
                best = min(band, key=lambda st: st[3])
                row[key] = best[3].bit_length()
                # deficit against the cylinder modulus 2^N: how far below
                # the maximal possible representative the best word sits
                row[f"deficit_bits_density_ge_{num}_{den}"] = best[0] - best[3].bit_length()
                row[f"tape_N_density_ge_{num}_{den}"] = best[0]
                # EXACT identification of the deficit: with the shift digits
                # carried, n_j = 1 + sum_i 2^{N_i} t_i, so with i* the last
                # nonzero shift index, bitlen(n_j) lies in [N_{i*}+1, N_{i*+1}].
                ts, Ns = best[5], best[6]
                nz = [i for i, t in enumerate(ts) if t != 0]
                istar = nz[-1] if nz else None
                if istar is not None:
                    lo = Ns[istar] + 1
                    hi = Ns[istar + 1] if istar + 1 < len(Ns) else best[0]
                    row[f"deficit_bracket_ok_{num}_{den}"] = lo <= best[3].bit_length() <= hi
                    row[f"terminal_zero_run_blocks_{num}_{den}"] = len(ts) - 1 - istar
                    row[f"terminal_zero_run_tape_{num}_{den}"] = best[0] - hi
                row[f"n_reconstruction_ok_{num}_{den}"] = (
                    best[3] == 1 + sum((t << Ns[i]) for i, t in enumerate(ts)))
            else:
                row[key] = None
            row[f"survivors_density_ge_{num}_{den}"] = len(band)
        rows.append(row)
    return rows


def slope(rows: list[dict], key: str) -> dict[str, object]:
    """Bits per block between consecutive samples, exact rationals as pairs."""
    out = []
    prev = None
    for r in rows:
        v = r.get(key)
        if v is None:
            continue
        if prev is not None:
            db, dn = v - prev[0], r["blocks"] - prev[1]
            out.append({"from": prev[1], "to": r["blocks"], "delta_bits": db,
                        "bits_per_block": [db, dn]})
        prev = (v, r["blocks"])
    return {"key": key, "segments": out}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--depth", type=int, default=400)
    ap.add_argument("--sample-every", type=int, default=50)
    args = ap.parse_args()

    floors = [(9, 20), (1, 2)]
    all_odd_rows = census(args.depth, args.sample_every, floors, all_odd=True)
    # the deficit-lemma bracket and the (ALL-ODD-n) reconstruction are
    # theorems of the ALL-ODD tree only (gap digits vanish there); assert
    # them on every all-odd row.  The unrestricted corner tree below keeps
    # the same flags as unasserted diagnostics: its gap digits are live, the
    # closed form does not apply, and False is the expected reading.
    for r in all_odd_rows:
        for num, den in floors:
            for k in (f"deficit_bracket_ok_{num}_{den}",
                      f"n_reconstruction_ok_{num}_{den}"):
                assert r.get(k, True), (r["blocks"], k)
    # the unrestricted corner tree grows as 2^level; sample it shallowly
    corner_rows = census(min(args.depth, 18), 3, floors, all_odd=False)

    payload = {
        "stamp": "126.1",
        "probe": "the (1') rate measured on the corner census",
        "all_odd_tree": {
            "rows": all_odd_rows,
            "slope_density_ge_9_20": slope(all_odd_rows, "least_minimum_bits_density_ge_9_20"),
            "slope_any": slope(all_odd_rows, "least_minimum_bits_any"),
        },
        "unrestricted_corner_tree": {
            "rows": corner_rows,
            "slope_any": slope(corner_rows, "least_minimum_bits_any"),
            "slope_density_ge_1_2": slope(corner_rows, "least_minimum_bits_density_ge_1_2"),
        },
        "result": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for r in all_odd_rows:
        print("all-odd", r)
    print("slope 9/20:", payload["all_odd_tree"]["slope_density_ge_9_20"]["segments"])
    print("slope any :", payload["all_odd_tree"]["slope_any"]["segments"])
    print("corner rows:", corner_rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
