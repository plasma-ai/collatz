---
name: theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice
desc: "The unrestricted integer span of affine prefix rows at a common dyadic conductor is exactly the original source-congruence lattice."
tags: []
sources: []
id: L7502
statement: |
  Let (a,c) be (3,1), (3,-1), or (5,1), and let x_0=m be an odd positive
  integer, with x_(i+1)=x_i/2 for even x_i and (a*x_i+c)/2 for odd x_i.
  Write 2^i*x_i=P_i*m+B_i, where P_i=a^(number of odd steps before i),
  P_0=1 and B_0=0. For every H>=1 the integer span of
  v_i=(2^(H-i)*P_i,2^(H-i)*B_i), 0<=i<=H, is exactly
  {(A,C) in Z^2:A*m+C is divisible by 2^H}
  =span_Z{(1,-m),(0,2^H)}.
  Hence every positive A*m+C in this span is at least 2^H, and the
  determinant of any two vectors in it is divisible by 2^H.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice/_proof|_proof]]: The first odd step supplies the vertical generator, and the final odd coefficient supplies a horizontal generator by Bezout.

***

Unrestricted signed linear combinations of prefix equations recover the
known source congruence. An additional bound involving the order of the
prefixes or the selected branch advantages is still needed to extract
new information.

## Verification

Author-recorded, tier 0. [The proof](_proof.md) constructs both lattice
generators. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|finite evidence]]
also constructs the basis and checks its determinant index at ten actual
prefixes. Neither calculation rules out constrained or nonlinear correctors.

## Roadmap

The stated span identity is proved at author standing. Its scope and the
separate rational-center obstruction are explained in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs|arithmetic repair tests]].
