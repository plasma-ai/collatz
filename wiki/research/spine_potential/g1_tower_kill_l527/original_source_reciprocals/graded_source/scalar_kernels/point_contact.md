---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact
desc: Exact universal-point contact reduction, full-image price failures and finite repairs with growing source degree.
tags: []
sources: []
created: 2026-10-29T10:46:40Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/point_contact

The L527 source-price interface and its actual-integer domain are in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|the original-source price argument]]. These are author deductions and finite exact tests. No
independent standing, arbitrary-H1 price theorem or weaker keystone is
claimed. The question is whether the literal binary staircase supplies an
additional root guard or a cheaper complete original image.

## The two values and the complete word

Let r_k be the complete even-block length at odd ordinal k, allowing zero,
E_k=sum_(l<=k)r_l, E_-1=0, and c_k=2^E_k-2^E_(k-1). Then

    F(z)=sum c_k z^k, G(z)=sum 2^E_k z^k,
    F(z)=(1-z)G(z)-1.                                      (1)

The coefficients of G are single powers of two. If there are infinitely
many even letters, summing the complete binary blocks gives F(1)=-1 in
Q_2. This is distinct from the original value F(2/3)=-C. At that original
point (1) gives G(2/3)=3(1-C)=-3x0. It preserves the same integer source;
it does not replace it by a new seed.

The identity is already present before specialization. Let F_w(z,u) sum
u^E z^O over every even letter of a finite word, and G_w(z,u) sum the same
monomial over every odd letter, with E,O the previous counts. If the whole
word has e evens and o odds, each step's monomial difference telescopes:

    (1-u)F_w+(1-z)G_w=1-u^e z^o.                          (2)

The infinite formal version has right side one. At u=2 it is (1).
Thus the monomial horizontal source has a literal formal-u origin. A
general polynomial substitution from F to G must still clear
(u-1)^D: F=((1-z)G-1)/(u-1). This factor specializes to one at u=2, but
its formal degree and the integral module must be retained. The scalar
isomorphism below is not an unproved isomorphism over Z[u].

## Exact contact at the universal point

Use the box deg_z P<=n, deg_Y P<=D, and require P to lie in
I^m, I=(1-z,Y+1). These degree conventions are explicit and differ from
the fixed degree-four normal box in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/_index|the original-source price argument]]. Translating Y by one
is unimodular over Z[z]. Writing P=sum T_j(z)(Y+1)^j, membership in I^m
is exactly divisibility of T_j by (1-z)^max(m-j,0): in coordinates
(1-z,Y+1), every monomial must have total degree at least m.

For m>=D and n=m+s, s>=0, this gives the UNIQUE integral parametrization

    P(z,Y)=sum_(j=0..D) (1-z)^(m-j)(Y+1)^j S_j(z),
    deg S_j<=s+j.                                         (3)

Substitution of the complete source gives

    P(z,F(z))=(1-z)^m sum S_j(z)G(z)^j.                   (4)

Since 1-z is a formal unit at zero, contact order N is identical on the
two sides. There is no lost or added contact row. The complete original
polynomial is exactly

    J_P(X)=3^n P(2/3,-X)
          =sum_(j=0..D) A_j(1-X)^j,
    A_j=3^(s+j)S_j(2/3) in Z.                            (5)

Consequently the ENTIRE integral original image, at fixed s,D,N, is
independent of m>=D. Increasing m and n together multiplies P by a
power of 1-z and leaves J_P unchanged, even before primitive division.
Equivalently every P in (3) has the common polynomial factor
(1-z)^(m-D). Removing it reduces to m=D and preserves the full image.

This proves the exact failure of an extra universal-point multiplicity
as a free precision or root-escape mechanism at fixed source degree.
It does not forbid using the simpler coefficients of G to prove a new
quantitative estimate. Original roots and every complete coefficient
content are preserved by (5).

## Growing degree and the first complete price test

The repair m=n=D escapes the common-factor collapse. It leaves
deg S_j<=j and V=(D+1)(D+2)/2 integer variables. At contact N=V-2 the
tested kernel has rank two. All original coefficients were retained,
the full integer kernel was computed, and reduction used the full
original (z,Y)-coefficient norm. Individual polynomial content was
removed and its binary valuation debited from the nominal precision.

The unit-reset calibration has deposits c_(R_j)=2^j,
R_j=j(j+3)/2, including c0=1. Its two primitive output margins
e-bit_length(norm) at D=7,8,10 are respectively (-7,-6), (-23,-26),
and (-90,-88). These are finite basis results, not optimality claims.

To test whether a poor basis caused that loss, take the ENTIRE rank-two
image L and its primitive rational-plane lattice Lsat. The gcd I of all
two-by-two coefficient minors is [Lsat:L]. Write I=2^a b, b odd. Then

    Lodd=L+2^a Lsat                                      (6)

