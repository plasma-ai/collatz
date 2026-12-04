---
name: theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion
desc: "A complete two-place determinant bound and connected rational planes give an elementary conditional exclusion criterion."
tags: []
sources: []
id: L10719
statement: |
  For the shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x,
  fix one positive integer m with convergent real affine carry s_n -> S.
  For any prefix agreeing through L positions with U V^infinity, put
  u=|U|, c=|V|>=1, a=o(U), b=o(V), and assume L>=u+c and 3^b>2^c.
  With C_W defined by 2^|W| T_W(x)=3^o(W)x+C_W, form the whole row
  X=(A,B,C)=(3^(a+b),3^a*2^c,-C_U*(3^b-2^c)-2^u*C_V).
  For any three such rows define K=min_(i!=j)(c_i+L_j),
  J=min_(i!=j)(a_i+b_i+a_j), E_i=S*(A_i-B_i)+C_i, and
  Bnd=sum_(i,j,k distinct) A_i*B_j*|E_k|. Then
  2^K*3^J divides det(X_1,X_2,X_3), and |det|<=Bnd.
  In particular Bnd<2^K*3^J forces rational linear dependence.
  There is no infinite sequence of these rows with c_i -> infinity,
  2^c_i/3^b_i -> 0, adjacent pairs independent, and the strict bound
  on every consecutive triple eventually. More generally there is no
  such unbounded expanding sequence in one rational plane obtained by
  gluing certified triples along independent shared pairs.
  No algebraicity of S, external approximation theorem, or universal
  supply of such triples is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:34:38Z
---

# theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_proof|_proof]]: A complete two-place determinant bound and connected rational planes give an elementary conditional exclusion criterion.

***

The [proof](_proof.md) gives the definitions, arithmetic identities and
full scope of the proposition.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence/_index|The exact finite evidence checks source phases, whole content and the stated counterexamples]].
The universal statement relies on the proof, not on a finite census.

## Roadmap

The stated conditional proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|The complete fixed-cut argument retains the missing supply of connected planes or a paid transition inequality]].
This claim does not settle L529.
