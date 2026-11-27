---
name: theory/g2_divergence/L4354_weighted_source_filter_deflation
title: "Weighted cost of dividing a source filter"
desc: "Repeated division by 128X-243 has an explicit binomial weighted cost, but source-free images can still lie on the fixed seed's zero line."
tags: []
sources: []
id: L4354
statement: |
  Let p>q>=1 be integers, r=p/q, n>=k>=1, and let
  gamma(X)=(qX-p)^k beta(X) have degree at most n. With
  U_r(a)=sum_i |a_i|r^i, one has
  U_r(beta)<=binom(n,k)p^(-k)U_r(gamma)<=(1+1/p)^n U_r(gamma).
  In the binary paired case p=243,q=128, if (gamma,t) belongs to
  Lambda_m(n) and q^m>2 sum|gamma_i|, integral source division
  produces (beta,t/(-115)^k) in Lambda_(m+k)(n-k), provided the
  displayed source divisibility holds in Z[X]. Its coefficient l1 norm
  is at most 115^(-k)sum|gamma_i|. This operation supplies no
  nonzero-evaluation guarantee for the divided polynomial.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:20:17Z
---

# Weighted cost of dividing a source filter

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4354_weighted_source_filter_deflation/_proof|_proof]]: Repeated division by 128X-243 has an explicit binomial weighted cost, but source-free images can still lie on the fixed seed's zero line.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) gives the conventions, deductions and scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch explains this result's role in the fixed-seed height problem]].

**How to verify.** Read the proof. From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared evidence specifies the finite inputs and controls]];
the infinite conclusions rest on the written arguments.

## Roadmap

The stated proposition is proved at author standing. A uniform selected-height
bound for one hypothetical positive divergent H2 orbit remains open and is not
part of this proposition.
