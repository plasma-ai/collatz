---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/signed_matching
desc: "Full-prime-power scalar admission for matching filters, exact signed repairs and the separate minimum and maximum gaps."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/signed_matching

***

Target: L526 through literal ordinary descent. These are author derivations,
not an independent review, a new tier, or a K claim. The unrestricted
smaller-minimum and smaller-maximum suppliers are target-equivalent. The
restricted source languages below have no established strict strength.
The complementary source-one-preserving approach is in the source-profile route and its affine-floor continuation.

## Complete-source module and scalar admission

Let one positive odd integer cycle satisfy

    3x_i+b=2^e_i x_next, b>0 odd,
    K=length(e), A=sum e_i, D=2^A-3^K>0.

Here b is the forcing, not the block count. Put B_i=sum_(j<i)e_j,
W_i=2^B_i and C_i=W_i*x_i. On vectors use (Yv)_i=v_next with
v_K=2^A*v_0, so Y^K=2^A and (Y-3)C=bW. Let R be the rationals
whose reduced denominators are coprime to the **entire** D.

For any integral vector U, set J=(Y-3)^(-1)bU. Its coordinate
denominators divide D and are equal: recurrence multiplies a residue by
three, a unit modulo D, and adds an integer. Write their common reduced
denominator as delta_J. For every F in R[Y], polynomial division gives

    F(Y)J = F(3)J + b Q(Y)U,  F(Y)-F(3)=(Y-3)Q(Y).

Consequently FJ belongs to R^K if and only if F(3)/delta_J belongs to R.
This is a necessary and sufficient full-prime-power criterion. It needs
neither regularity of U in the whole cyclic algebra, nor squarefree D, nor
an exclusion of primes dividing K. Replacing F by another representative
modulo Y^K-2^A changes F(3) by a multiple of D, so the condition is intrinsic.

If FU is a positive dyadic vector with positive integral successive
exponents f, then (FJ)_i/(FU)_i is the unique rational 3x+b cycle for f.
Its reduced denominators divide D. Since powers of two are units in R,
the target is integral exactly when

    delta_J divides F(3) in R.                         (S)

For positive b,D the literal cycle formula makes the target positive;
integral states are odd because every target exponent is positive.
This proves admission, not literalness, nontriviality or strict rank.

The coefficient hypothesis cannot be dropped. For a prime p|D with p not
dividing b, F=(Y-3)/p has F(3)=0 but FJ=bU/p need not be integral.
The K10 example below has p=13,b=499,U_0=1 and gives this failure exactly.
It is a module counterexample; its output is not asserted to be a positive
literal word. Evaluating a rational filter at three without paying its
coefficient denominators is not a valid admission argument.

## Partial matching and the unmatched-one defect

Assume e is binary. Choose any disjoint matching of adjacent one-letters
and let h_i=1 at the second member of each matched pair, zero otherwise.
Set U_i=W_i*2^h_i. The virtual exponents

    f0_i=e_i+h_next-h_i

belong to {0,1,2}. Let d_i mark an unmatched one: e_i=1 and h_i=h_next=0.
Write V_i=W_i*d_i and L=(Y-3)^(-1)bV. All local cases, including the wrap,
give

    (Y+2)U=6W-2V,
    (Y+2)J=6C-2L,
    5J=6C-bU-2L.                                    (D)

Thus the unmatched ones carry the exact remaining denominator. If delta_L
is the common denominator of L, then

    delta_L=delta_J/gcd(delta_J,5),
    delta_L=D/gcd(D,b*sum_i 3^(K-1-i)*W_i*d_i).

The first equality follows prime by prime from 5[J]=-2[L] in Q^K/R^K;
two is a unit, so multiplication by five removes exactly one factor of
five from a nonintegral class. Also, using the actual source equation,

    delta_J=D/gcd(D,b*sum_i 3^(K-1-i)*W_i*h_i).

These are exact identities, not bounds. A perfect matching has d=0 and
delta_J|5; an empty matching has J=C and delta_J=1. An incomplete
matching can have a large divisor even after the fifth is paid.

