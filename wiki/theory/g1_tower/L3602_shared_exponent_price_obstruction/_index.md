---
name: theory/g1_tower/L3602_shared_exponent_price_obstruction
desc: The temporal mean of longest binary-run energy diverges at each fixed odd bank, ruling out a constant shared price for accumulating all multiplication epochs.
tags: []
sources: []
id: L3602
statement: |
  Let M be a fixed positive odd integer, let s>=0 be an integer, and
  let w_r>=0 with w_1=1. If ell_r(z) are the lengths of the binary
  one-runs of z>=0 in decreasing order, padded with zeros, put
  E_(w,s)(z)=sum_r w_r(ell_r(z)-s)_+. Then
  (1/A) sum_(a=0..A-1) E_(w,s)(3^a M-1) tends to positive infinity
  as the positive integer A tends to infinity. Consequently, for every
  finite real p, sup_(A>=1)[sum_(a=0..A-1) E_(w,s)(3^a M-1)-p*A]
  is infinite. This includes the longest-run statistic w=(1,0,0,...),
  constant weights, and the vanishing rank weights of L3600. It does
  not assert divergence of the individually priced supremum in L3600.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# theory/g1_tower/L3602_shared_exponent_price_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3602_shared_exponent_price_obstruction/_proof|_proof]]: Uniform higher bits over each complete dyadic multiplication period force an arbitrarily large mean longest-run energy.

[[theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence/_index|evidence/]]: Exact multiplication periods check higher-bit uniformity and long-window counts for fixed banks one and seven.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary periodicity argument at one fixed positive integer. No
Diophantine approximation theorem or asymptotic digit distribution of a
single large power is assumed.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|record
transport argument]] cannot repair repeated cumulative exponent charges by
collecting the energy from every exponent and paying only its final exponent.
Even collecting just the longest run at each exponent has infinite resource.
Selection constraints between epochs are outside this statement.

The result is consistent with
[[theory/g1_tower/L3600_vanishing_rank_energy/_index|L3600's finite
individually priced envelopes]]: an unbounded temporal mean can grow
sublinearly in the exponent. These are different constructions.

**How to verify.** Read the proof and run the
[[theory/g1_tower/L3602_shared_exponent_price_obstruction/evidence/_index|exact
periodic-window checks]]. The infinite statement follows from the proof,
not from the finite exponent period in the check.

## Roadmap

The stated obstruction is proved at author standing. It excludes the
unrestricted shared-price repair in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|whole-L527
energy sketch]], and supplies no bound for a packing restricted by actual
orbit ancestry.
