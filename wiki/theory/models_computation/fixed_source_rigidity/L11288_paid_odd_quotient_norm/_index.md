---
name: theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm
title: "L11288: exact primitive original-source odd-coset norm"
desc: "Rational contact coordinates parameterize every odd original slope and odd value quotient, with all clearing and affine content paid and an exact finite norm minimization."
tags: []
sources: []
id: L11288
statement: "In L11287 at an order d with D_d odd, let R1,R2 be a saturated integer contact basis with (alpha_i,k_i) images and Delta=alpha1*k2-alpha2*k1=p*c*kappa odd. Let y0=(a*N+b)/h with integers a>0 odd, h>0, N>0, b>=0 and C_s>=0. Put Q0=(k2*R1-k1*R2)/Delta, Q1=(-alpha2*R1+alpha1*R2)/Delta, V0=Q0/(a*p^s), V1=Q1/odd(h), and K=(s+2d)*v2(q)+v2(h). The rational pair V(u,v)=u*V0+v*V1 has original affine image (u,2^K*v-N*u), and these parameterize all rational contact pairs with integral original slope and value quotient. Coefficient denominators divide |p*c*kappa|*lcm(a*p^s,odd(h)). With B_s(A,P)=p^d*(p*y_s*H_(q/p)(A)+c*H_(q/p)(P)), F(u,v)=h*q^s*B_s(V(u,v)) is a norm. Its minimum mu on odd integer u,v exists, has gcd(u,v)=1, and is the exact coefficientwise cost of its primitive original affine form after clearing the least coefficient denominator D and dividing the whole affine gcd D. D is odd, the integer coefficient lift is primitive, its value has exact valuation K, and mu>=2^K. This minimum is computable by the finite Gram-bound and piecewise-linear breakpoint algorithm in the proof; no LLL optimality assumption is used."
status: proved
tier: 0
depends_on: ["L11287"]
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:24:30Z
---

# L11288: exact primitive original-source odd-coset norm

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_proof|_proof]]: Rational contact coordinates parameterize every odd original slope and odd value quotient, with all clearing and affine content paid and an exact finite norm minimization.

***

**Standing.** Author-recorded tier 0. The argument is not independently verified.

## How to verify

Read the self-contained [_proof.md](_proof.md), including its scope and content calculations.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

The parametrization, complete primitive price and exact finite optimization are proved at author scope. [[theory/models_computation/fixed_source_rigidity/L11291_native_odd_quotient_height/_index|An eventual native source-dependent upper bound for this norm remains open]]. The statement optimizes only degree <=d, precision 2d, odd primitive slope and exact conductor K, not every possible contact degree or conductor.
