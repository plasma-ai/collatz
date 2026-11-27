---
name: theory/g2_divergence/L9343_postbit_defect_growth
title: "Post-bit height returns defeat fixed monomial gap ranks"
desc: "An actual paid pair has gap four followed by a gap proportional to its state; fixed monomial normalizations cannot make all these ordinary GE return edges decrease."
tags: []
sources: []
id: L9343
statement: |
  For the positive shortcut 3x+1 map and every h=6894+65536*k, k>=0,
  fix n=61*2^(h+3)-1 and m=floor(n/2). At clocks t=h+10,s=h+9,
  the states are x=(2187*61*3^h+89)/128 and y=x+4. At clocks
  t'=h+17,s'=h+11 they are x'=(243*x+251)/128 and y'=(9*x+41)/4.
  The literal input and output return words are 1110110 and 11.
  These are successive first-height crossings after the common h-step
  prehistory, both clocks are past their original bit lengths, both values
  grow, and the input retains its original price throughout the window.
  The new gap g'=(45*x+1061)/128 exceeds 4 and g'/x'>4/x.
  For every fixed real a,b,c,d,e,f, the ratio of
  Phi=g*x^a*y^b*2^(c*t+d*s)*3^(e*O+f*Q) at the second and first
  cuts tends to infinity along this family; O,Q count all original odd
  steps and g=y-x. At h=6894 the full input/output D values at
  the two cuts are (9,6) and (9,1). No uniform D bound is asserted
  over the h-family.
status: proved
tier: 0
depends_on: [L9336]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:47:42Z
---

# Post-bit height returns defeat fixed monomial gap ranks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9343_postbit_defect_growth/_proof|_proof]]: An exact congruence fixes the two ordinary histories; a state-sized next defect outruns every fixed monomial normalization.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is an exact
counterfamily to local progress within the displayed class of ranks.
It is not a counterexample to a theorem assuming a global minimum in an
infinite eventual language, nor an obstruction to every pair invariant.

The [proof](_proof.md) proves the asymptotic statement from explicit
finite words. The base full-depth certificates use
[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336's finite full-envelope cutoff]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|literal evidence]]
checks the fixed base orbits, all original prices and native controls.

## Roadmap

The stated obstruction is complete at author standing. It leaves
nonmonomial invariants, arguments over several returns, and use of
global eventual-language minimality open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/_index|actual-merger sketch]].
