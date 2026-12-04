---
name: research/models_computation/unit_return_trace/height_depth
title: "Height and depth in literal unit-return densities"
desc: "A contracting source-height tail, an open finite-source limit, and exact word and first-visit boundary tests."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Height and depth in literal unit-return densities

[[research/models_computation/unit_return_trace/_index|..]]

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|evidence/]]: Exact integer witnesses, source-height bounds, repetition tests, and explicitly numerical diagnostics.

[[research/models_computation/unit_return_trace/height_depth/first_visits|first_visits]]: Convergent first-visit potentials, an exact moving-cut reversal, and the cycle defect retained by compensation.

[[research/models_computation/unit_return_trace/height_depth/rates|rates]]: The stronger exponential moment has a logarithmic first-hit consequence; packing and finite poles do not supply a separator.

[[research/models_computation/unit_return_trace/height_depth/repeated_words|repeated_words]]: Heavy integer descents, a full-word height dichotomy, and an equal-slope counterexample above the finite cut.

[[research/models_computation/unit_return_trace/height_depth/source_height|source_height]]: A contracting coefficient remainder on a growing ladder, with its open finite-source term and retained controls.

***

The target is exclusion of nonterminal positive integer Collatz cycles.
All proved or refuted claims here are author-recorded. The density criterion
and its finite-source ladder remain open; neither is a strictly weaker keystone.

## End-to-end sketch

1. A hypothetical primitive cycle supplies the positive integral original-unit
   odometer and literal native return of L8120-L8122. Its phase labels and
   ordinary maximum height remain part of the input.
2. L8130's exact finite exception certificate places every nonterminal cycle
   at odd integers at least 1025, none divisible by three.
3. With s=log_2(3), R=6/3^s, u=3076/3075 and rho=R*u^(-s), its dyadic product
   gives W>=rho^r. Full and partial laps then give h_k(y)>=kappa_y rho^k
   at every depth. The density itself is independently constructed by L8129.
4. [GAP 1] L8138 asks for liminf h_k(y)/rho^k=0 at every fixed positive odd
   integer y>=1025 prime to three. This would contradict step 3 and prove L526.
5. L8137 supplies a finite-source approximation with an explicit tail. That
   tail contracts geometrically on B_j=256*2^j-1, k_j=128+512j.
6. [GAP 2] L8144 asks that its finite-source term, divided by rho^k_j, tend to
   zero. This is a tested sufficient route to GAP 1; it is not proved.

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|The density construction keeps the full ordinary integer preimages]]. [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|The finite exception certificate supplies the threshold 1025]]. [[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|The light-depth statement records the remaining all-integer quantifier]]. [[theory/models_computation/unit_return_trace/L8137_source_height_remainder/_index|The source-height bound isolates a contracting remainder]]. [[theory/models_computation/unit_return_trace/L8144_ladder_source_decay/_index|The growing finite-source term is the live gap]].

The stronger Green-moment assertion L8133 remains open and still implies this
criterion. It additionally forces a uniform logarithmic first-hit bound by
L8139. That overshoot is a reason to attack the liminf instead; it is not a
proof that the liminf is logically independent of all stopping-time bounds.

## What the boundary tests decide

[[theory/models_computation/unit_return_trace/L8139_green_first_hit_bound/_index|The single-word bound identifies the stronger moment obligation]]. [[theory/models_computation/unit_return_trace/L8143_heavy_proper_descents/_index|Proper integer excursions can be heavy]]. [[theory/models_computation/unit_return_trace/L8140_repeated_word_height/_index|Full periodic words nevertheless pay an exact ordinary-height cost unless they truly return]]. Equal block slopes cannot replace equal words: the 2767 path retains a
nonzero intercept difference throughout an above-cut example.

[[theory/models_computation/unit_return_trace/L8141_first_visit_cycle_boundary/_index|First visits give a finite potential but retain a cycle-entry term]]. [[theory/models_computation/unit_return_trace/L8142_moving_cut_first_visit_drift/_index|A moving cutoff fails by an exact infinite-tail counterexample]]. The fixed-cut gradient is still unproved. Full affine compensation makes
the potential monotone but flat exactly on cyclic edges, including the controls.

## Meaning and next mathematical input

Distinct-source packing alone permits heavy reduced data at all depths.
Finite scalar pole data cannot distinguish the retained positive shadows of
negative cycles. A proper excursion has no uniform normalized weight penalty.
The surviving upper-return estimate must therefore use exact word-dependent
intercepts and actual integer source height. Repeated-word rigidity controls
one subclass and expressly retains actual integer fixed points.

The needed input is a bound on the changing-word upper-return mass at one
fixed integer target sufficient for L8144, or an independently signed
first-entry bound in L8141's residual. A concrete refinement is to bound the
off-predecessor source sets with their cancellations retained: the common
source tail is far too coarse at the tested wide edges. Neither such estimate
has been supplied. Larger scans alone do not close either gap.

## Residue measure and the countable exceptional set

The maps f_a(z)=2^(-a)(1+3z) on Z_3 with probabilities 2/3^a determine a
compatible probability measure nu, and h_k(z)=3^k nu(z+3^k Z_3).
Its mean over residues is one. For each q>1, at most 3^k q^(-k) residues
satisfy h_k>q^k. Their infinitely-often set has Haar measure zero, since the
sum of q^(-k) is finite. Covering by their depth-k balls also gives Hausdorff
dimension at most 1-log_3 q when 1<q<3. Taking countably many q decreasing
to one gives limsup h_k(z)^(1/k)<=1 almost everywhere. For beta>1 choose
q<beta; eventual h_k<=q^k implies G_beta(z)<infinity there.

None of these almost-everywhere statements controls the countable positive
integers. Negative integer cycles and sufficiently heavy positive rational
cycles are explicit exceptional points. The two small rational fixtures and
both plus-five cycles must be compared at their own rates, not all declared
heavy at the fixed production-three rho. The controls page retains this
distinction and the genuine threshold-ten edge.

## Reading and evidence

[[research/models_computation/unit_return_trace/height_depth/rates|The rate argument retains the packing and pole failures]]. [[research/models_computation/unit_return_trace/height_depth/source_height|The height calculation retains complete upper excursions and controls]]. [[research/models_computation/unit_return_trace/height_depth/repeated_words|The word calculation gives both the height proof and its exact failed coarsening]]. [[research/models_computation/unit_return_trace/height_depth/first_visits|The first-visit account exposes the cycle boundary and its attempted compensation]]. [[research/models_computation/unit_return_trace/height_depth/evidence/_index|All finite witnesses and tests have a rerunnable evidence entry point]].
