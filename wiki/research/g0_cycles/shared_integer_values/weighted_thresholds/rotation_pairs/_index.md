---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs
desc: Shared rotation differences exclude up to four unequal prefix cuts on nontrivial positive integer cycles.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: 2026-12-22T21:09:56Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs

[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|evidence/]]: Complete finite remainder and exact witnesses for rotation-pair exclusions and their restricted repair.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/_index|selector_classes/]]: Two unbounded pair-selector classes, small-gcd examples and limits of rational flatness.

***

The shared-value identity compares two cyclic affine numerators before
projecting away either endpoint. For a literal integer unit cycle,
D(y_i-y_j)=N_i-N_j, with D prime to six. Sparse disagreement of prefix
paths can therefore yield a small nonzero integer divisible by D.

[[theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_index|Two disagreements are excluded]] by a shorter-arc bound,
an effective logarithm tail and a complete finite remainder. This is an
unbounded-length class result, not a selector placing every flat or least
cycle in the class. The [[theory/g0_cycles/L10344_minimum_support_pair_selector/_index|minimum-support three-site selector is false]].
[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|Allowing all pairs]]
gives a sharp upper bound of $7/13$ on the least core ratio for
$\mu\le3$ and $5043041/5077565$ for $\mu\le4$. At five unequal
cuts the pair test can fail.

## Leastness and the unit boundary

Normalizing n+q=2^(a+1)3^h*v to n_star+q=2^(a+h+1)v preserves a
summit and gives a smaller positive integer entrance when n_star>0.
It need not preserve recurrence. At offset five, the cycle minimum 187
has a=5 and cofactor 3; normalization gives 123, with (3*123+5)/2=187,
but 123 is not in the cycle. This is a counterexample to the recurrence
inference, not to ordinary least-cycle flatness.

Swapping two unequal adjacent exponents at fixed K,E changes an affine
numerator by a signed power of two times a power of three times
(2^delta-1). The one-site gap bound in L10341 makes this nondivisible
by the full D. Thus that elementary order surgery cannot preserve a
nontrivial ordinary integer cycle. Several coordinated changes are not
classified; they would have to restore full divisibility and closure.

Pair integrality alone also loses information: 427/5-187/5=48 while
both vertices are nonintegral. A repair of leastness must produce a
smaller closed integer cycle, or derive direct ordinary steep exclusion.
Neither is provided by these differences. The whole-cycle inputs F
and S_min remain open.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|evidence]] retains the exact word witness,
controls, complete two-site remainder and explicitly finite diagnostics.

[[theory/g0_cycles/L10346_sparse_pair_selector_classes/_index|Two unbounded selector classes]]
have separate arguments for at most three descent letters and for
comparisons with at most three unequal cuts and displacement gcd
greater than three. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/_index|small-gcd examples and anchored-capacity tests]]
illustrate the limits of using rational flatness to bound $\mu$.
No blanket restriction to methods explicitly using prime divisors of D follows.
