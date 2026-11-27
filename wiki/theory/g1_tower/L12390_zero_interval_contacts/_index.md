---
name: theory/g1_tower/L12390_zero_interval_contacts
desc: Complete zero-interval walls give equality-depth rigidity and dependent two-anchor values.
tags: []
sources: []
id: L12390
statement: |
  Let F=A+z^e B be an integral formal series, deg A=k-1,
  B(0)!=0, e=k+d, k,d>=1. Put K(n,N)={(Q,R) in Z[z]^2:
  deg Q<=n,deg R<n,QF-R=0 mod z^N}. For 1<=n<=e<N,
  contact is equivalent to [QA]_m=0 for n<=m<e, R=[QA]_<n,
  S=(QA-R)/z^e of degree at most n-d-1, and QB+S=0 mod z^(N-e).
  For 1<=n<=d and N>=n+k, K(n,N) consists exactly of (Q,QA)
  with deg Q<=n-k, additionally z^(N-e)|Q if N>e.
  For a positive ternary shortcut source, w=2/3, C=x0+1,
  c_j=2^E'_j(2^r_j-1), write x'_k+1=2^d m_k, m_k odd.
  Then sigma=3^(n-d)S(w) is in 3Z and
  3^k(aC+b)=2^e(2^E'_k m_k a-sigma), (a,b)=3^n(Q(w),R(w)).
  For k>=d and N>e there is no nonzero contact of grade n<=d.
  For two such intervals with e1<e2 and n<=e1, let
  A2-A1=z^e1 T and Lambda_i=2^E'_(k_i) m_i a-sigma_i.
  Then S1+QT=z^(e2-e1)S2 and
  3^(k2-k1)Lambda1=2^(e2-e1)Lambda2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12390_zero_interval_contacts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12390_zero_interval_contacts/_proof|_proof]]: Complete zero-interval walls give equality-depth rigidity and dependent two-anchor values.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated algebraic scope. It does not prove L527 or an all-H1 price estimate.



**How to verify.** Read the proof and run [[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the complete evidence entry point]], which rebuilds full integral contacts and the stated exact finite tests.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/gap_class_pricing|The gap and full-class argument]] uses this result while keeping cofinal acquisition and the quantitative H1 estimate open.

## Roadmap

The statement is established at author scope. The source-conditioned estimate needed by L527 remains separate and open.
