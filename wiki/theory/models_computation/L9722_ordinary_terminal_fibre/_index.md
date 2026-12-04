---
name: theory/models_computation/L9722_ordinary_terminal_fibre
title: "L9722: An ordinary finite-source family with a smaller terminal target"
desc: "Local native integrality and strict complete-height decrease coexist with terminal absorption; the explicit family fails the next required source-language prefix."
tags: []
sources: []
id: L9722
statement: "Put P=12122,Q=1212122,A=PPQ,B=PQ. For every integer t>=0 let kappa=78151589168+125524238436t, k=(5*2^kappa-22000034)/3^16, z=35963591262208+2^46 k and x=(93312z+319)/13. These give a positive ordinary finite source segment with an ordinary incoming Q and outgoing AB, and z is integral congruent to 10 modulo 13. The native target starting at z/128+1 has exponents (2,2,2,2,1,2,5,4,6,2,2,1,2,1,4,kappa+1,4) and ends at 1. Its complete prefix maximum is 3z/128+4, strictly below the actual incoming-Q/AB source maximum (16x-4)/3. The target even count is kappa+43. Every source in this family leaves the A/B language at step 34 and the P/Q language at step 35, so no recurring source or closed countercycle is asserted."
status: proved
tier: 0
depends_on: ["L9720"]
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:40:54Z
---

# L9722: An ordinary finite-source family with a smaller terminal target

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9722_ordinary_terminal_fibre/_proof|_proof]]: One modular exponent progression makes the finite source ordinary while forcing the variable target production to be ten times a power of two.

***

The [_proof.md](_proof.md) constructs the family without expanding its
enormous integers. This is author-recorded tier 0, without independent
or formal verification. It refutes an inference from local integrality
and height to nonterminality. It does not refute recovery using an entire
closed ordinary source, since these finite sources fail the next required
language prefix.

**Dependency role.**
[[theory/models_computation/L9720_finite_source_escape_bound/_index|L9720's prefix stability argument]]
transfers the finite forbidden prefixes at the production zero to every
member of the family. The integrality, native path and height calculations
are otherwise explicit.

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/evidence/_index|The executable evidence]]
uses modular powers and affine functions of $2^\kappa$. It checks every
unhalved production and keeps all obligations active under optimized Python.

## Roadmap

The stated family is complete at author standing. Faithful recovery from
a terminal target using the whole closed source remains open in the
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|source-carry sketch]].
