---
name: research/models_computation/moving_scale_hubs/predecessor_density
title: "Predecessor density, size flux and complete finite forests"
desc: "An exact density-statistic construction and modest same-forest comparison distinguish natural density, depth order, diagonal counts and summable mass."
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T11:15:00Z
---

# Predecessor density, size flux and complete finite forests

***

The target is boundedness of every ordinary positive integer orbit. Let
\(B(a)\) be its actual whole-future predecessor set and write

\[
D_N(a)=\frac{\#(B(a)\cap[1,N])}{N},\qquad
D_-(a)=\liminf_{N\to\infty}D_N(a),\qquad E(a)=aD_a(a).
\]

The finite statistic does not truncate hitting time. Natural density
\(D(a)=\lim_ND_N(a)\), when it exists, is a different assertion from
lower density. The complete escape count
\(N(R,H)=\#\{n<R:M(n)\ge H\}\) uses another event.

## The conditional density sketch

Predecessor inclusion gives \(D_-(a)\le D_-(Ta)\), and therefore
\(\Phi(a)=aD_-(a)\) satisfies
\(\Phi(Ta)\ge(Ta/a)\Phi(a)\). A hypothetical unbounded plus orbit
contains a post-odd point \(b\equiv2\pmod3\). If
\(D_-(b)>0\), every sufficiently large dyadic window contains an orbit
point with lower density at least this fixed positive value. Thus a cofinal
window ceiling tending to zero would exclude that orbit.

**[GAP: positivity input.]** The
[[../library/mazur_2026_positive_lower_density_predecessors/_index|reported positive lower predecessor-density theorem]]
is an unrefereed manuscript, version 1.0, whose proof is not verified by the
library interface and is not re-derived here. Its positivity is only a
conditional premise in this sketch. Its ordinary-map predecessor set agrees
with the shortcut set at \(b\equiv2\pmod3\), since the omitted
ordinary intermediates are \(1\pmod3\). No positivity claim for the
minus or quinary map is imported.

**[GAP: upper supplier.]** No cofinal window bound on \(D_-\), moment
bound on \(aD_-\), or depth-to-size transfer is proved. The boxed
ordinary-integer floor and its
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|complete-climber consumer]]
remain available separately. The
[[theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_index|fixed-block spatial consumer]]
also needs no density premise.

## Exact size and depth statements

The [[theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux/_index|size-flux identity]]
has root term \(\mathbf1_{Ta\le X}/a\) for a nonperiodic target,
and zero for a periodic target. Merely requiring \(X\ge a\) is
insufficient: at \(a=X=3\), the plus-map boundary is \(-1/6\),
while adding \(1/a\) to the size sum would give \(1/6\).
Under existence of natural density, parity balance follows from the exact
doubling relation and gives the boundary limit
\((D(a)/2)\log(4/3)\).

For nonperiodic \(a\), define
\(W_k(a)=a\sum_{T^k n=a}1/n\). Its exact telescoping formula is

\[
\frac{W_K(a)}a=\frac1a+
\sum_{k<K}\sum_{T^k y=a}\frac{c_1(y)-1}{y}.
\]

This orders the same summands by depth, whereas the density formula orders
them by size. If the natural density is positive, the size series is only
conditionally convergent. Equality of the two limits does not follow by
rearrangement. On cycles, depth layers even repeat starts and are not an
ordering of the predecessor set. No critical martingale or Pareto tail law
for a fixed integer tree is inferred from these identities.

## Complete finite comparison

The [[research/models_computation/moving_scale_hubs/evidence/_index|reproducer]]
builds one complete forward functional graph for each ternary sign from
starts \(1\le n\le2^{18}\). Both have zero unresolved paths. The
graphs contain 416544 and 416670 distinct vertices, respectively. Cycles are
collapsed only for ancestor queries; an Euler subtree index and a source-size
sweep compute all predecessor counts and \(E(a)\) without counting a
source twice. Direct walks from 256 starts check the forest answers.

The following window maxima use exactly \(X\le a<2X\),
\(3\nmid a\), and \(N=2^{18}\). Decimal entries are displays of
exact rational finite counts.

| Map | X | max a D_N(a) | max E(a) |
| --- | ---: | ---: | ---: |
| plus | 512 | 355.970581 | 331 |
| plus | 1024 | 665.269371 | 662 |
| plus | 2048 | 1330.524841 | 1346 |
| plus | 4096 | 1808.020203 | 1830 |
| minus | 512 | 72.045952 | 58 |
| minus | 1024 | 142.253433 | 116 |
| minus | 2048 | 284.492615 | 271 |
| minus | 4096 | 347.195095 | 339 |

The helper also computes \(N=2^{16}\), windows from \(2^6\),
exact squared moments and tail counts, and diagnostic moments of orders
1.2 and 1.5. For the plus map at \(X=4096\), the maximum at the two
source cutoffs is 1797.419800 and 1808.020203. This finite stability is not a
certified approximation to a natural density. The top exponents
\(\log(\max aD_N)/\log X\) in these modest plus windows are about
0.90 to 0.95; they do not justify extrapolating a different exponent at much
larger windows. The density statistic does not show a smaller hub scale than
\(E\) here. This comparison supplies no reason to separate the upper
estimate from the existing complete-future problem.

There is no pointwise ordering between the two finite statistics. At
\(N=2^{18}\), the plus map has
\(4D_N(4)=131071/32768> E(4)=2\), while
\(25D_N(25)=54025/65536<E(25)=1\).

The same forest exhibits the overlap discarded by summing predecessor
marginals. At \(R=1024,H=4096\), the plus escape count is 410, the sum
of predecessor counts across the first-crossing strip is 532, and the largest
individual count is 378. The minus values are 97, 285 and 32. The disjoint
first-entry fibres recover 410 and 97 exactly. Neither summing roots nor
treating their marginal densities as independent replaces that partition.

At the plus target 31, the scaled size boundary at \(X=65536\) is about
0.421670, whereas \(W_{32}(31)\) is about 0.469180. These are different
finite cutoffs of different orderings, not a counterexample to a limiting
identity. Cyclic targets in the same check explicitly repeat sources across
depth levels. The quinary depth check is likewise a finite inverse-tree
calculation and asserts no density or divergent orbit.

## A summable comparison with a genuine truncation error

The [[theory/models_computation/moving_scale_hubs/L5285_summable_predecessor_mass/_index|summable predecessor mass]]
\(P(a)=\sum_{n\in B(a)}1/(n(n+1))\) is positive without a density
theorem and has uniform tail error \(1/(N+1)\) after completely resolving
the first \(N\) sources. It also tends to zero on every proper backward
ray. Its cofinal window ceiling is exactly equivalent to boundedness, so it
does not supply a weaker upper obligation or solve the Green estimate.

The finite construction is nevertheless distinct: its reported error is
certified, while the two finite density samples supply no error estimate for
\(D_-\). With \(N=2^{18}\), the plus-map maximum of \(P\) on
\([4096,8192)\) lies between 0.0092726566 and 0.0092764713; the
unrounded rational enclosure is retained by the reproducer. For the quinary
map, 184 of 256 tested starts remain unresolved at the explicit step/bit
guards. Their weight, approximately 0.0731642, is added to the omitted
tail \(1/257\). No growth trace is classified as divergent.

The construction gives new exact interfaces, not the missing all-scale
arithmetic estimate. The active attempt remains
[[research/models_computation/moving_scale_hubs/signed_cancellation|signed forward cancellation]],
where actual merger information can reduce a complete upper bound before
any remaining future bit is decided.
