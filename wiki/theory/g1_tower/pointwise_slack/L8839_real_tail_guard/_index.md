---
name: theory/g1_tower/pointwise_slack/L8839_real_tail_guard
desc: |
  The edgewise ternary guard does not control cumulative real-tail amplification.
tags: []
sources: []
id: L8839
statement: |
  For every finite path with positive integer banks m_i and tolls C_i
  prime to six, integer D_i,K_i>=2, and 2^K_i m_(i+1)=3^D_i m_i+C_i,
  put B_j=sum_(i<j)K_i and E_j=sum_(i<j)D_i. The individual floors
  log2 C_i<=951K_i/1000 and guards
  (log2 3)D_i>951K_i/1000+1 imply, for every j<t,
  sum_(i=j)^(t-1) C_i 2^(B_i-B_j)/3^(E_(i+1)-E_j)<1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8839_real_tail_guard

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8839_real_tail_guard/_refutation|_refutation]]: Complete author-recorded argument for L8839.

***

## Statement and standing

The [_refutation.md](_refutation.md) gives a two-edge integer path
with the guards, floors, and the real envelope even at c=0, but a
finite tail larger than one. Standing is refuted, tier 0.

The failure concerns a local deduction of tail smallness, not an
infinite counterexample to the path exclusion. The
[[research/spine_potential/pointwise_slack/failures|real-tail account]]
retains a valid repair under D_i>=K_i and the distinct need to control
future clocks for pointwise decay rates.

## How to verify

The shared [[theory/g1_tower/pointwise_slack/evidence/_index|exact checker]]
constructs the source by its displayed modular formula, replays the
two edges and all integer-power inequalities, and checks the tail.

## Roadmap

The proposed implication is refuted. A correct guard must control
the future products of 2^K_i/3^D_i, not just the individual toll terms.
