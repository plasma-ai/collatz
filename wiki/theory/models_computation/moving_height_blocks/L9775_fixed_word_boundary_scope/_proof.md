---
name: theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope/_proof
desc: |
  A fixed native prefix shared at one height lies before the first boundary, without excluding variable-word later selectors.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope/_proof

***

For a fixed valuation word w of length m and total A, its exact
native sources form one odd residue class modulo 2^(A+1). This follows
successively from the conditions v2(3n+1)=a, or from its affine
endpoint being odd modulo 2. Two distinct height-h sources have
difference less than 2^h. Their nonzero difference is divisible by
2^(A+1), so A+1<h, or A<=h-2. All prefix valuation sums are
at most A. Nor can a prefix have reached 1: its positive affine
identity would require 2^A>=x, contrary to A<h. Thus the word
ends strictly inside the first block.

An incoming t-edge word meeting at original time m costs
t+T_j-m edges after appending the actual tail to boundary j.
It respects the unchanged initial reserve q precisely when
t<=m+q. Its original-source price is independent of the chosen
later boundary. A fixed such branch that pays later already pays
the first boundary once the shared prefix is within it.

These hypotheses say nothing about a guard using variable words or
the source height as a parameter. For example, at an actual boundary
z satisfying

\[
x<z<(3x+1)/2,\qquad z\equiv2\pmod3,
\]

the odd integer p=(2z-1)/3 has 0<p<x and S(p)=z with
valuation one. If the last original valuation is not one, it is a
non-spine immediate predecessor. The following exact examples all
have height 15 and initial reserve 2*v3(x)+4=6.

| x | B(x) | T_1 | A_1 | B^2(x) | T_2 | A_2 | Last valuation | p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 34719 | 281555 | 12 | 16 | 35675 | 24 | 38 | 5 | 23783 |
| 42735 | 115519 | 11 | 16 | 52043 | 21 | 33 | 3 | 34695 |
| 50919 | 137641 | 11 | 16 | 69761 | 23 | 36 | 3 | 46507 |
| 63231 | 256379 | 12 | 17 | 86627 | 23 | 36 | 3 | 57751 |
| 65055 | 791329 | 13 | 17 | 66845 | 24 | 38 | 3 | 44563 |

The shared evidence exhausts each integer inverse query at B(x)
through T_1+6, returning no source below x. It replays every
original point through the second boundary, with none below x,
and each displayed incoming edge. The exclusions are depth-bounded;
they are not exclusions at arbitrary depth. Capped queries would
not establish them and cause the evidence check to fail.

This guarded piece has actual later payments without changing x.
Uniform entry into such pieces remains open. No conclusion about a
finite or infinite union of height-dependent native cylinders follows
from the fixed-word lemma alone.
