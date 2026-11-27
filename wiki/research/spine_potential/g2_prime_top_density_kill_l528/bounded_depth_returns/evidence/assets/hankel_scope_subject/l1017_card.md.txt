---
name: theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing
title: Quantitative Hankel nonvanishing for a divergent integer orbit
desc: "An explicit exponential bound on the next nonzero leading Hankel order uses one fixed positive divergent seed. It supplies no primitive-height estimate."
tags: []
sources: []
id: L1017
statement: |
  Let n>=1 be an integer and x_t its shortcut 3x+1 orbit, with x_t tending
  to infinity. Write omega_t=x_t mod 2, O_t=sum_(j<t)omega_j,
  b_t=3^(-O_t), c_t=(1-omega_t)b_t, h_t= n+1+sum_(j<t)2^j c_j,
  and H_s=det(h_(i+j))_(0<=i,j<s). If m>=1 and H_m!=0, then there is
  an integer s with m<s<5*2^m-m+2+log_2(n+1) and H_s!=0.
  More generally, if b_(j+r)=sum_(i<r)q_i b_(j+i) for all
  a<=j<=a+N-r, with a,N nonnegative integers, r>=1 and fixed rational
  coefficients q_i, then N<5*2^(r-1)+a+log_2(n+1).
  No present-dominated hypothesis, depth ceiling or real convergence is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:24:20Z
---

# Quantitative Hankel nonvanishing for a divergent integer orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1017_quantitative_integer_hankel_nonvanishing/_proof|_proof]]: An explicit exponential bound on the next nonzero leading Hankel order uses one fixed positive divergent seed. It supplies no primitive-height estimate.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination or Lean warrant is claimed. The whole L528 target remains open.

This quantifies the nonvanishing component of
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011's full-tape construction]].
The proof re-derives the recurrence and defect argument; no unproved
height input is consumed. Its relationship to the whole target is a
conditional partial result, not a confirmed strictly weaker keystone.

## Roadmap

An explicit exponential bound on the next nonzero leading Hankel order uses one fixed positive divergent seed. It supplies no primitive-height estimate.

**How to verify.** Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence]] checks the declared finite
identities and witnesses; the infinite conclusion rests on the written proof.
