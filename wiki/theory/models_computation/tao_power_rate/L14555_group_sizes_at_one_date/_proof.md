---
name: theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date/_proof
desc: |
  Average the arrival law over one period. Atomlessness makes
  the largest predecessor mass tend to zero at large depth.
  Count the companions of one draw on each component.
tags: []
sources: []
created: 2026-12-24T07:51:19Z
updated: 2026-12-24T07:57:35Z
---

# theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date/_proof

***

For [[theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date/_index|L14555]]
The manuscript gives this argument under `endpoint_sample` in
`paper/parts/p04_backward_tree/inverse_mass.tex`. We specify
the inputs to the sampling and the order of limits.

## The cost of a first visit

Every infinite path contains infinitely many steps of either parity.
An unbroken even run consists of halvings. An odd run of length
$h$ requires $2^h\mid x+1$ by $T^h x+1=(3/2)^h(x+1)$. Thus
the state at each date is well defined even for a zero charge.

For fixed $y$ let $p_y(j)$ be the probability that the first visit
to $y$ has cost $j$ in the stated sample. Let $d(y)$ be the
natural density of its visitors. Put

$$
 g(j)=B^{-1}\varphi((j-AL)/B).
$$

We use the first-visit profile in `arrival_profile` of
`paper/parts/p04_backward_tree/arrival_profiles.tex`, with both
absolute sum error $o(1)$ and maximum error $o(1/B)$.
For the shortcut clock and the terminal measure see
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
For $3\nmid y$, let $F_D(j)$ count first visits of cost $j$
from starts through $D$, divided by $D$. Then

$$
 p_y(j)\sum_{X<x\le 2^P X}\frac1x
   = F_{2^P X}(j)-F_X(j)+\int_X^{2^P X}F_D(j)\frac{dD}{D}.
$$

The estimate for $F_D$ has Gaussian center $A\log_2(D/y)$ and
scale $B\sqrt{\log_2(D/y)/L}$. Replacing this Gaussian by $g$
costs $o(1)$ in absolute sum and $o(1/B)$ in maximum since
the change of center is bounded and the ratio of scales tends
uniformly to one. This follows on bounded standardized intervals
by uniform continuity and on the rest by Gaussian decay. The
bounded multiplier of $d(y)g(j)$ is periodic of period $P$ in
$\log_2 D$ with mean one. It cancels in the boundary difference
and contributes exactly $\ln(2^P)$ in the integral. This is the
limit of the normalizer. If $3\mid y$, only $2^i y$ with $i\ge0$
visit $y$, of mass $O(1/X)$ in the sample. In all cases

$$
 \sum_j|p_y(j)-d(y)g(j)|+B\sup_j|p_y(j)-d(y)g(j)|=o(1). \tag{1}
$$

## One finite cut per component

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
component densities sum to one. Each is positive since a path
reaches a site prime to three and its tilted minimum is fertile.
For a finite family omitting density at most $\epsilon$ take a
positive-charge site $y$ on each cycle and one far along an
orbit in each escaping component. Choose sites prime to three. Every site after the
first odd departure is prime to three. Every finite set of tilted
minima in an escaping component reaches every sufficiently late
such $y$. Thus the total omitted visitor density within this
family can be made at most $\epsilon$ as well. By (1), discarding
all starts that miss the targets costs at most $2\epsilon+o(1)$.

For any chosen $y$,

$$
           \sup_{v:\ t_y(v)=K} d(v)\longrightarrow0,\tag{2}
$$

