---
name: theory/models_computation/L11248_primitive_bm_height_bound/evidence
title: "Exact BM counterexample and finite-tail checks"
desc: "Recomputes the primitive recurrence, minimum order, native endpoints, replacement rows and 700 finite band checks using exact arithmetic."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:37:21Z
---

# Exact BM counterexample and finite-tail checks

[[theory/models_computation/L11248_primitive_bm_height_bound/_index|..]]

[[theory/models_computation/L11248_primitive_bm_height_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/L11248_primitive_bm_height_bound/evidence/main.py

The default check is complete. It uses Python exact integers and rational
fractions, python-flint for exact ranks, and the repository's Checker.
Expected runtime is a few seconds with modest memory, single-threaded.
The same obligations run under `python -O`; there is no quick mode.

`assets/counterexample.json` holds the 119 signs, full primitive BM row,
native source and two explicit replacement rows. `assets/native_words.json`
holds six complete finite input words of lengths97,97,193,193,385,385.
The parameter K in that input identifies the original fixture size, not
each BM prefix's contact length. The checker constructs one CRT source for
each full word and retains it for all its tested prefixes. It checks every
available prefix through length128, excluding the one-letter K=0 case:
there are 700 rows in total. It verifies the finite-tail identity, the
even conductor and which side of the proposed band fails. Shared prefixes
are not independent observations.

The 119-sign witness is generated again from the ceiling-3/2 recurrence.
The rank calculation excludes every smaller forward order. The two
replacement rows are checked as exact certificates; no LLL optimality or
successive-minima assertion is made. The finite replay does not prove a
uniform source-conditioned height estimate or an infinite native orbit.
