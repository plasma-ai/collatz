---
name: theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_proof
desc: "A dyadic coefficient staircase bounds the first useful Taylor order linearly and pays its complete original-bank height; value-sensitive first-pair selection remains open."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_proof

***

## 1. An elementary arithmetic radial lemma

Put gamma=13/10, R=2^(-gamma), and let a=3 or5. Let B(v) be a nonzero
integer polynomial satisfying

    v2([v^n]B) >= max(0,floor(gamma(n-d)))

whenever the coefficient is nonzero. Write ||B||_R=sum |B_n|R^n and
j=ord_(v=1/a)B. Then

    j(log2(a)-gamma) <= log2 ||B||_R + gamma d + 1.       (RAD)

This bound does not contain the degree of B or its order at zero.

Proof. Set k=ord_0 B and b=max(0,floor(gamma(k-d))). The polynomial
C(v)=B(v)/(2^b v^k) is integral and C(0) is a nonzero integer. The
coefficient divisibility holds for every n>=k, so this division is paid
for the entire polynomial, not just its initial coefficient. Moreover

    ||C||_R=2^(-b)R^(-k)||B||_R <=2^(gamma d+1)||B||_R.

The primitive polynomial av-1 divides C to order j in Z[v], by polynomial
division over Q and Gauss's lemma. Write C=(av-1)^j D, with D integral
and D(0) nonzero. For a polynomial P define its radial Mahler measure as
the exponential of the mean of log|P(Re^(it))|. Factoring P into linear
factors gives M_R(P)=|lc(P)| product max(R,|root|): the mean for a linear
factor follows by expanding log(1-z) inside the unit circle, and taking
limits at its boundary. Consequently this measure is multiplicative,
M_R(D)>=|D(0)|>=1, and M_R(av-1)=aR>1. The pointwise coefficient bound
gives M_R(C)<=||C||_R. These inequalities prove(RAD).

Removing the order at zero without its common dyadic divisor would leave
a quadratic loss R^(-k). That loss is absent precisely because of the
coefficient staircase. This is the source-specific input to the lemma.

## 2. The actual source polynomials satisfy the lemma

Use h>=6, m=floor(18h/5), D=floor(h/6), and the normalized direct source
polynomials P_delta(u), C_delta(u) of L10563. Take U_delta in Z[t][u],
of degree at most d. Let H>=1 be the sum of the absolute values of ALL
integer coefficients of ALL U_delta. Set

    F(u)=pi sum U_delta P_delta,
    G(u)=pi sum U_delta C_delta,
    B_h=11(m+D+1)+10,  D_h=2^10 a^B_h.

If F is nonzero, D_h F(av) is an integer polynomial satisfying(RAD).
The same assertion holds for G if it is nonzero. Here d is the INPUT
degree, not the generally quadratic degree of F or G.

To see the denominator and divisibility claims, expand a source term
as a selection of i<=2h roots, followed, for C, by j theta factors.
The total i+j is at most m+D+1. A term with q exponent k contains
r^k=t^(26k)/a^k. Its remaining a denominator divides
a^[11(m+D+1)+10]; its only possible dyadic denominator divides2^10.
Projection in the power basis, including the input t power, gives at
least floor(13k/10) powers of2 after multiplication by2^10. Under u=av,
an input shift s<=d leaves the additional factor a^s, an odd integer.
Thus every coefficient at total degree n has the claimed divisibility
at least floor(gamma(n-d)). No individual source is made primitive.

There is also a uniform radial norm bound. At |u|=aR the weighted field
coefficient norm of ur is1. The two z-values have norm below1/3, for
both a=3 and a=5. Root selection gives at most(4/3)^(2h)<2^h; the
truncated theta factors have norm at most1/(1-1/3). The fixed C prefactor
and projection are bounded by an absolute constant. The power-basis
input and optional t^e rephasing cost only another fixed constant.
A safe bound for either B=D_h F(av) or D_h G(av) is

    ||B||_R <= 2^(h+13) a^B_h H(aR)^d.

Hence every nonzero F or G satisfies

    ord_1 F, ord_1 G
      <= [h+14+B_h log2(a)+log2 H+d log2(a)]
           /(log2(a)-13/10),                           (JET)

where the bound is applied only to a nonzero polynomial. In particular,
d=O(h) and log H=O(h) imply order O(h), not O(h^2).

