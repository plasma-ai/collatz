---
name: theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank
title: "L10117: Universal boundary first-return rank descent"
desc: "Universal boundary first-return rank descent."
tags: []
sources: []
id: "L10117"
statement: "In the positive ordinary (3,5) cell with physical numerator n=14U-5 and exact permitted exponents e=1 modulo three, let S(l,a)=(u,8^l*u-a) in slope order. Let B={(8,6400640),(8,10394775)} and let H be B together with the twelve internal states of L10115. Every permitted positive ordinary equal-clock excursion starting in B and ending at its first subsequent visit to H strictly decreases R(l,a,u)=2^l*u, including when the source input is supplied by the S(4,0) reduction of L10115."
status: "refuted"
tier: 0
depends_on: ["L10115"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# L10117: Universal boundary first-return rank descent

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_refutation|_refutation]]: Exact bridge, parametric coast and positive ordinary first-H counterexample.

[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/evidence/_index|evidence/]]: Direct integer replay of increasing first returns and their bridge.

***

The [refutation](_refutation.md) gives a 102-row bridge to S(4,0),
an arbitrary common coast, and the exact five-row return to B1. With
160 coast rows the full B1 return has 267 rows and increases u; its
first H entry at row 266 also increases R. Every row is an ordinary
positive integer row from one common input. The source is supplied by
the original level-four reduction and has reduced denominator five.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|L10115 defines the target states and the source supplier]].
The witness replays that supplier directly. Its finite reductions and
24 explicitly nonexhaustive tests remain valid.

**Standing.** Refuted at author-recorded tier 0. No independent examination
or Lean warrant is asserted. This is a refutation of the stated supplier,
not of the shifted-gcd target and not an ordinary closed cycle.

The positive-signed-level result in
[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/_index|L10116]] survives. The exact affine family has
[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_index|a cyclic-divisor constraint and scoped closing exclusions]],
while unbounded closing remains open in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|research argument]].

**How to verify.** Follow the full command and declared coverage in the
[local evidence instructions](evidence/_index.md).

## Roadmap

The stated universal supplier is refuted. Actual ordinary cyclic closure
remains open; a finite increasing return does not settle it. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|boundary-return sketch]]
records the surviving implications and precise remaining gap.
