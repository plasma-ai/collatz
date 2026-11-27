---
name: research/g0_cycles/integral_conductor_systems
desc: "A full-conductor cycle-exclusion sketch, exact Smith and transfer identities, and the unresolved selection of an integral descent or strict norm certificate."
tags: []
sources: []
created: 2026-10-26T10:32:49Z
updated: 2026-10-26T10:32:49Z
---

# research/g0_cycles/integral_conductor_systems

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/integral_conductor_systems/controls|controls]]: Finite transfer guards from the full-order height-37 construction, three rational half-cells, padded folds and two ordinary affine blocks.

[[research/g0_cycles/integral_conductor_systems/evidence/_index|evidence/]]: Exact finite author checks for transfer controls, rational diagnostics, trace coverage and the signed radius-two norm trap.

[[research/g0_cycles/integral_conductor_systems/norm_repair|norm_repair]]: Exact norm divisibility and complete signed one- and two-monomial correction tests on the L1056 word, with the unresolved uniform additive selector.

[[research/g0_cycles/integral_conductor_systems/surgery_and_folds|surgery_and_folds]]: Exact failures of adjacent and additive-reachability repairs, the restricted prime-conductor argument, and the existing changing-mass fold interface.

***

## Target and current argument

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526: every
positive shortcut-Collatz periodic point is 1 or 2]]. The equivalent odd-cycle
problem excludes every primitive positive exponent word other than $(2)$
whose forcing-one cyclic affine system has a positive integer solution.
No proof or refutation of this target is obtained here.

For a word $e$ of length $K$ and sum $A$, put
$\Delta=2^A-3^K$ and
$\rho(e)=\sum_{j<K}3^{K-1-j}2^{\sum_{i<j}e_i}$.
The proposed whole-target argument has the following links.

1. If a nontrivial positive integer cycle exists, choose one with least
   primitive odd period, then least maximum among those of that period.
   Its odd phases all exceed one, $\Delta>0$, $A<2K$, and
   $\Delta\mid\rho(e)$. This reduction is proved: multiply
   $2^{e_i}=3+1/x_i$ around the cycle and use the well-ordering of the
   positive integers.
2. [[theory/g0_cycles/L2220_cyclic_smith_transfer/_index|L2220 identifies
   the exact Smith class]] of the forcing vector and computes how it
   changes under a two-position exponent transfer. This link is proved at
   author standing, for general odd multiplier and integer forcing.
3. When $\gcd(K,A)>1$, a literal shorter trace with coprime odd mass
   gives an integral nontrivial descent. This is the conditional
   [[theory/g0_cycles/L2900_changing_mass_trace_descent/_index|L2900
   construction]], rederived in [the fold analysis](surgery_and_folds.md).
   **[GAP 1]** There is no supplier covering every varying-mass or
   surviving-mass-factor word.
4. In the remaining cells, supply either full-conductor nondivisibility,
   or a nontrivial integer target of smaller period, or of the same period
   and smaller maximum. **[GAP 2]** The exact numerator criterion does not
   select such a target. [The transfer analysis](surgery_and_folds.md)
   and [the norm analysis](norm_repair.md) locate the failed repairs.
5. If both gaps were closed, the chosen cycle would be impossible. This
   last implication is proved, but its required universal coverage is open.

The unrestricted missing exclusion is equivalent to the target. No claim
that a strictly weaker keystone has been isolated is made. A rational
counterword can refute a rational-domain supplier; it does not refute a
supplier restricted to ordinary integer cycles.

## What moved and what remains

Every adjacent unit transfer from an integral source has denominator
$|\Delta|/\gcd(|\Delta|,c)$. For $c=1$, $|\Delta|>1$, selecting the
move at a minimum cannot preserve the original integer lattice. This
removes the proposed adjacent move from the descent sketch. Nonadjacent
and coupled transfers survive as possibilities but have no uniform
integer-conditioned selector here.

Direct norm descent by one or two signed monomial corrections cannot
start from the specified L1056 representative. The complete finite
test covers 122 single corrections and 7320 two-position corrections.
Its scope excludes neither larger support nor temporary norm increases.
Trace first tests reproduce existing L2900 coverage; they supply no
additional family of excluded integer cycles.

The [retained executable evidence](evidence/_index.md) contains the exact
words, domains and checks. Large rational phases, additive reachability
modulo the conductor, and finite prime tests do not supply the missing
ordinary integer target. No credible new uniform construction is supplied
by these tests; expanding the same finite censuses would not close either
gap.

The [initial transfer controls](controls.md) include the H37 full-order
word, primitive rational half-cells, L1077 padding, and the ordinary affine
blocks. Their finite residue observations impose no uniform impossibility
theorem on prime selection or changed-numerator surgery.

## Scope beside the existing approaches

[[research/g0_cycles/global_large_reversal_returns/_index|The sparse
block-resultant approach]] and
[[theory/g0_cycles/L2055_sparse_block_resultant_bound/_index|L2055]]
retain their structured equal-length-block scope; growing block count and
unequal blocks are not excluded here.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|The
sum-fold complement]] and
[[theory/g0_cycles/L2006_constant_height_fiber_order/_index|L2006]]
obstruct specified identical-sum lifts, not all changes of word and numerator.
[[research/g0_cycles/coupled_height_excursions/_index|Coupled height
excursions]] retain the full ordinary-word closure obligation.
All conclusions here remain author-recorded, with L526 open.
