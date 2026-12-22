---
name: theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof
desc: |
  Stop each group just before removal and bound the chance of
  further mergers. Independent normal increments average the
  joint label test on each block, even with one real argument
  common to all blocks.
tags: []
sources: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof

***

We derive the [polynomial sampling law](_index.md) from
`lem_sample_to_brownian` in
`paper/parts/p02_two_starts/polynomial_samples.tex` and
`tracks_normal_averages` in
`paper/parts/p02_two_starts/several_tracks.tex`. We give the
one-variable argument for `prop_label_polynomial_law` and
then take the image used in `thm_polynomial_samples`.

## 1. The label tests and the stages

Let $F$ be the finite union of the defect sets. For $x>0$ write
$L(x)$ for the first site of $F$ visited, counting time zero.
If the orbit misses $F$, use its component as a separate label.
Two starts are in the same component if their orbits meet,
possibly at different times. Give nonpositive inputs a symbol
$\partial$ of natural mass zero.

By `tracks_label` and `tracks_labels_and_marks` in
`paper/parts/p02_two_starts/several_tracks.tex`, every $f_i$
is a function $G_i$ of $L$, with $G_i(\partial)=0$.
Indeed a mark keeps its value up to the first visit, and
paths missing $F$ in one component agree at their meeting.
For any set $A$ of labels of positive integers,
$p_A=1_{\{L\in A\}}$ is a mark since omitting a start
outside $F$ preserves the label. The countable label law
tends in total variation to a probability $\nu$ by
`tracks_label_densities`, also directly by `landing_law` (d)
in `paper/parts/p01_one_random_start/landing_law_and_densities.tex`
since $L$ has defects only in $F$. Thus $d(p_A)=\nu(A)$
and $(G_i)_{i\in B}$ carries $\nu$ to $\mu_B$.

In `def_staged_partition` of
`paper/parts/p02_two_starts/polynomial_samples.tex` give the
single variable weight one. The positive weights are the
degrees of the terms present. If some integer boundaries are
missing, inserting them subdivides stages with unchanged
truncations and active indices. Independent continuation
from the current positions has the same coalescing law by
the Brownian Markov property. Proportional nonzero
truncations have equal top degree and stay proportional
under all further truncations through removal. In particular
distinct top degrees never interact.

## 2. The comparison on a positive interval

Fix $0<\eta<1$ and first restrict the integer sample to
$[\eta X,X)$. Write $Q_i(t)=a_i t^{D_i}+\cdots$ and
$a_i=2^{\alpha_i}3^{\beta_i}a_i^*$ with $a_i^*$ prime to six.
On $[\eta,1]$ the leading forms $a_i u^{D_i}$ and their
derivatives are bounded below by positive constants. The
polynomial values are positive for large $X$. The normalized
interval is a box of positive length with boundary of measure
zero. Use modulus one, no cuts and observation weight one.

Put $\gamma=1-(\log_2 3)/2$, $N=\log_2 X$,
$m_N=\sqrt N/(2\sqrt\gamma)$. For $0<\delta<1/4$ take
$\tau_D$ to be the rounded even step at scaled time
$D-\delta$, so $H_D=DN-\gamma\tau_D=\delta N+O(1)$.
The least positive gap of the original stage boundaries
is at least one. Thus `lem_sample_to_brownian` applies.
Let $Z_i$ be the uninterrupted motions of the card and
let $U$ be uniform on $[\eta,1)$ independently of them.
For fixed label sets $A_i$ the lemma compares
$\mathbb E_x\prod_i p_{A_i}(Q_i(x))$ with
$$
 \mathbb E\prod_i p_{A_i}\left(
   \left\lfloor
   2^{H_{D_i}}3^{\lfloor m_N Z_i(D_i-\delta)\rfloor}
                 a_i^* U^{D_i}\right\rfloor\right).
$$
The upper limit of the absolute error as $X\to\infty$
tends to zero as $\delta\downarrow0$. The observation
weight at $\lfloor XU\rfloor$ can differ from one only in
a boundary cell of probability $O_\eta(1/X)$.

In that comparison `prop_transfer_composed_maps` uses fixed
subdivisions and the sparse observations of
`prop_sparse_polynomial_words`. Frequency separation there
uses `eng_separation` (b),(d) in
`paper/parts/p07_machinery/separation_lemmas.tex`.
For each monomial separately, the nonzero terms on a fixed support
have $2$-adic valuations whose gaps tend to infinity. In the comparison
for a single polynomial use the runs of that polynomial.
The common denominator is a power of two with product of
absolute values one over $\infty,2,3$. For a fixed support
size $r\ge2$, `eng_subspace_theorem` applies to the coordinate
forms at these places, replacing one by their sum at infinity.
The forms remain independent. By `rem_subspace_theorem_form`,
for each fixed $\epsilon>0$ the nonzero $v\in\mathbb Z^r$
with product of the local absolute values of these forms at
most $\|v\|_\infty^{-\epsilon}$ lie in finitely many proper
rational subspaces. The separated orders exclude any recurring
fixed relation. Dimension one uses the elementary product bound.

