---
name: theory/g1_tower/L3166_binary_h1_content_norm/_proof
desc: |
  Recursive binary construction, exact coefficient content, full norm estimates, and the remaining arithmetic-content rate.
tags: []
sources: []
created: 2026-10-26T12:10:00Z
updated: 2026-10-26T12:10:00Z
---

# theory/g1_tower/L3166_binary_h1_content_norm/_proof

***

These are author-derived arguments. They do not prove L527 or construct an
integer counterexample. The object below is one formal H1 word, with its one
compatible dyadic bank. Neither a real value of a series nor a collection of
finite integer realizers is identified with a positive integer realizing the
whole word.

## Purpose and exact scope

The all-H1 transfer of a three-phase determinant argument cannot simply assume
the three-phase cubic common power of 3. We construct a nonperiodic
bounded-increment H1 tape on which the natural bank Hankel family has exactly
quadratic 3-content at EVERY order. An explicit convex reweighting repairs
nonvanishing and admits an all-order ordinary norm calculation, but its entire
3-content is zero. Thus the repair needs a quantified contribution from primes
at least 5, or a different selection mechanism. Neither needed contribution is
ruled out by the construction. Arbitrary shifts and sample sets are not covered
by the content assertion.

This addresses the attempted all-H1 transfer, not the separate L1467 family.
The fixed word is not itself the pillar. No logical weakness or keystone
standing is asserted for its remaining arithmetic problem.

## A recursive binary sequence with two nonsingular Hankel families

Construct beta_j in {0,1}, j>=1, so that for every m>=1 both matrices

    H_m = (beta_(i+j+1))_(0<=i,j<m),
    K_m = (2 beta_(i+j+2)-1)_(0<=i,j<m)

are nonsingular over F_3. This is an infinite elementary construction, not an
extrapolation of the finite evidence. Having chosen through beta_(2m-2), first
choose beta_(2m-1). The determinant of H_m is affine in this last entry with
nonzero coefficient det H_(m-1). At most one of 0,1 is forbidden. Next choose
beta_(2m); the determinant of K_m is affine in 2 beta_(2m)-1 with nonzero
coefficient det K_(m-1). The possible values -1 and 1 are distinct in F_3, so
at least one works. Empty determinants equal one. Choose zero whenever both
choices work to make the construction deterministic. In particular beta_1=1.

The sequence is not eventually periodic. An eventually periodic sequence over
a field satisfies an eventual linear recurrence of fixed length. Its infinite
Hankel matrix has finite rank, including the finite initial segment. This
contradicts the nonsingularity of H_m at every order.

Set b_0=0 and b_j=1-beta_j for j>=1, and prescribe

    d_j=4j+5+b_j,       g_j=1.                              (1)

All depth increments are between 3 and 5. The initial increment is 4.

## H1, divergence of the word multiplier, and the original bank

Let c_j be the successive anchors of 1^d_0 0 1^d_1 0 ... . Their score
differences are

    B_(c_(j+1))-B_(c_j)=3(d_(j+1)-d_j)-2(d_j+1).

This is zero at j=0 and negative thereafter. The scores tend to minus
infinity, so all anchors are pd, all future maxima are attained, and the next
anchor supplies the clearance at the preceding exit:

    Q_j=3d_(j+1)-2 -> infinity.

Within an odd run the score decreases by 5 per step; its minimum pd depth is
ceil(Q_j/5). Hence the full time word satisfies H1 in the tending sense. Gap
points are not pd. Its homogeneous prefix multiplier tends to infinity since
each complete run-and-gap multiplies it by (3/2)^d_j/2, and an intermediate
even step loses at most a factor two. These are statements about the word;
they are not an assertion of a positive integer orbit. The word also lies in
L1454's nondecreasing bounded-increment class, so fixed-size skipped-anchor
concentration does not cover it.

