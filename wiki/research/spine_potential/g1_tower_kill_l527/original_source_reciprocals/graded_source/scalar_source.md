---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source
desc: "Complete literal source, exact scalar contact consumer, and a bounded positive nonliteral escape-price control."
tags: []
sources: []
created: 2026-10-29T02:20:00Z
updated: 2026-10-29T02:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source

Author-recorded scalar interface for one complete positive integer orbit. No independent review or L527 conclusion is asserted.

## One original source and its coefficient bound

Assume a divergent positive shortcut orbit. Fix ONE late odd-run exit x0 and
C=x0+1=3^d0 M, with M a positive odd integer. At a time with l odd steps and E
even steps after that exit, put Y=2^(l+E)(x+1)/3^l. Odd steps preserve Y;
an even step increases it by 2^E(2/3)^l. Hence a complete even block of length r
at odd count l contributes c_l(2/3)^l, where

    c_l=2^E(2^r-1), or c_l=0 if no even step occurs there.

Let F(z)=sum_(l>=0)c_l z^l. There is no additional constant beyond the actual
block at l=0. Every prefix obeys Y=C+F_prefix(2/3). Since Y has valuation at
least the elapsed shortcut time, tending to infinity, the same ordinary source
satisfies

    F(2/3)=-C in Q_2.                                 (E1)

Divergence of a positive deterministic integer orbit implies escape from every
finite set. Choose X0 so log2(3+1/X0)<8/5, and absorb the finite earlier prefix
into a constant. On the remaining orbit, each odd step multiplies x by at most
(3+1/X0)/2, and every even step multiplies it by1/2. Using x>=1 after each full
even block gives

    E+r <= B+(3/5)l,       c_l <= A 2^(3l/5),          (E2)

with A fixed for this original source. The same choice is used at every order.
No depth profile, normal Hankel order, ternary reduction assumption or Evertse
theorem is required for (E1)-(E2). H1 is retained for the domain of the desired
escape supplier, rather than used to fake a coefficient estimate.

## Cheap homogeneous scalar relations

For n>=2 let N=floor(7n/3) and

    Q_j(z)=sum_(a=0..n-2)q_(j,a)z^a, j=1,2,3,4.

There are m=4(n-1) integer variables. Impose every contact equation

    [z^l] sum_(j=1..4)Q_j F^j=0, n<=l<N,              (E3)

and set Q0=-[sum Q_j F^j]_<n. The norm is exactly
||q||_1=sum_(j,a)|q_(j,a)|; Q0 will be paid separately.

From (E2), each coefficient of F^j at l is at most
A^j binom(l+j-1,j-1)2^(3l/5). A box of side H for the m variables has at
most a constant times poly(n) H 2^(3l/5) possible outputs in row l. Comparing
the number of inputs with the product of these row ranges, and subtracting
two inputs in one fibre, supplies a nonzero homogeneous kernel vector when

    (m-(N-n))log2 H > (3/5)sum_(l=n..N-1)l + O(n log n).

Here the denominator is (8/3)n+O(1), and the numerator is
(4/3)n^2+O(n). Thus one nonzero vector has

    log2||q||_1 <= n/2+O(log n).                       (E4)

This conclusion concerns a nonzero COEFFICIENT VECTOR. It says nothing yet
about its original-source polynomial or value.

## Exact integer consumer and separate root condition

Define integer coefficients and the source value by

    A_j=3^(n-1)Q_j(2/3), j=0,...,4,
    J(X)=sum_(j=0..4)(-1)^j A_j X^j,
    I_C=J(C).

Q0 has degree at most n-1; every other Qj has degree at most n-2, so all Aj
are integral. Contact (E3) and (E1) give v2(I_C)>=N if I_C is nonzero, or the
corresponding divisibility when it is zero. The contact power series has
integer coefficients and converges two-adically at2/3, so no missing clearing
factor can reduce this divisibility.

Evaluating Q0 term by term and using (E2) gives

    sum_j |A_j| <= A' poly(n) 2^(8n/5)||q||_1.        (E5)

Indeed 3^(n-1)(2/3)^k 2^(3k/5) is at most a constant times2^(8n/5) for k<n;
the polynomial factors from F^j and the truncated sum remain in poly(n).
All constants are fixed with the original orbit. Consequently

    |I_C| <= A' poly(n) max(1,C^4)2^(8n/5)||q||_1.   (E6)

If at unbounded SAME orders there are q with I_C!=0 and

    log2||q||_1 <= (11/15-epsilon)n                  (E7)

for a fixed epsilon>0, equations (E3),(E6) contradict integer size, since
8/5+11/15=7/3. Formula (E4) leaves an exponent allowance7/30, but does not
give the missing nonzero value. Source-polynomial content can be divided only
with its valuation and norm both paid; no such division is needed in this
consumer.

A sufficient exact guard is

    h(q)=[z^(n-1)]sum_(j=1..4)Q_jF^j !=0 mod3.

For j>=1,3 divides Aj. Also

    I_C = -2^(n-1)h(q) mod3,

