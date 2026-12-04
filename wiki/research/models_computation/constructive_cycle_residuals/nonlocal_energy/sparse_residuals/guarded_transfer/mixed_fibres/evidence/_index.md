---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence
desc: "Complete original words, exact coefficient witnesses and mandatory integer replays for mixed fibres."
tags: []
sources: []
created: 2026-10-29T01:25:00Z
updated: 2026-12-04T04:00:12Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/main.py
```

The default runs both complete horizon exclusions, then the finite mixed
constructions and their controls. Expected runtime is about 80 minutes on
one processor. `--quick` omits both complete horizon exclusions and prints
that reduced coverage; it retains the coefficient replay and all other
tests. `python -O` leaves every mathematical obligation active. Dependencies
are `tools`, `gmpy2` and NumPy from the repository environment.

## Inputs and exact obligations

`assets/complete_word.json` is the complete 190537-letter exponent array,
obtained by finite word search and retained as the exact input. The search
need not be replayed. The unchanged 15601-letter input is the sibling
`../../evidence/assets/near_critical_word.json`. Both are ordinary repository
data; no working-storage file or cached success is a premise.

`assets/two_fibre_source_*.json` and `assets/compiled_mixed_source_*.json`
retain exact integer coefficient witnesses, original denominators and
literal numerators. Redundant mass strings need not be retained: the checker
recomputes mass and height from the coefficients. The larger-horizon and
binary-orientation assets retain their raw parameters and literal vectors.
Every coefficient vector is evaluated against newly streamed full source
numerators, with closure, parity, support and strict literal inequalities.

The full ternary and binary checkers cover 399068 explicit channels each,
with 176154 further channels justified by the exact homogeneous transport
identities. They use integer necessary run filters followed by the complete
numerator inequality. The mathematical reductions are in
[[theory/models_computation/L9664_matched_source_horizon/_index|the horizon refutation]]. The filters are compared with direct
recurrences on small inputs and with earlier exact implementations on large
inputs. These are author checks, not independent verification.

Other finite obligations include the 2049-image zero and near-band counts,
the whole 1296-element point group, both-shift Bezout attainment, thirty
native and repeated sources, distinct-function collisions, 295 eligible
small primitive source representatives, eight fixed-window swaps, two
complete-word height failures and their alternate-block repairs, thirty-six
dilute sources and the compressed shadow. Zero images and equal-image pairs
are retained in the counts and removed exactly. Decimals are display only.

Fresh JSON and logs go only to ignored `output/`. Failed obligations raise
or return nonzero, including under optimization. No finite check establishes
the universal supplier or excludes an ordinary positive 3x+1 cycle.

`assets/README.md` and `util/README.md` describe the files in those
folders.
