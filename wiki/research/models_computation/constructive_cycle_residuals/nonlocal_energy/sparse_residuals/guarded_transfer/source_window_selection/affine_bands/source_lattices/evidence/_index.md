---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence
desc: "Exact replay of adaptive windows, source-affine cosets, zero fibres and complete literal witnesses."
tags: []
sources: []
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:41:19Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/source_lattices/evidence/main.py
```

Both the default and `--quick` command run the full retained scope.
Use the repository environment with gmpy2 and python-flint already
installed. Arithmetic affecting a predicate is integer or rational;
FLINT HNF and kernel transformations are checked exactly. No private
scratch file, network access or saved success output is required.
The run is single threaded, below 4 GiB, and takes under two minutes
on the reference environment. It returns nonzero on any failed check,
including under `python -O`.

## Inputs and checked obligations

The complete original arrays are reused by public relative path from
`guarded_transfer/evidence/assets/near_critical_word.json` and
`affine_bands/evidence/assets/minimum_germs.json`. Source conductors,
all original numerators, actual minimum, complete Sigma interval and
source-dependent affine paths are reconstructed. The mass-210 witness
uses `affine_bands/evidence/assets/mismatch_flux.json` and its direct
replay; the discovery search is not required.

`assets/flux_witnesses.json` retains eight weighted/block coefficients
and literal vectors. They are proposed witnesses, checked afresh
against actual source rows, exact endpoint bounds, original zeros,
coefficient parity, mass, height and support. `assets/fibre_counts.json` gives the three
expected complete affine counts and family cost bounds; all are
recomputed, not accepted as cached successes.

The seven groups check:

1. All 2843 positive-conductor words with K<=7,A<=12, three
   nonsingleton enclosures per word, every fired-window compiler,
   five singleton examples, and fifteen native repetitions.
2. The 16929 signed floor sums against direct sums, and 213
   strict affine coset counts against independent finite boxes.
3. All eight retained weighted/block certificates.
4. The full near, zero and odd counts on three complete
   15601-letter words, their canonical family costs, and extracted
   literal representatives.
5. All 45 native count cases, including rank-zero and rank-one
   cases, and the exact small-area counterexample through 17.
6. The mass-210 complete-source endpoint witness.
7. The pointwise Bezout certificate and its exact full-interval
   failure bounds.

The full command has been run successfully: all seven groups pass.
This is author replay, not independent review. The universal window
and counting statements are proved in the claim prose; the finite
checks alone do not establish them. The evidence proves no
ordinary-source forcing statement, optimal mass or universal selector.

## Mathematical owners

[[theory/models_computation/L12533_source_row_mismatch_transport/_index|L12533 supplies the transport identities and their restricted scopes]].
[[theory/models_computation/L12534_complete_window_cycle_decoder/_index|L12534 supplies complete-window consistency and the literal cost formula]].
[[theory/models_computation/L12535_affine_fibre_counting/_index|L12535 supplies the exact affine counting reduction and finite costs]].
[[theory/models_computation/L12536_costed_mismatch_endpoint_witness/_index|L12536 owns the exposed mass-210 witness]].
[[theory/models_computation/L12537_source_affine_fibre_examples/_index|L12537 owns the three full count subjects and native calibration]].
