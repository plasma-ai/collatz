---
name: theory/g1_tower/L3990_qualified_derivative_faces
desc: "Qualified critical derivative faces and a content-independent large-order exclusion."
tags: []
sources: []
id: L3990
statement: |
  For the complete critical TM pencil D_(N,a)=sum c_j X^j, a>=1,
  N>=2, 0<=r<N and d=N-r>=2, define F(N,r,a) and e0 as in the proof.
  Every nonconsecutive complete normalized head minor satisfies (M),
  and v3(c_r)>=F(N,r,a). If omega=v3 det W_(a+2r-1,d-2)<10,
  then v3(c_r)=F+omega and c_r is the unique three-minimum coefficient
  of D^[r]. At a=1 and d=0,3,4,5 modulo six, B2=H0(d). Every
  primitive derivative with nonzero source value satisfies (D0+).
  If also v3 det W_(0,d-2)<10, the exact relaxed-bound difference is (D);
  as d tends to infinity along these qualified windows, liminf r/d above the positive root
  of 48 log2(3) rho(1+rho)=80/3-16 log2(3) forces negative gain eventually.
  No uniform singular-placement or six-free content bound is asserted.
status: proved
tier: 0
depends_on: [L3981, L3983, L3988]
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T08:00:06Z
---

# theory/g1_tower/L3990_qualified_derivative_faces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3990_qualified_derivative_faces/_proof|_proof]]: Qualified derivative faces, nonconsecutive head bounds and exact displacement certificates.

[[theory/g1_tower/L3990_qualified_derivative_faces/evidence/_index|evidence/]]: Rebuild complete derivative faces, 2406 nonconsecutive minors and every potentially competitive placement in the stated singular windows.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains all residual conditions. No independent verification or solution of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the complete normalized heads and qualified binary/ternary Schur faces]]. [[theory/g1_tower/L3983_cofinal_critical_faces/_index|L3983 supplies the start-one parity selection and negative-root norm guard]]. [[theory/g1_tower/L3988_terminal_derivative_price_bounds/_index|L3988 supplies the coefficient two-face used for primitive derivatives]].

The [evidence](evidence/_index.md) reconstructs complete original polynomials and tests nonconsecutive and singular placements. Finite checks do not remove the hypotheses.

## Roadmap

The conditional result has no open proof step. Uniform singular placement, small derivative orders and six-free content remain open in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/growing_derivative_faces|the growing-degree sketch]].
