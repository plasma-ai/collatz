---
name: theory/g2_divergence/native_remainder/L9150_finite_terminal_height
title: L9150 Finite terminal height and the price of a rational control
desc: Every legal prefix has an exponential terminal-height bound; positive integer lifts pay the complete prescribed prefix of one fixed positive rational counterexample.
tags: []
sources: []
id: L9150
statement: |
  For the terminal construction of L9148 on any legal odd-denominator
  rational source prefix of length t whose first letter is one, with
  O source ones and V output ones in the first t-1 steps, its shadow
  satisfies ht(w_t)<=5*3^max(O,V)<=5*3^t.
  For the fixed positive rational source r=28/5 and output r/2=14/5,
  w_(15j+4)=(9*3^(4j+2)-52)/(5*3^(4j+2)), j>=0, has unbounded
  height. Nevertheless every even ordinary r>=4 sharing that rational
  source's first N letters satisfies ht(w_t)<=r^5 for every 1<=t<=N.
  These are finite-prefix prices, not a uniform original-paid height
  bound on an arbitrary infinite ordinary source.
status: proved
tier: 0
depends_on: [L9148]
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9150 Finite terminal height and the price of a rational control

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9150_finite_terminal_height/_proof|_proof]]: Every legal prefix has an exponential terminal-height bound; positive integer lifts pay the complete prescribed prefix of one fixed positive rational counterexample.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated exponential prefix terminal-height bound and rational-counterexample lift payment are closed at author standing (tier 0; no independent review or Lean formalization). Controlling accumulated count and intercept across arbitrarily many extensions of one fixed original in [[theory/g2_divergence/native_remainder/L9151_fifth_power_terminal_price/_index|L9151]] remains open.
