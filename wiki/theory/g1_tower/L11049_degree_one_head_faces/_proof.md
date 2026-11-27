---
name: theory/g1_tower/L11049_degree_one_head_faces/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11049_degree_one_head_faces/_proof

[[theory/g1_tower/L11049_degree_one_head_faces/_index|Claim and standing]].



Write, with the paired forcing and constants from [[theory/g1_tower/L11045_complete_paired_forcing/_index|L11045]],

    H_k(X)=27X+35+c h_(2k),
    d_k=c qbar^binom(k,2) g_k,
    e_k=d_k-d_(k+1),
    D_(N,a)(X)=det(H_(a+i+j)(X))_(0<=i,j<N), a>=1.

Here H_(k+1)-H_k=d_k. The coefficient of X in the matrix has rank
one, so D has degree at most one. In the former U determinant, this
operation is equivalently the entrywise multiplier Q^(-ij), followed
by invertible rational row and column factors. The multiplier is NOT
itself a row/column equivalence: it changes the determinant and its
arithmetic price. Full clearing and content must therefore be recomputed.

Let A_(N,a) and B_(N,a) be the linear and constant coefficients of D.
Subtracting successive rows and columns, in decreasing index order, gives
the exact cofactor identity

    A_(N,a)=27(-1)^(N-1) det(e_(a+i+j))_(0<=i,j<N-1).       (P1)

Both the root guard and the complete prime faces can be proved for every
order. They are not extrapolations from the finite table.

## An elementary real root guard at every order

All sums in this subsection are real. Put z=a1, the largest of the four
paired nodes in L11045, and

    ell=r(c1+c0(1+z0)), u=c1(1+r z1), delta=1/100.

The explicit rational constants satisfy

    0<ell z^k <= g_k <= u z^k,
    (u/ell)z < delta,
    Q[ell(1-delta)/u]^2 >100.                              (P2)

Indeed c0 a0^k+c1 a1^k is positive and alpha+beta t_k lies in {r,1}.
Multiplying this positive difference by r bounds it from below; then
c0 a0^k>=c0 a1^k and c0 z0 a2^k>=c0 z0 a1^k give the stated ell.
For the upper bound, drop the negative terms and use a3<=a1.
Numerically
ell is about10.4154, u about26.9368 and z about0.000189908; all checks
of (P2) use rational inequalities, not these decimals.

Set R_k=sum_(j>=k)d_j and L=35+sum_(j>=0)d_j. Then
35<L<64 and H_k(X)=27X+L-R_k. From (P2),

    d_(k+1)/d_k < delta,
    c ell z^k Q^(-binom(k,2)) <= R_k
        <= c u/(1-delta) z^k Q^(-binom(k,2)),
    c ell(1-delta) z^k Q^(-binom(k,2)) <= e_k
        <= c u z^k Q^(-binom(k,2)).                        (P3)

Consequently both R and e are positive, and their adjacent log-concavity
ratios exceed100. Also R_1<1 and

    R_(k+1)/e_k < delta/(1-delta)^2 <1/98.                 (P4)

The determinant estimate used here is elementary. If a positive sequence
t has t_k^2/(t_(k-1)t_(k+1))>100, reverse the columns of its n by n
Hankel matrix starting at a. Its central index is b=a+n-1. A supporting
logarithmic slope s at b gives

    t_(b+j)/t_b <= s^j 100^(-j^2/2).

Scale row i by s^(-i) and column j by s^j, and divide each entry by
t_b. The diagonal is one and the off-diagonal absolute row sum is less
than

    2 sum_(j>=1)100^(-j^2/2) <200/999<1/4.

Thus the determinant is positive, lies between (3/4)^n and (5/4)^n,
and cannot pass through zero in I+tE, 0<=t<=1. Restoring the reversed
columns shows that det(t_(a+i+j)) has sign (-1)^(n(n-1)/2) and absolute
value between (3/4)^n t_b^n and (5/4)^n t_b^n. This argument does not
require the rescaled reversed matrix to be symmetric.