The sufficient old filter test F(-2)/5 in R is recovered for a perfect
matching by writing F=(Y+2)Q+5c. For an imperfect matching it leaves
the L term and is insufficient. Criterion (S) handles that term directly.

## Every even one-run, with the maximum rank kept separate

Suppose the source word is primitive, both source letters occur, and every
maximal one-run is even.
Match each one-run in order, so h alternates 0,1 through it and is zero
on all two-runs. Then d=0, f0=0 on Z={i:h_i=1}, and f0=2 elsewhere.
No restriction on the positive lengths of the intervening two-runs is
needed. In particular arbitrarily long even one-runs are allowed.

The exact virtual states are

    j_i=J_i/U_i=(3x_i-b)/5  on Z,
    j_i=(6x_i-b)/5          off Z.

Consider F with a nonnegative degree-<K representative and FU positive
literal. Positive wrap factors preserve this interpretation. Target row
ratios are weighted averages of 1 and4, hence are2 or4. A target-one row
occurs precisely in union_(s in supp F)(Z-s). If |Z|=z, this union must
have size2z because A=2K-2z.

Every source state exceeds b. Indeed x-b evolves by y_next=3y/2+b
at a one and y_next=3y/4 at a two; cyclic inversion has slope less than
one and a positive addition. Put M=max x. A virtual peak is any position
immediately after Z, including inside a long one-run. Then

    peak j_i <= H=(6M-b)/5,
    nonpeak with h_i=0: j_i <= N=(9M+b)/10 < M,
    h_i=1: j_i <= (2M-2b)/5 < N.

The second bound uses a preceding two; the third a following one. At the
preceding target row, a ratio2 has zero-ratio weight2/3 since
2=w+4(1-w). Transport to the current row gives peak weight1/3. A ratio4
has none. Every target state is therefore at most N or

    (H+2N)/3=M.

Primitive source states are distinct under the deterministic odd map.
Equality forces all peak contributions to use its unique maximum and all
other contributions the immediate down-step from that maximum. The support
then consists of two adjacent shifts with coefficient ratio that of Y+2.
Such a filter gives a source rotation. Every other admitted positive
literal filter strictly lowers the maximum. Signed filters have no such
automatic rank law.

The all-two fixed source x=b is excluded from this statement; Z is empty
there. The all-one word cannot be a positive source at b>0. A least
nontrivial ordinary maximum source is a separate choice from a least
minimum or a least block-rank source. These minimalities are not mixed.

## A larger seven-window source language

Let g_j>=2 be consecutive gaps between Z positions and G_r(j) a sum of
r consecutive gaps. An n-position window has r or r+1 zeros, and no two
zeros have separation n, exactly when

    max_j G_r(j) < n < min_j G_(r+1)(j).

The weak inequalities are the window bounds; equality creates a forbidden
endpoint pair. Under the strict inequalities,

    F=(Y^n+2^(2n-2r-1))/3

maps U to dyadic entries. Its two terms differ by a factor of two at every
phase. Disjoint zero events give positive target exponents. Admission
holds if 5 does not divide D, or if n+2r=1 modulo4.

For n=7,r=1 this covers the full language

    g_j<=6 and g_j+g_next>=8 for every j.

Here F=(Y^7+2048)/3 and F(-2)/5=128, so admission is safe at every
prime power of D. Gaps2 flanked by6, and gaps3 flanked by5 or6, extend
the gaps4,5,6 language of L2669. Mixtures of blocks112222 and11112222
are examples whenever the positivity count permits them.

The only positive primitive adjacent-shift exception is K6, word112222:
with at least two zeros positivity forces K>=10; with one zero the positive
possibilities are K5,6. For K6 the ordinary start is221/59, nonintegral.
Thus a globally least nontrivial ordinary maximum source cannot have this
gap shape. This is a least-source shape exclusion, not an exclusion of
every source in the language, because its lower target can leave it.

