---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence
desc: "Native guarded meetings, first-exit charts, finite complete entrance banks and fixed positive lifted words, checked with exact arithmetic."
tags: []
sources: []
created: "2026-10-29T02:55:00Z"
updated: 2026-10-29T03:03:24Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/main.py
```

The deterministic full check uses exact integers and fractions and normally
takes less than a few minutes on one CPU, with less than1GiB memory. It
needs only the repository's Python environment. Failed obligations exit
nonzero, including under optimized Python. Diagnostic floating logarithms
do not decide any obligation. No inputs come from scratch files or a
private workspace.

`assets/guards.json` holds the four exact native word pairs and their
positive representatives; `assets/exits.json` holds the eight actual
first-exit words. `assets/finite_words.json` holds nine1500-letter avoiding
words and their positive lifts, selected by bounded-run expanding word
search. The checker independently lifts them, freezes the originals,
reprices all relevant entrance heads and replays the words.
`assets/halved_heads.json` holds exact affine entrance words for the
specified binary divisions; the checker reconstructs them and their
endpoint formulas. These are mathematical witnesses, not success logs.

The checker also regenerates the complete four-entrance bank at j=187
through6165, the twelve listed adjacent-donor first-hit tests, all
depth12 suffix tests through the four stated actual first payments,
all256 fixed-offset head traces, the fixed original's rank-transport
coefficients, and the positive cycles for3x-1 and5x+1. The finite domains
and bank-completeness reduction are stated on the
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/_index|owning analysis]].

This evidence supports the finite arithmetic in
[[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021]]
and [[theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_index|L10022]].
Their uniform and infinite conclusions require their separate prose
proofs. No finite test establishes universal positive-integer payment,
an infinite positive survivor, or a classification of all affordable heads.
Standing is author-recorded only.
