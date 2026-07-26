---
name: wall/wallb/excursion/L333_consumption_battery/evidence/verify
desc: |
  Second-route checks for L333 from the wall steward's adversarial
  adjudication: leg A reproduces the battery core with fresh
  machinery (P1-P4, N1, cleaning shifts); leg B (original design)
  executes the
  formerly dead swapped-slope BFS comparison (fails at every r <= 8
  both signs -- verdict robust) and computes the break-at-22
  constant in place (first break exactly at r = 22). Exit 0 =
  confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:22:46Z
---

# wall/wallb/excursion/L333_consumption_battery/evidence/verify

[[wall/wallb/excursion/L333_consumption_battery/evidence/_index|..]]

[[wall/wallb/excursion/L333_consumption_battery/evidence/verify/leg_a_battery_reproduction.py|leg_a_battery_reproduction.py]]:
independent battery reproduction: own backward BFS, forward letter reader, chain
enumerator, shortcut map; P1-P4, N1, cleaning shifts; ~2 s.

[[wall/wallb/excursion/L333_consumption_battery/evidence/verify/leg_b_p1_short_circuit_and_break22.py|leg_b_p1_short_circuit_and_break22.py]]:
original design: the swapped-slope diagonal comparison actually executed (fails
every r <= 8 both signs), source pin on the repaired diagonals-first p1_law, and
the break-at-22 ladder (B_1^+(22) = 43 < 44, B_1^-(r) = r); ~40 s.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L333 and confirmed both handoff concerns (the P1
swapped-read BFS short-circuit -- a dead code path whose verdict is
ROBUST once executed -- and the unchecked break-at-22 import,
VERIFIED TRUE in-corpus). The routed repairs are folded into the
committed evidence (p1_law runs its diagonals before the identity
guard; the Q6b break ladder), and leg B's source pin was
re-adjudicated to hold the repaired order. Committed here verbatim
(modulo that re-adjudication), runnable, stdlib-only.

**What they check.** `leg_a_battery_reproduction.py` -- P1 loop
identity + swapped failures + fresh BFS diagonals r <= 8 both
signs; P2's W1 clauses on the full forward sweep + both pole
witnesses; P3 fixed point, the 12-step anchor self-ride, the
backward letter-1 ray with its mod-3 death; P4's three displays on
every enumerated chain + transport and own-shift witnesses + B = 1
sharpness; N1 bijection mod 2^k, k <= 10; the cleaning-shift table.
`leg_b_p1_short_circuit_and_break22.py` -- B_1^c(r) equals the
true-read slope and differs from the swapped-read slope at EVERY
r <= 8, both signs; the p1_law source pin (diagonals before guard);
B_1^-(r) = r for all r (one-line argument + BFS to 12);
B_1^+(r) = 2r at r <= 21 and B_1^+(22) = 43 < 44.

**Runtime.** ~2 s (leg A) + ~40 s (leg B, the r <= 22 BFS ladder);
no flags.
