---
name: theory/g1_tower/L3473_binary_burst_nonvanishing_coset
desc: A triangular parity class gives exact nonzero dyadic errors for every binary perturbation of the affine shallow-burst tape; its uniform ordinary cost remains open.
tags: []
sources: []
id: L3473
statement: |
  Let delta_b be any sequence in {0,1}, D_b=sum_(i<b)delta_i,
  q=2^36/3^29, z=2^19/3^18, U=8/9 and v=U^7. Put
  h_b=q^(b(b-1)/2) z^b U^D_b (1-U^(7b+delta_b+1)) and
  H(Y)=sum_(b>=0)h_b Y^b. For n>=1, m=4n and 0<=j<=2n,
  put s_j=mj+floor((j-1)^2/4)-j(j+1)/2 and
  w_j=q^s_j z^j v^floor(j/2). Let K_n be the integer kernel
  of sum_j w_j h_(m+r-j)t_j=0 for 0<=r<n. Then K_n has
  rank n+1 and contains a vector with t_(2n) odd. For every
  such vector, set Q(Y)=sum_j w_j t_j Y^j and let P be the
  truncation of QH below degree 4n. Then QH-P=O(Y^(5n)) and
  v2(Q(1)H_2(1)-P(1))=414n^2-10n+3D_(3n), so this error
  is nonzero. Here H_2(1)=-3rho for the compatible dyadic bank
  of the tape concatenating 1^(15b+3) 0 (110)^(7b+delta_b).
  These tapes are positional H1 with convergent real reset
  source. No uniform cost bound or irrationality conclusion
  for arbitrary delta is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:40:12Z
---

# theory/g1_tower/L3473_binary_burst_nonvanishing_coset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_proof|_proof]]: Row normalization gives disjoint parity pivots, and an odd final coordinate is the unique least-valuation term throughout the infinite remainder.

[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence/_index|evidence/]]: Exact source, parity-pivot and nonvanishing checks, with full coefficient costs for four nonperiodic contact orders.

***

**Standing.** Author-recorded, tier 0. The proof in
[_proof.md](_proof.md) establishes the nonempty parity class and
the infinite remainder valuation for every binary sequence. The
finite evidence checks source conversion, the parity pivots and
specific ordinary costs. It is not independent verification.

**Significance.** The exact Gaussian product of
[[theory/g1_tower/L3472_affine_shallow_burst_irrationality/_index|the affine shallow-burst exclusion]]
breaks after a nonperiodic perturbation. The present class supplies
nonvanishing without that product and without assuming a short row
misses a rational bank. Its nonvanishing holds at the actual compatible
dyadic value, rather than only as a formal polynomial identity.

**Remaining gap.** The proof constructs a class, not a short member.
The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/binary_burst_coset|binary-burst cost problem]]
states the missing bound, finite positive tests and failed direct
lifts. Neither this calibrated cost problem nor its finite tests
classifies arbitrary H1 or proves L527.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence/main.py`.

## Roadmap

The parity-class and nonvanishing statements are proved at author
standing. The research page retains the unproved cost estimate and
the separate arbitrary-H1 supplier.
