---
name: theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers
desc: "Nonzero compression suffices for the full-conductor filter consumer; valuation endpoints replace a sufficient Green sign condition."
tags: []
sources: []
id: L11009
statement: |
  Suppose a primitive nonterminal positive ordinary 3x+1 cycle has
  M<=3h+1. In its exact band coordinates set P_q=1-1_J(q)/2,
  q_j=Aj mod r, D=2^A-3^r and H=4PQ for nonzero integer Q. If H vanishes
  at times 0,...,L-1, where 1<=L<r, its fixed padded compression
  N=sum_{j=L}^{r-1} H_{q_j} 3^(r-1-j) 2^(floor(jA/r)-floor(LA/r))
  is divisible by D and satisfies |N|/D<4184 ||Q||_1 r^(143/10)/3^L,
  using the qualified published measure L328. A nonzero N is therefore
  impossible in each of these ranges: L=10*(floor(log_2 r)+1),
  ||Q||_1<=r and r>=2^25; the same L, ||Q||_1<=512 and r>=2^15;
  or L=26*(floor(log_2 r)+1), ||Q||_1<=2^L and r>=2^16.
  A unique minimum native-prime valuation among the compression terms
  is sufficient for N nonzero. No existence or coefficient bound for such
  a cancelling nonzero filter is asserted.
status: proved
tier: 0
depends_on: ["L10996", "L328"]
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_proof|_proof]]: Proof retaining the exact word, hypotheses and remaining consumers.

***

Suppose a primitive nonterminal positive ordinary 3x+1 cycle has
M<=3h+1. In its exact band coordinates set P_q=1-1_J(q)/2,
q_j=Aj mod r, D=2^A-3^r and H=4PQ for nonzero integer Q. If H vanishes
at times 0,...,L-1, where 1<=L<r, its fixed padded compression
N=sum_{j=L}^{r-1} H_{q_j} 3^(r-1-j) 2^(floor(jA/r)-floor(LA/r))
is divisible by D and satisfies |N|/D<4184 ||Q||_1 r^(143/10)/3^L,
using the qualified published measure L328. A nonzero N is therefore
impossible in each of these ranges: L=10*(floor(log_2 r)+1),
||Q||_1<=r and r>=2^25; the same L, ||Q||_1<=512 and r>=2^15;
or L=26*(floor(log_2 r)+1), ||Q||_1<=2^L and r>=2^16.
A unique minimum native-prime valuation among the compression terms
is sufficient for N nonzero. No existence or coefficient bound for such
a cancelling nonzero filter is asserted.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel proof is claimed. Any analytic source qualification in the proof
remains part of this warrant.

**Significance:** Nonzero compression suffices for the full-conductor filter consumer; valuation endpoints replace a sufficient Green sign condition.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
supplies the specific original-unit band polynomial and coprime coordinates.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies only
the qualified effective lower bound used in the size comparison. The
[[theory/models_computation/ordered_phase_cover/L11008_linear_norm_filter_consumer/_index|Green-specific consumer]]
is a sufficient-sign special case, not an extra premise.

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
