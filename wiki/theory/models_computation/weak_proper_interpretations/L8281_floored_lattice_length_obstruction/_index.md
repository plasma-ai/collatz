---
name: theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction
desc: "No finite nonnegative floored min/max additive counter readout L+p_0 is weak on every actual shortcut Collatz edge."
tags: []
sources: []
id: L8281
statement: |
  Let L(n)=floor(log_2 n), p(1) be any fixed nonnegative vector in
  finite dimension, and p(2m+b)=G_b(p(m)). Each coordinate of G_b is
  max(0,op{p_j+w_bij:j in S_bi}), where each S_bi is nonempty, op is
  min or max, and every weight is a finite real number. Then
  W(n)=L(n)+p_0(n) fails W(n)>=W(C(n)) for some positive integer n>=2,
  where C(n)=n/2 for even n and (3n+1)/2 for odd n.
status: proved
tier: 0
depends_on: ["L8280"]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_proof|_proof]]: Exact integer endpoints with any common odd suffix and simultaneous fair bulk words.

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/evidence/_index|evidence/]]: Solver-free exact replay with finite coverage and explicit mathematical limits.

***

The [proof](_proof.md) builds one actual finite Collatz segment whose
endpoints have arbitrarily fair binary bulks, the same freely chosen odd
suffix, and an asymptotic length ratio greater than one.
[[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|Finite phase transfer]] gives the same nonnegative normalized
readout rate at both endpoints. The added length makes the comparison fail
even when that rate is zero.

Author-recorded, tier 0; no independent examination is retained. The
[evidence](evidence/_index.md) checks literal segments and local tangent
identities. The deterministic and arithmetic limit arguments remain
subject to mathematical scrutiny.

Universal nonexistence does not decide any finite necessary formula.
The 87-comparison, 385-profile formula retained with L5985 stays UNKNOWN.
A bare proper readout p_0 with zero synchronized rate is not excluded.
The [[research/models_computation/weak_proper_interpretations/signed_affine_construction|signed affine construction]]
is a different explicit remaining route.

## Roadmap

The stated obstruction to weak floored additive length-plus-counter readouts is closed at author standing (tier 0; no independent review or Lean formalization). Resolving bare proper readouts with zero synchronized rate and [[research/models_computation/weak_proper_interpretations/signed_affine_construction|the signed affine construction]] remains open.
