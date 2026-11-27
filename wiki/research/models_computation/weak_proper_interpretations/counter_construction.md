---
name: research/models_computation/weak_proper_interpretations/counter_construction
desc: "Sparse signed counters with a weak zero guard: excluded in every dimension, row pattern and support by L8281, so no four-set model exists; the finite formulas and failed fits are kept as search records."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-11-25T21:37:51Z
---

# research/models_computation/weak_proper_interpretations/counter_construction

***

## Standing of the construction

No counter of this format is weak. [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The floored lattice obstruction]]
excludes W=L+p_0 for arbitrary finite real weights, finite dimensions,
nonempty supports and min/max rows with zero floors, at author standing,
through the finite-phase fair-word rates of [[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|L8280]].
The kernel lemma `Collatz.L5980.not_weak` excludes it without any rate
estimate. It applies to every pair of digit maps that are monotone, have
nonnegative values and raise by at most c under a translation by any
c>=0, from every nonnegative p(1), along the direct segment of L5347's
Lean proof; `Collatz.L5980.stepG_family` shows that the floored maps of
this page form such a pair. So no model of this family with the weak zero
guard has the four sets I_delta below, and no obligation on this page is
open. The finite formulas below keep their own finite status: the
exclusion makes weakness fail at some actual edge, not necessarily at one
of their listed comparisons.

## Target and proposed construction

The [[research/models_computation/weak_proper_interpretations/_index|whole sketch]] needs one value on the actual canonical
binary numeral with W(2m)>=W(m), W(2m+1)>=W(3m+2), and uniform properness.
Let L(n)=floor(log_2 n), p(1)>=0, and

    (G_b(p))_i=max(0, op_(j in S_bi)(p_j+w_bij)),
    p(2n+b)=G_b(p(n)),                  W(n)=L(n)+p_0(n).

Every support S_bi is nonempty. Weights are finite signed reals; there is
no parameter magnitude bound. If the zero readout is max, contains its
own coordinate and has self weight at least -1, then W>=L proves properness
and the digit length increment proves every even weak inequality.

The [[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_index|four-set criterion]]
retains the actual tuple q(m)=(p(m),p(3m),p(3m+1),p(3m+2))=(a,b,c,d).
Its exact updates are

    q(2m)=(G_0 a,G_0 b,G_1 b,G_0 c),
    q(2m+1)=(G_1 a,G_1 c,G_0 d,G_1 d).

The length differences take values delta in {111,112,122,222}, with
D_0(u,v,w)=(u,u,v) and D_1(u,v,w)=(v,w,w). Four sets I_delta must
contain the actual initial tuple, be closed under these updates, and obey

    1-delta_2+(G_1 a)_0-d_0>=0.

**Certificate form.** A certificate would be rational maps and those
four sets for the same model, with finite unions of rational polyhedra as a
concrete certificate language. No such model exists: the exclusion above
leaves none to supply them for. Counter states are not
finite labeled control merely because the length differences have four states.

## Exact restrictions on this construction

[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|Complete constant-free rows are excluded]] in every finite
dimension and row pattern, by an author proof independent of solver outcomes
and L5342. [[theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/_index|The specified complete constant-bearing family]]
is also excluded, with its constant-placement hypotheses retained.
L8281 excludes sparse supports as well.

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_index|Actual all-ones orbits force positive one-digit cycle growth]]:
the readout rate of G_1 is at least log_2(3)-1. A necessary finite condition
is a region S containing readout 0 with potentials v_i. Every enabled
edge at a min row in S stays in S and satisfies
w_1ij+v_j>=v_i+7/12; at a max row at least one enabled edge does so.
The threshold is justified by [[theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter/_index|L5986]], using 3^12>2^19.
This condition follows from a re-derived one-map game theorem. It is not
a fair-word rate theorem for the two-map system.

The same claim proves that G_0(p(1)) cannot dominate p(1), by the actual
3->5 edge. In particular the all-zero initial vector is impossible, in
every dimension. Subtracting an initial vector changes the floor locations
and is not a valid normalization of this family.

## Finite necessary formulas and failed fits

The endpoint seed consists of 3->5, 27->445, 41->167 and the odd edges
from 3 through 15. The endpoints are reached along actual orbit segments.
The additional comparisons below are actual odd edges. Passing endpoints
is only a necessary test; it does not certify all intermediate edges.
The exact comparison sets and rational failed fits are retained with the
evidence for the four-set interface. Solver outcomes have their finite
formula scope and are not independently verified proof certificates.

