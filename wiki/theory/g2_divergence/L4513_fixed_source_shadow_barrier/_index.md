---
name: theory/g2_divergence/L4513_fixed_source_shadow_barrier
title: "A fixed-source real-shadow obstruction"
desc: "A transported real shadow crossing above -1 excludes every negative-pole-strip companion and forces leading-order positive offsets; a fixed cylinder defeats 399 initial rules."
tags: []
sources: []
id: L4513
statement: |
  For positive shortcut 3x+1 input and output orbits, suppose an input
  real shadow xi_j<-1 at cofinal input anchors follows the same input
  branch words. Suppose positive-slope affine rules y_(s_j)=a_j*x_(t_j)+b_j
  are propagated by the exact input/output word identities without
  coefficient resets, and the output anchors are cofinal. The transported
  output shadow eta then satisfies eta_(s_j)=a_j*xi_j+b_j.
  If eta exceeds -1 at any output time, every later anchored pole gap
  b_j+1-a_j is positive. Moreover some theta>0 eventually satisfies
  b_j>=theta*y_(s_j) and b_j+1-a_j>=theta*y_(s_j)+1. Thus such a
  continuation cannot have subleading offsets b_j=o(y_(s_j)), and if
  the output diverges neither its offsets nor its pole gaps can be bounded.
  For input unit-gap depths in {2,5}, normalize v=(x+5)/36 at return
  anchors. Following original initial depth 5 and v_1=0 mod17, consider
  the 399 integer pairs 1<=p<544, -340<=B<=-17, B=0 mod17,
  p+8B+136=0 mod27, and 31*(alpha-1)+beta<0, where
  alpha=p/544 and beta=alpha-1+(8/27)*(p/136+B/17+1).
  For every entire {2,5} continuation with subsequent depths
  5,2,5,5,2,5,2,2,5,2,2,5,5,2, the initial rule y_0=(p*v_1+B)/17,
  whenever it is a positive ordinary output, has a forced finite output
  prefix on which its real shadow crosses above -1. Therefore none of
  these rules has a reset-free positive-slope continuation in a negative
  pole strip or with subleading offsets. One ordinary finite fixture is
  n=2608741776687495223439519; all 399 sources m=alpha*n+beta are
  positive integers smaller than this same n and reach y_0 after 111.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T20:28:12Z
---

# A fixed-source real-shadow obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4513_fixed_source_shadow_barrier/_proof|_proof]]: Exact real shadow intervals and finite parity forcing turn a palette crossing certificate into an unbounded-state obstruction.

***

**Standing.** Author-recorded proof, tier 0. The analytic implication is
proved directly; exact rational interval propagation exhausts the stated
399-rule palette. No independent review is asserted.

This rules out extending that fixed palette by merely adding later
coefficient states of arbitrary height while retaining the initial
transported shadow and subleading offsets. It applies regardless of
coefficient denominators and clock gaps. It does not classify other
initial rules, other input languages, or one-point coefficient resets.

The conclusion also excludes the hypotheses of
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|the negative-pole-strip transport theorem]]
after crossing, even when its offsets may be positive.

## How to verify

The [proof](_proof.md) supplies the interval construction, the finite
forcing certificate and its infinite implication. Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence to regenerate the palette and replay every source on the common ordinary fixture]].

## Roadmap

The stated obstruction is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/shadow_transport|one-point reset repair]]
escapes its fixed-shadow hypothesis but lacks an infinite normalized
drift and pole-defect estimate.
