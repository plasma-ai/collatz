---
name: theory/g1_tower/L3823_complete_rational_center_grid
desc: "Every cheap positive rational-center pair lies in an explicit finite convergent and divisor grid with all prices retained."
tags: []
sources: []
id: L3823
statement: |
  Let M,m,N,S be positive integers, and for nonzero integer n put
  out(n)=|n|/(2^v2(n)3^v3(n)). Put H(p/q)=max(|p|,q) for a
  reduced rational with q>0. For rational centers q0,qj with M+q0>0
  and m+qj>0, write (m+qj)/(M+q0)=b0/r0 in lowest terms.
  There are unique e|r0,d|b0,k,tau>=1, with f=r0/e,c0=b0/d,
  gcd(k,f*d*tau)=gcd(tau,e*c0)=1, such that
  q0=(e*k-M*d*tau)/(d*tau), qj=(c0*k-m*f*tau)/(f*tau).
  Their least common denominator is L=f*d*tau and the centered-bank
  gcd is k. Set F=(M+1)H(q0)H(qj), s=v2(r0), z=v3(b0), and let Q
  be the nonzero primitive difference of 2^N L(m+qj) and 3^S L(M+q0).
  Then F=r0*k*tau*Psi(alpha)>=r0*k*tau, where alpha=e*k/(d*tau)
  and Psi(alpha)=(M+1)max(1,|alpha-M|)max(1,|(b0/r0)alpha-m|)/alpha.
  The minimum Z of Psi over alpha>0 occurs at a positive member of
  {M-1,M+1,(m-1)r0/b0,(m+1)r0/b0}.
  For W=F*out(Q), W<2^N implies s<N, and z>=S implies
  W>=(M+1)3^S/(m+1). If W<2^(N-1) and z<S, writing
  r=r0/2^s,b=b0/3^z, b/r is a proper convergent of
  3^(S-z)/2^(N-s), Q=2^(N-s)b-3^(S-z)r is prime to six, and
  W/2^N=k*tau*Psi(alpha)/Lambda, Lambda=2^(N-s)/(r|Q|).
  Consequently all W<T, for an integer T<=2^(N-1) satisfying
  T(m+1)<=(M+1)3^S, are covered by the finite canonical convergent
  grid and k*tau<=floor((T-1)/(r0|Q|Z)). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3823_complete_rational_center_grid

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3823_complete_rational_center_grid/_proof|_proof]]: Every cheap positive rational-center pair lies in an explicit finite convergent and divisor grid with all prices retained.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|The complete-center sketch]] explains the role of this
result and retains the unproved cofinal arithmetic selection.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/_index|The portable evidence]] replays the original
finite integer histories and checks the stated exact formulas and controls.
Finite checks do not prove an infinite-history supplier.

## Roadmap

The stated result is closed at author standing. Its role in a proof of
L527 still requires the explicitly open supplier in the linked sketch.
