---
name: theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor
title: "A forbidden factor for bounded half-affine identity parses"
desc: "Every finite integer half-affine identity palette with bounded synchronous gaps omits an explicit binary factor, including under the native signed-three and positive-five maps."
tags: []
sources: []
id: "L11821"
statement: "Let T be any of the shortcut maps with odd branch (qx+b)/2 for (q,b)=(3,1),(3,-1),(5,1), and even branch x/2. For integers R,W>=1, consider an infinite binary tape parsed at clocks 0=t_0<t_1<... with gaps at most W, integral offsets |c_j|<=R, boundary parity equal to c_j modulo two, and words u_j,v_j, with u_j the tape segment from t_j through t_(j+1)-1, satisfying F_(v_j) composed with h_(c_j)=h_(c_(j+1)) composed with F_(u_j), where h_c(x)=(x-c)/2 and both words have length t_(j+1)-t_j. Put k=min{k>=1:2^k>R}. Every such input tape omits the factor 0^(2W+k)1^W. Consequently, for each 0<p<1, almost every Bernoulli(p) tape admits no eventual parse of this kind for any finite R,W. This is a symbolic obstruction, not a classification of ordinary integer tapes or of unbounded gaps."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T17:19:01Z
---

# A forbidden factor for bounded half-affine identity parses

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor/_proof|_proof]]: Every finite integer half-affine identity palette with bounded synchronous gaps omits an explicit binary factor, including under the native signed-three and positive-five maps.

[[theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor/evidence/_index|evidence/]]: A local entry point for exact witnesses and finite checks, with the infinite scope supplied by the mathematical proof.

***

**Statement.** Let T be any of the shortcut maps with odd branch (qx+b)/2 for (q,b)=(3,1),(3,-1),(5,1), and even branch x/2. For integers R,W>=1, consider an infinite binary tape parsed at clocks 0=t_0<t_1<... with gaps at most W, integral offsets |c_j|<=R, boundary parity equal to c_j modulo two, and words u_j,v_j, with u_j the tape segment from t_j through t_(j+1)-1, satisfying F_(v_j) composed with h_(c_j)=h_(c_(j+1)) composed with F_(u_j), where h_c(x)=(x-c)/2 and both words have length t_(j+1)-t_j. Put k=min{k>=1:2^k>R}. Every such input tape omits the factor 0^(2W+k)1^W. Consequently, for each 0<p<1, almost every Bernoulli(p) tape admits no eventual parse of this kind for any finite R,W. This is a symbolic obstruction, not a classification of ordinary integer tapes or of unbounded gaps.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md) supplies the stated scope. No independent review or formal verification is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/pointwise_returns/_index|The pointwise-return sketch]] separates this result from unchanged-source acquisition and the complete output-envelope obligation.

## Roadmap

The stated result is proved at author standing. The missing ordinary-source implications remain explicit in the linked research.

## How to verify

Read the proof and run the [[theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor/evidence/_index|scoped exact evidence]]:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11821_bounded_half_affine_forbidden_factor/evidence/main.py
```
