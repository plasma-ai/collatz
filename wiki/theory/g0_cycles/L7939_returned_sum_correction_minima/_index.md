---
name: theory/g0_cycles/L7939_returned_sum_correction_minima
desc: "Exact native and scheduled controls separate conservative splitting from unrestricted phase corrections."
tags: []
sources: []
id: L7939
statement: |
  For each forcing d and primitive source word e below, use the normalized
  source sum S and exponent alpha, and minimize max_i |R_i+C_i-S_i|
  over all positive ordinary periodic literal-forcing-d rows R,C at alpha.
  The exact minima are 787,8357,41457625 respectively for
  d=2617,e=(3,1,1,2,1,2,1,3,2,3,1,3,1,1,1,1,2,1);
  d=5063,e=(1,1,1,1,1,5,1,1,1,3,1,1,2,4);
  d=4371895,e=(3,2,1,4,1,1,1,1,6,1,2,3,1,1,1,1,3,1).
  For d=1, multipliers (9,1,3,3,3) repeated, and source word
  e=(1,1,1,1,2,2,3,1,3,1), the exact minimum is 13.
  Each minimum has a unique unordered minimizing pair, including all
  dyadic scales. None of these sources admits a periodic split of S+d*k
  for any integer k. The scheduled source has both integral modes and
  literal forcing one, but does not have constant multiplier 3.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# theory/g0_cycles/L7939_returned_sum_correction_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7939_returned_sum_correction_minima/_proof|_proof]]: Exact native and scheduled controls separate conservative splitting from unrestricted phase corrections.

***

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/sum_repairs|explicit repairs]] succeed in inhabited
cells where conservative and constant-shift constructors fail. Bounds
and exhaustive reductions are stated in the proof, with exact inputs
retained by path. These are controls for the open construction, not
counterexamples to its full constant-3 unit antecedent.

**How to verify.** Read the [proof](_proof.md) and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]].

**Standing.** Complete author-recorded argument and exact finite checks, tier 0; no independent review. The scoped ordinary unit supplier remains open.

## Roadmap

The stated result has no remaining proof obligation. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|joint-return construction]] still needs a source-conditioned ordinary unit target; this result settles only the displayed repair or relaxation.
