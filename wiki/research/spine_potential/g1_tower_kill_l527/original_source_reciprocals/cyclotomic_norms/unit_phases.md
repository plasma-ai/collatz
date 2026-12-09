---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/unit_phases
desc: Exact quadratic unit-phase content and binary precision, with quantitative nonresonant decay and qualitative decay at resonance from S-unit finiteness.
tags: []
sources: []
created: 2026-10-30T05:18:08Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/unit_phases

This is a repair of the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/projected_periods|projected-period construction]], at author standing. It allows a phase
arbitrarily close to one at two while retaining modulus one at the complex
place. Every denominator and coefficient content is paid. The estimates
below give an explicit uniform bound away from a unique exponent per
complete even block. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|nondegenerate six-term S-unit argument]]
also proves qualitative uniform decay at resonance. Neither conclusion
settles L527.

Use eta^2+eta+3=0, eta'=-1-eta, and

    lambda=eta'/eta=(eta-2)/3,    |lambda|=1.

Its valuations at the two primes over three are plus and minus one,
so it is not a root of unity. Put

    t_m=3^m(lambda^m+lambda^(-m)),
    t_0=2, t_1=-5, t_(m+1)=-5t_m-9t_(m-1).             (6)

Thus t_m is an integer prime to three for m>=1, and |t_m|<2*3^m.

For one complete even block of the SAME original C, let a be the whole
earlier prefix, b its positive deposit, 3^h the joint least denominator,
A=3^h a and B=3^h b. For any positive integer m define

    H_m(X)=3^m[(3^h X+A)^2+B^2]+t_m B(3^h X+A),
    c_m=content(H_m)=3^kappa_m,    J_m=H_m/c_m.          (7)

Its three coefficients, in increasing degree, are

    3^m(A^2+B^2)+t_m AB,
    3^h(2*3^m A+t_m B),
    3^(m+2h).

The leading coefficient excludes every other content prime. Equation
(7) is 3^(m+2h)|X+a+b lambda^m|^2, so it is positive at every real X.
Nonvanishing is automatic, including at the unchanged C.

## Exact binary precision, including ties

If the block has length r, starts at the even state x, and ends at the
odd state x/2^r, put

    T=v2(b), d=v2(x/2^r+1), K=r+d>=2.

The complete-source identities give

    v2(C+a)=v2(b)=T,
    v2(C+a+b)=T+K,    v2(C+a-b)=T+1.                    (8)

Reduction modulo two gives lambda order three. More precisely,
lambda^3=(13+16eta)/27 has v2(lambda^3-1)=1 and
v2(lambda^3+1)=3. Factoring powers or applying the binomial expansion
therefore gives

    s_m=v2(lambda^m-1)
       =0                 if 3 does not divide m,
        1                 if m is three times an odd integer,
        3+v2(m)           if 6 divides m.               (9)

Writing C+a+b lambda^m=(C+a+b)+b(lambda^m-1) proves

    v2(J_m(C))=2[T+min(K,s_m)]       if K!=s_m.          (10)

The tied case does not have unlimited extra precision. If U=C+a and
w=v2(U+b lambda^m), inertness gives the same w for its conjugate. The
identity

    U(U+b lambda^m)-b lambda^m(U+b lambda^(-m))=U^2-b^2

and (8) imply T+w<=2T+K+1. Hence at a tie

    v2(J_m(C))<=2(T+K+1).                              (11)

In particular the half-order is at most T+4+log2 m for every m>=1.
The arbitrarily close binary phases cost denominators exponential in m,
not logarithmic in their precision.

## Where extra clearing content can occur

Suppose h>0 and A!=0, and write alpha=v3(A), beta=v3(B).
Then min(alpha,beta)=0. Set M=|alpha-beta|. Away from m=M,

    kappa_m<=min(m,M).                                 (12)

If alpha>0 and beta=0, the constant terms in (7) have orders m and
alpha; when these differ their minimum is exact. If alpha=0 and beta>0,
they have orders m and beta, with the same conclusion. If both are
units, the constant is a unit. Thus extra content beyond the clearing
3^m can occur only at the ONE positive exponent m=M. If h=0, the
leading coefficient already gives kappa_m<=m; if A=0, (7) also has
kappa_m<=m. These early exceptional cases do not create a late second
resonance.

The primitive leading coefficient, (10)-(12), imply for m!=M

    g(J_m)<=T-h log2 3+4+log2 m
                         -(log2 3)(m-M)_+/2
           <=T-h log2 3+4+log2(M+1).                   (13)

For m<=M the last comparison is immediate. For m=M+j with j>=1,
m<=j(M+1) and j<=3^(j/2), proving it for all positive m. This is
uniform over varying m; no finite exponent census is used in the proof.

