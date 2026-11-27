---
name: theory/g1_tower/L12404_sparse_reset_polynomial_supplier/_proof
desc: A unique mixed minor gives every binary Taylor order and translated finite annihilators retain a positive cubic primitive surplus.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12404_sparse_reset_polynomial_supplier/_proof

***

Author-recorded complete proof. The moment and finite-annihilator inputs
are those derived in
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399's base-clock proof]].
The full source coordinate and reset identities are those of
[[theory/g1_tower/L12400_translated_reset_obligations/_index|L12400's complete translation]].
No independent verification or arbitrary-H1 conclusion is asserted.

## Statement and notation

Let q=243/64, alpha1=512/6561, alpha2=128/2187. For the base recurrence put

    v_0(C)=2C,
    v_n(C)=q^n v_(n-1)(C)+4alpha1^n-3alpha2^n,
    D_(a,h)(C)=det(v_(a+i+j)(C))_(0<=i,j<h),  a>=1.

The base seed is C0 from L12399. For binary epsilon define

    Ceps=C0-(1/4)sum_(k>=1) epsilon_k alpha1^k q^(-k(k+1)/2).

Suppose the support is finite, or has infinitely many consecutive support
points M<m' with m'>=3M. Then Ceps is irrational. In the infinite case,
choose h=floor(3M/4), a=M, and the COMPLETE past translation

    c_M=(1/4)sum_(k<=M) epsilon_k alpha1^k q^(-k(k+1)/2).

The primitive integer polynomial of D_(M,h)(C+c_M) has nonzero value at
Ceps, degree h, and surplus at least

    [2223/256-(345/64)log2(3)]M^3-O(M^2+M log M),

uniformly over the preceding support and all future support after m'. The
cubic coefficient exceeds 15/256. Hence the surplus per degree diverges.
The finite-support case follows by translating the base supplier by one
fixed rational number; it also follows from Ceps=C0-rational.

The rational seed consumer, exactly as in L12399, finishes the proof. An
ordinary integer orbit is excluded only if it has one of these words (or
an eventual finite shift thereof). There is no acquisition claim from H1
to the support-gap hypothesis.

## Exact binary Taylor spectrum

In increasing binary order the base moment nodes have labels

    (2,1),(1,1),(2,2),(1,2),...,
    b_(2,l)=6l+7, c_(2,l)=3l^2+10l,
    b_(1,l)=6l+9, c_(1,l)=3l^2+12l+2.

Write b_r,c_r with r starting at zero and define

    d_s(a)=sum_(r=0..s-1)[c_r+(a+2(s-1-r))b_r], d_0(a)=0.

The convergent moment expansion of L12399 gives v2(D_(a,h)(C0))=d_h(a).
The same proof covers every a>=1. More precisely, if

    D_(a,h)(C0+X)=sum_(k=0..h) A_k X^k,

then EVERY coefficient is nonzero and

    e_k:=v2(A_k)
      =d_(h-k)(a)+k-6 sum_(r=h-k..h-1) binom(a+2r+1,2).     (B1)

Here is a proof of the whole coefficient assertion, rather than a fitted
root-range bound. Write the matrix as M+XH, where

    M_ij=v_(a+i+j)(C0), H_ij=2q^binom(a+i+j+1,2).

Every l by l minor of M has valuation at least d_l(a). By Cauchy--Binet
its moment sum involves two generalized Vandermonde determinants. Each is
its ordinary Vandermonde times a Schur polynomial with integral
coefficients in nodes of positive binary valuation. These extra factors
have nonnegative valuation. The first l nodes minimize the remaining
weight and Vandermonde valuation. For the top-left contiguous minor the
Schur factors are 1 and that unique least term attains d_l(a).

For any k by k minor H_(I,J), write the row and column indices in
increasing order. The identity permutation uniquely MAXIMIZES
sum binom(a+i_r+j_sigma(r)+1,2), by strict rearrangement. Since v2(q)=-6,
this is the unique least binary term of its determinant. Its valuation is

    k-6 sum_r binom(a+i_r+j_r+1,2).

Among all I,J of size k, the unique least value occurs at
I=J={h-k,...,h-1}: every sorted index is bounded by its counterpart in
this set, and binom(n+1,2) is strictly increasing here. The coefficient
A_k is the signed sum of det(H_(I,J)) det(M_(I^c,J^c)). All these products
are bounded below by (B1). Only the bottom-right homogeneous minor can
attain it, and its complementary moment minor is top-left and does
attain d_(h-k)(a). Thus the least product is unique; no cancellation is
possible. This proves (B1) for every k, including 0 and h.

Put

    rho_s(a)=d_s(a)-d_(s-1)(a)+6 binom(a+2s-1,2)-1.       (B2)

The successive slopes e_k-e_(k-1) are -rho_(h-k+1)(a). The rho_s are
strictly increasing: all terms in the difference formula for d_s are
positive and increase. Explicitly,

    rho_s(a)=3a^2+15as+(63/4)s^2+4s-11               (s even),
    rho_s(a)=3a^2+15as+(63/4)s^2+(9/2)s+a-33/4     (s odd).

Consequently the Newton polygon has a distinct unit horizontal segment
for each root valuation rho_1(a),...,rho_h(a). No assumption about roots
in the ground field is needed: (B1) itself gives the Taylor comparisons.

For a perturbation tau of binary order T, all strict Taylor stability
conditions hold if and only if T>rho_h(a). If T is unequal to every
rho_s(a), the least Taylor term is unique and gives the exact loss

    v2(D_(a,h)(C0-tau))-d_h(a)
       =sum_(s=1..h) min(0,T-rho_s(a)).                  (B3)

Equality T=rho_s(a) produces a genuine tie; (B3) must not be used as an
equality there without checking the actual residue. The sufficient strict
criterion remains valid.

For the retained power-of-two clean windows (a,h)=(M,M/2), T=12M^2+24M-2.
At M=8,16,32, (B1) gives the exact least nonconstant Taylor margins
29,-263,-2636, consumed respectively by k=1,1,2. At M=32 the last two
root orders exceed T: rho_16=14837 and rho_15=13907, versus T=13054.
Their losses -1783 and -853 add to -2636. This re-derives the old failures
without evaluating a large two-adic residue.

The proposed binary horizon 3(a+2h+O(1))^2 is false uniformly as a,h grow.
For fixed a, rho_h(a)=(63/4)h^2+O(h), whereas the proposed expression
has leading coefficient 12h^2. At a=h the true leading coefficient is
135/4, versus 27 for the proposed horizon. Thus an O(1) endpoint
correction cannot repair that asserted locality law.

## Ternary content after the entire past translation

Set T_M=8M+5binom(M+1,2)=(5/2)M^2+(21/2)M. The last past summand is
uniquely least at three, so v3(c_M)=-T_M. Also 0<c_M<1 uniformly: bound
the sum by (1/4)sum_(k>=1)alpha1^k. There is no free reset here.

Use L12399's backward-shift annihilator

    A_L(B)=product_(0<=l<L;s=1,2)(1-alpha_s q^l B).

Its coefficient of B^t has valuation at least

    (5/4)t^2-(21/2)t,  0<=t<=2L.                     (T1)

The finite exponential truncation in L12399 gives the coefficientwise bound

    nu3(A_L v_n(C)) >= R_L(n),
    R_L(n)=5Ln-(15/2)L^2-8n-5L, n>=2L.              (T2)

This bound is on every affine coefficient. To check its endpoint rather
than relying on a convergent ternary series, truncate the exact backwards
expansion after L terms per alpha. The remaining homogeneous term and
the finite omitted or excess terms give
nu3(v_n-E_L(n))>=5Ln-(5/2)L^2-8n for every n>=0. Applying (T1) at n-t
and minimizing at t=2L gives (T2). Thus no infinite ternary expansion is
being used.

Translation adds 2c_M q^binom(n+1,2). If n>=3L, (T1) bounds the
valuation of its transformed term by

    (5/2)n(n+1)-10nL+15L^2-26L-T_M.                 (T3)

Indeed the summand with shift t has lower bound
(5/2)n(n+1)-5nt+(15/4)t^2-13t-T_M. Its derivative in t is at most
zero up to t=2L when n>=3L, so the minimum is at 2L. Subtracting (T2)
from (T3) gives exactly

    (5/2)(n-3L)^2+(21/2)(n-2L)-T_M.                (T4)

For n>=3L+M this is nonnegative. Thus the WHOLE translated affine
polynomial, including its constant coefficient, retains the bound (T2)
whenever n>=3L+M. This is the missing joint past-price estimate.

Now choose a=M and row orders L_i=floor(i/3). They satisfy 2L_i<=i and
M+i+j>=M+3L_i for every column j. Applying A_(L_i) to row i uses only
original preceding rows and is a unit lower triangular transformation.
It preserves the determinant. Rearrangement with nondecreasing L_i
minimizes the determinant-term valuation at the reverse permutation.
Consequently

    nu3(D_(M,h)(C+c_M)) >= B_(M,h),
    B_(M,h)=5(M+h-1)sum L_i-(15/2)sum L_i^2
                  -8h(M+h-1)-5sum L_i.             (T5)

Every coefficient is covered. This does not assert that its actual
minimum coefficient equals the lower bound. It avoids assuming that
the untranslated content survives, and it does not omit any earlier
support point of c_M.

## Nonvanishing, height and primitive normalization

The future tail tau=C0-Ceps-c_M has valuation

    v2(tau)=3(m')^2+12m'-2.

Choose h=floor(3M/4), M>=2. Formula (B2) gives

    rho_h(M) <= (1479/64)M^2+(35/8)M
                <27M^2+36M-2 <= v2(tau).

Thus (B1) proves every required strict divided-derivative inequality and
the translated value is nonzero with raw order d_h(M). No integer or
rational realization is assumed in that argument.

The coefficient norm from L12399, followed by the entire translation,
gives

    log2||D_(M,h)(C+c_M)||_1
      <= A_(M,h)log2(q)+h log2(22)+log2(h!),
    A_(M,h)=sum_(i=0..h-1) binom(M+2i+1,2).          (H1)

Here ||P(C+c)||_1 <= (1+|c|)^h||P||_1 and c_M<1. The maximum
triangular exponent in the determinant expansion is attained at the
identity permutation. These bounds retain the original C, not a
local normalized coordinate.

All denominators of the translated determinant have only primes two and
three. If W is its COMPLETE primitive integer normalization, the exact
projective identity is

    v2(W(Ceps))-log2||W||_1
       =v2(D_(M,h)(Ceps+c_M))-log2||D_(M,h)(C+c_M)||_1
                   +sum_(p odd)nu_p(D_(M,h)(C+c_M))log2(p).

The p>=5 terms are nonnegative. Equations (T5) and (H1) therefore give

    surplus >= d_h(M)+B_(M,h)log2(3)-A_(M,h)log2(q)
                                  -h log2(22)-log2(h!).    (H2)

As M tends to infinity with h=floor(3M/4), the leading coefficients are

    d_h(M)=(351/256)M^3+O(M^2),
    A_(M,h)=(39/32)M^3+O(M^2),
    B_(M,h)=(45/64)M^3+O(M^2).

Since log2(q)=5log2(3)-6, (H2) is precisely the stated cubic surplus.
The inequality 3^5<2^8 proves its coefficient exceeds

    2223/256-(345/64)(8/5)=15/256>0.

Floors are uniform O(M^2), independent of epsilon, and log(h!)<=h log h.
One explicit finite lower expression, whenever B-5A<0, is

    d_h(M)+6A+(8/5)(B-5A)-5h-h ceil(log2 h).          (H3)

For M=128,256,512 this exact expression is respectively
161728/5,3099584/5,6410240. These are formula checks, not a substitute for
the asymptotic proof or claims that explicit polynomials of those orders
were constructed.

The degree is h: its top coefficient is a nonzero scalar Vandermonde
determinant at q^0,...,q^(h-1), unchanged by translation. Suppose
Ceps=a/b in lowest terms, b odd. Then b^h W(a/b) is one nonzero ordinary
integer and

    surplus <= h log2 max(|a|,|b|).

This contradicts (H2) along the stated infinitely many M. The same one
rational seed owns every value. The proof establishes the theorem.

## Verification and remaining scope

The exact finite domain and reproduction command are stated in the
[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/evidence/_index|evidence contract]].
The checks include every Taylor coefficient at nine windows, complete
translated contents, nonzero primitive values, equality controls and
translated-annihilator boundary rows. They do not replace the general
proof above. The shifted determinant D_(a,h) uses the normalized state
z_(a+1), so its state-array index is a+1.

No argument here acquires the fixed clock or the support-gap hypothesis
from arbitrary actual H1. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|whole-target sketch]]
retains that gap and the complete weighted-class alternative. Formal
sources and changing finite realizers are not substitutes for its one
positive ordinary seed. The signed and quinary root controls and
Delta(M)=9(M-7)/4096 are unchanged; the positive cubic estimate uses
this multiplier-three clock, and L12399's multiplier-five cubic analogue
has the wrong sign.