The retained finite test checks the staircase coefficient by coefficient, including
the common divisor used after removing the initial order. It checks the
integer-power consequence of(RAD), not an inequality between rounded
floating logarithms. Actual source columns are checked at h=6,a=3;
h=6,a=5; and h=12,a=3, at both endpoint windows.

## 3. Original normalization and Taylor price

The complete multiplier 2 a^Emax makes every coefficient of F,G integral.
The factor2 pays the t^(-e_delta) when translating an unrephased input
back to the original safe bank. With positive rephasing it may be omitted,
but retaining it is safe and only costs one bit.

For completeness, the multiplier-prime clearing holds termwise. If i0
and i1 roots are selected from the two strings, i=i0+i1 and their
largest possible q exponent after twisting is

    k=i(m+h)-(i0^2+i1^2+i^2)/2.

The A-term a denominator exponent is k+10i+i0. The two C-term maxima
are obtained by taking the largest allowed theta indices
j0=m-delta-i and j1=m+delta-i. Their exponents are

    k+10i+i0+binom(j0,2)+11j0+10,
    k+10i+i0+binom(j1,2)+10j1.

Write n=h+delta. For the first exponent, the variable part is
i0(n+1/2)-i0^2/2+i1(n-1/2)-i1^2/2. When delta<=0, its maximum
is n^2, attained at i0=i1=n. For the second exponent put n=h-delta;
the variable part is i0(n+3/2)-i0^2/2+i1(n+1/2)-i1^2/2. When
delta>=1 its maximum is (n+1)^2, attained at i0=n+1,i1=n.
In the opposite ranges the other coordinate endpoints only decrease
the corresponding bound. This gives, with v=max(-delta,delta-1),

    E_delta=h^2+m(m+21)/2+10
             +[v(2(m-2h)+21)+3v^2]/2.

This is L3693's complete exponent. The A bound is smaller because
the maximum allowed theta index is positive and adds a positive
denominator exponent. The theta-index-zero B1 term cancels the added A term in C;
every remaining such term has at least13 dyadic powers before its
factor2^-10. This also proves dyadic coefficient integrality.

The ordinary coefficient sum of F,G is at most 2^(h+O(1))H, by the
same root estimate at |u|=1. If L=max(deg F,deg G)=O(h^2+d), their
j-th Taylor coefficients at1, after multiplying by2a^Emax, have
sum-height at most

    Emax log2(a)+log2 H+O(h)+log2 binom(L,j).            (PRICE)

All coefficients of the normalized formal remainder

    (2a^Emax F) rho(u) - 2a^Emax G

have dyadic valuation at least the original K_h of L10563. The
source-tail formula proves this coefficientwise. In translating from
the safe-source floor to the unrephased polynomial, the factor 2 pays
the possible loss e_delta<20 in the t-adic order. Multiplication by
any integral power-basis coefficient can only increase that order;
projection loses at most 16, as in L10563. Finite derivatives at1
preserve it because all binomial factors are integers and the tails
still converge dyadically. Neither a real theta value nor a derivative
of the bank is identified with the integer realizer.

Assume now that the five formal descent equations hold, F is nonzero,
d=O(h), and log H=O(h). By(JET), j=ord_1 F=O(h). For all k<j,
the k-th G coefficient is divisible by2^K_h. Its height, by(PRICE), is

    <=Emax log2(a)+O(h log h).

At a=3,

    K_h-Emax log2(3)
      =gamma_* h^2+O(h),
    gamma_*=111761/9000-(4673/600)log2(3)>0.

The exact inequality 3^41<2^65 gives
gamma_*>13013/184500>0, without relying on a rounded logarithm.

Thus those lower G coefficients are exactly zero for sufficiently large h.
The j-th pair (f_j,g_j), with the entire 2a^Emax paid, is consequently
a NONZERO INTEGER pair satisfying

    f_j rho(1)-g_j in 2^K_h Z_2,
    log2(|f_j|+|g_j|)<=Emax log2(3)+O(h log h).         (FIRST)

