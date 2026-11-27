---
name: theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence
desc: "Exact word, full positive-triple exhaustion, separate complete residue decision and mixed all-root certificates."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:26:26Z
---

# theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_index|..]]

[[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2728_full_u_positive_triple_obstruction/evidence/main.py`.
The default full check takes under a minute and 512 MiB, uses exact
integers/Fractions, gmpy2 and the shared Checker/parser, and writes nothing.

`assets/word.json` is the literal 164-letter input. It was constructed
from an integer U anticycle padded by 11,11,12 fixed edges, as the
block-conductor proof explains. The checker independently reconstructs
all phases using the defining cyclic numerator, exhausts all positive
triples, and tests the separate complete residue decision.
The three mixed coefficients and expected finite minimum are stated
directly in the checker and recomputed, not read as cached successes.

The checker imports exact source, norm, complete-triple and root-envelope
helpers from the retained full_u_weighted_selection research owner by
corpus path. This is author evidence, not independent review. Its scope
does not include an ordinary-source supplier or a universal mixed bound.
