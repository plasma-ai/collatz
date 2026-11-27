---
name: theory/g1_tower/L3981_two_prime_complete_price/_proof
desc: Uniform two-prime price, the complete critical Schur complement and exact singular exclusions.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# theory/g1_tower/L3981_two_prime_complete_price/_proof

***

Use the complete Thue--Morse source after the original prefix 1110:

    epsilon_n=popcount(n) mod 2, E_n=sum_(j<=n)epsilon_j,
    r=2/3, q=2^10/3^8, C=16r^7,
    c0=-51/5, c1=(56/5)(32/27)^5,
    z0=2^38/3^27, z1=(32/27)z0,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    xi=-(35+C sum_(n>=0) f_n)/27,
    alpha_k=35+C sum_(n<2k) f_n, A_k(X)=27X+alpha_k,
    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k,
    b(k)=16k^2+37k, v3(alpha_k)=-b(k).

The source sum is two-adic. Its word is
1^(7+5i+epsilon_i)0(11010)^(5+i), for i>=0, after 1110.
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these complete coefficients with that literal word]].
All polynomials use the same original variable X. All results below are
author-recorded. No assertion about arbitrary H1 words is implicit.

## Two-prime coefficient faces and price

Take integers p<0 and ell, a>=1,N>=2, and define

    lambda=2^p 3^ell,
    D(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)),
    m=a+N-1, S=sum_i binom(a+2i,2), Delta=N(N^2-1)/6.

Let k2,k3 be its minimum coefficient valuations and
P=2^-k2 3^-k3 D/C6 the fully primitive polynomial, up to sign, where
C6 is a positive integer coprime to six. Assume P(xi)!=0 and put

    H=v2(P(xi)),
    H0=N(20m^2+67m+11)+min(-p,40)Delta,
    K0=ell N binom(m,2)-N b(m)+min(ell-32,0)Delta,
    eta2=H-H0, eta3=k3-K0.

**Proved:** eta2,eta3>=0. The constant-coefficient two-minimum is
uniquely diagonal, so k2=pS. Source permutation costs have quadratic
coefficient 20+p/2; the square-sum range is [Nm^2,Nm^2+2Delta].
The constant-entry three-cost has quadratic coefficient ell/2-16,
and every X replacement costs more. Taking the appropriate endpoints
proves both lower faces without an assumption about cancellation at ties.

Put l=log2(3), x=-p, y=ell*l, L=y-x, and

    V_N(L)=-sum_(d=1)^(N-1)(N-d)log2(1-2^(-|L|d)),
    F(x,y)=min(x,40)-max(x,y)+min(y-32l,0).

The exact Vandermonde formula and the leading coefficient give

    H-log2||P||_1 <= eta2+eta3*l+log2 C6
      +N[(20-16l)m^2+(67-37l)m+11-3l]
      +F(x,y)Delta+V_N(L).                         (A)

Here G is the slope matrix with entries lambda^binom(a+i+j,2).
Indeed log2|det G| is LS-V_N for L>0, and
L N binom(m,2)-V_N for L<0. The primitive leading coefficient is
27^N det(G)2^-pS 3^-k3/C6. Its size is bounded by the norm.
Substitution proves (A). Integer p<0,ell cannot give L=0.

The maximum and its full equality set are

    F<=40-32l, with equality exactly when 40<=x<=y<=32l.  (B)

For example (-43,30) attains equality. There are 45 integer pairs;
restricting the equality set to p=-40 is false. If y>=32l, equality forces y=32l and
40<=x<=y. If y<32l, equality forces y>=x>=40, directly from F.

For ell>0, C6 divides the 6-free part of
product_d(3^(ell d)-2^(x d))^(N-d), the free part of the leading
coefficient. For ell<0 the numerator is instead 2^(x d)3^(-ell d)-1 and
its logarithmic bound is (x-y)Delta. Equation (A) is unaffected.

### Uniform bill, including shifts depending on N

**Proved:** for all integers p<0,ell>0 and all a>=1,N>=2,

    H-log2||P||_1 <= eta2+eta3*l+log2 C6
       -(64l-80)N^3/3 +(67-21l)N^2 +(13-41l)N/3.   (C)

The cubic coefficient is about -7.14587. No bounded-exponent or
lambda-away-from-one hypothesis is needed.

Proof: let z=max(x,y), B=32l, Q=N(N-1)/2. The nonzero integer
|3^ell-2^x| gives 1-2^(-|L|d)>=2^-z, so V_N<=zQ. Also
F<=40-B-(z-B)_+. Since Delta>=Q for N>=2,

    F Delta+V_N <= (40-B)Delta+BQ.

The remaining quadratic in m in (A) decreases for m>=1. Substitute
m>=N and Delta=(N^3-N)/6 and collect terms, giving (C).
Its negative part is negative already at N>=5. Any family whose
combined dividends are o(N^3) therefore loses eventually, uniformly
in starts and positive prime shifts.

This is a necessary-price theorem, not a dividend upper bound. The
finite data do not prove quadratic dividends on all critical windows.
For (-37,31), however, the strict faces prove eta2<=N and eta3=0;
there the missing cubic dividend really must come from C6.
Indeed the binary source cost has quadratic coefficient 3/2.
An adjacent interchange toward the reverse permutation decreases
that quadratic cost by at least three, whereas its two binary
defects change by at most two. The reverse permutation is uniquely
minimal, so eta2=N epsilon_m. The ternary coefficient cost has
quadratic coefficient -1/2, with no defect in v3(alpha_k); its
unique diagonal minimum gives eta3=0.

