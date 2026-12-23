---
name: theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence
desc: |
  Check the integer recurrence and zero deletion on paired
  shortcut paths, reconstruct the exceptional differences
  and test splitting the errors with a count lead.
tags: []
sources: []
created: 2026-12-22T23:05:28Z
updated: 2026-12-22T23:12:10Z
---

# theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence

[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_index|..]]

[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use integer arithmetic and the shortcut on numerators over an odd
denominator. No input files are needed.

For the [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_proof|recurrence and deletion argument]],
use all pairs of numerators $1\le X<Y\le64$ over each of the
denominators 1 and 15. Follow both paths for 24 steps even if they
meet. Check integrality after reducing the difference, the support
and size of the errors, and the partial sums after deleting zero
cuts. Quick mode limits the numerators to 16.

For the exceptional differences take all 6,860 ordered pairs of
seven-bit words with unequal counts, each at most four. Invert
from $(3^A,3^B)$ after padding both words by one even step.
Check the regenerated words, terminal values, reduced numerator
and last-date bound. Check the zero cuts from just after the
last odd date through the padded endpoint. Test deletion both
there and after one more step, which leaves the zero run.
Quick mode uses the 156 pairs at four bits with counts at most
three.

For the shifted comparison take $1\le X,Y\le32$, $3\nmid Y$,
and leads 1, 2 and 3 on $Y$. Among these, 2,041 triples have
different state-count pairs after 12 steps. Check all partial
sums including the intermediate ones when an error splits.
Quick mode uses $X,Y\le8$, giving 139 triples. Both modes
check the nonunit example at lead two for every even length
from 2 to 64.

This tests the algebra. It does not verify the interval theorem,
the asymptotic lower bounds or the density of exceptional scale
indices.
