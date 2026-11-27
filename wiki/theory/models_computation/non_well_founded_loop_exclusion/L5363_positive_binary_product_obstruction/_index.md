---
name: theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction
desc: "A nonnegative positive-state loop certificate cannot have even one entrywise positive binary matrix product."
tags: []
sources: []
id: L5363
statement: |
  Let F,T,A,B,C be nonnegative real d by d matrices, d>=1, with F,T
  having positive row sums. Suppose some nonempty product Z of F,T
  is entrywise positive. There are no positive column a and nonnegative
  nonzero row r satisfying AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC,
  CT>=TC, Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0,
  with e+o nonzero. All inequalities are entrywise. No invertibility,
  exact-carry, coefficient bound, or uniform strict-margin assumption
  is imposed; either one-strict-dynamic-parity variant is excluded.
status: proved
tier: 0
lean: Collatz.L5363.claim
depends_on: []
created: 2026-10-27T00:57:52Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_proof|_proof]]: A positive word gives contraction in mean; periodic alignment and Fourier rigidity bound all products, and finite parity prescriptions contradict strictness.

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence/_index|evidence/]]: Exact finite parity-suffix segments and positive-word examples, including a binary matrix with a zero column.

***

This excludes the part of the
[[research/models_computation/non_well_founded_loop_exclusion/_index|positive-state matrix certificate construction]]
whose binary semigroup contains a positive matrix. A surviving supplier
must have a zero entry in every binary product. Positivity of every
sufficiently long product is not required. Singular binary or ternary
matrices are allowed, as are zero columns in binary matrices.

The [proof](_proof.md) turns a positive word into an additive projective
growth function. Its dependence on remote bits decays in mean over
binary prefixes. Periodic integer comparisons, a three-state doubling
graph and Fourier telescoping make the growth a bounded coboundary.
This bounds the norm of every binary product by a common length factor.
Integer segments force that factor to be one. Finite prescribed-parity
segments then force the positive word immediately before arbitrarily
many strict steps, contradicting bounded output.

## Standing and verification

Author-recorded, tier 0. The analytic proof is the warrant of the
prose; no independent review is claimed. In particular, the contraction
in mean, the passage from periodic comparisons to a measurable
coboundary, and the finite parity construction require proof scrutiny.
The declaration named in the `lean:` field, `Collatz.L5363.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). It proves
the statement by a finite-dimensional route rather than the analytic
one: the Perron vectors of F+T force the six carry inequalities to be
equalities, the ternary matrices then share the Perron vector, and the
Perron weights of binary products are constant on each length. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.
This is not a proof of integer cycle exclusion.

The [finite evidence](evidence/main.py) checks the parity-suffix
construction and rational examples separating one positive product from
uniform positivity, including a binary matrix with a zero column.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/evidence/main.py
```

The checks take a few seconds and do not certify the analytic argument.

## Roadmap

No gap remains in this stated obstruction at author standing. The
[[research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity|phase counterexamples]]
show why the general sparse case needs additional information. It remains
open whether any certificate exists when no binary product is positive.