Apply this estimate to e in (P1) and to R. It proves A is nonzero.
Evaluating D at X=-L/27 gives

    D(X)=A(X+L/27)+(-1)^N det(R_(a+i+j)).                 (P5)

For N>=2 and b=a+N-2, the unique root x* therefore satisfies

    |x*+L/27|
      < (5/108) R_(b+1) [(5/3)R_(b+1)/e_b]^(N-1)
      <5/108.

Since L>35, x* is strictly negative. For N=1 this is immediate from
H_a. After its leading sign is chosen positive, EVERY D_(N,a) and its
primitive integer polynomial have positive constant and linear
coefficients. This supplies a full real guard, including all positive
integer sources, independently of whether the literal word has one.

The real L is never substituted for the two-adic source xi. Equation
(P5) is used only to locate the polynomial's real root and estimate its
ordinary coefficient size.

## Exact binary and ternary faces of the complete original polynomial

For Thue-Morse, E_(2k-1)=k and E_(2k)=k+epsilon_k. Directly from the
complete deposits, define

    nu(k)=11+20k^2+67k+epsilon_k,
    beta(k)=16k^2+37k.

Then v2(d_k)=v2(e_k)=nu(k), and the two-adic tail R_k^(2) has the
same valuation. The second differences of nu are at least38. In any
Hankel determinant of these sequences, the reversal permutation is the
unique least-valued term: the indices have fixed sum, and strict convexity
makes their equal choice the unique minimum. Hence no cancellation can
alter the two-adic valuation of either determinant in (P1) or D(xi).

The complete source is in Z_2 and is odd: c has binary valuation11,
every f_j has odd denominator and nonnegative valuation, and 35 and27 are odd.
All real sums used for root bounds are separate from these two-adic sums.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/source|literal source calculation]]
retains the original seed and every shallow letter; it asserts no positive
integer realization and no arbitrary-H1 word selector.

The literal source xi is odd. With

    t_(N,a)=(N-1)nu(a+N-2),

we obtain

    v2(A)=v2(B)=t_(N,a),
    v2(D(xi))=N nu(a+N-1).                               (P6)

For the constant coefficient's equality, D(xi)=A xi+B has valuation
strictly larger than A, so the oddness of xi forces the stated valuation
of B. This is a calculation at the same formal source, not at independent
finite realizers.

Every H_k(0) lies in Z[1/3]. The apparent denominator5 in f_j cancels:
the numerator -51*3^(3j+15)+56*2^(5j+25) is divisible by5.
For k>=1 the last deposit in H_k is the unique term with largest
ternary denominator, giving

    v3(H_k(0))=-beta(k), v3(e_k)=-beta(k+2).

The identity permutation is now the unique least-valued term, by the
strict rearrangement inequality for the quadratic beta. Thus, if

    s_(N,a)=sum_(i=0..N-1) beta(a+2i),

then

    v3(B)=-s_(N,a),
    v3(A)=3-s_(N,a)+beta(a).                              (P7)

The pair

    (Ahat,Bhat)=3^s (A,B)/2^t

is integral, and C_(N,a)=gcd(Ahat,Bhat)>0 is coprime to6. The full
primitive polynomial is its signed quotient by C. In particular its
constant coefficient is a ternary unit and its linear coefficient has
ternary valuation beta(a)+3. ALL other common content is retained in C;
there is no claim that C is always one.

The exact source valuation after complete primitive division is

    V_(N,a)=N nu(a+N-1)-(N-1)nu(a+N-2).                   (P8)

At a=1 this simplifies to

    V_(N,1)=60N^2+74N-36
               +N epsilon_N-(N-1)epsilon_(N-1).

This explains why the original degree drops to one while its primitive
source precision drops from a cubic to a quadratic quantity.


At N=1, determinants of size zero are one and t=0; the formulas follow directly from H_a.
