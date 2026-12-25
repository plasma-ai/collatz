---
name: research/basin_section_rigidity
desc: An exact Boolean-section route to Collatz convergence, with its unresolved regularity supplier, proved consumers, control basins, and guarded-descent repairs.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-12-24T10:15:17Z
---

# research/basin_section_rigidity

[[research/_index|..]]

[[research/basin_section_rigidity/elimination_limits|elimination_limits]]: A finite Boolean coefficient-graph lemma and a concrete countermodel delimit what literal section elimination proves.

[[research/basin_section_rigidity/evidence/_index|evidence/]]: Reproducible finite section normalization, Boolean-model, control-basin, and pair-descent witnesses with no guessed basin labels.

[[research/basin_section_rigidity/guarded_repair|guarded_repair]]: Exact pair and guarded-index descent repairs, a useful inverse block, all four control basins, and the remaining unbounded valuation-crossing problem.

[[research/basin_section_rigidity/harmonic_criterion|harmonic_criterion]]: A one-sided harmonic criterion. Every positive orbit reaches 1 exactly when the sum of 1/n over the starts n that reach 1 while 2n + 1 does not is finite, and exactly when a sum over the pairs j, 6j + 1 with a ternary weight is finite. Proved on L12442 and L13522. The finiteness is open and equivalent to the target, and at the target 13 in place of 1 the same sum diverges.

[[research/basin_section_rigidity/kernel_geometry|kernel_geometry]]: Under the Subspace Theorem the affine sections of any invariant have the same metric of disagreement up to scale. The scale vanishes for the indicator of reaching one exactly when every start reaches one. Fair digits determine the metric. Its values for shifts are unbounded.

[[research/basin_section_rigidity/quotient_failure|quotient_failure]]: Fair pair absorption yields a one-dimensional section quotient for both signs, while exact control errors show that quotient closure is not faithful.

[[research/basin_section_rigidity/section_span|section_span]]: Coefficientwise mixed equations and exact section normalization, followed by the conditional construction of two genuine Mahler equations.

[[research/basin_section_rigidity/stateful_descent/_index|stateful_descent/]]: A stateful exact descent policy, reflection certificates, failed packet compensation, and the open global capture condition equivalent to convergence.

***

## Target and exact sketch

The target is that every positive integer reaches 1 under the shortcut
$T(2n)=n$, $T(2n+1)=3n+2$. Set $b(0)=0$ and let $b(n)$, for $n>0$, be
the indicator that its orbit never reaches 1. Then $b(1)=0$ and

$$b(2n)=b(n),\qquad b(2n+1)=b(3n+2).$$

The proposed analytic mechanism is finite dimension of the exact rational
span $V$ of all iterated sections $C_{m,r}b(n)=b(mn+r)$, with $m=2,3$ and
$0\leq r<m$. The complete conditional argument is:

1. The actual bad-set indicator satisfies the exact coefficient equations.
2. **Open supplier:** Boolean coefficients, the oriented $+1$ relation,
   and the positive-integer domain force $\dim_{\mathbb Q}V<\infty$.
3. Exact finite section closure supplies separate 2-Mahler and 3-Mahler
   equations for the same series $B(z)=\sum b(n)z^n$.
4. The published simultaneous-base theorem makes $B$ rational.
5. Rational Boolean invariants are constant on positive indices, and
   $b(1)=0$ makes that constant zero.

The [[research/basin_section_rigidity/section_span|section-span argument]]
proves the coefficient equation, normalization, and finite-span interface
without assuming invertible Mahler matrices. It consumes
[[../library/adamczewski_bell_2017_mahler_functions/theorem_1_3|Adamczewski--Bell
Theorem 1.3]] only after constructing the two distinct equations. That
published theorem is recorded in the library as claims checked, proof not
verified; its deep proof is not reconstructed here. The final consumer is
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052's
periodic invariant theorem]].

For this actual $b$, the missing finite-span assertion is equivalent to
the target: its forward implication is the displayed argument, while
convergence makes $b$ identically zero. No strictly weaker keystone is
claimed. A second exact consumer is
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]:
eventual equality $b(3n+1)=b(3n+2)$ also suffices, and its availability for
the actual $b$ is again equivalent to convergence.

## What the first section test decides

Every joint section word normalizes to $b(3^j n+s)$ with $0\leq s<3^j$.
Through depth three, 155 nonempty words give exactly 40 formal labels,
including the identity, and 116 repeat an earlier label. The label counts
by ternary level are $1,3,9,27$. The first section without elimination by
this normalization is $b(3n)$.

