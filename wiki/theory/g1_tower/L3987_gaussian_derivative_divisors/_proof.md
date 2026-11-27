---
name: theory/g1_tower/L3987_gaussian_derivative_divisors/_proof
desc: "Exact Newton divisors isolate the residual content and full price of critical Hasse derivatives."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T08:13:57Z
---

# theory/g1_tower/L3987_gaussian_derivative_divisors/_proof

***

Use the complete parity word beginning with 1110 and followed, for i>=0,
by 1^(7+5i+epsilon_i)0(11010)^(5+i), where epsilon_i=popcount(i) mod 2.
Let C_t be its cylinder carry, C_0=0 and
C_(t+1)=3^(omega_t) C_t+omega_t 2^t, and let O_t count odd letters.
The two-adic source is xi=lim(-C_t 3^(-O_t)). At the end of 2k blocks put

    t_k=20k^2+57k+4, b(k)=16k^2+37k,
    alpha_k=(C_(t_k)+2^(t_k))/3^b(k), A_k(X)=27X+alpha_k,
    lambda=3^32/2^40,
    D_(N,a)(X)=det(lambda^binom(a+i+j,2) A_(a+i+j)(X)).

All coefficients are at the same original X. The full primitive part
of a nonzero rational polynomial means clearing its least denominator
and dividing the gcd of all resulting integer coefficients, up to sign.
Write ||P||_1 for the sum of absolute coefficients and v2(0)=infinity.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|The complete coefficient identity]]
gives O_(t_k)=b(k)+3, v3(alpha_k)=-b(k), alpha_k odd at two, and

    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k.

Let k2,k3 be the minimum coefficient valuations of D at two
and three. Set B=2^(-k2)3^(-k3)D, C6=gcd_coeff(B)>0 and P=B/C6,
choosing the positive leading sign. Then B is integral and C6 is
coprime to six. Define Hasse derivatives by
`P^[r](X)=sum_(j>=r) binom(j,r)P_j X^(j-r)`.

The following determinantal-divisor calculation is independent of the heads. Set

    lambda=3^32/2^40, R=Z[1/6], G_ij=lambda^(ij),
    F_r=product_(d=1)^(r-1)(3^(32d)-2^(40d))^(r-d),
    F_0=F_1=1.

**Proved:** the ideal generated over R by the r by r minors of G is
exactly F_r R. In particular F_r is the mandatory six-free divisor of
the coefficients of X^j, for j>=r, in every pencil det(XG+B), B over R.

Here is a full elementary diagonalization. For i>=0 put

    h_i(z)=product_(k=0)^(i-1)(z-lambda^k),
    f_i=h_i(lambda^i)
       =lambda^binom(i,2) product_(d=1)^i(lambda^d-1).

Replacing monomials by the monic h_i is a unit triangular row operation.
The resulting matrix has entries h_i(lambda^j). They are zero for j<i,
and for j>=i their quotient by f_i is the Gaussian binomial

    h_i(lambda^j)/f_i = {j choose i}_lambda.

These quotients are in Z[lambda]: the boundary values are one and

    {j choose i}_lambda
      ={j-1 choose i-1}_lambda+lambda^i {j-1 choose i}_lambda

proves polynomial integrality by induction (or follows by bringing the
two product ratios to a common denominator). The quotient matrix is
upper unit triangular and invertible over R. Thus G is equivalent over
R to diag(f_0,...,f_(N-1)). Also f_i divides f_(i+1) in R. Every r-minor
of this diagonal matrix is divisible by product_(i<r) f_i, and its first
r diagonal entries attain that divisor. Unimodular operations preserve
the minors' ideal, by the minor expansion of a matrix product and its
inverse. Finally product_(i<r) f_i differs from F_r by a unit of R.

