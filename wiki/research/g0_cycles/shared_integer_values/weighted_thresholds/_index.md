---
name: research/g0_cycles/shared_integer_values/weighted_thresholds
desc: >-
  Weighted cuts retain literal unit rows and shared vertices; rectangle and
  block tests expose restricted obstructions, while certified affine roots
  coupled endpoints and ordered transported capacities retain the unresolved
  global closure comparison.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-29T22:37:41Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|balanced_cuts/]]: Balanced value modules, mechanical pair certificates and bounded unequal weights repair restricted cut failures while leaving strictness at denominator one open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression|block_compression]]: Literal-unit carry divisibility and interval-residue compression for equal-gain block alphabets, with a record-period obstruction to the contracting-block extension.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts|certified_cuts]]: Collective two-incidence cut certificates, exact affine nonvanishing and residue amplification, with their zero-root and selector limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles|context_rectangles]]: Two-incidence context rectangles, exact zero examples, a failed mismatch supplier, and the remaining affine selection and scale gaps.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals|coupled_intervals]]: A closed record-phase height bound, two-incidence integer thresholds, counterexamples to independent selection, and the exact common-anchor comparison still requiring a global exclusion.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|cut_coupling]]: Collective incidence matching, unequal affine weights and literal-unit completion repair finite local failures while leaving the nonzero strict-cut supplier open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/diagnostics|diagnostics]]: Exact controls, carry counterexamples, switch-chain limitations and residue-weight failures for the weighted threshold supplier.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|evidence/]]: Exact finite checks of weighted detectors, affine cut roots, closed antichains, transported intervals, coupled endpoints and literal controls.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered_capacity/]]: Ordered transported residue capacities separate independent window shadows; their height-dependent strict sign remains open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|rank_lifts/]]: Minimal shared integer lifts give commuting nonlinear threshold refinements and finite residue detection; exclusion of zero absorption for ordinary positive unit sources remains open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root_continuation]]: Integral cut roots realize their local prefixes, large closed-source affine classes can share one root, and global continuation or distinct-class incompatibility remains open.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/_index|rotation_pairs/]]: Shared rotation differences exclude two disagreement cuts and expose a restricted three-site cancellation problem.

***

The target is to exclude every nontrivial positive integer cycle of
the odd map U(y)=(3y+1)/2^v_2(3y+1). Keep one set of actual shared
values and its connected successor matching. A threshold sees each value
in both its incoming and outgoing equation. Rational unit cycles are
comparison objects, not ordinary integer countercycles.

Write 2^e_i n_(i+1)=m n_i+c. For a positive rational unit comparison
take m=3, c=q, y_i=n_i/q in common reduced form, E=sum e_i and
D=2^E-3^K. For nonzero integer s, put
core(s)=abs(s)/(2^v_2(s)3^v_3(s)); since q is prime to six,
core(s/q)=core(s)/q. Ordinary integrality gives core(s)>=1.

## The complete implication and the open supplier

1. A nontrivial ordinary cycle gives K>=2 distinct odd values y_i>1
   with literal-unit rows and D>0. An edge goes up exactly when e=1.
2. The weighted cuts below retain both incidences and give exact
   identities. They hold on rational unit cycles too; an identity is
   not yet strict slack.
3. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts|collective
   cut construction]] extends context rectangles to equal-size subsets,
   retaining both incidence residues and their joint carries. A small
   divisible cut must vanish on an integer source. Its simple coefficients
   give a unique affine root; positive-affine certificates and inadmissible
   roots exclude it. **[GAP 1]** Supply such a cut or control its zero.
4. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root
   continuation repair]] treats a positive integral zero as one actual
   integer to propagate. L2589 proves it realizes its whole support
   prefix; the amplified residue protects additional rows. L2590 and
   L2592 show that even large short classes can share a compatible root,
   and L2591 embeds ordinary prefixes in closed rational sources.
   **[GAP 2]** Force a failure beyond the protected prefix or an
   incompatible equation. Reanchoring one equation only recovers the
   full closing defect. The
   [[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|weighted
   coupling repair]] allows distinct vectors and integer multiplicities:
   L2593 gives its exact affine-rank criterion, and L2594 defeats a
   fixed-simple-arity failure inside its original prefix. L2595 completes
   any nonzero small input using a balanced literal-unit constant, but
   leaves a zero input exactly on the strict boundary.
