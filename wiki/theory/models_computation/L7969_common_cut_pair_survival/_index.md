---
name: theory/models_computation/L7969_common_cut_pair_survival
desc: |
  L7969: Arbitrarily long finite pairs of native paths share one original
  annular cut while their positive separation stays in {2,3}.
tags: []
sources: []
id: L7969
statement: |
  Let A(d)=2d/3 on 3Z, B(d)=floor((4d+1)/3), and for even m let
  F_m use B below 3m/2 and guarded A at or above the cut on [m,2m).
  Put s_0=0, s_j=ceil(j log2(3)) for j>=1, c_j=s_(j+1)-s_j,
  with 1=A and 2=B. For every k>=1 there are arbitrarily large
  even positive integers m such that the two F_m paths from m and
  m+2 both survive k steps, share the code c_0,...,c_(k-1), remain
  in [m,2m), and have separation 2 or 3 at every time 0,...,k.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# theory/models_computation/L7969_common_cut_pair_survival

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7969_common_cut_pair_survival/_proof|_proof]]: A bounded no-AA separation selector, common-base CRT lifting and
finite phase margins give arbitrarily long common-cut native pairs.

***

This refutes a lifetime bound depending only on pair separation even
after common native residues and one original annular cut are retained.
The source m varies with the finite length. It is not an infinite
ordinary integer orbit and does not refute a size-dependent lifetime
bound or the small-source cut supplier.

**Standing.** Author-recorded proof, tier 0, without independent review.
The [[theory/models_computation/L7969_common_cut_pair_survival/_proof|finite lifting proof]]
provides the unbounded-length assertion. The
[[research/record_depth_duality/evidence/_index|exact checks]]
replay common-cut lifts at lengths 5 and 8. The
[[research/record_depth_duality/annular_cycles/relative_paths|three-point continuation]]
retains the next open spatial compatibility question and its relative
cycle counterexamples.

## Roadmap

The pair obstruction is proved at author standing. A quantitative
three-point bound is a separate open supplier, not a consequence of it.
