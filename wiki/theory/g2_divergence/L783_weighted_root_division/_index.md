---
name: theory/g2_divergence/L783_weighted_root_division
title: Weighted root division, root agreement, and a closure criterion
desc: |
  L783: division by 729X-512 preserves the centered integer lift and
  contracts its norm. An explicit height threshold forces equal root
  multiplicities. Closure of the bounded span at unbounded normal
  indices would supply the missing arithmetic escape.
tags: []
sources: []
id: L783
statement: |
  Let eta be binary, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j},
  F(X)=sum_{j>=0}b_j X^j, and x=512/729. For r>=1 put d=2r,
  n=d+1, a=d+ceil(r/2), m=min_{0<=k<=d}(S_{a-k}-S_{d-k}),
  and L_k=2^{S_a-S_{a-k}}3^{S_{a-k}-m}. Let K_r be the rational
  kernel of the equations sum_{k=0}^d L_k u_k b_{j-k}=0 for
  d+1<=j<=3r. Write R(u)=(Q,P), where Q=sum L_k u_k X^k and
  P=trunc_d(QF). Put C(X)=729X-512 and
  T_r=2^{29r+9}/(n^2 3^{14r}). If u is in K_r cap Z^n and
  Q(x)=P(x)=0, then R(u)/C=R(v) for an integer v in K_r,
  with v_d=0 and ||v||_infinity<=||u||_infinity/217.
  If u!=0 and ||u||_infinity<T_r, Q and P have equal finite
  multiplicity at C. If also det(b_{i+j+1})_{0<=i,j<s}!=0,
  1<=s<=d, and 2s<=3r+1, that multiplicity is at most d-s.
  In particular a nonzero u with C^{d-s+1} dividing Q has
  ||u||_infinity>=T_r under these normal-index hypotheses.
  Put H_r=n^{16}3^{4r} and let U_r be the image under R of
  the rational span of every u in K_r cap Z^n with sup norm
  at most H_r. One has H_r<T_r for r>=512. Suppose eta is
  not eventually periodic and at unbounded normal indices s>=2,
  with r=ceil((2s-1)/3), the space U_r is closed under joint
  division: (Q,P) in U_r and Q(x)=P(x)=0 imply (Q/C,P/C)
  in U_r. Then F_2(x)!=A/217 for every integer A. Consequently
  this closure condition excludes a literal positive integer
  222/322 realization of eta, with anchor Z=y+1, actual individual
  depths and one even shortcut step after each depth. The closure
  condition is an additional hypothesis, not asserted for arbitrary eta.
status: proved
tier: 0
depends_on: [L777, L778]
created: 2026-10-21T04:33:31Z
updated: 2026-10-21T04:33:31Z
---

# Weighted root division, root agreement, and a closure criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L783_weighted_root_division/_proof|_proof]]: Opposite coefficient recursions preserve both centered prime factors.
The original valuation estimate gives a seed-independent root threshold.
A division-closed subspace with a one-dimensional evaluation image is
cyclic, contradicting the normal-index and bounded-span dimensions.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[_proof.md](_proof.md) proves the division and threshold statements
and the conditional closure consumer. It does not establish closure
of the bounded span or the uniform positive-realizer exclusion.
No independent examination or Lean warrant is claimed.

**Dependency roles.**
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778 supplies
the centered integral lift, its valuation and height estimates, and the
dimension and eventual forcing of the bounded span]].
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777 supplies
normal indices for an aperiodic source and the literal-realizer seed
identity and necessary aperiodicity]].

The root-agreement threshold does not require the seed identity. The
2-adic value of F is a unit for every binary source. Thus a proposed
construction of a bounded denominator with excessive multiplicity at x
is impossible at a normal index even without a realizer assumption.
Division of an arbitrary rational combination of bounded generators
is a different question from division of one bounded generator.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/_index|root-division
investigation]] states the missing integral relation condition, its
failure tests, and an explicit bounded basis on the retained normal
prefix. That finite basis is not an unbounded selection theorem.
The complete P5 and L528 implications remain open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/root_division/evidence/_index|exact
root-division and kernel-basis evidence]]. The unbounded conclusions
follow from the proof; finite tests check its algebra and named witnesses.

## Roadmap

The stated implications and lower bound are complete at author standing.
Prove joint-division closure for the actual bounded span at unbounded
normal indices, or construct an escaping bounded family there with
all integer height losses paid. The single-vector contraction does
not establish either missing statement.
