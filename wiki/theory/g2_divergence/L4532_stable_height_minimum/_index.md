---
name: theory/g2_divergence/L4532_stable_height_minimum
title: "A stable source minimum and the tenth-delay repair"
desc: "One ordinary minimum persists for all sufficiently large height exponents, and exponent twenty-four pays the tenth-delay source on its entire binary cylinder."
tags: []
sources: []
id: L4532
statement: |
  Put d(n)=v2(n+1), u(n)=(n+1)/2^d(n), and J_p(n)=2^d(n)u(n)^p.
  Every nonempty set S of ordinary positive integers has a unique minimum
  n_* in the lexicographic order (u(n),d(n)). This same n_* uniquely
  minimizes J_p on S for all sufficiently large integers p. In particular,
  if S is the divergent H2 set, n_* is pd, three modulo four, and not
  two modulo three. For the positive shortcut Collatz map, suppose n
  has the literal prefix 111110 (110)^10 1110 110 11. Then
  m=17*3^19*(27n+59)/2^38-2 is a positive integer of depth six,
  T^3(m)=B(T^36(n)), and J_p(m)<J_p(n) for every integer p>=24,
  where B(x)=x+Tx+T^2x-T^4x-T^5x. Every integer p<=23 fails
  this height comparison on that cylinder. If the entire input future
  from T^36(n) has unit-gap depth-two or depth-three returns, m is
  divergent H2. No ternary guard on n is needed. The lexicographic
  order does not have finite sublevels and supplies no finite-bank
  extraction with varying exponents.
status: proved
tier: 0
depends_on: [L4500, L4523]
created: 2026-10-27T12:35:00Z
updated: 2026-10-27T12:43:01Z
---

# A stable source minimum and the tenth-delay repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4532_stable_height_minimum/_proof|_proof]]: Odd-part minimization stabilizes the proper heights; an exact ratio pays every tenth-delay lift at exponent twenty-four.

[[theory/g2_divergence/L4532_stable_height_minimum/evidence/_index|evidence/]]: Exact rational thresholds, complete affine source identities, positive witnesses and signed/quinary controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review or whole-L528 exclusion is asserted.

This repairs original-source payment for one binary cylinder by changing
the height used to choose the minimum. It does not contradict
[[theory/g2_divergence/L4529_changed_phase_pullback_boundary/_index|L4529's obstruction for the fixed exponent nine]].
It also does not change an already chosen minimum of $J_9$ into a
minimum of $J_{24}$. The lexicographic choice in the statement is the
way to keep one original minimum while choosing a sufficiently large
exponent afterward.

**Dependency roles.**
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523 supplies the minimum's pd and congruence properties for every integer exponent at least nine]].
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies the literal divergent H2 continuation under the entire D23 hypothesis]].
The construction supplies no such continuation from arbitrary H2 data.

The displayed source is the same literal operation as in
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526]].
Its price at the tenth delay depends on the chosen height. At the
eleventh delay its odd part exceeds the input's odd part, so merely
increasing the exponent does not repair that formula.

## How to verify

Read the [proof](_proof.md) and run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4532_stable_height_minimum/evidence/main.py
~~~

## Roadmap

The fixed-minimum lemma and tenth-delay family are complete at author
standing. Uniform payment at later delays and arbitrary-H2 continuation
remain open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted original-source sketch]].