Exact changed-forcing first test: gap sequence(2,6,6,6), K20,A32,
D808182895, minimal forcing161636579. The primitive target maximum is
11047883491, below source maximum13029692131. Here 5|D and the virtual
cycle has a denominator five, so the test exercises the admission payment.

## Complete positive-cone and two-term barriers

For a partial matching let B={i:f0_i<2} and O=2K-A. A positive filter
has target row ratios in{2,4}; its one-set must be

    union_(s in supp F)(B-s), of size O.               (U)

Normalize one supported shift to zero. Every further shift can only enlarge
the union. This is a necessary condition independent of coefficient sizes,
support size, integrality and rank.

For the complete source words

    E29=(1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,1,2,2,2,1,1,2,2,2),
    E17=(1,1,1,2,2,2,2,2,1,2,1,2,1,2,1,2,2),

all matchings have the following exact set certificates. The last column
is the minimum of |B union(B-s)| over all listed matchings and all s!=0.

| Source | Matched pairs | Matchings | Size B | Minimum union |
| --- | --- | --- | --- | --- |
| E29,O12 | 0 | 1 | 12 | 18 |
| E29,O12 | 1 | 5 | 11 | 16 |
| E29,O12 | 2 | 7 | 10 | 14 |
| E29,O12 | 3 | 3 | 9 | 13 |
| E17,O7 | 0 | 1 | 7 | 10 |
| E17,O7 | 1 | 2 | 6 | 8 |

Nonempty matchings cannot add a second distinct shift without exceeding O;
a single shift leaves a zero exponent. The empty matching permits only
monomials and hence source rotations. Therefore **all** positive filters on
**all** adjacent-one matchings fail to give a nonrotation target on these
words. This is a finite exact certificate for an unbounded filter family,
not an unbounded source census or a refutation of an ordinary-only supplier.

Allowing one negative coefficient in a two-term filter cannot repair any
binary matching. To see this, let F=aY^n+c, with a,c nonzero, and suppose
FU is positive dyadic. An affine map a*2^s+c takes at most two distinct
power-of-two inputs to positive powers of two unless c=0. For three inputs
s1<s2<s3 and increasing output exponents r1<r2<r3, valuations of adjacent
differences force r1-s1=r2-s2 and hence c=0. For decreasing output exponents,
the same valuations force r2-r3=s1-s2<0, impossible.

For two input levels l,l+d normalize the low output to1 and the high to
2^t. Then

    a=(2^t-1)/((2^d-1)*2^l), c=(2^d-2^t)/(2^d-1).

Let I mark the high input level. Since f0 belongs to{0,1,2}, at an
up-crossing f0_(i+n)-f0_i=d and legality requires t>=d-1. At a
down-crossing legality requires t<=1. Thus d=1 permits only t=0,1,
the monomial exceptions; d=2 permits t=1, with both coefficients positive.
A constant input ratio only rescales the virtual word. A useful signed
filter therefore needs at least three shifts after cyclic reduction.
The obstruction is the algebraic argument above; the two retained complete
positive-filter set certificates and the signed repairs test separate parts
of the construction.

## Signed repairs, with both source ranks reported

A small full-cone obstruction has e=(1,1,1,1,2,2,2,2,2,2),
h=(0,1,0,1,0,0,0,0,0,0), D6487=13*499 and forcing b499. Its states are

    (7789,11933,18149,27473,41459,31219,23539,17779,13459,10219).

For Z={1,3}, condition(U) demands four vertices in the two parity
five-cycles. At most three shifts can occur. Three shifts form a path,
so after rotation their filter is a+cY^2+dY^4. The ratio-two equations
at rows3 and7 are a=8c+128d and a=128d-16c, forcing c=0. For two
shifts, distances2,8 have a three-vertex union; distances3 through7 give
inconsistent ratio-two equations at the two zeros. Distances1,9 give
rotations. This proves complete positive-cone failure on this matching.

A signed repair, in ascending powers and modulo Y^10=65536, is

    F=(65536+24576Y+4096Y^2+4096Y^3-1024Y^4+256Y^5
       -64Y^6+16Y^7-4Y^8+Y^9)/245760.

