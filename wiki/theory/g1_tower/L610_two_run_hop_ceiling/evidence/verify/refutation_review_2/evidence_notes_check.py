#!/usr/bin/env python3
"""Audit of reproducibility notes and harness legs in L610's evidence programs.

Reviewer leg (refutation charge), written in a fresh context on 2026-11-11 (UTC).
Audited paths, as frozen 2026-11-11 (the files as they stood at 00:20:14Z):
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index.md
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/main.py
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py

It imports the author's programs READ-ONLY (bytecode writing disabled, no
function that writes output is called) and checks four notes:
  1. index: the K/1000 mutation in main.py is "a test that fails with K
     unchanged" -- reproduce that the unmutated test does fail;
  2. index: two_run_sweep.py checks "all 695,100 hops with m' <= 31" --
     count how many DISTINCT hops (distinct source anchors) these are;
  3. two_run_sweep.py's carry-sign mutation is an algebraic identity
     (mutated source = source - 2 on every hop), so it has no failing input;
  4. main.py's realized-hop mutation (ceiling = largest realized d - 1) is
     detected for every nonempty realized set, so it has no failing input.
Items 3 and 4 are decoration findings: PASS means the identity was confirmed.

All decisions are exact (int / fractions.Fraction).  Exit 1 on any failure.

Rerun (from this folder, with the evidence directory as the argument):
  nice -n 10 python3 -B evidence_notes_check.py \
      ../subject/wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence
  (once filed under evidence/verify/<this folder>/, pass ../.. instead)
Inputs: the evidence directory (read only).
Expected runtime: under a minute.
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from fractions import Fraction  # noqa: E402
from pathlib import Path  # noqa: E402

if len(sys.argv) != 2:
    sys.exit(__doc__)
EVIDENCE = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(EVIDENCE))
import main as M  # noqa: E402
import two_run_sweep as S  # noqa: E402

CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, note: str = "") -> None:
    CHECKS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   [{note}]" if note else ""))


# 1. the K/1000 mutation's teeth
lam_lo, _ = M.lam_bounds(3)
cross = M.true_crossover(3)
t = Fraction(cross + 1)
check("index_note_K_over_1000_test_fails_with_K_unchanged",
      not (t * M.LN3HI < M.envelope_lo(t, lam_lo)),
      f"unmutated crossover at M=3: {cross}")

# 2-3. distinct hops in the sweep's eligible set; carry-sign mutation identity
seeds, _ = S.corpus_seeds(100_000)
occurrences, distinct = 0, set()
identity_everywhere = True
for seed in seeds:
    x, _ = S.first_anchor(seed)
    while x != 1:
        xp, d, m, g, dp, mp, _ = S.anchor_hop(x)
        if mp <= 31:
            occurrences += 1
            distinct.add(x)
            source = 3 ** d * m
            mutated = 2 ** g * (mp * 2 ** dp - 1) - 1
            identity_everywhere &= mutated == source - 2
        x = xp
check("index_note_695100_occurrences_reproduced", occurrences == 695_100)
check("effective_sample_distinct_eligible_hops_is_860", len(distinct) == 860,
      f"{occurrences} occurrences of {len(distinct)} distinct hops")
check("decoration_carry_sign_mutation_is_identity_source_minus_2",
      identity_everywhere)

# 4. main.py's realized-hop mutation is detected for any nonempty realized set
ok = all(not M.ceiling_respected(r, Fraction(max(r) - 1))
         for r in ([1], [1, 6], [2, 3, 5], list(range(1, 50))))
check("decoration_realized_hop_mutation_always_detected", ok)

failed = [n for n, ok in CHECKS if not ok]
print(f"\n{len(CHECKS) - len(failed)}/{len(CHECKS)} checks pass")
print("RESULT", "PASS" if not failed else "FAIL: " + ", ".join(failed))
sys.exit(0 if not failed else 1)
