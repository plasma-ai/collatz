---
name: theory/g2_divergence/L4398_binary_two_ended_lifts
title: Exact two-ended binary lifts and the minimum-dependent extension test
desc: "Four integral CRT lifts retain both endpoint carries and the complete original source; infinitely many scale-growth steps suffice, while a proposed finite-state quotient fails."
tags: []
sources: []
id: L4398
statement: |
  Let P=243, Q=128, D=115, F(Qa+s)=Pa+s for s in {0,1}, and restrict
  positive integers to y=107 mod D. Put M_n=D(PQ)^n. A canonical depth-n
  cell has center r in [0,M_n), original source l, endpoint u and its
  2n-letter word. For each s,t in {0,1}, there is exactly one k in [0,PQ)
  satisfying k=(s-l)/(D Q^(2n)) mod P and k=(t-u)/(D P^(2n)) mod Q.
  Its child is r'=r+M_n k, l'=[Q(l+D Q^(2n)k)+Ds]/P,
  u'=[P(u+D P^(2n)k)-Dt]/Q. Starting at (107,107,107), these enumerate
  every canonical cell exactly once. If P mu_n<M_n, the inequality
  mu_(n+1)>=P mu_n holds exactly when no cell r<P mu_n has both
  l mod P and u mod Q in {0,1}. Infinitely many such scale-growth steps
  imply divergence of the original source minima, hence binary integer
  exclusion by L4396. No uniform or infinite occurrence of those steps
  is proved. The state (l mod PQ,u mod PQ,floor(r/(PQ)^n),
  [r mod(D P^n)-r mod P^n]/P^n) does not determine its child states.
status: proved
tier: 0
depends_on: ['L4396']
created: 2026-10-27T16:47:25Z
updated: 2026-12-09T08:08:24Z
---

# Exact two-ended binary lifts and the minimum-dependent extension test

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4398_binary_two_ended_lifts/_proof|_proof]]: Exact endpoint slopes determine four CRT children; the full source identity gives a sufficient infinite growth criterion and a legal counterexample refutes a finite quotient.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
contains the exact recurrence, sufficient growth implication and legal
counterexample to the displayed finite-state closure. That counterexample
lies outside the interval in the minimum-dependent question.

[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 supplies the exact center-source identity]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_carries|The carry analysis states the unresolved short-interval bound and the finite depth-24 exclusion]].

**How to verify.** Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
It reconstructs the recurrence, checks both counterexample prefixes as
literal positive Collatz histories, and regenerates the entire finite
short interval. No binary-to-arbitrary-H2 extraction is claimed.

## Roadmap

The stated two-ended CRT lifts, growth criterion, and finite-state counterexample are closed at author standing (tier 0; no independent review or Lean formalization). Establishing the short-interval bound and arbitrary-H2 extraction in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_carries|the binary-carries analysis]] remains open.