The row limit `tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex` explains
the ratio test. On a stage divide each active truncation
by the largest power of two common to its coefficients.
In increasing degree order the resulting integral row has
an odd entry and positive last nonzero entry. In a ratio
$2^a3^c$ the exponent $a$ is the difference of the minimum
orders at two of the nonzero coefficients. Thus this relation
is equivalent to one reduced row being $3^c$ times the other.
For a fixed degree $D$ each group in the final unit of time
therefore has a common $a_i^*$.

## 3. Stopping before removal

Fix $0<h<1/4$ and take $\delta<h/2$. Stop each system of
degree $D$ at $D-h$. Within each final group keep the
classes already together and continue one representative
per class by independent Brownian increments, ignoring
subsequent meetings. Use independent continuations also
across groups and degrees.

The probability of missing any merger by time $D$ is
$O_k(h)$ before conditioning on the stopped systems.
Indeed the two-particle marginal within a group follows
coalescing motions by `tracks_coalescing_rows_supplements`.
At distance $y\ge0$ at time $D-1$ the probability of still
being apart after time $s>0$ is
$$
                 2\Phi(y/\sqrt{2s})-1
$$
for the standard normal distribution function $\Phi$.
The free difference has variance rate two, so this is
Brownian reflection, `lem_reflection_zeros` (ii) in
`paper/parts/p07_machinery/probability_and_analysis.tex`.
It is zero for a tie. With $v=y/\sqrt{2s}$ its derivative
in $s$ has magnitude $v\Phi'(v)/s$, bounded uniformly
for $s\ge1/2$. Subtract at $1-h$ and $1$ and sum over
pairs. This also bounds the error in replacing the stopped
partition by $\mathfrak P$ in a bounded probability test.

## 4. The final averages

Condition on the stopped systems. A stopped block $B$ has
one top degree $D$, stripped coefficient $a^*$ and position
$z_B$. Its label tests combine to $p_{A_B}$ with
$A_B=\bigcap_{i\in B}A_i$. At $D-\delta$ the integer
exponent is $\lfloor\sqrt N\,Y_B\rfloor$ where the $Y_B$
are conditionally independent normals of means
$z_B/(2\sqrt\gamma)$ and variance $(h-\delta)/(4\gamma)$.
For fixed $h$ replacing this variance by $h/(4\gamma)$
costs $o_{\delta\downarrow0}(1)$ in total variation,
uniformly in the means by translation of the normal densities.

At fixed $U$ take the independent averages first. For one
block put $v=a^*U^D$. Its factor after the replacement is
$$
 R_B(v)=\mathbb E_{Y_B}p_{A_B}\left(
           \left\lfloor2^{H_D}3^{\lfloor\sqrt N\,Y_B\rfloor}
                          v\right\rfloor\right).
$$
The variance is now fixed and positive, $H_D/N\to\delta$
at fixed $\delta$, and $p_{A_B}$ is a bounded mark.
By `tracks_normal_averages` the $L^2$ error of $R_B$
from $\nu(A_B)$ on $[a^*\eta^D,a^*]$ tends to zero in
upper limit as $X\to\infty$ and then $\delta\downarrow0$,
uniformly on compact sets of means. Since $a^*Du^{D-1}$
is bounded away from zero for $\eta\le u\le1$, the variable
$a^*U^D$ has bounded density. The error therefore vanishes
also in $L^2$ for the law of $U$.
There are finitely many possible blocks. The stopped
positions have uniformly small tails outside large compact
sets by the normal marginals of the individual particles.

The factors are bounded by one. Telescoping the product
and applying Cauchy–Schwarz bounds the integrated error
by the sum of the individual $L^2$ errors, even though
every factor uses the same $U$. Average over the stopped
systems and let $h\downarrow0$ last. Removing the initial
restriction costs at most $\eta+o(1)$ on $[1,X]$, so
letting $\eta\downarrow0$ gives
$$
 \Pr\{L(Q_i(x))\in A_i\ \text{for every }i\}
 \longrightarrow
 \mathbb E\prod_{B\in\mathfrak P}
              \nu\left(\bigcap_{i\in B}A_i\right).
$$

## 5. The joint law and the examples

The right side is the probability of the rectangle when
each block receives one label of law $\nu$, independently
given the partition. Nonpositive arguments occur at only
finitely many positive integers for each polynomial. Take
a finite set of labels of mass at least $1-\epsilon$.
By the marginal limits both laws put at most
$k\epsilon+o(1)$ outside its $k$-fold product. Sum the
singleton errors inside and let $\epsilon$ decrease.
This gives total variation. Applying the functions $G_i$
contracts that distance and gives one tuple of law $\mu_B$
per block, with the required conditional independence.

A relation at $m=1$ joins the two particles at zero, and
subsequent truncation preserves their group. Without any
relation at an active stage the particles can never join.
For $2x,3x$ the ratio is $2/3$, so testing the same mark
twice gives a limiting law supported on equal values.
Total variation makes the disagreement set have natural
density zero. For $x,5x$ the ratio $1/5$ is outside
$2^{\mathbb Z}3^{\mathbb Z}$, so the limit is the product
of two copies of the natural law.
