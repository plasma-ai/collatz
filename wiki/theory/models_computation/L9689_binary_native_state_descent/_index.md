---
name: theory/models_computation/L9689_binary_native_state_descent
title: "L9689: two native cut states give R/Q cycle descent"
desc: "A cyclic R/Q cover has an ordinary target of the same type and smaller whole maximum, using incoming congruences and two affine cut states."
tags: []
sources: []
id: L9689
statement: "Let R=(1,2,2) and Q=(1,1,2,2,1,2,2). Every positive ordinary cycle with a cyclic R/Q cover has a positive ordinary nonterminal target cycle with the same odd-step count n and exponent sum E and strictly smaller whole maximum. Use H_Q(u)=(4187u+12995)/2048 at a Q cut and H_R(u)=(4187u+9511)/3888 at an R cut. Transitions QQ, QR, RR, RQ have target words T=(2,1,2,2,1,2,1), I=(3,1), J=(2,2,1), K=(2,1,1,2,2,1,2,1), respectively. For a mixed positive rational cover with greatest cut U, the source maximum is (512U-476)/81; for U>=6838/187 the target maximum is at most (1071872U+709516)/177147. Their difference is at least 256(187U-6838)/177147. Ordinary R cuts are 3115 modulo 15552, so ordinary descent is strict. No cover of arbitrary ordinary sources is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T07:19:04Z
---

# L9689: two native cut states give R/Q cycle descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9689_binary_native_state_descent/_proof|_proof]]: Four affine transition identities, exact native cut congruences, telescoping type changes and complete global peak bounds.

***

The [[theory/models_computation/L9689_binary_native_state_descent/_proof|proof uses four exact word identities]],
the incoming five-exponent congruence at every R cut, and a global bound
on all target productions. It applies to every cyclic order and every
positive run length in this language.

**Standing.** Author-recorded tier 0, without independent or formal
verification. A globally least-height hypothetical ordinary countercycle
cannot have this cover. The target word need not have an R/Q cover, so the
statement alone does not exclude every ordinary cycle in the language.

## Verification

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

The [[research/models_computation/native_offset_descent/global_peak/evidence/_index|exact evidence]]
checks the affine identities, native residue classes, every production
line, finite integer paths and rational calibrations. A low rational
example increases its height, exhibiting the need for the ordinary lower
bound in the height argument.

## Roadmap

The conditional construction has no remaining author-proof obligation.
[[research/models_computation/native_offset_descent/global_peak/_index|Universal ordinary-source coverage]]
remains open. The conditional constructor makes no claim to resolve
universal cycle exclusion or to meet a separately reviewed keystone scope.
