---
name: theory/g0_cycles/L2286_nonlocal_lowbit_certificates
desc: "Three exact lowbit-circuit certificates reject rational words that pass every full two-prime pair test."
tags: []
sources: []
id: L2286
statement: "For each of the three primitive positive rational 3x+1 words specified in the proof (seed_2 and L2171 in context_words.json, and the L1057 word), K=306, E=485, the minimum exceeds one, every difference of two odd states has two-prime norm at least one, but a canonical primitive lowbit circuit has nonzero norm below one. The respective ordered triples are (189,197,194), (270,262,257), (144,204,171), with norm bounds 1/1000, 1/3, 1/1000. The canonical family and the two-prime norm are defined in the proof."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:19:00Z
---

# theory/g0_cycles/L2286_nonlocal_lowbit_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2286_nonlocal_lowbit_certificates/_proof|_proof]]: Three exact lowbit-circuit certificates reject rational words that pass every full two-prime pair test.

[[theory/g0_cycles/L2286_nonlocal_lowbit_certificates/evidence/_index|evidence/]]: Three exact lowbit-circuit certificates reject rational words that pass every full two-prime pair test.

***

The [_proof.md](_proof.md) specifies the normalization, all coefficients and
the exact input paths. This is a finite author-recorded result, at tier 0.
It shows that this particular three-point family supplies certificates beyond
the full pair family. It supplies no uniform selection theorem.

The mathematical role of the finite certificates and the unresolved supplier
are explained in [[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|the lowbit-circuit sketch]].
The [[theory/g0_cycles/L2289_global_lowbit_selector/_index|global selector]],
which retains all periods and does not assume rank rotation, is refuted
by closed sparse rational cycles; these three certificates remain exact.

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2286_nonlocal_lowbit_certificates/evidence/main.py`.
The exact rational replay takes seconds, reads the two held asset paths in
the proof, and writes no files. It also preserves the literal 3x-1 cycles
through 5 and 17 and the 5x+1 cycles through 13 and 17. The general norm
necessity is elementary and control-uniform; selection is the missing
3x+1-specific step. No independent verification is claimed.

## Roadmap

The three finite certificates are complete. Uniform selection is refuted by
the explicit cycles on the selector's card.