5. In parallel, the
   [[research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals|record-phase
   branch]] uses H=K/[3(1-rho)] and two-sided CRT residues. Transport
   [1,H) through the actual literal rows. The claim that independent
   phase intervals must be empty within logarithmic window depth is
   false (L2587), even on a closed primitive rational source outside
   the rectangle class. The
   [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered
   capacity repair]] intersects windows at each phase and couples the
   choices by the actual rank order. L2623 separates independent
   fillings from ordered feasibility; L2624 obstructs every fixed
   depth, while the height-dependent supplier L2625 remains open.
6. Coupling the two uniquely forced endpoint candidates restores the
   actual shared starting value. L2588 proves that nonempty endpoint
   intervals and equal prefix pullbacks are exactly integer closure.
   **[GAP 3]** Exclude that compatible case on every nontrivial ordinary
   unit source. This gap is equivalent to the target. The complete
   prefix coefficients retain the full global arithmetic.
7. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/_index|balanced
   module and bounded-weight construction]] distinguishes the balanced
   minimum C(b)/q from the unrestricted minimum 1/q. L2597 excludes
   the exact mechanical-word family. For words with exponents one and
   two, L2598 supplies an automatically nonzero balanced cut of value
   2/q with coefficients at most 6*2^max(e_i), independent of length
   and denominator. At q=1 its value is exactly two; value-preserving
   rounding does not provide strictness. Words without exponent two
   require additional coverage.
8. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|shared-rank
   lift construction]] changes the selected profile through bounded
   nonnegative threshold digits. L2599 gives exact commuting binary
   and ternary row refinements for every positive exponent word.
   L2600 detects each nonintegral source at an admissible modulus
   above its height bound. **[GAP 4]** Exclude zero absorption for
   the actual rank of a nontrivial positive unit source. Integer
   controls reach zero; the quotient invariant merely recovers q.
9. The integer consumers are proved: a nonzero integer combination
   cannot have core below one; actual roots and endpoint pullbacks
   cannot be incompatible. No universal
   strictness supplier has been proved. The earlier equal-gain block
   exclusions remain valid at their stated scope (L2585, L2586).

Separated combinations remain an alternative: positive terms above a
rank cut and negative terms below it, with at least as much positive
coefficient mass, force a nonzero value. But
[[theory/g0_cycles/L2580_separated_core_minima/_index|L2580 shows that
unbounded multiplicities have minimum core 1/q]], so existence alone
merely recovers the target. The bounded four-value and six-value tests
below supply examples, not a universal arity bound. The coefficient
bound of L2598 allows support over the whole source and requires both
exponents one and two; it leaves the strict-size question open.

None of these gaps is claimed to be a strictly weaker keystone. All new
derivations are author-recorded; L2586 inherits its explicitly named
published Rhin input. L526 remains open.

## Exact weighted cuts and the two incident coordinates

For any source-dependent weight lambda_i and a proper threshold t, let
I_i=1_(n_i<t). The closed matching gives

    sum_i I_i[lambda_i(m n_i+c)-lambda_(i-1)2^e_(i-1)n_i]
      =sum_i (I_i-I_(i+1))lambda_i(m n_i+c).

This is a weighted crossing identity. Summing over cuts can produce a
source-dependent potential; that observation is not a classification of
all such potentials. Fixed residue tags need not be scale invariant:
scaling the offset-five vertex 19 to 133 changes its residue modulo four.
Only weights with the stated covariance may be transported unchanged.

The branch-centred coordinates and their switch coupling are

    A_e(n)=(2^e-m)n-c,       2^e A_e(n_next)=m A_e(n),
    (2^b-m)A_a(n)-(2^a-m)A_b(n)=c(2^a-2^b).

Here a and b are the incoming and outgoing exponents at the same actual
n. In particular A_a(n)=m(n_prev-n) and
A_b(n)=2^b(n-n_next). For m=3 these have the corresponding drop cores.
Multiplying the centred rows gives

    2^E product_i abs(A_(e_(i-1))(n_i))
      =3^K product_i abs(A_(e_i)(n_i)),

