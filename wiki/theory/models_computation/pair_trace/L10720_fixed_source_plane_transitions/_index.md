---
name: theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions
desc: "Primitive planes retain a finite original-source cutoff and an integer payment at each one-point transition."
tags: []
sources: []
id: L10720
statement: |
  Let P=3^p>Q=2^ell, with p,ell positive integers, and let a fixed
  positive integer m follow a finite affine block history Q*x_(n+1)=P*x_n+c_n
  with c_n in a finite positive integer alphabet. For its expanding periodic
  approximants use the whole rows X=(P^(u+c),P^u*Q^c,X3) of L10719 in block
  notation, with Q^L dividing m*(X1-X2)-X3 and L>=u+c.
  If a primitive integer plane (alpha,beta,gamma) contains a row, then
  Q^c divides U=alpha+gamma*m. If U!=0, c<=floor(v2(U)/ell).
  If gamma=0 at most one c occurs. If U=0 and gamma!=0, put B=beta/gamma
  and Smin=Cmin/(P-Q); then B>m and (P/Q)^c<=(B+Smin)/(m+Smin).
  Thus one fixed rational plane has bounded period lengths for this m.
  If distinct primitive planes with nonzero third coordinates share one row,
  there is a nonzero integer t with gamma'*alpha-gamma*alpha'=t*Q^c,
  gamma'*beta-gamma*beta'=-t*P^c, and gamma'*U-gamma*U'=t*Q^c.
  Sharing one point alone does not force equal planes: source 121 realizes
  the native blocks 101,101,110 and the adjacent prefix planes (7,-7,1)
  and (439,-405,81), with transition integer 2 and determinant -9216.
status: proved
tier: 0
depends_on: [L10719]
created: 2026-10-29T08:20:00Z
updated: 2026-10-29T08:34:38Z
---

# theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10720_fixed_source_plane_transitions/_proof|_proof]]: Primitive planes retain a finite original-source cutoff and an integer payment at each one-point transition.

***

The [proof](_proof.md) gives the definitions, arithmetic identities and
full scope of the proposition.

**Dependency roles.** [[theory/models_computation/pair_trace/L10719_periodic_approximant_plane_criterion/_index|L10719 supplies the whole-row source congruence]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/evidence/_index|The exact finite evidence checks source phases, whole content and the stated counterexamples]].
The universal statement relies on the proof, not on a finite census.

## Roadmap

The stated conditional proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|The complete fixed-cut argument retains the missing supply of connected planes or a paid transition inequality]].
This claim does not settle L529.
