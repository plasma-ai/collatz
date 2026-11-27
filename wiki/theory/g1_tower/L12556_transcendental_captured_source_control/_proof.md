---
name: theory/g1_tower/L12556_transcendental_captured_source_control/_proof
title: A transcendental source with all cheap normal forms captured
desc: |
  A bounded digit construction has fixed dyadic value minus three and a positive real value; an integral algebraic-series argument proves transcendence and exact cheap capture.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A transcendental source with all cheap normal forms captured

***

Use rho=2/3, N=2m-2, d=m-1 and
Lambda_m={A=P0+P1 X+P2 X^2 in Z[z,X]: deg P0<=m-1,
deg P1,P2<=m-2, A(z,F)=O(z^N)}. The full weighted l1 norm is
sum_(j,a)|P_(j,a)|rho^a. Its Euclidean analogue uses the sum of squares.
F here is a nonliteral integer-coefficient series; all its coefficients
and full normal contact conditions are retained.

Put beta=log2(3)-1 and gamma=2-log2(3), so beta/2<gamma
because 27<32. For any integral normal A and F(rho)=-3 in Q_2,
I=3^d A(rho,-3) is an integer divisible by 2^N. Hence I!=0 implies
2^N<=|I|<=9*3^d||A||_w.

The statement “capture of all sufficiently cheap normal forms at every scale
forces F algebraic” is false without literal/H1 hypotheses. The following argument gives a complete counterexample at that general scope.

Start y0=-3. Choose c_k=1 if y_k is odd and c_k=2 otherwise, and set
y_(k+1)=3(y_k-c_k)/2. Every y_k is an integer. Induction gives

    -3=sum_(k<L)c_k rho^k+rho^L y_L.

The remainder tends to zero 2-adically, so F(rho)=-3 in Q_2. In the real
field F is analytic on the unit disc, and F(rho)>0. If F were rational,
its rational value at rho would equal both values: no real pole can occur
there because the real power series converges. Hence F is not rational.

For completeness, an elementary algebraic-to-rational lemma applies. Suppose
an integer-coefficient power series analytic on the unit disc is algebraic,
with P_d F^d+...+P_0=0 and nonzero integer polynomial P_d. Then G=P_d F
satisfies a monic polynomial equation whose coefficients are polynomials and
are bounded on that disc. The elementary monic-root bound makes G uniformly
bounded there. Its Taylor coefficients are integers. Integrating
|G(r exp(it))|^2 and letting r increase to one gives a finite sum of squares
of those integers. Only finitely many can be nonzero. Thus G is a polynomial
and F rational. Applying the lemma proves this control F **transcendental**.

Its bounded positive coefficients give a finite real mass, so [[theory/g1_tower/L12555_row_content_normal_shortness/_index|the complete homogeneous count]] applies. Choose any eta with beta/2<eta<gamma. There is
a nonzero normal form below 2^(eta*m) at every sufficiently large m, while
the ordinary integer consumer with C=3 makes **every** such form captured for sufficiently large m.
This is an infinite, exact capture statement for a transcendental series.

It is not a literal series of a positive shortcut orbit: c_k takes only 1 or
2 forever, whereas complete literal block weights carry all earlier even
counts. No tending-depth H1 assertion is made for this control, and no literal
H1 rigidity theorem is refuted. It shows precisely why nonrationality or
transcendence alone cannot supply a cofinal affordable escaping class.

This is an author-recorded counterexample only at the stated nonliteral scope.
