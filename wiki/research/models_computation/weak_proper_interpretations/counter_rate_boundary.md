---
name: research/models_computation/weak_proper_interpretations/counter_rate_boundary
desc: "A closed endpoint-support theorem reduces a sparse-counter barrier to a finite-state rate approximation, which L8280 supplies for floored min/max counters; L8281 excludes the class through those rates, and a Lean lemma without them."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-25T21:37:51Z
---

# research/models_computation/weak_proper_interpretations/counter_rate_boundary

***

## The conditional barrier and its rate input

For sparse floored min/max counters, the rate input RSC is:
there exist a deterministic finite automaton A and finitely many real
numbers rho_s such that, for every epsilon>0, some finite block-fairness
parameters ensure

    |p_0(w)-rho_(A(w))*|w||<=epsilon*|w|

for every sufficiently long word w that is fair on every interval of
at least a fixed small fraction of its length. The automaton and rates
must be fixed before epsilon varies. RSC is not a consequence of
monotonicity, finite row count or a finite semigroup after erasing
weights: discarded translations can accumulate at order word length.

[[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|Finite phase transfer]] proves RSC for this
class, at author standing with no independent examination. Its finite set
Pi of rate vectors, closed under the two recession maps and entered at any
fixed phase, is the automaton; coordinate 0 of each phase is rho_s; and
J, rho, eta and N0 are the fairness parameters chosen for each epsilon.
Its words are read left to right, most significant digit first, as the
canonical binary tail is.

[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|Closed endpoint support]] is the conditional consumer.
For any fixed automaton and fairness parameters it gives a finite nonempty
set S, every state of which occurs at arbitrarily large expanding sources
whose targets stay in S. Choosing the smallest rho_s in S contradicts
weakness of W=L+p_0, so with L8280 it excludes the sparse class.
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The floored lattice obstruction]]
excludes the class through the same finite-phase rates, with a common odd
suffix at both endpoints in place of the endpoint support. The kernel
lemma `Collatz.L5980.not_weak` excludes it without any rate estimate, as
the [[research/models_computation/weak_proper_interpretations/counter_construction|counter construction]] states.

## Two invalid shortcuts

A single state-independent rate is false even for simple sparse maps.
With counters (a,b,c,h) initially zero, let

    G_0=(max(a+1,c),c,0,h+1),
    G_1=(min(a,b),b,h+1,h+1).

For any prefix u of length N and t>=1, the first coordinate after
u 1 0 1^t is N+1, but after u 0 0 1^t it is zero. Both prefixes and
suffixes can be chosen so that the total words pass any fixed
macroscopic fairness test. A bounded terminal change can therefore alter
the readout by order N. This refutes the state-independent rate inference,
not RSC. On reachable states a>=b, so the minimum here equals b; the
example is actually max-plus and already fails 3->5. It is no certificate.

The stronger endpoint requirement A(b(x))=A(b(y)) for every DFA is
also not proved. The source suffix in L5348's integral construction is fixed
by x=-1-2^t/3^t modulo a power of two and cannot be chosen freely.
The endpoint theorem uses a minimum-rank word occurring inside that
fixed periodic suffix, together with common leading component and period
phase. Closed source-to-target support is sufficient and needs no joint
independence of the two states.

## Construction consequence

The [[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|complete-counter obstruction]] proves the necessary
rate estimates directly in that restricted class. Its proof does not
license RSC for sparse maps. The
[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_index|positive one-digit cycle theorem]] concerns repetitions
of one map and does not address mixed-word rates, which L8280 supplies.
The [[research/models_computation/weak_proper_interpretations/counter_construction|direct construction]] is excluded
by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]] through
L8280's rates, and by `Collatz.L5980.not_weak` without them.

## Rate interfaces on the support route

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|L5983]] proves finite-state conditioning on all uniformly fair
macroscopic intervals and graph-directed envelope transfer when stationary
expected width is sublinear. This removes an unjustified independence
assumption; it does not establish that width for arbitrary sparse counters.

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] constructs the required rates at readout-relevant Boolean
rank at most three. [[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]] adds autonomous auxiliaries and fixed
three-level chains, with explicit floor and moving-ceiling comparisons.
These reductions leave a specified 385-member support list.
[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|L5987]]
excludes another 210 entries through auxiliary permutations, identity-lane
rate sorting and explicit floors. Its arithmetic consumer is L5347's
sandwich, without a general RSC assumption. The remaining 175 entries
would need the [[research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation|weighted clock and phase input]]
on this route; L8281 excludes them by another argument.
The [[research/models_computation/weak_proper_interpretations/sparse_support_geometry|diamond and rank-five geometry]]
retains the broader support calculations and their exact limitations.
These are author results with the endpoint premise at its qualified
standing. RSC for the class comes from L8280 instead, and none of them
solves boundedness.

The local dependency sandwich incurs no error per block. It still does not
identify unfloored and floored rates: x->x-1 versus max(0,x-1) gives rates
-1 and zero. The relevant common-floor supersolution is part of the
restricted proofs. A general argument on this route must also control a
phase chosen by the actual weighted trajectory, rather than merely its
erased support; L8280's finite phases do so for the whole class.
