---
name: theory/g0_cycles/L1092_cycle_jump_complexity_bound
title: "A necessary bound on cycle jump complexity"
desc: "All-cell ordered-valuation bounds for arbitrary heights; bounded jump count and gcd give an effective finite remainder."
tags: []
sources: []
id: L1092
statement: "For a nontrivial positive integer shortcut cycle with K odd steps and A total steps, use any transform of L1090 and let W=sum_i|b_i|, s=#{i:1<=i<K,b_i!=0}, H=|Q|. If s>=1, then 3^(K-1)<H[2(3H+W)]^s; if s=0, then 3^(K-1)<=H. Using the published Rhin bound gives 3^(K-1)<[8WA^14]^(s+1). If h is also coprime to K, g=gcd(A,K), and J=#{i:q_i-C_i differs from q_(i-h mod K)-C_(i-h mod K)}, then for J>0 one has 3^(K-1)<[8(J+g)2^J A^14]^(J+g); for J=0 one has 3^(K-1)<[8gA^14]^g. These are necessary bounds, not cycle exclusions."
status: proved
tier: 0
depends_on: ["L1090"]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# A necessary bound on cycle jump complexity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1092_cycle_jump_complexity_bound/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1092_cycle_jump_complexity_bound/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

For a nontrivial positive integer shortcut cycle with K odd steps and A total steps, use any transform of L1090 and let W=sum_i|b_i|, s=#{i:1<=i<K,b_i!=0}, H=|Q|. If s>=1, then 3^(K-1)<H[2(3H+W)]^s; if s=0, then 3^(K-1)<=H. Using the published Rhin bound gives 3^(K-1)<[8WA^14]^(s+1). If h is also coprime to K, g=gcd(A,K), and J=#{i:q_i-C_i differs from q_(i-h mod K)-C_(i-h mod K)}, then for J>0 one has 3^(K-1)<[8(J+g)2^J A^14]^(J+g); for J=0 one has 3^(K-1)<[8gA^14]^g. These are necessary bounds, not cycle exclusions.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1092_cycle_jump_complexity_bound/evidence/main.py
```

The checker re-executes the transforms checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.

**Dependency roles.** [[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies the actual-orbit head identity]].
