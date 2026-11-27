---
name: theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing
desc: "Last-bit curvature gives sufficient twist-uniform mixing; multi-step contraction can hold when the one-step fixed-point test fails."
tags: []
sources: []
id: L1227
statement: |
  Let H[l,b]=rho(h(l,b)) for a finite-group last-bit cocycle h and a
  unitary irreducible representation rho. For arbitrary ancillary unitary
  letter twists, every step has norm squared 2+2 max_j |cos(phi_j/2)|,
  where exp(i phi_j) are the eigenvalues of rho(kappa),
  kappa=h00^-1 h01 h11^-1 h10. Consequently the normalized n-step norm
  is at most c_rho^n, c_rho=max_j cos(|phi_j|/4). For abelian h the
  curvature subgroup fibers are conditionally uniform, with atom error
  O(3^M c_*^n) on populated fixed-length progressions modulo 2*3^M,
  after adjoining the ordinary quotient reader. The fixed-point-free
  one-step condition is sufficient, not necessary for twist-uniform
  exponential contraction: h00=(012), h01=h10=1, h11 a reflection in
  S3 contracts in pairs with squared factor (17+sqrt(33))/32 in its
  standard representation and one-step factor 1/sqrt(2) in its sign
  representation. [Progression and free-digit conventions: proof.]
status: proved
tier: 0
depends_on: ["L1221"]
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing/_proof|_proof]]: Last-bit curvature gives sufficient twist-uniform mixing; multi-step contraction can hold when the one-step fixed-point test fails. Complete argument at author standing.

***

The [complete argument](_proof.md) establishes the statement at its specified scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 identifies the ordinary quotient reader and actual progression fiber]].

## Standing and scope

Proved, tier 0, author-recorded. No independent verification or acceptance is asserted.
This does not prove or refute YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/reset_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/reset_configurations/evidence/_index|evidence account states its finite coverage and limitations]].
The universal assertions rest on the proof, not on numerical samples.

## Roadmap

The stated result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier retains the general support, boundary, wall-supply and termination-certificate gaps]].
