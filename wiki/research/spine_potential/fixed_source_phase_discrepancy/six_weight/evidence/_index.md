---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence
desc: "Exact reconstruction of six-weight windows, formal phase counterexamples, matching ranks and integer head-cut certificates."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/main.py
```

The default and `--quick` modes both run the full declared finite coverage.
NumPy and the repository tools harness are the only dependencies beyond
Python's standard library. All mathematical comparisons use integers or
`Fraction`; no solver is invoked. Expected runtime is under five minutes.
The checker raises explicitly on failure and works with Python optimization.
Generated output belongs in ignored `output/`; cached success warrants nothing.

## Coverage

- All six-weight and smoothed endpoint-maximum windows at depths 1 through
  22. The linear four-weight witness and two maximum-profile cone witnesses
  are reconstructed as well. Complete periods are used through depth 13;
  larger depths construct exactly the endpoint ranges needed by the requested
  windows, including all inverse predecessors. This is not a source census.
- Every possible ordinary source contributing to the requested endpoints
  is independently enumerated through depth 7, using the finite bound
  $m\le2^n x$. The signed phase identity is checked at every window through
  depth 9; direct progression summation checks the rational-cut primitive
  for moduli $1,3,9,27$. Ordered first moments and period masses are checked
  through depth 13. Integer array values are bounded by $7^{22}<2^{63}$;
  16-bit limbs keep the weighted sums within the integer accumulator range.
- First source labels at depths 1 through 10 are independently followed
  under the ordinary forward map. Sources 27 and 31 are checked at every
  prefix through 400, including horizons 22 and 55. The minus-cycle,
  five-map and moving all-odd controls have their exact stated finite inputs.
- Ordered full-capacity windows are checked at preceding depths
  $3,\ldots,10,13,16,18$, and causal source quotas at $7,8,10,13,16$.
  Height-compatible matching is tested on every child window at depths
  $8,10,12$. At depth 8 a separate unweighted matching and vertex cover
  certify every benefit-level rank; at depths 8 and 10 the threshold
  dynamic program independently agrees with weighted greedy.
  Local source-slot majorants are tested at $3,\ldots,8,10,12$.
- The three cubic-head certificates have $(n,h,j)=(16,17,10)$,
  $(18,18,10)$ and $(18,19,12)$. Each saved threshold vector is evaluated
  directly in the Hall-deficit formula, with benefit-layer completeness
  checked. Integer benefits are rounded upward, so the resulting rank
  integrals are rigorous upper bounds. The analytic infinite-source tail
  is paid with an independently checked rational fifth-root bound.

## Retained mathematical inputs

`assets/formal_profiles.json` contains two integer phase perturbations
at depth ten with suffix lengths three and six. Each record stores only
its domain, nonzero variable cells and the exact comparison value.
The fixed top three layers are reconstructed from the literal recurrence.
All parent constraints and child violations are checked afresh. This
supports the formal-class refutation
[[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_index|L7790]].

`assets/finite_duals.json` contains integer inequality and equality prices
with denominator $10^9$, for all five depth-eleven windows in the specified
depth-ten formal model with nine-step suffix capacities. The checker
reconstructs every constraint and pays all positive coefficient residuals
with finite cumulative variable caps. The recorded bound is verified;
optimizer status and floating feasibility are not inputs. This diagnostic
model uses full parent bit bounds and is not the current S6 induction.

`assets/head_cuts.json` contains the domains, benefit levels, threshold
vectors and exact comparison values of the three head certificates.
Neither the discovery matching nor a dynamic-program optimum is trusted.
Any valid cut gives the needed rank upper bound, and each bound is
recomputed from the literal suffix supply and ordinary source slots.

The files in `util/` supply the positive phase recurrence, exact progression
costs, integer capacity operations, augmenting-path matching and certificate
verification. The analytic proofs are on
[[theory/models_computation/pair_trace/L7786_six_weight_phase_identity/_proof|L7786]],
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_proof|L7787]] and
[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_proof|L7788]].
The finite evidence proves neither the full
[[theory/models_computation/pair_trace/L7789_six_weight_window/_index|S6 conjecture]]
nor its all-depth head majorant, and confers no independent verification tier.