Use the original odd bank X at the first anchor, whose state is 2^5 X-1.
Put

    S_0=T_0=E_0=0,
    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+1+d_(j+1),
    E_(j+1)=3^d_j E_j+2^T_j,
    B_j=sum_(0<=l<j)b_l.

Then

    S_j=2j^2+3j+B_j,       T_j-S_j=5j+b_j,
    m_j(X)=(3^S_j X+E_j)/2^T_j,
    rho=-sum_(j>=0) 2^T_j/3^S_(j+1).                     (2)

The last series converges in Q_2. Its summands have distinct increasing
valuations, so rho is odd and v2(X+E_j/3^S_j) at X=rho is exactly T_j.
Only under the additional hypothesis of a single integer realizer do we
identify that bank with rho.

## Exact quadratic 3-content of the natural bank determinant

Let q=3/2 and

    v_j(X)=(3^S_j X+E_j)/2^S_j,
    D_n(X)=det(v_(i+j)(X))_(0<=i,j<n).                   (3)

Its coefficients lie in Z[1/2]. The 3-content means the minimum 3-adic
valuation of its nonzero coefficients, equivalently the valuation of the
integer coefficient gcd after clearing the dyadic denominators. For every
n>=2 it is EXACTLY

    e_n=4(n-2)^2+5(n-2).                                (4)

Here is the proof, retaining all coefficient effects. The recurrence is

    v_(j+1)=q^d_j v_j+2^(j-5).

Write c=2^(-6), v_j=c 2^j+t_j. Then t_0=X-c and, for j>=1,
t_j=q^d_(j-1) v_(j-1). Its coefficient valuation is

    nu_3(t_0)=0,
    nu_3(t_j)=4j+1+b_(j-1) >=4j+1  (j>=1).            (5)

Indeed v_0=X has a unit coefficient, while v_j mod 3 equals c 2^j for j>=1.
The matrix C_(ij)=c 2^(i+j) has rank one. Expanding det(C+T) therefore gives
det T plus terms with one C entry and an (n-1)-minor of T; terms with more
than one C cancel identically.

In a term with C at (r,s), the remaining indices have total sum
n(n-1)-r-s. If its T product uses t_0 at (0,0), (5) gives valuation at least

    4[n(n-1)-r-s]+n-2.

Its minimum is e_n, possible only for r=s=n-1. Omitting t_0 costs at least
one extra unit; moving C away from (n-1,n-1) costs at least four. The det T
terms have still larger valuation. These statements also cover n=2 with the
empty inner determinant.

Consequently the entire normalized reduction mod 3 at valuation e_n comes
from C_(n-1,n-1), t_0, and the inner rows and columns 1,...,n-2. Their
entry t_(i+j) has base valuation 4i+4j+1. After factoring this by rows and
columns its reduction is a nonzero row and column factor times
beta_(i+j-1): b_(i+j-1)=0 contributes a unit, and b=1 contributes zero.
The inner determinant is H_(n-2), which is nonzero by construction. Thus

    3^(-e_n) D_n(X) mod 3 = u_n (X-c),  u_n != 0.       (6)

Both its constant and linear coefficient attain (4). This proves the exact
content statement for every order. It is not an upper bound on content at any
prime other than 3, nor an estimate for the original L1467 family.

## A convex repair, exact nonvanishing, and zero 3-content

For any positive integer r define

    f_(r,j)=r j(j-1)-b_j,
    w_(r,j)=2^f_(r,j) v_j,
    F_(r,n)(X)=det(w_(r,i+j)(X))_(0<=i,j<n).            (7)

The 2-adic clock at the compatible bank is

    W_(r,j)=v2(w_(r,j)(rho))=r j^2+(5-r)j.             (8)

It is increasing and strictly convex, with second difference 2r. For a
permutation pi the sum of its arguments i+pi(i) is n(n-1). Strict convexity
gives a unique least-valuation term at the reverse permutation, hence

    v2(F_(r,n)(rho))=n W_(r,n-1).                      (9)

