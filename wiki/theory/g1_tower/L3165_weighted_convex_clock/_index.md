---
name: theory/g1_tower/L3165_weighted_convex_clock
desc: |
  Exact value, Hasse-jet, and primitive dyadic accounting for convexly weighted determinants on arbitrary reset tapes.
tags: []
sources: []
id: L3165
statement: |
  For any infinite positive-depth, positive-gap reset tape, let S,T,E be its
  original-bank coordinates, L_j(X)=3^S_j X+E_j, and rho its compatible
  dyadic bank. For n>=2 and any strictly convex integer clock W on 0..2n-2,
  F_W=det(2^(W_(i+j)-T_(i+j)) L_(i+j)) satisfies
  v2(F_W(rho))=nW_(n-1). Its ell-th Hasse coefficient at rho has valuation
  at least nW_(n-1)-ell*T_(2n-2). If Z=W-T is also strictly convex,
  F_W has degree n and coefficient valuation nZ_(n-1), so its fully
  primitive integer normalization has exact value precision nT_(n-1).
  Both convexities can always be arranged on a finite prefix. These facts
  do not assert small primitive height or nonvanishing of lattice combinations.
status: proved
tier: 0
lean: Collatz.L3165.claim
depends_on: [L3162]
created: 2026-10-26T12:10:00Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L3165_weighted_convex_clock

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3165_weighted_convex_clock/_proof|_proof]]: Convex assignment gives exact evaluation and Hasse divisibility, with the complete original-prefix normalization.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) is not independently reviewed. The declaration named in the `lean:` field, `Collatz.L3165.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded.

**Dependency roles.** [[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162 supplies the exact original-bank coordinates and compatible dyadic tail]]. The determinant and Hasse arguments are proved here for arbitrary tapes, including shallow bursts. The Lean proof uses L3162 for the coordinates `S`, `T`, `E`, the dyadic bank `rho` and the exact valuations `v2(3^S_j rho+E_j)=T_j`.

**How to verify.** Read the proof and run the [[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/evidence/_index|shared exact evidence]] from the repository root as documented there. Finite checks do not prove an asymptotic supplier.

## Roadmap

The interface is proved at author standing. Useful primitive heights and root escape remain inputs to the [[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/_index|whole-target sketch and remaining suppliers]]. The ordinary cost of choosing the clock is quantified on the binary calibration in [[theory/g1_tower/L3166_binary_h1_content_norm/_index|L3166]].
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports on the chain determinant has a windowed form of this evaluation, which reads L hops beyond each anchor and needs no convexity]];
it is a report there, not derived, and no outside reader has read it.
