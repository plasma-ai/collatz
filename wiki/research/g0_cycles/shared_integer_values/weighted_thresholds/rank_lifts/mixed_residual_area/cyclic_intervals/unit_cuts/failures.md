---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/failures
desc: Exact failed suppliers and a nonempty rational propagation domain delimit the live sharp-cut construction.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/failures

***

## Accessible rational propagation domain

The positive rational unit cycle with word

    11111221121212122122222221221212222122211

has K=41, E=65 and common reduced denominator q=420491770248316829.
Its minimum is 117008044050673041251/q and its least rank excess is
3661732924826045045/q. It passes all modulus-24 rank floors and its
full cyclic-interval pairs at d=1 and d=2 are both strict. The evidence
reconstructs every exact row, order, gap and floor directly from the word.
Thus [[theory/g0_cycles/L2610_cyclic_interval_propagation/_index|L2610's rational propagation domain]]
is nonempty. This is not an ordinary integer source, not a propagation
proof, and not a central-size hard instance: K>4*(2d)-5 at d=1.

## Terminal geometry and shear post-mortem

[[theory/g0_cycles/L2619_small_gap_first_loss_zero/_index|The eleven-coordinate terminal witness]]
satisfies static unit necessary conditions and max(a)<=S/6, yet has
a central loss at d=4 and a strict state immediately before terminal
zero at d=128. The missing incidence is 155->233. A last-transition
argument cannot replace the full first-loss obligation.

[[theory/g0_cycles/L2620_shear_residual_dependence/_index|Positive unimodular shears]]
retain exact original residual identities and remove many dependence
patterns. A fixed shear budget still has eventual zero; a growing
sufficient budget is strict on all tested native controls and has no
forced loss. Enlarging the residual list does not supply the needed
one-sided unit inequality.

## Dyadic transport and logarithmic templates

Reduction modulo the preceding graph modulus does not preserve order:
43->65 is an exponent-one edge at d=8, but modulo 48 it becomes
43->17, forbidden at d=4. The evidence checks both edges exactly.
A dyadic induction for potentials must retain the wrap orientation.

For the coarse cost, p_h=beta*log_2(h) forces rho_h>1 at every native
outgoing edge when beta>0: its bracket is
1+beta*(8/5+1/(2h)-log_2(3+1/h)). The gauge log_2(h+1) has the same
defect at every native exponent-one edge, where
(v+1)/(h+1)=3/2. These gauges cannot produce U<Kmin when enough
such vertices occur. Arbitrary potentials can still succeed; this is
not a refutation of all weighted capacity cuts.

## Fixed logarithm error and the restored coupling

[[theory/g0_cycles/L2615_uniform_coarse_profile_dual/_index|The dyadic coarse-cost counterprofile]]
is a real connected graph cycle, so changing its dual coefficients cannot
repair its negative cost. The fixed gap 8/5-log_2(3) accumulates over
the word. Its actual unit normalization lies strictly below every profile
value, exposing what scalar coarse UNIT discarded from the floor comparison.
[[theory/g0_cycles/L2617_summable_unit_weight/_index|The summable-error weight]]
removes this failure uniformly for nonnegative carries with a positive
carry. It does not recover the entire comparison Y>=H. If a mixed-carry
counterexample defeats the sharp relaxation, the next repair must restore
that source-conditioned coupling rather than merely retune a potential.

## Literal controls and integrality

The exact controls are the 3x-1 cycles through 5 and 17, the 5x+1 cycles
through 13 and 17, the offset-five cycles through 19,23,187,347, the
offset-59 cycle through 217, and the trivial +1 odd point 1. The first
pair has the wrong sign in the graph congruence, the second the wrong
multiplier, and the offset cycles require log_2(3+c/h). Reflected
3x+1 controls have negative vertices. The trivial cycle fails the
minimum and length hypotheses. Their exact rows and sharp costs are checked.

The unit-congruent profile (271,407,611,917,361) at M=3024 has one
positive carry, not a constant forcing of 362881 at each row. It is
the common profile of that constant-offset clearing and its unit
normalization fails the floors. The sharp weight gives positive cost.

Integer distinctness supplies capacity one and makes the logarithm errors
summable over vertices. Shared incidences supply conservation and cancellation.
Ordinary absorption supplies H=Y at arbitrarily large scales. None of these
properties follows from independent edge moments or a freely chosen rational
normalization. The finite-window additive obstruction L2182 and specified
linear projection obstruction L2905 do not classify this source-conditioned
nonlinear graph construction.
