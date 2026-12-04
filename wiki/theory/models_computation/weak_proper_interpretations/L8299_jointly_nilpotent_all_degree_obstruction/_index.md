---
name: theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction
desc: "Every finite-degree binary subsequence state fails some native weak comparison for a length-plus-PSD-quadratic readout."
tags: []
sources: []
id: L8299
statement: |
  For a positive integer n, let S_u(n) count scattered occurrences of u in
  the binary expansion after deleting its leading one, including S_empty=1.
  For every finite D>=0 and every positive semidefinite real quadratic form q
  on (S_u: |u|<=D), W(n)=floor(log_2 n)+q(S(n)) fails
  W(T(n))<=W(n) for some n>=3, where T is the shortcut 3x+1 map.
  This includes finite homogeneous digit representations I+N_0,I+N_1 whose
  increments generate a nilpotent associative algebra, with a PSD readout.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_proof|_proof]]: Positive Walsh degrees, endpoint conditioning, arithmetic carry bounds and two residue families exclude every finite subsequence degree.

[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/evidence/_index|evidence/]]: Exact author evidence with retained inputs; finite checks do not independently certify the written proof.

***

The [proof](_proof.md) controls the highest fair-word degree by positive
Walsh sums, then compares two families of actual finite native orbit segments.
An endpoint expansion and arithmetic-progression digit estimates make the
boundary error uniform after taking the long-prefix limit. The conclusion is
that **some native edge fails**; no assertion that this edge is odd is needed.

The argument is author-recorded, tier 0, with no independent whole-proof
examination. The [evidence](evidence/_index.md) replays the two residue families,
finite digit-moment checks and nine concrete failing native edges. These are
finite illustrations; the all-degree argument is the written proof.

Individual unipotence does not imply joint nilpotency. This is an exclusion of
a representation class and asserts no divergent integer orbit.

## Roadmap

The stated exclusion has an author proof. Construction outside this algebra
remains in the [[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole weak-proper construction sketch]].
