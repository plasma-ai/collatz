---
name: theory/g2_divergence/L13013_shallow_anchor_recurrence
title: "Shallow anchors under Bernoulli laws and finite point tests"
desc: "Every Bernoulli parity law has cofinally many shallow anchors, while finite testing of one positive-integer anchor does not remove H2 recurrence quantifiers."
tags: []
sources: []
id: L13013
statement: |
  For a parity sequence let run_k be the length of its consecutive1 run
  at k, and call k a depth-v anchor when run_k=v and run_(k+j)<=v+2j/3
  for every j>=0. Under Bernoulli(p),0<p<1, for each integer v>=0 the
  probability of an anchor at0 is at least
  p^v(1-p)*product_(j>v)(1-p^(floor(v+2j/3)+1))>0, and such anchors occur
  infinitely often almost surely. Given an internally valid length-M prefix
  ending in0 with run_0=v, future failure probability is at most
  p^(v+2M/3)/(1-p^(2/3)). For a positive ordinary shortcut-three state x,
  run_j=v2(T^j(x)+1)<=log_2(x+1)+j log_2(3/2), so the depth-v anchor
  inequality is automatic at every j at least
  (log_2(x+1)-v)/(2/3-log_2(3/2)). This is a bound on starts to inspect;
  it does not turn the infinitely-many-anchor hypothesis into a finite test.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Shallow anchors under Bernoulli laws and finite point tests

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13013_shallow_anchor_recurrence/_proof|_proof]]: Author-recorded proof of L13013, with finite coverage and remaining implications explicit.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) gives the argument and its scope. No independent verification, formal proof or solution of L528 is claimed.

## How to verify

Read the complete mathematical proof; no computation is needed.

## Roadmap

The stated result is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|The source-exchange sketch retains the separate whole-H2 acquisition gap]].