## Uniform decay on a divergent ordinary source

On that ONE source the real prefix a tends to finite S, the deposit b
tends to zero, and the actual block states tend to infinity. Eventually
both a and b have positive ternary denominator order. Otherwise b would
be a positive integer tending to zero, or C+a would be a bounded positive
integer with binary valuation T tending to infinity. Neither is possible.

Put y=x+1, nu=v3(2^r-1), v=v3(y), q=min(v,nu). The exact local data are

    h=L-q, u=y/3^q, w=(2^r-1)/3^q,
    A=2^T u-C3^h, B=2^T w,
    alpha=v-q, beta=nu-q, M=|v-nu|.                    (14)

The positive denominator conditions imply v,nu<L, so subtracting
C3^h cannot change alpha. Also M<=log_3 y. For odd r, nu=0; for
even r, the factorization of 4^(r/2)-1 gives nu=1+v3(r/2).
Consequently 3^q<=3r, and r<log2 y. Finally

    T-h log2 3=log2(C+a)-log2 y+q log2 3.

Substitution in (13) gives the explicit uniform bound

    g(J_m)<=log2(C+S)-log2 y+log2(3 log2 y)
                                  +4+log2(1+log_3 y)
             -> minus infinity, for ALL m!=M.          (15)

Distinct positive ordinary states are used through real summability and
y tending to infinity. Equation (15) is not asserted for a collection
of changing finite realizers, a two-adic source, or a repeated cycle.
Thus increasing the binary closeness of this phase cannot repair the
supplier away from its single local content resonance. The S-unit
argument handles that remaining exponent with an ineffective bound.

## Complete local content at resonance

For the late data (14), let

    R_m=3^m(u^2+w^2)+t_m u w.

Then the ENTIRE content, including at resonance, is exactly

    kappa_m=min(h+min(m,beta), v3(R_m)).                 (16)

To prove this, put d=min(m,beta). When alpha>0, beta=0 and the
linear coefficient has order h, so the cap is h. When alpha=0,
the constant and the linear coefficient before its factor 3^h have
orders at least d. If the constant has order above d, the latter
coefficient has order exactly d. The only possible tie is m=beta:
constant cancellation reduces modulo three to
A+t_m(B/3^m)=0, whereas the linear coefficient reduces to
2A+t_m(B/3^m)=A!=0. The leading coefficient has order at least h+d.
Thus the full content is min(h+d, v3(H_m(0))).

Now H_m(C)=2^(2T)R_m. The difference H_m(C)-H_m(0) is divisible
by 3^(h+d), from the two nonconstant coefficients just considered.
Their truncated three-adic valuations agree, proving (16). No part
of the original a was dropped in computing the polynomial or its price.

The resonance is real. On x0=27, C=28, take the complete even block
with zero-based index three. Here h=10, alpha=2, beta=0, T=13, K=4.
At m=M=2 one obtains

    c_m=3^8,
    J_m(X)=4782969X^2+7380360X+2925200,
    v2(J_m(28))=26.                                   (17)

Its gain is approximately 1.0765 bits. This refutes extending (12)
across resonance. It is a finite ordinary source and is not an H1
counterexample or a cofinal price bound.

For late a>=b all coefficients of H_m are positive. Equations (7),
(10)-(11) and (16) give the full price without a hidden norm estimate:

    g(J_m)=T-h log2 3+v2(R_m)/2
      +(kappa_m-m)log2 3/2
      -log2((1+a)^2+b^2+(t_m/3^m)b(1+a))/2.             (18)

Let Z be the part coprime to six of
Norm((x+1)eta^m+(2^r-1)eta'^m). The six-term argument proves that Z
tends to infinity as the actual block state tends to infinity, uniformly
in r,m whenever the following odd state is at least three. The entire
primitive norm obeys g(J_m)<=log2 C-log2 Z/2. This covers m=M as well
as every nonresonant exponent. It is a counter-bound for this family
on every divergent ordinary source, not a refutation of L527 or of a
universally H1-restricted supplier assertion.

The first tests retain all powers 1<=m<=64 over the declared actual
finite sources, including 471 resonant cases and 229 cases whose
content exceeds 3^m. Every excess occurs at the stated resonance.
The exact finite domain and source reconstruction are in the shared
evidence, together with the complete projected-period witnesses.
They test (16) and (18), not a universal claim inferred from a sample.

The remaining constructions include
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/simultaneous_digits|growing windows with simultaneous arithmetic lifts]]
and the separate full integral block selection. Varying phase primes
also gives the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle|complete rational-circle optimization problem]].
The whole-H1 unbounded-gain supplier remains target-equivalent, with no
independently confirmed strict weakening. The control and integrality
distinctions of the projected-period page apply.
