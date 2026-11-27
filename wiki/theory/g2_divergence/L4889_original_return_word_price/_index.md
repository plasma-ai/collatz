---
name: theory/g2_divergence/L4889_original_return_word_price
title: "Original-source prices for repeated return words"
desc: "Whole-prefix binary divisibility bounds fixed-word repetitions, while a negative ternary valuation obstructs inverse insertion."
tags: []
sources: []
id: L4889
statement: |
  Let T be the positive shortcut 3x+1 map, h a positive integer, and
  2^t T^t(h)=3^s h+B its actual prefix identity. A binary word w
  of length L>=1 and weight r>=1 has affine map
  F_w(y)=(3^r y+C)/2^L. Put D=2^L-3^r, rho=C/D,
  kappa=(B-2^t rho)/3^s and M=D(3^s h+B)-2^t C.
  If R>=1 consecutive copies of w occur from t, then
  2^(t+LR) divides M. If M is nonzero, t+LR<=v2(M)=v2(h+kappa);
  if M=0, h is eventually periodic. Thus for a divergent h,
  a finite set of pulled-back centers kappa cannot supply such
  occurrences at cofinal t. The inverse insertion candidate
  h_j=(2^L/3^r)^j(h+kappa)-kappa satisfies
  v3(h_j)=-d-rj whenever v3(kappa)=-d<0 and j>=1,
  so is never an ordinary integer in that case.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:38:29Z
updated: 2026-10-28T08:38:29Z
---

# Original-source prices for repeated return words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4889_original_return_word_price/_proof|_proof]]: Elementary original-source valuation proofs and their actual return-word applications.

[[theory/g2_divergence/L4889_original_return_word_price/evidence/_index|evidence/]]: Complete finite histories, inverse record trees, fixed loop families, original subtraction and native controls.

***

**Standing.** Author-recorded, tier 0. The elementary
[[theory/g2_divergence/L4889_original_return_word_price/_proof|proof retains the original source and both valuation prices]].
It proves neither a changing-word budget nor ordinary H1/H2 occurrence.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_original_preparations|preparation argument]] applies this price to actual
carry-return windows, records the nonzero residual between changing centers,
and separates the least-H2 source from the least divergent source.

## How to verify

Read the proof and run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4889_original_return_word_price/evidence/main.py`.
The [[theory/g2_divergence/L4889_original_return_word_price/evidence/_index|evidence description]] states the finite
domains and limitations. No finite sample proves the infinite clauses.

## Roadmap

The displayed claim is proved at author standing. Coupling changing
pulled-back centers along one actual H1 companion remains open in the
linked preparation argument.
