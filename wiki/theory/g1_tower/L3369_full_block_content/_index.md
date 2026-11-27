---
name: theory/g1_tower/L3369_full_block_content
desc: "Complete arbitrary-block coefficient content and exact neighboring determinants with the full prefix retained."
tags: []
sources: []
id: L3369
statement: |
  Let a in {3,5}, eta in {1,-1}, and retain the full prefix
  2^t R_t=a^O Y+v_t in the chart R=(a-2)x+eta. For a block of
  d>=1 odd and g>=1 even letters set A=a^d, B=2^(d+g),
  c=A-B, H=eta*2^d*(2^g-1), I=c*v_t+H*2^t, and
  F(Y)=c*a^O*Y+I. Its complete coefficient gcd is
  G=gcd(|a^d-2^d|,2^g-1)*a^min(O,v_a(I)), with v_a(0)=infinity.
  This is odd. F is the full-source image at degree O+d of
  1-2^g q^d, with coefficient cost a^O*(A+B), and
  F(Y)=2^(t+d+g)*(R_next-R_t). At a compatible bank whose
  next run depth d_next differs from d, its exact primitive two-adic
  valuation is t+d+g+min(d,d_next).
  For a next block (e,h), set c'=a^e-2^(e+h),
  H'=eta*2^e*(2^h-1), tau=c*H'-c'*H. The determinant of the
  two full-prefix coefficient rows is a^O*2^(t+d+g)*tau.
  It vanishes exactly when (d,g)=(e,h). If d!=e its two-adic
  valuation apart from the displayed prefix is min(d,e); if
  d=e and g!=h it is d+min(g,h).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:40:06Z
---

# theory/g1_tower/L3369_full_block_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3369_full_block_content/_proof|_proof]]: Complete arbitrary-block coefficient content and exact neighboring determinants with the full prefix retained.

[[theory/g1_tower/L3369_full_block_content/evidence/_index|evidence/]]: Exact finite author checks for L3369, with full source, primitive payment and declared limits.

***

Author-recorded, tier 0. The [proof](_proof.md) and
[exact author evidence](evidence/_index.md) have no independent verification.
No proof of L527 is asserted.

## Roadmap

Complete single-block content and neighboring rank are closed. Their joint arithmetic size along a hypothetical actual H1 word is unbounded here.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/_index|The full-source block-value sketch states how this result enters the target argument and where that argument remains open]].
