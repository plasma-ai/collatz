---
name: research/basin_section_rigidity/kernel_geometry
desc: Under the Subspace Theorem the affine sections of any invariant have the same metric of disagreement up to scale. The scale vanishes for the indicator of reaching one exactly when every start reaches one. Fair digits determine the metric. Its values for shifts are unbounded.
tags: []
sources: []
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T10:15:17Z
---

# research/basin_section_rigidity/kernel_geometry

***

[[research/basin_section_rigidity/section_span|The section-span argument]] reduces every joint
section word of an invariant to a label $(3^j,s)$.
Under the finite-place rational Subspace Theorem the pair law
below separates distinct labels of every nonconstant invariant. The metric of disagreement
has a scale that depends on the invariant. For the indicator of
reaching one, this scale vanishes exactly when every start
reaches one.

## The metric

$T$ is the shortcut map, $T(2x)=x$ and $T(2x+1)=3x+2$. Let $M$ be
the monoid of maps $\alpha(x)=3^ax+I$ with integers $a\ge0$ and
$I$. The slope and offset $(3^j,s)$ give the degree and
intercept $(j,s)$ in $M$. Give two distinct maps the same
fair binary digits $u$ as input. Say that the paths
*coalesce* at the first date where the two paths are at the same
site with the same odd count, after adding each map's degree to
its count. The chance of no coalescence within $m$ steps is
asymptotic to $2d(\alpha,\beta)/\sqrt{\pi m}$.

[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (tier 0) proves that $d$ is a metric on $M$, that right composition preserves it, that for distinct maps $d\ge\max(1,|\deg\alpha-\deg\beta|)$, and that its values satisfy linear relations under one fair step]].
The triangle inequality holds because agreement of two pairs at a
date forces agreement of the third. For the same reason the maps
that have coalesced at a date form a partition. For a pair of
maps, the partition distance is one if the maps are in different
classes and zero otherwise. The fair mean of this distance,
multiplied by $\sqrt{\pi m}/2$, tends to $d$. Thus on every
finite set of maps $d$ is a
nonnegative combination of cuts: it embeds in an $L^1$ space, and
$\sqrt d$ is a Hilbert distance. The metric uses fair digits
only. Changing the sign in $3x\pm1$ gives an isometric space
after negating all intercepts. No information about which
orbits reach 1 enters the definition.

## The kernel of an invariant

Let $f$ be constant along orbits. Each level set of $f$ has a
density; let $s(f)$ be the sum of the squares of the densities
and $\kappa(f)=2\sqrt{\gamma/\pi}\,(1-s(f))$ with
$\gamma=1-\tfrac12\log_23$.

[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (tier 0, under the finite-place rational Subspace Theorem) proves that two sections $f\circ\alpha$ and $f\circ\beta$ differ at $(\kappa(f)\,d(\alpha,\beta)+o(1))X/\sqrt{\log_2X}$ arguments through $X$, and that $\kappa(f)>0$ unless $f$ is constant]].
So the kernel of every nonconstant invariant is the same metric
space, the set of labels inside $(M,d)$, scaled by $\kappa(f)$.
Three consequences bear on the route.

* For a nonconstant invariant, distinct reduced labels give
  distinct functions. The normalization therefore detects
  every identity between two section words.
* A nonconstant invariant with finitely many rational values
  has infinitely many distinct sections. Their rational span
  has infinite dimension. This also follows from the theorem
  on Mahler functions in two bases by the
  [[research/basin_section_rigidity/_index|section-span argument]].
* Fix any two distinct reduced labels. Equality of the
  corresponding sections of the indicator of reaching 1
  is equivalent to the conjecture. The same holds for equality
  outside $o(X/\sqrt{\log X})$ arguments through $X$.

## Pairs already on file

Each of these concerns one pair of maps. L14559 puts them on one
scale.

