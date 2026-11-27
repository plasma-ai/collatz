---
name: research/g0_cycles/shared_integer_values/arithmetic_selection
desc: >-
  Exact shared-value selection, forced zero relations and sharp row propagation; the open link is an incompatible integer condition or an integer-preserving smaller cycle.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T02:06:36Z
---

# research/g0_cycles/shared_integer_values/arithmetic_selection

***

This is an author-recorded argument toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of all
nontrivial positive integer cycles]], with its failed implications and
remaining inputs stated explicitly. Keep one ordered finite set of distinct
odd integers y>1 and its single connected successor matching. Relabeling in
orbit order, the actual rows are 3y_i+1=2^(e_i)y_(i+1). A rational center,
an independent lift on each edge, or a collection of residue classes does
not supply those ordinary integers.

## Complete sketch and standing

1. **Held:** fixed shared integer rows permit exact affine subtraction,
   both forward and backward. Fixed bounded domains around a nonintegral
   assigned center empty; this alone does not establish nonintegrality
   for every assignment. The [[research/g0_cycles/shared_integer_values/_index|domain
   argument]] states the precise fixed-point limitation.
2. **Held conditionally:** the positive unit product identity, together
   with the exact effective-logarithm premise recorded in
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], gives
   min y<174 K^(143/10). The source qualification remains part of this
   premise. [[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170]]
   separately handles a narrow spread; there is no general spread bound.
3. **Held conditionally, at every spread:**
   [[theory/g0_cycles/L2172_balanced_collision_rank/_index|L2172]] forces
   a large-dimensional space of balanced equal-subset-sum relations for
   large K. It does not force a small *nonzero* sum.
4. **Held, using connectivity:**
   [[theory/g0_cycles/L2173_sharp_row_propagation/_index|L2173]] proves
   that differences of actual equal-exponent rows span all coordinates
   after at most J transports, where J is the number of exponent labels.
   The bound is sharp on positive rational cycles and satisfies
   J(J-1)<3K/2 for a hypothetical target integer cycle.
5. **[GAP 1]:** use the ordinary integer constraints to produce a row
   whose coefficient gcd fails to divide its right-hand side. Rational
   spanning alone does not do this. A uniform such conclusion for all
   target cycles is equivalent to the target, not a confirmed weaker
   keystone. The arithmetic gap is exposed below.
6. **Alternative [GAP 2]:** construct a genuinely smaller nontrivial
   positive integer cycle from a hypothetical minimal one, retaining
   forcing one. Balanced corrections repair a convex averaging failure,
   but [[theory/g0_cycles/L2174_averaging_integrality_obstruction/_index|L2174]]
   shows that their averages can still be fractional. Integer-preserving
   closure, a strict maximum or diameter improvement and the nontrivial
   endpoint all need proofs. Distinct deterministic cycles cannot share
   an endpoint, so a second cycle within a minimal-diameter source's
   interval would suffice; period need not decrease. A short rational
   cycle does not fill this link.
7. Either a complete Gap 1 certificate, or a descent with every requirement
   in Gap 2 proved, would exclude all remaining cycles and yield L526.
   Neither conclusion is established here. The
   [[research/g0_cycles/shared_integer_values/adaptive_arity/_index|adaptive
   arity argument]] refutes the all-rank four-value implementation of
   Gap 1, proves a prefix zero-or-detector repair, and isolates its
   unresolved small-denominator global-zero branch.

## Exact residue selection and its finite scope

Write a rational comparison center as y_i=P_i/Q with common reduced
denominator Q coprime to 6. For an integer numerator N!=0, let core(N)
remove all factors of 2 and 3 from |N|. An ordinary integer set has Q=1,
so core(N)/Q cannot be below one. Exact zeros are separate objects and
cannot be used as nonintegrality certificates.

For a finite window of the same actual values, form distinct r-subset
sums and sort their integer numerators. Within each residue class modulo
M=2^s3^t, adjacent distinct sums attain the least positive difference.
Thus this algorithm exactly minimizes |N|/(QM) on any specified finite
grid of moduli. It does not prove the unrestricted minimum of core(N)/Q
unless all relevant valuations are covered. In a window of length lambda,
more than floor(r lambda/M)+1 distinct integer r-sums in one residue class
would force a nonzero difference strictly below M, an impossibility. A
count of subsets cannot replace a count of distinct sums.

