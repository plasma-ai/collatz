---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations
title: "Evidence for forms, repetition and guarded mergers"
desc: "Exact positive-form lattices, repetition bounds, coupled-form witnesses and literal original-companion merger costs."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:44:44Z
---

# Evidence for forms, repetition and guarded mergers

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py|main.py]]: ...

***

This is author evidence for
[[theory/models_computation/sparse_transport/L5179_repeated_return_reserve/_index|L5179's repeated-factor reserve]],
[[theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_index|L5180's original-source form and lattice interfaces]],
[[theory/models_computation/sparse_transport/L5181_guarded_companion_mergers/_index|L5181's actual merger clocks]],
[[theory/models_computation/sparse_transport/L5182_logarithmic_guarded_mergers/_index|L5182's guarded logarithmic costs]], and
[[theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses/_index|L5183's finite form-height witnesses]].
The universal conclusions rest on their mathematical proofs; finite
checks do not establish coverage of every integer.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/continuations/main.py
```

The suite uses Python integers, Fraction and the declared python-flint
dependency. Runtime is normally under two minutes; full and `--quick`
run the same domain. It reads no cached success output and writes no
required result file. The input lists and rational parameters are
retained in the local modules. Assertions are implemented with the
shared Checker and remain active under `python -O`.

- `util/positive_transfer.py` checks all2046 residues for precision1
  through10,60 actual repeated-prefix sources,40 changing-code form
  transfers, the full-language construction, de Bruijn orders3 through8,
  and20 real-tail carry identities.
- `util/ternary_content.py` keeps one18-center original and verifies
  both-prime pullback and primitive content at12 shifts, with the same
  negative rational target as a precision2000 control.
- `util/hermite_pair.py` rebuilds the12 adjacent type-I form pairs.
  Its `grid` function also implements the larger and smaller numerator
  degree panels; these optional panels are not part of the default suite.
- `util/coupled_forms.py` checks36 target-coupled forms by their exact
  roots, coefficient identities, evaluated content and nonzero residues.
- `util/form_lattice.py` checks12 free-coefficient spans, their exact
  indices and ternary saturation, plus the full-index negative control.
- `util/exit_bridge.py` checks345 complete literal original/companion
  histories, including the sharp47 and failed53 correction witnesses,
  six original-entry heights and45 repeated-block reserve tests.
- `util/contractive_blocks.py` checks all78 small effective-exponent
  inequalities and four actual mixed histories with their original clocks.
- `util/controls.py` checks the exact nonpaying exits,5833 finite parity
  repetitions, native burst cycles and the exposed integer constants.

The sibling return-code helpers supply exact word construction and
residues. They are loaded by paths relative to this entry point; no
machine-local or disposable file is needed. Finite positive-vector
candidates are checked for feasibility but are not asserted optimal.
