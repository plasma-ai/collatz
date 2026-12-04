---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/source_arithmetic
desc: "Fixed-schedule covariance, exact residual denominators, capped offset controls and finite-window thresholds delimit what source arithmetic still has to supply."
tags: []
sources: []
created: 2026-10-28T10:35:19Z
updated: 2026-10-28T10:35:19Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/source_arithmetic

## Fixed schedules and their exact scaling scope

Let q be positive and prime to six, and let a cyclic word have normalized
positive rational unit cycle xi of least common denominator Q. Its ordinary
realization in world q is q*xi, requiring Q|q. Fix an entire finite formal
schedule, including actual phase choices, integer weights, native negative
templates, words, clock lengths, point coincidences and homogeneous height
comparisons. Every asserted affine identity and coincidence remains a
hypothesis until supplied.

At a boundary with total weight L, the normalized output denominator
divides QL; after n formal branch steps it divides 2^n*QL. Assume each
switch has another such boundary expression. Let Lambda contain every
prime in the weight totals. If Q divides q and q', both positive worlds
are prime to six, and both are coprime to Lambda, every row is integral in
one world exactly when it is integral in the other. Outside Lambda its
denominator valuation is at most that of Q, already paid in both worlds.
At a prime of Lambda neither world pays any denominator. Neither odd
world pays a power of two. Equations and homogeneous height comparisons
scale exactly, including the negative templates.

An integer entrance and integer final return force every formal branch
to be native: the first wrong parity creates negative 2-adic valuation,
and every later shortcut step lowers it. Thus fixed successful closed
schedules transfer at this scope. For Q=1 a unit success scales forward
to every odd q; the reverse statement requires the coprimality.

This theorem does not classify all source-dependent predicates or
assert that a selector's guards transport. The original unit prefix
1101010101 forces its entry to be 683 modulo 1024, hence at least 683.
The same word has the native offset-59 cycle

    361,571,886,443,694,347,550,275,442,221.

Its normalized entry is 361/59<683, and its normalized maximum
886/59<986/13. Word occurrence alone does not pay the unit size guard
used by L8433. Numerator content of a chart also does not violate the
denominator bound: it may cancel an input denominator without
supplying source occurrence.

In particular fixed-schedule covariance does not prove that no word
property or no weaker intermediate theorem could help. The predicate
D|c is itself a word property. Only a whole supplier whose proof and
guards transfer to a certified countermodel is excluded.

## Residual denominator and prime repair

If Ly is integral and a nonempty positive formal output closes with determinant
D'=2^n-3^k, then D'y=q*c. Consequently

    den(y) divides gcd(L,D'/gcd(D',q)).

When L is supported on two and three the denominator is paid, since
D' is odd and prime to three. Integer return then forces native parity
as above. This is conditional closure, not a supplier.

If an odd prime p divides D=2^N-3^K, then

    v_p(2^(rN)-3^(rK)) = v_p(D)+v_p(r).

For completeness, write A=B+d with p|d and p not dividing B.
For r prime to p, the first nonconstant term of (B+d)^r-B^r
has valuation v_p(d), while the remaining terms have strictly larger
valuation. For r=p, the first term has valuation v_p(d)+1;
the intermediate binomial coefficients are divisible by p, and the
last term has valuation p*v_p(d)>v_p(d)+1. Iterating this step
and then using the prime-to-p part of r proves the formula.
Thus extra windings may restore a residual p-denominator.

If p divides Q, there is no containing world coprime to p, so the
fixed-schedule covariance test says nothing in that class. Outside
the coprime class, native output really can change. At q=11 the source

    8,4,2,1,7,16

has no smaller native positive cycle below 16. Weights 3:2 against
the preceding source phase give the closed formal word 000101 with
rows

    56/5,28/5,14/5,7/5,38/5,19/5.

Its height is smaller but its original integrality fails. Scaling
the entire construction into q=55 gives native source
(40,20,10,5,35,80) and native output (56,28,14,7,38,19).
This is a different offset, not a repair at q=11 or at q=1.

For total weight L, multiplying a formal rational output by L gives
native dynamics at offset qL. The full graph 1<=x<L*M finds every
cycle in this cap, with no return-time cutoff. Divisibility by L is
still required before accepting an original-q output.

| Original q, source minimum | L | Smaller same-ratio cycles at qL | Two-phase realizations | Original-q integral returns |
| --- | ---: | ---: | ---: | --- |
| 5,187 | 5 | 0 | 0 | none |
| 5,187 | 25 | 0 | 0 | none |
| 5,187 | 71 | 7 | 6 | none |
| 71,3985 | 5 | 5 | 1 | none |
| 149,667 | 149 | 0 | 0 | none |
| 1753,6431 | 5 | 3 | 1 | none |

The table checks all positive two-phase splits of each specified total,
and all possible output periods under the cap. It excludes these
classes on these sources, not every determinant-prime scheme.
At q=1753, phases 0 and 11 with weights 3:2 give 40319/5 and a
complete smaller rational return. The output numerators at qL are

    40319,64861,101674,50837,80638.

