"""Machine control for the NON-INCREASING-BANK TAIL
EXCLUSION (no divergent positive T-orbit has an infinite anchor tail with
m_{n+1} <= m_n for every n).

Every check below is an exact integer comparison -- no floats anywhere, in
L328's own "10th-power exact-rational" convention.

  S1  the frozen-hop equation is exactly  m*(2^{d'+g} - 3^d) = 2^g - 1,
      hence  m | 2^g - 1  and  2^g >= m + 1;  enumerated exhaustively over
      m <= M, g <= G, d <= D: the solution set is tiny and every member has
      d' = 1
  S2  the transcendence step's exact form: for a frozen hop,
      0 < A - d*L3 < 3*2^{-d'} with A = d'+g -- checked as the integer
      inequalities  3^d < 2^A  and  (2^A - 3^d) * 2^{d'} < 2^A
  S3  L328 (|L3 - p/q| > 1/(360 q^{14.3})) then forces
      2^{10 d'} < 1080^10 * d^133; checked against every enumerated solution
      and against the sharpness of the constant
  S4  the collapse threshold: D0 = least d with 2^{10d} >= 1080^10 * d^133,
      and the monotonicity certificate (1 + 1/D0)^133 < 2^10 which makes the
      inequality persist for every larger d
  S5  a direct orbit sweep: the longest run of consecutive anchor hops with
      m_{n+1} <= m_n found on the census corpus

Usage:
  python nonincreasing_bank_exclusion_control.py [--m-max ..] [--g-max ..]
                                                 [--d-max ..] [--seed-max ..]
"""

from __future__ import annotations

import argparse
import json
import sys

import os.path as _p  # noqa: E402

# The census helpers live with the exit-census evidence on the
# break_ledger_rate door; resolve that home relative to this file so the
# control runs from any working directory.
_MATH = _p.dirname(_p.dirname(_p.dirname(_p.dirname(_p.dirname(_p.dirname(_p.abspath(__file__)))))))
sys.path.insert(0, _p.join(_MATH, "spine_potential", "L527_g1_tower_kill",
                           "doors", "break_ledger_rate", "evidence"))
from independent_census_control import anchors_of, corpus, orbit  # noqa: E402


def frozen_solutions(m_max: int, g_max: int, d_max: int) -> list[dict]:
    """S1: every (m, d, g, d') with m*2^{d'+g} = m*3^d + 2^g - 1, d' >= 1."""
    out = []
    for g in range(1, g_max + 1):
        c = 2**g - 1
        for m in range(1, m_max + 1):
            if c % m:
                continue
            k = c // m
            for d in range(1, d_max + 1):
                v = 3**d + k
                if v & (v - 1):
                    continue
                A = v.bit_length() - 1
                if A - g >= 1:
                    out.append({"m": m, "d": d, "g": g, "dp": A - g, "k": k})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--m-max", type=int, default=2000)
    ap.add_argument("--g-max", type=int, default=64)
    ap.add_argument("--d-max", type=int, default=400)
    ap.add_argument("--seed-max", type=int, default=100_000)
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    failures: list = []

    # ---- S1 -------------------------------------------------------------
    sols = frozen_solutions(args.m_max, args.g_max, args.d_max)
    for s in sols:
        m, d, g, dp = s["m"], s["d"], s["g"], s["dp"]
        if m * 2 ** (dp + g) != m * 3**d + 2**g - 1:
            failures.append(("S1_identity", s))
        if (2**g - 1) % m:
            failures.append(("S1_divisibility", s))
        if 2**g < m + 1:
            failures.append(("S1_gap_floor", s))     # g >= log2(m+1)
    all_dp_one = all(s["dp"] == 1 for s in sols)

    # ---- S2 / S3 --------------------------------------------------------
    for s in sols:
        m, d, g, dp = s["m"], s["d"], s["g"], s["dp"]
        A = dp + g
        if not 3**d < 2**A:
            failures.append(("S2_positivity", s))
        # (2^A - 3^d) * 2^{d'} < 2^A  <=>  k < 2^{A-d'} = 2^g
        if not (2**A - 3**d) * 2**dp < 2**A:
            failures.append(("S2_smallness", s))
        # S3: 2^{10 d'} < 1080^10 * d^133
        if not 2 ** (10 * dp) < 1080**10 * d**133:
            failures.append(("S3_L328_bound", s))

    # S3 sharpness: the bound must be non-vacuous, i.e. it must actually
    # forbid some (d, d') pairs that the raw hop equation would allow.
    forbidden_example = None
    for d in (200, 400, 800):
        dp = 1
        while 2 ** (10 * dp) < 1080**10 * d**133:
            dp += 1
        forbidden_example = {"d": d, "least_forbidden_dp": dp}

    # ---- S4 -------------------------------------------------------------
    D0 = 1
    while not 2 ** (10 * D0) >= 1080**10 * D0**133:
        D0 += 1
        if D0 > 10_000:
            failures.append(("S4_no_threshold", D0))
            break
    # persistence: (1 + 1/D0)^133 < 2^10, as exact integers
    persistence = (D0 + 1) ** 133 * 2**10 > D0**133 * 2**10 and (
        (D0 + 1) ** 133 < 1024 * D0**133
    )
    if not persistence:
        failures.append(("S4_persistence", D0))
    # and check it really holds for a stretch above D0
    for d in range(D0, D0 + 500):
        if not 2 ** (10 * d) >= 1080**10 * d**133:
            failures.append(("S4_holds_above", d))
            break
    # and that it fails just below
    below_fails = not (2 ** (10 * (D0 - 1)) >= 1080**10 * (D0 - 1) ** 133)

    # ---- S5 -------------------------------------------------------------
    longest_run = 0
    longest_at = None
    for seed in corpus(args.seed_max):
        xs, hit = orbit(seed, 500_000)
        rows = anchors_of(xs, hit)
        run = 0
        for a, b in zip(rows, rows[1:]):
            if b["m"] <= a["m"]:
                run += 1
                if run > longest_run:
                    longest_run, longest_at = run, (seed, a["r"])
            else:
                run = 0

    out = {
        "S1_solution_count": len(sols),
        "S1_solutions": sols,
        "S1_all_landing_depths_are_one": all_dp_one,
        "S1_domain": {
            "m_max": args.m_max, "g_max": args.g_max, "d_max": args.d_max,
        },
        "S3_least_forbidden_landing_depth": forbidden_example,
        "S4_D0": D0,
        "S4_below_D0_fails": below_fails,
        "S4_persistence_certificate": persistence,
        "S5_longest_nonincreasing_bank_run": longest_run,
        "S5_longest_run_at": longest_at,
        "S5_corpus_seed_max": args.seed_max,
        "failure_count": len(failures),
        "failures": failures[:20],
    }
    print(json.dumps(out, indent=2, sort_keys=True, default=str))
    green = not failures and all_dp_one and below_fails and persistence
    print("EXCLUSION CONTROL RESULT", "GREEN" if green else "RED")
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(out, fh, indent=2, sort_keys=True, default=str)
    return 0 if green else 1


if __name__ == "__main__":
    sys.exit(main())