Thus deflation of a cheap nonzero FORMAL scalar A-output is affordable.
This assertion does not require the deflated pair to have a cheap input
lift. It is itself an integral affine polynomial in the SAME bank.
General membership in the fixed original scalar image is not asserted;
the direct integer-polynomial and remainder proof is the consumer here.
This does not discharge a separate constrained lifting statement.
If rho=P/Q with P,Q ordinary coprime integers and Q odd, two independent
first pairs at the same h include a pair with Q f_j rho-Q g_j nonzero.
This is an ordinary integer divisible by 2^K_h, with absolute value at
most max(|P|,|Q|)(|f_j|+|g_j|). The positive quadratic surplus gives a
contradiction as h tends to infinity. One pair whose bank value is
separately proved nonzero suffices by the same argument. This is where
one fixed rational bank, in particular one fixed positive integer bank,
is essential. Dividing the entire scalar gcd cannot decrease the
valuation-minus-height surplus of a nonzero value.

F nonzero and the integer pair nonzero do NOT prove its bank value nonzero.
That remaining distinction is essential. A sufficient cofinal supplier
is two such cheap inputs whose FIRST pairs are independent, or one whose
first pair has separately proved nonzero bank value. Homogeneous counting
does not yet supply that condition.

## 4. The second-jet repair fails — actual counterexamples

There is also a uniform O(h) bound on the first two independent FORMAL
Taylor pairs of any cheap pair with F G'-F' G nonzero. Apply(RAD) to
the Wronskian of B_F=D_h F(av), B_G=D_h G(av). Its coefficient
staircase holds with input loss2d+2, while

    ||B_F B_G'-B_F' B_G||_R
      <= (2L/R) ||B_F||_R ||B_G||_R.

If j0 is the first nonzero pair order and j1 the first independent
pair order, the Wronskian has order j0+j1-1, since its first coefficient
is (j1-j0)det(pair_j0,pair_j1). The same linear bound follows.

This does NOT give two original-bank pairs of precision K_h. A later
coefficient of F rho(u)-G also contains lower F coefficients times
positive derivatives of rho. Those extra terms cannot be dropped.

The actual h6,a3,degree14 zero_counterexample verifies this failure:

    first pair order1: raw value818, primitive(value,height)=(814,1899);
    next independent order2: raw value23, primitive(value,height)=(16,1893).

The raw common floor is814. The second pair misses it drastically.
The held full_kernel row similarly has raw values817 at order0 and21
at its next independent order1. The contact_5 row has818 and21.
Every scalar gcd and both coefficients are included in these numbers.
Their original finite negative margins are not a cofinal barrier.
The FIRST pairs from the zero_counterexample and full_kernel inputs
are independent by an exact nonzero cross determinant. Thus the
two-input repair passes its first independence test, at the finite
prices just reported; it supplies no cofinal price or selection theorem.

Post-mortem: the radial lemma repairs the ORDER and PRICE of deflation,
but a Wronskian cannot repair the SAME-BANK condition. Take the first
useful coefficient from separate formal inputs, not successive independent
coefficients of one input. Their first-pair independence/nonzero value
is the exact remaining value-sensitive selection problem.


## Remaining selection and controls

The conclusion is conditional on selecting a nonzero formal scalar
A-output. It does not prove that such outputs can be chosen cheaply
with two independent first pairs, or with one first pair of separately
certified nonzero bank value. Homogeneous input counting alone does not
give formal escape: [[theory/g1_tower/L10573_proportional_gap_formal_null_family/_index|L10573 constructs a uniform cheap formal-null family]].

The exact remaining supplier, denoted FORMAL-FIRST in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the research sketch]], asks for those
value-sensitive first pairs at unbounded h, with degree and coefficient
log-height O(h). It is sufficient for irrationality of the bank, stronger
than the positive-integer target; no converse or strict-keystone ruling
is asserted. General membership of the Taylor pair in a fixed original
scalar image is not part of the theorem. The direct integral affine
polynomial and its original-bank precision suffice for this consumer.

The proof retains the odd multiplier a and the sign eta. Reversing eta
negates G and rho, preserving precision, contents and norms. At a=5 the
quadratic surplus is negative, so no 5x+1 exclusion follows. The cyclic
resets 8=9-1 and 32=25+7 have bounded depths and lie outside the schedule.
The latter uses the integer bank chart 2^d M=eta modulo 3. A formal
series, a real evaluation, higher bank derivatives, or changing finite
realizers are never substituted for the same original integer M.
