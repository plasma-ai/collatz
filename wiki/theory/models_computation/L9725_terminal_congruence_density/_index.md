---
name: theory/models_computation/L9725_terminal_congruence_density
title: "L9725: Terminal targets in every finite dyadic, ternary and residue-13 class"
desc: "Seven explicit terminal values remove the logarithmic congruence obstruction for any fixed entry y=2^s z+b with s>=1 and b positive odd."
tags: []
sources: []
id: L9725
statement: "Fix integers s>=1 and positive odd b. For all integers a,h>=0 and every prescribed residue class for z modulo 2^a, modulo 3^h and modulo 13, there are arbitrarily large positive integers z in those classes such that the native 3x+1 orbit of y=2^s z+b reaches 1. No uniform height bound, source periodicity, or assertion for arbitrary additional prime moduli is included."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T14:00:00Z
updated: 2026-12-04T04:12:38Z
---

# L9725: Terminal targets in every finite dyadic, ternary and residue-13 class

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9725_terminal_congruence_density/_proof|_proof]]: A finite native prefix fixes the dyadic cylinder, and seven terminal representatives solve all remaining logarithmic compatibility classes.

***

The [_proof.md](_proof.md) gives the complete elementary
construction. This is author-recorded tier 0, without independent or
formal verification. No other claim is a premise.

The arithmetic is specific to the stated moduli. Only z=10 modulo 13
makes the original quotient-source coordinate x=(93312z+319)/13
integral; the other classes remain valid for this standalone lemma.

## Roadmap

The congruence-density statement is complete. The height assertion in
[[theory/models_computation/L9724_pumped_terminal_fibres/_index|L9724's explicit fixed-entry family]]
uses additional affine inequalities and does not follow from density.
Neither result rejects a selector whose proof uses a complete source
cycle globally.