for EVERY integer C. Thus this head excludes the source root. It is sufficient,
not necessary: an individually positive J, or a set of polynomials with no
common positive root, can replace it. Two independent original-polynomial coefficient vectors in degree at most
four do not suffice; the root ideal in
degree at most four has dimension four. Five linearly independent ORIGINAL
polynomials of degree at most four, or a direct common-root argument, would
suffice. Independence of five formal contact vectors would not. Common ternary
content needs further degree-defect and content accounting;
the simple unit guard above is not asserted in that case.

## Why positivity and qualitative ternary heads do not supply (E7)

There is an exact control for every fixed positive integer C. Let y0=-C, choose
c_l=1 when y_l is odd and c_l=2 when y_l is even, and put

    y_(l+1)=3(y_l-c_l)/2.

Then each y_l is a negative integer and

    -C=sum_(l<L)c_l(2/3)^l+(2/3)^L y_L.

The final term tends to zero two-adically. Thus this F has (E1), positive
coefficients bounded by2, and the coefficient envelope (E2). Its reduction
modulo3 is NONRATIONAL: a rational finite-field power series has ultimately
periodic coefficients; since these coefficients are1 or2, the integer
sequence would then also be ultimately periodic. Its rational generating
function would have the same rational value in the real and two-adic fields
at2/3. The real value lies between3 and6, whereas the two-adic value is-C.
This is impossible.

Nevertheless EVERY escaping E4 vector for this source obeys

    ||q||_1 >= 2^N / ((6^4+C^4)3^(n-1)).              (E8)

To prove it, absolute positivity bounds the low-part evaluation by
3^(n-1)6^4||q||_1 and the nonconstant source powers by
3^(n-1)C^4||q||_1. Apply 2^N<=|I_C|. The exponential rate in (E8) is

    7/3-log2(3) > 11/15.

Thus even positivity PLUS primitive ternary nonrationality PLUS the full scalar
price do not imply affordable escape. This does NOT refute (E7) on literal H1
orbits. The control fails the exact staircase: all c_l are nonzero, so a
literal word would have at least l earlier even steps and c_l>=2^l. At C=3
the control begins1,2,2,1, already failing at l=2. The actual exit x0=2 has
cycle coefficients1,2,4,8,... instead.

The full integral scalar kernels were reconstructed by unimodular HNF,
then reduced, at n=8,16,24,32. Their ranks are18,39,60,82. In the latter
three selected reduced bases, respectively38,59,81 rows are captured at C=3,
and one head-unit row survives. The least selected head norms are1268,
101234 and6254726, versus least selected unrestricted norms38,123 and183.
These are basis witnesses, not exact coset minima. Inequality (E8) is the
all-order lower bound; the finite numbers test its normalization and show
why the homogeneous basis cannot be silently turned into a useful head.

## The actual remaining task and its strength

[GAP 6-E] On every hypothetical positive integer H1 source, supply an escaping
vector in (E3) satisfying (E7), or another fully paid guarded image with the
same integer consumer. The literal graded source

    F(z,u)=sum_even u^E z^O, B(z,u)=sum_(l>=0)u^E_l z^l,
    z(u-1)F(z,u)=(1-z)B(z,u)-1,

has one monomial per coefficient of B. Here E_l is the number of even
letters before the block at odd count l, so E_0=0. Summing
(u^E_(l+1)-u^E_l)z^l proves the displayed identity. This is additional information absent
from the control, not a consequence of the scalar envelope. Small-formal-degree head tests are finite; scalar pigeonholing does not prove
cofinal containment in that graded submodule or an affordable head lift there.
Its exact specialization index must remain paid.

On the actual H1 domain this supplier is equivalent to L527 by the consumer
and converse vacuity. It is not a strictly weaker K. A literal-word
inhomogeneous kernel/head estimate, with full specialization index, is the
specific tool that would act on the equivalent form. A finite-field rank
theorem, homogeneous volume estimate or an arbitrary positive-source analogy
does not replace that tool. Proving the same supplier for all divergent orbits
would instead settle the larger no-divergence target; that stronger scope is
not assumed here.

## Controls and post-mortem

The coefficient bound uses multiplier3 through
log2(3+1/X0)<8/5. At multiplier5 that inequality and the3^(n-1) evaluation
price do not transfer. The actual positive ternary cycle from2 has source
1/(1-2z), evaluated at2/3 as-3, and fails the3/5 envelope. The signed cycle
from10 has source1/(1-2z^2), evaluated at2/3 as+9; its chart x-1 reverses the
source sign. The quinary cycle from8 has source7/(1-8z^2), evaluated at2/5
as-25, and has a larger coefficient growth rate. Their literal words and
signed source identities are checked. Delta(7)=9(7-7)/4096 remains zero.

The coarse whole-orbit price avoids the fixed-word acquisition required by the
native-contact calibration. Its unresolved step is now precisely escape in
the cheap scalar kernel. The tempting repair by qualitative ternary
nonrationality fails on (E8), even with bounded positive coefficients. The
next attempt should use the literal staircase to price the selected head
class or a common-root-free image family, rather than extend the unguarded
cofactor census. The grade and its exact specialization image must be part
of that construction. No complete quantitative repair of this head price is
proved here; that quantitative construction remains open.

e4_source_control.py regenerates the complete kernels, exact image values,
head congruences, size bounds and signed/quinary controls. It passes with
Python optimization and does not use cached success as evidence.

The sharper distinct-odd-state estimate and its selected-price allowance are proved in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/graded_specialization|the graded specialization argument]].
