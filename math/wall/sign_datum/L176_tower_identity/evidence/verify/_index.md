---
name: wall/sign_datum/L176_tower_identity/evidence/verify
desc: |
  Independent second verification route for L176: a blind
  reimplementation of the rig from the statement alone -- backward
  tree, closed-sum channel, channel recursion, tower identity,
  pullback equivalence on (i0, b0) grids, and the raw
  face-discrepancy A recomputed from chain values -- swept over
  990,551 nodes, both signs, in-fence and deliberately past the
  statement's fences, zero failures. Shares no code with main.py;
  same law (deterministic, exact arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T04:15:00Z
updated: 2026-07-24T04:15:00Z
---

# wall/sign_datum/L176_tower_identity/evidence/verify

[[wall/sign_datum/L176_tower_identity/evidence/_index|..]]

[[wall/sign_datum/L176_tower_identity/evidence/verify/main.py|main.py]]:
Blind re-enumeration of the whole rig from the statement alone,
sharing no code with the main suite: at every node of both-sign
backward trees it checks, in exact integers, the tower identity,
closed-sum vs recursion channel agreement, the pullback equivalence
over an (i0, b0) grid, and the raw face discrepancy A recomputed
from chain values. Sweeps in-fence and deliberately past the
statement's fences; `--quick` trims to depth 4, letters <= 6, roots
under 60.

***

`main.py` preserves the verification campaign's surviving attack
leg runnable, adopted under the anatomy's second-route provision: a
blind reimplementation of the whole rig from the statement alone --
the backward tree (children of odd v are the odd positive
(2^s v - c)/3), the closed-sum channel R(w), the recursion
R_j = 2^{s_j} R_{j-1} + 3^{j-1}, the tower identity
3^r v_r = 2^E N - c R(w), the pullback equivalence over an
(i0, b0) grid, and the face discrepancy
A := 2^{i0+E} N - 2^{i0} 3^r v_r recomputed raw from chain values
and demanded equal to c 2^{i0} R(w). It sweeps 990,551 nodes at
both signs: in-fence (odd roots < 200, depth 5, letters <= 12) and
deliberately PAST the statement's fences (roots {11, 13, 121, 331,
999}, depth 7, letters <= 14, wider cut grids). Its grid coverage
is what makes the pullback tower-inflation mutant detectable at all
(the main suite's witness-only checks cannot see it -- see the
disclosure on the evidence page). Run it exactly like a main
evidence leg: `--quick` (~0.04 s) or full (~51 s); exit 0 = green.
It is a frozen verification record, not a continuously gated
check: the per-commit batteries run the claim's primary `main.py`
only, and this leg re-runs at the ceremonies that touch the claim.
