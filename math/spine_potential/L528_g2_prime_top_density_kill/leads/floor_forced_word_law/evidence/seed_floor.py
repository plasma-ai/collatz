#!/usr/bin/env python3
"""The computable seed floor for an infinite anchor word, with the
coset-floor race.

If an infinite anchor word w is realized by a positive integer mantissa m_0,
then m_0 lies in every finite-prefix cylinder, so m_0 is at least the LEAST
positive representative r_N of every cylinder:

    m_0 >= max_N r_N(w),

an explicit computable number that grows like 2^{H_N} unless the r_N
stabilize.  Realization is therefore equivalent to boundedness of (r_N), and
every additional computed prefix raises an unconditional floor on any seed
that could realize the word.

Executed here for the near-critical corner witness (the greedy gap-one word
on {(2,1),(1,1)} tracking 2 log_2(j+2)); as a control, for genuine orbits
whose words ARE realized -- where the floor must stabilize at the true
mantissa exactly when the modulus passes it; and, for the same checkpoints,
the coset-floor race: the first index at which the endpoint-coset condition
m_N < 3^{D_N} can hold for a floor-respecting seed is measured to land on
the computed depth itself (to within one index), which is the identity-level
reason no finite cylinder computation refutes the word by the coset route.

Every check is an assert; exit 0 is the verdict.  Expected runtime: about
two to four minutes at the default --max-n 6000.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def v2(n: int) -> int:
    assert n != 0
    return (abs(n) & -abs(n)).bit_length() - 1


def greedy_depths(count: int) -> list[int]:
    ds: list[int] = []
    dsum = 0
    for j in range(count):
        # d_j = 2 iff rho_j < 2 log_2(j+2), as an exact integer comparison
        d = 2 if 3 ** dsum < (1 << (dsum + j)) * (j + 2) ** 2 else 1
        ds.append(d)
        dsum += d
    return ds


def prefix_carry(ds: list[int], n: int) -> tuple[int, int, int]:
    """H_n, D_n, C_n for the gap-one word (g == 1)."""
    h = d = c = 0
    for j in range(n):
        c = 3 ** ds[j] * c + (1 << h)
        h += 1 + ds[j + 1]
        d += ds[j]
    return h, d, c


def least_rep(h: int, d: int, c: int) -> int:
    """The least positive representative of the length-n cylinder."""
    mod = 1 << (h + 1)
    return ((1 << h) - c) * pow(3, -d, mod) % mod


def control_orbits(seeds: list[int], hops: int) -> list[dict[str, object]]:
    """For genuine orbits the floor must equal the true mantissa as soon as
    the cylinder modulus exceeds it -- the lemma's sharpness check."""
    rows = []
    for x0 in seeds:
        assert x0 % 2 == 1
        x = x0
        ds: list[int] = []
        gs: list[int] = []
        m0 = None
        for _ in range(hops):
            dd = v2(x + 1)
            if m0 is None:
                m0 = (x + 1) >> dd
            ds.append(dd)
            for _ in range(dd):
                x = (3 * x + 1) // 2
            g = v2(x)
            gs.append(g)
            x >>= g
        ds.append(v2(x + 1))
        # general-gap carry
        h = d = c = 0
        floors = []
        stabilised_at = None
        for j, g in enumerate(gs):
            c = 3 ** ds[j] * c + (1 << h) * ((1 << g) - 1)
            h += g + ds[j + 1]
            d += ds[j]
            r = least_rep(h, d, c)
            floors.append(r)
            assert m0 >= r, (x0, j, m0, r)          # the lemma, on real orbits
            if r == m0 and stabilised_at is None and (1 << (h + 1)) > m0:
                stabilised_at = j + 1
        rows.append({
            "x0": x0, "m0": m0, "hops": hops,
            "max_floor": max(floors), "floor_equals_m0_from_hop": stabilised_at,
            "floor_never_exceeded_m0": True,
        })
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path,
                    default=Path(__file__).parent / "output" / "seed_floor")
    ap.add_argument("--max-n", type=int, default=6000)
    args = ap.parse_args()

    ds = greedy_depths(args.max_n + 2001)
    checkpoints = [n for n in (74, 100, 500, 1000, 2000, 3000, 4000,
                               5000, args.max_n) if n <= args.max_n]
    rows = []
    best = 0
    best_n = 0
    for n in checkpoints:
        h, d, c = prefix_carry(ds, n)
        r = least_rep(h, d, c)
        if r > best:
            best, best_n = r, n
        rows.append({"N": n, "H": h, "D": d,
                     "r_N_bits": r.bit_length(),
                     "modulus_bits": h + 2,
                     "r_N_over_modulus": r.bit_length() / (h + 2)})

    controls = control_orbits([27, 703, 9663, 77671, 1000003], 40)

    # the coset-floor race and identity at the deep checkpoints:
    # at most one cylinder seed has endpoint mantissa below 3^{D_N} (the
    # least representative, when it bites), and its endpoint IS b_N; the
    # first index where the bite can happen for a depth-N0 floor tracks N0.
    assert ds[0] == 2                       # x_r0 = 4 m_0 - 1 for this word
    race_rows = []
    dsums = [0]
    for dj in ds:
        dsums.append(dsums[-1] + dj)
    for n0 in [n for n in (500, 1000, 2000, 4000, args.max_n) if n <= args.max_n]:
        h0, d0s, c0 = prefix_carry(ds, n0)
        r0 = least_rep(h0, d0s, c0)
        # identity leg at this checkpoint
        mod3 = 3 ** d0s
        b0 = c0 * pow(2, -h0, mod3) % mod3
        num = 3 ** d0s * r0 + c0
        assert num % (1 << h0) == 0         # r_N0 lies in the cylinder
        m_end = num >> h0
        if m_end < mod3:
            assert m_end == b0              # the coset-floor identity
        # race leg: first n with (r0/2)(n+2)^2 < 3^{D_n}
        cross = None
        for n in range(n0 // 2, args.max_n + 2000):
            if r0 * (n + 2) ** 2 < 2 * 3 ** dsums[n]:
                cross = n
                break
        assert cross is not None and abs(cross - n0) <= 1, (n0, cross)
        race_rows.append({"N0": n0, "r_bits": r0.bit_length(),
                          "crossover_N": cross, "delta": cross - n0,
                          "identity_bite": bool(m_end < mod3)})

    report = {
        "python": sys.version,
        "word": "filed near-critical corner witness: gap-one greedy on "
                "{(2,1),(1,1)} tracking 2 log_2(j+2)",
        "lemma": "realization by a positive integer forces m_0 >= max_N r_N",
        "checkpoints": rows,
        "seed_floor_bits": best.bit_length(),
        "seed_floor_attained_at_N": best_n,
        "control_orbits": controls,
        "coset_floor_race": race_rows,
        "reading": ("every computed prefix raises an unconditional floor at "
                    "rate 2^{H_N} ~ 2^{2.728 N}; realization is equivalent to "
                    "boundedness of (r_N), which is the open point"),
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    lines = [
        "COMPUTABLE SEED FLOOR (filed near-critical corner witness)",
        *[f"N={r['N']:5d} H={r['H']:6d} r_N bits={r['r_N_bits']:6d} "
          f"of modulus bits {r['modulus_bits']:6d}" for r in rows],
        f"UNCONDITIONAL: any positive-integer realization has m_0 >= r_{best_n}, "
        f"a {best.bit_length()}-bit integer, so m_0 >= 2^{best.bit_length() - 1}",
        f"hence x_r0 = 4 m_0 - 1 > 2^{best.bit_length()}",
        "RACE: the coset condition first bites at the computed depth itself:",
        *[f"  N0={r['N0']:5d} r bits={r['r_bits']:6d} crossover N={r['crossover_N']:5d} "
          f"delta={r['delta']:+d}" for r in race_rows],
        "CONTROL (genuine orbits, floor never exceeds the true mantissa and "
        "stabilises at it):",
        *[f"  x0={c['x0']:8d} m0={c['m0']:8d} floor==m0 from hop "
          f"{c['floor_equals_m0_from_hop']}" for c in controls],
        "ALL CHECKS PASSED",
    ]
    (args.output_dir / "REPORT.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
