---
name: research/g0_cycles/integer_return_cells/limits
desc: "Exact failures of scalar capacity, small-core and narrow literal-dictionary arguments, with the remaining W and short-alphabet scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:41:50Z
---

# research/g0_cycles/integer_return_cells/limits

Each obstruction below names the inference it defeats. None is an
obstruction to every closed-source fold or a refutation of L526.

## Offsets contain information scalar spacing loses

At a middle state the past/future cylinder is a single class r modulo
M=3^(past length)2^(future exponent sum+1), as derived in
[[theory/g0_cycles/L2435_integer_cell_closure/_proof|the integer-cell proof]].
Intersect the inverse images of [m,X] under every prefix and suffix,
obtaining [a,b]. Its exact capacity is

\[
 \max\left(0,\left\lfloor\frac{b-r}M\right\rfloor
                -\left\lceil\frac{a-r}M\right\rceil+1\right).
\]

Distinct phases of one primitive ordinary source require distinct
integers. Summing these capacities over its distinct complete contexts
is therefore a necessary consumer. The fixed 41-step word in
`evidence/assets/words.json`, under `offset_separation`, has
265<m<266, 142831<X<142832 and all 41 length-11 contexts distinct.
Since 3^11>X-m, scalar spacing merely yields K<=41. The exact
past-only capacity is 18. Keeping all intermediate guards gives
capacity 11 at each of the twelve cuts of that same length-11 word.
Moving a cut within a fully guarded word is an affine bijection of
its integer realizations, so those equal capacities are not independent
factors to multiply. This source is positive rational and nonintegral.

At each fixed clock, different contexts that name the same residue cell
must be merged. The [rank witnesses](../../../theory/g0_cycles/L2435_integer_cell_closure/cells.md)
show why neither the highest layer nor independent layer counts suffice.
The full simultaneous inverse test preserves information they discard.

## Narrow one-return dictionaries

Consider one common affine map h(x)=ux+v sending each of
P=(1,2), Q=(1,1,3), D_phys=(1,2,2), R=(1,3,1), V=(1,3,1,1)
to a positive-exponent word with that return's same K and A and
no increase in the number of exponents greater than one. Require
the literal affine conjugacy identity at each complete return.

For a source carry c, target carry c' must satisfy
c'=uc+v(2^A-3^K). The possible target P carries are 5,7; the
possible target Q carries are 19,31,49. Hence

\[
 u=(c'_Q+5c'_P)/44,\qquad v=5u-c'_P.
\]

There are only six candidate slopes. Since D_phys has carry 23,
its target carry is c'_Q+4u. Its integrality discards all but u=1
and u=3/2. Checking R and V leaves exactly h(x)=x and
h(x)=(3x+1)/2. Both preserve each return's descent count exactly.
The shared evidence enumerates every positive composition with the
required K,A and verifies this complete finite conclusion.

Thus no strict descent exists in this particular dictionary class.
Longer context, type-dependent maps, grouped returns, changed K,A,
or a cyclic selector among several target words are outside its
hypotheses. The result does not obstruct those repairs.

## The whole carry core need not be smaller than its conductor

Put E=(2) and y=(x+5)/6. Then P acts as y to 9y/8, and E^t
acts as y to (3^t y+4^t-3^t)/4^t. For a switched cyclic word
P^(r_1)E ... P^(r_J)E, start at a longest P run and let
Delta=2^A-3^K. The forced factor gives the integer carry core
N''=y Delta/8^(r_1), even when the source is only rational.

The frozen 136 run lengths in `evidence/assets/runs.json` contain
60 threes and 76 twos. They give K=800,A=1268 and
9235<min x<9236. If rho is the physical carry numerator, then

\[
 \gcd(\Delta,\rho)=12965=5\cdot2593,\qquad
 \gcd(\Delta,256^{76}-243^{76})=65,
 \quad256^{76}-243^{76}\equiv726\pmod {2593}.
\]

Moreover 3<N''/Delta<4 and N'' is not divisible by Delta.
This refutes a small-core bound based only on rational closure,
real guards and run counts. It does not refute an ordinary-only
bound. A count-only conductor cancellation also fails here.
[[theory/g0_cycles/L2436_top_clock_forcing_tail/_index|The positive-tail
construction]] retains the discarded terms and so does not use either
false inference.

## Restricted classes and finite cutoffs

