---
name: theory/g2_divergence/L4876_discrepancy_one_depth_separation
title: "Discrepancy one does not transfer complete formal depth envelopes"
desc: "Explicit binary words have prefix weight difference in {-1,0}, yet one has cofinal zero depth envelopes and the other has envelopes tending to infinity."
tags: []
sources: []
id: L4876
statement: |
  For j>=0 let r_j=8*2^j and concatenate
  V_j=1^r_j 0^(2r_j),
  U_j=1^(3r_j/8) 0 1^(5r_j/8) 0^(2r_j-1).
  Let d_w(t) be the consecutive one-run length starting at t and
  D_w(t)=sup_(u>=0)[3d_w(t+u)-2u]. At every prefix the weight
  difference s_U(t)-s_V(t) lies in {-1,0}. With block start
  u_j=3r_j-24 and c_j=4r_j-23, D_U(c_j)=0, whereas
  D_V(t)>=6r_j/5 for u_j<=t<u_(j+1); in particular D_V tends
  to infinity. These are formal words, not an actual half-source
  pair: their proposed pairing first violates the arithmetic recurrence
  from (a,b)=(1,2) at pair clock three.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-27T21:29:11Z
---

# Discrepancy one does not transfer complete formal depth envelopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4876_discrepancy_one_depth_separation/_proof|_proof]]: Exact infinite-future inequalities and the first violated arithmetic parity.

[[theory/g2_divergence/L4876_discrepancy_one_depth_separation/evidence/_index|evidence/]]: Nine deterministic formal block pairs, exact finite envelopes and the first violated arithmetic transition.

***

**Standing.** Author-recorded combinatorial counterexample. No ordinary
integer source, positive divergent orbit or counterexample to an actual
half-source implication is asserted.

**Role.** Counting alone cannot replace the arithmetic hypothesis of
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|the valuation-locking consumer]].
The [proof](_proof.md) bounds the entire infinite future, not a truncated
score.

## Roadmap

The formal counterexample is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|actual-source continuation]]
retains the arithmetic omitted by these freely prescribed words.

## How to verify

For the finite replay, from the repository root run

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4876_discrepancy_one_depth_separation/evidence/main.py
```
