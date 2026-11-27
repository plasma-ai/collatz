---
name: theory/g2_divergence/L4695_asynchronous_completed_excess
title: Completed excess with independent input and source clocks
desc: Positive completed excess obstructs every finite atlas of the naturally propagated affine comparison even when its two clocks vary independently.
tags: []
sources: []
id: L4695
statement: |
  For two positive shortcut orbits anchored at x,y with y+1=a(x+1)+b and a>0, let P_x(t)=3^O_x(t)/2^t and P_y(s)=3^O_y(s)/2^s be their homogeneous products, with O_z(t) the odd count before t, and E_z(t)=sum_{i<t,z_i even}1/P_z(i). The naturally propagated comparison at independent clocks has a_(s,t)=a P_y(s)/P_x(t) and b_(s,t)=P_y(s)(b+E_y(s)-a E_x(t)). If E_x(t)<=C for all t>=0 and E_y(s0)>=e, then for all t>=0,s>=s0, b_(s,t)/P_y(s)>=gamma and b_(s,t)/a_(s,t)>=(gamma/a)P_x(t), where gamma=b+e-aC. If gamma>0 and P_x tends to infinity on cofinal selected input clocks, no finite set of propagated states with positive slope can be met at those clocks with cofinal source clocks. For the guarded F state a=43/6912,b=569/576 followed entirely by W_r=(110)^r0,r>=6, one may take C=1339332/7153,s0=2,e=2/3,gamma=10508/21459. The four mixed-head comparisons of L4690 also have positive gamma, with the exact constants in the proof. This obstructs only the naturally propagated original affine comparisons, not other sources, pointwise coincidences, divergence or H2.
status: proved
tier: 0
depends_on: [L4687, L4690]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:51:40Z
---

# Completed excess with independent input and source clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4695_asynchronous_completed_excess/_proof|_proof]]: Separate completion identities give an excess lower bound and preserve the original comparison coefficient under arbitrary clock offsets.

***

The [proof](_proof.md) is author-recorded, tier 0. The independent-clock
identity needs no completion limit or source-divergence premise.

**Dependency roles.** [[theory/g2_divergence/L4687_sparse_gap_positive_excess/_index|L4687 supplies the actual guarded F state and the complete W-input deposit bound]].
[[theory/g2_divergence/L4690_mixed_excursion_bank_excess/_index|L4690 supplies the four fixed paid mixed-head states and their literal source prefixes]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter distinguishes an affine certificate's obstruction from an orbit obstruction]].

## How to verify

Run the shared exact entry point:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

It reconstructs fixed positive originals and checks every independent cut
pair through W_r W6 for r=6,9,16,32 at each of the five states. The proof
gives the all-clock conclusion; the finite fixtures are not divergent
minima.

## Roadmap

[[research/g2_original_source_carry/adaptive_original_charge/_index|Unbounded comparisons and an original-normalized deposit charge remain available after finite-atlas return fails]].
