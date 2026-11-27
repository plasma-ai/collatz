---
name: research/g0_cycles/ordinary_cycle_surgery/sparse_edits
desc: "Full-divisor criteria for sparse exponent edits, changed-count source charges and the ordinary common-arc obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# research/g0_cycles/ordinary_cycle_surgery/sparse_edits

***

Let g>=3 be odd, c in {1,-1}, and let a positive cycle word w have
length K, sum A, numerator rho and Delta=2^A-g^K. Positivity means
c/Delta>0. Put G=gcd(abs(Delta),rho), retaining every prime power.
Rotating the word preserves G.

## Two-position redistribution

Split w=UV into nonempty arcs of lengths u,v and sums a,b. Increase
the last exponent of U by r and decrease the last exponent of V by r,
where 1<=r<last(V). Final exponents do not enter an arc's numerator,
so

    rho_w=g^v rho_U+2^a rho_V,
    rho_target-rho_w=2^a(2^r-1)rho_V.

Since G is prime to 2g, full source-conductor containment is exactly

    G | (2^r-1)rho_V  <=>  G | (2^r-1)rho_U.       (1)

The complementary equivalence follows from the source numerator
identity. On an ordinary unit-forcing source G=abs(Delta), it is full
target integer admission. On a rational source it only gives denominator
containment.

For a positive exponent word of length j and sum s, each prefix sum
is at most s-j+i. Summing the geometric series gives

    rho <= 2^(s-j)(g^j-2^j)/(g-2).                 (2)

The final exponent of V is at least r+1, which improves its bound
by 2^-r. Together with b>=v+r and a>=u this gives

    0<(2^r-1)rho_U<2^(A-K)(g^u-2^u)/(g-2),
    0<(2^r-1)rho_V<2^(A-K)(g^v-2^v)/(g-2).

The shorter arc has length at most floor(K/2). Thus the weaker,
convenient threshold

    G>=2^(A-K)(g^floor(K/2)-2^floor(K/2))           (3)

excludes every nonzero two-position equal-count edit. The factor
1/(g-2) in (2) is essential to the sharp formula; using the weaker
bound without it is valid for g>=3.

For a hypothetical ordinary 3x+1 cycle with K>=512, the
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|held
finite and global logarithm bounds]] imply an even larger Delta.
Write Lambda=A log2-K log3. If Lambda>=1, use
Delta/2^A=1-exp(-Lambda)>1/2. Otherwise use
1-exp(-Lambda)>Lambda/2. For K<2^65536 this yields
Delta/2^A>2^-36/K; for K>=2^65536 it yields
Delta/2^A>2^-18434 K^(-14/3)>2^-18434 K^-5.
The exact comparisons in the
[[theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_proof|proof
of L2939]] show both bounds exceed (sqrt(3)/2)^K. Hence

    Delta>2^(A-K)3^floor(K/2)>2^K.                 (4)

The final inequality uses A>3K/2 and K>=512. Formula (4) proves
(3) for this domain and also prevents a K-bit family from covering
all residues modulo Delta. It does not exclude a particular residue.

## Changed counts

Adding d>=1 divisions at one row gives, at the phase immediately
after that row,

    Delta_d=2^(A+d)-3^K,
    y=Delta*x/Delta_d,
    Delta_d/gcd(Delta_d,Delta) | x.                (5)

The final line is necessary and sufficient for ordinary admission.
The gcd divides 2^d-1, so the required divisor is larger than 2^A:
Delta_d/(2^d-1)=2^A+Delta/(2^d-1)>2^A. All rational phases decrease.
Deleting divisions instead raises every phase if the new defect
stays positive; otherwise the positive fixed cycle disappears.

The exact maximal source numerator at fixed K,A is
3^(K-1)+2^(A-K+1)(3^(K-1)-2^(K-1)), obtained by placing every
spare division at the first exponent. Its ratio to 2^A is less than
(2/3)((3/2)^K-1). Thus the additional condition Delta>=(3/2)^K
would put every source state below 2^A and exclude (5) directly.
This is a conditional size argument, independent of the stronger
shared-arc exclusion below; a finite count census is not used to
assert its hypothesis for all K.

A two-position repair gains s+1 divisions at a row and loses s at
a later donor, with 1<=s<e_donor. Let u be the source state just
after the gain and v just after the loss. The source arc between
them has length ell, total E and numerator C_I:

    2^E v=3^ell u+C_I.

Direct composition of the altered and complementary arcs gives

    Delta_1=2^(A+1)-3^K,
    N=3^ell u-(2^(s+1)-2)C_I,
    v-y_v=2^(A-E)N/Delta_1.                       (6)

For completeness, in the altered arc the loss at its last row
leaves C_I unchanged while its denominator becomes 2^(E-s).
The complementary arc gains s+1 divisions at its last row and
also leaves its numerator unchanged. Substitute these two affine
rows into cyclic closure and subtract the source closure to obtain
(6). Since Delta_1 is odd, admission is exactly Delta_1|N. The
integer N is odd. If N>0, the target just after the loss is smaller;
the complementary arc ending in an increased denominator then
makes the target just after the gain smaller too. Unchanged arcs
preserve that sign. Every phase therefore decreases. The gained
exponent is at least three, excluding the all-two trivial word.

These are actual-source charge formulas, not selection theorems.
[[theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_index|The
ordinary common-arc theorem]] excludes a different ordinary target
from any two edits when K>=512, including (5) and (6). Its proof
keeps the exponential growth from minimum to maximum. The general
small-period argument in the
[[theory/g0_cycles/L2912_fixed_division_path_bound/_proof|finite
remainder of L2912]] excludes nontrivial K<2900 by its minimum
bound and complete ordinary descents; the use here is that explicitly
proved remainder, not a broader reading of its named claim.
Thus the sparse obstruction covers every hypothetical source of the
minimum sketch, with the cited author qualifications.

An adjacent transfer of d divisions from a donor to its successor
has ordinary admission abs(Delta)|(2^d-1). It lowers the initial
center but has one phase above the source, an actual offset excursion.
For the native 5x+1 word133, Delta=3: the two-unit transfer to115
gives (17,43,27)->(13,33,83), while the one-unit transfer fails.
A nontrivial ordinary 3x+1 source has Delta>1: A>=3 and
2^A-3^K is 5 or7 modulo8. Its one-unit adjacent transfer therefore
fails. The native changed-count minimum17-to5 comparison for 3x-1
is retained, outside the positive logarithm hypothesis.

## Exact finite scope

The small-word replay checks 71904 valid edits on 2720 words,
including both complementary divisors and the geometric bounds.
On q59, affine9, module8, S1, S2, V7 the numbers of admitted
two-position edits are respectively 8,13,35,298,0,316. S2 is a
finite rational failure of this family. The native tests include
62 single-row edits, whose only admitted edit is the negative-sign
base leak, ten adjacent three-row pulses and 45 two-row net-plus-one
edits. No admission in those last two finite sets is asserted beyond
their tested domains. The
[[research/g0_cycles/ordinary_cycle_surgery/evidence/_index|exact evidence]] recomputes the loops and literal
targets; none of these counts supplies an ordinary uniform theorem.

The failure calls for distributed support. A long unchanged arc
still forces equality whenever its 3^L spacing exceeds both maxima.
Three separated edits may escape that bound; merely placing three
adjacent edits does not. [[research/g0_cycles/ordinary_cycle_surgery/profiles|Signed distributed profiles]]
retain both the full divisor and the strict value comparison.
