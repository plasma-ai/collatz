---
name: theory/g1_tower/L11708_literal_polynomial_source_forms
desc: |
  An exact native polynomial system supplies binary precision and four finite guarded gains after full saturation.
tags: []
sources: []
id: L11708
statement: |
  Let c_i=i(i-1)/2+sum_(j=0)^i floor(sqrt j), q=2/3,z=2^18/3^17,
  m=3r,n=2r,L=m+n+1,E=m(m+1)/2+mn+18L, with r>=1. For tau>=0 set
  nu_j=j(c_(m+1)-c_m) and
  mu_j=sum_(i=1)^j(c_(m+n+2-2i)-c_(m+n+1-2i)). Take integer
  b_(j,e), nu_j<=e<=mu_j+tau, and Q(Y,X)=sum b_(j,e)Y^e X^j.
  If sum_(j,e:e+c_(k-j)=s)b_(j,e)=0 for every m<k<L and s<E-18k,
  then Q(q,X) times sum_i q^c_i X^i has all coefficients past m
  of binary order at least E-18k at degree k. For its degree-m
  truncation P, every nonzero pair (3^16Q(q,z),P(z)), after clearing
  its full denominator and dividing its whole gcd g, has both complete
  original-source residuals of order at least E-v2(g) on every native
  prefix of N>=L rows with d_i=16+i+floor(sqrt i), unit gaps and carry1.
  The prescribed system has minimum overheads tau=1,3,11,14,32,60 at
  r=1,2,3,4,6,8 respectively, with ranks1,1,2,1,2,5. At (r,tau)=
  (3,11),(4,15),(6,33),(8,60), the retained saturated coefficient bases
  and their paid source-image combinations give primitive3|A,3 not
  dividing B, and gain e-log2 max(|A|,|B|)>=98,174,355,543 respectively.
  All four use the same positive5260-bit source and complete82-row endpoint.
  These are finite certified witnesses, not an asymptotic height bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11708_literal_polynomial_source_forms

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11708_literal_polynomial_source_forms/_proof|_proof]]: Author proof of L11708 with its full arithmetic scope and controls.

***

**Standing.** Author-recorded proof and exact finite certificates,
tier0. No independent verification is recorded. The [proof](_proof.md)
proves the formal precision implication; the finite assertions are
reproduced by the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/_index|local evidence]] from complete retained integer
coefficient witnesses.

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/native_polynomials|construction account]] proves the saturation algorithm, gives
the small-order failed support and pays the source-image combinations.
Its literal coefficients distinguish it from an invariant-profile
argument. The [[theory/g1_tower/L11707_clean_index_source_barrier/_index|clean-index barrier]] limits the next possible inference:
a native binary-phase bound remains necessary even if all outside
index factors disappear. Transfer to arbitrary H1 carries is separate.

## Roadmap

The stated native polynomial precision implication and four finite guarded certificates are closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal native binary-phase bound and transferring to arbitrary H1 carries in [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/native_polynomials|the native-polynomials sketch]] remain open.
