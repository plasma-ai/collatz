---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/fixed_clock
desc: Bounded depth choices close one calibration; simultaneous confluent division reduces fixed-clock repair to one complete jet-content estimate, with arbitrary-source size still open.
tags: []
sources: []
created: 2026-10-29T01:20:07Z
updated: 2026-10-29T03:07:46Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/fixed_clock

***

The target is L527. All deductions here are author-recorded. The
[[theory/g1_tower/L3331_adaptive_depth_source/_index|adaptive-depth construction proves irrationality of a complete formal H1 source]]:
the contact space is independent of stage depth, and twenty-one depth
choices avoid its degree-twenty common residual. The full-prefix price
changes by O(T), preserving the positive kT margin. A downward depth
jump loses at most eighteen guaranteed precision bits, which is paid.

An arbitrary H1 word fixes its source. Its stage decomposition, depth
choices and trace signs are not supplied by H1. In the complete-source
route, the missing sufficient assertion remains irrationality of every
formal H1 origin with polynomial real-source mass, or the equivalent
required paid nonroot estimate on the actual positive-integer slice.
The latter equivalence uses the proved integer-bank floor and vacuity;
it is not a strictly weaker keystone. No fixed-word result discharges it.

## Two necessary arithmetic tests for a fixed clock root

Let U=(Q_U,R_U), V=(Q_V,R_V) be integer contact pairs of grade
at most n for the one-flip source G of length T. Put

    E_U=(Q_U G-R_U)/X^T,
    det(U,V)=X^T F_UV,
    F_UV=Q_V E_U-Q_U E_V.

The bottom border is psi_bot(U)=(q_0,(q_0+E_U(0))/2); the
second coordinate is integral by L10758. With zero-padded
coefficients put psi_top(U)=(q_n,r_(n-1)). Then exactly

    F_UV(0)=-2 det(psi_bot(U),psi_bot(V)),
    [X^(2n-1-T)]F_UV=det(psi_top(U),psi_top(V)).       (1)

If the common residual has the rational root w=A/B, with
A=2^(2d+9), B=a^(2d+2), then the primitive factor BX-A divides
every F_UV in Z[X], by Gauss's lemma. Its constant and padded
top coefficients therefore give the necessary conditions

    2^(2d+8) divides every bottom-border determinant,
    a^(2d+2) divides every top-border determinant.     (2)

Vanishing padded coefficients cause no exception: zero is divisible.
Either failed divisibility excludes the root. Passing both tests
does not imply a root. Integer content has not been omitted: these
are necessary conditions on the full crosses, and their complete
gcd can make a condition vacuous.

The exact retained short spaces at T=255 and1023 both have complete
top-border index2. Hence each contains a pair failing the second
test for a=3 and5. Their bottom-border determinants also have an
odd example, as the existing evidence records. These are finite
root certificates, not a cofinal bound. The full top border has
rank gain2 modulo3,5,7 at T=63,255,1023 in direct finite tests.
No all-order odd-prime top-border rank theorem is proved here.

The central flip's location is invariant under reversal, but its
trace signs generally are not. One cannot transport the binary
trace-pairing proof to characteristic three by asserting that the
whole symbol is reversal-symmetric. Even full border surjectivity
would leave the size of the required short classes unbounded.

## What polynomial relation degree actually saves

Suppose nonzero specialized vectors are proportional, with primitive
integer relation alpha V(w)=beta U(w), gcd(alpha,beta)=1.
If H,J in Z[X] have degree at most e, H(w)!=0 and
H(w)V(w)=J(w)U(w), then

    max(||H||_1,||J||_1) B^e >= max(|alpha|,|beta|).   (3)

Indeed B^eH(A/B), B^eJ(A/B) are integers on the primitive line
Z(alpha,beta); the nonzero integer multiplier has magnitude at
least1. Since 0<A<B, each numerator has magnitude at most B^e
times the corresponding coefficient norm. This proves (3).

Thus small formal relation degree does not remove its reduced
scalar height. A many-coefficient pigeonhole argument also has
to exclude H,J both divisible by BX-A, whose specialization is
zero and which yield no repair.

The constructed defect V_bad=(1+X^b)U+(BX-A)V gives an exact
first test. Its reduced relation is
alpha=B^b, beta=B^b+A^b. Scalar cancellation pays order b log B;
the polynomial relation H=1,J=1+X^b pays degree b and norm2.
Both satisfy (3), and the latter recovers V exactly after division.
The already retained complete-gcd tests show that both repairs pay
for this construction. Equation (3) does not refute a cheap relation
for the actual selected space; its reduced ratio is the missing input.

For a fixed pair, (3) sharpens the asymptotic obligation. Since
log B=O(k), polynomial relations with degree o(T) and logarithmic
norm o(kT) imply log max(|alpha|,|beta|)=o(kT). Conversely that
reduced scalar bound gives a degree-zero relation of the required
size immediately. Thus, for one division, the two proposed cheap
relation inputs are equivalent. This equivalence alone gives no
uniform bound for the pairs reached by repeated division.