Four output windings match the source type (20,12). Every height and
the whole carry identity are paid, but 5 does not divide 40319.
The original-lattice guard fails at the entrance.

## Exact capped controls and the convex-mean limit

The bounded graph must include multiples of q, especially (q,2q).
For instance the q=7 source (5,11,20,10) has the smaller terminal
cycle (7,14), whose maximum lies in [5,20). A test deleting multiples
of q cannot certify isolation.

For the exact 94 candidates in the evidence asset, define isolation as
absence of a native cycle Y with

    min(X) <= max(Y) < max(X).

Exactly 31 candidates satisfy this predicate. This is a checked finite
list, not a complete census of an infinite family. Surviving controls
include

| q | Source minimum | Source maximum | Type |
| --- | ---: | ---: | --- |
| 5 | 187 | 4162 | (27,17) |
| 71 | 3985 | 52174 | (27,17) |
| 355 | 30449 | 175982 | (27,17) |

The only native positive cycle below the q=149 source maximum 11596
is (149,298); below the q=1753 source maximum 25868 it is (1753,3506).
All these assertions use every vertex below the respective cap.

A strict convex source-phase mean boundary is at least the source
minimum. Isolation therefore excludes a complete strict descent of
this form. Native negative templates can put the boundary below that
minimum, and point switches can change type; the complete q=5
construction in L8437 is outside the excluded class.

The constructive saturation result
[[theory/models_computation/L8436_positive_phase_mean_saturation/_index|L8436]]
explains why increasing unrestricted multiplicities cannot by itself
select a return. The evidence constructs all 3974 strict interior
integers of the source through 187, plus nine selected seeds on the
three other sources, for 3983 exact positive-weight means.
The seed 188, with total weight 3^38 in that construction, eventually
enters the cycle through 19 and does not close at 188. The smallest
selected interior seeds at q=295,149,1753 leave their source caps.

A successful calibration at q=295 uses source

    3854,1927,3038,1519,2426,1213,1967,3098,1549,2471

and weights

    17202832,1737558,3087721,2139211,2139211,
    8183344,2139211,2139211,2139211,2139211.

Their total is 3^16 and mean 2714. The native output
(2714,1357,2183,3422,1711) has maximum 3422<3854, and two output
windings match one source winding. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions|explicit denominator-nine calibration]]
gives the same output with smaller weights. Neither construction gives
a universal unit selector.

## A finite-window threshold that is exactly integrality

Let xi_i=X_i/q be a positive rational unit cycle with q odd and put

    r_i = X_i*q^(-1) modulo 2^k,       0<=r_i<2^k.

If r_i<=xi_i for every phase and 2^(k-1)>max_i xi_i, then every xi_i
is an ordinary integer. Conversely every positive integer cycle
satisfies r_i<=xi_i at every precision.

To prove the forward implication, r_i has the native parity of xi_i.
Let t_i be its literal unit step. Monotonicity gives
0<=t_i<=xi_(i+1), and the affine equation gives
t_i=r_(i+1) modulo 2^(k-1). Both integers lie in an interval
shorter than that modulus, hence are equal. Thus the r_i form a
closed native integer path with the same word. If one row were zero,
all subsequent rows would be zero, contradicting the odd letter in
a positive rational cycle. The affine return has a unique fixed
point, so r=xi. The converse follows from least nonnegative residues.

At the stated high precision, the all-phase test is precisely
integrality, not a weaker bridge. A proper finite precision is
different: the q=355 source through 30449 passes k=6 because its
normalized minimum exceeds 64, yet is not an ordinary unit cycle.
The evidence checks the threshold on all 31 certified candidates
and terminal scales. It neither supplies nor refutes an adaptive
local guard combined with a restrictive surgery grammar.

## Literal prefix and controls

The 4079 source with the native -17 template gives the integral mean
path

    2031,3047,4571,6857,10286,5143,
    7715,11573,17360,8680,4340,2170.

Every mean lies strictly between zero and its own source row; the
source ends at 4357, the template returns to -17, and the closing
defect remains 2170-2031=139. The separate point guards at 4079 in
L8437 do not cancel this defect.

The retained control battery includes native 3x-1 cycles through
5 and 17, native 5x+1 cycles through 13 and 17, rational unit cycles
19/5 and 5/7 in their original offset realizations, terminal repeats
and scaled terminal sources. For multiplier five, both displayed
determinants are 3; powers of three therefore do not automatically
pay a mean denominator. Negative offsets change the height and
positivity hypotheses. Scaled nonprimitive sources have a different
affine lattice. No denominator clearing is counted as original
unit integrality.

The [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact evidence entry point]]
reconstructs all controls and specified finite domains. The infinite
arguments on this page are author-recorded and have no independent
review warrant. The remaining task is the source-conditioned cyclic
attachment in the [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/_index|guarded coincidence sketch]].
