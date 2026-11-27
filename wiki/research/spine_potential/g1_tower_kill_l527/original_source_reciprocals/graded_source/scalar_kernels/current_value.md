---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/current_value
desc: "Literal valuation matching and the full price of the current-value pencil; one-reset inertia and triangular-grid collapse."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/current_value

These are author arguments and exact finite tests, with no independent review
or L527 solution. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|selected-value problem]] and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/transport|two scalar kernels]] retain the same positive integer source.
The current-value pencil is [[theory/g1_tower/L3351_source_root_cofactors/_index|L3351]],
and its cofinal rational normality is the input already used in
[[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349]]. The construction
below makes their literal binary assignment and complete coefficient price
explicit; it supplies no independent auxiliary direction or cofinal height
estimate.

## The integer border and its full price

For T(x)=(3x+1)/2 on odd x and x/2 on even x, keep one positive integer
starting value x0 and C=x0+1. Let F=sum c_k z^k record every even letter:
a complete block of r evens after E prior evens and k odds contributes
c_k=2^E(2^r-1). Use c_k=0 when no even occurs there. Then F(2/3)=-C
two-adically. H1 means a divergent positive orbit whose checkpoint depths
tend to infinity along present-dominated times, as defined by
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. Put

    a_k=-[z^k](F+C)/(3z-2),
    2a_0=C+c_0, 2a_k=3a_(k-1)+c_k.

Each a_k is a positive integer. For n>=1 let J_n(X) be the determinant of
the following integer matrix, with indices 0,...,n-1:

    B_00=X+c_0,
    B_0j=c_j (j>0), B_i0=2c_i (i>0),
    B_ij=2c_(i+j)-3c_(i+j-1) (i,j>0).

Then J_n(X)=A_n X+B_n is affine and

    J_n(C)=2^(2n-1) det(a_(i+j))_(0<=i,j<n).             (1)

Here B_n as a scalar denotes the constant coefficient, distinguished from
the displayed matrix by its indices. To prove (1), set

    M_k(X)=3^k X+sum_(l=0..k)2^l 3^(k-l)c_l.

The matrix M_(i+j)(X) has rank-one X part. On its rows subtract three times
the preceding original row, then do the same on columns. Its entries become
X+c_0 at the corner, 2^j c_j on the top, 2^i c_i on the left, and
2^(i+j-1)(2c_(i+j)-3c_(i+j-1)) inside. Factoring 2^(i-1) from row i>0
and 2^j from column j>0 removes 2^((n-1)^2) and gives the displayed border.
At X=C, M_k(C)=2^(k+1)a_k, so the original determinant is
2^(n^2)det(a_(i+j)), proving (1). In L3351's notation W_k=2a_k;
thus J_n=2^(n-1)det(W_(i+j)). This is exactly its existing pencil.

At odd ordinal k, after its complete even block, let E(k) count all evens
and d(k) be the ensuing odd-run depth. The literal identity gives

    a_k=2^(E(k)-1)(x+1), w_k=v2(a_k)=E(k)+d(k)-1.      (2)

At an ordinary odd-run exit there is a new full even block before the next
odd letter; no shallow resets are dropped. Define the exact assignment cost

    mu_n=min_permutations pi sum_(i=0..n-1) w_(i+pi(i)).

Every determinant term has valuation at least mu_n, so (1) gives
v2(J_n(C))>=2n-1+mu_n. This conclusion permits a zero determinant; it is
not a nonvanishing claim. Integer dual potentials u_i,v_j with
u_i+v_j<=w_(i+j) and sum u+sum v=mu_n give a useful exact equality test:
the leading matrix modulo two has entry one precisely at equality edges.
All residual units in (2) are odd. If that binary matrix is invertible,
v2(det(a_(i+j)))=mu_n, independently of the unknown odd banks. If it is
singular, further cancellation remains possible and must be accounted for.

Let g_n=gcd(A_n,B_n)>0 for a nonzero pencil and p_n=J_n/g_n. Its guaranteed
precision and complete primitive norm are

    e_n=2n-1+mu_n-v2(g_n),
    H_n=(|A_n|+|B_n|)/g_n.

Consequently the exact guaranteed gain is

    G_n=e_n-log2(H_n)
       =2n-1+mu_n-log2(|A_n|+|B_n|)+log2 odd(g_n).     (3)

