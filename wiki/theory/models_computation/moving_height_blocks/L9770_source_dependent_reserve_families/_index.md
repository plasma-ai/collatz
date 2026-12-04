---
name: theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families
desc: |
  L9770: Native carry-orbit lifts pay unbounded ternary source classes, with exact limits at the first boundary and along the binary language.
tags: []
sources: []
id: L9770
statement: |
  Let the positive odd integer d reach 1 in t accelerated 3x+1 edges with total valuation E. Let r>=t be an integer, delta in {1,2}, x=3^r X>1 with X positive odd and 3 not dividing X, and H=E+2(r-t). Choose an integer s>=1 with 2^(H+delta+s)<3^(r+s), 2^s(d+1)<3^s and 3^s dividing 2^(H+delta)X+d+1. Put p=2^s(2^(H+delta)X+d+1)/3^s-1 and q=r+s. Then 0<p<x and p reaches 2^delta x+1 in exactly q native odd edges. If delta=2, or if delta=1 and x starts with M0=(1,2,1,1,2) or M1=(1,1,2,1,2), then m_(T+q)(B(x))<x, where T is the actual first-block length. If 3 does not divide d+1, each fixed d,delta,r,s satisfying the two inequalities admits unbounded native x, including sources realizing any fixed nonempty M0/M1 word. Carries d=1 with (t,E)=(0,0) and d=27 with (t,E)=(41,70) apply. If 3 divides x and x follows a finite M0/M1 word, then at every positive original depth R in that word, n=S^R(x), delta in {1,2} and s>=1 with 3^s dividing 2^delta n+2 give 2^s(2^delta n+2)/3^s-1>=2x+1. Finally B(603)=1291 at T=7, and no positive odd p<603 ever reaches 1291; hence m_D(1291)=603 for every D>=7, irrespective of incoming reserve.
status: proved
tier: 0
depends_on: [L9757]
created: 2026-10-28T18:34:45Z
updated: 2026-10-28T18:54:44Z
---

# theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families/_proof|_proof]]: Lift a known native carry orbit through the original ternary factor, pay its exact affine price, and retain the remaining boundary and price obstructions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
all-parameter construction and the local price obstruction. The finite
all-depth exclusion uses a retained, forward-closed integer set.

**Dependency role.** [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 transports the constructed incoming path along the actual block tail]].

**Evidence.** Run the [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]]
with `--adaptive-reserve-only`. It checks the carry path, 396 native
family instances, the closed-set certificate, all seven originals and
the native controls. These checks do not replace the unbounded proof.

**Scope.** The reserve is chosen once at the original x. The families
leave ternary residue classes uncovered. Neither arbitrary reserve at
the first boundary nor local reuse of these same branches supplies a
universal selector. The [[research/moving_height_block_potential/native_selection|remaining coverage gap]]
concerns later actual boundaries or a different source/carry selection.
D16 remains open.

## Roadmap

The stated result has no remaining mathematical obligation; a universal selector at later actual boundaries and D16 are open, as stated above.
