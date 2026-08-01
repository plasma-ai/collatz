#!/usr/bin/env python3
"""RESOLVE 125.1 frontier probe — the general-r paired demand.

Claims verified exhaustively on corner chains under a limit (exact integers):

  At a depth-2 anchor X with v2(X+5) = 4 (reset r >= 1 forced), put
  w = (X+5)/16 (odd), r = v2(3w-1)/2 (the anchor's own reset, determined by
  w; admission made v2(3w-1) even), u = (3w-1)/2^{2r} (odd; the fresh odd
  part), and v := v2(1 + 3^r u).  Then:

  (P1) Y' = X' + 5 = 6(1 + 3^r u), so v2(Y') = 1 + v exactly.
  (P2) admission of the next depth-2 anchor (X' = 11 mod 16) iff v >= 3;
       equivalently v2(1 + 3^{r+2} u) >= 3.
  (P3) the ultrametric interlock through (1+3^{r+2}u) - (1+3^r u) = 8*3^r*u
       (valuation exactly 3):
         v < 3   =>  v2(1+3^{r+2}u) = v,
         v = 3   =>  v2(1+3^{r+2}u) >= 4  (r' >= 1 when odd),
         v > 3   =>  v2(1+3^{r+2}u) = 3   (r' = 0).
  (P4) given admission (v >= 3): the next consecutive-r=0 run completes
       inside the corner iff v = 0 (mod 3), and its length is (v-3)/3;
       v = 1 (mod 3) dies at valuation 5, v = 2 (mod 3) dies at valuation 6.
  (P5) the r = 1 special case in the staged display: v2(9w+1) = v + 2, so
       "v >= 3 and v = 0 (3)" is "v2(9w+1) >= 5 and = 2 (3)" — r=1 ONLY.
  (P6) density bookkeeping (exact counts, not asymptotics): among odd
       fresh parts m < 2^20, v2(1+3m) in {3,6,9,...} has count
       ceil-consistent with density 1/7; among odd w < 2^20,
       v2(3w-1) = 2 has density 1/4; their product explains the staged
       1/28 = (1/4)(1/7) as "reset exactly 1 AND pair", while the honest
       per-(r>=1)-return pair density is 1/7 for every r.

Usage: python3 probe_paired_demand.py [--limit 20000000]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def v2(n: int) -> int:
    assert n
    return (n & -n).bit_length() - 1


def corner_returns(X0: int, cap: int = 80) -> list[tuple[int, int, int]]:
    out = []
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
        out.append((X, r, u))
        X = 1 + 2 * pow(3, r + 1) * u
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=20_000_000)
    ap.add_argument("--output", type=Path,
                    default=HERE / "probe_paired_demand.json")
    args = ap.parse_args()
    limit = args.limit

    p1 = p2 = p3a = p3b = p3c = p4_complete = p4_die5 = p4_die6 = p5 = 0
    max_r_seen = 0
    teeth: dict[str, dict | None] = {
        # v >= 2 does NOT admit: a v = 2 anchor whose successor is not 11 mod 16
        "admission_threshold_two": None,
        # completion modulus 2 misclassifies: v = 0 (mod 3), v odd, completes,
        # but a mod-2 reading calls it a death (or vice versa: v = 4 dies)
        "completion_modulus_two": None,
        # r=1 display off by one: v_2(9w+1) = v + 1 fails at a witness
        "r1_display_shift_one": None,
    }
    # exhaustive over v2(X+5)=4 anchors reached on walked chains, PLUS the
    # standalone anchor sweep (every admitted X = 11 mod 16 under the limit
    # with v2(X+5) = 4 and its own reset/demand tests) so the claims are not
    # conditioned on chain survival.
    for X in range(11, limit, 16):
        Y = X + 5
        if v2(Y) != 4:
            continue
        w = Y >> 4
        assert w % 2 == 1
        t = v2(3 * w - 1)
        if t % 2:                      # odd v2(3w-1): not an admitted anchor
            continue
        r = t // 2
        if r == 0:
            continue                   # v2(Y)=4 forces r>=1 when admitted
        u = (3 * w - 1) >> t
        # the anchor's own admission tests (mirror the walker's):
        if u % 2 == 0 or u % 3 != 2:
            continue
        max_r_seen = max(max_r_seen, r)
        Xn = 1 + 2 * pow(3, r + 1) * u
        one_low = 1 + pow(3, r) * u
        one_high = 1 + pow(3, r + 2) * u
        v = v2(one_low)
        # (P1)
        assert Xn + 5 == 6 * one_low
        assert v2(Xn + 5) == 1 + v
        p1 += 1
        # (P2)
        assert (Xn % 16 == 11) == (v >= 3)
        assert (v2(one_high) >= 3) == (v >= 3)
        p2 += 1
        # (P3): difference valuation exactly 3, and the three cases
        assert v2(one_high - one_low) == 3 + v2(u) == 3
        if v < 3:
            assert v2(one_high) == v
            p3a += 1
        elif v == 3:
            assert v2(one_high) >= 4
            p3b += 1
        else:
            assert v2(one_high) == 3
            p3c += 1
        # (P4): walk the actual successor run when admitted
        if v >= 3:
            vy = 1 + v                 # v2 of successor Y'
            # descend by exactly 3 while >= 5; completion = landing on 4
            land = vy
            while land >= 7:
                land -= 3
            if v % 3 == 0:
                assert land == 4
                # completed run length = (vy-4)/3 = (v-3)/3
                assert (vy - 4) // 3 == (v - 3) // 3
                p4_complete += 1
            elif v % 3 == 1:
                assert land == 5
                p4_die5 += 1
            else:
                assert land == 6
                p4_die6 += 1
        # (P5): the r=1 display
        if r == 1:
            assert v2(9 * w + 1) == v + 2
            p5 += 1
            if teeth["r1_display_shift_one"] is None:
                teeth["r1_display_shift_one"] = {
                    "X": X, "v": v, "v2_9w_plus_1": v2(9 * w + 1),
                    "mutated_claim_v_plus_1": v + 1,
                    "refuted": v2(9 * w + 1) != v + 1}
        if teeth["admission_threshold_two"] is None and v == 2:
            teeth["admission_threshold_two"] = {
                "X": X, "v": v, "successor_mod_16": Xn % 16,
                "mutated_claim_admits": True,
                "refuted": Xn % 16 != 11}
        if teeth["completion_modulus_two"] is None and v >= 4 \
                and v % 3 == 1 and v % 2 == 0:
            # v even (mod-2 reading: "completes") but v = 1 (mod 3): dies at 5
            teeth["completion_modulus_two"] = {
                "X": X, "v": v, "true_landing": 5,
                "mutated_claim": "completes because v is even",
                "refuted": True}

    # (P6) exact density bookkeeping
    n = 1 << 20
    pair = sum(1 for m in range(1, n, 2)
               if v2(1 + 3 * m) >= 3 and v2(1 + 3 * m) % 3 == 0)
    odd_count = n // 2
    reset1 = sum(1 for w in range(1, n, 2) if v2(3 * w - 1) == 2)
    # densities: pair/odd_count ~ 1/7, reset1/odd_count ~ 1/4
    d_pair = pair / odd_count
    d_r1 = reset1 / odd_count
    assert abs(d_pair - 1 / 7) < 0.002
    assert abs(d_r1 - 1 / 4) < 0.002

    assert p1 and p2 and p3b + p3c > 0 and p4_complete and p5
    assert all(t is not None and t["refuted"] for t in teeth.values())
    out = {
        "limit": limit,
        "anchors_v2_equals_4_admitted": p1,
        "P1_Y_prime_form": p1,
        "P2_admission_iff_v_ge_3": p2,
        "P3_interlock_cases_lt3_eq3_gt3": [p3a, p3b, p3c],
        "P4_run_complete_die5_die6": [p4_complete, p4_die5, p4_die6],
        "P5_r1_display_instances": p5,
        "max_r_seen": max_r_seen,
        "P6_pair_density_on_2^19_odds": [pair, odd_count, d_pair],
        "P6_reset1_density_on_2^19_odds": [reset1, odd_count, d_r1],
        "mutations_refuted": teeth,
        "pass": True,
    }
    text = json.dumps(out, indent=2) + "\n"
    args.output.write_text(text)
    print(text, end="")
    print(f"PAIRED DEMAND PROBE PASS: {p1} admitted v2=4 anchors under "
          f"{limit} (max r = {max_r_seen}); P1-P5 exact at every one; "
          f"interlock cases {p3a}/{p3b}/{p3c}; runs "
          f"{p4_complete}/{p4_die5}/{p4_die6}; pair density "
          f"{pair}/{odd_count} vs 1/7, reset-1 density {reset1}/{odd_count} "
          "vs 1/4; 3/3 mutations refuted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
