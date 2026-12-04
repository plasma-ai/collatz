---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement
desc: Exact generalized-cycle constructions and the unresolved transfer to pointwise-restricted growing integer paths.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/closure|closure]]: Exact signed closure, positive splitting and the limits of least-residue descriptions.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/conditional_bounds|conditional_bounds]]: Fixed-period and small-bank bounds with explicit imported premises, and the unproved uniform chain estimate.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/construction_tests|construction_tests]]: Exact finite witnesses, the greedy split counterexample and the scope of lattice and reverse-search heuristics.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|evidence/]]: Exact finite cycle replay, complete small refinement censuses, word-boundary optimization and terminating radix first tests.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/fixed_families|fixed_families]]: A fixed-support exponential-polynomial calculation does not bound growing-period families.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/_index|growing_path_transfer/]]: Exact transfer failures and finite-length binomial constructions leave the growing-clock integer-path problem open.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/radix_selection|radix_selection]]: Whole-word compression, exact valuation forcing, finite controls and the remaining arithmetic selection problem.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/_index|whole_word_closure/]]: Exact closure corrections, their finite first tests and the remaining period-uniform integer problem.

***

For a positive integer generalized cycle
$$
2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,\qquad m_t=m_0,
$$
all banks and tolls are prime to $6$ and $D_i,K_i\ge h$.
Write $N=\sum K_i$, $D=\sum D_i$, $\tau=\sum\log_2C_i$ and
$\mu=(.99N-\tau)/t$.

The uniform supplier called **L3789** asks whether there exist one
integer $h\ge1$ and one finite $A$ such that every such cycle has
$\mu\le A$, uniformly over periods, banks, exponents and tolls.
A refutation must give unbounded means for **every** fixed $h$.
The intended connection to
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the actual-orbit target]],
uses a separate conditional consumer; no proof of that consumer or of
L527 is asserted here.

## Current argument

1. Exact closure and positive splitting are elementary; the
   [closure identities](closure.md) preserve every bank and toll.
2. [[theory/g1_tower/L8480_paid_three_edge_cycle/_index|A three-edge cycle with mean above 29/2]]
   shows why a complete construction must allow large paid tolls.
3. [[theory/g1_tower/L8481_endpoint_tree_completeness/_index|Endpoint-only binary refinement is incomplete]]
   even with all tree shapes and a fixed ordered exponent list.
4. [[theory/g1_tower/L8482_two_boundary_word_minimum/_index|Fixing the whole interior word repairs bank optimization]]:
   all banks are parametrized by one unrestricted integer shift, and
   the two boundary tolls can be optimized exactly.
5. [[theory/g1_tower/L8483_bounded_toll_radix_cycles/_index|A terminating bounded-toll construction]]
   supplies one cycle for every sufficiently large closing exponent
   $K$, at every floor $h$.
6. **[GAP 1]** For each fixed $h$, select words giving unbounded mean.
   In the explicit radix family this is exactly $t_h(K)=o(K)$ along
   a sequence. The tested congruence prefixes do not prove it. The
   [whole-word closure repairs](whole_word_closure/_index.md) eliminate
   anchor-bank and two-toll restrictions but leave arithmetic selection open.
7. The arithmetic alternative is a bound at any single fixed $h$, using
   the $1/100$ slack uniformly in the number of edges. **[GAP 2]** A period-uniform
   bound remains open. The [conditional bounds](conditional_bounds.md)
   describe one sufficient chain estimate with both endpoint prices
   retained; fixed-period logarithmic-form bounds and finite plateaus
   do not supply the required uniform estimate.
8. A pointwise-restricted growing-path statement, L3797, requires one
   compatible integer sequence with $K_i\to\infty$ and
   $C_i^{1000}\le2^{951K_i}$. The
   [exact target and transfer analysis](growing_path_transfer/_index.md)
   state its fixed-source growth envelope. **[GAP 3]** The canonical
   paid boundaries fail this pointwise floor, and grouping fixed cycles
   eventually fails it too. The tested aligned binomial replacement has
   finite length; its relaxations provide no infinite compatible family.

The [whole-word analysis](whole_word_closure/_index.md) proves a rational-bank
obstruction, exact one- and two-toll closure minimization, and a restricted
period-uniform bound for clustered corrections at constant exponents.
The proposed uniform path estimate is equivalent to a same-slack cycle
bound. Repetition proves P5 sufficient without a logarithmic-form input.
None of these results decides the full integer supplier.

Arithmetic selection across growing words and the period-uniform bound
both remain open. Neither a finite plateau nor a fixed-period estimate
decides them. The separate growing-path target remains open at exclusion
or construction of one compatible infinite path satisfying every
restriction. The strength of these gaps relative to L527 is unknown;
no strict weakening has been established.

Multiplying cycle equations cancels the free bank heights, but a lower
bound for the resulting linear form controls a cut edge, not the mean.
Moreover an order-free exponential dimension-cost shortcut is false by
[[theory/g1_tower/L8490_order_free_smooth_sum_loss/_index|smooth-sum counterexamples]].
The complete ordered integer problem is not resolved by that obstruction.

## Failures that constrain the next attempt

The [[theory/g1_tower/L8484_radix_height_lower_bound/_index|unrestricted-bank height lower bound is false]].
A successful lower-bound argument must exploit the special closing bank
arising from a power of two. Conversely, a large forced initial valuation
does not establish compression through the whole residual path.

[Word-selection tests](radix_selection.md) give the exact congruence,
the completed finite ranges and the open repair. At fixed native radix
word and boundary exponents the positive bank shift is unique, so the
next deformation must change those data.

[Construction tests](construction_tests.md) retain the small greedy
counterexample, the finite high-mean witnesses and the scope of the
failed heuristics. [Fixed families](fixed_families.md) explain why an
elementary obstruction for fixed exponential-polynomial data is not a
period-uniform obstruction.

## Integrality and controls

All constructions here use positive integer banks, exact affine
equations, positive integer tolls and natural units modulo $2q$.
The proofs repeat the decisive algebra for $3x-1$ and natural $5x+1$.
A generalized cycle is not an actual orbit cycle. No density,
two-adic realization, finite search maximum or control-map analogy
supplies the missing single-integer Collatz implication.

All new claims have author-recorded standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|re-runnable exact evidence]]
supports the finite assertions and first tests; it proves no
asymptotic compression or uniform bound.
