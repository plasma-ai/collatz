---
name: theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_proof
desc: |
  Clear all denominators after a random prefix with an exponential
  tail. Pass from the split weights on integer maps to the
  weights on the group. Consistency and right invariance follow
  by considering the distance left on a common prefix.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_proof

***

For [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
we start with fair binary digits. For the integer maps use
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] and [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]. The statements on their distances
and the support of their splits require no Subspace Theorem.

## Remaining maps

Every map in $G$ permutes the residues modulo each $2^m$.
After a prefix $r$ of $m$ low bits, the remaining map on
the tail $v$ is
$\beta_i(v)=T^m\alpha_i(r)+3^{H_i(m)}v$ as in L14561.
For any remaining map let $q$ be the least nonnegative integer
with $3^q\beta_i$ integral in both coefficients. The next bit
$b$ gives the new map

$$
   \frac{\beta_i(b+2v)}2 \quad\text{or}\quad
   \frac{3\beta_i(b+2v)+1}2 .
$$

On the even branch multiplication by $3^q$ gives integral coefficients. On the
odd branch with $q>0$, multiplication by $3^{q-1}$ does so.
In each case the parity of the numerator follows from the
choice of branch. At $q=0$ both branches preserve integrality.

Let $S$ be the first time all maps have integral coefficients.
Each needs at most a fixed number of odd departures. The next
parity for each map separately is fair given the prefix since
the coefficient of the unread input is a power of three.
The binomial tail and a union bound give
$\Pr(S>m)\ll(1+m)^C 2^{-m}$ for fixed $C$.

At $S=l$ the remaining maps have exponents $O(1+l)$ and
intercepts $2^{O(1+l)}$ in absolute value. Their pair distances
are $O(1+l)$ by the bound in Section 1 of the proof of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]. For every later date the mean absolute count
difference conditional on this prefix is bounded by that
distance, by monotonicity. Earlier differences are pointwise
$O(1+l)$. Dominated convergence over stopped prefixes gives
each limit as the mean of the distances of the remaining maps.
The same argument after any specified prefix gives the
conditional distance formula of L14561 on the group.

The triangle inequality follows by passage to the limit.
The difference of adjusted counts is a martingale by individual
fairness. Its absolute mean is therefore nondecreasing and
at least the absolute difference of exponents. For two
distinct maps of equal exponent let $j=\nu_2(I_i-I_j)$.
Before date $j$ the parities agree and at date $j$ they
differ, so the absolute count gap at date $j+1$ is one.
This proves positivity.

## Splits and strictness

Average the weights for the stopped families, joining duplicate
indices into a single class. A family of one class gives zero
weights. Their distance formula gives the required formula.
Every split with positive weight is attainable. For the converse
take a prefix with the required split. If $S$ has already
occurred, use attainability for the remaining integer maps.
Otherwise the two classes have positive distance, equal to the
mean distance after stopping. They therefore remain distinct
on some continuation to $S$.

Use the preimage construction in L14562 choosing $D>0$ so
large that $D>a_i+q_i$ where $3^{q_i}I_i$ is integral, and
avoiding the finitely many ties there. The same $h_i$ are
distinct affine functions of $(2/3)^D$. For the chosen
$x=-\min_i h_i$ the denominator is $3^D$. Each $\alpha_i(x)$
has denominator $3^{D-a_i}$ since the intercept has strictly
smaller denominator. Hence precisely one image reaches zero
and the remaining adjusted counts are at least $m/2-O(1)$.
For large $m$ the images are integers and all adjusted counts are at
least $D$. Writing $r$ for the residue of $x$ as above and
$K=3^D(r-x)/2^m\in\mathbb Z$, we get

$$
 T^m\alpha_i(r)=T^m\alpha_i(x)+3^{H_i(m)-D}K\in\mathbb Z .
$$

