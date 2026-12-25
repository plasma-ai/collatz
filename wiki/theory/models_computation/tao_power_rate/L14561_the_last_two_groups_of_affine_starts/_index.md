---
name: theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts
desc: |
  Conditional on disagreement, a fixed list of affine sections
  of a positive-variance mark typically takes two values. The
  limiting weights of the possible splits resolve the
  coalescence distance simultaneously on every pair.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
id: L14561
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on the integers. Fix s>=2
  distinct maps alpha_i(n)=3^a_i n+I_i, with a_i nonnegative
  integers and I_i integers. Let J_m count odd sites before
  time m. Two paths coalesce when their sites and adjusted
  counts H_i(m)=a_i+J_m(alpha_i(n)) agree at a common time.
  A split A,A^c, with 1 in A and A^c nonempty, is attainable
  if on some low-bit prefix the coalescence classes are exactly
  these two blocks. There are nonnegative weights w_A, positive
  exactly on attainable splits, for which each distance d_ij
  of L14558 is the sum of the weights separating i and j.
  Let f be bounded real on positive
  integers with f(Tx)=f(x) outside a finite set, extended by
  zero on nonpositive arguments. Let V(n) be the vector of
  f(alpha_i(n)), and V_A the vector obtained by assigning
  one independent draw from the natural law of f to each
  block of the split. For n uniform on the positive integers
  through X, three or more values or an unattainable split
  have probability O((log X)^(-3/2)).
  For the following test formula assume the finite-place
  rational Subspace Theorem and put gamma=1-(log_2 3)/2.
  Uniformly in real g bounded by one in absolute value and
  zero on constant vectors, sqrt(log_2 X) E g(V(n)) =
  2 sqrt(gamma/pi) sum_A w_A E g(V_A) + o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14181, L14401, L14558]
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:56:29Z
---

# theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_proof|_proof]]: Stop at a common prefix. With three or more classes the
expected remaining distance is negligible by the triple
bound. Apply the product law of labels on the two remaining
classes and increase the prefix length.

***

Take a finite list of at least two distinct maps
$\alpha_i(n)=3^{a_i}n+I_i$ with $a_i\in\mathbb Z_{\ge0}$ and $I_i\in\mathbb Z$.
For $T(2x)=x$, $T(2x+1)=3x+2$, write $J_m(x)$ for the odd
count before step $m$. At date $m$ group the starts according
to equality of both site and adjusted count
$H_i(m)=a_i+J_m(\alpha_i(n))$. This partition depends only
on the first $m$ low bits of $n$. Groups can merge and never
divide. Call a split into $A,A^c$ attainable if at some finite
prefix the partition has exactly these two groups. Always take
$1\in A$ and $A^c\ne\varnothing$.

## One weight for each split

There are weights $w_A\ge0$, positive precisely for attainable
splits, such that the distances of [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]] satisfy

$$
 d_{ij}=\sum_{A\text{ separating }i,j} w_A.
$$

The weights arise by following the distances of the remaining
maps after a common prefix. They depend only on fair bits.

## What disagreements look like

Assume the finite-place rational Subspace Theorem. For a
bounded real $f$ with $f(Tx)=f(x)$ outside a finite set of
positive integers, set $f(x)=0$ on nonpositive arguments.
Draw $n$ uniformly from $1,\ldots,\lfloor X\rfloor$ and put
$V(n)=(f(\alpha_i(n)))_i$. Define $V_A$ using two independent
draws from the natural law of $f$, one on each side of the split.
With $\gamma=1-(\log_2 3)/2$,

$$
 \sqrt{\log_2 X}\,\mathbb E g(V(n))
   = 2\sqrt{\gamma/\pi}\sum_A w_A\,\mathbb E g(V_A)+o(1)
$$

uniformly for $|g|\le1$ vanishing on constant vectors.

The probability of three or more values, or of two values
giving an unattainable split, is $O((\log X)^{-3/2})$. This
last bound, like the distance formula, uses only fair bits.

For a mark of positive variance, given a disagreement, the
probability that it divides the list at $A$ tends to
$w_A/\sum_B w_B$. Indeed the probability that two independent
values differ is positive and is the same for each split.
At variance zero there is no such deduction.

## Standing

Proved at tier 0. The [proof](_proof.md) gives the derivation.
No verification record for a higher tier is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]] gives the distance and the affine normalization of
a pair. [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]] bounds survival to a fixed time without a
first meeting of three paths. The fair gap bound from the
proof of [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] controls the expected distance on those
prefixes. Its law for two labels in a ternary class supplies
the integer limit after two groups remain.
Only the integer test law uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the cited inputs. The library records a check of the
printed statement. In Schlickewei's formulation take rational
forms and the full number of forms at each finite prime.

## How to verify

Condition on a common binary prefix. Check that an existing
split retains its expected contribution and that three or
more groups have vanishing total weight. Take the limit for
integer inputs before letting the prefix length increase.

## Roadmap

The [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|singleton argument]] uses these weights to exclude linear
relations, and the [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|group construction]] makes the weights
consistent on all finite lists.
