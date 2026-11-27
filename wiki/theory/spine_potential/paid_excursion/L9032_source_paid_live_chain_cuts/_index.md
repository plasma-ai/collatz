---
name: theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts
desc: "Every failed live link between selected visits has a charge at the unchanged positive original, with complete endpoint mass."
tags: []
sources: []
id: L9032
statement: |
  Let x_j be a finite positive shortcut-three orbit from m, with
  lambda_j=3^o_j/2^j>1 for every nonzero time under consideration,
  and Gamma_j=(x_j+1)/lambda_j. Select any times i_0<...<i_s.
  A consecutive selected link k is bad if lambda_v<lambda_(i_k)
  for some i_k<v<=i_(k+1). Let B be their number. If B>0, then
  sum_(bad k) m/x_(i_k) <= sum_(bad k) 1/lambda_(i_k)
    < 2(Gamma_(i_s)-Gamma_(i_0)).
  If B>0 and all selected x_i<X, then
  B<(2X/m)(Gamma_(i_s)-Gamma_(i_0)).
  Cutting exactly at bad links covers every selected visit by B+1
  contiguous chains of native live subpaths. If the original prefix
  is nonrepeating, put K=8/(1-2^(-1/40)) and
  B_m=m exp((K/3)m^(-1/40)); then B<2X(B_m-m)/m when B>0.
  If B=0, the weighted sums vanish and one chain suffices; no strict
  inequality against a zero Gamma increment is asserted. No
  sublinear unweighted loss bound or original-source rank price is claimed.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:37:16Z
---

# theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/_proof|_proof]]: First relative coefficient dips give disjoint positive Gamma charges, and cutting at exactly those dips gives a complete cover.

[[theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence/_index|evidence/]]: Exact original-source chain cuts on eleven finite optima, the first-selected failure, and signed native controls.

***

This is an author-recorded finite inequality. Its complete proof is
[_proof.md](_proof.md). The selected times are arbitrary, including
four-aligned coefficient records or visits to a specified endpoint set.
All coefficients and both boundary terms refer to the same original m.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies only the finite distinct-prefix carry bound]]
used for B_m. The marker identity, weighted inequality and complete
chain cover do not require that premise or distinct states.

## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9032_source_paid_live_chain_cuts/evidence/main.py`.
The [evidence scope](evidence/_index.md) preserves all eleven original
finite optima and the original11 cover counterexample. These finite
checks give no independent verification tier.

## Roadmap

The stated weighted bound has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint|common-endpoint analysis explains why its linear height cost leaves the unweighted loss open]].
It supplies no proof or refutation of L529 or of the mixed supplier.
