---
name: theory/g0_cycles/L1108_primitive_anchor_gauge
title: "Primitive transforms at different odd anchors are dyadic gauges"
desc: "A complete coefficient-level anchor identity, with primitive scale exactly one or one half."
tags: []
sources: []
id: L1108
statement: "Let 2<=K<A, let 0=q_0<...<q_(K-1)<A specify the actual rational shortcut 3x+1 cycle, and put g=gcd(A,K), C_i=floor(Ai/K), d_i=q_i-C_i, U f_i=2^(C_(i+1)-C_i)f_(i+1), and M=2^u U^(-h), where Ah-Ku=g and 1<=h<K. For j>=1 with K not dividing jh, normalize (1-M^j)(2^d_i y_i) by clearing its dyadic coefficients and dividing by the gcd of its integer matrix entries, and normalize its source with the same factor. At odd anchor m, put delta_p=1 if Ap mod K<Am mod K and zero otherwise. Relative to anchor zero, the normalized states and sources satisfy x^(m)_(p-m)=lambda_m*2^delta_p*x_p and b^(m)_(p-m)=lambda_m*2^delta_p*b_p, while c^(m)_(p-m)=c_p+delta_p-delta_(p+1), with lambda_m in {1,1/2}. The same row scaling holds for both integer coefficient entries. Consequently at most K/g anchored systems are distinct up to cyclic relabeling."
status: proved
tier: 0
depends_on: [L1090]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:43:35Z
---

# Primitive transforms at different odd anchors are dyadic gauges

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1108_primitive_anchor_gauge/_proof|_proof]]: Extended floor coordinates give the same row scaling for both coefficients; global primitive normalization leaves only scales one and one half.

[[theory/g0_cycles/L1108_primitive_anchor_gauge/evidence/_index|evidence/]]: Finite samples of the coefficient-level gauge identity and its integer controls; the general statement rests on the algebraic proof.

***

## Statement and conventions

The statement is in the frontmatter. All state indices are cyclic modulo K;
extend q_(i+K)=q_i+A and C_i=floor(Ai/K) to all integer indices, so d is
K-periodic. Reanchoring means rotating the actual word to the specified odd
state and rebuilding its floors and coefficients. The additive source is the
one in 2^c_i*x_(i+1)=3*x_i+b_i. Normalization concerns the coefficient
matrix acting on the original odd states, not the values of its output or the
gcd of its sources. The condition K not dividing jh keeps the two coefficient
columns of each row distinct.

**Dependency role.**
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies
the actual-cycle weighted shift, transform and source recurrence]].
The proof derives the primitive coefficient identity explicitly.

## Standing and scope

Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent
verification or Lean warrant is asserted. The identity holds in noncoprime
cells and does not require positivity, a near choice or a primitive word.
It does not assert preservation of valuations of pair differences or imply an
impossibility theorem for arithmetic arguments using the anchor family.

The coefficient normalization preserves integrality when the original cycle
is integral. The proof also explains the resulting source-aware spacing
consumer. The actual integer-cycle exclusion remains separate.

## Evidence

Run `uv run --no-sync python wiki/theory/g0_cycles/L1108_primitive_anchor_gauge/evidence/main.py`
from the repository root. The shared replay checks coefficients as well as
states, sources and labels on the stated finite samples and counterwords.
The unbounded identity rests on the algebraic proof, not those samples.

## Roadmap

The stated gauge identity is complete. Its role and limitations are recorded
in [[research/g0_cycles/all_anchor_near_spacing/_index|the all-anchor
spacing argument]], whose uniform spacing supplier has counterwords.
