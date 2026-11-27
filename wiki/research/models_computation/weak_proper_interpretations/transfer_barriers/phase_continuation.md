---
name: research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation
desc: "The 175 uncovered profiles would require readout-specific comparisons that permit linear auxiliary separation and terminal phases; L8281 excludes every profile without them."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation

***

## Residual support scope

The list in L5985's `evidence/assets/necessary_formula.json` has 385 labelled
profiles after its stated author reductions. The independent structural
hypotheses of [[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|L5987]]
hold on 210 entries, leaving the following disjoint list of 175. This
count is conditional on the scope and author standing of the earlier
reductions; it is not a reduction of every counter representation.
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The floored lattice obstruction]] excludes all 385 profiles by
another argument, so this page records a route the exclusion does not need.

| Remaining feature | Count | Missing input to the lane proof |
|---|---:|---|
| Some auxiliary row has no auxiliary argument | 91 | A persistent auxiliary lower comparison |
| No word puts the readout below both auxiliaries | 36 | A readout-specific envelope instead of that order bound |
| The zero readout also reads auxiliaries | 48 | A phase-sensitive replacement for the scalar readout walk |

## Exact first tests of the extension

Coordinates are (a,b,c), the initialization is zero, and supports are
bitmasks in this coordinate order. Every row is max except the one
readout, which is min; all rows have an outer zero floor. Unmentioned
weights are zero.

For profile 0, `((1,1,4),(3,5,4))`, put weight +1 on the c-self edge
of both digits. After every word of length t,

    a=0, c=t, b=0 if the last digit is 0, and b=t-1 otherwise.

For profile 6, `((1,2,4),(3,5,4))`, put weight +1 on the a- and b-self
edges of digit 0, on both odd readout arguments, and on the odd b input
from a. Then after every word of length t,

    a=b=t, c=0.

For profile 337, `((3,1,4),(5,3,4))`, put weight +1 on both zero
readout arguments, the zero b input from a, and both odd b arguments.
Then after every word of length t,

    max(a,b)=t, c=0, a=t after digit 0, and a=0 after digit 1.

Each identity follows by one-step induction. The exact tests replay all
words of length 12 and check 147456 prefixes. The first two models
refute full-width or low-readout extensions of L5987; the third refutes
a single fair-input readout rate without a terminal phase. None is a
weak Collatz certificate. Their all-zero initialization already violates
the actual 3->5 necessary condition.

## The weighted statement this route would need

Profile 0 has an autonomous clock and a coordinate that can join the
readout or the clock. Profile 6 requires an envelope for the readout
cluster above a slower clock. Profile 337 requires an exact terminal
phase. A repair on this route would have to supply weighted upper and
lower envelopes for the selected readout, allow distinct auxiliary rates,
control the moving ceiling and floors, and preserve the actual terminal
configuration. No such universal weighted statement is proved for these
profiles.

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|L5983]]
can consume finite-state envelopes with its required sublinear width;
its conditioning theorem does not supply that width. A full-spread
substitution is contradicted by the examples above.

In parallel, the unbounded 87-comparison formula remains UNKNOWN. Its data
use all 385 profiles; a universal exclusion on 210 profiles does not
decide that finite formula. No construction exists in an uncovered
support: L8281 excludes every floored counter of this format. Necessary
reset-tail tests apply only after their reset hypotheses are proved.
Restricted UNSAT observations are not used as additional analytic
exclusions or as independently checked certificates.