The binary coefficient content cancels from the gain. It cannot be divided
from the norm while leaving the old precision intact. A nonzero value at
the SAME ordinary C satisfies 2^e_n<=|p_n(C)|<=(C+1)H_n when e_n>=0.
Unbounded G_n along nonzero-value orders would contradict this inequality.

There is also an exact direct-value refinement. A complete literal prefix
through time t determines C modulo 2^t. Evaluating the primitive p_n at
that residue certifies its value modulo 2^t (and may certify additional
bits from v2 of its leading coefficient). A nonzero residue has the exact
indicated valuation; a zero residue supplies only a lower bound. This is
independent evaluated precision, not additional formal contact.

## What nonvanishing is already available

H1 supplies arbitrarily long exact zero strings in F, and infinitely many
nonzero coefficients. A rational power series over Q obeys a fixed finite
forward recurrence after its numerator degree. A zero block at least as long
as that recurrence would force every later coefficient to vanish. Thus F,
and hence (F+C)/(3z-2), are nonrational over Q.

The [[theory/g1_tower/L3346_linear_complexity_jump_escape/_index|finite complexity-jump argument]] applies over Q as well. Bounded
recurrence length would give nested nonempty affine solution spaces in a
fixed finite-dimensional rational vector space; their dimensions eventually
stabilize, giving one recurrence for the whole sequence. Complexity therefore
has unbounded jump values, at which its leading Hankel matrix is nonsingular.
Thus J_n(C)!=0 at cofinally many n. This is the rational normality already
used by L3349, applied to its current-value sequence. It neither requires
nonrational reduction modulo three nor proves a useful norm at those orders.
Normal orders of a different formal graded module cannot be substituted.

For a primitive affine polynomial aX+b, a positive integer root exists exactly
when |a|=1 and ab<0. If 3 divides the fixed C, b prime to three is another
sufficient nonroot test. These elementary tests do not pay H_n. The full
actual-H1 assertion that (3) is unbounded along nonzero-value orders would
imply L527 and follows vacuously from L527. It is target-equivalent in this
sense, not a strictly weaker referee-certified keystone.

## Positivity and sparse-row compression fail precisely

The positive a_k are not a positive moment sequence. More strongly, one
literal unit-even reset can give arbitrarily large negative index. Let s>=1,
n=s+1, choose a positive odd m with

    3^s m=-1 modulo 2^(2s+2), C=2^s m, x_0=C-1.

The ordinary positive orbit begins with s odd steps, exactly one even step,
and at least 2s+1 further odd steps. Through ordinal 2s the sole source
coefficient is c_s=1. The border and Hankel determinant are exactly

    J_n(X)=(-1)^(n(n-1)/2)(3^s X+2^s),
    det(a_(i+j))=(-1)^(n(n-1)/2)(3^s m+1)/2^(s+1).

The real symmetric Hankel matrix has floor(n/2) negative eigenvalues. Indeed,
up to positive diagonal scaling it is U plus a positive rank-one matrix,
where U_ij=1_(i+j>=s). Let J be the antidiagonal identity and V the upper
triangular matrix of ones. Then U=JV. The finite binomial square root W of
V has W^t J W=U, so U has the inertia of J. Increasing the nonnegative
rank-one coefficient never makes the displayed determinant zero, hence
preserves this inertia. This proves failure of a negative-index bound by
reset count. The seeds vary with s; this is no ordinary infinite H1 example.

Long source gaps do not make nonlinear contact rows sparse. For a>=4 take
reset sets A={10a^2+ai:0<=i<=2a} and
B={20a^2+(a+1)j:0<=j<a}. All gaps in their union are at least a, but A+B
contains every integer from 30a^2+a(a-1) to 32a^2-1. Write an integer in
the offset interval as aq+r, 0<=r<a, and choose j=r,i=q-r. Literal positive
unit-reset coefficients on these supports make F^2 nonzero throughout that
interval. Increasing separated blocks give arbitrarily long such tests.
No fixed ordinary source for the resulting infinite word is asserted. The
counterexample rules out compression based only on reset counts and gap
lengths; it does not rule out a signed or arithmetic compression theorem.

## Reset-aligned minors and their tested repair

