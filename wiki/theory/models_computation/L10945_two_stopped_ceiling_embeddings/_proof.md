---
name: theory/models_computation/L10945_two_stopped_ceiling_embeddings/_proof
desc: "Exact ordinary-integer embeddings for two parity alphabets and their generalized Z-number consequence."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10945_two_stopped_ceiling_embeddings/_proof

***

Let the halted shortcut map be T(n)=n/2 for even n and
T(n)=(3n+1)/2 for odd n>1. A block word lists, in chronological order,
the parity of every source of its shortcut steps. An infinite survivor must
have one ordinary positive source and all its actual successive images.
Write DM(p,q,R) for termination of the stopped map g -> ceil(pg/q), allowed
only while g mod q belongs to R.

## The three-step alphabet

The complete affine block maps are (9n+5)/8 on n=3 mod 8 for 110,
and (9n+7)/8 on n=1 mod 8 for 101. A continuing endpoint is odd, so these
source classes strengthen to n=11 and 9 mod 16, respectively. Set
g=(n+5)/2. The two classes become g=0 and 7 mod 8, and their images satisfy
8g'=9g+e with e=0 and 1 respectively. This is precisely the ceiling map.
Conversely, those residues and n=2g-5 give the whole three native steps and
the same next integer. The smallest allowed positive g is 7, so every
boundary source in this converse is positive and above the halt. Direct
inspection of the blocks gives no internal halt. Thus infinite survivors
correspond in both directions.

## The eleven-step alphabet

The complete word maps have multiplier 2187/2048, offsets 2363 and 2491,
and source residues 2031 and 1647 mod 2048, in the stated word order.
Both source classes are 111 mod 128, so every infinite survivor has
n=128g-17. The identity 2363=17(2187-2048) gives
2048g'=2187g+e, with e=0 or 1. Requiring the actual next boundary to have
the same integer coordinate forces g=0 or 221 mod 2048. Conversely those
classes reconstruct every native parity and the same endpoint. The smallest
allowed positive g is 221; its corresponding native path and all larger
members avoid the halt. This proves the second equivalence.

The affine maps follow by repeatedly replacing a numerator pn+c by
3pn+3c+2^k at an odd step and increasing the power-of-two denominator at
every step. The retained checker derives these constants independently,
checks the full required residue moduli, and replays literal paths. The
infinite equivalence follows from the algebra and guards, not from samples.

## Generalized Z-number implication

For coprime q<p<2q, suppose lambda>0 satisfies
{lambda(p/q)^k}<1/q for all k>=0. Write lambda(p/q)^k=g_k+f_k, where
g_k is an integer and 0<=f_k<1/q. Then
e_k=qg_(k+1)-pg_k=pf_k-qf_(k+1) is an integer in (-1,2), hence is 0 or 1.
Consequently g_(k+1)=ceil(pg_k/q), with g_k=0 or -p^(-1) mod q.
Since g_k tends to infinity, a tail is a positive ordinary survivor of the
relevant stopped map. For 9/8 and 2187/2048 these are exactly the two
residue pairs above. Each corresponding DM statement therefore excludes its
generalized Z-numbers. In particular, Collatz implies both DM statements and
both nonexistence statements. No converse to Collatz and no implication about
classical Z_(3/2)-numbers is asserted.

The range condition matters: for p/q=7/3 and lambda=9/7, the two successive
fractional parts are 2/7 and 0, both below 1/3, but the charge is 2.
This is a local two-time counterexample to the unrestricted charge inference,
not an infinite Z-number. Nor do the A3 local guards imply the Z tail bound:
the actual block path 121 -> 137 -> 155 has charges 1,1, forcing a putative
Z_(9/8) initial fraction at least 17/81 > 1/8.

## Published problem connection and finite tests

Dubickas and Mossinghoff, *Lower bounds for Z-numbers*, Mathematics of
Computation 78 (2009), 1837–1851, Section 1, equation (1.1), pp. 1837–1838,
poses the stopped-ceiling family used here; its source card is
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|the published definition and problem family]].
The DOI is https://doi.org/10.1090/S0025-5718-09-02211-X.
Only that definition and posed problem are used. Every implication here is
derived above; no external exclusion theorem is assumed.

For each alphabet the evidence also constructs all 64 six-block charge
classes and tests 16 channel, direction, output and digit-swap variants of
the coefficient-two reader
0:(x+y+1,x+y+1), 1:(2x+y+1,x+y+1), seed (1,0).
Every variant has a negative drop. The negative-channel LSB output-x
variant fails on ordinary edges 750827 -> 844681 (drop -861500), and
18091409455810315288559 -> 19319293203055253679727
(drop -207507565916977097710). These are individual candidate failures,
not a joint-cone exclusion or an infinite-survivor exclusion.
