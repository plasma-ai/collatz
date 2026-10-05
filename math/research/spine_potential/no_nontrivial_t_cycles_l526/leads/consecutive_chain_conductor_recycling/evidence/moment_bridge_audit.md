---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence/moment_bridge_audit
title: What the consecutive-chain reduction does and does not buy
desc: |
  Scope audit for the consecutive-chain reduction: it makes the
  within-prime repeat-hit component exact and one-dimensional but does
  not identify the lcm negative moment with a second moment — prime
  powers and cross-prime coupling are independent layers, each with an
  exact counterexample, so a usable bridge still needs the chain law
  at every p^e, a first-hit law, and a joint-prime assembly under the
  survivor conditioning.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-08-01T01:47:30Z
---

# What the consecutive-chain reduction does and does not buy

***

The exact algebra replaces all nonconsecutive recycling congruences for a
fixed odd prime power by consecutive-block congruences.  This reduces the
description of **repeat hits**.  It does not, by itself, identify the lcm
negative moment with a second moment.

Two additional layers are logically independent:

1. Prime powers.  The conductor vectors `(5,5)` and `(25,25)` have the same
   radical `p=5` hit chain but reciprocal lcms `1/5` and `1/25`.
2. Cross-prime coupling.  Consider two equally weighted populations
   `A={(5,1),(1,7)}` and `B={(35,1),(1,1)}`.  Separately for each of `p=5,7`,
   both populations have first-hit probability `1/2` and zero recycling.
   Nevertheless `E_A[1/L]=6/35` and `E_B[1/L]=18/35`.

Thus a usable bridge needs the chain law at every `p^e`, a first-hit law, and
a divisor-sum or joint-prime assembly controlling their dependence under the
survivor conditioning.  The chain reduction remains valuable: it makes the
within-prime repeat-hit component exact and one-dimensional.  Calling the
whole MCLD moment “exactly a hitting-time second moment” drops these remaining
quantifiers.
