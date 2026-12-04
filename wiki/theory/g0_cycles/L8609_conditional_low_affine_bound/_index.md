---
name: theory/g0_cycles/L8609_conditional_low_affine_bound
desc: "Adaptive primitive expansion isolates the full affine-constant hypothesis needed for conditional LOW exclusion."
tags: []
sources: []
id: L8609
statement: "Consider actual normalized differences of two nonzero BOD ordinary pairs or canonical presentations supported in a fixed O(log K) initial interval as K tends to infinity. Assume a source height lower bound h>=log2(K)-O(1), local height span W<=C_W*h, and actual content V=max(s_j+log2(3)*t_j)<=b*h. Fix delta>0 with b+2*delta<1. Adaptive expansion of each primitive divisor g_j>=2^(delta*h) as a geometric quotient, retaining smaller divisors in G_s, gives at most N=24+12*ceil(C_W/delta) pure-unit terms for G_s*Lambda. Every nonempty zero-subsum-free remainder has B_star=max|z_i|/G_s>=2^(-(b+2*delta)*h)/8 and projective height log2(Q)<=A*h for fixed A. Assume SU-infinity-N as stated in the proof and that some such remainder obeys the full affine bound |C|<=A0*B_star*2^(d*h), with fixed A0>0 and d<1. Then the actual gap Z=Lambda*x_a+C is eventually either zero or has |Z|>=2; the zero-slope case needs no S-unit premise."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:35:31Z
---

# theory/g0_cycles/L8609_conditional_low_affine_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8609_conditional_low_affine_bound/_proof|_proof]]: Adaptive primitive expansion gives an absolute surviving amplitude floor and an explicit conditional LOW exclusion.

***

Consider actual normalized differences of two nonzero BOD ordinary pairs or canonical presentations supported in a fixed O(log K) initial interval as K tends to infinity. Assume a source height lower bound h>=log2(K)-O(1), local height span W<=C_W*h, and actual content V=max(s_j+log2(3)*t_j)<=b*h. Fix delta>0 with b+2*delta<1. Adaptive expansion of each primitive divisor g_j>=2^(delta*h) as a geometric quotient, retaining smaller divisors in G_s, gives at most N=24+12*ceil(C_W/delta) pure-unit terms for G_s*Lambda. Every nonempty zero-subsum-free remainder has B_star=max|z_i|/G_s>=2^(-(b+2*delta)*h)/8 and projective height log2(Q)<=A*h for fixed A. Assume SU-infinity-N as stated in the proof and that some such remainder obeys the full affine bound |C|<=A0*B_star*2^(d*h), with fixed A0>0 and d<1. Then the actual gap Z=Lambda*x_a+C is eventually either zero or has |Z|>=2; the zero-slope case needs no S-unit premise.

Standing: author-recorded, tier 0. No independent verification or integer-cycle conclusion is asserted.

[[theory/g0_cycles/L8609_conditional_low_affine_bound/_proof|The full proof]] gives the argument with its exact hypotheses. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|The shared executable evidence]] rebuilds the retained finite obligations and witnesses.

## Roadmap

The affine residual bound remains open, and the external S-unit source proof is not accepted here. The adaptive algebra also feeds [[theory/g0_cycles/L10885_conditional_low_response_avoidance/_index|a separate conditional LOW response proof]] that bypasses that bound. Neither conditional implication solves the full supplier or L526. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|complete supplier sketch]] retains the remaining rational and integral gaps.
