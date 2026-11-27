---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence
title: "Exact source-filter and jet evidence"
desc: "Reconstructible native lifts, full-source witnesses, exact jet lattices and affine controls."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# Exact source-filter and jet evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/main.py
```

The default is the full replay. It uses Python integers, Fraction, and
single-threaded python-flint; allow two minutes. The shared Checker keeps
all obligations active under optimized Python and returns nonzero on any
failure. Logarithms describe explicit ratios; mathematical acceptance
comparisons use exact integers or rationals. Disposable `output/` records
are regenerated and are never premises.

The assets contain exact finite inputs:

- `native_filters.json` and `binary_filters.json` retain complete primitive
  image values, integer lifts, rational window coefficients, filter
  coefficients, both named native sources, the actual control cycles, and
  three guarded ordinary CRT realizers. The replay reconstructs them and
  checks every parity, source conductor, extra denominator and original bank.
- `source_lifts.json` retains the fixed auxiliary ceiling-source words,
  integral dual lifts, exact norm squares and full filters. Their primitive
  source identities are checked directly. The sparse Bezout repair and the
  source states restored by paying the full multiplier are recomputed.
- `periods.json` holds the finite period words and their exact Padé predicates.
  The replay constructs exhibited dual vectors and checks their integer
  pairings, rather than treating a cached floating skew value as evidence.
  `shift_relations.json` retains the full low-order operators and filters
  for the period and two-period tests. Every literal relation is replayed.
- `jet_lattices.json` holds all basis vectors at each congruence stage, the
  exact original word and source states. The replay reconstructs relative
  indices, verifies membership in the original kernel and every earlier
  congruence, and checks the exact Gram determinant against the saturated
  kernel and total index. Thus the stored vectors span the declared lattice;
  their minimum norm is only the minimum among those exhibited rows.
- `index_discounts.json` holds the two finite words, all six ordinary
  realizers and their banks. Saturated image gcds distinguish a degree
  saving from a genuine full-degree arithmetic saving.
- `root_trap.json` holds the explicit polynomial and word for L8216. The
  weighted cubic counterexample, all-zero word and its GE realizer are
  reconstructed directly from the displayed parameters in the entry point.

Additional exact checks cover rational Padé boundary indices, independent
integer wedge bounds, Hasse-jet factor identities, ambient indices, all extra
predecessor equations, weighted inverse differences, and all five actual
signed or quinary cycle phases. The positive-period numerator identity is
also tested when the carry is not coprime to q.

These are author checks supporting L8214--L8217 and the surrounding finite
and conditional arguments. They do not prove SRD, a cofinal useful-row
supplier, an infinite block exclusion, BQ or L529, and do not award an
independent verification tier. Each full original source is kept separate;
a list of changing-source finite realizers is never treated as one orbit.
