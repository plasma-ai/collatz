---
name: research/g0_cycles/full_u_weighted_selection
desc: "Same-source S/U half-target sketch, positive-triple and weighted-pair obstructions, surviving mixed repairs, and exact structured S-conductor exclusions."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-29T12:15:27Z
---

# research/g0_cycles/full_u_weighted_selection

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|actual_order_selection]]: Fixed-coefficient denominator descent, ordinary order exclusions, rational binary reset admission, and the remaining actual-source target-selection gap.

[[research/g0_cycles/full_u_weighted_selection/circuits|circuits]]: The exact physical lattice in a block conjugacy, local ordinary realizers and the limited force of cyclic circuit equations.

[[research/g0_cycles/full_u_weighted_selection/constructions|constructions]]: Full-U path and quotient-tour constructions, the exact S-commutator criterion, near-square failures, and the live positive/mixed cut continuation.

[[research/g0_cycles/full_u_weighted_selection/cut_selection|cut_selection]]: Conditional two-sided cuts, complete same-type smooth-weight failure, all-root positive and mixed repairs, and a complete positive-triple decision method.

[[research/g0_cycles/full_u_weighted_selection/discriminating_controls|discriminating_controls]]: Two compressed full-U sources reach large minimum and small occupancy, yet exact long-context cuts repair every minimum root.

[[research/g0_cycles/full_u_weighted_selection/evidence/_index|evidence/]]: Re-runnable author controls for all-root weighted bounds, the twisted seam, near-square transfers, complete signed corrections and wider target comparisons.

[[research/g0_cycles/full_u_weighted_selection/local_contexts|local_contexts]]: Local context repairs without global spread, their uniform-window ceiling, and positive near-cell controls for word-weighted selection.

[[research/g0_cycles/full_u_weighted_selection/occupancy|occupancy]]: Reciprocal occupancy and context packing restrict ordinary block orders, while an exact full-U family blocks the inference to few valleys.

[[research/g0_cycles/full_u_weighted_selection/resonant_selection|resonant_selection]]: Refined conductor units, rational-cycle images, scoped residue obstructions, and ordinary inverse-lattice repairs of periodic target selection.

[[research/g0_cycles/full_u_weighted_selection/source_conditioning|source_conditioning]]: Why coprime conductors and negative marginal target lifts do not refute joint-source construction; exact small-box and shorter-period controls.

[[research/g0_cycles/full_u_weighted_selection/target_admission|target_admission]]: Boxed and box-free half targets, the ordinary leastness consumer, complete signed corrections and the unresolved legal conductor supply.

***

The target is the changing-height implication for a globally least primitive
positive ordinary unit cycle of even totals $(2t,2a)$ in the band
$3^t<2^a<4^t$: supply an admitted legal periodic half word. Constant
absolute half-height and omitted parity cases are separate. All new
statements here have author standing; the target remains open.

Let $e$ be the full exponent word, $D=2^a-3^t$, $M=2^a+3^t$,
$h_i=\sum_{j<t}e_{i+j}-a$, $\ell_i=\max(-h_i,0)$,
$r_i=\max(h_i,0)$, and $H_i=|h_i|$. For its unique closed rational
unit cycle define

$$
P_i=2^{\ell_i}x_i,\quad Q_i=2^{r_i}x_{i+t},\quad
S_i=P_i+Q_i,\quad U_i=P_i-Q_i,
\quad \alpha_i=e_i+\ell_i-\ell_{i+1}.
$$

Here $\alpha$ and $S$ are $t$-periodic and $U$ is $t$-antiperiodic.
The two full source coordinates must belong to the same orbit. On an
ordinary source they are integers. Conversely, if both are integral at
every phase, $x_i=2^{-\ell_i}(S_i+U_i)/2$ is dyadic rational; its
closed-word denominator is odd, hence $x_i$ is ordinary. Full U alone
does not give this conclusion.

The editable argument has two continuations:

1. The literal source formulas, minimum-root intervals, integer norm lower
   bound and corrected half seam are established. The seam is supplied by
   [[theory/g0_cycles/L2724_twisted_half_track_fold/_index|L2724, which makes the folded endpoints legal without assuming individual track closure]].
