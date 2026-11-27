---
name: theory/models_computation/L9569_full_binary_scalar_cover
desc: "Every rational scalar enclosure of the full native binary prefix and real-tail language costs at least 2/243; the bound is attained at every positive depth."
tags: []
sources: []
id: L9569
statement: |
  Put p=243, q=128 and R=p-q. For integers k>=1 and u>=1, let v_i be
  the residue u q^(i-k)/p^(i+1) modulo 1, for 0<=i<k, with inverse powers
  of q interpreted modulo p^(i+1). Let E(k,u) be the union, in R/Z, of
  all intervals of length ell=u/(R p^k) starting at subset sums of these
  k residues. For k=0 let E(0,u) be one interval of length u/R.
  The shortest closed arc containing E(k,u) has length at least 2/p,
  with length 1 assigned to the whole circle. For every k>=1, equality
  holds at u=R q^(k-1). This concerns the full prefix and tail enclosure,
  not the visited set of an individual infinite native integer orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:44:44Z
---

# theory/models_computation/L9569_full_binary_scalar_cover

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9569_full_binary_scalar_cover/_proof|_proof]]: Short lifts of a binary subset-sum cube force either geometric mass or a carry jump costing at least 2/243.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
verification is claimed. The [complete proof](_proof.md) is uniform in both
parameters; finite countertests do not replace it.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/scalar_shadows|native scalar interface]]
derives these sets from the guarded macro recurrence and distinguishes the
full language from a restricted individual tape. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/evidence/_index|exact evidence]]
reconstructs the native interface and checks the inequality and attainments.

## Roadmap

The stated enclosure theorem is closed at author standing. It supplies no
ordinary-source restriction proving the open binary macro exclusion.
