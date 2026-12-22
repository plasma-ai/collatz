---
name: theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates
desc: |
  At three prescribed sites with both gaps comparable to the
  sampling scale, completed labels converge jointly to three
  independent draws in total variation. The same holds for
  finite vectors of marks, with each vector drawn as a whole.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14165
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  shortcut T(2x)=x, T(2x+1)=3x+2 on positive integers.
  A mark is bounded and real with f(Tx)=f(x) except at
  finitely many positive integers. Take G to be any fixed
  nonempty finite vector of marks or the completed label
  for any fixed finite set F of positive integers, possibly
  empty. The label records the first site in F visited by
  the orbit, including time zero. On a miss it records the
  component as a separate kind of label. Starts are in the
  same component if their orbits meet at possibly different
  times. For uniform integers in [1,X] the law of G tends in
  total variation to a probability mu as real X tends to
  infinity. Fix a compact interval I in (0,infinity) of
  positive length and real 0<a<B. For x uniform on the
  integers of XI the law of (G(x),G(x+h),G(x+k)) tends in
  total variation to mu tensor mu tensor mu as real X tends
  to infinity, uniformly in integers h,k with h>=aX,
  k-h>=aX and k<=BX. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14137, L14164]
created: 2026-12-22T05:56:20Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_proof|_proof]]: Bound an integral over scales by a real cube average.
Restart the three counts to treat large differences between
exponents, then round the remaining differences at first
entry into a band. Recover the law from centered products.

***

**The three observations become independent uniformly over
the prescribed shifts, even when the two gaps are equal.**

## Statement

Assume the finite-place rational Subspace Theorem. On positive
integers take $T(2x)=x$, $T(2x+1)=3x+2$. A mark is a bounded
real function $f$ with $f(Tx)=f(x)$ outside a finite set.

Two starts $x,y$ have the same component $C(x)=C(y)$ if
$T^i x=T^j y$ for some $i,j\ge0$. For a finite set $F$ of
positive integers, possibly empty, let $t_F(x)$ be the first
time $t\ge0$ with $T^t x\in F$, or infinity on a miss. The
completed label takes values in the disjoint union of $F$
and the set of components. It is
$$
 L_F(x)=
 \begin{cases}
   T^{t_F(x)}x,&t_F(x)<\infty,\\
   C(x),&t_F(x)=\infty .
 \end{cases}
$$

Fix any nonempty finite vector $G$ of marks or take $G=L_F$
for any fixed $F$. Its law at a uniform integer in $[1,X]$
tends in total variation to a probability $\mu$. Fix
$I=[u,v]$ with $0<u<v$ and constants $0<a<B$. For $x$
uniform on the integers in $[Xu,Xv]$, as real $X\to\infty$,
$$
 d_{\rm TV}\bigl(\mathcal L(G(x),G(x+h),G(x+k)),
                       \mu^{\otimes3}\bigr)\longrightarrow0
$$
uniformly in all integers $h,k$ with
$$
                 h\ge aX,\qquad k-h\ge aX,\qquad k\le BX .
$$
Total variation means the supremum of the absolute difference
of probabilities over all events. When $2a>B$ the shift
conditions are empty.

## What it says

The shifts can vary with $X$. For a vector, each independent
draw keeps the full joint law of its coordinates. With
$F=\varnothing$ the observation is the component alone.
For general $F$ the label distinguishes visits to different
sites of $F$ even within the same component.

## What it does not give

The two lower bounds on the gaps are essential to this
argument. It gives no product law for a bounded gap or for
four prescribed sites. It leaves the Collatz conjecture open.

## What was on file and what is new

L14121 treats triples of components under the additional
estimates (S) and (U). L14122 treats lists under (S) and (V).
Here normal averaging and the cube bound used for three sites
are proved for fixed marks. The conclusion includes first
visits to a finite set. The pair law alone leaves the product
of three centered indicators undetermined.

## Standing

Proved, tier 0. This is Theorem M(2), `theorem_m_three_translates`
in `paper/parts/front_matter/introduction.tex`.
`Collatz.Paper.Translates.ThreeTranslates` is the corresponding
proposition definition. The [proof](_proof.md) derives the
scale average, the estimate for three separated or partially
separated exponents and the resulting law from the argument in
`paper/parts/p02_two_starts/three_translates.tex` and its inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
supplies the real interval estimate in its proof at order three.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
supplies the pair law on $[X,2X)$, extended below to the
intervals needed when removing the centering. In both the pair
law and the three-row restart, `lem_occupied_cells` uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at $\infty,2,3$, with fixed dimension and
fixed independent forms at each place. The library checked
the statement against the journal pages and imports the
theorem without verifying its proof.

## How to verify

Check that the exponents are fixed during each scale integral.
For a close pair of exponents check how the third normal
displacement becomes independent of the pair jointly. At
first entry keep the unnormalized phase measure. Finally
check the moving base of the last pair and the tails of
the countable label law.

## Roadmap

The uniform product law for three observations is proved.
