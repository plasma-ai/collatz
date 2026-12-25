---
name: theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_proof
desc: |
  Transfer the fair pair of counts to two fixed visits.
  Sum over inverse levels to exhaust the parent masses.
  First entry to one path controls the loss from demanding
  a small site on the other path before the merger.
tags: []
sources: []
created: 2026-12-24T06:25:07Z
updated: 2026-12-24T07:28:36Z
---

# theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_proof

***

Use the [notation of L14550](_index.md). The two-starts
paper and L14401 provide the comparison for a pair.
L14423 will let us sum over the actual parents.
Write $\log=\log_2$.

## 1. Fair counts

Start two tracks on fair low bits at offsets 0 and 1
with initial counts zero. Let $p_i(m)$ be their odd
counts at $m$ and $\tau$ the first date of equal counted
states, allowing infinity. On fair bits the test through
$m$ depends only on those bits since equal counts give
equal slopes in the unread quotient. Write $L=L_{0,1}$
for the positive finite limiting expectation of the
absolute count difference in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401 §1]].
This is David Leen's $h$ at the state for consecutive starts
in *Exact rates in Collatz synchronization*. Put
$$
 m=\lfloor(b-b^{0.90})/\gamma\rfloor,\qquad
 r=\lfloor b^{0.84}\rfloor,\qquad
 P_m=\Pr_{\rm fair}(\tau>m)\sim\frac{2L}{\sqrt{\pi m}} .
$$

Use `charge_pair_counts` in
`paper/parts/p02_two_starts/short_intervals.tex`.
With its $B=2m$, $s=1/2$ and no prescribed bits, both
constants $H^\pm$ are $L/2$. Thus $\sqrt{2m}$ times
the joint law of
$(2p_i(m)-m)/\sqrt{2m}$ on survival, without normalization,
converges weakly to the measure with density
$$
              \frac{2L}{\pi}|x-y|e^{-x^2-y^2}.
$$
Divide by $\sqrt{2m}P_m$ and scale each coordinate by
$1/\sqrt2$. Conditional on survival the variables
$$
              W_i=\frac{p_i(m)-m/2}{\sqrt m}
$$
therefore converge jointly to the probability density
in (1).

## 2. Two fixed visits

Let $F$ be a fixed finite set of positive odd sites.
Label each path by its first site in $F$, including
date zero, or by its component on a miss, using distinct
types of labels. For any two fixed labels in $F$, under $\Pr_b$
the integrals of $f$ at their two first visits, restricted
to these labels, tend to $I(f)$ times the product of
the two label masses. We may require both visits in the
observed interval, even leaving any fixed number of steps
at the end. Here the dates and counts in $f$ are at
the first visits, using the centering in (1).

We justify this assertion on the scale $P_m$. Use
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|L14401 §§2 and 3]]
at octave $b$, initial count difference zero and intercept
one. The probability of permanent disagreement is
$P_m+o(P_m)$. The event of disagreement at $m+r$ differs
from it by probability $o(P_m)$, hence so does disagreement
at $5b$ since $1/\gamma<5$. The probability of either path
hitting $F$ through $m+r$ is $O(b^{-0.52})=o(P_m)$ by
the grid estimate in §2. Thus the test of the first visits
can be read from the two counted states at $m+r$ and their
future, apart from an error of this order. This step does
not transfer a test of the entire past.

For precision, the comparison `pair_law_cutoff` in
`paper/parts/p02_two_starts/pair_law.tex` has unconditional
error $O(b^{-0.68})$ for tests bounded by one at this
observation date and later. Use the fair histories at $m$
retained in L14401 §3. They have total mass $P_m+o(P_m)$.
Histories already absorbed by $m$ have identical counted
states thereafter in the restart. On retained histories
the test for permanent disagreement may be removed at
integrated cost $o(P_m)$ by that same section. In particular
this applies after multiplication by any bounded test
of later records.

Write $g=|p_2(m)-p_1(m)|$ and
$v=b-m+\theta\min_i p_i(m)$. On these histories
$$
 b^{.48}\le g\le b^{.53},\qquad v=b^{.90}+O(b^{.54}).
$$
The lower-count track restarts at $Y$ uniform in the
integer part of $[2^v,2^{v+1})$. The other restarts at
$3^gY+I_m$ with the intercept of the fair history.
The argument after `pair_law_visit` in the same paper
replaces $I_m$ by an independent uniform integer in
$[0,3^g)$. The two versions agree in both site and
count by $\lfloor v/3\rfloor$ except with probability
$O(b^{-.18})$ per retained history. No fixed target
can have been reached that early by halving alone,
since $|I_m|\le (1+3^g)b^{20}$. Thus this replacement
preserves the first visits, their dates and counts.
The upper marginal is uniform on the octave of log
height $v+\theta g$ up to error $O(2^{-v})$.

