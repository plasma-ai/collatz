---
name: theory/g1_tower/L3684_proportional_gap_full_content_certificate
desc: "Full odd content preserves exact integer escape and pays back the common multiplier divisor."
tags: []
sources: []
id: L3684
statement: "For an actual nonzero source form Q_U=c1 x-c0 with v2(Q_U(rho))>=K, v3(c1)>=e and real slope error at most kappa||u||_1, let C be the odd part of gcd(c1,c0), with vp(0)=infinity. Either v3(c0)<e or the real guard |c1|>kappa||u||_1 at eta=1 (2kappa at eta=-1) excludes positive integer roots. Every positive integer M realizing the fixed tape then satisfies log2 M>=K-log2((|c1|+|c0|)/C), with C>=3^min(v3(c0),e). Further common two-content decreases value and height equally."
status: proved
tier: 0
lean: Collatz.L3684.claim
depends_on:
- L3650
- L3663
- L3667
- L3668
- L3682
created: '2026-10-28T00:40:00Z'
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3684_proportional_gap_full_content_certificate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_proof|_proof]]: Full odd content preserves exact integer escape and pays back the common multiplier divisor. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The proof establishes the stated
interfaces or obstruction only. No independent verification or tape
exclusion is claimed. The declaration named in the `lean:` field,
`Collatz.L3684.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); the Lean
proof uses the Lean proofs of L3650 and L3682. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded.

[[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_proof|The proof records all hypotheses and the remaining limitations]].

**Dependencies.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]], [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]], [[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668]], [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682]]. The proof identifies their roles.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] supplements the mathematical argument; it proves no cofinal estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/fixed_window|The fixed-window construction uses this criterion after exact null-space rounding]]. Cofinal existence of certificates with unbounded margin remains open.