On the literal 306-state comparison in
[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_index|L2171]],
the grid s>=1,t>=0,2^s3^t<=2^36 has 416 moduli. Exact integer sorting gives
the following minima on that grid. Positions are zero-based in its retained
word; a positive sign denotes the first subset.

| Window and subsets | Distinct sums | Signed positions | Valuations (2,3) | Certified interval for the minimum |
| --- | --- | --- | --- | --- |
| 100 least values, r=1 | 100 | +279-271 | (1,13) | (1478/1000,1479/1000) |
| 100 least values, r=2 | 4950 | +256+264-259-262 | (1,9) | (4527/10^6,4528/10^6) |
| 60 least values, r=3 | 34220 | +241+245+272-255-239-240 | (10,3) | (6024/10^8,6025/10^8) |

The evidence retains the exact rational values, reconstructs the center
from its word and reruns the finite grid. These are selected-grid minima,
not global optima. The second witness is -3/2 times the four-value witness
already retained in L2171, illustrating extra valuation beyond a common
context. Integer controls give minima at least one; the offset-five and
offset-59 cycles normalized to unit forcing give 1/5 and 1/59.

## Rectangles can vanish

Place actual values on the bipartite incidence graph of their residues
modulo A=2^s and B=3^t. Four edges forming a rectangle give an alternating
sum V divisible by AB when the values are integers, with |V|<=2 Delta.
Consequently AB>2 Delta forces V=0, not an exclusion. The needed claim
that such rectangles cannot vanish is false for rational cycle centers,
for integer offset controls, and even for finite parts of a positive
unit-offset integer trajectory.

An explicit offset-17 integer cycle has

    P=(25,23,43,73,59,97,77,31,55,91,145,113,89,71,115,181,35,61),
    e=(2,1,1,2,1,2,3,1,1,1,2,2,2,1,1,4,1,3).

Its normalized unit-offset center P/17 has all states greater than one.
At A=16,B=9 every occupied cell contains one state, yet positions
(0,3,2,9) give (25-73-43+91)/17=0. Their residue pairs are
(9,2),(9,8),(11,2),(11,8), using the inverse of 17 in each modulus.
Also AB=144>2 Delta=316/17. In the literal integer offset-17 cycle,
the quartet (59,91,113,145) vanishes at A=32,B=27, with 864>316.

The ordinary positive unit-offset trajectory starting at 27 has diameter
3076 before reaching one. Its quartet (107,395,1079,1367) vanishes at
A=32,B=243, with 7776>6152. The four values after one step are
(161,593,1619,2051), still giving zero. After two steps they are
(121,445,2429,3077), giving V=324 and core(V)=1. The next three cores are
205,131,125. These are actual integer rows; closure of a nontrivial cycle
is absent, so this does not disprove a theorem using full cycle closure.

**Failure and repair:** local occupancy, a large modulus and small diameter
do not prove nonvanishing. A repair must use extra whole-cycle structure,
or retain the zero relation and derive a new arithmetic constraint from it.

## Transport of zeros and its arithmetic boundary

For a balanced cube relation c in {-1,0,1}^K with sum c_i=0 and c.y=0,
let F u_i=2^(e_i)u_(i+1). Put c_t=F^t c and b_0=0. The unit-offset rows
give

    c_t.y=b_t,       b_(t+1)=3b_t+sum_i c_(t,i).

Each b_t is an integer. Since F is a weighted permutation, the nonzero
coordinates of c_t are signed powers of two and g_t=gcd(c_t) is a power
of two. The exact equality c_t.P=Qb_t and gcd(Q,2)=1 force g_t|b_t.
Primitive division of each transported row alone therefore remains
integer-valued, for every depth, even when Q>1. Subsequent removal of
powers of two and three from a nonzero primitive value cannot make its
absolute value below one.

More generally let R=Z[1/6]. All R-linear consequences of the actual
unit-offset rows and integer-coefficient zero relations have constants
in R. If such a consequence has integer variable coefficients, its value
on P/Q lies in (1/Q)Z. Because Q is coprime to 6,

    R intersection (1/Q)Z = Z.

Thus localization at just two and three cannot create a fractional
constant on an integer-coefficient consequence of this system. This
allows arbitrarily many zero relations and arbitrary depth. It does
not cover division at primes of Q, order inequalities, or new nonlinear
constructions. For multiplier m and integer forcing c, the same argument
uses Z[1/(2m)] when Q is coprime to 2m. It preserves the sign controls.

