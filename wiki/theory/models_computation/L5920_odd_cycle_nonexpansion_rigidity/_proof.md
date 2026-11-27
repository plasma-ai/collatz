---
name: theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_proof
title: "Proof of odd-cycle nonexpansion rigidity"
desc: "Finite cyclic isometry, exact shift telescoping, and the positive-unit product inequality prove the four-way equivalence."
tags: []
sources: []
created: 2026-10-27T08:36:32Z
updated: 2026-10-27T08:36:32Z
---

# Proof of odd-cycle nonexpansion rigidity

The statement is on [[theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_index|L5920's claim card]].
Write v for the 3-adic valuation, and regard the successor U as a cyclic
permutation of the distinct labels. All indices below are cyclic.

## Polynomial interpolation implies nonexpansion

For F in Z_3[X], the polynomial F(X)-F(Y) is divisible by X-Y in
Z_3[X,Y]. Therefore v(F(x)-F(y))>=v(x-y) for x,y in Z_3.
An interpolant of U gives the required nonexpansion on C.

For completeness, integral interpolation at distinct nodes in Z_3 can
be tested at every degree. The unique interpolating polynomial P over
Q_3 of degree less than r has Z_3 coefficients if and only if all its
Newton coefficients in any chosen node order lie in Z_3. The Newton
basis is monic over Z_3, so its change from the monomial basis is an
integral unit triangular matrix with integral inverse. A higher-degree
integral interpolant cannot repair a failure: division by the monic
product of X-x_i leaves an integral remainder, which must equal P.

## Closure and repeated exponents

The following argument works more generally for distinct x_i in Z_3
satisfying

    2^(a_i) x_(i+1) = m x_i + c,

where m is nonzero with v(m)>0, c is fixed, and a_i are positive integers.
Fix a shift 1<=s<r and put

    delta_i = x_(i+s)-x_i,     t_i = v(delta_i).

All differences are nonzero. Nonexpansion gives t_(i+1)>=t_i at each
phase. Going once around the finite cycle forces equality at every
phase. If a_i=a_(i+s), subtraction of the two literal branch equations
gives

    delta_(i+1) = (m/2^(a_i)) delta_i.

Its valuation is t_i+v(m)>t_i, a contradiction. Any repeated pair of
exponents occurs at one of these shifts, so nonexpansion forces all
exponents to be distinct. This part uses exact closure and v(m)>0;
it uses neither positivity nor ordinary integrality.

Without the nonexpansion assumption, let E_s be the number of phases
where a_i=a_(i+s). Telescoping all nonzero differences gives exactly

    product_(a_i!=a_(i+s)) delta_(i+1)/delta_i
      = product_(a_i=a_(i+s)) 2^(a_i)/m.

Consequently

    sum_(a_i!=a_(i+s)) (t_i-t_(i+1)) = v(m) E_s.

For m=3, any repeated exponent forces a strictly expanding switch.
This is a signed sum: individual switches may instead contract, and
cancellation at a switch does not invalidate the identity.

## Distinct exponents and the real product bound

Return to the literal positive-unit equations with m=3, c=1. Multiply
them and cancel the positive labels. With A=sum_i a_i,

    3^r < 2^A = product_i (3+1/x_i) <= 4^r.

The upper bound uses x_i>=1. Equality holds only if every x_i=1.
If the positive integer exponents are distinct, then
A>=r(r+1)/2, whereas the upper bound gives A<=2r. Hence r<=3.

For r=3, the lower bound A>=6 equals 2r, forcing every label to be
one, contrary to distinctness. For r=2, the strict inequality 2^A>9
forces A>=4=2r, with the same contradiction. For r=1, the equation
x_0(2^(a_0)-3)=1 and x_0>=1 imply a_0=2 and x_0=1.
Thus distinct exponents imply C=(1). Conversely that singleton has
distinct exponents, is nonexpanding vacuously, and is interpolated by
F(X)=1. This proves the equivalence.

## Changes that preserve the obstruction

An injective affine relabeling h(x)=u*x+b, u!=0, adds v(u) to every
pair-difference valuation. It preserves every change in that valuation,
including for nonunit u whenever the new nodes lie in Z_3.

If gcd(k,r)=1 and U^k is nonexpanding, choose t>=1 with kt=1 modulo r.
Then (U^k)^t=U on C, so U is nonexpanding. The same statement for
polynomial interpolation follows by polynomial composition. A noncoprime
iterate has period r/gcd(r,k), which need not retain the original period.

## Controls and exact logical scope

The 3x-1 two-cycle (5,7), with exponents (1,2), is interpolated by
12-X. The real product bound for offset -1 is product_i(3-1/x_i),
so the positive-unit consumer does not apply. The 3x-1 seven-cycle
has repeated exponents and does have a 3-adic expansion.

The two positive 5x+1 three-cycles have integral 3-adic interpolants
despite repeated exponents. They have v_3(5)=0 and do not satisfy the
contraction premise. Their existence is consistent with the local period
bound and must not be rejected by the multiplier-3 consumer.

The literal 3x+1 rational cycle (5/7,11/7) has interpolant 16/7-X
and distinct exponents (1,3), but a label below one. The cycle
(19,31,49)/5 has all labels above one and repeated exponents (1,1,3);
its pair 31/5,49/5 has input valuation 2 and successor valuation 1.
Neither is an original integer cycle. These examples locate the
hypotheses rather than refuting the integer-only interpolation assertion.
