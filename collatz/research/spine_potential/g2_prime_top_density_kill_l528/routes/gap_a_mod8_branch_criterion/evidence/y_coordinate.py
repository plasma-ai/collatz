#!/usr/bin/env python3
"""Exact evidence for the (x+5)-coordinate depth-2 run law (125.1 CONVERGE).

Claims tested, exhaustively over a census of corner-confined chains:

  (Y1) every admitted depth-2 anchor has v2(X+5) >= 4;
  (Y2) the reset letter reads that valuation: r_K = 0 iff v2(X_K+5) >= 5;
  (Y3) on the r = 0 branch, Y = X+5 obeys Y' = 9Y/8 exactly, so
       v2(Y') = v2(Y) - 3;
  (Y4) hence a chain that stays in the corner never has v2(X_K+5) in {5,6},
       and the number of consecutive r = 0 returns out of X_K is exactly
       (v2(X_K+5) - 4)/3 -- so v2(X+5) = 1 (mod 3) at every depth-2 return
       anchor of a corner-confined chain;
  (Y5) on the r = 1 branch, Y' = (27Y + 48)/32.

Mutation teeth: the coordinate x+5 replaced by x-1 and by x+3; the modulus 3
replaced by 2; the run formula's divisor 3 replaced by 2.

Usage:  python3 y_coordinate.py [--limit 8388608] [--output PATH]
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent


def v2(n: int) -> int:
    assert n
    return (n & -n).bit_length() - 1


def corner_returns(X0: int, cap: int = 80) -> list[tuple[int, int]]:
    """Depth-2 return anchors (X_K, r_K) of the corner-confined chain from X0."""
    out: list[tuple[int, int]] = []
    X = X0
    for _ in range(cap):
        if X <= 0 or X % 16 != 11:
            break
        q = v2(3 * X - 1)
        if q < 4 or q % 2:
            break
        r, u = (q - 4) // 2, (3 * X - 1) >> q
        if u % 2 == 0 or u % 3 != 2:
            break
        demand = v2(1 + pow(3, r + 2) * u)
        if demand < 3 or demand % 2 == 0:
            break
        out.append((X, r))
        X = 1 + 2 * pow(3, r + 1) * u
    return out


def census(limit: int) -> dict[str, Any]:
    chains = anchors = edges = 0
    y1 = y2 = y3 = y5 = 0
    run_checks = 0
    forbidden_seen: dict[str, Any] | None = None      # v2(Y) in {5,6} then exit
    max_run = 0
    val_hist: dict[int, int] = {}
    teeth: dict[str, Any] = {"x_minus_1_does_not_read_the_run": None,
                             "x_plus_3_does_not_read_the_run": None,
                             "modulus_two_instead_of_three": None,
                             "run_divisor_two": None}
    # (X, v2(X-1), v2(X+3), run) of the first completed run of each length,
    # used to show the rival coordinates carry no run information.
    by_run: dict[int, tuple[int, int, int]] = {}

    for X0 in range(11, limit, 16):
        orb = corner_returns(X0)
        if not orb:
            continue
        chains += 1
        resets = [r for _, r in orb]
        for K, (X, r) in enumerate(orb):
            m = v2(X + 5)
            assert m >= 4                                   # (Y1)
            y1 += 1
            anchors += 1
            val_hist[m] = val_hist.get(m, 0) + 1
            assert (m >= 5) == (r == 0)                      # (Y2)
            y2 += 1
            if K + 1 < len(orb):
                Xn = orb[K + 1][0]
                edges += 1
                if r == 0:
                    assert Fraction(Xn + 5) == Fraction(9 * (X + 5), 8)  # (Y3)
                    assert v2(Xn + 5) == m - 3
                    assert m >= 7            # else the next anchor is inadmissible
                    y3 += 1
                elif r == 1:
                    assert Fraction(Xn + 5) == Fraction(27 * (X + 5) + 48, 32)
                    y5 += 1
                # (Y4) run law, only where the chain is long enough to witness it
                run = 0
                while K + run < len(orb) and resets[K + run] == 0:
                    run += 1
                if K + run < len(orb):       # the run is completed inside the chain
                    assert run == (m - 4) // 3, (X, m, run)
                    assert m % 3 == 1
                    run_checks += 1
                    max_run = max(max_run, run)
                    if teeth["run_divisor_two"] is None and run != (m - 4) // 2:
                        teeth["run_divisor_two"] = {"X": X, "v2_X_plus_5": m,
                                                    "true_run": run,
                                                    "mutated_run": (m - 4) // 2}
                    if teeth["modulus_two_instead_of_three"] is None and m % 2 != 1:
                        teeth["modulus_two_instead_of_three"] = {
                            "X": X, "v2_X_plus_5": m, "mod3": m % 3, "mod2": m % 2}
                    by_run.setdefault(run, (X, v2(X - 1), v2(X + 3)))
                    for rival, idx, name in (
                            ("v2_x_minus_1", 1, "x_minus_1_does_not_read_the_run"),
                            ("v2_x_plus_3", 2, "x_plus_3_does_not_read_the_run")):
                        if teeth[name] is not None:
                            continue
                        for other_run, row in by_run.items():
                            if other_run != run and row[idx] == by_run[run][idx]:
                                teeth[name] = {
                                    "coordinate": rival,
                                    "shared_valuation": row[idx],
                                    "anchor_a": by_run[run][0], "run_a": run,
                                    "anchor_b": row[0], "run_b": other_run}
                                break

    # (Y4)'s exclusion, exhaustively: EVERY admitted depth-2 anchor with
    # v2(X+5) in {5,6} has r = 0 and an inadmissible successor, so no confined
    # chain ever stands on one.
    forbidden_checked = 0
    for X in range(11, limit, 16):
        m = v2(X + 5)
        if m not in (5, 6):
            continue
        assert v2(3 * X - 1) == 4                    # r = 0 is forced
        nxt = (9 * X + 5) // 8
        assert (9 * X + 5) % 8 == 0
        assert v2(nxt + 5) == m - 3 and nxt % 16 != 11
        if forbidden_seen is None:
            forbidden_seen = {"X": X, "v2_X_plus_5": m, "successor": nxt,
                              "successor_mod_16": nxt % 16,
                              "v2_successor_plus_5": v2(nxt + 5)}
        forbidden_checked += 1

    assert y1 and y2 and y3 and y5 and run_checks and forbidden_checked
    assert forbidden_seen is not None
    assert all(v is not None for v in teeth.values())
    return {
        "limit": limit,
        "chains_walked": chains,
        "depth2_anchors": anchors,
        "return_edges": edges,
        "checks": {"Y1_v2_at_least_4": y1, "Y2_letter_reads_valuation": y2,
                   "Y3_zero_branch_transfer": y3, "Y5_one_branch_transfer": y5,
                   "Y4_run_law_and_mod3": run_checks},
        "max_completed_zero_run": max_run,
        "valuation_histogram": dict(sorted(val_hist.items())),
        "forbidden_valuation_anchors_checked": forbidden_checked,
        "forbidden_valuation_witness": forbidden_seen,
        "mutations_refuted": teeth,
        "pass": True,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=8_388_608)
    ap.add_argument("--output", type=Path, default=HERE / "y_coordinate.json")
    args = ap.parse_args()
    result = {
        "arithmetic": "exact Python integers and Fractions; no floating point",
        "claim": "v2(x+5) reads the depth-2 run length; confinement forces "
                 "v2(x+5) = 1 (mod 3) at every depth-2 return anchor",
        "census": census(args.limit),
        "pass": True,
    }
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")
    c = result["census"]
    print("Y-COORDINATE PASS: "
          f"{c['chains_walked']} corner chains under {c['limit']}, "
          f"{c['depth2_anchors']} depth-2 anchors, {c['return_edges']} return "
          f"edges; Y1/Y2/Y3/Y5 = {c['checks']['Y1_v2_at_least_4']}/"
          f"{c['checks']['Y2_letter_reads_valuation']}/"
          f"{c['checks']['Y3_zero_branch_transfer']}/"
          f"{c['checks']['Y5_one_branch_transfer']}; "
          f"{c['checks']['Y4_run_law_and_mod3']} completed-run instances obey "
          "run = (v2(X+5)-4)/3 and v2 = 1 (mod 3); "
          f"{c['forbidden_valuation_anchors_checked']} anchors with "
          "v2(X+5) in {5,6} all have inadmissible successors; "
          "4/4 mutations refuted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
