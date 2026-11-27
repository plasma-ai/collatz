---
name: theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning
title: 'L1173: composite conductor pinning with full top rises'
desc: A fixed complete entry description pins one conductor modulo a power of two; a bounded-gap deep successor has only an inverse-square-root crossing probability bound.
tags: []
sources: []
id: L1173
statement: Fix an odd integer R_0, positive integer top rises t_1,...,t_k, integer conductor offsets C_0=0,...,C_(k-1), and integers h_i with h_1 odd. Put T=sum_i t_i>=3. All integers N with N-C_(i-1)>=0 for which integer cores satisfy R_(i-1)=h_i 3^(N-C_(i-1))+2^(t_i)R_i lie in one residue class modulo 2^(T-2). For fixed n>=1, 0<epsilon<1/2, integer g_0>=1 and odd R prime to three, consider 1<=N<=n, 1<=g<=g_0 with |R|<=epsilon 3^N and r=center_(3^N)(R2^(-g)) satisfying |r|<=epsilon 3^N and v_2(r)>=ceil(log_2 n)+2. There are at most epsilon(1+2^g_0)+1 distinct such N, and none if epsilon(1+2^g_0)<1. For an actual black marked entry with remaining depth s under the independent Pascal-pair law, the probability that its next stopped black entry has gap at most g_0 and depth at least ceil(log_2 n)+2 is at most C_(epsilon,g_0)/sqrt(1+s)+C exp(-cs).
status: proved
tier: 0
depends_on: [L1154]
created: '2026-10-24T21:00:00Z'
updated: 2026-10-24T21:09:00Z
---

# L1173: composite conductor pinning with full top rises

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning/_proof|_proof]]: Full top rises fix a two-adic unit coefficient; first-passage atom bounds convert a bounded successor-conductor count into a polynomial crossing bound.

***

## Statement

Fix an odd initial core R_0, positive full top rises t_1,...,t_k,
conductor offsets C_0=0,...,C_(k-1), and integers h_i with h_1 odd.
Let T=sum t_i>=3. Any integer chain

    R_(i-1)=h_i 3^(N-C_(i-1))+2^(t_i)R_i,
    N-C_(i-1)>=0,

pins N to one residue class modulo 2^(T-2). Thus an interval of
length less than 2^(T-2) contains at most one possible N.
The full rises include the white gaps. Fixing depths alone does
not fix the coefficient that enters this pinning statement.

There is a narrower successor count that does not require fixing
each gap and depth. Let 1<=N<=n, 1<=g<=g_0, R odd and prime to three,
0<epsilon<1/2, |R|<=epsilon 3^N, and

    r=center_(3^N)(R2^(-g)),  |r|<=epsilon 3^N,
    v_2(r)>=ceil(log_2 n)+2.

There are at most epsilon(1+2^g_0)+1 different admissible N.
For an actual black marked entry of remaining depth s, this gives

    P(next stopped black entry has gap<=g_0 and depth>=ceil(log_2 n)+2)
       <=C_(epsilon,g_0)/sqrt(1+s)+C exp(-cs).

The probability is conditional on the starting entry and its history;
future independent Pascal-pair increments retain their original law.
Censoring at the horizontal horizon only decreases the event.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154 supplies the actual entry recurrence and its full-top-rise and remaining-depth conventions]].
The [proof](_proof.md) proves pinning, the elementary first-passage
bounds used for the successor estimate, and the missing-gap warning.

## Standing and verification

**Proved, author-recorded (tier 0).** The proof uses integer congruences,
the order of three modulo powers of two, and elementary bounds for
independent geometric pairs. No independent review, Lean proof, or
numerical asymptotic premise is retained. The displayed finite arithmetic
examples can be checked directly from their integers.

The results retain one integer frequency in the actual application.
Sign reversal preserves the counts and probabilities. The pinning
identity also exists at base five; it supplies no positive mixing rate
there or here. No individual positive-integer orbit is constrained.

## Roadmap

The fixed-description and local successor assertions have no remaining gap.
They do not bound the total weighted collection of growing descriptions.
The [[research/models_computation/tao_power_rate/tree_and_pinning|research sketch locates the uncharged transition integers, gaps, and logarithmic crossing costs]].
That global arithmetic input remains open.
