---
name: research/cofactor_approximation/donor_extensions/clocks
title: "Which kind of companion meeting is sufficient?"
desc: "Exact phase correction, convergent nonabsorbing pairs and the limited meaning of a marginal Haar survival bound."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Which kind of companion meeting is sufficient?

***

The [[theory/models_computation/L9244_phase_correct_capture_clocks/_index|phase-correct conjugacy]]
relates one-bit \(S\) microsteps to \(T'(y)=3y/2\) on even values and
\((y+1)/2\) on odd values. A complete \(S\) word of count \(b\)
corresponds to \(b+1\) steps on \(2x+2\), not \(b\). The two phases
must be retained at intermediate clocks.

## Distinct meeting requirements

For a relative representation \(y_v=3^k y_u+d\), the formal state
\((k,d)=(0,0)\) is sufficient for equality. Actual equality may also
occur at \(k\ne0\), with \(d=(1-3^k)y_u\). The actual pair
\((10,90)\) converges and first meets at time 20 with \(k=1,d=-6\);
it never formally absorbs. This is a counterexample to necessity of formal
absorption, not to convergence.

Within the normalized family, all four admissible pure pairs at \(h=2\)
reach opposite phases of the \(T'\) cycle \(\{2,3\}\); none meets
synchronously, though all converge. At \(h=4\), excesses one and two
first meet at time 334 with \(k=-5\); excesses three and four first meet
at time 296 with \(k=11\); excess six first meets at time 296 with
\(k=6\). Equality preserves the nonzero \(k\), so these meetings also
never become formal absorption.

Arbitrary-clock meeting with a known convergent donor is equivalent to
convergence of the target. Formal absorption and synchronous meeting are
stronger sufficient suppliers. The
[[theory/models_computation/L9241_normalized_companion_donors/_index|ordinary donor consumer]]
requires only an actual arbitrary-clock meeting. The
[[theory/models_computation/L9239_completed_capture_clocks/_index|completed
clock criteria]] give permanent decisions for formal suppliers, only after
the relevant trajectories have actually completed.

## A corrected measure comparison

Consider the \(T'\) relative chain with initial \(k=e>0,d=0\) and a
Haar driver conditioned even. The forced first bit does not move \(k\).
Subsequent driver bits are independent fair bits. Activity, meaning an odd
\(d\), is determined before the next bit; at an active step \(k\)
moves by a fresh fair sign, and otherwise it stays put.

Preassign independent bit streams for active and inactive steps. Selecting
the stream by the past gives a fair independent driver, and the active
stream defines a full simple symmetric walk even if only finitely many
active steps occur. There are at most \(t\) active moves by time \(t\).
Thus avoidance of zero for the first \(t\) moves of the full walk implies
avoidance by the actual exponent through time \(t\). Reflection and the
central-binomial bound give an absolute \(c>0\) such that

\[
\Pr(k_s\ne0\text{ for all }s\le t)\ge c e/\sqrt t,
\qquad t\ge e^2.
\]

This is an author argument for a single-pair lower survival bound. A meeting
with \(k\ne0\) fixes one rational initial driver for each finite pair of
prefixes; these exceptional drivers form a countable Haar-null set. The
same lower bound for actual meeting survival therefore has that measure
qualification. With arbitrary initial \(d\), even the initialization
claim is false: \(e=1,d=1\) forces the first even-driver step to \(k=0\).

This supplies no joint bound over several donors, no upper tail forcing a
meeting, and no pointwise statement at the prescribed \(A_h\). Divergence
of summed probabilities alone is insufficient for infinitely many failures:
the events \(U<1/\sqrt n\) for one uniform \(U\) have divergent total
probability but only finitely many occurrences almost surely. In particular,
an impossibility theorem for all \(O(h)\) arithmetic windows does not follow
from this comparison. The strength of eta separation relative to convergence
remains unknown.

## Controls

For \(3x-1\), the native shifted coordinate gives the same elementary
parity structure while positive cycles through one and through five remain
distinct. For \(5x+1\), \(y=3N+1\) gives \(5y/2\) on even values
and \((y+1)/2\) on odd values, but its square-root drift factor
\((1+\sqrt5)/(2\sqrt2)>1\). The three-map contraction does not transfer.
The [[research/cofactor_approximation/capture|native center and cycle account]]
retains these controls. Neither finite entry nor parity coupling provides a
generic pathwise meeting theorem.
