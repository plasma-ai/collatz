---
name: research/g0_cycles/shared_integer_values/certificate_limits
desc: >-
  Digit, fixed-prefix and all-rank four-value obstructions isolate
  adaptive arity, its exact-zero branch and the unit recurrence supplier.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T02:06:36Z
---

# research/g0_cycles/shared_integer_values/certificate_limits

***

The target remains every nontrivial positive integer cycle. Preserve one
ordered finite set of odd integers, its successor matching, and the same
value in both incident equations 3y_i+1=2^(e_i)y_(i+1). The
[[research/g0_cycles/shared_integer_values/arithmetic_selection|arithmetic
sketch]] and [[research/g0_cycles/shared_integer_values/moment_closure/_index|population
construction]] leave two sufficient inputs open: an incompatible integer
condition, or a second nontrivial integer cycle with smaller maximum or
diameter. Neither is supplied by the results here.

## Additive digit certificates at every width

For a finite width W and real weights with w(0)=0, set

    F(n)=sum_(j>=0) w(floor(n/2^j) mod 2^W).

Strict increase of F along every nontrivial odd step would contradict
cycle closure by telescoping. Finite binary strings make ordinary
integrality and positivity explicit. The difficulty is the strict
inequality, not this consumer.

[[theory/g0_cycles/L2182_finite_window_monotonicity/_index|L2182 rules out
this certificate at every finite width]], including every fixed lower
threshold, bit-length terms and finite-image boundary corrections.
The proof uses actual exponent-two inverse chains. Their binary means
compare every periodic digit pattern to the uniform mean. Division by
large powers of three supplies uniform block frequencies by exact
arithmetic grids, without a normality hypothesis on powers of three.
Every periodic mean must therefore equal the uniform mean: the overlapping
window graph makes the weights a telescoping boundary term. Long
exponent-one and exponent-two chains also eliminate the length coefficient.
A finite-image remainder cannot increase on arbitrarily long chains.

This is an author-recorded theorem about a specified certificate class.
Its hypothesis concerns all sufficiently large odd integers. A test
restricted by joint cycle constraints, nonlinear or unbounded automaton
values, and widths growing with the input are outside the theorem. The
barrier does not classify all finite certificates of integer-domain emptiness.

## Pairwise packing and the four-value repair

For a rational unit cycle y_i=N_i/D with D coprime to six, write core(t)
for the absolute integer t with all factors two and three removed.
Ordinary integer values satisfy

    core(N_i-N_j)>=D             (i!=j).

[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_index|L2183's
17-state example]] satisfies every pair inequality, exact shared rows,
positivity, minimum greater than one and a primitive matching, but is
nonintegral. Its denominator is 5077565 and its least pair core is
5496433. Thus those relaxed conditions cannot imply integer-cycle exclusion.

A balanced combination keeps more values:

    V=N_i+N_j-N_k-N_l != 0,      core(V)<D.                 (1)

For the same example, positions +13,+15,-12,-0 give normalized core
606467/1015513<1. Exact evidence retains 65 pairwise ghosts in cells
(17,27), (29,46), (41,65) and (306,485); every one has a certificate
(1) within its twelve least ranks. This sample supplies no uniform theorem.

A fixed prefix also fails. L2183 retains a word with (K,E)=(15601,24727)
for which every four-value combination on its twelve least ranks either
vanishes or has core at least D. Its twenty-four least ranks contain the
nonzero certificate at +14619,+14610,-14556,-14550 in orbit coordinates.
The complete twelve-rank comparison and the larger-prefix repair are exact.
The failure does not extend to all rank bounds or to adaptive widening.

## No fixed prefix or finite coefficient family suffices

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_index|L2184]]
settles the unrestricted fixed-prefix question by a different construction.
For any R and any finite family of integer coefficient vectors on the R
least values, primitive positive rational unit cycles with arbitrarily
large minimum pass every prescribed nonzero-core test. This includes
every fixed coefficient-norm bound and every four-value form on those
ranks. Exact zero forms are permitted and retained.

The word has six runs,

    1^F, 2, 1^n, 2^m, 1, 2^H.

For fixed F,H, the low values are affine functions of the minimum a,
with slopes drawn from (3/2)^j and (4/3)^b. The two boundary changes
force v_2(a+1)=F+1 and v_3(a-1)=H. Choose those boundaries beyond the
finitely many cancellation thresholds of the proposed forms. Every
nonconstant form Aa+C then has fixed two-prime valuations while its
real magnitude grows with a. A constant form lies in both Z[1/6]
and (1/D)Z, where D is coprime to six, so it is an ordinary integer.
This accounts for both nonzero constants and exact zeros.