## Conditional critical binary face

Let W_(a,n)=(3-epsilon_(a+i+j)), and omega2(a,n)=v2 det W_(a,n),
with infinity for zero. At (p,ell)=(-40,32), normalization by the
first actual c0 tail term gives

    D(xi)=(-C c0)^N (r q z0^2)^(Nm) det(R+E),
    R_ij=r^epsilon_(a+i+j), v2(E_ij)>=28+10a.

The first c1 correction is 10k+28 places later; the next ordinary
term is at least 20k+38 places later. All further terms are later.
Since 3R=W, if omega2(a,N)<28+10a, then

    H=40S+87Nm+11N+omega2(a,N).                    (D)

A singular W is excluded from this formula. Rank rho over Q gives only
v2 det(R+E)>=(N-rho)(28+10a), not an upper bound. A measured rank
lower bound does not bound cancellation in the perturbed determinant.
That residual arithmetic problem remains open.

## Conditional critical ternary Schur reduction

Let omega3(a,n)=v3 det W_(a,n), with empty determinant one.
**Proved:** at (p,ell)=(-40,32), if omega3(a-1,N-2)<10, then the
constant coefficient attains the minimum and

    k3=-53Nm+16N^2+(16a-54)N+57-26a
       +omega3(a-1,N-2).                          (E)

### Complete head, including every earlier deposit

Set

    K=C c1 q/z1, rho=r z1^2/q,
    u=(z0/z1)^2, d=c0 z1/(c1 z0),
    v=q^-2, t=q^2/(3r z1),
    h_k(X)=q^(-4 binom(k,2)) A_k(X)/(K rho^k).

Their three-valuations are 0,-53,6,13,16,14 respectively. For k>=1,

    h_k(X)=1+d u^k+t v^k Z_k(X),
    Z_k(X)=3-epsilon_(k-1)+error_k(X),
    v3(every error coefficient)>=6k+10.           (F)

The last c1 head term gives 1; the last c0 gives d u^k; the
penultimate c1 gives the displayed Z term. For every original summand,

    v3(C f_(j,c1))=-4j^2-26j-E_j-22,
    v3(C f_(j,c0))=-4j^2-23j-E_j-6.

Consequently the penultimate c0 correction to Z is at least 6k+10
places later, and the next earlier c1 correction at least 16k+7
places later. Earlier terms are later still. The original 35 is at
least 16k^2+21k-14 places later, and 27X is three places beyond that.
These all dominate 6k+10 for k>=1. This proves (F) coefficientwise.

### Elimination

Apply the same unit triangular operation to rows and columns of
(h_(a+i+j)). Keep row 0; replace row 1 by row 1 minus row 0; for
i>=2 replace row i by row i-(1+u)row(i-1)+u row(i-2).
The first two geometric modes are confined to the top two by two block.
Its unperturbed determinant is d u^a(u-1)^2, of valuation 13+6a.
The perturbation is later by at least 1+10a, so this is its exact
valuation. Its inverse has coefficient valuations at least -(13+6a)
in the three-adically completed polynomial ring: after removing the
displayed power its determinant is a unit constant plus coefficients
divisible by 3^(1+10a), so the inverse expansion is legitimate.

For the remaining n=N-2 rows and columns, indexed i,j=0,...,n-1,
factor u v^i and u v^j,
then divide the Schur complement by t v^a. The leading matrix is
W_(a-1,n). Extra terms from the difference operation have valuation
at least v3(v/u)=10. The Schur correction has valuation at least
v3(t v^a)-(13+6a)=1+10a>=11. The errors in (F) are later. Thus

    normalized Schur complement = W_(a-1,n)+E(X),
    every coefficient of E(X) is divisible by 3^10.  (G)

The determinant is det W modulo 3^10 coefficientwise. If omega3<10,
the constant coefficient has precisely that valuation and the other
coefficients are later. Restoring factors adds

    -53Nm+(13+6a)+(26+16a)n+16n(n-1),

giving (E). For N=2 this recovers -100a-93.

**Singular exception.** Rebuilding the full primitive polynomial at
a=5,N=6 gives det W_(4,4)=0 and twenty extra ternary places beyond
the displayed baseline. At a=8,N=10, det W_(7,8)=0 and there are
104 extra places. Deleting the residual condition is false. The
evidence rebuilds both exceptions and tests the normalized Schur
remainder at 21 full-head rational evaluations. These finite tests
do not bound singular perturbations at untested orders.

## Integrality and controls

For a positive integer M and nonzero integer polynomial P(M),
v2(P(M))<=log2||P||_1+deg(P)log2 M. The same M must realize every
prefix. A formal two-adic word or independently chosen finite realizers
does not satisfy that requirement. The special TM identities are extra
hypotheses, not consequences of recurrent deep pd anchors.

The root Delta(s)=9(s-7)/4096 remains an actual zero at seven.
Reflection to 3x-1 changes the signs of constants and can turn a
negative-root guard into a positive root; its cycle 5,7,10,5 is retained.
Replacing three by five changes both prime costs and multiplier
coefficients; the cycle 1,3,8,4,2,1 does not satisfy this growing grammar.
No ternary formula is asserted for multiplier five. Exact-zero source
forms are not actual-nonzero certificates, even when a negative rational
source admits a positive-coefficient zero such as X+1.
