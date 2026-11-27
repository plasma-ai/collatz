---
name: theory/g1_tower/L3816_joint_center_primitive_rays
desc: An arbitrary rational source center and one primitive direction determine both centers, their joint gcd and an exact fully paid success criterion.
tags: []
sources: []
id: L3816
statement: |
  Let M,m,N,S be positive integers and let r,b be coprime positive integers,
  r odd and 3 not dividing b, with Q=2^N*b-3^S*r nonzero. Put Delta=r*m-b*M.
  For reduced p/q, q>0, p+M*q>0, set q0=p/q and qj=(b*p-Delta*q)/(r*q).
  Write d=gcd(q,b), e=gcd(r,p+M*q), H0=max(abs(p),q), gamma=max(1,abs(qj)).
  Then the endpoint height is H(qj)=r*q*gamma/(d*e), the common denominator
  is L=r*q/e, and the full gcd of 3^S*L*(M+q0) and 2^N*L*(m+qj)
  is (p+M*q)/e. The primitive equation has P=3^S*r and P+Q=2^N*b.
  With Lambda=2^N/(r*abs(Q)), W=(M+1)*H0*H(qj)*abs(Q) satisfies
  W/2^N=(M+1)*H0*q*gamma/(d*e*Lambda). Every rational pair with centered
  ratio b/r occurs. For shifts 0<=s<N, 0<=t<S, use r0=2^s*r/c,
  b0=3^t*b/c, c=gcd(2^s*r,3^t*b). The corresponding primitive residual is
  2^(N-s)*b-3^(S-t)*r and the price formula replaces Lambda by
  c*2^(N-s)/(r*abs(Q)), with d,e computed on r0,b0. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:40:50Z
updated: 2026-10-28T19:52:06Z
---

# theory/g1_tower/L3816_joint_center_primitive_rays

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3816_joint_center_primitive_rays/_proof|_proof]]: An arbitrary rational source center and one primitive direction determine both centers, their joint gcd and an exact fully paid success criterion.

***

The [proof](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|The complete-word and joint-center sketch]] explains the remaining cofinal price obligation. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/evidence/_index|finite exact evidence]] tests the stated formulas on complete positive integer histories; the universal deductions are the written proof.

The construction is elementary and finite. Its use as a cofinal approximation supplier is an open problem described on the research page.

## Roadmap

The stated result is closed at author standing. A cofinal supplier on one fixed integer path remains open; these necessary restrictions and exact constructions do not supply it.