Apply the integer comparison of cut weights from L14562 to
these remaining maps. The special index is alone on one side
of an attainable split. Restricting to the nonzero coefficients
of any nonzero real vector of sum zero gives strict negative
type as there.

## Consistency under restriction

For a split $A,A^c$ separating $i,j$, we have

$$
 w_A=\lim_{m\to\infty}\mathbb E_{\rm fair}
    [\,{\bf1}_{\{\Pi_m=\{A,A^c\}\}}d_{ij}^{(m)}\,],
$$

where $\Pi_m$ is the partition by identical remaining maps and
$d_{ij}^{(m)}$ their distance. On $S\le m$ use the formula
of L14561 conditional on each stopped prefix. The conditional
expectation is bounded by the distance at that prefix. On
$S>m$ bound the contribution by the expectation of the stopped
distance restricted to $S>m$, which tends to zero. These bounds
give the limit by dominated convergence.

For any pair, summing over separating splits recovers its
distance. Thus prefixes with at least three classes contribute
a vanishing expected distance for the pair. Fix a split on a
sublist and a pair it separates. The event on the sublist agrees
with the union of the full splits restricting to it, except
possibly when there are at least three full classes. Taking
expected distances and passing to the limit proves consistency.
Right composition permutes prefixes of each length and adds the
same exponent to every count. Hence it preserves the distances,
partitions and split weights.

Enumerate $G$ starting with the identity. Orient a partition by
placing the identity on the first side and decompose according
to the first index $j$ on the other side. On this piece every
cylinder fixing the initial list through at least $j$ specifies
a nontrivial finite split. Consistency gives a finitely additive
measure on the cylinder algebra, finite since the total is at
most the distance between the identity and the $j$th map.
Compactness of the product of binary spaces gives countable
additivity on this algebra, so the measure extends uniquely.
Sum over $j$. Each nontrivial split of a finite sublist forces
$j$ to be at most the largest index of the sublist, so the
masses agree by finite consistency. Uniqueness and right
invariance follow.

## Integer sampling

Now assume the finite-place rational Subspace Theorem for the
label law in L14401. Positive inputs in $\mathbb Z[1/3]$
reach integers because each odd departure removes a factor
three while the denominator exceeds one, and a nonzero
numerator allows only finitely many successive halvings.
Extend the mark as stated.

Let $h=\lfloor(\log_2 X)^{1/4}\rfloor$. For the integer sample
the event $S>h$ has probability at most twice its fair probability,
hence $o(1/\sqrt{\log X})$. Outside $O(2^h)$ initial arguments
there can be no defect before date $h$. For a stopped prefix
of length $l\le h$, compare the remaining maps in any pair.
For distinct maps the smaller-exponent site runs through one
class modulo $3^{O(1+l)}$ to a height of binary logarithm
$\log_2 X+O(1+h)$. The exponent difference and the logarithm
of two plus the absolute value of the comparison intercept
are $O(1+l)$. Changes of $2^{O(1+h)}$ terms at the ends are
negligible among $\gg X2^{-h}$ terms. By L14401 the chance
of unequal labels is $O((1+l)/\sqrt{\log X})$, uniformly over
these prefixes, using the bound for the distance at $S$.
Duplicate maps give identical labels.

Bound $|g|$ for any test with $|g|\le1$ vanishing on constant
vectors by the sum of the
pairwise indicators of unequal labels. The preceding estimates
give a summable majorant after scaling, since a prefix has at
most twice its fair probability and $\mathbb E_{\rm fair}S$
is finite. On each fixed stopped prefix apply L14561 with
$\log_2(X/2^l)\sim\log_2 X$. Dominated convergence gives its
test formula with the averaged weights, uniformly in the test.
In particular three or more values have probability
$o(1/\sqrt{\log X})$. The proof of L14562 now applies to
balanced polynomial combinations, mean squares and independence.
The zero variance relation is already an integer one. For an
unbounded real invariant the arctangent argument of L14562
again gives independence and the support formula.
