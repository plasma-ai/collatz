---
name: research/g0_cycles/dyadic_hole_lifting/evidence
desc: "Exact annulus and context probes, nonlocal circuit witnesses and exchange traps, a deep minimum shadow and a literal affine-lattice first test."
tags: []
sources: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T22:23:06Z
---

# research/g0_cycles/dyadic_hole_lifting/evidence

[[research/g0_cycles/dyadic_hole_lifting/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/evidence/full_returns.py|full_returns.py]]: ...

[[research/g0_cycles/dyadic_hole_lifting/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/evidence/main.py`.
The complete check takes at most a few minutes and uses only the standard library and
the shared evidence harness. It checks every annulus vertex and return
graph at H=0,...,12, literal normalization of the four control cycles,
and the explicit failed-supplier witnesses in the research notes.

The context inputs are retained explicitly in `assets/context_words.json`:
five 306-step generic words, the two L2282 constructions, a comparison
word labelled L2171, and the 34-step integer-shadow word. These are
mathematical inputs, not cached success output. The label L2171 supplies
no premise beyond the directly checked word. Other inputs are compact
recipes or exact integers in the entry point.

The context helpers check all pairs, the stated four-value and proper-prefix
witnesses, absolute transport with real intervals, sufficient-depth gluing,
the complete boundary table, the five affine control cycles including the
trivial one, and the minimum-decoder variant. The coefficient-crossing test
covers exactly the 99999 odd starts from 3 through 199999. No minimum
stopping-time assertion outside that finite range is inferred. The separate
large ordered and balanced construction is checked at
`wiki/theory/g0_cycles/L2285_ordered_balanced_return_paths/evidence/main.py`.

All arithmetic used for verdicts is exact and all checks remain active
under `python -O`. The owner entry point writes no files.
There is no unbounded conclusion from the finite annulus checks and no
claim that the rational controls are ordinary integer cycles.

The circuit helpers also read the held comparison word at
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.
They reconstruct the three L2286 certificates, all 138168 L2287
proper-support replacements, both failed anchor families, the three
integer-kernel value gcds and the L2291 nonclosed four-point control.
L2288's deep shadow is reconstructed from its two short exponent lists
and its bridge parameters, with every rational row and ordinary context
guard checked. These helpers use no discovery search output.

The structural helper checks the six-step noncoprime counterexample
and all contexts in the four stated growing-depth examples. The literal
lattice helper covers exactly delta=3,5,7, all admissible d<=31 and
starting numerators up to 200000; exhausted path bounds fail the replay.
Its absence of cycles is finite evidence only. The uniform result in
L2290 is its elementary conditional conjugacy, not that finite absence.

The input `assets/circuit_deformations.json` gives the exact swap position
and a certificate triple, when needed, for each of the 48 declared
adjacent deformations of the L2171 word. Its entries are witnesses, not
cached decisions: the replay reconstructs every primitive rational cycle,
rechecks all full-pair tests and verifies each strict triple certificate.
The same lattice helper retains the delta=3,d=13 outside-bound cycle
and its exact pair certificate, explicitly checking that d>M.

The separate registered entry `full_returns.py` checks the complete
short-word classification against all holes through H=10, both kinds
of D return, the retained Q/R carry difference, and parametric deep
ordinary returns for each k=3,...,30 in both endpoint directions.
It replays the 29-step H=9 path and the complete rational two-return
cycle with changing division exponents at H=18. That rational cycle
retains literal valuations and first-return guards but is explicitly
nonintegral. The same four affine control cycles are preserved.
The ordinary parametric examples satisfy the increasing-suffix size
inequality; the rational changing-k control fails the resulting whole-cycle
maximum bound. These are first tests of the explicit integer argument,
not a uniform context-complexity or cycle-exclusion theorem.
For the auxiliary qualified single-binade dwell bound it also checks
the complete confined odd paths at heights 1,...,5, every required
residue separation at heights 6,...,127, and both integer comparisons
that propagate the infinite-height estimate.
Run it from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/evidence/full_returns.py
```
