---
name: theory/g0_cycles/shifted_gcd/L2770_first_crossing_maximum_descent
title: "L2770: First-crossing maximum descent fails on ordinary paths"
desc: "A positive ordinary 2281-row pair increases its maximum by over ten million at its next strict crossing."
tags: []
sources: []
id: "L2770"
statement: "For every finite pair of positive ordinary permitted paths in cell (3,5), starting at a strict crossing, the maximum of its two physical numerators strictly decreases by the first later strict crossing of its raw equal-clock affine signature, if such a crossing exists."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# L2770: First-crossing maximum descent fails on ordinary paths

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2770_first_crossing_maximum_descent/_refutation|_refutation]]: Author-recorded refutation of L2770.

***

For every finite pair of positive ordinary permitted paths in cell (3,5), starting at a strict crossing, the maximum of its two physical numerators strictly decreases by the first later strict crossing of its raw equal-clock affine signature, if such a crossing exists.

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


**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) has no independent examination or Lean warrant.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact replay]] checks the retained mathematical inputs. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

## Roadmap

The stated supplier is refuted at its quantified scope. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded whole-return sketch]] states the remaining uniform return gap and preserves the open global bound.
