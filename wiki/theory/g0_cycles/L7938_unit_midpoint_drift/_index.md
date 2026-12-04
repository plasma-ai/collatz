---
name: theory/g0_cycles/L7938_unit_midpoint_drift
desc: "Nearest integer midpoints of ordinary unit edges can require unbounded next-step corrections."
tags: []
sources: []
id: L7938
statement: |
  For H>=4 and k>=0, put n=6k+3, y=12k+11, P=8n+1 and Q=2^H y.
  Under F(z)=(3z+2^nu_2(z))/4, P and Q have ordinary unit successors
  P'=6n+1 and Q'=2^(H-2)(3y+1), with heights H and H-1 and all four
  odd cores greater than one and coprime to 3. If L=floor((P+Q)/2),
  then F(L)=F(L+1)=Z and floor((P'+Q')/2)-Z=2^(H-3)-1.
  Every pair chosen from {L,L+1} has successor sum P'+Q'+b' with
  b'=1-2^(H-2). No constant bound controls this local correction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# theory/g0_cycles/L7938_unit_midpoint_drift

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7938_unit_midpoint_drift/_proof|_proof]]: Nearest integer midpoints of ordinary unit edges can require unbounded next-step corrections.

***

The obstruction concerns the specified nearest-midpoint rows, not
all possible rectifications. The evidence checks four instances,
including H=100; the formula proves all H and k.

**How to verify.** Read the [proof](_proof.md) and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]].

**Standing.** Complete author-recorded argument and exact finite checks, tier 0; no independent review. The scoped ordinary unit supplier remains open.

## Roadmap

The stated result has no remaining proof obligation. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|joint-return construction]] still needs a source-conditioned ordinary unit target; this result settles only the displayed repair or relaxation.
