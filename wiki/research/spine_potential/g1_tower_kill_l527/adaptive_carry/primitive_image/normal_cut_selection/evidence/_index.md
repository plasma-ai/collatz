---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence
desc: Portable exact checks of normal-cut kernels, coefficient-norm frontier optima, projected-pair content, quadratic forms and signed controls.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/main.py
```

The full run takes several minutes and uses exact Python and python-flint
integer/rational arithmetic in the prepared repository environment.
The `--quick` option retains all controls and projected-pair tests, but
uses carry cuts at most 200 and only quadratic degrees at most two.
Neither mode requires Lean or outside data. All failures remain active
under `python -O` and cause a nonzero exit.

The helpers import the existing `forms.py`, `coupled.py` and
`verify_forms.py` under the sibling automatic-interpolation evidence
directory. Those supply word depths, local forms and an original-prefix
composition independent of the module construction. Paths resolve from
the files rather than from a private workspace. No helper writes a
retained input or relies on a cached success record.

## Exact inputs and checked clauses

The compressed JSON files are finite mathematical witnesses generated
from the explicit words and seeds on [the case page](../finite_cases.md).
They contain coefficients, complete contents and source residues or
valuations, not execution logs. The entry point reconstructs the objects
and compares every exact field. Floating display fields are not used as
certificates; gain log floors are checked by integer inequalities.

- The 21 `carry_span_*` cases retain both full module rows and the chosen
  integral polynomial, original primitive pair, complete image gcd,
  exact rational cost, source valuation and exhaustive second-coordinate
  bound. The TM cut 1600 stores its two basis rows in separate `_row0`
  and `_row1` inputs, named by the main record; all three pieces are read.
- Six `specialize_n*_N*` inputs retain complete local and original
  polynomial pairs, their evaluated primitive pairs and nonzero
  resultants. All six are reconstructed. The resultant representation
  records its powers of two and three and remaining exact integer.
- `combination_costs.json.gz` retains eight original-row pairs, their
  exact Bezout lifts, ordinary and charged minima, original-prefix
  content decompositions, and three actual-root capture controls.
- `quadratic_forms.json.gz` retains all 145 original-seed forms in the
  declared numerator/denominator grid. Each checked form is recomputed
  with full gcd and exact valuation.

Direct matrix checks cover 224 small constraint systems and identify
95 normal full-kernel instances. Ninety two-coordinate searches are
compared against exhaustive lattice searches; 120 coefficient-space
searches are compared against those or direct exhaustive searches.
The controls include actual-root exclusion and anisotropic norms.

Further exact checks cover 30 quadratic suffixes and 1200 coefficient
identities, positional pd conditions, 32 successive-tail systems,
two rational real-error enclosures, 8184 parity residue classes for
fixed odd denominators, the ten steps of the signed control cycles,
the seed-seven four-bank annihilator, 896 dyadic splitting coefficients,
and nine finite modular jet ranks. Recomputed output is disposable;
these deterministic inputs and formulas are sufficient to rerun it.

## Mathematical limits

[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 supplies the full-kernel interpretation at normal cuts]].
The [selector proof](../selector.md) supplies completeness of the finite
optimization; at nonnormal cuts the result is only for the tested
two-row subspace. These checks do not establish cofinal gain growth,
value irrationality, an H1 integer realizer, or L527. They are author
evidence, not independent review or a tier promotion.
