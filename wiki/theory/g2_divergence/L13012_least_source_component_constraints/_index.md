---
name: theory/g2_divergence/L13012_least_source_component_constraints
title: "Least-source component constraints and bounded inverse tests"
desc: "Least divergent H2 sources minimize their weak component; finite inverse searches on two full-H2 controls exclude only their stated depths."
tags: []
sources: []
id: L13012
statement: |
  Let Hyp(n) mean that the positive ordinary shortcut-three orbit of n
  diverges and has a bounded-depth full-pd subsequence. If n is its least
  positive source, every positive integer in n's weak functional-graph
  component is at least n. In particular n>1, n is3 modulo4 and n is not2
  modulo3. For every cut t and parity word w of length j with u odd letters
  and carry c_w, (2^j X_t-c_w)/3^u is not an integer in[1,n).
  For the actual convergent sources n0=59718906902231428199135911 and
  n1=(7*2^456-19)/11, first descent is149 and956, arrival at1 is658 and3177,
  and D3 at the initial state equals9 in both cases. Both are full-H2.
  For each source n_i, no m<n_i has T^j(m)=T^t(n_i) with j<=60 and t
  strictly before that source's first descent. No claim about j>60 follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# Least-source component constraints and bounded inverse tests

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13012_least_source_component_constraints/_proof|_proof]]: Author-recorded proof of L13012, with finite coverage and remaining implications explicit.

[[theory/g2_divergence/L13012_least_source_component_constraints/evidence/_index|evidence/]]: Exact reproducible checks for the computational clauses of L13012.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) gives the argument and its scope. No independent verification, formal proof or solution of L528 is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13012_least_source_component_constraints/evidence/main.py
```

Default and `--quick` both reconstruct the two complete convergent orbits, compute their exact tail envelopes, exhaust backward depth60 before descent, and validate the inverse routine against equal-depth forward searches. Exact integer arithmetic takes a few seconds on one thread. The general component-minimality and parity-word arguments are mathematical proofs, with small exact word checks as a diagnostic.

## Roadmap

The stated result is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|The source-exchange sketch retains the separate whole-H2 acquisition gap]].