The border construction extends to equal-sized index sets I,J. The raw affine
polynomial det(M_(i+j)(X)) has source-value precision at least

    sum I+sum J+n+min_pi sum_i w_(I_i+J_pi(i)).          (4)

Divide its FULL affine coefficient gcd and debit its binary part exactly as
in (3). This construction uses the complete original prefix in every entry.

A tempting sparse selection has one reset per row. Take consecutive columns
0,...,n-1, a first row a_(t0+j) with no internal reset, and rows i>0 with
exactly one deposit in their interval, at ordinal t_i+i. Then subtracting
(3/2) times column j-1 from column j, from right to left, proves

    det(a_(t_i+j))=a_t0 product_(i=1..n-1)(c_(t_i+i)/2). (5)

All later reset factors are source-independent scalars. Complete primitive
division therefore leaves precisely the affine polynomial of ONE original
prefix at t0, at every matrix size satisfying these hypotheses. It gives no
new gain over that prefix. If t0 stays fixed, its geometric run has finite
length; if t0 moves, its entire original-prefix price stays present. One may
not pin t0=0 and omit early resets: that row need not be geometric.

The exact tests use unit ramps d_i=i+2, binary ramps
d_i=i+2+popcount(i), and mixed gaps r_i=1+(i mod3), d_i=i+2. They verify
(5) in 54 grids of sizes 4,6,8, with reset starting indices 10,15,20,
including a held earlier geometric first row. The repair retains the complete
ordinal-zero row, and then splits columns into two separated consecutive
blocks to create additional reset crossings. Of 27 complete-prefix and 270
two-block cases, respectively 27 and 18 have nonzero polynomial determinants.
All 45 have exact negative primitive margins, verified by integer comparison
of the norm with 2 to the exact evaluated order. This is a failure of those
finite selections, not of every multi-reset minor or every cofinal supplier.

## Finite matching profiles and the remaining estimate

The consecutive-border checks use n<=80 on the three ramp families above,
the three-ramp d_i=3i+3 with unit resets, and the periodic control d_i=3.
There are 282 nonzero pencils, with full gcd, exact assignment duals, binary
initial-matrix tests, and source residues certified to 4096 bits. Zero
residues are labelled lower bounds. No optimum or asymptotic rate is inferred.
For example, at n=60 on the binary ramp the primitive coefficients are

    a=-5802534513590910449671588127348988844835441,
    b=-13605230415257831740019599990226232748401849.

The matching lower order is 130; the complete word gives exact order 132.
The coefficient norm exceeds 2^132, so this escaping positive-source pencil
has negative gain even after the extra cancellation. At n=70 on the
three-ramp, matching is exact at order150 and the measured gain is above35
bits. The latter is a prescribed-source calibration, not an arbitrary-H1
bound. The basic bound 2n-1 alone would wrongly discard most of the usable
precision after primitive division; the literal assignment repairs that loss.

The remaining problem is a joint bound on the signed determinant coefficient
norm and its COMPLETE odd content relative to the exact literal matching
cost, at cofinally many nonzero current-value normal orders. Qualitative
normality, large binary content, positive entries and more triangular reset
rows supply none of this bound. The sparse one-reset repair is decisively
closed by (5). A useful successor must control nontriangular reset-incidence
cycles while paying the full prefix, or supply a different source-conditioned
cofactor inequality. The two-block first test does not establish such control.

The algebraic determinant identities work for odd multiplier p by replacing
3 with p and c by eta*c. Exact positive 3x-1 and 5x+1 cycles retain their
original roots: at n=3, seed10 has primitive X-9 and seed8 has X-25,
respectively. Actual 3x+1 seed7 retains X-8 at a later captured order, in
agreement with Delta(M)=9(M-7)/4096. The same-source integrality is used in
(1)-(4); formal schedules and their changing finite realizers never replace
that hypothesis. The needed gain theorem must use the full tending-pd
condition, not just the weaker long-zero consequence used for rationality.

**Current verification record.** The determinant reductions, valuation
assignment certificate, one-reset inertia and triangular-grid collapse are
author arguments. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|exact evidence]] regenerates
the stated finite profiles and witnesses. Negative finite margins do not
refute a cofinal supplier, and no claim tier is changed.
