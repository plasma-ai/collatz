---
name: theory/g1_tower/L10464_one_sided_affine_source_bound
title: A one-sided bound for an integral affine source lift
desc: The harmful correction determines sign, while the entire helpful correction remains in the integer size budget at the same normal order.
id: L10464
statement: |
  Let F=sum c_l z^l have nonnegative integral coefficients and F(2/3)=-C
  in Q_2 for a positive integer C. Set rho=2/3, n>=3, d=n-1, N=2n-2,
  1<=T<=n-2 and s in {1,3}. Write (c_0-X)^s-c_0^s=sum_(j=1)^4 a_j X^j.
  For integral t>0 and x_(j,a), let Q_j=t a_j+sum_(a=T)^(n-2)x_(j,a)z^a
  and Q_0=-[sum_(j=1)^4 Q_j F^j]_<n. Assume Q(z,F)=O(z^N).
  Put B=(C+c_0)^s+[(F-c_0)^s]_<n(rho),
  D_(j,a)=(-C)^j-[F^j]_<n-a(rho),
  P=sum rho^a max(0,x_(j,a)D_(j,a)) and
  H=sum rho^a max(0,-x_(j,a)D_(j,a)).
  Then I=3^d Q(rho,-C) is an integer divisible by 2^N, with
  I/3^d=tB+P-H. If H<tB, then tB+P>=2^N/3^d.
  If S=F_R(rho)<infinity, this implies
  t+sum |x_(j,a)|rho^a>=2^N/(3^d max(B_*,M_*)), where
  B_*=(C+c_0)^s+(S-c_0)^s and M_*=C^4+max(1,S)^4.
status: proved
tier: 0
depends_on: [L10463]
created: 2026-10-29T07:20:00Z
updated: 2026-10-29T07:46:42Z
---

# A one-sided bound for an integral affine source lift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10464_one_sided_affine_source_bound/_proof|_proof]]: Exact normal contact gives an integer floor; the source identity separates sign from the complete positive upper size.

***

The [proof](_proof.md) includes the exact finite identities and the
same-order asymptotic consumer. It is author-recorded; no independent
verification tier is asserted.

**Dependency role.** The finite algebra is proved directly.
[[theory/g1_tower/L10463_finite_real_source_mass/_index|L10463 supplies the finite real mass when the series comes from a divergent positive integer orbit]],
which makes the source constants uniform over its normal orders.

**Open application.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|The one-sided selected-class construction]]
seeks an integral lift below this floor on the full H1 class. It has
finite exact witnesses, not a cofinal supplier or a solution of L527.
The complete anchor-image index is still payable.

**Verification.** The universal conclusion follows from the proof.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/signed/_index|exact replay]]
checks full normal forms, unchanged finite sources, all index factors,
the separate harmful and helpful costs, and the control's integer floor.

## Roadmap

The stated arithmetic floor and conditional consumer are proved at
tier 0. The cofinal integral selection price remains open.
