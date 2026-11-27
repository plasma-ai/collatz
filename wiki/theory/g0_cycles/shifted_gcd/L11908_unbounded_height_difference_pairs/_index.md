---
name: theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs
title: "L11908: Matched difference pairs at arbitrarily large relative height"
desc: "For every height factor, one complete positive rational word has two phases sharing a full future whose positive difference is below its modulus."
tags: []
sources: []
id: L11908
statement: "For the constants and context conventions of L11906, for every integer H1>=2 there is a complete primitive positive-closing binary word w=B^J V^r and two distinct phases with the same full future V, of modulus M=2*3^266*2^(422*length(V)+weight(V)), such that simultaneously for offsets C=K and C=K/5 their values z,zprime satisfy z>=H1*M>zprime>H1*M/2 and 0<z-zprime<M/4. The phases and V belong to the same closed rational word. Thus the nonzero-difference exclusion criterion for ordinary phases applies at unbounded height/modulus ratio; no universal witness-selection conclusion is asserted."
status: proved
tier: 0
depends_on: ["L11906"]
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# L11908: Matched difference pairs at arbitrarily large relative height

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_proof|_proof]]: A prescribed mechanical block and a complete contracting closure give a paid difference far above its context modulus.

***

The [proof](_proof.md) gives the complete mechanical word, total word,
fixed-point formula and crossing argument. The construction is rational;
its nonzero difference below the full context modulus proves its
nonordinarity. It is not a countercycle.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906 supplies the ordinary matched-context divisibility condition]].

**Standing.** Author-recorded, tier 0. The exact compressed input at
H1=2^64 is held in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|shared evidence with directed logarithm replay]].
The argument is parametric in H1; the example does not expand the word.

## Roadmap

The stated construction is proved. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|ordinary-source near-return selection link]]
remains open and is not supplied by this repeated-word control.
