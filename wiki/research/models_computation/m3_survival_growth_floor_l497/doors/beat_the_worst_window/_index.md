---
name: research/models_computation/m3_survival_growth_floor_l497/doors/beat_the_worst_window
desc: |
  Finite-certificate refinements beyond the lower rate 19/10. The
  floor pays twice for uniformity -- it charges every position the
  WORST window and starts every window at the worst admissible
  excess -- so beside longer windows the routes are frequency-weighting
  the blocks (Sturmian visit frequencies) and carrying the boundary
  excess distribution through the chain; the honesty constraints
  each must satisfy are recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T22:34:08Z
---

# research/models_computation/m3_survival_growth_floor_l497/doors/beat_the_worst_window

[[research/models_computation/m3_survival_growth_floor_l497/doors/_index|..]]

***

**Finite-certificate scope.** The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]]
derives the exact entropy rate and polynomial correction at author
standing. This door retains methods for explicit finite-window lower
certificates; determining the asymptotic rate no longer depends on them.
Its [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective refinement]]
also gives the all-length floor $N_3(k)\ge(193/100)^{k-23}$ at
author standing. This direct estimate uses a binomial lower bound and
exact rational comparisons, without enlarging the window calculation.
The certified floor 19/10 sits visibly below
the certificate's own data -- B(3, 512)^(1/512) lies between
2^(476/512) and 2^(477/512) (display ~1.905, as L497's Scope
paragraph records) and the upper wall of the pair is r3 ~ 1.932 -- so
there is real room, and two identified relaxations to consume.

**Route 1: longer windows.** Reusing the mechanism at larger L can
produce a stronger lower certificate, but an improvement must be checked;
monotonicity of B^(1/L) for arbitrary increasing L is not assumed.
Cost grows roughly like L^3 in the DP (more blocks, each longer, with
wider vectors); the certificate remains a single integer inequality.

**Route 2: frequency-weight the blocks.** The floor charges every
position the worst block, but the blocks occur with Sturmian visit
frequencies (each cell of the partition is visited with frequency
its length, by unique ergodicity of the rotation). A product of
per-block floors weighted by certified rational lower bounds on the
visit frequencies would beat the uniform minimum. The honesty
constraint: frequencies must enter through exact certified bounds
on cell lengths (integer power comparisons again, via three-distance
structure), not through ergodic limits invoked without rate -- a
frequency claim without a certified error term reintroduces exactly
the uniformity gap the worst-window floor was built to avoid. One
certified frequency input already exists in-tree, on the other lane
that runs this word:
[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441,
whose Lemma S pins this driving word to a rotation of a rung's
Christoffel profile on zero windows as long as the next convergent
-- certified block-frequency data on exactly this word -- riding its
ten-convergent certified CF ladder for log2 3 = 1/theta'
(determinant and straddle certificates)]]. Prospective hook only:
nothing in this claim consumes L441, and the word identity (s_j here
is the z lane's canonical W(j-1), both floor-difference words of
slope log_3 2) is read off the two statements as they stand; the
cell-length ladder itself is the held input below.

**Inputs held for route 2.** The certified cell-length input is
already in the corpus: by three-distance structure the cell lengths
of the breakpoint partition are integer combinations of the
convergent errors of the slope theta' = log_3 2, and
[[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188's evidence
carries the certified 202-term ladder of theta = log2 3 (exact
enclosures of the convergent errors beta_j), which mirrors
elementarily to the ladder of theta']] (a convergent p/q of theta
is the convergent q/p of theta' = 1/theta, with error beta_j /
theta). The all-depth form of the same need -- effective Diophantine
control on the slope, named at
[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/_index|L47's
exact_rate door]] and on
[[research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|L492's
reopened spectral program]] -- is supplied at m = 3 by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
EIM(14.3, 360, 1) for log2 3, whose CF-denominator control transfers
to the reciprocal slope elementarily]]; but a finite-window
certificate here never needs L328 (that program's binding rider:
convergents are explicitly computable to any depth), so this route
cites the ladder, not the measure.

**Route 3: carry the boundary excess distribution.** Chaining drops
to colsum_0 at every window boundary (shift monotonicity's worst
case), but the actual excess vector at a boundary is spread upward,
where column sums are strictly larger. Any improvement must certify
a lower bound on the mass above a threshold excess uniformly over
positions. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/endpoint_profile|author terminal-excess argument supplies eventual uniform positive mass at every fixed excess]],
and hence above a fixed threshold, for the actual boundary-seeded
distribution. The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective version supplies mass at least 1/(512 times 3^h) at excess h for k at least 10(h+1)]].
Its equation (11) gives the exact resulting finite minimum of weighted
column sums. At $h=1$ and $L\ge2$ the gain over the worst-column floor
is at least $1/1536$. A competitive evaluation or optimization of that
particular window minimum remains separate from the stronger direct
all-length floor above.

**Ceiling.** The pair's upper wall r3 (see
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]])
bounds what any route can reach; a certified floor exceeding r3
would refute L498, so progress reports against this door should
state their target rate against the window [19/10, r3] explicitly.
