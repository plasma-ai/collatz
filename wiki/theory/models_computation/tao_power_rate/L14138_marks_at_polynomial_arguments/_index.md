---
name: theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments
desc: |
  The limiting joint law of marks at finitely many polynomial
  arguments is a mixture over a partition formed by coalescing
  Brownian motions. Proportional truncations determine which
  particles can meet. A block takes its joint law at one start.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14138
statement: |
  Assume the finite-place rational Subspace Theorem. For shortcut
  T(2n)=n, T(2n+1)=3n+2 on positive integers, a mark is a bounded
  real function f with f(Tx)=f(x) except at finitely many positive
  integers, extended by zero at nonpositive integers. Fix k>=1,
  marks f_1,...,f_k and nonconstant Q_1,...,Q_k in Z[x] with
  positive leading coefficients. Put D_i=deg Q_i and let Q_i^[m]
  retain all terms of degree at least m. Let mu be the limiting
  joint law in total variation of (f_i(x)) at one uniform integer
  x in [1,X]. It exists. Write mu_B for its marginal on B.
  Start k particles at zero. In each stage m=1,...,max D_i group
  the active indices D_i>=m by Q_i^[m]=2^a 3^c Q_j^[m] for some
  integers a,c. In each group run standard Brownian motions from
  their current positions for one time unit, independently until
  meeting and together thereafter, joining ties immediately.
  Use fresh independent randomness across groups and stages.
  At the end of stage m remove indices of degree m, recording each
  joined class within its group as a block of a partition P.
  For x uniform among the integers in [1,X], as real X tends to
  infinity the law of (f_i(Q_i(x))) converges in total variation
  to the mixture drawing a tuple of law mu_B for each B in P,
  independently between blocks given P. The law of P depends only
  on the degrees and these relations at 1<=m<=min(D_i,D_j).
  A relation at m=1 joins i,j almost surely. Absence of a relation
  throughout that range separates them almost surely. For every
  mark f, f(2x)=f(3x) outside a set of natural density zero, and
  (f(x),f(5x)) tends in total variation to two independent draws
  from the natural law of f. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-20T04:58:39Z
---

# theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof|_proof]]: Stop each group just before removal and bound the chance of
further mergers. Independent normal increments average the
joint label test on each block, even with one real argument
common to all blocks.

***

**A random partition specifies which polynomial arguments
share a draw from the natural law of the marks.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the
shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
A mark is a bounded real function $f$ with $f(Tx)=f(x)$
outside a finite set of positive integers. Put $f(x)=0$
for integers $x\le0$.

Fix $k\ge1$, marks $f_1,\ldots,f_k$ and nonconstant
$Q_1,\ldots,Q_k\in\mathbb Z[x]$ with positive leading
coefficients. Write $D_i=\deg Q_i$ and let $Q_i^{[m]}$
be the sum of its terms of degree at least $m$. At a
uniform integer $x$ in $[1,X]$ the vector $(f_i(x))_{i=1}^k$
has a limiting law $\mu$ in total variation. Denote its
marginal on the coordinates in $B$ by $\mu_B$.

Start particles $1,\ldots,k$ at zero. At each stage
$m=1,\ldots,\max_i D_i$ group the active indices $D_i\ge m$
by the equivalence
$$
 i\sim_m j\quad\Longleftrightarrow\quad
 Q_i^{[m]}=2^a3^c Q_j^{[m]}
              \quad\text{for some }a,c\in\mathbb Z.
$$
Within each group run standard Brownian motions on the line
from their current positions for one time unit. They move
independently until meeting and together thereafter. Tied
starts in one group join immediately. Use fresh independent
randomness for each group and stage. At the end of stage $m$
remove the particles of degree $m$. Record each class joined
within a group at removal as a block of $\mathfrak P$.

Given $\mathfrak P$, draw a tuple with law $\mu_B$ for each
block $B$, independently across blocks. Call the resulting
unconditional law $\mu^*$. For $x$ uniform on the integers in
$[1,X]$, as real $X\to\infty$,
$$
 d_{\rm TV}\left(
    \mathcal L\bigl((f_i(Q_i(x)))_{i=1}^k\bigr),\mu^*
             \right)\longrightarrow0,\qquad
 \mu^*(s)=\mathbb E\prod_{B\in\mathfrak P}\mu_B(s_B).
$$
Here $s_B$ is the subtuple on $B$, and total variation takes
the supremum over events even for countably many values.

Only the degrees and the relations at
$1\le m\le\min(D_i,D_j)$ determine the partition law. A
relation at $m=1$ puts $i,j$ together almost surely. If
there is no relation in that range, they lie in different
blocks almost surely. For every mark $f$,
$f(2x)=f(3x)$ off a set of natural density zero, while
$(f(x),f(5x))$ converges in total variation to two
independent draws from the natural law of $f$.

## What it says

Constant terms have no effect. For instance $x^2$ and
$x^2+x$ start in different groups. In the second stage
their common quadratic term lets their particles meet.
Within a block the marks retain all their dependence at
a single uniform start.

## What it does not give

The list and its coefficients are fixed. Different blocks
can receive equal mark values. The partition describes
the limiting law and makes no assertion of an orbit meeting
for each sampled integer.

## What was on file and what is new

L13861 gives means along one polynomial of degree at least
two. L13862 compares pairs with the same leading term and
tests invariant marks. The partition here gives a joint
limit for a finite list of marks with finite defect sets.

## Standing

Proved, tier 0. The statement is Theorem D(3) in
`paper/parts/front_matter/introduction.tex`,
`theorem_d_mark_at_related_starts`. The [proof](_proof.md)
derives the block law from the paper's Brownian comparison
and normal averages, including the dependence through the
common real argument.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
separates the frequencies of sparse polynomial observations
over $\mathbb Q$ at $\infty,2,3$, with fixed forms and
dimension on each support. The library checked the statement
against the print and imports the theorem without verifying
its proof.

## How to verify

Check the grouping after powers of two are removed. Keep the
same real point in all the terminal tests. Bound late meetings
before conditioning, then check the variance in each normal
average and the order of the limits. Finally sum over a finite
set of labels and control all marginal tails.

## Roadmap

The joint law and the two specializations are proved.
Independent verification remains open.
