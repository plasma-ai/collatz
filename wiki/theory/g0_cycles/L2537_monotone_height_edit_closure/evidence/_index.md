---
name: theory/g0_cycles/L2537_monotone_height_edit_closure/evidence
desc: "Complete small height tests, exact forced edits and integer carry bounds, with full-G return witnesses at 91 and 497."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:17:22Z
---

# theory/g0_cycles/L2537_monotone_height_edit_closure/evidence

[[theory/g0_cycles/L2537_monotone_height_edit_closure/_index|..]]

[[theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/main.py|main.py]]: ...

***

Run from the repository root:
`uv run --no-sync python wiki/theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/main.py`.
All checks remain active under `python -O`.

The checker compares the forced-height algorithm with complete
enumeration for all positive-D B_s lists of length at most three,
s in {0,1,2}, for both binary and full rotation dictionaries.
The assets retain the two larger source lists, their full gcds,
the prescribed extension indices and final target choices.

It recomputes both complete binary modular counts, replays the
height-forcing certificates, and rules out every proper period in
the G=497 binary dictionary. Thus that failure is exhaustive, not
a conclusion from sampled targets. The enlarged dictionary repair
is a constructed witness, not an exhaustive search over all sources.

For each retained successful operation, the checker validates the
full literal source and target returns, positivity, nontriviality,
the original maximum and primitive period, full conductor retention,
the exact terminal quotient and finite internal carry intervals.
The sources are positive rational unit-forcing cycles with G<D;
scaling by their reduced denominator gives actual ordinary
positive-offset controls. No ordinary nontrivial unit-source
existence theorem is inferred.

Native signed, multiplier-five and offset-59 controls are also
reconstructed. The 5x+1 fold from the cycle through 17 to the
one-block cycle through 13 raises the maximum from 43 to 83;
all three target rotations fail the fixed original-rank height test.