This is exact, finite, and independent of periodicity. It keeps the actual
root test: if M is the full integer bank, F_(r,n)(M) is not zero. A root of
the polynomial from a shorter prefix is not thereby rejected as a realizer
of that shorter prefix.

For every r>=1 and n>=2, F_(r,n) has 3-content ZERO. Since r j(j-1) is even,
its multiplier modulo 3 is (-1)^b_j. For j>=1,

    w_(r,j) mod 3 = c 2^j (2 beta_j-1),

while w_(r,0)=X. Only the top left matrix entry contains X mod 3. Its
linear coefficient is, up to nonzero row and column factors, det K_(n-1).
It is nonzero. Clearing the dyadic denominator cannot change this conclusion.

Thus convexity restores a rigorous nonvanishing mechanism but does not restore
the common powers of 3 on this tape. This is one tape for the whole family of
quadratic weights (7), not a separate tape selected for each r or n.

For r>=3 the complete dyadic normalization has an additional exact formula.
The coefficient clock is

    Z_j=f_(r,j)-S_j=(r-2)j^2-(r+3)j-B_(j+1).

Its second difference is 2(r-2)-(b_(j+1)-b_j)>0. Every entry has both
coefficients of valuation at least Z_j, and its X coefficient has exactly
that valuation. The leading coefficient determinant therefore has a unique
least-valuation reverse permutation. The coefficient valuation of F_(r,n)
is exactly n Z_(n-1), also when it is negative in Z[1/2]. Consequently

    V_(r,n)=n T_(n-1)                    (r>=3).        (9a)

Increasing r adds no primitive precision in this range. The actual full odd
content is still retained, since it affects height but not (9a).

## Complete ordinary norm, uniformly in the binary perturbation

For r>=2 this family also admits a two-sided all-order norm estimate. Set

    a=log2(3/2),
    h_j=f_(r,j)+a S_j,
    L_(r,n)=sum_(i=0..n-1) h_(2i).

The coefficient of X in w_(r,j) is A_j=2^h_j, and
w_(r,j)=A_j(X+u_j), where u_j=E_j/3^S_j. The increment formula gives
u_1=1/243 and

    (u_(j+2)-u_(j+1))/(u_(j+1)-u_j)
       =2(2/3)^d_(j+1) <=64/243.

Hence 0<=u_j<=1/179. The second difference of h satisfies

    h_(j+1)-2h_j+h_(j-1)
      =2r+4a-b_(j+1)+(2+a)b_j-(1+a)b_(j-1)
      >=2r-2+3a >=2+3a.                               (10)

Normalize the real symmetric matrix (A_(i+j)) by its positive diagonal
square roots. Its diagonal is one, and discrete convexity gives the
off-diagonal bound

    A_(i+j)/sqrt(A_(2i) A_(2j))
       <=2^(-(2+3a)(i-j)^2/2).

Put t=2^(-(2+3a)/2); t^2=2/27<4/49, so t<2/7. Each off-diagonal row
sum is smaller than 2t/(1-t^3)<196/335<3/5, using k^2>=1+3(k-1).
The real symmetric normalized matrix has all eigenvalues between 2/5 and
8/5. In particular its determinant is positive, and the coefficient of X^n
in F_(r,n) is at least (2/5)^n 2^L_(r,n).

For the full coefficient 1-norm, use the determinant expansion, the bound on
u_j, and the product of row sums as an upper bound on the permanent of the
normalized positive matrix. This gives

    3^(-n) 2^L_(r,n) <= ||F_(r,n)||_1 <= 2^n 2^L_(r,n). (11)

The upper estimate uses (180/179)(8/5)<2. Thus (11) bounds both the leading
coefficient and the FULL polynomial norm; a sign estimate alone is not being
used as a norm bound. It also proves degree exactly n for r>=2. No uniform
all-order norm conclusion is claimed here for r=1; that member is only part
of the finite diagnostics.

## Full primitive accounting and the exact missing rate

