---
name: theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks
desc: |
  A bound for independent inverse blocks with arbitrary weights
  controls the largest mass and every power sum of order above one.
  Each block has its own threshold, including equality.
tags: []
sources:
  - "A. Garcia-Labiad, The growth of 3x+1 trees (2026), Proposition 4.1 and sections 4.2–4.4."
  - "singletaps, Uniform growth of Collatz inverse trees (2026), Lemma 3 and Proposition 4."
id: L14301
statement: |
  Read inverse strings on E:z -> 2z and O:z -> (z-1)/3. In
  each nonempty finite set i all strings have e_i letters E and
  k_i<=K letters O. No concatenation has adjacent O letters.
  Put d=sum_i(e_i+k_i), k=sum_i k_i and Y=sum_{j=1}^k
  3^(j-1) 2^(-a_j), where a_j counts E letters before O number j.
  For arbitrary nonnegative weights w_i on each set let F(u)
  be the sum of the products of weights of concatenations with
  Y=u modulo 3^k, using the inverse of 2. In counting norms,
  for each fixed q>1 and K as d tends to infinity, uniformly,
  ||F||_q^q <= 2^o(d) prod_i max(||w_i||_q^q,
  3^(-(q-1)k_i)||w_i||_1^q) and ||F||_inf <= 2^o(d)
  prod_i max(||w_i||_inf,3^(-k_i)||w_i||_1).
status: proved
tier: 0
depends_on: []
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_proof|_proof]]: At a short initial cut, excess mass forces distinct translations.
A change of measure and a comparison on consecutive trits show
that these translations cannot preserve so much mass.

***

**The bound uses the larger of two quantities in each block.
One measures concentration in the choices and the other is the
cost of distributing them over the available trits.**

## Statement

Use the inverse letters $E:z\mapsto2z$ and $O:z\mapsto(z-1)/3$.
In a finite list of nonempty sets of distinct strings, all choices
in set $i$ have $e_i$ letters $E$ and $k_i\le K$ letters $O$.
No concatenation has consecutive $O$'s. Let $d=\sum(e_i+k_i)$ and
$k=\sum k_i$. If $a_j$ counts the $E$'s before the $j$th $O$,
the final value from $y$ is $2^{d-k}3^{-k}(y-Y)$ with
$$
 Y=\sum_{j=1}^k3^{j-1}2^{-a_j}.
$$
Give each set nonnegative weights $w_i$. Sum the product weights
at $[Y]_{3^k}=u$ to obtain $F(u)$. With counting norms,
$$
 \|F\|_q^q\le2^{o(d)}
       \prod_i\max\{\|w_i\|_q^q,3^{-(q-1)k_i}\|w_i\|_1^q\},
$$
$$
 \|F\|_\infty\le2^{o(d)}
       \prod_i\max\{\|w_i\|_\infty,3^{-k_i}\|w_i\|_1\}.
$$
The estimates are uniform for fixed $K$ and in the first case
fixed $1<q<\infty$. If a single branch applies throughout, the
product is also a lower bound by merging atoms or taking the mean.

## Standing

Proved, tier 0. The [proof](_proof.md) uses the change of law
of [Garcia-Labiad, Proposition 4.1](https://doi.org/10.5281/zenodo.24295035)
and derives it here. For bounded durations, a common odd count
and a common alphabet size strictly above the threshold, see
[singletaps, Proposition 4](https://doi.org/10.5281/zenodo.25312361).
Neither result is needed as a premise.

## How to verify

See `ph_weighted_blocks` and `prescribed_histories_maximum_atom`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check the two normalizations at the cut before changing the law.
The entropy given both pasts is used only in the tilted law.
The comparison measure uses its own past.

## Roadmap

For a shortcut block read bits in reverse order, replacing zero
by $E$ and one by $EO$. If an alphabet of $N_i$ words has
$k_i$ ones apiece, its maximum factor with unit weights is
$\max(1,N_i/3^{k_i})$. For a fixed finite menu this bounds the
count separately at each target. Fixing the locations and bits
of $o(m)$ wrong entries in a list of $m$ costs $2^{o(m)}$
choices. Their factors become one. When $N_i\ge3^{k_i}$ throughout,
the resulting upper bound matches the strict arrival construction
in `ph_menu_threshold` for its sublinear allowance. The product
estimate alone does not imply existence at a given target.