| Formula | Retained observation | Exact limitation |
|---|---|---|
| Strong zero self weight >=1, two counters, arbitrary auxiliary operations and supports | Solver UNSAT on 13 comparisons | The explicitly encoded finite necessary formula |
| Same strong guard, three counters, every row max except the one readout | Solver UNSAT on 33 comparisons | Does not transport to the weak guard -1 |
| Strong guard, three counters, arbitrary auxiliary operations | Failed rational fits; the 41-comparison formula is unresolved | Timeout is not infeasibility |
| Weak guard -1, positive one-digit region, two counters | Solver UNSAT on 41 comparisons | No independently checked UNSAT proof is retained |
| Weak guard -1, positive region, three counters, arbitrary auxiliary operations | The 41-comparison formula is unresolved | No surviving universal candidate |
| Weak guard -1, positive region, three counters, only the one readout min | Two fits fail at 127->191 and 169->254 | Their singleton min rows are actually max-plus |
| Same three-counter case, one readout with at least two arguments | A genuine 49-comparison fit fails at 171->257 | All three min arguments are active; the fit is false |
| Same case after support reductions and exact failures | The 385-profile, 87-comparison formula is unresolved | Unbounded real parameters; UNKNOWN is not infeasibility |

Three fixed sparse support patterns also have UNSAT finite formulas with
sources 2 through 33 and every edge of the three control segments. A split
of the general strong-guard 41-comparison case into 16 operation profiles
settled only the profile with all auxiliary rows min; the other profiles
in that split remain unresolved. This is separate from the single-min
formula in the table.
None of these observations excludes arbitrary sparse counter dimensions;
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]] does.

The optional discovery program beside the four-set evidence reconstructs
the necessary formulas from the retained data. Its output is disposable,
and its finite models are checked separately with rational arithmetic.
The existing bounded discovery formulas and plateau witnesses remain
available with [[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_index|the tail and clock obstructions]];
their boxes are not substitutes for these unbounded parameter problems.

## Support, rate and reset-tail reductions

The retained necessary formula is the three-counter weak-guard single-min
case with 385 support profiles and 87 actual comparisons. Its status as a
finite formula is UNKNOWN, and it gates nothing: L8281 excludes every
profile. [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] excludes
Boolean rank at most three. [[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]] excludes autonomous auxiliaries
and all remaining fixed chain images. Their qualified author arithmetic
consumer is L5348, with no independent rate/support audit implied.

That list consists of 73 complementary diamonds, 108 other diamonds,
and 204 rank-five images. The separate
[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|monomial auxiliary obstruction]]
excludes universal completion on 210 of those supports, using the arithmetic
sandwich of L5347 and explicit weighted clipping and floor arguments. It
does not decide their finite necessary formulas. The remaining 175 profiles
would need [[research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation|readout-specific clock and phase comparisons]]
on this route; L8281 excludes them by another argument. The exact first
tests rule out replacing this input by full-width convergence or a single
readout rate.
The [[research/models_computation/weak_proper_interpretations/failed_sparse_models|five rational fits and their
counterexamples]] retain the failed initial-credit mechanism. The necessary
one-digit threshold is 7/12; the self-sum filter 4/9 applies only under its
singleton-zero and odd-self hypotheses. General mixed auxiliary rows and
other dimensions remain outside this support reduction.

The exact formula and failed maps are retained in L5985's evidence assets;
its optional producer reconstructs the unbounded problem. A finite fit or
a longer timeout does not provide the four invariant sets. The
[[research/models_computation/weak_proper_interpretations/counter_rate_boundary|finite-state rate boundary]] records
the width and weighted-selection inputs that this support route would
need. L8281 takes its rates from L8280 instead, and the Lean lemma uses
no rates.

If every zero-map cycle is strictly negative,
[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_index|the reset-tail interface]]
adds necessary inequalities at its common fixed state. The
[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_index|transfer criterion]]
can exclude every readout of a fixed state map when a recurrent lift is
proved. Neither statement extends automatically to zero or positive zero
cycles, arbitrary weights, or every finite-dimensional interpretation.

## Controls and integrality

The weak guard permits bounded cycles. W=max(3,L), realized by both maps
p->max(0,p-1) from p(1)=3, is constant on the native 3x-1 cycle
5->7->10->5 and the native 5x+1 cycle 1->3->8->4->2->1. It fails the
actual 3x+1 edge 15->23 and is not a global certificate for any map.
The strong guard >=1 instead forces W(10)>=W(5)+2 and excludes the first
cycle; this is a limitation of that stronger construction class.

Every comparison uses one actual finite integer and the same counter maps
at its genuine companions. No ensemble, 2-adic tail or finite growing
5x+1 segment is substituted for an ordinary orbit.
