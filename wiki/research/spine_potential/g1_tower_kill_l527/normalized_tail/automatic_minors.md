---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/automatic_minors
desc: |
  An exact column-stability reduction and tested nonunit-tail repair for the Thue mixed-grid constant minor, with its all-order Smith bound open.
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T18:50:39Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/automatic_minors

***

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonperiodic_sources|paired Thue source]]
has no fixed finite additive-shift annihilator of the stated kind.
Recursive minors are a different mechanism. The goal of this calibration
is an all-order subcubic bound on one prime of the original mixed-grid
content. It would not bound other primes or supply the positive-integer
primitive-size estimate needed for L527.

### Exact normalized constant matrix

Put epsilon_m=t_m, beta_m=1+ceil(m/3), q=a/2, with a=3 or 5.
Use w_0=-1 and w_m=q^(beta_m+epsilon_m)w_(m-1)-2^m.
Define H_0=B_0=0 and, for m>=1,

    B_m=q^epsilon_m(H_(m-1)-1)/2, H_m=q^beta_m B_m.

Then H_m=2^(-m)w_m+1. For n>=2, let

    r_i=1+ceil(i/3), R=max_(i<n)r_i, C=n-1,
    e_n=sum_i r_i+binom(n,2)-R-C=floor(2n(n-1)/3),
    M_n(q)=[ (B_(i+3j))   (q^(R-r_i)) ]
           [ (q^(C-j))       q^(R+C)  ].                 (1)

The top-left block is n by n. A one-entry Schur determinant identity
gives the exact equality

    Z_n(q,0)=2^(2n(n-1)) q^e_n det M_n(q).               (2)

Indeed H_(i+3j)=q^(r_i+j)B_(i+3j). Removing the row and column
monomials from det(H_(i+3j)-1) leaves the rank-one subtraction
represented by (1). The powers of two come from w_m=2^m(H_m-1).
At q=a/2 every entry of M_n is a-adically integral. Thus a finite
valuation of its determinant bounds the complete coefficient content
of Z_n by e_n+v_a(det M_n), also after the original-bank substitution.

The leading approximation uses b_0=0 and
b_m=-q^epsilon_m/2 for m>0. Replace B_m by b_m in the top-left
block of M_n and call the matrix D_n. For m>=2,

    B_m-b_m=q^epsilon_m H_(m-1)/2,
    v_a(B_m-b_m)=beta_(m-1)+epsilon_m+epsilon_(m-1).

For m=0,1 the difference is zero. Consequently the correction in
column j of M_n-D_n is divisible by a^(j+1). All border entries
are unchanged.

Let M_n^[h] keep the first h corrected columns of M_n and use the
leading columns of D_n thereafter, with 0<=h<=n. Write kappa(A)
for the largest a-adic Smith exponent of an invertible square matrix A;
equivalently a^kappa A^(-1) is integral with kappa minimal. Then

    kappa(M_n^[h])<=h
       implies M_n and M_n^[h] have the same Smith exponents.  (3)

To prove this, every entry of M_n-M_n^[h] is divisible by a^(h+1).
Multiplication by the inverse of M_n^[h] leaves entries divisible by
a. Therefore M_n is M_n^[h] multiplied by I+aU, with U integral and I+aU
unimodular. This proves (3) at every order, including nonvanishing.

An all-order bound kappa(M_n^[h])<=h for h=ceil(n/3), n>=4,
would give

    v_a(Z_n(a/2,0)) <= e_n+(n+1)ceil(n/3)=O(n^2).        (4)

This particular linear cutoff is a tested candidate, not a theorem.
The n=3 version is false: h=1 and kappa=2. That finite base case
does not affect (4). More generally any proved cutoff h=O(n) with
(3) would give the same quadratic conclusion.

### What the recursive first tests do and do not show

For the pure sign kernel K_n^s=(sigma_(i+3j+s))_(i,j<n), separating
even and odd rows and columns gives

    K_(2n)^0 ~ [ K_n^0  -K_n^1 ]
              [-K_n^0   K_n^2 ],
    det K_(2n)^0=det K_n^0 det(K_n^2-K_n^1).             (5)

This identity is exact over the integers; the row and column permutation
signs agree. It supplies a starting point for recursive minor relations.
It does not close the recursion for M_n's corrected columns.

The leading constant minor is the n-by-n binary matrix A_n with first
n-1 columns 1_(i+3j>0 and epsilon_(i+3j)=0) and final column
1_(r_i=R). It has both rational rank defects and extra defects modulo
3. Its reduction alone cannot bound the higher jets. Exact first tests
give the following separate measurements:

| n | rank_Q A_n | rank_F3 A_n | sum of Smith exponents of M_n(3/2) | largest exponent |
| --- | --- | --- | --- | --- |
| 24 | 22 | 21 | 11 | 7 |
| 48 | 43 | 40 | 29 | 8 |
| 96 | 86 | 79 | 97 | 16 |
| 128 | 122 | 105 | 81 | 13 |

The full determinant valuations add e_n to the fourth column; they
are 379, 1533, 6177, and 10918. These are exact finite upper bounds
on the multiplier-prime content, not an asymptotic inference.

