---
name: theory/models_computation/L12345_native_signed_inverse_gap
title: "Exact contact forces a signed inverse gap"
desc: "A source-paid sign bound already constrains the continuous useful image, while exact odd-image selection and source-zero cost remain distinct."
tags: []
sources: []
id: L12345
statement: |
  Let x0=N>0 be one literal positive 3x+1 shortcut orbit, with
  parity e_j, odd count o_j, y_j=x_j/3^o_j, f_j=e_j/3^o_(j+1)
  and t_j=2^j y_j. Fix d>=2, M=2d, T=2^M and a unit parity
  Hankel order d. In the balanced contact space deg A,deg P<=d,
  AE-P=0 mod X^M for E=sum_(j<M) f_j X^j, use original images
  (u,v)=(A(2),(N A(2)+P(2))/T) and norm F_d(u,v)=N||A||_2+||P||_2,
  where ||A||_2=sum_j |A_j|2^j. Set nu=min_real_u F_d(u,1),
  mu=min_odd_integer_u,v F_d(u,v), theta=min_odd_integer_u F_d(u,1),
  and sigma=F_d(1,0). Then nu<=mu<=theta<=nu+sigma. If theta<3nu,
  mu=theta and every minimizer, oriented with v>0, has v=1.
  If t_M>t_d, then sigma>=2N t_M/(t_M-t_d).
  Put r_j=sum_(k=d+1)^(M-1) 2^(k-j) f_(k-j). If every r_j>0,
  then nu/T-1>=2N min_j(r_j)/(max_j(r_j)*t_M).
  If 4^d>(N+1)3^(d+1), every r_j>0 and no nonzero exact head
  is nonnegative. If in addition the orbit is divergent, no nonzero
  exact head has at most two nonzero coefficients. For any bound L> N
  on every t_j of that divergent source, eventually at every unit order
  nu/T-1>=N/(L(L-N))*(4/9)^d.
status: proved
tier: 0
depends_on: ["L12342"]
created: 2026-10-29T15:55:00Z
updated: 2026-12-09T09:10:34Z
---

# Exact contact forces a signed inverse gap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12345_native_signed_inverse_gap/_proof|_proof]]: Complete author derivation with original source, all denominator and content costs, and exact control boundaries.

***

The [complete author proof](_proof.md) states the full source,
denominator, endpoint and control scope. The
[[research/models_computation/native_source_modules/evidence/_index|shared exact evidence]]
reconstructs its finite tests; these supplement the written proof and
award no independent standing. The
[[research/models_computation/native_source_modules/dyadic_contact|research argument]]
identifies the remaining useful-price and native-occurrence obligations.

**Dependency roles.** [[theory/models_computation/L12342_native_full_conductor/_index|L12342 supplies the full rational image coordinates, norm and primitive refund]].

Author-recorded, tier 0. No uniform source supplier, pillar, whole
conjecture, independently confirmed keystone or independent examination is claimed.

## Roadmap

The stated source-paid continuous sign bound is closed at author standing (tier 0; no independent review or Lean formalization). Resolving exact odd-image selection, source-zero cost, and native-occurrence obligations in [[research/models_computation/native_source_modules/dyadic_contact|the dyadic-contact research argument]] remains open.
