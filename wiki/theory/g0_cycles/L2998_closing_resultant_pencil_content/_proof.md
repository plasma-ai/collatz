---
name: theory/g0_cycles/L2998_closing_resultant_pencil_content/_proof
desc: "Closing-preserving resultant pencils isolate closing primes, with an explicit ramified content bound."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# theory/g0_cycles/L2998_closing_resultant_pencil_content/_proof

***

Use the full orders defined in [[research/g0_cycles/cyclic_lag_minors/closing_norms/matched_norms|the paired closing construction]]; gcd(A,K)=1 is not assumed here. For
P(T)=T^n-b, deg R<n, closing integer v, d=P(v) nonzero and s=R(v), put

    F(lambda)=Res_T(P(T),R(T)+lambda(T-v)).                  (P1)

Its degree is n, its leading coefficient is (-1)^n d, and, with
Q(T)=(R(T)-s)/(T-v), its next coefficient is

    [lambda^(n-1)]F=(-1)^n n(d Q(0)-s v^(n-1)).             (P2)

Proof: expand the product over the roots of P. The sum of Q at those
roots is nQ(0), while sum 1/(root-v)=-P'(v)/P(v). These are polynomial
identities. No maximal-order or discriminant index is removed.

Let C(P,R,v) be the positive coefficient gcd of F and h=gcd(d,s).
The resultant Bezout identity evaluated at v gives h|C; the leading
coefficient gives C|d. At a prime p|d, the polynomial F vanishes
identically over F_p[lambda] iff P and R+lambda(T-v) share a factor over
F_p(lambda). Since P is constant in lambda, such a factor divides both
R and T-v. Consequently

    rad C(P,R,v)=rad gcd(d,s).                              (P3)

This includes inseparable reductions, but says nothing by itself about
equal prime-power valuations. Apply (P1) to (P2,cR2,mu) and
(Pmu,cRmu,2). For D=2^A-mu^K, g=gcd(A,K), h=gcd(D,cS), and the gcd C
of the two coefficient contents, (P2) gives

    h | C | gcd(D,g*cS).                                   (P4)

In particular C=h when gcd(D,g)=1. If e=v_p(D) and
s_p=min(e,v_p(cS)), then 0<=v_p(C)-s_p<=min(e-s_p,v_p(g)).

The p=73 collision now has joint content one. The aggregate false
positive (1,1,1,6,1,2) has content 37, not D=3367. The matched-height
failure (1,1,1,1,4,4) has content 7. The zero-norm word has nonzero
pencil and content 7. These are exact coefficient calculations.

The qualification is sharp: w=(3,3,3,3,3), A=15,K=5 has

    D=32525, S=6505, h=6505, C=D, C/h=5.

Both norm-polynomial contents equal D. Its matched factors are
D_1=5,D_5=6505, and both divide S. This is five repetitions of the
rational fixed point 1/5, so it is not primitive and does not refute the
primitive target. It demonstrates both ramification and overlapping
factor costs. Five local transfers of this word have content one,
although their leading-coefficient tests can retain a factor five.

Dividing (P2) by n is an integer operation, but D|the divided quantity
does not follow from the norm-only argument when n shares primes with D.
Actual source integrality repairs that implication: if Theta=R/(T-v)
belongs to the power-basis order, its trace is n times its integer
constant coefficient. However, directly from (P2) and native v,

    gcd(D,[lambda^(n-1)]F/n)=gcd(D,cS).                     (P5)

The repaired test is closure again, not a new height estimate.

For any degree-n integer polynomial, if V is the gcd of its values at
0,...,n, finite differences in the binomial basis prove

    content(F) | V | n! content(F).                         (P6)

Indeed V divides every difference and n! clears every binomial-basis
denominator. The factorial cannot be dropped from this argument. The
tests check both divisibilities. A coefficient containing j numerator
factors scales by q^j; a whole cleared evaluated norm has degree n and
scales by q^n. These operations must not be conflated.

All 31 ordinary native/cleared controls satisfy the source-normalized
tests with their actual forcing and multiplier. Thus closing-place
ambiguity is repaired, while the missing quantitative height estimate
is exposed rather than supplied by polynomial content.

## Verification scope

This is a complete author-recorded argument at the stated hypotheses. [[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]]. No independent review or target solution is asserted.
