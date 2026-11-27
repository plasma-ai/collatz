---
name: theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence
title: "Exact checks for weighted original-source descent"
desc: "Symbolic word identities, exact original guards, literal finite futures, depth-minimum calibration and cousin-map controls."
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:09:05Z
---

# Exact checks for weighted original-source descent

[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/_index|..]]

[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4524_weighted_original_source_pullbacks/evidence/main.py
~~~

This deterministic check uses Python integers and exact rational arithmetic
with the repository's shared evidence harness. It normally takes a few
seconds and writes no output files. Failures remain active under
`python -O` and produce a nonzero exit. There are no external inputs.

It checks the two complete affine word identities and the exact height
factor inequalities in
[[theory/g2_divergence/L4524_weighted_original_source_pullbacks/_index|L4524]].
Each guard is literally replayed at parameters $k=0,1,2,7,53$.
The depth decompositions, positivity and source-height comparisons are
recomputed directly from those integers. Three additional original
integers, of $206,236,238$ bits, carry $64$ prescribed input returns:
constant depth two, alternating two and three, and the two/three pattern
selected by binary digit-count parity. Each full input word is replayed;
the first $62$ companion transitions are replayed with the remaining
input returns reserved for lookahead. Each fixture keeps one fixed input
and one fixed output throughout its finite test.

For [[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523]],
all positive integers through $2000$ have their full depth envelope
computed with an exact tail certificate using $(27/32)^h$. The $837$
non-pd inputs improve their height at a maximizing time. Even-source
and depth-one improvements and the exact odd-predecessor factor are also tested. These
are finite calibrations of the written infinite proof, not a numerical
proof about arbitrary sources.

The signed $3x-1$ control checks that $B$ fixes the positive cycle
$5,7,10$. The quinary control recomputes the negative $B$ slope and
the failure of the growth inequality used for a pd minimum. No finite
fixture is asserted to be divergent, and the tests do not supply
arbitrary-H2 guards or full future exits.