Its coefficients lie in R, and F(-2)/5=-21/800 lies in R. It gives

    FU=(1,2,4,8,32,64,512,1024,8192,16384),
    f=(1,1,1,2,1,3,1,3,1,2),
    y=(9565,14597,22145,33467,25225,38087,14345,21767,8225,12587).

Every row and the wrap hold. Its maximum decreases41459 to38087;
its minimum increases7789 to8225. Its compact full-algebra identity is
(Y+4)F=(Y+2)(Y^2+8)/12. The corresponding source operator
(Y^2+8)/(2(Y+4)) leads toward the even-two-run normalizer-seven grammar
already covered by L2927. Recovering that grammar is not new coverage;
the seven-residual still needs an ordinary source-conditioned repair.

For E29 choose h supported at{2,4,25} and target

    f=(1,1,1,1,1,1,4,1,1,1,1,4,1,1,1,3,1,1,3,2,1,2,1,3,1,1,2,1,3).

Here D1738366812781, source gcd39409, b44110909 and
delta_J=delta_L=39409. The target was already supplied in the affine-floor
probe; its signed certificate is an additional description, not a new target.
It can be reconstructed without a saved coefficient list: let
P_v(Y)=sum_i v_i Y^(K-1-i), T_i=2^(sum_(j<i)f_j), and calculate

    F=P_T * P_U^(-1) modulo Y^29-2^46.

The exact inverse exists for this fixture. The coefficient denominator is
735337837518025423208301221817847119872, coprime to the entire D;
there are13 negative coefficients, and

    F(3)=600496788130195811174488593475222286943
         /735337837518025423208301221817847119872.

It passes (S). The minimum decreases7463632771 to6658964291 while the
maximum increases56967817661 to76308105041. It repairs the minimum branch
only. The same construction with target1^12 2^17 has coefficient units
and passes the old fifth test, but fails (S): its target denominator is
39409. This is a literal unpaid control showing why the defect matters.

## Exact remaining link and controls

The acting tool is a signed cyclic filter whose dyadic forcing, scalar
payment and strict chosen rank are imposed simultaneously from one ordinary
source. Given an ordinary source and a matching, criterion(S) checks a
candidate exactly. It does not force a candidate to exist. Computing F
from a preselected target proves no selection theorem and is circular if
used to supply that target. Regularity was checked only for the displayed
inverse constructions; the scalar theorem itself does not require it.

The open supplier must produce at least three signed shifts on the difficult
binary shapes, or use an operator outside this matching family. It must
also cover nonbinary sources, preserve positivity and pay the original
rank; arithmetic admission alone does none of those jobs. Source-dependent
coefficients, the unmatched defect, and global support are outside L2943's
fixed full-language affine rules. This gives a concrete repair space, not
a promise that it contains the required ordinary target.

An exact parametrization of the admitted class is F=(Y-3)Q+c, with
Q in R[Y] and c in delta_J*R. Then

    FU=(Y-3)QU+cU,  FJ=bQU+cJ.

The next constructive problem is to choose Q,c from source rows so that
the first vector is positive dyadic and the quotient of the second by the
first has the chosen strict rank. The two signed repairs and the unpaid
K29 comparator satisfy the displayed identities at every cyclic row; the
comparator fails precisely the condition on c. This parametrization is
complete for coefficient-safe filters but proves no useful member exists.

The tests are changed-forcing controls, not ordinary positive countercycles.
For 3x-1 the positive cycles have negative D; the positive-b,D and x>b
maximum proof does not apply. For 5x+1 the multiplier-three identities and
the evaluation at three do not apply. Negative 3x+1 cycles fail positivity.
The native cycles through5,17 for the minus map and13,17 for the five-map
remain untouched. All-phase unit-source integrality enters exactly through
C being integral with b=1 and through the subsequent strict least-source
contradiction. A rational profile, scaled forcing or density is insufficient.
