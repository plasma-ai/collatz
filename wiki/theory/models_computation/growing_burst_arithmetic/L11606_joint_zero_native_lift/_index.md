---
name: theory/models_computation/growing_burst_arithmetic/L11606_joint_zero_native_lift
title: "A native extension preserving both functionals"
desc: "A native extension preserving both functionals."
tags: []
sources: []
id: L11606
statement: "For one positive ordinary 3x+1 path define g_j=3^(j-S_j), Y_j=g_j n_j and d_j=(n_j mod 2)g_j, where S_j counts the odd steps before j. Fix b>=1 and L>=1 and put T_(t,i)=d_(b+t-i) for 0<=t<L, 0<=i<b, K=ker_Z T, Gamma(a)=sum a_i g_(b-i), s(a)=sum a_i Y_(b-i), B(a)=sum |a_i|Y_(b-i), and R(a)=sum a_i d_(b+L-i). Put K'=K intersect ker R and J=K intersect ker Gamma intersect ker s. If (Gamma,s) has rank two on K' and R is nonzero on K, then R is nonzero on J. For any useful a in K, choose v in J with R(v)!=0 and ell=|R(v)|/gcd(R(v),R(a)). The integral row a'=ell a-(ell R(a)/R(v))v belongs to K', preserves both functionals multiplied by ell, and has 2^(L+1)|s(a'). If Q_R=min{B(v):v in J tensor Q,R(v)=1}, an optimal rational companion can be cleared to an integer companion and yields P_(L+1)(a')/P_L(a)<=(1+alpha)/2, where P_L=B/(2^L|Gamma|) and alpha=|R(a)|Q_R/B(a). If R vanishes on K the old row extends freely; otherwise failure of this companion alternative forces joint rank at most one on K'. Primitive reduction preserves the price and pair ray. No accumulated bound on alpha is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# A native extension preserving both functionals

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11606_joint_zero_native_lift/_proof|_proof]]: Complete author argument at the stated scope.

***

For one positive ordinary 3x+1 path define g_j=3^(j-S_j), Y_j=g_j n_j and d_j=(n_j mod 2)g_j, where S_j counts the odd steps before j. Fix b>=1 and L>=1 and put T_(t,i)=d_(b+t-i) for 0<=t<L, 0<=i<b, K=ker_Z T, Gamma(a)=sum a_i g_(b-i), s(a)=sum a_i Y_(b-i), B(a)=sum |a_i|Y_(b-i), and R(a)=sum a_i d_(b+L-i). Put K'=K intersect ker R and J=K intersect ker Gamma intersect ker s. If (Gamma,s) has rank two on K' and R is nonzero on K, then R is nonzero on J. For any useful a in K, choose v in J with R(v)!=0 and ell=|R(v)|/gcd(R(v),R(a)). The integral row a'=ell a-(ell R(a)/R(v))v belongs to K', preserves both functionals multiplied by ell, and has 2^(L+1)|s(a'). If Q_R=min{B(v):v in J tensor Q,R(v)=1}, an optimal rational companion can be cleared to an integer companion and yields P_(L+1)(a')/P_L(a)<=(1+alpha)/2, where P_L=B/(2^L|Gamma|) and alpha=|R(a)|Q_R/B(a). If R vanishes on K the old row extends freely; otherwise failure of this companion alternative forces joint rank at most one on K'. Primitive reduction preserves the price and pair ray. No accumulated bound on alpha is asserted.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11606_joint_zero_native_lift/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated joint-functional native lift and rank-two dichotomy are closed at author standing (tier 0; no independent review or Lean formalization). Establishing an accumulated bound on $\alpha$ and a cofinal bounded-price estimate in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remains open.