Let 2^h clear F_(r,n)'s denominators minimally, let G_(r,n) be the complete
integer coefficient gcd, let C_(r,n) be its odd part, and put
P_(r,n)=2^h F_(r,n)/G_(r,n). The odd number C_(r,n) is coprime to 3 by the
preceding proof. For r>=2 its degree is n. Define V_(r,n) by the exact
evaluation at rho. Then

    V_(r,n)=n W_(r,n-1)+h-v2(G_(r,n)),
    V_(r,n)-log2||P_(r,n)||_1
       =n W_(r,n-1)-log2||F_(r,n)||_1+log2 C_(r,n).  (12)

No dyadic denominator or common dyadic factor has been counted as a dividend.
From (2), (7), and (11), for each fixed r>=2,

    V_(r,n)-log2||P_(r,n)||_1
       =log2 C_(r,n)-[(r+8log2(3/2))/3] n^3+O_r(n^2). (13)

More sharply, the exact nonasymptotic defect is nW_(r,n-1)-L_(r,n),
with norm error between -n log2(3) and n. Equation (13) therefore leaves a
specific arithmetic question: can the complete content from primes >=5
compensate this cubic deficit along a cofinal family? At r=2 the threshold
is (8/3)log2 3-2, about 2.2265666686. Increasing fixed r increases this
deficit by (r-2)/3 and never adds any 3-content. A negative finite margin,
or the lack of 3-content, does not bound the remaining odd content.

If the positive integer M realizes the tape, (9) yields the honest bound

    2^V_(r,n) <= |P_(r,n)(M)| <= M^n ||P_(r,n)||_1.

Cofinal unbounded normalized margins would exclude that one tape. The required
all-prime rate and all-H1 choice of certificates are both still open. A
successful result on this tape would not by itself settle L527.

## First tests and the repair's failure point

nonperiodic_content.py constructs the binary sequence by finite field
determinants, recomputes all reset coefficients, constructs full rational
polynomials, checks their values against independent matrix determinants at
0,1,-1,2, divides the full coefficient gcd, and checks (9) at an independently
summed compatible dyadic residue. For n=2,...,14 it checks the exact formula
(4), the zero 3-content for r=1,2,3, and (11) for r=2,3. These are finite
author checks of the algebra; the proofs above carry the all-order claims.

For r=2 selected finite (V,H) pairs, with H=bit_length(||P||_1), are
(21,23), (173,241), (1264,2084), (4049,7169), (6312,11429) at
n=2,4,8,12,14. The odd content is one in every tested weighted case. The
natural family has no odd content beyond 3^e_n in those tests. Neither
observation is claimed at untested orders.

The common-divisor first test also ran. The tempting assertion that the
primitive leading and constant coefficients are always coprime is false:
their gcd is 85 at n=4,r=2. Even adding the linear coefficient leaves a gcd
of 5 there, although the full primitive coefficient gcd is one. Thus this
repair needs the actual polynomial pencil modulo each prime, not just two or
three favored coefficients. No all-order common-divisor rate is supplied by
these examples. A prime divides the full content precisely when the cleared
polynomial determinant vanishes identically over that prime field; point
tests in a field smaller than the polynomial degree are not a substitute.

The attempted repair succeeds at nonperiodic nonvanishing and ordinary size,
but stops at the exact rate (12)-(13). Its first test does not support a
useful finite margin; it does not disprove a cofinal supplier. A credible
next arithmetic tool is the common-divisor criterion for the actual polynomial
pencil, via its maximal minors or neighboring polynomial resultants, with
the known prime factors removed. Such a tool must bound or supply all primes
at least 5, not recycle the three-phase 3-adic divisor. Arbitrary sample
selection and higher-degree aligned lattices remain outside this obstruction.

## Controls and remaining duties

