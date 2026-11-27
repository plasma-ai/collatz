---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence
desc: "Exact integer and rational checks for mixed filters, symbolic coin duals, full native endpoints, balanced repairs and finite avoidance controls."
tags: []
sources: []
created: 2026-10-29T14:12:56Z
updated: 2026-10-29T14:21:53Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/main.py|main.py]]: ...

***

This entry point checks the finite instances supporting
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|the mixed-filter construction]] and claims
L11867-L11872. It is author evidence, not independent verification.

From the repository root run:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/evidence/main.py
```

The repository environment supplies only `tools.Checker` and
`evidence_parser`; the mathematical helpers use the Python standard
library. No optimizer, network, private input or cached success output
is used. Obligations are integer or rational comparisons and fail
with nonzero exit, including under `python -O`. Some helper return
values include descriptive floating logarithms; no check uses them.
The full run is expected to take a few minutes on one thread and
use less than 4 GiB. It writes no files. `--quick` omits only the
322124-digit coin factor and announces the reduced mode.

## Retained inputs and coverage

`assets/rays.json` contains primitive integer rays proposed by finite
linear programs, their exact supports and one original source per
binary fixture. The verifier reconstructs the digits and checks all
divisions, constant outputs, coefficient heights and prices without
trusting solver status or optimum values. No optimum is asserted.

The default checks include:

- The finite-difference identity on all seven-digit binary words for
  orders one through five, both exact extrema, native equality examples
  through order twenty, and the negative-curvature and source-56 roots.
- All 420 stated canonical-basis identities; forty pure rays on two
  150-digit sources; eight pure and eighteen mixed rays on the actual
  unrestricted source 166, of which fifteen mixed rays pass their
  weighted threshold. Unqualified rays remain unqualified.
- Every strict separator for the nine-digit mixed-extension example,
  its exact integer state and endpoint, the smaller pure-order example,
  the order-one short-window counterexample and the triangular sparse
  tape's twenty-tap filter.
- Seven symbolic quadratic-delay factors, and five placements on one
  complete 3177-digit source. These are specified constructions, not a
  minimum census.
- Eight symbolic coin factors with (s,t) equal to (1,5), (1,17),
  (2,8), (2,12), (2,24), (3,10), (4,7) and (4,11). Every forward
  score and lower-order dual column is exact, both boundaries are
  checked, and every guard is replayed on the whole positive source.
  The strict comparison is false at (4,7) and true at the other listed
  parameters; the checker requires those outcomes.
- Balanced factors of lengths 120, 2080, 5208 and 67256, with
  the exact one-order drop and negative root; two late coin placements
  on one 19500-digit source, retaining both affine corrections and
  complete endpoints. The lower-order comparison stays inside each
  planted factor.
- All 1024 ten-digit cylinders and 46080 coincidence pairs; the four
  integer extraction exceptions; periodic words through period eight;
  67 finite native realizers of the branching avoidance test; and the
  complete 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13
  and 17.

The large words, their sources and polynomial coefficients are generated
from the exact formulas, so no large cached witness is needed. Odd
modular inverses use precision-doubling Newton iteration, followed by
an exact inverse check. Smaller cases also compare an independent
whole-cylinder construction. The native replay checks the original
source through every digit; it does not piece together different lifts.

## Limits

The all-parameter statements rest on the explicit proofs, not on these
samples. Neither an asymptotic lower-order hierarchy nor any finite
guard replay proves all-integer coverage, a recurrence theorem for
these factors, E_9 or Collatz boundedness. All source and price claims
retain their stated alphabets and endpoint restrictions.
