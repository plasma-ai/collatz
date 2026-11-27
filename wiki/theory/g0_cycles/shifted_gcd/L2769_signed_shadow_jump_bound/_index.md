---
name: theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound
title: "L2769: Rejected signed shadows bound local exponent jumps"
desc: "An explicit rejected ordinary signed shadow bounds a pair transition without an arbitrary exponent cutoff."
tags: []
sources: []
id: "L2769"
statement: "At S(l,a) in cell (3,5), suppose both positive ordinary paths are infinite and permitted, and let their next exponents be 1+3k_P and 1+3k_Q. For C=21a-5(8^l-1)!=0 put s=v2(C), H=C/2^s. Either l+k_P=k_Q=t with 3t<s, or s=3min(l+k_P,k_Q). In the unequal case set j=|l+k_P-k_Q|. If the signed ordinary 3n+5 shadow starting at -H when l+k_P>k_Q, or at +H when l+k_P<k_Q, first has a forbidden exponent at cumulative exponent sum S, then 3j<=S. The two congruences in the proof give the exact common-input cylinder for each remaining exponent pair. An unresolved or periodic shadow supplies no bound."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# L2769: Rejected signed shadows bound local exponent jumps

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound/_proof|_proof]]: Author-recorded proof of L2769.

***

At S(l,a) in cell (3,5), suppose both positive ordinary paths are infinite and permitted, and let their next exponents be 1+3k_P and 1+3k_Q. For C=21a-5(8^l-1)!=0 put s=v2(C), H=C/2^s. Either l+k_P=k_Q=t with 3t<s, or s=3min(l+k_P,k_Q). In the unequal case set j=|l+k_P-k_Q|. If the signed ordinary 3n+5 shadow starting at -H when l+k_P>k_Q, or at +H when l+k_P<k_Q, first has a forbidden exponent at cumulative exponent sum S, then 3j<=S. The two congruences in the proof give the exact common-input cylinder for each remaining exponent pair. An unresolved or periodic shadow supplies no bound.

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


**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has no independent examination or Lean warrant.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact replay]] checks the retained mathematical inputs. From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/main.py
```

## Roadmap

The stated argument is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns|The guarded whole-return sketch]] states the remaining uniform return gap and preserves the open global bound.
