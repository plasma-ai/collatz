---
name: theory/models_computation/L9716_boundary_peak_descent
title: "L9716: Boundary descent with an exact peak-profile criterion"
desc: "A two-state P/Q constructor has an exact two-line whole maximum, no conductor gate, and descent when a greatest expansion-run entrance begins a run of length at least fifteen."
tags: []
sources: []
id: L9716
statement: "Put P=12122, Q=1212122 and T(x)=(16x-4)/3. For every positive ordinary nonterminal mixed cyclic P/Q source, let X be its greatest macro cut, Z its greatest maximal Q-run entrance, and M=T(X). The two-state constructor H=(777397x-1294807)/629856, G=(777397x-1901335)/629856, with rows H:P/12212->H, H:Q/1121132->G, G:P/31112->H, G:Q/2121212->G, yields a positive ordinary nonterminal same-type target with exact complete maximum max((777397X+25097)/147456,(777397Z-588919)/55296). It descends if and only if 294912X>777397Z-515191. If a Q-run at a greatest entrance has length at least 15, the target maximum equals 1684/13+(777397/786432)(M-1684/13)<M, independently of other run lengths and conductor resonance."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:48:47Z
updated: 2026-10-29T07:48:47Z
---

# L9716: Boundary descent with an exact peak-profile criterion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9716_boundary_peak_descent/_proof|_proof]]: A two-state P/Q constructor has an exact two-line whole maximum, no conductor gate, and descent when a greatest expansion-run entrance begins a run of length at least fifteen.

***

The [[theory/models_computation/L9716_boundary_peak_descent/_proof|proof gives the construction, every height charge, and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Put P=12122, Q=1212122 and T(x)=(16x-4)/3. For every positive ordinary nonterminal mixed cyclic P/Q source, let X be its greatest macro cut, Z its greatest maximal Q-run entrance, and M=T(X). The two-state constructor H=(777397x-1294807)/629856, G=(777397x-1901335)/629856, with rows H:P/12212->H, H:Q/1121132->G, G:P/31112->H, G:Q/2121212->G, yields a positive ordinary nonterminal same-type target with exact complete maximum max((777397X+25097)/147456,(777397Z-588919)/55296). It descends if and only if 294912X>777397Z-515191. If a Q-run at a greatest entrance has length at least 15, the target maximum equals 1684/13+(777397/786432)(M-1684/13)<M, independently of other run lengths and conductor resonance.

Digit strings are positive exponent words in application order. Complete
height includes every unhalved production 3x+1. Rational fixtures are
calibrations, not ordinary countercycles. A smaller target excludes the
source hypotheses for a globally least ordinary nonterminal cycle; it
does not independently exclude every source in the language.

## Verification and remaining gap

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The exact executable evidence]] reconstructs the
finite word identities and coefficient comparisons. The prose supplies
the unbounded quantifiers. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/_index|The source-coverage sketch]]
keeps universal ordinary coverage open.

## Roadmap

The stated constructor criterion is complete at author standing. Universal
ordinary source coverage, and with it L526, remains open.