The separated scales argument in L14401 §3 gives the
product of the natural label masses up to $o(1)$ for
each fixed label pair, uniformly over these retained
histories. Indeed $g/\sqrt v\to\infty$ and $g\le2v^{.6}$,
and the randomized pair is the pair of floors at the
two scales up to the two end cells. Therefore the error
also tends to zero after weighting by any bounded
function of $(W_1,W_2)$ and averaging conditionally
on retained histories. This uses the product estimate
before averaging.

For track $i$ put $v_i=b-m+\theta p_i(m)$. On the
subprobability of a hit, the elapsed time from restart
is $v_i/\gamma+O_{\Pr}(b^{.45})$ by
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]],
subtracting the two cumulative laws for the octave.
Here $O_{\Pr}$ denotes tightness on the indicated scale.
Both marginals have this bound uniformly since
$v_i\asymp b^{.90}$. A union bound suffices on a joint hit.
If the elapsed time and additional count are $t,j$,
then $\theta j=t-v_i+O_F(1)$ by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
Indeed the odd departures before a first odd target
are distinct and above one. Thus $j=t/2+O_{\Pr}(b^{.45})$.

Adding back the elapsed dates and counts gives
$$
 \begin{aligned}
 h_i&=b/\gamma+(\theta/\gamma)(p_i(m)-m/2)
                    +O_{\Pr}(b^{.45}),\\
 j_i&=p_i(m)+(h_i-m)/2+O_{\Pr}(b^{.45}).
 \end{aligned}
$$
As $\gamma+\theta/2=1$ and $m\sim b/\gamma$, both
$A_i-W_i$ and $B_i-W_i$ tend to zero in probability
on these hit subprobabilities. The center $b/\gamma$
leaves a linear margin to $5b$. Tightness from §1
and uniform continuity of $f$ on compact sets justify
replacing both coordinates by $W_i$. Now apply the
product estimate and §1, noting that the omitted
fair survivors have mass $o(P_m)$. This proves the
assertion for fixed visits. The component pair law
alone under $\Pr_b$ converges in total variation to
the product by L14401 with empty list, using the same
octave comparison.

## 3. First entry with a large minimum

Choose $\max(\alpha,1/2)<s<0.906311$, possible by
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|the image bound of L14098]].
Suppose each $T^j$ is injective on a set $Y$ of odd
targets. For first entry to $Y$ write $F_{y,w}(n)$ for
the sum of $1/x$ at shortcut date $n$, entry site $y$
and exact minimum $w$ from start through entry inclusive.
Take all positive starts, including possible entry
at date zero. By
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423]]
with fiber bound one, both costs one and power one,
$$
 \sum_{y\in Y,w\ge D}\sup_n F_{y,w}(n)
 \le \sum_{y\in Y,w\ge D,n\ge0}|\Delta F_{y,w}(n)|
 \ll D^{s-1}.                                                \tag{3}
$$
The rows vanish at date minus one. The constant is
independent of $Y$.

Consequently any event of starts having natural density
and requiring such an entry with minimum at least $D$
has density $O(D^{s-1})$ under the following condition.
Each such start first visits some member of a fixed
finite list of odd sites at or after its entry to $Y$.
The member may depend on the start.
The list can depend on $Y$ and $D$. Indeed up to $X$,
through $\lfloor5\log X\rfloor$ dates, the reciprocal
sum is $O(D^{s-1}\ln X)$ by (3). For the later part,
visitors to each fixed site with first time exceeding
$5\log x$ have density zero by L14131 on dyadic octaves
using $1/\gamma<4.9<5$. The exceptional
set has reciprocal mass $o(\ln X)$ by partial summation,
also for the finite union. Divide by $\ln X$ and use
partial summation for the event itself. The resulting
bound has no factor for the size of the list.

## 4. Exhaustion by parents

Use the finite-hit and tilted minimum laws of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
For an escaping odd $y$ let $Y$ be all its odd parents
under $S$. Their visitor sets are disjoint since $y$
never repeats. Their travel times to $y$ are distinct
because a gap $g$ fixes the parent $(2^g y-1)/3$.
Equal images at any common shortcut date would give
a repetition on the forward path of $y$ by continuing
for more than both travel times. Thus (3) applies.

Every visitor to $y$ except a start $2^j y$, $j\ge0$,
enters $Y$ before first visiting $y$. For fixed $D$
only finitely many parents can be reached from any
positive start below $D$, at most one per such start.
Visits through the other parents have minimum at least
$D$ through entry to $Y$. Their union has density by
subtracting the finitely many visitor sets and the powers-of-two
lifts from the visitors to $y$. Section 3 with the
single comparison target $y$ bounds this density by
$O(D^{s-1})$. Therefore
$$
                      \lambda_y=\sum_{Su=y}\lambda_u .        \tag{4}
$$

At inverse odd depth $k$ the sum of the visitor
densities is $\lambda_y$ by iteration. Their supremum
tends to zero. For fixed $D$ each start below $D$
that reaches $y$ has a finite number of odd departures
before this visit. For larger $k$ than all those numbers
no visit to any of the depth-$k$ sites can have minimum
below $D$ through that site. Apply §3 to each singleton
with itself as comparison target, then let $D$ grow.
Thus the sum of squares at depth $k$ tends to zero.

