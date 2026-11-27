---
name: theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget
title: "L11592: The full source budget of a rational continuation"
desc: "L11592: The full source budget of a rational continuation."
tags: []
sources: []
id: "L11592"
statement: "Let p>q>=2 be coprime integers, let c be a positive integer, let 0<=e_j<=B be integer digits, and let positive integer states y_j satisfy q*y_(j+1)=p*y_j+c*e_j through J steps. Set beta=q/p, K=cB/(p-q), E_J=sum_(j<J)e_j X^j. If integer polynomials A,P of degrees at most d satisfy A*E_J-P=0 modulo X^M, J>=M>=1, then Z=p^d*(p*y_0*A(beta)+c*P(beta)) is an integer divisible by q^M. If A(beta)>0 and P(beta)>=0 then Z>0. If the digits after a prefix of length u are periodic with period h through J>=u+h, then D=(p^h-q^h)*y_u+c*sum_(j<h)e_(u+j)*p^(h-1-j)*q^j is positive, q^(J-u) divides D, and q^J<=p^u*(p^h-q^h)*(y_0+K). For c=p-q and digits through J=N+L+1 from X^L*(1-X+2X^2-X^3)/(1-X+X^2-X^3), L=floor(3N/4), q^L divides y_0 and q^J divides p^(L+1)*(p^2+q^2)*y_0+q^L*(p^3-p^2*q+2*p*q^2-q^3)."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# L11592: The full source budget of a rational continuation

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_proof|_proof]]: Complete author argument for the full source budget of a rational continuation.

***

Let p>q>=2 be coprime integers, let c be a positive integer, let 0<=e_j<=B be integer digits, and let positive integer states y_j satisfy q*y_(j+1)=p*y_j+c*e_j through J steps. Set beta=q/p, K=cB/(p-q), E_J=sum_(j<J)e_j X^j. If integer polynomials A,P of degrees at most d satisfy A*E_J-P=0 modulo X^M, J>=M>=1, then Z=p^d*(p*y_0*A(beta)+c*P(beta)) is an integer divisible by q^M. If A(beta)>0 and P(beta)>=0 then Z>0. If the digits after a prefix of length u are periodic with period h through J>=u+h, then D=(p^h-q^h)*y_u+c*sum_(j<h)e_(u+j)*p^(h-1-j)*q^j is positive, q^(J-u) divides D, and q^J<=p^u*(p^h-q^h)*(y_0+K). For c=p-q and digits through J=N+L+1 from X^L*(1-X+2X^2-X^3)/(1-X+X^2-X^3), L=floor(3N/4), q^L divides y_0 and q^J divides p^(L+1)*(p^2+q^2)*y_0+q^L*(p^3-p^2*q+2*p*q^2-q^3).

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
