---
name: theory/models_computation/ordered_phase_cover/L11017_common_level_covers
desc: "One common integer, both native radices and forced binary digits give an exact several-block cover with a height-dependent cost bound."
tags: []
sources: []
id: L11017
statement: |
  For a coprime band cell r<A<2r with 2^A>3^r, put t=A-r,
  P_j=floor(jA/r), D=2^A-3^r, C_*=sum_j 3^(r-1-j)2^P_j, and
  j_l=ceil(lr/t) for 1<=l<t. All correlated band choices have
  C_0=C_*-sum_l c_l s_l with c_l=2^(j_l+l-1)3^(r-1-j_l), s_l in {0,1}.
  The interval-congruence cover and descending native-digit completion
  in the proof exactly decide ordinary completions with original h>=3.
  If the initial integer h interval has width H>=0, branching only from
  the left needs at most 2^(d+1)-1 states, where
  d=min(t-1,floor((t/A)ceil(log_2(H+1)))). The same exact consumer applies
  to the specified one-level perturbations of any positive complete
  native word. No uniform emptiness or all-height exclusion is asserted.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11017_common_level_covers

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

For a coprime band cell r<A<2r with 2^A>3^r, put t=A-r,
P_j=floor(jA/r), D=2^A-3^r, C_*=sum_j 3^(r-1-j)2^P_j, and
j_l=ceil(lr/t) for 1<=l<t. All correlated band choices have
C_0=C_*-sum_l c_l s_l with c_l=2^(j_l+l-1)3^(r-1-j_l), s_l in {0,1}.
The interval-congruence cover and descending native-digit completion
in the proof exactly decide ordinary completions with original h>=3.
If the initial integer h interval has width H>=0, branching only from
the left needs at most 2^(d+1)-1 states, where
d=min(t-1,floor((t/A)ceil(log_2(H+1)))). The same exact consumer applies
to the specified one-level perturbations of any positive complete
native word. No uniform emptiness or all-height exclusion is asserted.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** One common integer, both native radices and forced binary digits give an exact several-block cover with a height-dependent cost bound.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the complete common-J source family and its full numerator. The proof gives the new shared-integer cover and cost bound, without the nonzero-filter size premise.

The [complete argument](_proof.md) states the exact scope, failures and controls.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] regenerates the declared
finite inputs and checks their full native equations. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

This is a restricted result in the
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]]. The uniform
unbounded-period consumer, arbitrary heights, noncoprime and nonidentity-order
sources, and a strict ordinary unit-cycle descent remain open. No solution of
L526 or of a divergence statement is asserted.
