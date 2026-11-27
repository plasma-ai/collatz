---
name: theory/g0_cycles/L2974_depth_one_full_norm_cover/_refutation
desc: "Full phase-norm strictness can fail even for valid positive minimum-rooted depth-one profiles."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:00:00Z
---

# theory/g0_cycles/L2974_depth_one_full_norm_cover/_refutation

***

**Verification record.** Complete author-recorded refutation of the stated supplier with exact author evidence; no independent tier is claimed.

Use the exact retained profiles (A,K)=(149,94) and (485,306). Their complete defect sets and exponent words are in `assets/inputs.json`. The replay checks positivity, the minimum root, distinct shortcut labels, the profile formula, both seams and every actual-label coefficient of the phase identity. The one-sided record scan checks the gap-free totals.

Put b=max I and P=theta^(b+1)[1-sum_(r in I)(theta^(-r)-theta^(-r-1))]. The actual-label identity is P=2 theta^b(theta-1)(theta^A-3)G, giving N_(2,3)(Norm G)=core_6(N)/D for N=|Norm P|. It follows from the geometric sum and retains every factor; L2968 supplies the dyadic actual-label lift.

The exact resultants have respectively 183 and 855 bits, with v_2(N)=v_3(N)=0. Their D have 143 and 476 bits. The driver compares these integers directly and verifies N>D. Hence the full normalized norm exceeds one on each source. Any multiplier with field norm a two-three unit preserves this value and cannot repair exact strictness.

Selected balanced forms on each same source are strict; their complete masks, coefficients and q-clearings are checked. This refutes the stated full-norm cover, not every selected minor, and neither rational counterexample is a nontrivial ordinary Collatz cycle.

The [[research/g0_cycles/cyclic_lag_minors/selected_contexts/evidence/_index|portable driver]] reconstructs the stated finite inputs, native controls and clearing costs from the tree.
