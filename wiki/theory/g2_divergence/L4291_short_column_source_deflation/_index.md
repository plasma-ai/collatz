---
name: theory/g2_divergence/L4291_short_column_source_deflation
title: "Source-factor deflation of short constant-column relations"
desc: "A short binary constant-column relation divisible by qX-p can be divided by that factor, extending its valid window and shrinking its coefficient norm."
tags: []
sources: []
id: L4291
statement: |
  Let p>q>=2 be coprime integers, R=p-q, m>=1, and let gamma in Z[X]
  have degree d>=1 and H=sum_i|gamma_i|. Let epsilon_0,...,
  epsilon_{d+m-1} lie in {0,1}, and suppose sum_{i=0}^d
  gamma_i epsilon_{j+i}=t for every 0<=j<m. If gamma(p/q)=0
  and q^m>2H, then gamma=(qX-p)eta for an integer polynomial eta
  of degree d-1, ||eta||_1<=H/R, and sum_i eta_i epsilon_{j+i}
  equals the integer -t/R for every 0<=j<=m. Iteration removes
  every qX-p factor while preserving degree plus window length,
  with each quotient norm at most 1/R times its predecessor's norm.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Source-factor deflation of short constant-column relations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4291_short_column_source_deflation/_proof|_proof]]: Primitive polynomial division and a bounded integer divisible by q^m prove deflation; an isolated-bit family shows why height must be charged.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The
[proof](_proof.md) is an elementary finite-word argument. It assumes
neither an ordinary integer realization nor a convergence conjecture.

In the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired-return construction]], degree plus
window length is the full macro-prefix precision. Deflation repairs an
identically zero source image and lowers a complete-height upper bound.
It does not prove nonzero evaluation at a particular seed:
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292 supplies a legal positive-integer counterexample to that additional inference]].

## Roadmap

The deflation proposition is proved at author standing. The same-seed
nonzero selection problem remains open and is not part of its conclusion.


## How to verify

Read the proof and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/_index|shared exact evidence, which states its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py
~~~
