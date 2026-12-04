---
name: theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction
desc: "A unipotent odd linear part and a zero linear part of rank at most one cannot supply a weak length-plus-quadratic value."
tags: []
sources: []
id: L8288
statement: |
  Let J and A be finite-dimensional real matrices, with J unipotent
  and rank(A)<=1. For arbitrary real vectors s,c0,c1 define actual
  binary states z(1)=s, z(2m)=A z(m)+c0, and
  z(2m+1)=J z(m)+c1. For every positive definite quadratic form Q,
  W(n)=floor(log_2 n)+Q(z(n)) fails W(n)>=W(C(n)) at some positive
  integer n>=2, where C is the shortcut 3x+1 map. No assumption of
  joint triangularity or of an aligned rank-one image is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T21:13:39Z
---

# theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_proof|_proof]]: Visible periodic-block transfer reduces a rank-one reset to a fixed image, followed by an actual-prefix equality pump.

[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/evidence/_index|evidence/]]: Exact initialized-carry identities, rank-one polynomial interfaces, and the matched-prefix transfer.

***

The [proof](_proof.md) initializes the multiplication carry with a fixed
suffix and checks that the output suffix preserves the expanding mode.
Actual prefixes in each residue class modulo three make that mode visible.
Periodic-block cycles then force the rank-one image to be fixed by J.
Higher odd polynomial growth is contradicted by a short-run/long-run
family. The remaining affine plane has a translation odd map and is
excluded by an exact state-equality transfer whose numerals start with 10.

The [evidence](evidence/_index.md) replays these arithmetic interfaces and
the transfer with exact arithmetic. This is an author proof, tier 0; no
independent examination or whole-target proof is claimed.

The argument closes a singular boundary of
[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|the translation theorem]]
and uses a different leading-prefix transfer from
[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|the finite-period theorem]].
It does not exclude higher-rank singular maps or nonunipotent odd linear
parts, and supplies no invariant interpretation for the
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target construction]].

## Roadmap

The stated exclusion has no remaining mathematical gap; the cases it leaves out are named above.
