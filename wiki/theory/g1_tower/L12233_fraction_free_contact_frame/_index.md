---
name: theory/g1_tower/L12233_fraction_free_contact_frame
desc: "Minimal-degree fraction-free contact frames guarantee original-value escape while exposing every pivot content and missing integral saturation."
id: L12233
statement: |
  Let F be a formal power series with integer coefficients,
  p odd, q=2/p and d>=1. Starting with the
  rows 1,Y,...,Y^d, at contact order n let delta_i=[z^n]S_i(z,F),
  choose a nonzero-discrepancy row p0 of least z-degree D_p0, and set
  S'_p0=z S_p0, S'_i=(delta_p0 S_i-delta_i S_p0)/g_i for i!=p0,
  where g_i is the positive gcd of all coefficients of the numerator.
  The rows form a Q[z]-basis of all contacts of Y-degree at most d
  and order at least n;
  their leading coefficient vectors are independent and sum D_i=n.
  Their coefficient matrix has determinant Delta_n z^n with nonzero
  integer Delta_n, and Delta_(n+1)=Delta_n delta_p0^d/product g_i.
  For J_i(X)=p^D_i S_i(q,-X), the absolute determinant of their
  original coefficient matrix is 2^n abs(Delta_n); hence at least
  one J_i(C) is nonzero for every C. Updates satisfy J'_p0=2J_p0
  and J'_i=(delta_p0 J_i-delta_i p^(D_i-D_p0)J_p0)/g_i,
  with the second term zero when delta_i=0. The rows need not be
  a full integral capped contact basis; no escaping norm bound follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L12233_fraction_free_contact_frame

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12233_fraction_free_contact_frame/_proof|_proof]]: Complete author argument, retained finite certificates and exact limitations.

***

The [proof](_proof.md) states the full argument and its limits.
**Standing.** Author-recorded, tier 0. No independent or formal warrant.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|exact finite replay of the declared controls]].
It reconstructs complete images and integral lifts. It does not establish
the cofinal H1 input in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|original-source proof sketch]].

## Roadmap

The stated minimal-degree fraction-free contact frame escape and pivot-content accounting are closed at author standing (tier 0; no independent review or Lean formalization). Supplying integral saturation and the cofinal H1 input in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|the original-source residual-price sketch]] remains open.