| Pair of maps | Where it appears | What is held there |
| --- | --- | --- |
| $(1,1)$, $(1,2)$ | [[theory/models_computation/L5050_eventual_unit_section_rigidity/_index\|L5050]] | eventual equality forces a constant, with no hypothesis |
| $(0,0)$, $(1,2)$ | [[research/basin_section_rigidity/harmonic_criterion\|harmonic criterion]] | the harmonic sum of losses is finite only at the target |
| $(0,0)$, $(0,1)$ | [[research/basin_section_rigidity/quotient_failure\|density-zero quotient]] | adjacent values differ on a set of density zero |
| $(0,0)$, $(0,k)$, $k\ge1$ | [[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_index\|L13875]] | the constant $b(k)=L(0,k)$ exists and is at least 1 |
| $(0,0)$, $(a,I)$ | [[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index\|L14311]] | the count of pairs that never coalesce and the law of their components |
| $(0,0)$, $(a,I)$ | [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index\|L14401]] | the same count on a ternary class, and the mean squared difference of a bounded mark |

L14559 (e) gives the rate for the second row: if the target fails,
the harmonic sum through $X$ grows like a constant times
$\sqrt{\log_2X}$, and the constant is
$4\ln2\,L(1,2)\sqrt{\gamma/\pi}\,\rho(1-\rho)$ for the density
$\rho$ of the starts that reach 1. For the one-sided binary
count before partial summation, the paper credits
u/lean_assurance_lab, *The asymptotic frequency of permanent
disagreements between affine Collatz starts*, rStation 355 v1,
main display and C1358.

## The average over shifts

Choose independent uniform residues $U,K$ modulo $2^m$, represented
by $0,\ldots,2^m-1$. The residues $U,U+K$ are independent and
uniform. So are their length-$m$ parity words. Their odd counts
are independent binomial variables with parameters $m,1/2$.
Their difference thus has the law of $B-m$ with
$B\sim\operatorname{Bin}(2m,1/2)$. Apply L14558 (d) at date $m$
and average over $K$ to obtain
$$
 \max_{1\le k<2^m}L(0,k)
 \ge 2^{-m}\sum_{k=0}^{2^m-1} L(0,k)
 \ge \mathbb E|B-m|
 =\frac{m}{4^m}\binom{2m}m\sim\sqrt{m/\pi}.
$$
For the exact mean, sum
$(j-m)\binom{2m}j=m(\binom{2m-1}{j-1}-\binom{2m-1}j)$
over $j>m$ and double. Together with the upper bound of L14135
this gives order $\sqrt{\ln N}$ for the maximum and the mean
over $1\le k\le N$, by comparison with powers of two.

## Observations

The following observations use the finite experiments in the
evidence programs for L14558 and L14559. The simulated values
are not used in either proof.

**Sizes.** The first map is the identity. From 4000 seeded runs
of the pair walk up to date $m=2^{15}$ the program estimates
two quantities that tend to $L(a,I)$. For the mean absolute
gap it adds the average number of departures from a tie to $a$.
This has the same expectation as the terminal absolute gap.
The standard error refers to this estimator at a fixed date.
The last column estimates the failure probability scaled by
$\sqrt{\pi m}/2$.

| Second map $(a,I)$ | Mean gap (standard error) | Scaled failure probability |
| --- | ---: | ---: |
| $(0,1)$ | 8.74 (0.16) | 9.47 |
| $(0,2)$ | 10.37 (0.17) | 11.79 |
| $(0,3)$ | 12.06 (0.17) | 13.40 |
| $(0,27)$ | 13.96 (0.18) | 13.68 |
| $(1,2)$ | 6.58 (0.15) | 6.58 |
| $(1,-1)$ | 11.44 (0.18) | 12.23 |
| $(3,0)$ | 15.57 (0.18) | 16.52 |

For $(0,1)$ the exact mean absolute gap at date 16 is
$3473/2048$. The quick run estimates it at $6.96$ at date
$2^{11}$, compared with $8.74$ here. These finite estimates
give no rate of convergence.

**The control.** For $3x-1$, label each argument by the cycle
through 1, 5 or 17 that it reaches. Use a fourth label if it
reaches none of the three. Counting the three labels in the
program's table up to $N=2^{21}$ gives 687978, 679062 and
730112, which sum to $N$. The program prints the proportions
rounded to four decimal places. For each of
eleven pairs $n,3^a n+I$ set $H=\lfloor(N-I)/3^a\rfloor$.
The sample consists of integers $\lfloor H/2\rfloor<n\le H$,
so both arguments lie in the table. The fair date stays
$\operatorname{round}(\log_2N/\gamma)=101$ for all rows.
Negating the input conjugates the minus map to the plus map
and sends the intercept to $-I$. This preserves the fair law.