is the full odd saturation. In Lsat/L the added subgroup is precisely
the odd primary part; hence [Lsat:Lodd]=2^a. Every odd divisor is now
available. Exact Gauss reduction in the original coefficient Euclidean
metric certifies the first minimum of Lodd, not just a selected basis
norm. A reduced pair u,v satisfies norm(u)<=norm(v) and
2|<u,v>|<=norm(u)^2. The perpendicular component handles |b|>=2 in
au+bv, and direct expansion handles b=0,+1,-1, proving u is shortest.

Let E be the minimum exact source valuation of a basis of Lodd. This
is the exact common source precision of the whole image. The following
lower bounds hold for EVERY nonzero image vector, including after any
odd-content division. The coefficient l1 norm is at least its Euclidean
norm.

| Complete source | D | Nominal N | Common E | First-minimum lower bound |
| --- | ---: | ---: | ---: | ---: |
| unit resets | 7 | 34 | 47 | 2^51 |
| unit resets | 8 | 43 | 58 | 2^80 |
| unit resets | 10 | 64 | 84 | 2^171 |
| half-clock resets below | 6 | 26 | 36 | 2^37 |
| half-clock resets below | 8 | 43 | 62 | 2^119 |
| half-clock resets below | 10 | 64 | 92 | 2^276 |

Thus no vector in these whole images has positive margin at the COMMON
precision E. Binary primitive division changes precision and logarithmic
height by the same amount. Extra source cancellation in a selected
combination can increase its precision beyond E; the table does not
exclude that stronger arithmetic construction or all later orders.

## A repair that survives the finite tests

Reduce contact to

    N=V-D-2=D(D+1)/2-1.                                (7)

The zero-original-polynomial kernel consists exactly of every S_j
divisible by 3z-2, with the SAME N. Division lowers its cap j to j-1;
its coefficient count is V'=D(D+1)/2. If both contact systems have full
row rank, the source kernel has dimension D+2, the zero-image kernel
dimension one, and the complete image has rank D+1. These ranks were
checked in the finite cases, not asserted at all D on arbitrary H1.

The complete coefficient reduction at (7) produces finite families
whose polynomial gcd is one. For a selected family define

    h=min_J (e_J-bit_length(norm(J)))/deg(J).             (8)

Every positive integer C realizing the required one prefix then has
C>2^h: otherwise all these integer values have absolute size below
their binary divisor and vanish, contrary to their polynomial gcd.
The values e_J here are exact, computed from a sufficiently long full
source prefix, never from a zero residue interpreted as infinite order.

| Complete source | D | N | Complete image rank | Certified finite h |
| --- | ---: | ---: | ---: | ---: |
| unit resets | 6 | 20 | 7 | 2 |
| unit resets | 8 | 35 | 9 | 5/2 |
| unit resets | 10 | 54 | 11 | 17/5 |
| unit resets | 12 | 77 | 13 | 7/2 |
| unit resets | 16 | 135 | 17 | 57/16 |
| half-clock resets | 6 | 20 | 7 | 13/6 |
| half-clock resets | 8 | 35 | 9 | 21/8 |
| half-clock resets | 10 | 54 | 11 | 27/10 |
| half-clock resets | 12 | 77 | 13 | 29/12 |
| half-clock resets | 16 | 135 | 17 | 23/16 |

These finite successes prevent extending the maximal-contact failure
to every growing-degree contact choice. They give no unbounded h,
monotonicity, uniform basis estimate or actual-H1 acquisition.

The second word keeps genuinely long even blocks. At R_j put cumulative
evens E_j=1+floor(R_j/2), E_-1=0, and the complete deposit
c_(R_j)=2^E_j-2^E_(j-1). Its odd runs have length j+1, and its following
even blocks have length r_j with 2r_j<=j+2. Any late time of depth at
most B is dominated by the next odd-run anchor: the difference in
3d-2t is at least

    3(j+2)-5B-2r_j >= 2j+4-5B >0.                       (9)

The whole future potential tends to minus infinity because time is
quadratic in j and depth linear. Future maxima are therefore attained
and recur, while (9) excludes every fixed shallow depth from all late
pd times. This is H1 on the compatible FORMAL word, with tending depth,
not merely unbounded depth. Each real deposit is at most
2*(2^(3/2)/3)^R_j; its squared ratio is 8/9<1, so the real source mass
is bounded. Four explicit positive finite realizers reproduce every
complete deposit through their declared endpoints. They are different
integers; none is claimed to realize the infinite word.

## The attempted cofinal estimate and its exact gap

