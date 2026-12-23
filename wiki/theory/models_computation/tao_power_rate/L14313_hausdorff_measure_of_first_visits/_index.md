---
name: theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits
desc: |
  Hausdorff measure on the closure of the first-visit
  corrections is comparable to their limiting law, uniformly
  in the target prime to three. With all laps included,
  positive overlap at a fixed scale detects a path of the
  prescribed multiplier under the rational Subspace Theorem.
tags: []
sources:
  - "A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), (1.1)"
id: L14313
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Write J_t(x) for the number of odd departures in t steps
  and W_t(x)=3^J_t(x)/2^t. Use binary logs. Let H be
  Hausdorff measure using diameters and the gauge
  h(r)=r sqrt(m log log(16m)), m=1+log(1/r), near zero.
  For a positive target y prime to three put
  t_y(x)=min{t>=0:T^t x=y}, infinite on a miss.
  For visitors set D_y(x)=x W_(t_y(x))(x)/y. Let K_y
  be the closure of these values and mu_y the weak limit
  of the sum of unit atoms at D_y(x) over visitors x<=X
  divided by X. For every Borel E, H(E intersect K_y)
  is comparable to mu_y(E) by positive absolute constants.
  Let B_y be the closure of x W_t(x) over all positive x
  and t>=0 with T^t x=y, including repeated visits.
  Then 0<H(B_y)<infinity. Assume the finite-place rational
  Subspace Theorem for the following intersection test.
  For positive z,w prime to three and any real s>0,
  H(s B_z intersect B_w)>0 iff for some integer a>=0
  either T^a z=w and W_a(z)=s, or T^a w=z and W_a(w)=1/s.
  In the first case s B_z is contained in B_w and in the
  second B_w is contained in s B_z. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14006, L14031, L14158, L14174, L14197]
created: 2026-12-23T00:42:06Z
updated: 2026-12-23T02:37:06Z
---

# theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_proof|_proof]]: Compute the logarithmic masses of complete integer blocks.
Cover their images by formal sections. For the reverse
bound, count all the pieces at one target together. Separate
branches before restoring the laps.

***

**The limiting distribution of the correction at a first visit
controls Hausdorff measure on the whole closure. Including all
later visits gives a geometric test for a path between targets.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Let
$J_t(x)$ count odd $T^i x$ at $0\le i<t$ and put
$W_t(x)=3^{J_t(x)}2^{-t}$. Use binary logarithms except for
$\ln$. Write $H$ for Hausdorff measure using ordinary diameters
and the gauge
$$
       h(r)=r\sqrt{m\log\log(16m)},\qquad m=1+\log(1/r)
$$
near zero, with $h(0)=0$.

For each positive integer $y$ prime to three, let
$t_y(x)=\min\{t\ge0:T^tx=y\}$, infinite on a miss. On the
set $P(y)$ of visitors define
$$
 D_y(x)=xW_{t_y(x)}(x)/y,\qquad
 K_y=\overline{\{D_y(x):x\in P(y)\}} .
$$
Let $\mu_y$ be the weak limit
$$
       \mu_y=\lim_{X\to\infty}\frac1X
                    \sum_{\substack{x\le X\\x\in P(y)}}\delta_{D_y(x)} .
$$
Here $\delta_u$ is a unit atom. The divisor counts the whole
starting range. There are absolute constants $0<c<C<\infty$
such that for every such $y$ and every Borel $E\subseteq\mathbb R$,
$$
           c\mu_y(E)\le H(E\cap K_y)\le C\mu_y(E).             \tag{1}
$$

For all visits, including later laps, take the unnormalized
coordinates
$$
              B_y=\overline{\{xW_t(x):x\ge1,\ t\ge0,\ T^tx=y\}} .
$$
Then $0<H(B_y)<\infty$.

For the next assertion assume the finite-place rational
Subspace Theorem. For any positive integers $z,w$ prime to
three and real $s>0$,
$$
 H(sB_z\cap B_w)>0
 \quad\Longleftrightarrow\quad
 \begin{cases}
   T^a z=w,\quad W_a(z)=s\quad\text{for some }a\ge0,\\
   \text{or}\\
   T^a w=z,\quad W_a(w)=1/s\quad\text{for some }a\ge0 .
 \end{cases}                                                   \tag{2}
$$
The first alternative gives $sB_z\subseteq B_w$ and the
second gives $B_w\subseteq sB_z$. Both (1) and (2) include
even targets and targets on cycles.

## What it says

Equation (1) compares measures on arbitrary Borel subsets,
including the part of the closure outside the support of
$\mu_y$, which therefore has zero $H$-measure. At a scale
$s=3^b2^{-a}$ with integers $a,b$ and $a\ge0$, unique
factorization fixes the direction in (2). Positive intersection
is then equivalent to $T^az=w$ and $J_a(z)=b$, allowing the
identity at $a=b=0$.

## What it does not give

The comparison does not specify an exact density. A null
intersection can contain points. For instance $9/2$ belongs
to $(9/2)B_1\cap B_5$ by the empty path at one and the step
from three to five. Yet one never reaches five, and the path
from five to one has multiplier $3/16$ followed by zero or
more factors $3/4$, never $2/9$. Nothing here forces positive
overlap with a prescribed target.

## Comparison

L14158 gives dimension one for the measure and a Lebesgue
null closure. L14197 estimates the Hausdorff measure of a
formal inverse section at a ternary address. In that section
the multiplier alone tests growth. Here the cuts use the
actual inverse integers. L14174 separates first-visit laws
at different scales. The [proof](_proof.md) transfers this
separation to intersections of closed sets and restores the
laps needed for the converse.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and
argument come from working notes on inverse paths and first
visits. Separate Astra readers independent of the writers
and the card's author reconstructed and challenged the
measure comparison, the closure argument and the restoration
of laps. The card's author derived both comparisons and the
intersection criterion using the following tier 0 results
and indicated proof sections without rederiving those inputs.

**Dependency roles.**
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
bounds the reciprocal sum on distinct segments in Section 3
of its proof.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
supplies the strict integer rows, block probabilities and
martingale in Section 1 of its proof.
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
bounds formal sections from above and discards paths with
recurrent low heights in Section 4 of its proof.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the weak limit and its positive total mass.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
separates different scales at one target and disjoint
visitor sets in its proof. Only (2) uses this separation.
Through L14174 it uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed independent forms
and exponent $1/8$. The library checked the statement and
imports it without verifying its proof.

## How to verify

Check the cut rule at tied integer heights and the duration
cutoff in the logarithmic average. In the reverse inequality,
count all pieces at the same target together before removing
the lower bound on the cut dates. In (2) use the first visits
before inserting the chosen lap counts. No numerical search
is required.

## Roadmap

The comparison and the stated conditional intersection test
are proved. The test gives no finite decision time for a
missing path.