## One confluent quotient replaces the sequence of repairs

[[theory/g1_tower/L3332_confluent_contact_repair/_index|L3332 removes a whole actual-clock multiplicity in one operation]].
For U(w)!=0 and t=ord_(BX-A)det(U,V)>=1, form the unique
rational polynomial P of degree<t such that V-PU is divisible
componentwise by (BX-A)^t. It uses the first t Taylor coefficients
of an initial pair. Write P=J/H with H>0 and the COMPLETE gcd
of H and the X coefficients of J equal to1. Then

    W=(HV-JU)/(BX-A)^t,
    grade(W)<=n-1,
    det(U,W)(w)!=0,
    norm(W)<=[H norm(V)+norm(J)norm(U)]/(B-A)^t.       (9)

Contact is unchanged. A common D-factor of U can first be divided
away at decreasing norm. L10759 supplies a pair with t<=20.
Thus a cofinal log2(H+norm(J))=o(kT) bound for the initial
confluent quotient pays L10760, without bounds along an unknown
chain of intermediate pairs. A limsup strictly below its positive
leading allowance gamma is also enough.

The proof gives an exact integer recurrence and full gcd for H,J.
An unreduced estimate contains t n log2 B, of order t kT, and
does not pay the available margin. The required content estimate
remains open for the selected short vectors. The condition is
sufficient only: the actual quotient norm in (9) can be much
smaller than its displayed triangle-inequality bound.

The distinction already occurs at order two. For a root-free
pair U,V let V_N=(1+N(BX-A))U+(BX-A)^2 V. Its zeroth
proportionality ratio is1, but H=1,J=1+N(BX-A) has arbitrarily
large height. Nevertheless (9) returns V exactly. This defeats
both a zeroth-ratio-only inference and a supposed necessity of
small relation coefficients. It does not assert that V_N is in
the shortest selected tuple.

Exact first tests retain orders1,2,5,20 at T=255,1023. The
nontrivial-denominator pair U_t=(1+X)U+(BX-A)^t V,V_t=U
has H=(A+B)^t and an explicitly reduced geometric-sum J.
At t=20 the complete-prefix three-map margins for U_t,W are
(1364,541) and (9014,8124), respectively, for either sign.
The corresponding five-map margins are negative. These constructed
defects demonstrate the repair and its full content accounting;
they do not estimate an unknown selected-space confluent quotient.

## A simultaneous-cancellation test

There is also a precise missing condition in trying to cancel many
vectors with a small coefficient relation. Suppose all U_i(w) span
one line, U_1(w)!=0, and some cross with U_1 has a simple root
at w. Use a nonzero component of U_1 to choose an integer row x
proportional to the values of that component of all the U_i. Choose
an integer row z proportional to

    ((d/dX)det(U_1,U_i)(w)/B)_i.

For c in Z^j with x*c=0, the pair
W_c=(sum c_i U_i)/(BX-A) is integral and preserves contact.
It separates from U_1 at w exactly when z*c!=0. A small relation
inside ker x intersect ker z performs no useful separation.

If d_1 is the complete gcd of x and d_2 is the complete gcd of
the two-minors of [x;z], then

    gcd {z*c : c in Z^j, x*c=0}=d_2/d_1.             (10)

To prove this, use unimodular column operations sending x to
(d_1,0,...,0). Both sides become the gcd of the remaining z
entries. This retains all prime powers but is not a size estimate.

For x=(1,0,...,0,N), z=(0,0,...,0,1), both d_1 and d_2
are1. There are j-2 unit relations annihilating both rows, while
every useful relation obeys c_1=-N c_j, c_j!=0 and hence has
maximum coefficient at least N. Increasing the number of short
relations, or knowing the full image gcd, does not select a useful
one cheaply. This is an exact failure of that generic inference,
not a counterexample for the particular shortest trace-contact
space. The confluent quotient in (9) is a replacement with the
precise quantitative input still visible.

## A source-preserving transfer test

One might try to turn the adaptive clock into a coordinate choice
on the same source. Transporting a fixed space does not do this.
For a nonzero rational tau, set

    G_tau(X)=G(tau X), U_tau(X)=U(tau X), w_tau=w/tau.

Then det(U_tau,V_tau)(w_tau)=det(U,V)(w). A fixed actual-clock
root is unchanged. Likewise a polynomial source shear

    G_new=G+H, (Q,R)_new=(Q,R+HQ)

preserves contact and every cross exactly; undoing its rational
bank shift recovers the same original-bank forms. These identities
give exact failed first tests of the source-preserving version of
the depth-choice repair. On the retained T=255,1023 constructed
defects, tau=2,3 and H=1+X^2 preserve the root as predicted.

