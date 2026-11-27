---
name: theory/g2_divergence/L4834_haar_full_pd_probability
title: "Exact Haar probabilities for full shallow parity events"
desc: "A rational run-length recurrence certifies positive full-pd probability in the independent parity model, without substituting that model for one ordinary integer orbit."
tags: []
sources: []
id: L4834
statement: |
  For independent fair bits b_0,b_1,... let d_t be the length of the
  run of ones beginning at t. For an integer d>=0 set E_d={d_0=d and
  all h>=0 satisfy d_h<=d+floor(2h/3)}. Let m_d(a)=d+floor(2a/3).
  For any integer cutoff A>d+1 define T_A=(4/3)sum_(a=A)^(A+2)2^(-m_d(a)-1).
  Use terminal values 1-T_A and 1 respectively for all a>=A, and
  recursively set f(a)=sum_(l=0)^m_d(a)2^(-l-1)f(a+l+1) for a<A.
  Then 2^(-d-1)f(d+1) gives lower and upper rational bounds for P(E_d).
  For d=0,1,2 and A=126 each interval has width below 10^(-25).
  The cumulative probabilities for depths at most 0,1,2 lie respectively
  in (14/100,15/100), (33/100,34/100), (45/100,46/100).
  For each of these depth cutoffs, almost every independent bit sequence
  has infinitely many full-pd times. Shortcut 3x+1 Haar parity sequences
  on Z_2 have this law; no assertion for each positive integer follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:33:25Z
---

# Exact Haar probabilities for full shallow parity events

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4834_haar_full_pd_probability/_proof|_proof]]: Author proof of L4834: A rational run-length recurrence certifies positive full-pd probability in the independent parity model, without substituting that model for one ordinary integer orbit.

***

**Standing.** Author-recorded proof, tier 0. This is a statement about Haar parity, not an ordinary-source mass estimate.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/evidence/_index|exact recurrence replay also enumerates every binary word of lengths 8, 12 and 16 as independent upper checks]]. Rational endpoints are regenerated from the stated recurrence and cutoff. No numerical quadrature is used.

[[theory/g2_divergence/L4833_integer_window_and_shell_bounds/_index|Ordinary integer past decoding additionally needs the binary size cutoff]]. That condition is absent from the two-sided independent parity model.

## Roadmap

The model calculation is proved at author standing. Its positive probability is not a counterexample to a permanent bound for one fixed integer source. The ordinary-source supplier remains open.
