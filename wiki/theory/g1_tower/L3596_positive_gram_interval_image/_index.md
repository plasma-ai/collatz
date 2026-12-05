---
name: theory/g1_tower/L3596_positive_gram_interval_image
desc: Five rational Gram coordinates realize the full nonnegative output interval, on the published Meyer isotropy premise.
tags: []
sources: []
id: L3596
statement: |
  Assume the published Meyer theorem for indefinite rational quadratic
  forms in at least five variables. Let A be a rational symmetric positive definite
  d by d matrix, d>=5, and F=A_00. For nonzero beta in Q^d set
  r(beta)=F-beta_0^2/(beta^t A^(-1) beta).
  The image for beta_0!=0 is exactly [0,F) intersect Q; allowing beta_0=0
  gives exactly [0,F] intersect Q. This is an image identity, with no
  bound on the height of beta or on a source-dependent approximation.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:16:24Z
updated: 2026-12-05T07:07:01Z
---

# theory/g1_tower/L3596_positive_gram_interval_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3596_positive_gram_interval_image/_proof|_proof]]: Five rational Gram coordinates realize the full nonnegative output interval, on the published Meyer isotropy premise.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
has not been independently reviewed or formally verified. Its scope is the
stated construction, not L527 or an arbitrary-source height theorem.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/positive_source/evidence/main.py` from the repository
root. The [[research/spine_potential/g1_tower_kill_l527/positive_source/evidence/_index|finite evidence]] states its exact domains
and does not replace an all-order proof or the external Meyer premise.

## Roadmap

The stated proposition is complete at author standing. The
[[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source supplier argument]] still needs an
arithmetic cofinal height estimate on one ordinary integer H1 source.

**External premise.** The [[../library/davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|Meyer statement]] is claims-checked against the print of Davenport (1956), p. 81, which reports the theorem as Meyer's and does not prove it; its proof is external. No effective representing-vector bound is consumed.
