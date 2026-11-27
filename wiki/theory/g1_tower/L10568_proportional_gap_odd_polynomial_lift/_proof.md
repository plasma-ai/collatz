---
name: theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift/_proof
desc: A five-column adjugate gives cofinal odd polynomial membership, with quadratic degree and a fully charged insufficient height bound.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10568_proportional_gap_odd_polynomial_lift/_proof

Work on h=12+300j or h=18+300j, with a=3 or 5 and eta=+1 or -1.
Write m=floor(18h/5), D=floor(h/6), delta*=D+1, and e=e_delta* in
{6,0}. Let P(u)=F_delta*(u) A_delta*(u) be the normalized A polynomial
of L10563. Its constant term is 1 and its degree is

    L=2hm-h^2-(D+1)^2.

The five-equation linear map Gamma from F to Q^5 has kernel K5. Form
the 5 by 20 polynomial matrix

    M_j(u)=Gamma(t^(e+j) P(u)), 0<=j<20.

Then M(u) W(u)=0 is precisely formal descent for a multiplier supported
on the outer window. On evaluation, the ORIGINAL input is W(1), since
the outer window has E_delta*=Emax. No global factor two is needed.

## A constant matrix with a stable dyadic minor

All coefficients belong to Z_(2)[t], where Z_(2) denotes rational
numbers with odd denominator. In fact

    P(u)=1+2^J T(u),   T in Z_(2)[t,u], T(0)=0,
    J=floor((26(m-D-1)+275)/20).

To prove this coefficientwise, a term selecting i roots has q exponent
at least i(m-D)-i(i+1)/2 and z exponent at least 275i in t units.
Its t valuation is at least

    i[26(m-D)+275]-13i(i+1).

This increases for 1<=i<=2h, since m-D>=2h. Its least possible value
is 26(m-D-1)+275. The field valuation of a coefficient is the minimum
of the valuations of its power-basis terms, so dividing by 2^J leaves
all rational coordinates dyadically integral. No assertion about the
ordinary coefficient size is used here.

M(0) has rank five: multiplication by t^e is invertible over F and
Gamma has rank five. Choose five columns with nonzero determinant
d0. Let B(u) be that square submatrix, d(u)=det B(u), and c=v2(d0).
The entries of M(0) have absolute value at most 16; Hadamard gives
|d0|<2^26, hence c<=25. On the stated progressions J>=65. Therefore

    d(u)/2^c is in Z_(2)[u],
    d(u)/2^c = d0/2^c (mod 2),

coefficientwise, and its constant term is odd.

The vector w supported on coordinate j=0 satisfies M(0)w=0, since
both 1 and t^6 belong to K5. Let I insert a five-vector into the
chosen columns. Define

    W(u)=[d(u) w - I adj(B(u)) M(u) w]/2^c.             (A)

The adjugate identity proves M W=0. Since M w is coefficientwise
divisible by 2^J, W belongs to Z_(2)[u]^20 and

    W(u) = w (mod 2), coefficientwise.

In particular its outer evaluation has the odd character of the parity
lemma. Its degree is at most 5L. This is an explicit cofinal polynomial
lift; no generic modular lifting or low-degree saturation is assumed.

## Complete integral normalization and the estimate's failure

In a monomial selecting i roots, the power of a in its denominator is
k+11i0+10i1, with k<=L and i0+i1<=2h. Thus a^(L+22h) clears all
coefficients of P. Put Q=L+22h. The integral polynomial

    W_int(u)=a^(5Q) W(u)

has integer power-basis coefficients. The division by 2^c in (A)
introduces no remaining even denominator, by the preceding proof.
Since a is odd, W_int keeps the odd character. Its original input is
v_delta*=W_int(1), all other windows zero. The parity lemma gives
v2 Lambda(v)=w_h exactly. This proves cofinal original-bank nonvanishing
for this explicit polynomial family.

For the complete ordinary cost, both |q|=2^(13/10)/a and the two real
|z_s| are below one at a=3,5. Each of the at most 2^(2h) root-selection
terms has ordinary absolute value at most one, including the
nonnegative remaining q exponent. Since t is the positive real root,
the sum of absolute rational power-basis coefficients is bounded by
the same sum of absolute monomials. Consequently the coefficient
1-norm of P is at most 2^(2h). The fixed projection, five-column
determinants and division by 2^c give

    log2 H(W_int) <= 5(L+22h) log2(a)+O(h).

Here H may be the full coefficient 1-norm; no exponential weight in
the polynomial degree is needed merely to evaluate at u=1. The degree
is explicitly 5L=O(h^2), rather than silently charged as O(h).
After the original-source weights the supplied margin has leading
lower estimate

    [gamma - (1111/36) log2(3)] h^2,
    gamma=111761/9000-(4673/600)log2(3).

It is negative. This is a failed SUFFICIENT estimate, not an upper
bound on the actual primitive margin or a refutation of every
polynomial lift. Full output content remains payable in exact finite
measurements. The construction repairs membership but does not deliver
the required price.

The remaining useful problem is to reduce the polynomial degree and
coefficient norm while preserving the odd class, using corrections
in the full even descent kernel. A correction restricted to the
full-source-null kernel preserves an already expensive scalar output
and does not answer this question. Membership at degree O(h), or a
different construction whose total cost is below gamma h^2, remains open.

## Grouped model and verification

In the grouped unit model of L10570, replace P(u) by P^x(x0 y).
The least nonconstant q exponent is at least m-D-1>=40, so the
constant term remains 1. Grouping preserves coefficientwise dyadic
stability and gives source degree at most floor(L/10). The same
adjugate has degree at most 5 floor(L/10), with the same integral
normalizer, value at 1 and ordinary norm bound. This statement uses
only the substitution defining the grouped model, not its height supplier.

The proof is author-recorded. The exact replay checks all nonconstant
source coefficients, the constant minor and the evaluated cofactor
identity at (h,a)=(12,3),(18,3),(12,5), including eta=-1 bank values.
The full polynomial adjugate identity is the algebraic argument above;
point checks alone would not prove that identity. The complete primitive
margins of these three point constructions are -8850,-18504,-14119.
They are finite costs and do not bound every possible odd-class lift.