An elementary irrational-rotation construction chooses the total just
above the critical ratio, making a tend to infinity while a=O(t) and
the middle run length n grows at least linearly in t. That middle run
has an explicit pair difference d with v_2(d)=n and |d|=O_(F,H)(t).
Its core tends to zero. Thus the same construction tests and validates
the repair of inspecting values outside the fixed prefix; it is not a
counterexample to arbitrary-rank four-value selection.

Exact instances check every four-value form on six and eight least
ranks, and all 2624 nonzero coefficient vectors of norm at most twelve
on a three-rank prefix. The latter includes the exact zero
-7a+3x_(-1)+2x_1=0 and the constant -3a+2x_1=1. All specified prefixes
survive, and each outside-prefix pair rejects its rational cycle.

Irregular padding supplies a further first test of the pair-scan repair.
A retained 306-state word passes every pair test on the whole cycle and
every four-value test on its six least values. The tuple
+0,+300,-305,-303, within its twelve least values, has core between
3/100 and 4/100. This is a finite failure of all pairs plus six ranks;
it does not extend L2184's uniform statement to all such hybrids.

## Exact adaptive interface and remaining link

For a chosen rank prefix, form its distinct pair-sum numerators and group
them modulo M=2^s3^t. In each group, adjacent distinct sums attain its
smallest positive difference. Any gap below D*M proves (1), since removing
all powers of two and three can only lower the normalized gap. Zeros must
be retained as relations rather than counted as distinct sums or treated
as contradictions. This is an exact search operation on shared values.

A sufficient finite comparison within one residue class is
that its pair-sum range is smaller than D*M times one less than its
number of distinct sums. It forces a nonzero small gap by summing the
adjacent gaps. No matching-derived lower bound on that distinct count,
or upper bound on the required adaptive rank range, is proved here.

For exponent words over one and two there is an exact pair interface.
If two phases have common forward exponent sum S up to their first
mismatch and common backward length H, their difference has valuations
v_2=S+1 and v_3=H. The first mismatches are distinct modulo four and
three, respectively; transport through the matching gives the formula.
L2184 proves it and checks it on all 46665 pairs of the irregular word.
The missing comparison concerns the real gap against 2^(S+1)3^H,
or a corresponding coupled four-value gap. Context lengths by themselves
do not supply either comparison.

The stronger supplier asserting (1) for every primitive positive rational
unit cycle above one, with arbitrary ranks and repetitions, is false.
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185]]
retains a complete all-rank absence certificate. A balanced six-value
combination rejects the same word, so increasing arity is a tested repair.
No theorem against every fixed arity or adaptive arity follows.

The [[research/g0_cycles/shared_integer_values/adaptive_arity/_index|adaptive
arity argument]] supplies a matching-derived density estimate on a short
actual orbit prefix. L2187 proves a signed detector or an exact zero,
and excludes the zero when the reduced denominator exceeds an explicit
slope bound. The remaining branch contains every hypothetical integer
cycle. Local nonvanishing is false even on dense ordinary integer unit
transients; a global use of closure is missing. No complete uniform
selector follows from the positive large-denominator result.

An input-dependent coefficient range or prior shared-value restrictions
remain outside the fixed-family obstructions. The exact zero-relation
and [[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_index|shared-context
obstruction]] must travel with this question: the latter refutes its stated
four-value/context plus pair family, while a four-value certificate with
additional valuation already rejects that witness. It is not a theorem
against every bounded-coefficient or adaptive selection procedure.

## Integrality and controls

For any such word, G=gcd_i N_i divides D, by the shared rows. Therefore
all values are integers exactly when G=D. Bezout gives a combination
equal to G, and if G<D its normalized core is below one.
[[theory/g0_cycles/L2186_unit_denominator_certificates/_index|L2186]]
bounds the coefficients by 3+2^e_max when all K states are allowed.
It does not prove G<D. Coverage of cycles already known to be
nonintegral excludes no hypothetical integer cycle; coverage of every
positive primitive unit cycle above one by these bounded certificates
is target-equivalent. Identifying this denominator obstruction does
not classify every way to exploit integrality.

The pair and tuple inequalities hold for every ordinary integer set,
so the required 3x-1, 5x+1, trivial and offset-59 controls survive.
Literal +1, multiplier three and positivity are retained in each rational
comparison. The digit obstruction uses those same parameters in actual
integer chains and excludes no orbit. None of these comparisons treats
independent edge lifts, rational order or separate residues as a shared
ordinary integer cycle. All retained new results have author standing;
L526 remains open.
