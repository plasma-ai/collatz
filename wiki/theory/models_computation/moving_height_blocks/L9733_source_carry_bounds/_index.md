---
name: theory/models_computation/moving_height_blocks/L9733_source_carry_bounds
desc: |
  L9733: exact source/carry transfer, sharp block carry allowance, integer endpoint cap, and original-source reserve.
tags: []
sources: []
id: L9733
statement: |
  Let B be the moving-height block map for S(n)=(3n+1)/2^v2(3n+1), with 1
  absorbing. A block from odd y>1 of height h, t odd edges, total valuation a
  and carry c satisfies B(y)=(3^t y+c)/2^a, 1<=t<=h+1, B(y)<=3^t-2,
  3^t-2^t<=c<=M(h,t), and c/(3^t y)<=5/27, sharply at y=3.
  Here M(h,1)=1 and M(h,t)=3^(t-1)+2^(h-t+2)(3^(t-1)-2^(t-1)) for t>=2.
  For fixed odd x>1 let L=min{l:3^l>=x+2} and
  beta=min(32/27,1+1/(3x)+4/(3*2^L)). If B^i(x)>=x for 1<=i<=j,
  then B^j(x)/x<=beta^j 3^T/2^A, where T,A are the cumulative actual counts.
  With all earlier boundaries unpaid, either t_j<L or beta^j 3^T<2^A
  certifies B^j(x)<x. The exact cumulative source/carry transfer and the
  native carry parser in the proof hold; no uniform exit is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9733_source_carry_bounds

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_proof|_proof]]: Proof of the exact block transfers, sharp carry bounds, integer cap, original-source reserve, and native carry parser.

***

**Standing.** Author-recorded, tier 0. The complete elementary argument is in
[_proof.md](_proof.md); no independent review or formal proof is asserted.

**Conventions.** A boundary is unpaid when it is at least the fixed original
x. Internal odd iterates may fall below x. The clock stops at the first
valuation sum greater than the block start's height, or at 1. Every count and
carry belongs to one positive integer orbit.

The reserve improves the uniform per-block factor 32/27 by retaining x.
It certifies the seven sources in the shared evidence at their actual first
descent boundaries 7,8,12,3,3,4,14. The native 3x-1 cycles starting at 5,17
and 5x+1 cycles starting at 13,17,27 remain unpaid under their corresponding
bounds. These checks do not establish a uniform exit.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared exact checker states its domains and reruns the calibrations]].

## Roadmap

The transfer is proved at the recorded standing. Its use in
[[research/moving_height_block_potential/_index|the original-source block sketch]]
still needs a native-word forcing inequality.
