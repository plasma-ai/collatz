---
name: theory/models_computation/L9895_finite_peak_cone_obstruction
desc: "An exact 53-path obstruction excludes the 65-filter peak cone; one wider nonnegative filter defeats both this certificate and the moment balance."
tags: []
sources: []
id: L9895
statement: |
  Use L9893's lifted histograms and peaks, the machine and local data of L9883, and all 65 primitive filters v in {0,1,2}^4. No nonnegative linear combination of H, the width-one/two moments, and Z_(v,p) for p=0,1, with arbitrary q-dependent coefficients and an arbitrary matched-local correction, gives strict unit-edge descent after the odd-run lift. The same holds for fixed finite lexicographic tuples. The proof supplies 53 positively weighted literal native paths with all these feature sums nonpositive and clock/local sums zero. Nevertheless the q=33,p=0 peak with filter (0,3,1,0) has positive weighted drop against both this certificate and L9894's 21-path certificate; neither certificate excludes the full nonnegative-filter peak family.
status: proved
tier: 0
depends_on: [L9883, L9893, L9894]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9895_finite_peak_cone_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9895_finite_peak_cone_obstruction/_proof|_proof]]: Author argument with literal-integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. This is not a proof of the Collatz conjecture.

This is an exclusion of the explicitly listed cone. A wider natural peak
term survives the same exact tests. The associated global construction
and compatible all-input guard cover remain open.

## Verification

The shared [[research/models_computation/nonlinear_divisibility_reserves/evidence/_index|literal certificate checker]]
recomputes the integer sources and exact rational balances from retained
inputs. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/evidence/main.py
```

The relevant components are `peaks`, `controls`. Each may also be selected with
`--part <name>`. The default runs them all. The finite certificate implies
the universal exclusion only by the proof on this page.

## Roadmap

The stated result has no unproved mathematical premise in its author
argument. Its scope does not settle the [[research/models_computation/nonlinear_divisibility_reserves/_index|remaining all-input reserve construction]].
