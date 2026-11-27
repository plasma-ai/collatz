---
name: theory/g2_divergence/L4840_integrated_residue_nonpositivity/_refutation
title: "Refutation of L4840"
desc: "Author refutation of L4840: A four-state forcing-failing graph polynomial has strictly positive integrated logarithmic and resolvent mixed cells, certified with a deterministic quadrature error."
tags: []
sources: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:19:21Z
---

# Refutation of L4840

All four input states are even. Their T-applied spatial exponents are 101,104,103,106. Up to a common time monomial,

    Q=u^101(1+s u^3)(1+s^2 u^2).

Put z=s u^3,w=s^2 u^2. Their exponent matrix has determinant -4. Haar integration in (s,u) therefore gives joint Haar integration in (z,w): every nonconstant character has zero integral, which proves the assertion for trigonometric polynomials and then continuous functions by uniform approximation. This finite covering uses the same original two phases, not a probabilistic assumption about the tape.

Let A(theta)=2+2cos theta. Then Y=A(z)A(w). Spatial half-turn averaging gives 2A(w), cube-root averaging gives 2A(z), and six-root averaging gives the constant four. At lambda=1, integrate one phase in each of the four terms to obtain

    I_00=integral log((1+2A+sqrt(1+4A))/2)+log 5-2log 4,
    J_00=integral (1-1/sqrt(1+4A))+4/5-4/3.

The integrals here are normalized over one circle. For completeness,

    integral log(a+b cos theta)=log((a+sqrt(a^2-b^2))/2), a>|b|,

follows by writing the integrand argument as k|1+rho exp(i theta)|^2 with |rho|<1 and integrating the convergent logarithmic series. The reciprocal formula follows by differentiating in a on a compact positive range, or by the corresponding absolutely convergent geometric series. Thus no unexamined external integral formula is needed.

Both remaining integrands have angular Lipschitz constant at most four. For the first, differentiate its representation as the average of log(1+A(theta)A(phi)); since |A'|<=2 and integral A(phi)=2, the bound is four. The second derivative has magnitude 2|A'|/(1+4A)^(3/2)<=4. A normalized midpoint sum on m equal cells therefore has error at most 4*pi/(2m)=2*pi/m, by integrating distance from each midpoint.

The retained evidence uses m=4096 and 100-bit Arb interval arithmetic for all function evaluations and the error radius. The resulting enclosing intervals lie within

    0.03273<I_00<0.03581,
    0.02813<J_00<0.03121.

The program explicitly verifies the stricter rational comparisons I_00>3/100 and J_00>1/50 including the analytic integration error. It does not treat a numerical quadrature value as exact.

The tape has depth zero and satisfies the elementary ternary height inequality, and its coefficient-packet identities hold because T is applied to every input exponent. Its fixed-source successor equation fails at the first step, 202 to 208. Consequently neither shallow support nor the packet identities alone can supply universal integrated nonpositivity. An original-source signed amortization must exploit that missing equation.
