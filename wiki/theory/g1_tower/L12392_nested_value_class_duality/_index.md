---
name: theory/g1_tower/L12392_nested_value_class_duality
desc: Full value classes nest across grades and have an exact odd-dual extension phase.
tags: []
sources: []
id: L12392
statement: |
  Fix an integral source F, order N, grade cap G<=N, positive integer
  C and positive integer weight wc. Embed K(n,N), n<=G, as
  Phi(U)=(wc coeff_G(U),a,b), (a,b)=3^G(Q(2/3),R(2/3)).
  For fixed t>=0 with nonempty A_n={Phi(U):aC+b=2^t mod2^(t+1)},
  let Gamma_n={Phi(U):aC+b=0 mod2^(t+1)} and A_n=tau_n+Gamma_n.
  Then A_n is contained in A_(n+1), and its complete Euclidean
  minimum lambda_n is nonincreasing. The odd dual
  O_n={w in Gamma_n^* within span Gamma_n:<w,tau_n> in Z+1/2}
  has minimum mu_n nondecreasing, and lambda_n mu_n>=1/2.
  The old difference lattice is primitive in the new one. In an extended
  basis with Gram blocks A,B,B',D, put S=D-B'A^(-1)B and express
  tau_old in old-basis coordinates alpha. Exactly, mu_new^2 is the minimum
  of m'A^(-1)m+(j-B'A^(-1)m)'S^(-1)(j-B'A^(-1)m) over integral m,j
  with <m,alpha> in Z+1/2. With no added directions, the second term
  is absent. These statements use the same N,G,wc and absolute t.
  At a fixed grade, successive full binary layers have
  lambda_(h+1)<=2lambda_h. No quantitative H1 growth rate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12392_nested_value_class_duality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12392_nested_value_class_duality/_proof|_proof]]: Full value classes nest across grades and have an exact odd-dual extension phase.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated algebraic scope. It does not prove L527 or an all-H1 price estimate.



**How to verify.** Read the proof and run [[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the complete evidence entry point]], which rebuilds full integral contacts and the stated exact finite tests.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/gap_class_pricing|The gap and full-class argument]] uses this result while keeping cofinal acquisition and the quantitative H1 estimate open.

## Roadmap

The statement is established at author scope. The source-conditioned estimate needed by L527 remains separate and open.
