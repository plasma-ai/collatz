---
name: theory/g1_tower/L3370_mixed_window_optimizer
desc: "Complete three-cut optimization of rational full-source mixed block windows, including roots and all endpoint content."
tags: []
sources: []
id: L3370
statement: |
  For a in {3,5}, eta in {1,-1}, let consecutive odd-run/even-gap
  blocks have full-prefix cuts
  (t_j,O_j,S_j), 0<=j<=r, where S_j is the original source
  partial sum, and let h_j=2^(t_j-t_0)/a^(O_j-O_0).
  The rational span of their adjacent block filters, embedded at
  one common degree, has weighted coefficients z satisfying
  sum h_j*z_j=0, affine image (sum z_j,sum S_j*z_j), and
  coefficient cost sum |z_j|. If a block type changes, the image
  has rank two. Every rational image then has a cheapest rational
  lift supported on at most three cuts. Its norm is the minimum
  over all nonsingular triples of the corresponding three-coordinate
  one-norms. For integer Y, E>=1 and rho modulo 2^E, the exact
  minimum over Gamma_E={(u,v) in Z^2:rho*u+v=0 mod 2^E},
  Yu+v!=0, is obtained by the finite Gauss/kink procedure in the
  proof: on each triple test j=0,1,2 and the four integers from
  floor(kink)-1 through floor(kink)+2 at every coordinate kink.
  Every minimum has endpoint gcd 2^k. Clearing its polynomial by
  b gives full image gcd b*2^k, primitive cost D/2^k and effective
  precision E-k; no denominator contributes free precision.
status: proved
tier: 0
depends_on: ["L3360", "L3369"]
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:40:06Z
---

# theory/g1_tower/L3370_mixed_window_optimizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3370_mixed_window_optimizer/_proof|_proof]]: Complete three-cut optimization of rational full-source mixed block windows, including roots and all endpoint content.

[[theory/g1_tower/L3370_mixed_window_optimizer/evidence/_index|evidence/]]: Exact finite author checks for L3370, with full source, primitive payment and declared limits.

***

Author-recorded, tier 0. The [proof](_proof.md) and
[exact author evidence](evidence/_index.md) have no independent verification.
No proof of L527 is asserted.

## Roadmap

The entire finite mixed-family minimum is computable without a bounded search window. A cofinal H1 selection and size estimate, with increasing effective precision, remains open.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/_index|The full-source block-value sketch states how this result enters the target argument and where that argument remains open]].
