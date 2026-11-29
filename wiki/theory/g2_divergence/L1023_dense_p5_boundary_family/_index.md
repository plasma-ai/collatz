---
name: theory/g2_divergence/L1023_dense_p5_boundary_family
title: A dense family of exact P5 past-boundary states
desc: |
  An explicit family with maximal rooted past word 3^a 2 meets every
  finite P5 future cylinder while satisfying the first-boundary
  inequality at its own dyadic scale.
tags: []
sources: []
id: L1023
statement: |
  Put D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d z+2^d)/2^(d+1)
  and g_d(z)=2^d(2z-1)/3^d for d in {2,3}. An admissible inverse
  is an integral g_d(z)>=4; past(z) is the maximum total inverse
  odd count. Write b(z)=floor(log_2 z) and K_b=min{k:3^k>2^(b+1)}.
  For every integer a>=6 with a=1 mod 5, set k=3a+2,
  Z_a=7(3^k-1)/22 and R_a=(28*16^a-8)/11. These are positive
  integers. If Z_a is in D, its maximal inverse history has root
  R_a and forward depth word 3^a 2, past(Z_a)=k and time 4a+3.
  With U=g_2(Z_a), s=k-K_b(Z_a) and
  kappa=K_b(Z_a)-K_b(U), one has s in {0,1} and
  0<=s<2-kappa. For every M>=3 and r=0 mod 4 there are arbitrarily
  large such a with Z_a=r mod 2^M. In particular every finite depth
  word over {2,3}, with prescribed terminal depth two or three,
  occurs forward from some such Z_a in D, at arbitrarily large
  scales. For every ell>=0 there are also arbitrarily large such
  Z_a with exact P5 future time 4ell, where the exit block is not
  counted. The parameter may depend on the prescribed word.
status: proved
tier: 0
lean: Collatz.L1023.claim
depends_on: []
created: 2026-10-25T02:11:14Z
updated: 2026-11-29T00:56:32Z
---

# A dense family of exact P5 past-boundary states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1023_dense_p5_boundary_family/_proof|_proof]]: Exact rooted ancestry, the dyadic-band inequality, and elementary unit-group lifting give all finite future cylinders.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[proof](_proof.md) is elementary and supplies actual finite positive
integer histories. It supplies no fixed positive infinite realizer. The
declaration named in the `lean:` field, `Collatz.L1023.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded (tier 0). The Lean statement is narrower than
this card in one clause: it asserts the bounds on s and kappa only in the
case Z_a in D, while the statement above and the [proof](_proof.md) give
them for every a>=6 with a=1 mod 5.

The construction sharpens the obstruction in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_transitions|the full-joint boundary reduction]]:
even the exact root and past threshold do not exclude any fixed
finite future pattern. The scale-dependent predicate is retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/_index|the boundary arithmetic argument]].

## Roadmap

The finite-cylinder realization and exact maximal ancestry are proved.
The parameter can grow much faster than the future precision. No
future reaching the starting point's dyadic scale is asserted.
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]]
limits such a crossing when the future has few constant-depth runs.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence/_index|literal-history and modular-lifting checks]].
The all-length statement rests on the proof, not the finite checks.
