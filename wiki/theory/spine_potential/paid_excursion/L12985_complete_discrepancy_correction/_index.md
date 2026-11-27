---
name: theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction
title: "L12985: Complete discrepancy correction and the missing direction"
desc: "Complete discrepancy correction and the missing direction."
tags: []
sources: []
id: L12985
statement: |
  Let Gamma_0,...,Gamma_(h+K+1) be real, h,K>=1, h_i=Gamma_(i+1)-Gamma_i,
  r_i=(h_(i+j))_(j=0,...,K), V=intersection_(i<h)ker r_i,
  S(a)=sum_j a_j Gamma_j and N(a)=sum_j(j+1)^2 a_j^2. Suppose the old
  and next source-one banks are feasible, with minimizers u and u_next.
  Put W=V intersect ker S, ell(a)=sum_j a_j, D=W intersect ker ell,
  delta=r_h.u and L=N(u_next)-N(u). If delta=0 then L=0.
  Otherwise L=delta^2/||r_h restricted to W||_*^2, where the dual norm
  uses N. Moreover D=(z-1)V_(h+1,K-1), and (z^k-1)p lies in D for every 1<=k<=K and
  p in V_(h+k,K-k). If ell is nonzero on W, let q minimize N on W with ell(q)=1,
  tau=N(q), gamma=r_h.q, and g_D=||r_h restricted to D||_*^2.
  Then W is the N-orthogonal sum of D and span(q), and for delta!=0,
  L=delta^2/(g_D+gamma^2/tau). If gamma!=0, v=u-(delta/gamma)q is a
  next-bank source-one vector of norm N(u)+delta^2*tau/gamma^2.
  Let m be a real scalar, w_j=(j+1)^(-2), P be weighted orthogonal projection onto the
  complement of the carry rows, alpha=P1, f=P(Gamma-m), z=P r_h,
  zeta=<z,alpha>_w and t=<z,f>_w. Under the same gamma!=0 condition,
  v is w*(zeta*f-t*alpha) divided by its actual source. On a fixed native
  finite word the unnormalized vector is independent of the initial value
  and its source is affine in that value. When that affine source has
  nonzero slope and no positive admitted zero, the greatest normalized
  price over positive integer realizers of the word occurs at a positive
  residue-class representative nearest its rational source zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:24:50Z
---

# L12985: Complete discrepancy correction and the missing direction

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction/_proof|_proof]]: Author argument for the stated scope of L12985.

***

The [complete author proof](_proof.md) has tier 0 standing. No independent review or formal verification is claimed.

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact source-payment evidence]] reconstructs the named finite tests from their source formulas. It gives no independent tier or asymptotic conclusion.

## Roadmap

The stated finite result has a complete author argument.

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/discrepancy_payment|The discrepancy payment sketch]] states its exact role and the remaining whole-target bound.