The recurrence and unique least-valuation proof are not special to the plus
sign. For multiplier a and offset eta, use y=(a-2)x+eta; the bank recurrence
is 2^(g+d')m'=a^d m+eta(2^g-1). Constant-bank cycles
(a,eta,d,g)=(3,1,1,1), (3,-1,2,1), (5,1,2,3) have M=1.
Convex reweighting of those cycles must retain 2^V<=||P||_1. For the last
cycle the state filter is 2^d M congruent to 1 modulo 3. These controls do
not meet (1), and no hypothetical content theorem is applied to them.
The original-seed fixture Delta(s)=9(s-7)/4096 still has its admissible
positive root s=7; in bank coordinates that first bank is M=1.

The explicit weighted tests at n=2,3,5,8 and r=1,2 on all three cycles
retain their exact evaluation valuations and the integer ceilings. The
unweighted cyclic evaluations vanish, so the distinction is discriminating.
The seed-seven affine form was recomputed from the actual parity prefix and
the carry annihilator, rather than checked only by substituting in its stated
formula. The diagnostic also checks (9a); its final check count is reported
by its executable output.
The shared evidence recomputes these inputs and checks; saved success output is not used as a premise.

No new source theorem, asymptotic odd-content estimate, independent review,
or positive integer realizer is asserted here. The full whole-target sketch
keeps the missing supplier separate from these scoped constructions.

## Adaptive clocks and their unavoidable ordinary cost


There is also an exact obstruction to paying for the construction just by
changing its artificial clock. On the binary tape (1)-(2) of
this proof, let Z be ANY strictly convex integer
coefficient clock and take W=T+Z. The clock T is strictly convex on this
tape, so both required convexities hold. All original coordinates remain
fixed; Z may depend on the entire prefix and on n.

Put Delta_Z=sum_i Z_(2i)-n Z_(n-1). Subtract j(j-1)/2 from Z_j. Its second
differences are nonnegative, so Jensen's inequality for the resulting
discrete convex sequence gives the exact lower bound

    Delta_Z>=n(n^2-1)/6.                              (U5)

Equality is achieved by Z_j=j(j-1)/2 plus any affine function. Affine
changes of Z only multiply the determinant by an overall dyadic scalar;
they do not change its primitive polynomial.

Here S has second differences at least three. The real logarithm of the
leading entry is h_j=Z_j+(log2 3)S_j, with second difference at least
1+3log2 3. The same positive diagonal normalization used in (10)-(11)
therefore proves, with C_Z the full odd coefficient content,

    log2||P_W||_1
      =(log2 3) sum_i S_(2i)+Delta_Z-log2 C_Z+O(n),     (U6)

where the error is explicitly between -n log2 3 and n, independently of
the chosen Z. This identity includes the FULL dyadic coefficient content
n Z_(n-1). Since V_W=nT_(n-1), (U5)-(U6) give

    V_W-log2||P_W||_1
      <=log2 C_Z-[(8/3)log2 3-11/6]n^3+O(n^2).        (U7)

The constants in this upper bound are uniform over Z. Its leading deficit is
about 2.3932333353 per n^3. The least clock attains this cost up to the
displayed quadratic and linear terms. An adaptive clock in this class cannot
remove the arithmetic-content obligation. Unlike the special weights (7), an
arbitrary Z can have 3-content; it is included in C_Z and is not bounded here.
This is a bound on the required arithmetic contribution, not a bound on that
contribution itself. Choosing different reset samples, leaving the
coefficient-convex class, or using a different polynomial combination remains
outside this conclusion.

The first test checks the least clock and a piecewise quadratic extra clock
at n=2,4,6,8,10,12. Their primitive precisions are identical at each order.
At n=12 the two (V,H) pairs are (4044,7449) and (4044,7735), while Delta_Z
is 286 and 572. The least clock's odd content is one at all tested orders;
the extra clock has content three at n=6, so it would be incorrect to carry
the zero-3-content statement from (7) into this larger class. No untested
odd-content rate is inferred. The shared adaptive-clock check recomputes these finite cases.
