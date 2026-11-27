---
name: theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor
title: "L11287: cofinal useful contact forms with full conductor"
desc: "A saturated rank-two contact lattice has an odd quotient determinant, supplying nonzero primitive source values with growing exact valuation."
tags: []
sources: []
id: L11287
statement: "Let q=2^t for an integer t>=1, p>q odd and coprime to q, and c=p-q. On a finite integral binary path at shift s, put m=2d with d>=1, E_m=sum_(j<m)e_(s+j)*X^j and D_d=det(e_(s+i+j+1))_(0<=i,j<d). If D_d!=0, the saturated integer lattice of pairs (A,P) of degrees <=d with A*E_m-P=0 mod X^(2d) has rank two; every integer basis satisfies A1*P2-A2*P1=kappa*X^(2d), |kappa|=|D_d|/g_T, where g_T is the gcd of the maximal minors of the convolution rows k=d+1,...,2d-1 (g_T=1 at d=1). Its image (alpha,k) with alpha=p^(d+1)*A(q/p), eta=c*p^d*P(q/p), k=(alpha*y_s+eta)/q^(2d) is integral of determinant p*c*kappa. If D_d is odd, exactly one of the three nonzero binary combinations of any basis has alpha,k odd. It is coefficient-primitive and has nonzero value of exact valuation 2d*v2(q), unchanged after dividing its complete affine gcd. Under y0=(a*N+b)/h with a odd and positive h, the full pullback has odd slope and odd gcd and exact primitive valuation K=(s+2d)*v2(q)+v2(h). If the same source has an infinite positive ordinary binary path, such odd orders are unbounded at every fixed s. For aN,b,C_s=q^s*y_s-p^s*y0 nonnegative, its complete coefficientwise original price is h*q^s*p^d*(p*y_s*H_(q/p)(A)+c*H_(q/p)(P))/g. No upper height or uniform spacing is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11287: cofinal useful contact forms with full conductor

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_proof|_proof]]: A saturated rank-two contact lattice has an odd quotient determinant, supplying nonzero primitive source values with growing exact valuation.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

Cofinal useful forms and their complete primitive conductor are proved at author scope. [[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|The rational odd-coset construction supplies the exact fully paid quotient norm]] but no eventual bound below its divisibility floor. Original-source uniformity and native admissible generation remain separate obligations.
