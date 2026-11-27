---
name: theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction
desc: "No nonconstant finite triangular real Collatz potential with nonnegative entries and common positive binary diagonals."
tags: []
sources: []
id: L5356
statement: |
  Let M_0 and M_1 be finite nonnegative upper triangular real matrices
  with the same diagonal (1,alpha_1,...,alpha_(d-1)), all alpha_j>0.
  Start at a=(a_0,...,a_(d-1)) with a_0>=0 and a_j>0 for j>0,
  read the binary digits below the leading 1 by left multiplication,
  and let g(n) be the first coordinate. Suppose g(n)>=g(T(n)) for
  every n>=2, where T(n)=n/2 for even n and (3n+1)/2 for odd n.
  Then g is constant and both first rows have zero entries beyond
  their first diagonal entry. Consequently no such finite-dimensional
  representation supplies a strict dynamic rule, even with arbitrarily
  shrinking margins and coupled transient coordinates.
status: proved
tier: 0
lean: Collatz.L5356.claim
depends_on: ["L5354", "L5342"]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/_proof|_proof]]: Binary boundary limits, finite triangular path expansions and exact expanding integer segments.

[[theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/evidence/_index|evidence/]]: Exact expanding integer fibers and rational triangular-product identities.

***

The [proof](_proof.md) uses actual positive integer segments. A contracting
transient block first gives a continuous potential on infinite binary
strings. Weak odd descent makes its limit constant, and a matched-suffix
expanding segment then contradicts its positive decaying remainder.
In the remaining cases a finite path expansion separates contracting
visits from unit-diagonal visits. The leading polynomial coefficient is
a continuous function of the initial binary digits. Odd descent makes
it constant, and suitable digit-normal expanding segments give the
contradiction. Explicit dimension-three formulas illustrate this argument.

The normal segments use
[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354's biased-parity window mixing]],
at author standing. The contracting-block and spectral-radius arguments
do not need that input. This is a construction obstruction in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|whole-cycle interpretation sketch]],
not a proof of cycle exclusion. Unequal binary diagonals allowed by
singular carries, signed entries and nontriangular interpretations remain
outside its conclusion.

## Verification

Author-recorded, tier 0; no independent review. The declaration named
in the `lean:` field, `Collatz.L5356.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. The Lean proof replaces the rotation arguments
of sections 3 and 5 by all-odd segments in the contracting case and by
a nearly minimal leading coefficient over all numerals in the critical
case, and it uses
[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|claim L5342]]
for the residues of parity words and the chunk means of biased residue
bits.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/evidence/main.py
```

The checker replays matched-suffix expanding integer segments and checks
the exact three-dimensional formulas by rational arithmetic. It does not
certify the limiting arguments or replace the proof of L5354.

## Roadmap

The entire stated triangular family is excluded. A repair must change
its diagonal, positivity, initial-state or simultaneous triangularity
hypotheses; increasing its dimension does not change the obstruction.
