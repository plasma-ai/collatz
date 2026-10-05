#!/usr/bin/env python3
"""Exact gate for L601's convention-inertness lead.

Checks, on real `T`-orbits and on the pd-free stratum's words, the finite
shadows of the six kernel-pinned statement groups:

  P1  pd positions recur beyond every index on a realized word;
  P2  the potential phi(k) = 3 d(k) - 2 k is non-increasing along pd positions;
  P3  the anchor supply bound 3V <= 3D + 2(k2 - k1) holds from every pd anchor;
  P4  the pd-free stratum's words really have no pd position in range, so P1
      separates them from every realizer;
  P5  the run law d(k) = d(k+1) + 1 at every one-letter;
  P6  pd propagates backward through a run: if w(k)=1 and k+1 is pd then k is
      pd, and pd reaches the run start.

All arithmetic is exact Python integers.  Output path is positional and
defaults beside this script.  Exit 0 iff every check passes.

Mutations (each must make the run exit nonzero):
  --ceiling-slope N   replaces the 2 in `3D + 2(k2-k1)` by N; N=1 must fail.
  --potential-coeff N replaces the 3 in phi = 3d - 2k by N; N=2 must fail.
  --run-law-offset N  replaces the 1 in d(k) = d(k+1) + 1 by N; N=2 must fail.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def v2(n: int) -> int:
    """2-adic valuation."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def collatz_t(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_depths(seed: int, steps: int) -> tuple[list[int], list[int]]:
    """d(k) = v2(T^k(seed) + 1), the run depth of the parity word at k."""
    orbit = [seed]
    for _ in range(steps):
        orbit.append(collatz_t(orbit[-1]))
    return orbit, [v2(x + 1) for x in orbit]


def is_pd(depths: list[int], k: int, coeff: int) -> bool:
    """k is pd iff phi(m) <= phi(k) for every m >= k in the computed window."""
    base = coeff * depths[k] - 2 * k
    return all(coeff * depths[m] - 2 * m <= base for m in range(k, len(depths)))


def wb_depths(bits: tuple[int, ...]) -> list[int]:
    """Depths of the pd-free stratum word w_b, L_m = 16*4^m + b_m."""
    depths: list[int] = []
    for m, b in enumerate(bits):
        length = 16 * 4**m + b
        depths.extend(range(length, 0, -1))
        depths.append(0)
    return depths


def check(args: argparse.Namespace) -> tuple[bool, list[str]]:
    failures: list[str] = []
    coeff = args.potential_coeff
    slope = args.ceiling_slope

    recurrence_rows = 0
    antitone_rows = 0
    supply_rows = 0
    stratum_rows = 0
    run_law_rows = 0
    backprop_rows = 0

    # P1-P3 on real orbits.  The window is truncated, so pd is decided only
    # for positions with a full look-ahead margin -- `tail` positions are
    # excluded, never guessed.
    tail = args.tail
    for seed in args.seeds:
        _, depths = orbit_depths(seed, args.steps)
        decidable = len(depths) - tail
        pds = [k for k in range(decidable) if is_pd(depths, k, coeff)]

        # P1: pd positions recur -- no gap longer than `args.max_gap`.
        if not pds:
            failures.append(f"P1 seed={seed}: no pd position in window")
            continue
        recurrence_rows += 1
        for left, right in zip([0] + pds, pds):
            if right - left > args.max_gap:
                failures.append(f"P1 seed={seed}: pd gap {right-left} > {args.max_gap}")
                break

        # P2: phi non-increasing along pd positions.
        for a, b in zip(pds, pds[1:]):
            antitone_rows += 1
            if coeff * depths[b] - 2 * b > coeff * depths[a] - 2 * a:
                failures.append(
                    f"P2 seed={seed} k1={a} k2={b}: "
                    f"phi rose {coeff*depths[a]-2*a} -> {coeff*depths[b]-2*b}"
                )
                break

        # P3: the supply bound from every pd anchor to every later position.
        for k1 in pds:
            for k2 in range(k1, decidable):
                supply_rows += 1
                if 3 * depths[k2] > 3 * depths[k1] + slope * (k2 - k1):
                    failures.append(
                        f"P3 seed={seed} k1={k1} k2={k2}: "
                        f"3V={3*depths[k2]} > 3D+{slope}dt="
                        f"{3*depths[k1] + slope*(k2-k1)}"
                    )
                    break
            if failures:
                break
        if failures:
            break

    # P4: the pd-free stratum has no pd position in the decidable range, so
    # P1 excludes every member from the realizer slice.
    if not failures:
        for code in range(2**args.code_width):
            bits = tuple((code >> i) & 1 for i in range(args.code_width))
            depths = wb_depths(bits)
            decidable = len(depths) - (16 * 4 ** (args.code_width - 1) + 2)
            for k in range(max(decidable, 0)):
                stratum_rows += 1
                if is_pd(depths, k, coeff):
                    failures.append(f"P4 bits={bits} k={k}: unexpected pd position")
                    break
            if failures:
                break

    # P5/P6 on the same orbits: the run law and pd's backward propagation.
    if not failures:
        for seed in args.seeds:
            orbit, depths = orbit_depths(seed, args.steps)
            decidable = len(depths) - tail
            pds = {k for k in range(decidable) if is_pd(depths, k, coeff)}
            for k in range(len(depths) - 1):
                if orbit[k] % 2 == 1:  # a one-letter: the parity bit is odd
                    run_law_rows += 1
                    if depths[k] != depths[k + 1] + args.run_law_offset:
                        failures.append(
                            f"P5 seed={seed} k={k}: d(k)={depths[k]} != "
                            f"d(k+1)+{args.run_law_offset}={depths[k+1]+args.run_law_offset}"
                        )
                        break
            if failures:
                break
            for k in range(decidable - 1):
                if orbit[k] % 2 == 1 and (k + 1) in pds:
                    backprop_rows += 1
                    if k not in pds:
                        failures.append(
                            f"P6 seed={seed} k={k}: k+1 pd but k not pd"
                        )
                        break
            if failures:
                break

    lines = [
        "L601 CONVENTION-INERTNESS EXACT GATE",
        f"potential_coeff={coeff} ceiling_slope={slope} "
        f"run_law_offset={args.run_law_offset}",
        f"seeds={list(args.seeds)} steps={args.steps} tail={args.tail}",
        f"P1_recurrence_orbits={recurrence_rows}",
        f"P2_antitone_pd_pairs={antitone_rows}",
        f"P3_supply_bound_rows={supply_rows}",
        f"P4_stratum_positions={stratum_rows}",
        f"P5_run_law_rows={run_law_rows}",
        f"P6_backward_propagation_rows={backprop_rows}",
        "arithmetic=Python exact integers; no floating point",
        "scope=finite windows only; the quantified statements are the Lean pins",
    ]
    if failures:
        lines.extend(f"FAILURE={item}" for item in failures[:10])
        lines.append("RESULT=FAIL")
        return False, lines
    lines.append("RESULT=PASS")
    return True, lines


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "output" / "main.out",
    )
    parser.add_argument("--seeds", type=int, nargs="+", default=[7, 27, 97, 703, 27000])
    parser.add_argument("--steps", type=int, default=600)
    parser.add_argument("--tail", type=int, default=120)
    parser.add_argument("--max-gap", type=int, default=200)
    parser.add_argument("--code-width", type=int, default=4)
    parser.add_argument("--ceiling-slope", type=int, default=2)
    parser.add_argument("--potential-coeff", type=int, default=3)
    parser.add_argument("--run-law-offset", type=int, default=1)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    ok, lines = check(args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