At each odd site of this inverse tree the square in (4)
minus the sum of the parent squares is the sum of the
ordered distinct parent products. Summing by depth
telescopes to $\lambda_y^2$ over the whole tree.
All levels are disjoint because the forward orbit escapes.
As $y$ advances by odd returns on one escaping path in $E$,
the trees increase to all odd sites of $E$ and
$\lambda_y\uparrow d_E$. Indeed any finite set of tilted
minimum sites in $E$ reaches all sufficiently late $y$.
Their visitor mass from starts with those minima approaches
$d_E$ by exhaustion of the minimum law. Summing over
components gives
$$
                   \sum_{u,v} w_{uv}=\sum_{E\text{ escaping}}d_E^2 .
                                                               \tag{5}
$$

## 5. Retaining the merger

Fix distinct odd parents $u,v$ with $Su=Sv=y$ escaping.
Take $F=\{u,v\}$ in §2. Disjointness of the two visitor
sets gives label masses $\lambda_u,\lambda_v$.
The two visits in the prescribed order give visits
to $y$ after $g(u),g(v)$ more steps and one more
odd departure each. These fixed additions have no
effect on the limit. Both parents and the merger fit
in the observed interval except with conditional error
tending to zero. There is no earlier common odd site,
since from that site the trajectory to $y$ would have
the same odd predecessor on both paths. Every later
common odd site has the same predecessor. There are
no repeated sites. Conversely an observation with
these parents requires both visits. This proves the
asserted limit at every such ordered pair.

Every retained pair belongs to a common component.
For each fixed cyclic component take one odd cycle site.
Both paths in that component visit the site with room
to complete a lap in the observed interval except with
conditional error tending to zero, by §2 with a singleton.
Thus that component gives no limiting retained mass.
Use the component product law of §2, first removing
finitely many cyclic components and then exhausting them.
The upper limit of the total retained mass is at most
the right side of (5). The fixed pairs already attain
this in sum. Taking finite subsums first proves mass
convergence and makes the remaining mass arbitrarily
small. Bounding the remaining integrals by this mass
times $\sup|f|$ proves (1).

## 6. A low visit on each path

For $Su=y$ escaping write $\lambda_{u,D}$ for the
density of visitors to $u$ with minimum at least $D$
through $y$. This is zero if $u<D$ or $y<D$. Otherwise
it is the density of first hitting $u$ before $[1,D-1]$,
since intermediate even sites in the last gap exceed $y$.

For any fixed pair as in §5 the limiting retained mass
with no visit below $D$ on the first path through $y$
is $\lambda_{u,D}\lambda_v$. Indeed sites through
$\lfloor b/2\rfloor$ exceed $D$ eventually by halving
alone. For $u,y\ge D$ use the finite list consisting
of $u,v$ and all **odd** sites below $D$. Any low even
visit before an odd target forces a low odd visit
no later than that target. The first label determines
whether the unrestricted second path visits $v$ by
continuing from the label if necessary. Any additional
duration to $v$ is fixed for each successful label.
The two parents have disjoint visitor sets. Thus §2
applies, with the first label required to be $u$.
Section 5 bounds the omitted mass when exhausting pairs.

It remains to bound the sum of these products over
ordered pairs. Fix a finite list of such pairs and a
second start $z$. Keep those with $v$ visited by $z$.
If any remain, $z$ escapes. Let $Y$ be the set of
odd sites on its entire forward path. Each $T^j$ is
injective there. A first path visiting the other
parent $u$ first enters $Y$ at $y$. An earlier entry
would force the same odd predecessor of $y$. For fixed
$z$ these events on the first path are disjoint, since
the entry and its preceding odd site determine both
parents. Requiring minimum at least $D$ through this
entry, §3 with the finite list of merger sites gives
$$
               \sum_{(u,v)\text{ kept}}\lambda_{u,D}
                      \ll D^{s-1}.
$$
The constant is independent of $z$ and the list.
Average over positive $z$ through $X$ and let $X$ grow
for this finite list. Each term acquires the factor
$\lambda_v$. Exhaust the nonnegative sum and double
the bound to allow failure on either path.

Finally, on an escaping retained pair with both low
visits, either $y<D$ or its two parents lie on odd
trajectories starting below $D$. In the latter case
each low even site reaches a low odd site before $y$.
Take all odd sites below $D$ and add every site with
two distinct incoming odd parents in the union of the
escaping odd trajectories from those seeds. Each path
after the first adds at most one such merger, at first
intersection with the existing union. There are at most
$\lfloor D/2\rfloor$ seeds, so at most
$2\lfloor D/2\rfloor-1$ sites suffice, also if no seed
escapes. The residual conditional mass from cyclic
components tends to zero by §5. This proves (2).
