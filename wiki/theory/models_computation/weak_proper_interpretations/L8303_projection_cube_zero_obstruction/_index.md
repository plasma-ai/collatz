---
name: theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction
desc: "Positive native covariance identities exclude idempotent zero maps and cube-zero odd increments in every dimension, even for PSD readouts."
tags: []
sources: []
id: L8303
statement: |
  Let P,N be real matrices of any finite dimension with P^2=P and N^3=0.
  For arbitrary s,c_0,c_1 and positive semidefinite quadratic form Q, define
  z(1)=s, z(2m)=Pz(m)+c_0, z(2m+1)=(I+N)z(m)+c_1.
  Then W(n)=floor(log_2 n)+Q(z(n)) fails a native shortcut 3x+1
  comparison at some n>=3. No rank, PNP, dimension or invariant-kernel
  hypothesis is imposed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T04:59:07Z
---

# theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_proof|_proof]]: Three universal rational covariance identities force each odd binomial coefficient into the PSD readout kernel.

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/evidence/_index|evidence/]]: Exact author evidence with retained inputs; finite checks do not independently certify the written proof.

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/square_zero_argument|square_zero_argument]]: A separate 173- and 151-edge derivation for N squared zero retains the literal-kernel distinction needed for PSD readouts.

***

The [proof](_proof.md) uses three exact positive covariance identities
on 81, 114 and 107 native starts. They successively place
N^2 c_1, N^2 s+N c_1, and Ns+c_1 in the readout kernel. Only these
literal vectors are removed; their images under P and N are retained.
The actual odd orbit then has constant quadratic readout, contradicting
the finite all-ones growth segments.

The [evidence](evidence/_index.md) retains all rational weights and checks
every coefficient over the formal algebra with only PP=P and NNN=0.
Its universal substitution argument is part of the written proof.
Standing is author-recorded, tier 0; neither replay nor author review is an
independent whole-statement examination.

## Roadmap

The stated class exclusion has an author proof. The same weights fail for
a size-four nilpotent block, including a proposed negative-semidefinite
relaxation. The
[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|fourth-power-zero theorem]]
uses four different lists of positive native weights. Higher orders still
require separate identities or a different mechanism, as detailed in the
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|remaining affine construction tests]].
