---
name: theory/g2_divergence/L4101_finite_history_boundary_lifting
title: Every finite root prefix and boundary class admits every finite future
desc: |
  A simultaneous ternary, dyadic and real-phase construction realizes arbitrary finite histories in all 26 P5 boundary classes.
tags: []
sources: []
id: L4101
statement: |
  Use D, f_d, g_d, past, b, K_b and greedy roots as in L4100.
  Fix any finite word u over {2,3}; any class (s,d,kappa,delta,e)
  satisfying d,e in {2,3}, 0<=kappa<=delta<=1 and 0<=s<d-kappa;
  and any finite future word v over {2,3}, with terminal depth f
  in {2,3}, such that v starts with e when nonempty and f=e
  when empty. There are arbitrarily large positive boundary states
  z in that exact class, with past(z)-K_b(z)=s, maximizing
  predecessor of depth d, threshold decrement kappa, band decrement
  delta, and v_2(z)=e, whose greedy histories begin with u and whose
  forward histories realize v with terminal depth f. Their good
  roots are explicitly parametrized positive integers congruent
  to one modulo three. The parameter may depend on all prescribed
  data; no full-scale future or infinite positive realizer is asserted.
status: proved
tier: 0
depends_on: [L4100]
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Every finite root prefix and boundary class admits every finite future

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_proof|_proof]]: Explicit integer roots and independent congruence and real-phase choices realize every admissible class.

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/_index|evidence/]]: Optimization-safe exact constructions, literal rooted histories, residue coverage and rational certificates for all 26 boundary classes.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[proof](_proof.md) is elementary; the bounded checks in
[evidence](evidence/_index.md) are author checks, not independent
verification of the universal statement.

**Dependency role.**
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]]
supplies the exact greedy-root criterion and local boundary classes.
Every construction below is a positive integer history from a named
root. The prescribed future and the past belong to that same history.

The parameter varies with the prescribed prefix, class and future.
This excludes a fixed-window separator in any class, even after an
arbitrary finite greedy root-prefix has been fixed. It also excludes
coverage of all boundaries by finitely many families with a uniform
bound on the number of past runs. It does not establish a full hit,
a single infinite integer realizer, independence, or an entropy bound.

The construction extends the finite-cylinder obstruction illustrated by
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023's single family]]
to every local class. The proof does not consume L1023. Its consequence
for the open full-scale estimate is stated in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/_index|the general-boundary sketch]].

## Roadmap

The finite-history realization is complete at author standing. The
full-scale future inequality remains open: the root and boundary can
grow much faster than the length of the prescribed future. Holding
one numerical root fixed while extending its future is not proved.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/main.py`.
The evidence declares its finite ranges and rational interval checks.
