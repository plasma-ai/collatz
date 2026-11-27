---
name: theory/g1_tower/L10453_polynomial_primitive_h1_reduction
title: A formal H1 word with polynomial primitive ternary reduction
desc: Increasing Mersenne ternary content defeats a fixed primitive nonrational-reduction premise even on the zero binary profile.
id: L10453
statement: |
  The formal word with odd runs d_i=(i+4)^2 and following even blocks
  r_i=2*3^floor(log_3(i+1)) has depths tending to infinity at every
  sufficiently late pd time, multiplier product tending to infinity at
  all times, and a literal exit series converging at 2/3 in R with
  W_0: v_2(c_k)=o(k) and log_2(c_k)=o(k) on its nonzero support.
  With S_i=sum_{j=1}^i d_j and E_i=sum_{j<i}r_j, its coefficients are
  c_(S_i)=2^E_i(2^r_i-1), of ternary valuation 1+floor(log_3(i+1)).
  Therefore (F/3) mod 3=1+z^25. After every finite exit cut, division
  by the greatest common power of three again gives a polynomial modulo
  three. Depth and pd have their formal parity-word meanings stated in
  the proof. No ordinary integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:07:10Z
---

# A formal H1 word with polynomial primitive ternary reduction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_proof|_proof]]: Exact cube factorization, anchor comparisons and coefficient estimates prove the formal counterword and its persistent polynomial reduction.

***

**Standing.** Author-recorded, tier 0. The [_proof.md](_proof.md) gives
the complete infinite construction. It limits a word-only coverage claim
for [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|the primitive-reduction selector]],
not every ternary test or the broader paid-image approach.

**How to verify.** Read the proof for the infinite statement. From the
repository root run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|finite replay]]
checks the first 300 blocks, all stated valuation and pd inequalities
there, and the primitive polynomial's shifted Hankel rank.

## Roadmap

The counterexample is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|full source-price sketch]]
still needs actual-source coverage or an adaptive replacement which pays
the changing ternary content.