For det(XG+B), expand the coefficient of X^j by its j chosen rows and
columns. Each summand is a j-minor of G times a complementary minor of
B, with a sign. It is divisible by F_j, hence by F_r when j>=r.
Multiplication by binomial(j,r) retains that divisibility for the
Hasse derivative. The original Gaussian slope matrix
lambda^binom(a+i+j,2), and its factor 27, differ from G by unit row and
column factors in R, so the same result applies to the actual pencil.
The head constants have only powers of three in their denominators,
as their literal-word identity shows; the displayed fifths in their
summation formula introduce no missing denominator.

Exact matrix equivalence was checked through N=7, and the gcds of all
minors were checked through N=5. These finite checks test the proof;
they are not its source of universality.

## The exact derivative bill and the remaining residual

Write B=C6 P as above, and let g_(N,r) be the full positive coefficient
gcd of P^[r]. Put

    g2=v2(g_(N,r)), g3=v3(g_(N,r)),
    g6=g_(N,r)/(2^g2 3^g3),
    E_(N,r)=C6 g6/F_r.

**Proved:** E_(N,r) is a positive integer. The preceding divisibility
holds for the integer coefficients of B^[r]; F_r is coprime to six,
so it divides their six-free content C6 g6. This also gives

    E_(N,r) divides binom(N,r)_6 F_N/F_r,         (P2)

where the subscript removes factors two and three. At r=0 this residual
is C6. At r=N it is one and the primitive derivative is the constant one.

Let Q=P^[r]/g_(N,r), d=N-r>0, let L_N be the logarithm to base two of
the positive leading coefficient of B, and put

    V_(N,r)=v2(B^[r](xi)),
    J_(N,r)=log2(||Q||_1/lead(Q)).

Whenever the source value is nonzero, exact normalization gives

    v2(Q(xi))-log2||Q||_1
       = V_(N,r)-L_N+g3 log2(3)+log2 F_r+log2 E_(N,r)
           -log2 binom(N,r)-J_(N,r).            (P3)

The binary coefficient gcd cancels between loss of precision and loss
of height. On the cofinal family of L3983, every original real root is in (-3,-1); Rolle's
theorem puts every derivative root in the same interval, and its
positive leading coefficient gives

    d < J_(N,r) < 2d.

In particular the derivatives retain a positive-integer nonvanishing
guard. Put q=2^10/3^8, so lambda=q^(-4). The mandatory divisor is exactly

    log2 F_r=(16 log2(3)/3)(r^3-r)-V_r,
    V_r=-sum_(j=1)^(r-1)(r-j)log2(1-q^(4j)).

It is not an extra source-dependent dividend. Equation (P3) identifies
the residual E, the new source valuation V, and the ternary coefficient
valuation g3 that must be supplied together for a growing-degree repair.
Neither the diagonalization nor (P2) supplies an adequate upper or
lower bound on that residual.

## Finite residuals and scope

Fresh full-content tests at a=1 and N=4,6,10,18 rebuild every derivative
of order 0 through N-1. All have negative gain. The largest observed
residual E at those orders is respectively 5,113,85,1235. In particular
E_(18,1)=5, E_(6,4)=113, and E_(18,16)=1235. The prime 113 is larger
than six and does not divide binom(6,4); residual content need not be
one or have only primes at most N. The evidence also checks the exact
matrix equivalence through N=7 and all minors through N=5.

The first derivative at N=18 deletes the constant coefficient that
prevents content five in L3985. Its gain is still negative after all
gcd factors are divided out. These finite losses do not bound the
growing-degree family. The exact missing input is a simultaneous
cofinal estimate of V_(N,r), g3 and E_(N,r) paying (P3).

Every source evaluation is at the same original X, not a newly selected
finite realizer. The divisor calculation is algebraic and map independent;
the stated price uses multiplier-three coefficients. Negative real roots
give a positive-integer guard where invoked. Their reflected 3x-1 forms
can have positive roots, and no multiplier-five prime-cost formula is
asserted. The actual Delta(s)=9(s-7)/4096 remains zero at seven.