[[theory/g0_cycles/L2438_w_return_finite_band/_index|The complete W
consumer]] excludes 2^512<=K<2^327680 using the retained finite
continued-fraction certificate, and all K>=2^512 with
Lambda>=K^(-1/4) without that certificate. The unrestricted W class
still has the small range and the very-small-defect infinite tail.
The separate
[[theory/g0_cycles/L2431_large_exit_w_cycle_exclusion/_index|large-exit
exclusion]] and
[[theory/g0_cycles/L2432_short_w_return_frequency/_index|frequency
restriction]] do not exclude every small-period W cycle.

No Legendre shortcut starting at K=2^88 is proved here. Its proposed
continuous sufficient comparison at Lambda=log2/(2K) remains positive
even at log_2 K=112; that numerical diagnostic is neither an actual
(A,K) counterexample nor a certified replacement cutoff. The finite
range cannot be closed by copying an unsupported threshold.

For the complete P/Q/D_phys/R/V fold,
[[theory/g0_cycles/L2430_complete_short_return_fold/_index|L2430]] retains
all incident rows and the new carry decorations. Its numerical consumer
still has 90 necessary pairs and an infinite tail; the largest retained
minimum cap is 984572810980 at n=79080,c=32377,K=190537,A=301994.
These are numerical necessary conditions, not ordinary cycles.

## Rank-break forcing cost

The exact L2430 gap cycle has N=n-1 gaps and total width W'. If B
is the cyclic carry-label break count and F counts nonzero forced
rows after the two boundary rows are combined into the bridge,
then 1<=F<=B-1. The forced rows use total denominator exponent
at most 5F+3: all but the one bridge have exponent at most five,
and the bridge has exponent eight. The homogeneous runs therefore
use at least A-5F-3. Their initial integer gaps are divisible by
the corresponding powers of two, and AM-GM gives

\[
 W'\ge F2^{(A-3)/F-5}
       \ge(B-1)2^{(A-3)/(B-1)-5}.                \tag{1}
\]

The second inequality follows since x2^((A-3)/x) decreases on
1<=x<=n-1, using A-3>=3(n-1). If B*l<n and
3^(2l+floor(cl/n))>W' were simultaneously true, then A>3B and
A log2>K log3 would make (1) imply W'>(B-1)W'/32. Thus B<=32.
For n>=2^18 this is inconsistent with L2430's W'<4m/27 and
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
ordinary minimum bound]]: the resulting inequalities are

\[
 \log_2 W'>(3n-3)/31-5,\qquad
 \log_2 W'<18433+6\log_2(3n).
\]

The base comparison on 2^18<=n<2^19 is exact and the linear
lower bound grows faster thereafter. This is a necessary lower
restriction on B, not an upper supplier and not a closure of the
finite range. An ordinary upper bound contradicting (1) would remain
a possible repair. The assumed threshold m much larger than n^3
has not been proved, and m>n^2.7 would not imply it.

## The retained clock moment

There is also a distribution-sensitive height inequality for the full
reset-free representation of
[[theory/g0_cycles/L2433_reset_avoiding_cut/_index|L2433]]. In its band
[B,2B), let n_a count physical descent endpoints with normalization
clock a. Then

\[
 B\Lambda<\frac{16}{5}(2B)^{3/8}
                  \sum_a(2^a n_a)^{5/8}.                    \tag{2}
\]

To see this, the reset increment at the preceding clock a_old is
2^(a_old)(2^q-1). If E is the following block's homogeneous
denominator exponent and its terminal clock is a, the complete clock
identity is a_old+q=E-s+a. Since its raw reset Y and endpoint U'
both lie in [B,2B),

\[
 2^{a_{\rm old}}(2^q-1)
 <2^a2^{E-s}=2^a(3/2)^sY/U'<2^{a+1}(3/2)^s.
\]

Within a single clock class the original endpoints 3^s t are distinct
positive integers below 2B/2^a. Sort their s in decreasing order and
apply j3^(s_(j))<=2B/2^a. Using (3/2)^s<3^(3s/8) and integrating
j^(-3/8) gives that class's contribution less than
(16/5)(2B)^(3/8)(2^a n_a)^(5/8). Finally
B Lambda is less than the sum of all reset increments, which proves (2).
This counts original descent endpoints within each class; it never
declares all expanded normalized positions distinct.

The weight 2^a is the remaining cost. Dropping it is unsupported;
neither a polynomial bound on this moment nor a successful joint
language estimate is known. Exact cells retain the same clocks, so
they offer a possible way to pay this cost together with context
occupancy instead of separately through a maximum-height bound.
