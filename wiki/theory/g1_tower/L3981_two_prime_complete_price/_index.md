---
name: theory/g1_tower/L3981_two_prime_complete_price
desc: A uniform cubic price and conditional critical prime faces retain every original source coefficient and expose singular exceptions.
tags: []
sources: []
id: L3981
statement: |
  For the complete Thue-Morse source xi after prefix 1110, let
  D=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)), lambda=2^p3^ell,
  p<0, ell integer, a>=1,N>=2. Set m=a+N-1, Delta=N(N^2-1)/6,
  S=sum_i binom(a+2i,2), k_j=min_coeff v_j(D),
  P=2^-k2 3^-k3 D/C6 fully primitive and H=v2(P(xi)), when nonzero.
  Then k2=pS, eta2=H-N(20m^2+67m+11)-min(-p,40)Delta>=0 and
  eta3=k3-ell N binom(m,2)+N(16m^2+37m)-min(ell-32,0)Delta>=0.
  For ell>0, writing l=log2(3), H-log2||P||_1 is at most
  eta2+eta3*l+log2 C6-(64l-80)N^3/3+(67-21l)N^2+(13-41l)N/3,
  uniformly even when p,ell,a depend on N. The exact two-prime
  coefficient F(x,y)=min(x,40)-max(x,y)+min(y-32l,0) has maximum
  40-32l precisely on 40<=x<=y<=32l, where x=-p,y=ell*l.
  At p=-40,ell=32, put W_(a,n)=(3-epsilon_(a+i+j)). If
  v2(det W_(a,N))<28+10a, H=40S+87Nm+11N+v2(det W_(a,N)).
  If v3(det W_(a-1,N-2))<10, the constant coefficient attains k3,
  and k3=-53Nm+16N^2+(16a-54)N+57-26a+v3(det W_(a-1,N-2)).
  No upper bound on the excess valuations or C6 is asserted.
status: proved
tier: 0
lean: Collatz.L3981.claim
depends_on: [L3969]
created: 2026-10-29T03:14:08Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3981_two_prime_complete_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3981_two_prime_complete_price/_proof|_proof]]: Uniform two-prime price, the complete critical Schur complement and exact singular exclusions.

[[theory/g1_tower/L3981_two_prime_complete_price/evidence/_index|evidence/]]: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the full scope and remaining gaps. The declaration named in the
`lean:` field, `Collatz.L3981.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the
tier stays as recorded. The Lean proof uses the source of L3969. No
independent review or whole-pillar conclusion is claimed.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete original source]]. The prime faces, Schur reduction and price are derived here.

The [evidence](evidence/_index.md) rebuilds the exact finite tests and
controls. The infinite statements follow from the written argument,
not extrapolation from those tests.

## Roadmap

The stated result has no open proof step. Cofinal primitive height for
the actual source and acquisition on arbitrary H1 integer orbits remain
open in the [whole-source sketch](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index.md).

[[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|L3991 gives a complete coefficient replacement beyond the nonsingular Schur window when its weighted inverse condition holds]]. The condition is not a proved uniform estimate, and the stronger integral-inverse assertion is refuted by [[theory/g1_tower/L3992_integral_four_mode_inverse/_index|L3992's exact TM witnesses]].