when no factor vanishes. Its product floor is weaker than the individual
core floors. The only positive odd unit branch centre is n=1 on e=2.

For the turning-point version,
[[theory/g0_cycles/L2583_centre_denominator_mask/_index|L2583]]
keeps the denominator that centre clearing can hide: if
C=lcm abs(2^e-3) and Q is the cleared turning sum, then
gcd(D,Q)=(D/q)gcd(q,C). Thus D|Q means q|C, not generally q=1.
The normalized cycles (19,31,49)/5 and the offset-five seventeen-cycle
both satisfy D|Q despite q=5.

The restricted row-span observation is also exact. A combination of
the rows with coefficients in Z[1/6] has value c times an element of
Z[1/6]. For c prime to six, its nonzero core retains the c factor.
This says nothing about arbitrary nonlinear, source-conditioned choices.

## Separated detectors and joint residue-height counts

At a cut, form all sums L of a distinct low values and all sums H of
a distinct high values. For M=2^r 3^s define

    N(cut,a,M)=# {(H,L): H=L mod M, 0<H-L<qM},

using the cleared integer numerators. A positive count gives a detector:
core(H-L)/q <= (H-L)/(qM)<1. Conversely any such separated tuple
detector is counted at its full smooth part. This is a nonlinear
correlation with an essential real window, not an unweighted crossing
count.

The word

    (1,1,1,1,1,1,2,1,2,2,6,2,1,1,1,1,2)

has K=17, E=27, q=5077565. Use positive indices (16,3) and negative
indices (11,13). The numerator difference is 2836422656, with valuations
(v2,v3)=(13,0). Its normalized core is 0.068190756789918. At the cut
after the three least values, a=2 and M=8192 give exactly one congruent
pair, which fits the real window.

For the retained word of
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185,
whose all-rank four-value obstruction necessitates a larger tuple]],
use positive orbit indices (8,9,15598) and negative (0,1,15600).
Their positive ranks are (9,10,18), negative ranks (0,1,8), counting
from zero. At the cut after nine values and using the forty least,
a=3 and M=2^18*3^4=21233664 again give exactly one congruent pair.
The numerator valuations are (18,4) and its normalized core is
0.55364310248536. The original primitive period is K=15601,
E=24727, with q of 24712 bits.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|exact
checker and retained inputs]] reconstruct both sources, rather than reading
success logs. These examples do not prove a supplier on q=1 sources.

## Transport repairs and their precise failures

Define (Ra)_(i+1)=2^e_i a_i and retain the affine constant:

    3(a.n+kq)=(Ra).n+(3k-sum a_i)q.

This preserves the core. The seventeen-state tuple remains balanced
through shifts 0 to 6, changes mass to 512 at shift 7, and loses rank
separation at shift 8. The large tuple changes mass to -24 at shift 1
and loses separation at shift 3.
[[theory/g0_cycles/L2582_coprime_mass_transport/_index|L2582]] proves
that no nonzero rational vector can remain balanced for all K phases
when gcd(E,K)=1. Both examples satisfy that coprimality condition.

Even the larger sufficient positivity cone of nonnegative cumulative
rank weights is not preserved. For sorted z_1<...<z_K and tail masses
A_j=sum_(i>=j)a_i,

    a.z=A_1 z_1+sum_(j>=2)A_j(z_j-z_(j-1)).

A negative coefficient reaches the maximum vertex under some cyclic
shift, making the top tail negative. A smaller unit anchor does not
repair that top tail. The tested first failures are shifts 8 and 1.
This concerns fixed transported signs; nonlinear reselection is outside
the obstruction. Exact value-preserving reselection with unbounded
coefficients is possible by L2580, but it leaves the core unchanged.

If L_r,H_r count tuple sums modulo M, their raw correlation C satisfies

    abs(C-LH/M)
      <=sqrt((M sum L_r^2-L^2)(M sum H_r^2-H^2))/M,

where L=sum L_r and H=sum H_r. On the two examples, LH/M is about
0.0333 and 0.0178, while these generic error bounds exceed 16 and 614.
They do not force the observed collision. More detailed phases are
needed, and residue overlap alone still does not force the real window.

## Full ordinal information still loses metric closure

