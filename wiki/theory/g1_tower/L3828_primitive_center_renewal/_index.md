---
name: theory/g1_tower/L3828_primitive_center_renewal
desc: "Exact transport and signed renewal retain both center heights and the complete primitive content."
tags: []
sources: []
id: L3828
statement: |
  For nonzero integer n let out(n)=|n|/(2^v2(n)3^v3(n)), and for
  reduced rational u/w, w>0, let H(u/w)=max(|u|,w). Let M,m,N,S
  be positive integers, and let rational centers q0,q have M+q0>0,
  m+q>0. Let (x,y) be the positive primitive ordered pair obtained
  from (2^N L(m+q),3^S L(M+q0)), where L clears both denominators.
  Assume Q=x-y is nonzero. Put W=(M+1)H(q0)H(q)out(Q) and
  mu=N-log2 W. Then, for g=2^min(v2(x),N)3^min(v3(y),S),
  the reduced denominator of (m+q)/(M+q0) is r0=2^N y/g and
  W>=r0 out(Q). Thus mu<=log2(g/y)-log2 out(Q), a bounded
  quantity for any fixed finite set of primitive cores (x,y).
  For a path 2^K_i m_(i+1)=3^D_i m_i+C_i of positive integers,
  with positive clocks, M=m_0, N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i,
  keep q0 fixed and transport q_(i+1)=(3^D_i q_i-C_i)/2^K_i.
  If q_i=u_i/w_i is reduced and m_p+q_p>0, the primitive core is
  preserved. Put e_i=min(K_i,max(0,v2(m_i+q_i))) and
  f_i=min(D_i,v3(w_i)). Then w_(i+1)=2^K_i w_i/(2^e_i 3^f_i),
  sum_(p<=i<j)e_i=min(max(0,v2(m_p+q_p)),N_j-N_p), and
  sum_(p<=i<j)f_i=v3(w_p)-v3(w_j). If Q_p is nonzero, then
  mu_j-mu_p=sum e_i+log2(3)sum f_i+log2 max(1,|q_p|)
  -log2 max(1,|q_j|)<=2log2 H(q_p)+log2(m_p+1).
  Finally let v1=(x1,y1),v2=(x2,y2) be independent positive primitive
  integer pairs with Qi=xi-yi nonzero. For coprime integers a,b set
  X=a*x1+b*x2>0, Y=a*y1+b*y2>0, X!=Y, Delta=x1*y2-x2*y1,
  d=gcd(X,Y), (x,y)=(X/d,Y/d). Then d divides |Delta| and
  Q=(a*Q1+b*Q2)/d. For every realization of this new core by centers,
  2^mu<=x/out(Q)=X/(smooth(d)*out(a*Q1+b*Q2))
  <=(|a|+|b|)max(x1,x2), where smooth(d)=d/out(d).
  Every positive primitive pair (x,y) has such a coprime signed
  representation with d dividing |Delta|. Thus unrestricted renewal
  from two independent cores reaches every rational direction;
  membership in this span alone imposes no word restriction.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:57:39Z
---

# theory/g1_tower/L3828_primitive_center_renewal

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3828_primitive_center_renewal/_proof|_proof]]: Reduced denominator, valuation telescope and adjugate identities prove the primitive renewal account.

***

The [proof](_proof.md) is author-recorded, tier 0. It is elementary and
uses no moving-target theorem. A fixed finite set of cores cannot supply
a positive fractional margin as N tends to infinity; fresh cores remain
outside that conclusion.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/_index|The renewal sketch]] gives the role of the bounds and the
still-open actual-word supplier. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|The portable evidence]]
checks transport edge cases and finite renewals on unchanged original
integer histories. No independent verification or proof of L527 is asserted.

## Roadmap

The stated algebraic result is closed at author standing. A cofinal
word-dependent upper price remains open, including macroscopic birth
bases and a possible accumulated-height telescope.
