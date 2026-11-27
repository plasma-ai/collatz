---
name: research/models_computation/weak_proper_interpretations/counter_phase_completion
desc: "Tied-rate tangent envelopes close the specified length-plus-counter format, while bare zero-rate properness remains open."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# research/models_computation/weak_proper_interpretations/counter_phase_completion

## The closed format and its exact scope

[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|The floored lattice obstruction]] excludes
W(n)=L(n)+p_0(n) for arbitrary finite real weights, finite dimensions,
nonempty supports and min/max row choices with zero floors. It is an
author theorem, with no independent review. It does not decide the finite
87-comparison formula and does not use the qualified L5987 lane proof or
L5342 Sections 3,4,7. Their standings and qualifications remain separate.

The proof has two independent components. [[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|Finite phase transfer]]
starts with a published backward spectral theorem, derives a finite causal
phase set, and retains every extremal-rate tie in a tangent map. Each rate
group has sub/superadditive scalar envelopes. Uniform block frequencies
control those envelopes, while a seed of size beta*N keeps all prefixes in
the tangent regime. Nonexpansiveness then removes the seed. The arithmetic
component constructs actual integer segments with any common odd terminal
word and two fair bulks of asymptotically unequal lengths. A synchronizing
suffix gives the same nonnegative counter rate at both endpoints.

The only external rate premise and its precise reading scope are on
[[../library/bousch_mairesse_2006_uniformly_topical/_index|the source card]].
Neither a support census nor a finite stochastic experiment supplies the
deterministic theorem. Focused scrutiny should inspect the causal finite
phase reduction, group envelopes, all-prefix seed argument and arithmetic
marginal-density estimates before unqualified downstream reliance.

## Failed shortcuts and repair

Fixing one policy after equal leading rates appear is false. Balanced
de Bruijn cycles can be rotated so that the difference of two equal-rate
counters stays on opposite sides in two long regions, although every fixed
block frequency is fair. Both minimizing choices then occur a positive
fraction of the time. The finite evidence retains seven exact witnesses.
Keeping the tied min/max expression repairs this step.

A constant initialization is harmless for normalized transfer by
nonexpansiveness. An unseeded fair word need not start near its terminal
phase; the large phase seed and its all-prefix inequality address that
separate problem. Forward almost-sure convergence is derived from good
backward endpoints and the bounded increment of the phase error, rather
than inferred from convergence in probability.

## What remains open

For a bare readout p_0, a positive synchronized rate gives the same
contradiction, but zero rate does not. Exact periodic affine-ray tests can
show bounded values along individual families 1 P^k gamma, disproving
properness of a tested map. No argument here supplies such a family for
every zero-rate map. Nor does universal nonexistence in the L+p_0 format
decide satisfiability of a finite necessary subsystem.

The whole-target construction therefore moves to
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|signed affine states with a nonnegative quadratic readout]].
The failure of a proposed format does not refute boundedness, and the
arithmetic witnesses are separate finite orbit segments, not one divergent
orbit. Bounded 3x-1 and 5x+1 cycles remain legitimate controls.
