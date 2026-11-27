---
name: theory/g1_tower/L3456_integral_lift_phase_bound
desc: Rational dual phases certify the least cost of every integral source lift, with an expensive burst image and a successful guarded subfamily.
tags: []
sources: []
id: L3456
statement: |
  Let J be the full integer evaluation kernel of an integral contact
  module K, with basis j_1,...,j_r, r>=1, and rational dual basis y_i
  in its real span. For any lift u and positive coordinate weights w_k,
  put eta_i=dist(<y_i,u>,Z). Every other lift u' of the same image
  satisfies ||u'||_infinity>=eta_i/||y_i||_1 and
  sum w_k|u'_k|>=eta_i/max_k(|y_i,k|/w_k). Writing
  u=u_perp+sum xi_i j_i, xi_i=<y_i,u>, the least squared Euclidean
  lift norm is ||u_perp||^2+min_(z in Z^r)||sum (xi_i+z_i)j_i||^2.
  The phases xi_i modulo Z are well-defined rational linear functions
  on the actual image. At the retained irregular reset cut D=80,L=153,
  e=179, both source-aligned Gauss rows have odd bank content one and
  every integral lift has weighted cost exceeding 2^240 and 2^242,
  respectively. Nevertheless an explicit same-contact guarded source
  row has height bit length 50, full bank content 6912=2^8*27, and
  more than 25 bits of primitive weighted gain. Releasing to L=145
  also supplies a guarded positive-gain lift. The source through degree
  306 has an actual positive finite realizer, not an asserted infinite
  positive H1 realizer. No cofinal lift-phase bound is asserted.
status: proved
tier: 0
depends_on: [L3453, L3454, L3455]
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3456_integral_lift_phase_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3456_integral_lift_phase_bound/_proof|_proof]]: Integral evaluation fibers have rational dual phases; exact lower certificates separate expensive minima from an affordable source subfamily.

[[theory/g1_tower/L3456_integral_lift_phase_bound/evidence/_index|evidence/]]: Full-kernel rational dual certificates, tested real-weight failures, actual positive realizers and affordable source-row repairs.

***

**Standing.** Author-recorded proof and exact finite dual certificates, tier 0.

**Dependency roles.** [[theory/g1_tower/L3453_contact_defect_image_update/_index|L3453 identifies the full integral evaluation kernel and transports actual lifts]].
[[theory/g1_tower/L3455_real_tail_lift_bound/_index|L3455 defines the finite source-aligned metric and retains the selected image rows]].
[[theory/g1_tower/L3454_positive_integer_root_minimum/_index|L3454 supplies the root guard and the complete original-bank norm consumer]].

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/main.py`.
The driver recomputes rational duals from a full integral kernel, checks their
pairings and exact cost bounds, and verifies the positive shortcut trajectories.
It also checks the released lift, its full-image precision and its positive
cost inequality through the shared retained source data.

## Roadmap

The counterexample concerns the specified integral fibers, not every
source row or every multiple of their evaluated directions.
[[theory/g1_tower/L3461_projective_source_quotient/_index|Full-content rational lifts]] remove these phases from the enlarged family when the direction's source precision is independently warranted. The fixed-fiber lower bounds remain true. The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal H1 sketch]] still requires a guarded real quotient-norm estimate with complete original-prefix costs.
