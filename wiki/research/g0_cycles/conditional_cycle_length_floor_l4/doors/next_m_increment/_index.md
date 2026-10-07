---
name: research/g0_cycles/conditional_cycle_length_floor_l4/doors/next_m_increment
desc: |
  Door (walled at current floors): push m >= 92 to m >= 93 by
  re-running the per-m iteration at the raised floor. The re-run was
  performed and the iteration stalls at m = 92 even at
  X_0 = 2^71 - 1, a factor ~1.7 below the Simons--de Weger ceiling;
  the walling claim is L119, the Hercher ladder stall. Reopening
  requires floor growth of verification-record scale.
tags: []
sources: []
status: walled
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T20:58:49Z
---

# research/g0_cycles/conditional_cycle_length_floor_l4/doors/next_m_increment

[[research/g0_cycles/conditional_cycle_length_floor_l4/doors/_index|..]]

***

**Status: walled** (by a proved computation, tier 0:
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119, the Hercher ladder
stall]] — a certified exact-arithmetic re-run).

**The question.** m ≥ 92 (no m-cycle with m ≤ 91 local minima) is
unconditional at the published floor. Does the raised Barina floor
2^71 make m ≥ 93 free? The push looked plausible: Hercher's final
iterate at m ≤ 91 reached K > 7.94·10^21, an order of magnitude above
the m = 92 target ceiling ≈ 3.43·10^20.

**The wall.** The re-run of the Theorem-23 machinery (Theorem 21 +
Lemma-22 continued-fraction steps; Corollary 19, computed alongside,
never beats the Theorem-21 width) in
certified exact arithmetic at X_0 = 2^71 − 1 stalls at m = 92: the
iteration fixpoints at K ≈ 2.056·10^20, a factor ≈ 1.7 below the
Simons–de Weger ceiling 1.4784·92·δ^92 ≈ 3.43·10^20 it would need to
beat. The raised floor yields no new per-m exclusion; the published
frontier m ≤ 91 is the mechanism's exact stall boundary, one
continued-fraction cell of log_2 3 short at m = 92.

**What reopening requires.** The stall analysis quantifies the rescue: the
floor must grow at verification-record scale (the ladder clears m = 92,
giving m >= 93, only at a floor X_0 in (2^73 - 1, 2^74 - 1], i.e. a
verification sweep of record-setting scale), or the m-exclusion must come from an
input the per-m family does not contain — the same missing
inequality named by the uniform-in-m analyses. Within the published
mechanism at current floors, this door cannot work.