The zero 187+883=427+643 in the offset-five cycle, normalized to forcing
one, has first eight primitive transported values
(0,0,0,0,7,17,16,27). The normalized offset-17 rectangle has
(0,0,0,0,0,-1,-2,-2). Exact evidence checks three complete periods of
each. This is a first test of the transport barrier, not its proof.

Allowing integer elimination between *different* transported rows can
expose other primes. Starting from equal pair and triple sums, forward
primitive elimination detects nonintegrality at depth two in both
normalized controls: -129255 y_16=-51521043 gives -y_16=-1993/5, and
221 y_17=793 gives y_17=61/17. Their literal integer clearings give no
bad division. These experiments validate a stronger operation, but do
not supply a uniform denominator theorem. Forward elimination need not
detect every incompatibility; the L2173 evidence also eliminates above
pivots to avoid that limitation.

## Longer circuits and forced zero dimension

A simple incidence circuit of length 2r has alternating sum V divisible
by AB and |V|<=r Delta. In a finite bipartite graph, all circuit sums
vanish if and only if each edge value has the form u_row+v_column.
To prove this, choose one potential at a root of each component and
propagate along a spanning tree. Every chord is compatible exactly when
its fundamental circuit sum is zero; the converse follows by cancellation.
Parallel edges supply length-two circuits and must also be checked.

This enlarges rectangles without assuming nonvanishing. On the 306-state
fixture, the 624 pairs A=2^s,B=3^t with s>=1,t>=0 and AB<=6 Delta include
44 above 2 Delta; all 44 incidence graphs are forests without parallel
edges. Hence that particular high-modulus circuit trigger supplies
nothing. At A=32,B=3^12 a longer circuit does give

    V=y_266-y_264+y_123-y_275+y_300-y_125+y_294-y_295+y_270-y_278,

whose core ratio lies strictly between 450/1000 and 451/1000. The finite
evidence checks its incidence cancellation and exact nonzero value.

The integer-only counting alternative is stronger than a width-limited
collision heuristic. For r=floor(K/2), let d be the dimension of the span
of all balanced equal-r-subset-sum differences. L2172 proves

    binom(K,r) <= (floor(r Delta/2)+1) 2^d,
    d > K log_2(4/3)-log_2(45 K^16(K+1))

under its cycle and logarithm premises. In particular there is a zero
relation for every K>=512, independent of spread. The reason is that a
d-dimensional affine subspace meets the binary cube in at most 2^d
points. The large collection of forced zeros remains compatible with
all equations until a further arithmetic condition is proved.

A dimension bound alone cannot establish rapid transport. For a generic
ordered integer set, take small odd values 2i+1 and a separated tail
M2^j+1, with M even and larger than the small block's possible subset-sum
range. Binary uniqueness confines every balanced cube zero to the small
block. A cyclic coordinate permutation can enlarge its support one place
at a time. This comparison lacks the actual affine rows. The stronger
actual-row sharp family in L2173 supplies the relevant obstruction to
a constant-depth bound without discarding those rows.

## What full row rank does and does not buy

With M=F-3I and H spanned by differences of positions having the same
exponent, the zero rows are MH. L2173 gives

    span{F^t MH:0<=t<=J}=Q^K.

Its eigenvector proof uses the single cyclic successor: F^K=2^E I and
the consecutive exponent-label graph. Connectivity is essential to this
proof. The actual positive unit rational words 1^N,2,...,J attain depth J
for every J>=3. Thus no constant depth replaces J by this mechanism.
The exponent-one class alone has an explicit gap criterion; in the
target range the sole nonspanning pattern repeats (1,2,2), whose primitive
center is (23,37,29)/5. The all-class theorem has no such exception.

For any actual offset-c center,

    (F^t M h).y = c sum(F^t h).

These are integer combinations of the original affine rows. Full rank
already holds for several actual integer offset and negative-forcing
controls. It cannot by itself force a bad division. If a prime divides
all coefficients but not the constant of a valid integer row a.y=b,
then a.P=Qb forces that prime to divide Q. If all prime factors used in
division are coprime to D=2^E-3^K, M remains invertible modulo them and
no such contradiction is obtained. Detecting a prime of the *reduced*
denominator Q=D/gcd(D,P_0,...,P_(K-1)) is the missing condition. Writing
Q>1 as a desired conclusion does not prove it.