where $t_y$ counts shortcut steps to the first visit and the
empty supremum is zero. For $K$ larger than the length of the
cycle through $y$, if any, a visitor to $v$ cannot have already
visited $y$. Fix $M$. For large
$K$ all the sites up to $v$ on such a path are above $M$, by
the bounded finite first visits among $1,\ldots,M$.
The terminal mark is the product of $3u/(3u+1)$ over odd
departures $u$ before the first visit. The segment to $v$
has distinct sites. The reciprocal tail bound
`lemma_reciprocal_bound_distinct_sites` in
`paper/parts/front_matter/conventions_and_engines.tex` bounds
the loss from this segment by $O(M^{-\beta})$ for an absolute
$\beta>0$. Thus all visitors to $v$ have terminal marks at $y$
within $O(M^{-\beta})$ of that of $v$. By L14158 the limiting
measure at $y$ is atomless, so the largest mass of such an
interval tends to zero with $M$. This proves (2).

Fix $K$ greater than every retained cycle length. Among retained
draws whose first visit costs more than $n$, discard those with
fewer than $K$ steps left to $y$. Their first visit costs at
most $n+K\max(a,b)$, of probability $o(1)$ for
fixed $K$ by (1). For every other state $(w,i)$ before visiting
$y$, its forward path fixes the site $v$ exactly $K$ steps before
$y$ and the first cost there, namely $n-i$ plus the cost from
$w$ to $v$. These visits are first visits by simplicity. At most
$2^K$ sites occur as $v$. By (1) and (2), the upper limit of
$B$ times the maximum state probability before reaching $y$
tends to zero with $K$. These states cannot lie on the forward
path of $y$.

## Counts of companions

Replace each discarded draw by a separate label. One replacement
changes any ordered share by at most $1/m$ and the fraction in
groups of size $r$ by at most $2r/m$. For retained state masses
$p_s$ and sample counts $N_s$,

$$
          \mathbb E\sum_s(N_s/m-p_s)^2\le 1/m .
$$

Sorting contracts supremum distance. The separate labels have
share $1/m$ each. On a cycle, sum (1) over $j\le n$ in each
residue class modulo $q_C$. Gaussian Riemann sums give
$\alpha d_C/q_C$ for each state. On escape the states at
distances $n-j$ after the target are distinct, of masses $p_y(j)$
for $j\le n$, hence uniformly $O(1/B)$. These facts and the
bound before arrival give the list limit after restoring discards
and letting $\epsilon$ decrease to zero.

A draw of retained state $s$ has $\mathrm{Bin}(m-1,p_s)$ companions.
Fixed cycle states contribute vanishing mass to any fixed group
size, since $p_s$ tends to zero or the expected count diverges.
Before arrival the chance of a companion is at most $m p_s$,
negligible as $K$ increases after the sample limit. By (1) these
draws have limiting mass $(1-\alpha)d(y)$ per target. On escape
after arrival, $m p_y(j)$ is bounded. The probability of $r-1$
companions differs by $o(1)$ uniformly from $\pi_{r-1}(m p_y(j))$
by the binomial formula. Use (1) in absolute sum for the outside
weight and in scaled maximum for the mean. The Riemann sum tends
to the stated integral times $d(y)$ with $d(y)$ also replacing
$d_E$ in the Poisson mean. This expression is Lipschitz in $d(y)$
on $[0,1]$ for fixed $r,c$. Pass first to the sample limit, then
increase $K$, restore the omitted mass and send $\epsilon$ to
zero. This proves the expectation limit. Revealing one draw at a
time gives conditional expectation differences bounded by $2r/m$,
so orthogonality bounds the variance by $4r^2/m$.

For $k\ge1$ the sum of $(r-1)!u_r/(r-1-k)!$ over $r>k$ equals

$$
    c^k\left(\int_{-\infty}^z\varphi(v)^{k+1}\,dv\right)
                         \sum_{E\ {\rm escaping}}d_E^{k+1}.
$$

This uses the nonnegative factorial moment series only after
taking each group limit. If $\alpha c>0$ we recover all moments
of the finite measure with mass $d_E^2$ at $d_E$ per component.
Polynomial approximation determines it on $[0,1]$. At $s>0$
the mass divided by $s^2$ is the multiplicity. Positivity for
pairs follows directly from the integral. The cycle through
one uses $a+b$ states per lap.
