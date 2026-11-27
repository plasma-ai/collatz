---
name: research/models_computation/weak_proper_interpretations/transfer_barriers
desc: "Exact transfer obstructions, failed counting shortcuts, and a weighted clock-and-phase route that L8281's exclusion of the floored counters does not need."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-11-25T21:37:51Z
---

# research/models_computation/weak_proper_interpretations/transfer_barriers

[[research/models_computation/weak_proper_interpretations/_index|..]]

[[research/models_computation/weak_proper_interpretations/transfer_barriers/counting_failures|counting_failures]]: Polynomial state counts survive, but generic weights, planting mass and final-parity separation need stronger hypotheses.

[[research/models_computation/weak_proper_interpretations/transfer_barriers/evidence/_index|evidence/]]: Exact finite interface checks; the infinite mathematical arguments retain author standing.

[[research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation|phase_continuation]]: The 175 uncovered profiles would require readout-specific comparisons that permit linear auxiliary separation and terminal phases; L8281 excludes every profile without them.

[[research/models_computation/weak_proper_interpretations/transfer_barriers/termination_control|termination_control]]: An explicit mixed-numeral transfer chain witnesses nonproperness of the specified arctic interpretation.

***

## Target and whole argument

The target is boundedness of every positive integer shortcut Collatz orbit.
The [[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|literal mixed-numeral consumer]]
and the canonical weak-proper consumer are held at their recorded standing:
a finite initial value, every required weak inequality, and finite sublevel
sets bound the successive numerals of that same integer. The 1,2 tail is
separate. Class-free existence of such a value is equivalent to boundedness.

The hardest gap is an actual finite presentation with both properness and
all inequalities. For W=L+p_0 the
[[research/models_computation/weak_proper_interpretations/counter_construction|four-set construction]]
is an exact sufficient interface, but no floored min/max counter meets it:
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
excludes them all. An obstruction to one representation does not settle
the target. No strict-weaker classification is established.

## Two exact ways to test a proposed state map

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_index|L5989]]
characterizes arbitrary proper weak readouts by finite transfer closures.
It supplies recurrent integer lifts when one finite expanding segment
preserves the relevant tail states. Its reset and statistic specializations
exclude every readout of those particular maps. The transfer steps may
replace the represented integer, so an infinite closure is not an unbounded
native orbit.

[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_index|L5988]]
turns negative zero-map cycles into a common exact reset. For W=L+p_0,
actual high-prefix edges then force the tail condition
phi(v)>=phi((3v+1)/2)+1 on every odd v. Together with the structural even
guard this would imply convergence in O(log n), a stronger conclusion
than the requested boundedness. No such certificate exists in the floored
min/max format, where L8281 excludes the weakness hypothesis.

The separate [[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|monomial auxiliary obstruction]]
supplies weighted clipping and floor estimates for a specified sparse
class. It covers 210 entries of the retained 385-profile list. The
[phase continuation](phase_continuation.md) specifies the 175 entries
outside that argument and exact failures of its blanket extensions.
These are author results, with no independent audit of their limits.

## General transfer conjecture and exact gaps

A proposed general barrier says that every finite additive floored
min/max state map has some infinite transfer closure. It remains open.
Polynomially many states at each fixed word length are proved in the
[counting analysis](counting_failures.md), but counting does not supply
a repeatable growth transfer from one fixed start. The required input is
an actual family of state equalities preserved after every enlargement.
The known pumps supply that family only under their stated hypotheses.

Three proposed substitutes remain insufficient. A globally finest generic
weight partition is false; large fibre cardinality does not control the
distribution of planted targets; and first parity divergence need not
give final residual separation. The [exact counterexamples](counting_failures.md)
identify the failed implications. A possible exponential offset-complexity
theorem would still need an all-depth avoidance-to-computation reduction
and a recurrent class. Neither is proved here.

A statistical alternative needs a precisely quantified fibre-conditioned
excursion theorem and a recurrent large fibre. A size-only shortcut fails
its bounded adversarial test. Large uniform sets can have vanishing tilted
parity mass, so Fourier decay alone cannot provide the missing conditioning.
No asymptotic excursion theorem at the proposed scope is proved or refuted.

The [termination control](termination_control.md) shows directly why a
termination interpretation need not give finite transfer closures: it
need not be proper on the chosen numeral states.

## Exact-real alternative

Approximate rank-one or Lyapunov-gap factorization does not establish exact
state equality or a weak inequality with zero margin. A linear analogue
of the proposed barrier needs an all-word error bound, cancellation and
zero-readout control, and a recurrent comparison class. These inputs are
unproved, including the gap-free and reducible cases.

An all-readouts barrier for every finite-dimensional real state map would
reach the original target itself. The affine maps G_b(x)=2x+b from p(1)=1
encode n exactly; adjoining a constant coordinate makes them rational
2-by-2 linear maps. Equality of (L,p) is then equality of the integer.
The closures are native forward orbits, and L5989 makes unrestricted
readout existence equivalent to boundedness. A specified linear or
algebraic readout is a different, narrower problem.

## Controls and the tested continuation

All stated arithmetic witnesses are finite positive integers with their
actual leading digits. The affine lift persists for 3x-1 and 5x+1, but
their finite trajectories and excursion distributions need not agree.
Bounded control cycles remain allowed by the weak-proper consumer. No
finite growing segment is used as a divergence theorem.

On the support route, the continuation tested furthest is a
readout-specific weighted comparison for an autonomous clock feeding
another coordinate, with exact terminal phase and moving floors retained.
Its [first tests](phase_continuation.md) show what a valid statement would
have to allow. The four-set construction itself is excluded by
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]. That
exclusion does not reach larger mixed formats or the exact-real
alternative.
