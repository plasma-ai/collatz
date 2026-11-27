---
name: theory/g0_cycles/shifted_gcd/L2767_bounded_expanding_component
title: "L2767: Bounded pairs leave an expanding return component"
desc: "A complete two-state cover and an increasing integer potential force bounded permitted pairs to coalesce."
tags: []
sources: []
id: "L2767"
statement: "For the cell (3,5) partial map F defined under Conventions, every pair of bounded infinite positive ordinary paths starting at S(1,-56) or S(2,-88) eventually coincides at equal clock. Thus these signatures and their high-sibling lifts cannot describe distinct phases of one primitive cycle. The conclusion does not assert coalescence for unbounded paths."
status: "proved"
tier: 0
depends_on: ["L2766"]
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# L2767: Bounded pairs leave an expanding return component

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2767_bounded_expanding_component/_proof|_proof]]: Author-recorded proof of L2767.

***

For the cell (3,5) partial map F defined under Conventions, every pair of bounded infinite positive ordinary paths starting at S(1,-56) or S(2,-88) eventually coincides at equal clock. Thus these signatures and their high-sibling lifts cannot describe distinct phases of one primitive cycle. The conclusion does not assert coalescence for unbounded paths.

## Conventions

In cell (delta,d)=(3,5), an allowed row on positive ordinary integers is

    2^(1+3k) F(u) = 3u + 5(8^k-1)/7,       k>=0.

Writing n(u)=14u-5, this is the exact physical row
(3n+5)/2^e=n(F(u)), with e=1+3k its exact valuation. The partial
map F is undefined if that valuation is not one modulo three.
S(l,a) denotes the pair (u,8^l u-a), l>=0 and a integral, with both
coordinates positive. A strict crossing satisfies l>=1 and
5(8^l-1)<21a and 14a<5(8^l-1).

Canonicalization replaces (l,a) by (l-2,(a-15)/64) while l>=2 and
a=15 modulo 64. At level zero the smaller value is placed first, giving
S(0,-|a|). The identity F(64v-15)=F(v) shows why a canonical replacement
preserves the two future paths after one row. The replacement need not be a
phase of the original cycle. A signature sequence always records both paths
at equal clock and their exact common-input affine expressions.


A high-sibling lift of S(l,a) is
S(l+2h,64^h*a+15*(64^h-1)/63), with h a nonnegative integer.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies the coalescing exit states and high-sibling interface]].

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has no independent examination or Lean warrant.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact replay]] checks the retained mathematical inputs. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

## Roadmap

The stated argument is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded whole-return sketch]] states the remaining uniform return gap and preserves the open global bound.
