---
name: theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates
desc: |
  In any interval of X consecutive integers, all but O(X^epsilon)
  visits on a distinct segment have many short falls before the
  visit and many short rises after it, within O(log X) steps.
tags: []
sources: []
id: L13911
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. A rise or fall
  is a block ending above triple or below a third of its start,
  respectively. For each epsilon>0 there exist positive integers
  D,Q and a real c>0 with the following properties. Let I be any
  interval of X>=2 consecutive positive integers, K=ceil(log_2 X),
  n=DK. Require cK disjoint blocks of the indicated kind of
  lengths 1 through Q. The set of images T^n y of y in I failing
  the rise requirement in the next n steps has size O_epsilon(X^epsilon).
  The set of y in I admitting any positive n-step history ending
  at y and failing the fall requirement has size O_epsilon(X^epsilon).
  On any segment of distinct sites all but O_epsilon(X^epsilon)
  visits to I meet the fall requirement in the preceding n steps
  and the rise requirement in the following n steps, counting
  incomplete windows as failures.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-16T09:22:55Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_proof|_proof]]: Count words near the critical slope. Otherwise the affine
map in the tested direction reduces the width of the interval.

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Fix
$\epsilon>0$. There are positive integers $D,Q$ and a real $c>0$
with the following properties. Let $I$ be any interval of $X\ge2$
consecutive positive integers, $K=\lceil\log_2 X\rceil$, $n=DK$.

A rise takes a value above triple its starting value. A fall takes
it below a third. In a window of $n$ steps require at least $cK$
blocks of the indicated kind, each of length $1$ through $Q$.
Their departure intervals must be disjoint. They may touch.

1. The images $T^n y$ of starts $y\in I$ failing the rise
   requirement in those $n$ steps number $O_\epsilon(X^\epsilon)$.
2. At most $O_\epsilon(X^\epsilon)$ sites $y\in I$ admit even
   one positive history of $n$ steps ending at $y$ that fails
   the fall requirement.

Both bounds allow repeats and arbitrary intermediate heights.
On a segment of distinct sites, all but $O_\epsilon(X^\epsilon)$
visits to $I$ have the required falls in the preceding $n$ steps
and the required rises in the following $n$ steps. Count incomplete
windows as failures. The same exception bound holds on the union
of all cycle sites, using the periodic continuations.

The word count adapts the cutting argument of
[[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_index|L13910]]
to both parities. That result counts low visits by short rises
with a height cutoff. Here only the width of $I$ sets the two
windows. A path visiting each such interval very sparsely can
still evade the conclusion about individual visits.

## Roadmap

The interval estimate allows exceptions on a distinct segment.
