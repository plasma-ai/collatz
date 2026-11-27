---
name: theory/g0_cycles/shifted_gcd/L2772_two_higher_crossing_exclusions
title: "L2772: Two higher crossing classes have no infinite ordinary pair"
desc: "Complete four- and seventeen-leaf covers reduce two new crossings to the S(1,4) contraction."
tags: []
sources: []
id: "L2772"
statement: "In the cell (3,5) partial map, no pair of positive ordinary integers at S(6,92583) or S(6,89738) has both paths infinite and permitted. The same is true of every high-sibling lift of either signature."
status: "proved"
tier: 0
depends_on: ["L2748", "L2755"]
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# L2772: Two higher crossing classes have no infinite ordinary pair

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2772_two_higher_crossing_exclusions/_proof|_proof]]: Author-recorded proof of L2772.

***

In the cell (3,5) partial map, no pair of positive ordinary integers at S(6,92583) or S(6,89738) has both paths infinite and permitted. The same is true of every high-sibling lift of either signature.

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

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_index|L2748 supplies the strong S(1,4) infinite-pair exclusion]]. [[theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_index|L2755 supplies equal-successor sibling replacement]].

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has no independent examination or Lean warrant.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact replay]] checks the retained mathematical inputs. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

## Roadmap

The stated argument is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded whole-return sketch]] states the remaining uniform return gap and preserves the open global bound.