For an assumed actual divergent positive orbit,
[[theory/g1_tower/L11053_distinct_odd_source_price/_index|the complete-source estimate from distinct odd states]]
gives sum_(l<=k)c_l(2/3)^l=O_C((k+1)^(1/6)). Equation (1) gives
the same bound for the partial G sum, up to a fixed factor. Therefore

    [z^k]G^j <= B_C^j(k+1)^(j/6)(3/2)^k.               (10)

For the triangular S-space, box counting on all N rows yields a nonzero
homogeneous section with logarithmic coefficient price at most

    beta*N(N-1)/(2(V-N))
      +O_C(D*N*log(N+1)/(V-N)), beta=log2(3)-1.         (11)

This follows by counting integer images of a coefficient box: each row
has the displayed coefficient bound and V terms; multiply those row
counts before comparing with the V-dimensional box. At (7), V-N=D+2,
so the leading allowance is beta*D^3/8+O_C(D^2 log D), while the source
precision is only quadratic in D. Formula (5) adds at most
D log2(6)+log2(V) to a coefficient-box height, since s=0 and
norm((1-X)^j)=2^j. The actual integer consumer also pays deg(J)log2 C.
Thus (11) is inadequate at this near-maximal contact choice even before
selecting a nonroot image. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/adjustable_contact|fractional-contact calculation]] instead takes N=floor(theta V), with fixed theta,
and obtains a positive quadratic homogeneous allowance. Division by 3z-2
can turn a zero original polynomial into a nonzero one with the same contact
and no larger auxiliary norm. A nonzero polynomial can still vanish at C;
the actual-value selection remains unpaid.

The explicit unit-reset shape improves but does not close this estimate:
2^E_k<=2^(1+sqrt(2k)), and convolution/Cauchy-Schwarz give a row bound
with logarithm at most D+sqrt(2Dk)+O(D log(k+D)). Summing over k and
dividing by D+2 gives O(D^(5/2)+D^2 log D), still above the quadratic
precision. Complete row contents and determinant cancellation can improve
these upper bounds; no lower obstruction is claimed from their failure.
The finite computations divide every contact row by its FULL integer
content before elimination, so their positive margins are not artifacts
of retaining that elementary cost.

The remaining task is a cofinal selected-class or full-family estimate
in this triangular literal module, together with cofinal rank/normality
where needed. It must make the degree-normalized minimum in (8) tend to
infinity on one unchanged integer H1 source. The full actual-H1 supplier
is target-equivalent by the consumer and converse vacuity, with no
independently confirmed strict weakening. The proposed tool is quantitative
elimination in the monomial horizontal source with the complete original
metric, not another unpriced rank or index count.

## Controls, scope and post-mortem

The universal point gives no automatic root guard, even if D grows. For
the ordinary cycle F=z/(1-2z), the polynomial

    P_m=((1-2z)Y-z)(Y+1)^(m-1)

has arbitrary point order m, Y-degree m, no common 1-z factor, and exact
contact with F at every order. Its original image retains X-2. The
signed cycle 5,7,10 uses F=z^2/(1-2z^2), retaining C=-4 in the signed
source coordinate. The quinary cycle 1,3,8,4,2 uses
F=7z^2/(1-8z^2), retaining C=4. The analogous polynomials preserve
those roots for every m. In general this coordinate is
C=(a-2)x0/b+1 for odd map (a*x+b)/2; it is not silently identified
across maps. The original seed-seven Delta(M)=9(M-7)/4096 remains zero
at seven.

The exact ordinary-source contact fixtures keep x0=1,7,8,62 fixed in
each test. The first and third retain the actual roots C=2 and C=9.
The x0=7 nonroot outputs lose their complete price. At x0=62 the finite
image includes (X+1)^3, whose value at C=63 is 2^18 and whose norm is
eight; its valid finite bound is consistent with C=63. No realizer is
substituted for the same integer across increasing orders.

The new implication is the exact removal of excess universal-point
multiplicity from the complete original image. The first price repair
fails on entire specified rank-two images; allowing more contact freedom
repairs those finite failures, including on the second formal H1 word.
At near-maximal contact the derived row bounds miss the quadratic budget;
fractional contact repairs that homogeneous estimate but leaves selection
outside the actual-root kernel open.
This makes the next useful operation a source-specific selected metric
estimate after the exact horizontal transformation. More universal-point
jets at fixed D or a larger index census cannot supply it. Wider bands
and direct reduced-output pricing remain live distinct constructions;
no theorem here excludes them. All finite inputs, primitive coefficient
vectors, whole image bases and exact minimum certificates are generated
by the standalone literal-point evidence in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|the runnable evidence]].

**Current verification record.** These deductions are author-recorded.
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|The exact evidence]] regenerates the
declared finite inputs and checks the complete integer images and controls.
No independent review, cofinal selected-price bound or proof of L527 is claimed.
