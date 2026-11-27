---
name: theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence
desc: "Exact quotient lifting, adjacent-block commutator checks and complete conductor-loss input words."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:16:40Z
---

# theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence

[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_index|..]]

[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2727_quotient_tours_and_s_conductor/evidence/main.py`.
It uses the standard library, repository Checker and retained closed-word
helpers; expected use is under two minutes and 512 MiB. No files are written.

`assets/small_swaps.json` contains two full positive exponent words and
their three visit positions. They are exact full-U conductor-loss inputs
selected from the source controls. The driver reconstructs their paths and
the swapped words, then checks the stated changes directly.

The large input is read by its corpus path from
`wiki/theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/evidence/assets/word.json`.
All adjacent-return triples in that word are generated afresh. The checker
verifies edge multisets, legality, full U equations, source numerators,
zero-commutator rigidity, and the named reversible factor-929 change.
It does not rely on L2726's weighted-pair result. General Euler-tour and
commutator coverage comes from the algebraic proof, not from this finite
sample. Passing remains author evidence.
