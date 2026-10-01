---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/COUNTER_COMPRESSION_FORMULATION
title: P-3 SAT-surface deepening registered before computation
desc: |
  Pre-registration for the binary capital tape — 91 carry/borrow rules
  implementing +581 and conditional -1419 with acceptance iff capital
  >= 1419, and the exhaustive test plan.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# P-3 SAT-surface deepening registered before computation

***

The literal unary quota interface is exact but contributes 2,003 of 2,133 rules. Replace only that interface by an unbounded little-endian binary counter tape (distinct symbols `c0,c1`, at least 11 digits). Implement addition of 581 and conditional subtraction of 1419 by finite-state digit heads. A subtraction branch accepts iff the final borrow clears; underflow reaches the right delimiter with borrow one and has no rule.

Pre-registered pass conditions:

1. exact output `c+581` for every exhaustively checked `0<=c<=20000` and large deterministic 256-bit controls;
2. subtraction accepts with exact output `c-1419` iff `c>=1419`, blocks otherwise;
3. every rule has lhs length at most two, state/rule count independent of counter magnitude, and the tape remains unbounded;
4. the complete typed arithmetic+compact-counter SRS reproduces the same 2,360 one-round stage-(a) handoffs.

This is a semantics-preserving search-surface compression, not a bound on capital and not a termination certificate. Bound: the exhaustive range `0<=c<=20000` with its 200 controls, and the registered 2,360-row handoff domain.