[[theory/g0_cycles/L2581_record_period_ordinal_lifts/_index|L2581]]
applies to both retained periods: their dyadic ratios are strict upper
records over every proper length. It constructs ordinary integer paths
following the whole word, with every rank, any prescribed finite smooth
residue precision, and the closing endpoint's rank preserved. They are
not cycles: the endpoint differs from the starting integer.

For the small example at M=8192, one such start is 1365276914303
and the endpoint is 1313627386495. Its same separated tuple has gap
5379047612416. The raw residue correlation remains one, but the
real-window count becomes zero. For the large example the correlation
also stays one and the window count becomes zero. The lifted gap/M
has 24736 bits. Thus full ordinal data and finite residues cannot
replace the actual common closing value in the supplier.

For prefix maps f_i(x)=A_i x+B_i, a fixed separated tuple has
S(x)=alpha x+beta. Write rho=3^K/2^E, S*=S(y_0) and
R=x_0-x_K. Then

    S(x_0)=S*+alpha R/(1-rho).

On record periods alpha>0. Subtracting the return term recovers the
rational detector, but does not preserve integrality: in the small
example it gives exactly 2836422656/5077565. Its coefficient has
denominator dividing D, so clearing it weakens the integer floor.
For actual closure R=0; no strict bound on S* follows from this identity.

The original cut identity exposes the same loss. On an integer path
x_0,...,x_K, use cyclic phase labels on its first K vertices. If A(t)
is the closed-form left side and B(t) the crossing side, then

    A(t)-B(t)=I_0 lambda_(K-1) 2^e_(K-1)(x_K-x_0).

The shared closing value cannot be replaced by a rank or residue label
and this term silently discarded. It was checked at every cut of both
lifted examples with the mod-4 sign weight.

## Controls, scope, and next mathematical step

The literal controls are 3x-1 through 5 and 17; 5x+1 through 13 and
17; the trivial +1 cycle; and offset-five and offset-59 integer cycles.
All exact weighted identities hold on them. The negative controls
change the affine sign and have 2^E<3^K. The multiplier-five controls
have different branch centres and can rise on e=2. The trivial cycle
has no proper cut. An offset-q clearing has the ordinary integer floor
before normalization and only 1/q after division by q. These distinctions
are essential; no control is excluded by the proposed consumer alone.

[[theory/g0_cycles/L2182_finite_window_monotonicity/_index|L2182]]
covers finite-window additive binary potentials with its specified
repairs on all sufficiently large odd inputs.
[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|L2905]]
covers its specified linear edge features. Neither is used to classify
all orbit-conditioned nonlinear cut functionals. Further exact tested
alternatives, including residue weights and switch chains, are recorded
in [[research/g0_cycles/shared_integer_values/weighted_thresholds/diagnostics|the
diagnostics and scope corrections]].

The live task includes the tested ordered-capacity supplier L2625,
whose exact open sign concerns a depth fixed by the record-height bound.
It preserves one selected integer per phase but still needs a constraint
on its remaining literal-row defects. L2621 identifies uniform native
graph certificates below $4d$ with the whole cycle question; a conditional
shortest-path potential does not settle it. Parallel alternatives are
source-conditioned selection with unequal weights and
collective incidence matching, or continuation of compatible integral
roots through the remaining literal source. Minimal rank lifts now give
an explicit changing threshold selection, with its exact open boundary
at zero absorption. Its construction uses both incident rows and covers
all positive exponents, but its finite quotient invariant forgets rank
and proves no new integer-cycle exclusion. The closed 63-state example
is rejected by continuation and a cross-boundary pair. The closed
9520-state example has a common-root simple pool but an interior weighted
repair. These are constructive tests, not a uniform supplier. The general
collective route needs nonvanishing together with strict size on the actual
closed source. On words with exponents one and two, the balanced 2/q
selector removes its zero alternative and bounds its coefficients, but
keeps exact equality at q=1. The exact coupled-endpoint zero
exclusion remains a parallel target-level gap. The joint residue-height
count N remains another expression of the size and nonvanishing duties.
Restoring order while preserving the old core, estimating independent
residue overlap, or subtracting a rational return correction supplies
none of the missing global implications. The explicit closed rational witnesses and their ordinary
open-path controls distinguish the missing inputs precisely.
