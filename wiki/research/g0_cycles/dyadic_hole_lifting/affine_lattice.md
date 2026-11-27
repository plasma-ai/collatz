---
name: research/g0_cycles/dyadic_hole_lifting/affine_lattice
desc: "An exact gcd criterion for zero-sum norm certificates of every height, and a literal residue-restricted map whose cycles would defeat them all."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-27T01:54:05Z
---

# research/g0_cycles/dyadic_hole_lifting/affine_lattice

***

The [[theory/g0_cycles/L2289_global_lowbit_selector/_index|global rational selector]]
is refuted by sparse cycles, on which the stated pair, canonical
triangle and height-three tests miss. These cycles have four-point
certificates; failure of every bounded family is not proved.
A stronger failure would be structural: a rational cycle on
which no zero-sum combination of any height certifies
nonintegrality. Suppose all reduced numerator states n_i share a residue
-d modulo M and x_i=n_i/d. Then every integer coefficient vector
of sum zero has value in (M/d) Z. If gcd(d,6M)=1 and
1<d<=strip23(M), every nonzero such value has two-prime norm at
least one. Pairs and odd-coordinate lowbit circuits are included.

[[theory/g0_cycles/L2290_literal_affine_lattice_reduction/_index|L2290]]
proves the exact reduction with M=2^delta-1. It preserves the same
ordinary integer at every row, using n=2Mz-d. The resulting partial
map is

\[
 G_{\delta,d}(z)=\frac{3z+dS_r}{2^{\delta r+1}},
 \qquad S_r=\frac{2^{\delta r}-1}{2^\delta-1}.
\]

Retain a branch exactly when its value is integral. This condition
forces the original image to be odd, so r is unique and the exponent
is the literal valuation. The r=0 branch is precisely even z and
equals 3z/2. Every retained odd branch, r>=1, strictly decreases z.
An inadmissible branch is an exit; it is not replaced with another
edge satisfying a residue test.

The finite first test uses delta=3,5,7, every admissible d<=31,
and every odd starting numerator n<=200000 with n>d,
gcd(n,d)=1 and n=-d modulo M. There are 20 parameter pairs.
Each path is followed until exit, an already settled path, a cycle,
or the explicit bounds of 10000 steps and 256 numerator bits. The
complete replay finds no retained cycle and no exhausted path. It
also checks the conjugacy and the strict odd-branch inequality on
every retained row. This is a finite first test, not an all-period
obstruction. Its complete deterministic recipe is in the research
evidence helper `util/lattice.py`, called by `evidence/main.py`.

The next exact question is whether this literal map has a positive
cycle with gcd(z,d)=1 in the stated parameter range, with no finite
height or period ceiling. Such a cycle would defeat every zero-sum
norm test at every height, while its states x=n/d would remain
nonintegral and would not refute L526. Alternatively, a denominator obstruction might
exclude all d<=strip23(M) on these cycles. Neither input is available.

The branch inequality alone does not settle the question. Even runs
increase z by repeated factors of 3/2; odd retained branches decrease
it by the displayed exact rational expression. A proof needs a bound
on their combined product and forcing on one closed integer orbit.
No such global balance inequality has been obtained. This explicit
map supplies a concrete continuation without asserting that the
finite absence of cycles predicts uniform absence.

## The gcd criterion for every height

Let x_i=n_i/d be a primitive positive rational cycle in lowest common
terms, so gcd(d,n_0,...,n_(K-1))=1 and d is prime to six, with minimum
above one. Let G' be the gcd of all n_i-n_j and Q=strip23(G'). The
values of zero-sum integer combinations sum(b_i*n_i) are exactly the
multiples of G'. Hence the least two-prime norm of a nonzero zero-sum
combination of the states is exactly Q/d.

Moreover Q=strip23(G) and Q divides 2^h-1, where G=gcd_i(n_i+d) and
h=gcd_i(a_i-1). All n_i are congruent to one residue r modulo Q. A
prime p dividing Q and r would divide every n_i, and then the row
2^(a_i) n_(i+1)=3n_i+d would give p|d, contrary to lowest terms. So r
is a unit modulo Q, and the rows give r(2^(a_i)-3)=d modulo Q for
every i. Some a_i equals one, since otherwise
2^E>=4^K>product(3+1/x_i)=2^E. That row gives r=-d modulo Q, so Q
divides every n_i+d and hence G. Conversely G divides each
n_i-n_j, so strip23(G) divides Q and equality follows. Then
-d(2^(a_j)-3)=d gives
d(2^(a_j)-2)=0, and d is a unit modulo Q, so Q divides
2^(a_j-1)-1 for every j and hence 2^h-1.

Consequently, if h=1 and d>1 there is a zero-sum certificate of norm
1/d, generally with large coefficients. All zero-sum certificates
fail exactly when Q>=d. This forces every exponent to be congruent to
one modulo the order of two modulo Q, and Q>=d>=5 forces h>=3.
The cycles of the displayed literal map force Q to be a multiple
of strip23(2^delta-1); equality is not required or asserted. On an
ordinary integer cycle d=1 the minimum Q/d is at least one, so this
calculation supplies no exclusion. That is a limitation of the gcd
argument, not an impossibility theorem for all larger certificate
families. This generalizes the
earlier pair-ideal remark, the case where exponents one and two occur.

## All-phase gcd and an outside-bound control

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/immunity|immunity
continuation]] also proves the lower divisor M/gcd(M,D) of G and gives
a single-drop exclusion with its published logarithmic premise explicit.
These concern ordinary zero-sum content. The
[[theory/g0_cycles/L2299_annular_content_gap/_index|annular content can be larger]],
so that separate kernel cannot use this criterion without an additional lift.

There is a useful elementary restriction on the arithmetic parameter.
For any reduced positive rational cycle x_i=n_i/d, let
G=gcd_i(n_i+d) and h=gcd_i(a_i-1). A cycle with minimum above one
cannot have all a_i=1, so h is positive. Reducedness gives gcd(G,d)=1.
Putting m_i=n_i+d in the row yields

\[
 2^{a_i}m_{i+1}=3m_i+(2^{a_i}-2)d.
\]

Thus G divides 2*(2^(a_i-1)-1) for every i. Taking their gcd,
including zero terms where a_i=1, proves
G divides 2*(2^h-1). The exponent-gcd identity follows by the
Euclidean algorithm. A qualifying lattice cycle would have
2M dividing G, hence G>=2M>2d. Consequently a bound G<=2d for
all positive rational 3x+1 cycles with minimum above one would
rule out this entire counterconstruction. That bound is unproved
here; the divisibility restriction does not imply it.

The denominator restriction cannot simply be omitted. The exact
cycle

\[
 (211,323,491,743,1121)/13,
 \qquad w=(1,1,1,1,4),
\]

has delta=3, M=7, every numerator congruent to -13 modulo seven,
minimum above one, gcd(13,42)=1 and G=14. It fails d<=M because
13>7. The pair difference 112/13 has norm 7/13<1, so even a pair
certifies its nonintegrality. Its projected states are
(16,24,36,54,81): four even increases followed by a retained
odd decrease close the cycle. This demonstrates why the branch
directions alone cannot provide a general prohibition. The exact
rows and failed denominator condition are checked by the lattice
helper. No qualifying source fixture or denominator theorem is
assumed from this comparison.
