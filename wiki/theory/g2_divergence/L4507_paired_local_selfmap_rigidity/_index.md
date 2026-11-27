---
name: theory/g2_divergence/L4507_paired_local_selfmap_rigidity
title: "Local affine self-maps of the full paired language cannot contract"
desc: "Local affine self-maps of the full paired language cannot contract."
tags: []
sources: []
id: L4507
statement: |
  Let v(e)=sum_{t>=0}(9-e_t)128^t/243^{t+1}, interpreted in Q_2,
  for a one-sided binary tape e. Let f:{0,1}^{D+1}->{0,1} define
  the output tape (f(e_t,...,e_{t+D}))_{t>=0}. Suppose lambda is a
  positive rational and beta is a rational-valued function of a finite
  input prefix such that v(f(e))=lambda*v(e)+beta(e) for every binary
  tape. Then f is projection to one coordinate j in {0,...,D} and
  lambda=(243/128)^j>=1. This is a full-language formal identity;
  no assertion of positive ordinary integer realizability is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Local affine self-maps of the full paired language cannot contract

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_proof|_proof]]: Exact argument and scope of L4507.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI.
No independent examination or Lean warrant is claimed. The exact statement is
in the frontmatter; the [proof](_proof.md) supplies its argument.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|The original-source descent sketch]] explains how this
result bears on L528 and states the remaining coverage gap. This claim does
not settle L528.

## Roadmap

The stated result is complete at author standing. Its restrictions and the
next mathematical obligation are given in the argument and the linked sketch.

## How to verify

Read the argument and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared executable evidence and its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py
~~~