These are formal affine labels.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559
(tier 0, under the finite-place rational Subspace Theorem) shows that
distinct labels of a nonconstant invariant give distinct functions]], so
the normalization finds every identity between two section words.
Under the same theorem, for a nonconstant real invariant,
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] gives linear independence over $\mathbb R(n)$ for
all distinct reduced labels, even allowing
$o(X/\sqrt{\log X})$ exceptions through $X$. This concerns
linear relations. It does not exclude arbitrary Boolean relations. The
[[research/basin_section_rigidity/kernel_geometry|page on the geometry of
the kernel]] gives the size of the set where two sections differ. The
[[research/basin_section_rigidity/elimination_limits|finite Boolean
elimination lemma]] states the narrower consequence that is held without
that theorem.

## Controls and integrality

Retain the basins of the 5 and 17 cycles for $3x-1$, and the 13 and 17
cycles for $5x+1$. Each has a nonzero Boolean indicator vanishing at 1.
Every control obeys its own native coefficient equations. By L5052 its
generating function is nonrational, so it cannot have a finite joint
section span in two independent bases. This conclusion uses the
simultaneous-base consumer, not a finite rank experiment.

The following entries are certified indices at which the proposed identity
fails. All involved trajectories close in known finite cycles; unknown
$5x+1$ trajectories are never assigned zero.

| Identity | $3x-1$: 5 | $3x-1$: 17 | $5x+1$: 13 | $5x+1$: 17 |
| --- | ---: | ---: | ---: | ---: |
| $b(3n+1)=b(3n+2)$ | 1 | 5 | 1 | 5 |
| $b(3n)=b(n)$ | 3 | 7 | 5 | 17 |
| $b(3n)=b(3n+1)$ | 2 | 7 | 4 | 11 |
| $b(2n+1)=b(n)$ | 2 | 8 | 2 | 8 |
| $b(2n+1)=b(3n+2)$ | 1 | 5 | 1 | 8 |

The last row names the literal plus-map equation, which these controls
must violate. The [[research/basin_section_rigidity/evidence/_index|evidence
driver]] regenerates every witness and the section normalization.

Individual positive indices survive every operator used in the exact
sketch. Booleanity supplies the finite alphabet in the rationality
consumer. Divisibility guards, first entries into residue classes, and
the expanding relation $g(4n+2)=g(n)$ use integers, not arbitrary 2-adic
points or averages.

## Repairs and exact failures

The [[research/basin_section_rigidity/quotient_failure|density-zero
quotient]] has dimension at most one using L1000 at its author standing,
for both signs of the multiplier-3 map. The two minus basins exhibit
nonzero elements of its exact kernel. Thus quotient closure does not
supply exact closure; plus-specific faithfulness remains an open,
target-equivalent assertion.

[[research/basin_section_rigidity/harmonic_criterion|The harmonic criterion turns the quotient into a limit under one hypothesis: if the starts $n$ that reach 1 while $2n+1$ does not have a finite sum of $1/n$, every positive orbit reaches 1]].
The hypothesis is again equivalent to convergence, and at the target
13 in place of 1 the same sum diverges.

The [[research/basin_section_rigidity/guarded_repair|integer descent repair]]
retains actual endpoints. Universal pair descent and universal guarded
descent are both equivalent to convergence. Local pair descent alone does
not imply basin agreement, and a greedy forward/inverse policy cycles
even in a known convergent component. A valid inverse block does bypass
some arbitrarily long forward odd runs, but
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053]]
rules out universal coverage by any bounded list of literal guarded words.

The [[research/basin_section_rigidity/stateful_descent/_index|stateful
construction]] combines a forward spine, inverse blocks, and exact odd-run
reflections. It resolves the explicit increasing-block and cancelled-detour
fixtures, but global termination remains open. Repeated and delayed growth
packets refute the proposed local compensation ranks. A stronger search
uses the complete union of smaller orbits, with no inverse-depth cutoff;
its missing input is a theorem forcing the new orbit into that union.
An inverse-division budget proves height lower bounds for arbitrary
guarded words and sharp minima on CRT families. It supplies no upper
capture bound or universal rank.

## Standing

The target and exact finite-span supplier remain open. L5050, L5052 and
L5053, as well as the stateful construction's L5054--L5057, are author-tier
results. Finite checks and agreement among the
consumers add no independent tier. This sketch makes no claim that the
generating-function reformulation is new: its coefficient interface is
the one in [[../library/berg_meinardus_1994_functional_equations/_index|Berg--Meinardus,
Lemma 6 and Theorem 5]], re-derived on the section-span page.