Compare the observed fraction of unequal labels with the
estimated probability of fair failure. Divide each column
by its value for $n,n+1$. The ratios agree within one per
cent on every row, for example $1.372$ against $1.375$ for
$n,n+3$, $1.568$ against $1.568$ for $n,n+27$, and $1.268$
against $1.264$ for $n,3n$. Dividing the two columns row by
row before normalization gives quotients from about $0.763$
to $0.772$. From the exact counts we obtain

$$
 1-\frac{687978^2+679062^2+730112^2}{(2^{21})^2}
            \simeq 0.66632857.
$$

This calculation gives no limiting value. The product law
in L14559 concerns the plus map.

## The last two groups

Fix a finite list of at least two pairwise distinct maps in $M$.
A mark is a bounded real function on the positive integers
unchanged by a shortcut step outside a finite set. Take its
variance under its natural law.

On a common finite string of low bits, group indices by agreement
in site and adjusted count. When exactly two groups remain we
have an attainable split. By [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] there is one weight
for each split of a finite family, positive exactly on the
attainable splits. The distance of two maps is the sum of
weights of splits separating them. For a mark of positive
variance, conditional on seeing unequal values, the limiting
distribution of the partition into equal values is proportional
to these weights. This use of the integer label law assumes
the finite-place rational Subspace Theorem.

By [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] there is an attainable split isolating one
index in such a list. One
rational input makes a single image reach zero and gives a
linear gap in the adjusted counts after many steps.
The resulting distance is of strict negative type. Under the
same Subspace Theorem, the sections of a mark of positive
variance together with one are linearly independent over
$\mathbb R(n)$, even with $o(X/\sqrt{\log X})$ exceptions
through $X$. This holds for all nonconstant real invariants.

For translations alone, [[theory/models_computation/tao_power_rate/L14565_translations_and_recurrences_of_a_mark/_index|L14565]] gives a different
criterion. Under the same Subspace Theorem a nontrivial finite
relation over $\mathbb R(n)$ between distinct translates and
the constant one, allowing $o(\log X)$ exceptions through $X$,
exists exactly when the mark is eventually constant. This
also characterizes marks whose power series
satisfies a nonzero homogeneous linear differential equation
with polynomial coefficients.

The group extension of [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]] takes integer exponents,
including negative ones, and intercepts in $\mathbb Z[1/3]$.
A single measure on partitions of the group into two nonempty
sets realizes the weights of all finite lists and is invariant
under right composition.

For shifts, [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]] gives the precise scale. Under the
Subspace Theorem, for $k$ uniform on $1,\ldots,K$ as $K$ tends
to infinity,

$$
           \frac{L(0,k)}{\sqrt{\log_2 K}}\longrightarrow
                       \frac1{\sqrt{\pi\gamma}}
$$

in mean square. An exact value at an individual nonzero shift
does not follow.

## Remaining questions

**Scope.** The comparison on 2026-12-24 covered the ledger,
theory and research pages, library cards and Part II of the
paper. The terms included $L(0,1)$, $L(0,k)$, $L_{0,1}$,
$L_{0,k}$, $L_{d,I}$, $27/16$, $3473/2048$, coalescence
distance, affine sections, $\kappa(f)$, and transport for
$3x-1$. The comparison concerns this collection. It was not
a search for priority in the literature.

1. **Values.** Determine $L(0,1)$ exactly. The bound
   $L(0,1)\ge27/16$ of L14558 is far below the estimate.
2. **Transport.** Does the analogue of the asymptotic section
   count hold for $3x-1$? For the four labels above, each
   limiting proportion would enter $\kappa$.
3. **The constant.** For $3x+1$, forcing $\kappa(f)=0$ for
   every invariant would force every invariant to be constant.
   This uses the positive density of every component. The map
   $3x-1$ has at least three cycles and hence nonconstant
   invariants. A proof of constancy must use more than the
   metric shared by the two maps. For the minus map the cycles
   alone imply no positivity of the limiting proportions.
