---
name: theory/g2_divergence/L4575_affine_six_digit_transfer/_proof
title: "Proof: Six-digit affine ternary transfer bound"
desc: "A finite causal transfer bounds every affine character with a legal lowest ternary plateau, uniformly in all higher groups."
tags: []
sources: []
created: 2026-10-28T11:54:18Z
updated: 2026-10-28T11:54:18Z
---

# Proof: Six-digit affine ternary transfer bound

***

## Coherent and affine coordinates

Write C_k(j)=c_k(j/3^k) for 0<=j<3^k. Each code is constant on
[j/3^k,(j+1)/3^k). Removing a common factor 3^a is legitimate:
replace uniform y by 3^a y mod 1; all remaining integer frequencies
and offsets then give the same distribution.

At layer l, every frequency divisible by three contributes a sign
depending only on the future coordinate 3^(l+1)y mod 1. Allow that
entire contribution to be an arbitrary function of this coordinate.
This enlarges the possible common-zero events.

Condition on 3^k y mod 1=z. The 3^k preimages have equal weights.
For a lowest pair m,2m, multiplication by m and the translation from
the first affine offset relabel these leaves. Since 3 does not divide
m, the relabeling is invertible modulo 3^j at every level and preserves
the successive-future partitions. The first affine argument can be
written (j+u)/3^k, 0<=u<1, after the relabeling. If delta is the second
offset minus twice the first, the second code is determined by
K=floor(2u+3^k delta) modulo 3^k. Thus the complete lowest-pair label is

    L_j=C_k(j) XOR C_k((2j+K) mod 3^k), 0<=K<3^k.

All continuous offsets are included by these finitely many K. Floor
endpoints have measure zero. No inverse to multiplication by m on
the real circle is assumed; the inverse is on each finite fiber.

## Exact causal maximum

Give every leaf weight one. For each remainder modulo 3^(k-1), sum
its three weights separately by bit zero of L_j and keep the larger
sum. Repeat with bit one and remainder modulo 3^(k-2), continuing
to the root. The retained weight is the maximum number of successful
leaves when each higher sign is an arbitrary function of its future.
This follows by backward optimization at every node. After one
collapse, the remaining bits of L_j depend only on the remainder,
so truncating the label list is valid.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/_index|retained transfer routine]] enumerates every
K for each k through six. It obtains the following maxima:

| k | Maximum successful leaves | Denominator |
|---|---:|---:|
| 1 | 3 | 3 |
| 2 | 7 | 9 |
| 3 | 17 | 27 |
| 4 | 41 | 81 |
| 5 | 99 | 243 |
| 6 | 239 | 729 |

At depth six the maximizing K are 182,305,344,359,362,365,368,371,
386,425,548. An independently implemented enumeration of all sixteen
depth-two policies agrees with the collapse for every K at that
depth. These are author checks, not independent verification standing.
No conjectured formula at larger depth is used. A single lowest row
instead has labels C_k(j); each collapse retains two equal-weight
branches, giving 2^k leaves. At k=6 this is 64/729.

The finite maximum applies on every conditioned fiber. Integrating
the fiber bound proves the statement. Every selected subset of a
legal ternary clock has the required lowest plateau: ceil(s log_3 2
-theta) stays constant for at most two adjacent rows, whose frequencies
have ratio two.

## Why three-layer conditional contraction is insufficient

Set delta=14/27 and y=(j+u)/27 with 0<u<1/2. Then
c_3(y)=c_3(2y+delta) exactly for

    j=2,4,6,7,11,13,15,19,20,22,24.

Its conditional mass is 11/27>2/5 on this interval of future
coordinates. The full-period pair mass is 8/27, verified by a separate
exact endpoint sweep. Thus conditioning can raise the mass even at
the legal lowest pair. This does not contradict the full-period pair
theorem. The causal maximum at five layers is also 11/27, whereas
the six-layer envelope is below 2/5.

The bound concerns real phase functions, not an ordinary integer
Collatz orbit. It does not supply a short-interval estimate or
primitive nonzero certificate. With multiplier five a lowest plateau
may have three rows, outside the hypothesis.
