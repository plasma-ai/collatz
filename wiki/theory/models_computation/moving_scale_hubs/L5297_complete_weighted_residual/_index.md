---
name: theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual
title: "Dyadic occupation and the complete weighted residual consumer"
desc: "A clipped reciprocal barrier pays all auxiliary time without a logarithmic loss; the required arithmetic residual upper bound remains open."
id: L5297
statement: "For the ternary auxiliary kernel P of L5449, stopped at 1 or at least H, the expected visits to [Y,2Y) from x are at most 30 min(1,Y/(x+1)), for integers x>=2, Y>=2 and H>=4. For either ternary sign let C(x,H) be the positive mass of the one-step signed source vector grouped by actual first exits at height H, with immediate exits included. Put B_Y(H)=max_{Y<=x<min(2Y,H)} C(x,H)/[x(x+1)] and W(R,H)=R sum_{Y dyadic,2<=Y<H} min(1,Y/R) B_Y(H). For integer H>=2R and integer R>=4, the complete cost satisfies R U_+(R-1,H)<=30 W(R,H). Thus cofinal W(R,H(R))->0 along dyadic R, with H(R)>=2R, implies boundedness. If every fixed state has a finite zero-certificate ceiling K_x and K_x=o(x^3), this sufficient upper condition holds at H=R^3. Existence of some freely chosen height function satisfying the criterion is equivalent to boundedness; no converse is asserted for a prescribed height function such as H=R^3. None of these arithmetic upper hypotheses is established here."
status: proved
tier: 0
depends_on: [L5286, L5449, L5977]
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T16:57:36Z
---

# Dyadic occupation and the complete weighted residual consumer

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_localization|_localization]]: A nonempty unbounded integer component forces a persistent positive residual at a fixed finite state; the boundary at 1 is essential.

[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_proof|_proof]]: A superharmonic clipped reciprocal function controls every visit, while exact signed exit grouping retains the unpaid arithmetic.

***

The [proof](_proof.md) controls complete auxiliary occupation, including the
upper strip. Its signed residual retains each ordinary source and its whole
future. These are author-recorded implications, tier 0, with no independent
verification or boundedness claim.

The [fixed-state localization argument](_localization.md) gives a direct
lower bound \(W(R,H)\ge1/[6n(n+1)]\) from any hypothetical unbounded
source \(n\), for sufficiently large \(H\ge2R\) and \(R>n(n+1)\).
It also identifies the stabilized local residual by its actual unbounded
forward components. This supporting proof uses the zero boundary at 1,
and supplies no arithmetic upper estimate.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449]]
supplies the exact normalized count recurrence and complete spatial cost.
[[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|L5977]]
supplies the reciprocal identities and the positive-cost lower bound under
an unbounded orbit.
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_index|L5286]]
supplies signed exit monotonicity and the equivalence between all-state
finite zero certificates and boundedness, used for the auxiliary norm limit.

## Roadmap

The conditional consumer is proved at author level. Its sufficient
arithmetic upper bound is open. The
[[research/models_computation/moving_scale_hubs/weighted_residual|research argument]]
retains the failed uniform contraction and the exact delayed merger credit.
Run the [[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
with `--residual-only` for rational barrier checks and complete exit witnesses.
Finite tests prove no asymptotic upper bound. No predecessor-floor or
random-word premise enters this consumer.
