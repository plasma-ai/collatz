---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence
title: "Arithmetic comparison and finite clock evidence"
desc: "Optimization-safe exact checks of native repeats, stopped payment, the small-height obstruction, root guards and adjacent comparisons."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:57:03Z
---

# Arithmetic comparison and finite clock evidence

[[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/arithmetic_comparisons/evidence/main.py
```

Default and `--quick` run the same finite suite. Expected runtime is under
three minutes on one core, memory below2 GiB. Dependencies are the
repository Python environment and python-flint. The driver imports the
retained comparison arithmetic from the sibling `balanced_comparisons`
evidence and the original-bank center/liability checks. It resolves every
input relative to its file and writes no required result to working storage.
Every obligation remains active under `python -O`; a failure exits nonzero.

The checked clauses are146008 exact repeated-factor pairs and three
balance witnesses;912 small finite clocks; four stopped originals with
1376 edges and850 exchanges; the complete column-multiset enumeration
of sizes1,2,3 for the height obstruction; the same-word larger-height
repair; retained guarded rows and pairs at four scales for three ratios;
447 consecutive short-row checks;15 common-degree checks; fixed integer,
fixed rational and single-defect controls; and the exact norm-contraction
and coefficient-box checks. All arithmetic decisions are integral or
rational. Printed logarithms are display only.

## Exact inputs and their roles

- `assets/height_word.json` is the384-digit complementary-pair word. The
  checker reconstructs its matrix and exhausts all multisets, including
  repetitions; it reads no cached uniqueness result.
- `assets/height_repair.json` is a coefficient witness and one positive
  original for the whole448-digit extension. It certifies a source bound
  greater than2^496 on the initial384 digits.
- `assets/comparison_words.json` contains three selected words and exact
  rows or pairs from finite lattice searches. The checker evaluates those
  witnesses and independently constructs each short row used in the
  consecutive-length test. LLL is not treated as an optimum certificate.
- `assets/stopped_originals.json` contains the four finite body words,
  originals, banks and endpoints needed by their replay. Their values
  are recomputed from the construction and actual odd transitions.
- `assets/repeat_paths.json` contains the literal15 repeat-test words and
  three balance-test words. Sources are constructed in the appropriate
  native cosets and every comparison uses the same source throughout.

These inputs were obtained by finite word and lattice constructions; their
validity is established by the checker, not by their generation histories.
The proofs of [[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_index|L12832]], [[theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment/_index|L12833]] and [[theory/models_computation/annular_gluing/L12835_arithmetic_comparison_completeness/_index|L12835]]
carry their general conclusions. The finite reduction in
[[theory/models_computation/annular_gluing/L12834_small_height_comparison_supplier/_index|L12834]] is the bridge from the exhaustive column check
to its precise refutation. The checks are author evidence and do not
establish an independent tier, a native exclusion or Collatz termination.
