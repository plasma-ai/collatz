---
name: theory/models_computation/L9719_full_anchor_height_obstruction
title: "L9719: A distinct recurring anchor and a full-pass height obstruction"
desc: "An explicit fifteen-phase anchor refutes five-phase rigidity; indefinite Q continuation prevents its complete use after a greatest P/Q cut."
tags: []
sources: []
id: L9719
statement: "The positive 3u+13 cycle (131,203,311,473,179,275,419,635,959,1445,1087,1637,1231,1853,1393) has exact exponent word w=111311111212125 of type (15,24), not a repetition of a five-letter word. Put P=12122,Q=1212122,c=319/13,cQ=-3767/139 and T(x)=(16x-4)/3. In a finite affine state system with identities F_target H_in=H_out F_source, positive target exponent words, indefinite Q continuation from H, and preservation of odd count and exponent sum on every closed state path, H(cQ)<0. If H(x)=lambda(x-c)+t, lambda>0, and t is a label of the displayed cycle divided by 13, then a complete corresponding rotated target pass beginning at H(X), X>c, contains a production greater than T(X). Its limiting charged slope is at least 3811160241/536870912>16/3 and its value at c is 5572/13>T(c). This is a restriction on these constructors, not an ordinary-cycle exclusion."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:48:47Z
updated: 2026-10-29T07:48:47Z
---

# L9719: A distinct recurring anchor and a full-pass height obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9719_full_anchor_height_obstruction/_proof|_proof]]: An explicit fifteen-phase anchor refutes five-phase rigidity; indefinite Q continuation prevents its complete use after a greatest P/Q cut.

***

The [[theory/models_computation/L9719_full_anchor_height_obstruction/_proof|proof gives the construction, every height charge, and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

The positive 3u+13 cycle (131,203,311,473,179,275,419,635,959,1445,1087,1637,1231,1853,1393) has exact exponent word w=111311111212125 of type (15,24), not a repetition of a five-letter word. Put P=12122,Q=1212122,c=319/13,cQ=-3767/139 and T(x)=(16x-4)/3. In a finite affine state system with identities F_target H_in=H_out F_source, positive target exponent words, indefinite Q continuation from H, and preservation of odd count and exponent sum on every closed state path, H(cQ)<0. If H(x)=lambda(x-c)+t, lambda>0, and t is a label of the displayed cycle divided by 13, then a complete corresponding rotated target pass beginning at H(X), X>c, contains a production greater than T(X). Its limiting charged slope is at least 3811160241/536870912>16/3 and its value at c is 5572/13>T(c). This is a restriction on these constructors, not an ordinary-cycle exclusion.

Digit strings are positive exponent words in application order. Complete
height includes every unhalved production 3x+1. Rational fixtures are
calibrations, not ordinary countercycles. The formal negative fixed point is used only to restrict a proposed
constructor; it does not exclude a positive ordinary source.

## Verification and remaining gap

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The exact executable evidence]] reconstructs the
finite word identities and coefficient comparisons. The prose supplies
the unbounded quantifiers. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/_index|The source-coverage sketch]]
keeps universal ordinary coverage open.

## Roadmap

The anchor and the obstruction are complete at author standing.
Source-restricted Q continuation, transient states, universal ordinary
coverage and L526 remain open.