The cutoff condition in (3), with h=ceil(n/3), passes for every
4<=n<=128 at a=3. The displayed exponent 2 at n=3 is retained as
the counterexample to its unrestricted version. The same cutoff passes
the retained multiplier-5 control orders.

A unit-tail Schur proof fails: the last n+1-h columns of M_n^[h]
are already rank deficient modulo 3 at n=9. At n=128 their 86
columns have rank 80 modulo 3. This is a rank defect of the rectangular
tail, separate from the A_n ranks above.

The nonunit repair survives its first test. On 4<=n<=128, these
rectangular tails have full rational rank and every nonzero 3-adic Smith
exponent is at most one. At n=128 the spectrum is eighty zeros and
six ones. Thus multiplication by 3 sends the integral points in each
tested tail's rational column span into its column lattice.
This bounded denominator is unproved at all orders. The multiplier-5
control tails are units at the retained test orders; no transport of a
3-specific spectrum is assumed.

The [evidence](evidence/automatic_minors.py) reconstructs all matrices,
checks the column divisibility and finite Smith certificates, compares
selected sums with independent integer determinants, and checks (5).
The checks use sufficient precision to certify every reported finite
invariant. They do not infer an infinite bound from the table.

### The next arithmetic link

The tested continuation is to prove a uniform saturation bound for the
automatic tail columns, then control the Schur matrix of the first h
corrected columns with the loss of that saturation retained. The unit
version is false; replacing it by a nonunit bound has a distinct test
and remains live. Equation (5) suggests parity block recursions for the
tail module, followed by the explicitly weighted correction in (1).

Neither an all-order tail saturation theorem nor the Schur bound in
(3) is proved. Full rational rank alone would supply neither. Even (4)
would only close this calibration obstruction: it would leave other-prime
content and different orbit-selected families open.

### Connection to selecting useful original-bank polynomials

A constant-minor bound is not itself the target. Its proposed constructive
counterpart is to annihilate the leading tail and retain the resulting
smaller polynomial minors. Restore the original bank by X=-aM in the
moments. Then H_0=-aM, B_0=-2M, and every later H_m and B_m
is affine in this same M. Let U be a rational basis of the left kernel
of the last n+1-h columns of D_n. All its rational denominators are
retained. For an h-element subset J of {h,...,n-1}, form

    Q_(n,J)(M)=det(U M_n(M)[:,J]).                       (6)

An invertible change of basis U multiplies (6) by a nonzero rational
constant, so its primitive integer normalization is basis-independent
up to sign. These are degree-at-most-h polynomials in the original
bank, not restarted forms. A useful choice must still have a certified
nonzero value at rho and an unbounded primitive margin per degree.
Neither condition follows from the constant-matrix Smith bound.
For sign eta, use the source -eta and multiply the upper border column
by eta. This represents H-eta in the Schur identity and transports
the construction under eta changing sign and M changing to -M.

The [complete finite projection test](evidence/projected_minors.py)
examines every indicated J for n=3,6,9,12, retaining full rational
denominators and dividing by the complete coefficient gcd. It evaluates
the resulting primitive polynomial at the compatible bank, at enough
precision to certify each finite nonzero value. The best margins over
the tested J are attained as follows; H is the coefficient 1-norm bit
length, not an approximation to an unproved height rate.

| n | h | number of J tested | best J | V | H |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 2 | {1} | 20 | 17 |
| 6 | 2 | 6 | {2,3} | 126 | 138 |
| 9 | 3 | 20 | {3,4,5} | 369 | 429 |
| 12 | 4 | 70 | {4,5,6,7} | 805 | 985 |

The selection uses the exact ratio 2^V/||P||_1. Every tested margin
at n=6,9,12 is negative, including with the exact norm rather than its
bit length. The n=3 form is 46089M+45715 and supplies only a finite
bound. The sign control preserves norms and valuations; multiplier-5
forms are also recomputed. These finite margins do not refute an
all-order selected supplier.

The route toward arbitrary H1 requires constructing such an annihilator
from an orbit-selected leading tail on the convex clocks, bounding its
ordinary coefficient cost with the full prefix retained, and proving
dyadic nonvanishing and a useful primitive margin for selected projected
minors. Those are separate open links. The automatic tail module is a
test case for the denominator part, not a substitute for the height
and value estimates or for orbit-selected existence. In particular an
all-order constant-content obstruction alone would not move those links.
A positive integer realizer is used only in the final integer ceiling;
none is supplied by these identities or finite tests.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_cosets|joint projected-minor value cosets]]
give a distinct size repair: combine the primitive minors while preserving
their exact first nonzero dyadic value class. At n=6,9,12 on Thue this
produces positive finite margins where every individual minor is negative.
A sparse family of single-column exchanges retains positive certificates
through n=24. The full value kernel and its basis norm are explicit; their
all-order size and orbit-selected control remain open. These combinations
are not changes of the annihilator basis, which cannot alter an individual
primitive minor. Negative individual-minor tests therefore do not close
this joint arithmetic route.
