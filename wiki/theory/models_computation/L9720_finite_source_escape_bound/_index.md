---
name: theory/models_computation/L9720_finite_source_escape_bound
title: "L9720: A finite forbidden source prefix bounds a target valuation"
desc: "A computed source-language escape at a target-production zero gives an exact valuation cap; no real-sign or uniform-escape inference is needed."
tags: []
sources: []
id: L9720
statement: "Let a,c be rational with a nonzero, z_c=-c/a, and x_c=(93312z_c+319)/13. Suppose x_c has j well-defined positive native 3x+1 exponents e_1,...,e_j whose prefix is forbidden by a specified source language, and put S_j=sum(e_i). Every z for which x=(93312z+319)/13 has an admitted source prefix through step j satisfies v_2(z-z_c)<=S_j-7 and v_2(az+c)<=v_2(a)+S_j-7. The conclusion requires this finite forbidden prefix and asserts no uniform bound on escape length or accumulated count debt."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:39:07Z
updated: 2026-10-29T10:40:54Z
---

# L9720: A finite forbidden source prefix bounds a target valuation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9720_finite_source_escape_bound/_proof|_proof]]: Native exponent prefixes are stable at precision greater than their cumulative exponent sum.

***

The [_proof.md](_proof.md) proves the valuation bound. This is an
author-recorded result, tier 0, without independent or formal verification.
A native exponent at an odd rational with odd denominator is
$v_2(3x+1)$, when the production is nonzero and the exponent is positive.
An admitted prefix belongs to the prefix language of the specified source
alphabet, starting at the specified cut.

This lemma supplies the local guard in
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/_index|source-conditioned decoding]].
It is a valuation fact, not an exclusion of ordinary cycles.
The [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/source_carries/evidence/_index|executable evidence]]
reconstructs eighteen selected roots and their finite forbidden prefixes.
The general implication is proved in prose.

## Roadmap

The stated finite-prefix implication is complete at author standing.
Uniform source-dependent count-debt control remains outside its conclusion.
