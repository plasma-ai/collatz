---
name: theory/models_computation/L11239_finite_block_source_price/evidence
title: "Finite contacts and complete dictionary source prices"
desc: "Exact finite originals test capped contacts, six common-denominator forms, a positive zero outside the guard and a determinant-one rank obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:07:10Z
---

# Finite contacts and complete dictionary source prices

[[theory/models_computation/L11239_finite_block_source_price/_index|..]]

[[theory/models_computation/L11239_finite_block_source_price/evidence/main.py|main.py]]: ...

***

Run
`uv run --no-sync python wiki/theory/models_computation/L11239_finite_block_source_price/evidence/main.py`
from the repository root. The same command with `python -O` retains
every predicate. Runtime is about a second in the prepared environment.

The exact patterns, type words, prefixes and integer denominators are in
`assets/dictionaries.json`. The cases have respectively2,4,8 patterns,
block lengths64,64,256 and actual denominator norms6,10,12. Each is
tested on two positive ordinary originals from the same complete finite
word. The checker reconstructs every endpoint, the entire physical affine
pair, its full gcd, the exact capped precision and the magnitude ceiling.
It verifies the finite pigeonhole count and the supplied denominator
equations; it makes no lattice-optimality claim.

A separate case uses the exact delayed tail retained by L11238's
evidence and its source transport helpers. Its convergent has contact80,
while the native substituted block supplies only60 letters at scale64.
The two source values have binary valuations26882 and26883. Both
meet the actual guaranteed precision26881 and fail the unacquired
precision35841. This tests the necessity of the contact cap, including
the empty-prefix denominator convention.

The nine-pattern witness consists of the all-minus pattern of length8
and its eight single-coordinate flips, in that order. Its augmented
affine rank is nine. The common-denominator system at d0=8,c=1 has
determinant one. Its full72-letter positive ordinary native source is
reconstructed and checked. This is a finite compression counterexample,
not a counterexample to a cofinal source-conditioned supplier.

The complete positive ordinary zero retained in the source-arithmetic
fixtures is also re-expressed as a two-pattern common approximant.
Its denominator at128/243 is nonzero, but the original source form
vanishes; its norm352707026704 fails the real-root guard. This tests
the guard's role without treating an unguarded row as a useful one.

All evidence is finite and author-generated. The infinite exclusion
under cofinal block hypotheses, the auxiliary zero-convergent branch
and native acquisition are not established by enumeration. The
written proof supplies the first two within its stated scope; native
acquisition remains open.
