---
name: theory/g0_cycles/shifted_gcd/L2771_three_class_crossing_closure
title: "L2771: Three-class guarded first-crossing closure is false"
desc: "Ordinary paths from S(5,8048) first cross at new sixth- and seventh-level signatures despite the named guards."
tags: []
sources: []
id: "L2771"
statement: "Let R={S(5,8048),S(5,10472),S(5,11176)} in cell (3,5). Every finite pair of positive ordinary permitted paths from R whose path up to and including its first later canonical strict crossing avoids the guard set in Conventions has that next crossing in R. The assertion quantifies over ordinary finite paths, not only pairs already known to be on one cycle."
status: "refuted"
tier: 0
depends_on: ["L2773"]
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# L2771: Three-class guarded first-crossing closure is false

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2771_three_class_crossing_closure/_refutation|_refutation]]: Author-recorded refutation of L2771.

***

Let R={S(5,8048),S(5,10472),S(5,11176)} in cell (3,5). Every finite pair of positive ordinary permitted paths from R whose path up to and including its first later canonical strict crossing avoids the guard set in Conventions has that next crossing in R. The assertion quantifies over ordinary finite paths, not only pairs already known to be on one cycle.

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

The guard set consists of the 59 exact signatures listed in L2766 and
their high-sibling lifts; the L2758 terminals; S(1,-56) and S(2,-88);
strict crossings of level at most four; and a uniform high-shadow rejection.
The last guard follows the signed physical shadow -14a-5 and rejects only
when its first forbidden cumulative exponent sum is strictly less than 3l+1.
The theorem's finite guard set is specified here; it is not silently enlarged
when a later class becomes known.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2773_predecessor_residue_core/_index|L2773 supplies the infinite positive pasts in the strengthened counterexample]]. The basic finite-path counterexample needs no predecessor theorem.

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md) has no independent examination or Lean warrant.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact replay]] checks the retained mathematical inputs. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

## Roadmap

The stated supplier is refuted at its quantified scope. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded whole-return sketch]] states the remaining uniform return gap and preserves the open global bound.
