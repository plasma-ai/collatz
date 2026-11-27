---
name: theory/models_computation/fixed_source_rigidity/L11322_coefficient_conductor_quotient
title: "L11322: Coefficient conductor and the continuous quotient"
desc: "At a fixed exact contact space, fully refunded coefficient valuation approaches a continuous radial price without extending native contact."
tags: []
sources: []
id: "L11322"
statement: "Let p>q=2^r, r>=1, be coprime, let R>=0,k>=1 be integers, and let positive integer states through R+k satisfy q y_(j+1)=p y_j+(p-q)e_j with e_j in {0,1}. Suppose y0=(a n+b)/h with a,h,n positive integers and b integral. Let U be a rational subspace of {lambda:sum_(j=0)^R lambda_j e_(j+i)=0 for 0<=i<k}. Put Phi=sum_j lambda_j y_j, W=sum_j |lambda_j|y_j, w=odd(h)W/q^k and F(lambda)=(a sum_j lambda_j p^j q^(R-j),odd(h)Phi/q^k), and assume F has rank two on U. Set Q(u,v)=min{w(lambda):lambda in U_R,F(lambda)=(u,v)}, r_U=min_x Q(x,1), C_U=Q(1,0), and K0=(R+k)r+v2(h). For every t>=0 there is a coefficient-primitive integral row in U whose fully primitive original value is 2^(K0+t) and whose complete state price divided by that value lies in [r_U,r_U+C_U 2^(-t)]. The infimum over these dyadic-image lifts is r_U>=1. This changes coefficients, not R,k or the original source."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11322: Coefficient conductor and the continuous quotient

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11322_coefficient_conductor_quotient/_proof|_proof]]: At a fixed exact contact space, fully refunded coefficient valuation approaches a continuous radial price without extending native contact.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

Let p>q=2^r, r>=1, be coprime, let R>=0,k>=1 be integers, and let positive integer states through R+k satisfy q y_(j+1)=p y_j+(p-q)e_j with e_j in {0,1}. Suppose y0=(a n+b)/h with a,h,n positive integers and b integral. Let U be a rational subspace of {lambda:sum_(j=0)^R lambda_j e_(j+i)=0 for 0<=i<k}. Put Phi=sum_j lambda_j y_j, W=sum_j |lambda_j|y_j, w=odd(h)W/q^k and F(lambda)=(a sum_j lambda_j p^j q^(R-j),odd(h)Phi/q^k), and assume F has rank two on U. Set Q(u,v)=min{w(lambda):lambda in U_R,F(lambda)=(u,v)}, r_U=min_x Q(x,1), C_U=Q(1,0), and K0=(R+k)r+v2(h). For every t>=0 there is a coefficient-primitive integral row in U whose fully primitive original value is 2^(K0+t) and whose complete state price divided by that value lies in [r_U,r_U+C_U 2^(-t)]. The infimum over these dyadic-image lifts is r_U>=1. This changes coefficients, not R,k or the original source.

Read [_proof.md](_proof.md) for the complete argument.



## Roadmap

The stated result is complete at author scope. The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/_index|joint-refinement sketch]] keeps the uniform useful-height supplier and its native transfers open.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/_index|exact evidence]] retains the finite tests and their scope. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/main.py