For unrestricted homogeneous integer combinations, put
h=gcd_i(P_i-P_0). Their values form (h/Q)Z, so their least nonzero core
ratio is h_0/Q, where h_0 removes factors two and three from h. The
conclusion is 1/Q only with an additional argument that h_0=1. For
example, if exponent labels one and two both occur, a prime power
coprime to six dividing every difference gives from the two rows
P_0+Q=0 and -P_0+Q=0 modulo that power. It would divide both P_0 and Q,
contrary to reduced common denominator. Then h_0=1. This condition is
not asserted for every exponent word. If arbitrary, unbalanced integer
combinations are allowed, gcd(P_0,...,P_(K-1),Q)=1 alone only ensures
the numerator gcd is coprime to Q, not that it is one; the primitive
unit-offset rows additionally make gcd(P_0,...,P_(K-1)) divide Q, hence
equal one. Either unrestricted conclusion is denominator detection,
not an independent uniform exclusion.

## Averaging and the remaining integer constraint

Two states sharing a length-L exponent context with sum S agree modulo
2^(S+1). Their arithmetic mean may agree only modulo 2^S, losing final
oddness. Agreement modulo 2^(S+2) is sufficient to preserve that context
for the midpoint. The 3x-1 cycle has 17 and 37, both with exponent one
and successors 25 and 55. Their mean is 27, whose actual odd successor
is 5 after exponent four; the mean of the displayed successors is 40.
Thus averaging a branch needs its own parity condition.

For weight vectors of mass one, uncorrected transport
w_(t+1)=2^(-f_t)F w_t with a periodic positive integer word f of length l
and total H forces
lE=KH. In particular the period cannot shorten for coprime K,E. L2174
proves this and gives a repaired nonnegative periodic-weight construction on the literal
offset-59 integer cycle: balanced zero corrections compress its six
states to the rational three-cycle (1357,2183,1711)/5. All weights,
moments and corrections are explicit. The corresponding short affine
word has a unique nonintegral center, so adjusting those weights cannot
repair this same word's integrality.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure
construction]] retains multiplicities n_i with sum n_i=r and multiplier
moment sum 2^(e_i)n_i=r2^f. For r=3^h, the shared rows themselves force
every recurrent mean to be an odd ordinary integer; integrality need not
be imposed separately. The all-mass localized lattice test is exact.
Signed weights escape an explicit terminal convex hull, but leave a
global recurrence question. A useful supplier must close a second
nontrivial integer cycle with smaller diameter or maximum; it need not
shorten the period. That unit-specific supplier remains open. Neither
the offset controls nor a finite denominator search establish it.

The proposed alternative p-adic form 3^L-2^S w cannot supply this input
as stated: for integer w and L,S>=1 it is odd, so its 2-adic valuation
is zero. The symmetric form 2^S-3^L w has 3-adic valuation zero. Taking
w to be an actual transported pair ratio instead makes the first form
identically zero: positions 254 and 259 of the fixture share a context
with L=4,S=5 and ratio 81/32. A different nonzero form would require a
new, proved height bound. No external p-adic theorem is a premise here.

## Controls, evidence and consequence

The sign and forcing-one premises enter the positive logarithm defect,
the height bound and the target's mean-exponent interval. Multiplier
three gives growth base 3/2 below the binary subset count; multiplier
five instead gives 5/2. The generic residue, zero-transport and spanning
identities are not sign-sensitive exclusion arguments. Exact evidence
retains the 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and
17, the trivial positive unit cycle, and the literal offset-59 clearing.
None is rejected as an ordinary integer cycle. Normalizing an offset
cycle to forcing one explicitly sacrifices ordinary integrality.

Run `uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/evidence/main.py`
for the finite selection grids, literal rectangles and transported zeros,
incidence circuits and primitive-division comparisons. L2173 and L2174
carry separate evidence entry points; L2172's proof uses only exposed
exact inequalities, with its stated external premise. Checks are exact
integer or rational operations; explicitly identified modular ranks are
lower bounds. No discovery log or cached success is accepted as evidence.

The consequence for the whole argument is specific: zero relations are
forced without a spread bound, and uniform linear propagation has a sharp
theorem. The open step is arithmetic incompatibility or a new recurrent
component for the integer-preserving population construction. Neither
additional transport alone nor local moment feasibility proves that step.
L526 remains open.
