---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts
desc: Literal-unit graph costs and shared-vertex capacity cuts have exact finite certificates, a coarse counterexample, and a tested summable-error repair.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|evidence/]]: Exact author replay of finite graph cuts, compact counterprofiles, summable weights, residual failures and capacity prefixes.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/failures|failures]]: Exact failed suppliers and a nonempty rational propagation domain delimit the live sharp-cut construction.

***

## Target and direct construction

Exclude one nontrivial connected positive integer matching
2^e_i*y_(i+1)=3y_i+1. Its actual increasing order supplies the rank
excesses a_j; both incidences of every shared value remain mandatory.
The direct profile construction no longer needs positivity propagation
of a Gram determinant.

1. **Held.** Choose dyadic d with S=sum(a)<2d. The common ordered
   profile is exactly H=Y. Put M=12d. The K distinct odd nonmultiples
   of three satisfy Hmin>=7, Hmax<=2K+4d-1 and K<=4d-5.
2. **Held.** The finite ordered graph G_d records congruent unit rows
   and the exponent-one rise condition. A vertex has the same identity
   in its incoming and outgoing edge. The rational sharp cost is
   ell-u(h), where u(h) exceeds log_2(3+1/h) by less than 1/(4h^2).
   Every actual unit source has strictly negative total cost.
3. **Held conditional exclusion.** On the SCC at maximum L, a capacity
   dual uses beta>=0 and potentials p_h to bound the number of selected
   vertices by U=sum_h max(0,max_(h->v)(1-beta*w+p_h-p_v)).
   Potentials telescope; unit cost and capacity one supply the inequality.
   The bound U<Kmin=max(2,ceil((L-4d+1)/2)) would exclude the source.
4. **[GAP]** Construct a certificate or a stronger source-conditioned
   exclusion uniformly at the remaining maxima near or below 4d.
   Native zero-carry cycles and mixed-sign carry profiles are unresolved.
5. **Held implication.** Such a uniform supplier gives K<=U<Kmin<=K
   and would prove the whole ordinary cycle target.

[[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614 proves the capacity identity and the complete finite test through d=2048]].
[[theory/g0_cycles/L2617_summable_unit_weight/_index|L2617 constructs the sharp weight and proves its source implication]].
[[theory/g0_cycles/L2618_uniform_sharp_profile_dual/_index|L2618 states the exact open supplier]].
This is a whole-target sufficient condition, not an independently confirmed
strictly weaker keystone. All closed results here have author standing.

## The obstruction and its tested repair

The coarse cost ell-8/5-1/(2h) has fourteen exact rational certificates
covering all dyadic scales through 2048, including zero tails. Its uniform
supplier is nevertheless false:
[[theory/g0_cycles/L2615_uniform_coarse_profile_dual/_index|L2615 refutes the coarse supplier with an exact connected dyadic 70-vertex counterprofile]]
with negative cost and Kmin=2. Every coarse dual has U>=70. Its
literal-unit rational source lies below the profile and fails the floors;
the ordinary target is not refuted.

The sharp weight rejects the entire nonnegative-carry family with at
least one positive carry, with margin>7/24. It rejects the compact
counterprofile with margin>23/24 and preserves every coarse finite
certificate by pointwise dominance. Its first tests include nine exact
positive-carry profiles and the literal multiplier, sign and offset
controls. Mixed-sign carries still may refute the graph relaxation.

[[theory/g0_cycles/L2616_profile_prefix_capacity/_index|L2616 proves a uniform exponent-prefix capacity bound]]
of o(d) on the mass of a feasible circulation, using exact residue
classes and conservation at each integer vertex. It restricts any
remaining maximum to 4d+o(d). Neither this bound nor logarithmic
cancellation excludes a native zero-carry cycle.

[[theory/g0_cycles/L2621_native_dual_equivalence/_index|L2621 identifies the exact native obstruction below $4d$]]:
all carries there are nonnegative, and native absence is equivalent to
a sharp $U<2$ certificate. Conditional on absence, shifted shortest paths
give $U=0$ with the explicit multiplier $48\max(1,|S_L|)/7$.
Every ordinary cycle embeds at a sufficiently large such scale, so this
restricted uniform supplier is equivalent to the target. The finite
$d\le2048$ certificates directly cover native maxima below $8192$;
the graph modulus $24576$ alone is not an unconditional maximum bound.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered transported-capacity repair]]
retains exact anchored classes and actual rank choices. Its
height-dependent exclusion remains open after separating the retained
independent-window witnesses. This is a different supplier to attack,
not a consequence of native-graph dual existence.

## Earlier residual routes and exact scope

[[theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_index|L2612 closes the ordinary noncentral residual branch]]
using mod-three gap runs, the literal unit cut and height inequalities,
[[theory/g0_cycles/L2613_exponent_pattern_packing/_index|exact exponent-pattern packing]],
and a complete finite descent check through 3142. Central and terminal
zero loss remain open for the original residual propagation route.
[[theory/g0_cycles/L2619_small_gap_first_loss_zero/_index|L2619 refutes the inference from a strict last transition to no earlier loss]].
[[theory/g0_cycles/L2620_shear_residual_dependence/_index|L2620 characterizes the positive-shear repair]]:
a fixed budget still absorbs; a growing budget loses absorption and
does not separate the controls. These failures motivate the separate
one-sided unit cost rather than another vanishing predicate.

The [rational-domain and failed-template account](failures.md) records
the exact witness and limitations. [Executable evidence](evidence/_index.md)
reconstructs the retained inputs; numerical discovery logs are not premises.