Recomputing a different short space after a coordinate change is
not ruled out. It requires its changed coefficient weights, grades,
precision and original-bank price; the single fixed polynomial
root-count argument no longer applies. This is a failure of this
specific proposed transfer, not a no-go theorem for source selection.

## Completion defects must be reduced completely

On one actual integer bank Y_0, write
2^sY_s=a^mY_0+A_s. For a period of length ell, odd count r
and integral source B, put D=a^r-2^ell and K=DY_s+B.
Assume K!=0. The rational completion, fully reduced as A/b,
b>0, is

    rho=(-A_s D-2^s B)/(a^m D),
    g=gcd(|a^m D|,|K|), b=|a^m D|/g,
    E=s+v2(K),
    |A-bY_0|/2^E=|K|/(2^v2(K) g).                   (4)

For the gcd identity subtract a^m D Y_0 from the unreduced
numerator and use that a^mD is odd. This retains all prime powers,
including cancellation from the entire original prefix. If K=0,
the completion is the bank root and supplies no nonzero value.

For the all-odd completion B=0 this specializes to

    rho=-A_s/a^m,
    g_0=gcd(a^m,A_s)=gcd(a^m,Y_s),
    |A-bY_0|/2^(s+v2(Y_s))
        =odd(|Y_s|)/g_0.                             (5)

The unreduced odd part alone is not the primitive defect. The
actual prefix27 ->41 ->62 ->31 ->47 has Y_0=28, Y_4=48,
m=3, s=4, A_s=12. Its all-odd completion is -4/9, and
|(-4)-9*28|=256. The primitive defect is1, whereas odd(48)=3;
g_0=3 accounts for the difference.

This correction preserves the arithmetic obstruction but changes
its variable. At one fixed integer bank, (4) and
|A-bY_0|<=max(1,|Y_0|)(|A|+b) give

    E-log2(|A|+b)
      <=log2(max(1,|Y_0|))-log2(|K|/(2^v2(K)g)).      (6)

The last quotient is a positive odd integer. Consequently a
cofinal unbounded excess, if derived from H1 source arithmetic,
would contradict realizability. Bounded reduced defects alone
are not such a derivation. The identity must not be presented as
an independent estimate against the integer bank it assumes.

## The first periodic repair and what it leaves

A fixed period containing an even step has initial odd-run length
h and v2(B)=h: the first even deposit is2^h times an odd number,
and every subsequent even deposit has larger two-valuation.
At an anchor of depth v>h, D is odd and therefore

    v2(DY_s+B)=h.                                    (7)

The period loses the long-run precision beyond h. In particular
the candidate periods OOE and OOOEE have h=2 and3; they cannot
retain an unbounded anchor depth. This tests that precise repair,
not every growing period or a height gain from prefix cancellation.

Allowing the period to grow with the run avoids (7). For O^d E^g
at Y_s=2^d u the remaining factor in (4) is

    K=2^d[(a^d-2^(d+g))u+eta(2^g-1)].                (8)

Its complete gcd and additional precision remain dependent on u
and the prefix. Whole-block completions already prove the paired
and clean gap calibrations in L10753; the modified source needs
nonperiodic contact. The adaptive one-flip construction closes
another such calibration. None selects a useful growing period
or short contact pair from arbitrary H1, including shallow bursts.

## Next mathematical input

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/_index|full contact lattice provides an explicit last-minimum alternative]].
Its specialization has rank two at every nonzero rational clock; its
source-specific cofinal size estimate is open. This avoids assuming that
a confluent quotient remains in the original selected short span. Exact
full-lattice bases at T=255,1023 pass the complete-prefix controls, but
neither finite balance nor integer saturation supplies an all-order bound.

For a fixed clock, sufficient repairs remain a cofinal short space
failing one test in (2), or the complete initial-pair confluent-content
bound in (9). Direct cancellation may instead bound the resulting
primitive quotient when its relation-height bound is too costly.
The first tests distinguish these from bare rank, polynomial degree,
zeroth ratios and unreduced completion heights. For all H1 the stronger problem
is source acquisition and primitive size: at the known normal cuts,
rank-two contact and monomial crosses already solve algebraic
nonvanishing. What is not supplied is the complete original-bank
norm after content division.

The algebra transports to a=3,eta=-1 and a=5,eta=1. Its
three-specific positive margin is the allowance of L10760 and L3331,
using 3^5<2^8 and the sharper displayed exponent comparison. The
admissible root Delta(s)=9(s-7)/4096 at s7,M1,Y8 is retained.
The nonlinear three-phase moments, normalized affine tails and
stage sources are distinct families; L1467 remains open.

The [[theory/g1_tower/L3331_adaptive_depth_source/evidence/_index|adaptive finite checks]]
recompute the perturbed forms, complete finite top index and the
reduced completion witness. The
[[theory/g1_tower/L3332_confluent_contact_repair/evidence/_index|confluent checks]]
recompute the complete local quotient and its original-bank images.
The all-order assertions are the identities and conditional implications
proved above and in their linked proofs.
