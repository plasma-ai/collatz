---
name: theory/models_computation/L7965_balanced_gap_annular_reduction
desc: |
  L7965: Primitive balanced integer gap cycles reduce to one annular map and two exact native return maps.
tags: []
sources: []
id: L7965
statement: |
  Let G_A(d)=2d/3 on 3Z and G_B(d)=floor((4d+1)/3).
  A positive integer cycle driven by a primitive circularly balanced
  A/B word of length p>1 has p distinct states. Its minimum m is even,
  its maximum is at most 2m-1, and it is a cycle of F_m on [m,2m):
  F_m(d)=G_B(d) for d<3m/2 and G_A(d) otherwise, with its native guard.
  For every even m>=4, put B=G_B, t=ceil((9m-2)/16),
  K={z in Z:m/2<=z<t}, U(z)=B(2z)/3 when integral, and
  V(z)=B(B(2z))/3 when integral. F_m has a cycle iff the native
  map R_m on K has a cycle, where R_m first applies V then U,
  returns if the result is below t, otherwise applies U once more;
  an undefined step kills the path. All defined outputs lie in K,
  and |K|=floor((m+13)/16). The p=1 fixed point of B at 1 and
  the F_2 cycle 2,3 are separate exceptions to the stated reductions.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7965_balanced_gap_annular_reduction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7965_balanced_gap_annular_reduction/_proof|_proof]]: Ordered balanced cycles and two exact annular first-return constructions with all arithmetic guards.

***

**Standing.** Author-recorded proof, tier 0. Native finite graph comparisons
test the formulas; they are not an all-scale acyclicity proof. No independent
or formal verification is claimed.

A circularly balanced word has cyclic windows of each equal length whose
B counts differ by at most one. Primitive means it is not a proper word
power. The annular order theorem covers nonconstant primitive cycles
with p>1; the B fixed point 1 is excluded from that hypothesis.

Cycle equivalence is between F_m and its exact native induced maps.
Excluding all F_m cycles for even m>=4 is a sufficient strengthening of
[[theory/models_computation/L7967_critical_square_gap_cycles/_index|the critical-square exclusion]],
not an asserted equivalence with that exclusion or with boundedness.

**How to verify.** Read the [proof](_proof.md) and run
`uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py`
from the repository root. The small cases in the all-m return-length
argument and complete graph comparisons through m=1024 are explicit.

## Roadmap

The reduction is closed at author standing. All-scale native acyclicity
remains open. The [[research/record_depth_duality/annular_cycles/_index|annular continuation]]
retains the residue masks, moving cut and original minimum, and records
the failed coarse closures and the spatial-carry repair.
