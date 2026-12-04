---
name: theory/models_computation/L9718_integer_grouped_selector
title: "L9718: Integer normalization and the exact grouped selector"
desc: "An ordinary P/Q cut has a positive integral normalized coordinate; all grouped recovery choices reduce to prime-power homogeneous-sum divisibility."
tags: []
sources: []
id: L9718
statement: "For P=12122,Q=1212122, every positive ordinary mixed cyclic P/Q source has z=(13x-319)/93312 a positive integer congruent to 10 modulo 13 at every macro cut. Its normalized returns are 243z/256 and (2187z+1)/2048; conversely positive integral closed normalized orbits in that residue class recover ordinary P/Q sources. Put K_h=(2187^h-2048^h)/139. If g is the gcd of the maximal Q-run lengths, some L9705 grouping h|g with h>=2 and split 1<=i<h gives an integral target if and only if K_(ell^a)/K_(ell^(a-1)) divides z at a P input for some prime power ell^a|g. The choice h=ell^a,i=ell^a-ell^(a-1) suffices and inherits the positive same-type nonterminal closure and strict complete-height decrease. At a greatest ordinary macro cut, z=759037952 modulo 1863254016, hence x>=5448257644411. No success of the divisibility test is asserted for every ordinary source."
status: proved
tier: 0
depends_on: ["L9705"]
created: 2026-10-29T07:48:47Z
updated: 2026-10-29T07:48:47Z
---

# L9718: Integer normalization and the exact grouped selector

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9718_integer_grouped_selector/_proof|_proof]]: An ordinary P/Q cut has a positive integral normalized coordinate; all grouped recovery choices reduce to prime-power homogeneous-sum divisibility.

***

The [[theory/models_computation/L9718_integer_grouped_selector/_proof|proof gives the construction, every height charge, and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

For P=12122,Q=1212122, every positive ordinary mixed cyclic P/Q source has z=(13x-319)/93312 a positive integer congruent to 10 modulo 13 at every macro cut. Its normalized returns are 243z/256 and (2187z+1)/2048; conversely positive integral closed normalized orbits in that residue class recover ordinary P/Q sources. Put K_h=(2187^h-2048^h)/139. If g is the gcd of the maximal Q-run lengths, some L9705 grouping h|g with h>=2 and split 1<=i<h gives an integral target if and only if K_(ell^a)/K_(ell^(a-1)) divides z at a P input for some prime power ell^a|g. The choice h=ell^a,i=ell^a-ell^(a-1) suffices and inherits the positive same-type nonterminal closure and strict complete-height decrease. At a greatest ordinary macro cut, z=759037952 modulo 1863254016, hence x>=5448257644411. No success of the divisibility test is asserted for every ordinary source.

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

The normalization and the grouped selector are complete at author standing.
Whether a least ordinary source must pass one of these tests or have another
supplier remains open, as does L526.