2. **Cut gap.** Select a nonzero mixed x/S expression or positive
   three-point expression with $H_6<1$, using the complete same-source
   ordinary S/U equations. This would contradict ordinary membership.
   The strict physical-pair supplier from full U alone is false by
   [[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_index|L2722, including the paired-coefficient and interval-subdivision repairs]].
   Enlarging it to within-family P and S differences and positive physical
   pairs still fails by
   [[theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_index|L2723, whose weighted and positive three-point repairs do fire]].
   Even all signed smooth weights within either the physical or S family
   fail on
   [[theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_index|L2726's full-U word, with both infinite exponent tails excluded]].
   That word still has positive three-point and mixed x/S repairs at all
   four surviving minimum roots. Positive three-point selection alone is
   also false on the relaxed full-U domain by
   [[theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_index|L2728's all-odd word]],
   while three mixed forms cover all its surviving roots. Ordinary S is
   absent in every example.
3. **Target gap.** Alternatively supply a periodic integral profile
   $0\le q_i\le H_i$ with
   $v_i=\alpha_i+q_{i+1}-q_i\ge1$ and $D\mid N(q)$, where
   $N(q)=\sum_{i<t}3^{t-1-i}2^{\alpha_0+\cdots+\alpha_{i-1}+q_i}$.
   The corrected folded endpoints and complete signed correction equations
   are available. A legal one-term numerator satisfying this conductor is
   supplied on two literal anticycle languages by
   [[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|common affine factors that retain ordinary divisibility and the entire box]].
   [Target admission](target_admission.md) gives the remaining general gap.
4. Only after ordinary admission does leastness apply: the positive target
   has primitive period at most $t<2t$ and cannot be the fixed cycle because
   $a<2t$. This consumer is established conditionally; no rational target
   or bounded word search substitutes for admission.

The [cut analysis](cut_selection.md) distinguishes the false families from
the live ones. The [construction analysis](constructions.md) records tested
full-U path operations, the local near-square obstruction and the failure of
a fixed-edge supplier. These facts do not prove impossibility of all cut or
carry methods. The [evidence](evidence/_index.md) retains exact source words
and the needed tests; the new large counterexamples have their own claim
owners and evidence.

The cut continuation retains mixed x/S forms. The union with
positive three-point cuts remains unrefuted on full U, but positive triples
alone are insufficient. An absolute-mass bound gives a sufficient all-root
test for selected mixed forms, not their universal selection. In parallel,
[[theory/g0_cycles/L2727_quotient_tours_and_s_conductor/_index|the S-commutator criterion identifies exactly what a quotient-block swap must preserve]].
Nontrivial local swaps in the retained large example all fail that
divisibility condition. [[theory/g0_cycles/L2729_one_exception_s_conductor/_index|A one-exception block identity excludes ordinary S in an infinite full-U family]],
while [[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|the two-sided context argument excludes arbitrary orders of that alphabet with boundary spread at most five]],
conditional on the retained author minimum estimates. All its mechanical
balanced orders satisfy that spread.
[[theory/g0_cycles/L11056_local_context_minimum/_index|Local contexts remove the spread restriction for a conditional finite-period exclusion through physical odd period two to the power 170]].
The [local analysis](local_contexts.md) records the uniform estimate's finite
ceiling and exact word-weighted repairs on large excursions and a positive
near cell.
[[theory/g0_cycles/L11057_weighted_context_occupancy/_index|Reciprocal occupancy and harmonic context packing give a necessary restriction on surviving ordinary orders]].
The [occupancy analysis](occupancy.md) records the remaining arithmetic gap
and [[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_index|an exact rational full-U family blocking a geometry-only inference to bounded valley count]].
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|Explicit boxed targets settle least-source descent for every order of this literal alphabet]],
and even allow arbitrary fixed-edge counts before its bare anticycle.
They also cover the seven-edge near-cell anticycle language.
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|A complete finite conductor spectrum isolates a positive resonance in a third literal language]]
where the universal stationary-factor extension fails even box-free.
The [resonant selection argument](resonant_selection.md) refines the
surviving conductor units and distinguishes its rational-cycle images
from an ordinary exclusion. It retains exact local-rule failures and
their inverse-lattice repairs:
[[theory/g0_cycles/L11063_inverse_lattice_resets/_index|every order with four through seven fixed edges has an ordinary half target]],
and [[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|a signed inverse lattice supplies three returning patterns including a zero-fixed-edge block]].
Both use ordinary admission before leastness; arbitrary source coverage
remains open. The [actual-order selection account](actual_order_selection.md)
separates fixed-coefficient total-closure rigidity from ordinary-source
exclusions. It retains the corrected shadow cases and proves unbounded
sparse and dense literal-order exclusions, while arbitrary orders remain open.
The [circuit analysis](circuits.md) keeps the exact physical lattice
and the ordinary residual conditions; the
[large-minimum controls](discriminating_controls.md) test the
small-occupancy regime with strict repairs at every root.
[[theory/g0_cycles/L11061_block_context_threshold/_index|An exact finite threshold excludes ordinary A/B sources below the stated half period without a minimum upper premise]].
The least-source construction does
not exclude all ordinary orders without leastness: the target can lie
outside the original language. Strict mixed-form supply and arbitrary-source
block coverage remain open. A finite
weighted window cannot exclude unbounded exponents, and a successful
sample cannot prove selection. The simultaneous ordinary conductor remains
the essential missing premise in all rational counterexamples.

[Source conditioning](source_conditioning.md) distinguishes exact conductor
identities from a false independence inference. The legal-profile chain
excludes the smallest boxes from full U; the small endpoint effects have an
exact shorter-period explanation. Neither a negative marginal lift nor a
failed aggregate budget refutes a pointwise constructor on the joint source.
The [admission account](target_admission.md) also keeps the least-source and
all-ordinary-source quantifiers distinct. These failures do not settle the
target or exhaust the mixed and joint-conductor continuations.

The classical Collatz conjecture implies absence of every nonfixed positive
ordinary cycle, hence implies this restricted source-to-target statement
vacuously. The classical conjecture and rational-cycle setting are described
in [[../library/lagarias_1990_rational_cycles/_index|Lagarias's introduction, which provides the published problem context]].
No converse from this even-even, changing-height restriction to the full
cycle conjecture or the full Collatz conjecture is established. No nontrivial
implication to a recognized published open problem is known here for the
stronger rational full-U enlarged-cut supplier.
