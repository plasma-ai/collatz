---
name: theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers
desc: "Fixed-cardinality counting supplies norm-512 signed window collisions; ordinary closure forces their compression to zero without producing a contradiction."
tags: []
sources: []
id: L11013
statement: |
  Suppose a primitive nonterminal positive ordinary 3x+1 cycle has
  M<=3h+1 and r>=2^15. Let E_{j,p}=4[Y^(Aj mod r)](P Y^p) be its
  exact band matrix, L=10*(floor(log_2 r)+1), and N_W the fixed padded
  compression of L11009. There exist distinct 256-element column subsets
  with equal first-L row sums. Every such difference Q has coefficients
  in {-1,0,1}, sum zero, norm at most 512 and N_W(Q)=0, conditional
  on the qualified analytic premise of L11009. At r>=2^25, equal
  window sums on the full binary cube force equal compression sums;
  there are at most (4r+1)^L distinct compression subset sums. No nonzero
  restricted collision or cycle-exclusion conclusion is asserted.
status: proved
tier: 0
depends_on: ["L10996", "L11009"]
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_proof|_proof]]: Proof retaining the exact word, hypotheses and remaining consumers.

***

Suppose a primitive nonterminal positive ordinary 3x+1 cycle has
M<=3h+1 and r>=2^15. Let E_{j,p}=4[Y^(Aj mod r)](P Y^p) be its
exact band matrix, L=10*(floor(log_2 r)+1), and N_W the fixed padded
compression of L11009. There exist distinct 256-element column subsets
with equal first-L row sums. Every such difference Q has coefficients
in {-1,0,1}, sum zero, norm at most 512 and N_W(Q)=0, conditional
on the qualified analytic premise of L11009. At r>=2^25, equal
window sums on the full binary cube force equal compression sums;
there are at most (4r+1)^L distinct compression subset sums. No nonzero
restricted collision or cycle-exclusion conclusion is asserted.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel proof is claimed. Any analytic source qualification in the proof
remains part of this warrant.

**Significance:** Fixed-cardinality counting supplies norm-512 signed window collisions; ordinary closure forces their compression to zero without producing a contradiction.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
supplies the entries in {1,2,4} without discarding phase correlation.
[[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|L11009]] supplies the
qualified full-conductor size estimate, using original unit integrality.
This sharpens the range of the separate
[[theory/models_computation/ordered_phase_cover/L11001_forced_zero_collisions/_index|128-subset forced-zero theorem]].

The [proof](_proof.md) gives the complete argument and its limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact evidence]] reconstructs the
complete words, native controls and retained filters. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains uniform
coefficient cost, smaller periods, arbitrary heights, noncoprime inputs
and an ordinary unit-cycle descent as open obligations.
