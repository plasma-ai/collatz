---
name: theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits/_proof
desc: |
  The signed coefficients are concentrated near the shift
  from the least visitor. Bounded changes of the starting
  point have negligible effect on large occupation sums.
tags: []
sources: []
created: 2026-12-24T03:24:56Z
updated: 2026-12-24T03:24:56Z
---

# theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits/_proof

***

For [[theory/models_computation/tao_power_rate/L14522_occupation_and_first_visits/_index|L14522]]
we use the recurrence and strict-arrival estimates of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex` and
the joint duration law in `odd_first_visits.tex` in the same
directory. The uniformity in the target comes from locating the
signed coefficients near one displacement, even for an arbitrarily
long path to the target.

## Two starting points

Let $M=M(A)<\infty$. For every fixed $b$, as $M\to\infty$,

$$
 \sup_{\substack{u,v\in Q\\\|u-v\|_1\le b}}
        |U_A(u)-U_A(v)|=o(M).                                      \tag{1}
$$

Compare each point with the coordinatewise minimum. It suffices
to treat $v=u+(i,f)$ for fixed $0\le i,f\le b$. Stop the walk
from $u$ at step $n>b$ and that from $v$ at step $n-i$.
The first coordinates agree. In the second coordinate it suffices
to compare $S_n$ and $f+S_{n-i}$, where $S_h$ is a sum of $h$
independent copies of $g-1$. For $h\ge1$ its mass at $r\ge0$ is

$$
            2^{-h-r}\binom{h+r-1}{r}.
$$

The law is unimodal by consecutive ratios and its largest atom
is $O(1/\sqrt h)$ by the central binomial estimate. This largest
atom is also its distance in total variation from its shift by
one. Conditioning on the last $i$ increments gives distance
$O((f+i)/\sqrt{n-i})$ between the two stopped laws, since
$\mathbb E S_i=i$. Up to the stopping times, excluding the two
endpoints, the counts cost at most $2n$. For the remaining visits
test the stopped laws against $U_A\in[0,M]$. Divide by $M$ and
let $M$ tend to infinity at fixed $n$, then let $n$ grow. This
proves (1).

## A signed sum of occupations

For an interval $J$ let $F(t,j)$ sum $1/x$ over all positive
starts first visiting $y$ after $t$ steps with $j$ odd departures
and $D_x^{(y)}\in J$. Use zero at invalid indices. Write

$$
 B(t,j)=F(t,j)-\tfrac12 F(t-1,j)-\tfrac12 F(t-1,j-1).
$$

By `first_arrivals_uniform_recurrence` and
`first_arrivals_uniform_mass`,

$$
        \sum_{a,i}|B(a,i)|\ll1,\qquad
        \sum_{a,i}B(a,i)=\kappa\mu_y(J).
$$

The bound is uniform in $y,J$. The visitor measure and its mass
are those of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
for targets prime to three and zero otherwise.

An even start contributes half the weight of its image at time
$t-1$ with the same odd count and mark. For odd $y$, subtracting
these starts gives the convolution in the proof of
`odd_duration_law`, refining the odd-depth formula of
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]].

$$
 F(t,j)-\tfrac12F(t-1,j)=\sum_{a,i} B(a,i) q_{j-i}(t-a).
$$

Here $q_h(l)$ is the law of the time of the $h$th head in fair
coin tosses, with $q_0$ the unit atom at zero. Indeed, iterating
the equation for $B$ uses the kernel $2^{-l}\binom lh$.
Subtracting half of the preceding row leaves
$2^{-l}\binom{l-1}{h-1}$ for $l\ge1$, by Pascal's identity.
Use zero for negative indices. The law of $W_h$ gives this
probability $q_h(l)$ at $(h,l-h)$. Thus, for $M<\infty$,

$$
 \Phi_y(A,u)(J)
    =\sum_{a\ge i\ge0} B(a,i)U_A(u+(i,a-i)).                       \tag{2}
$$

The absolute sum after expansion is at most $M\sum_{a,i}|B(a,i)|$.

## Concentration of the displacements

For every $\epsilon>0$ there exists a common $R$ such that

$$
 \sup_{y\ {\rm odd},J}
   \sum_{\|(i,a-i)-s_y\|_1>R}|B(a,i)|<\epsilon .                    \tag{3}
$$

To see this, use the partition `first_visit_partition`. For a
nonperiodic target, cut the path at the first minimum of
$2^{t/16}T^t x$ through the visit. For a periodic target, use
that minimum through the last nonperiodic site, and count cycle
starts separately. In the proof of `first_arrivals_uniform_recurrence`,
the contributions from site $z$ in either case have displacements
$v_y(z)+(h,l-h)$, $0\le h\le l$. For a cycle start $l\le1$ and
the sum of absolute weights is at most $2/z$. At a cut site the
absolute sum for each prefix length $l$ is
$O((1+l)^{-2}/z)$ by `strict_bands_variation`. Indeed the suffix
translates the prefix counts and the mark test on the prefix
offset $U$ is

$$
  \frac{\mathbf1_J(D_z^{(y)}d)}{zd},\qquad d=\max(D_*,1-U/z),
$$

of bounded variation norm $O(1/z)$, where $D_*>0$ is the uniform
lower bound on the prefix factor. The sum of $1/z$ over cycle and
cut sites larger than $K$ is $O(K^{-\eta})$ for an absolute
$\eta>0$ by `first_visit_minima`. We may therefore restrict to
$z,l\le K$ with arbitrarily small total discarded absolute weight.

For $z\le K$ the least visitor is at most $K$ as well. For any
two starts that meet, the difference of their count pairs to
a common target is bounded independently of that target. Fix a
meeting. Outside the finitely many sites on the paths to the
meeting, the two count pairs increase by identical amounts along
the common tail. There are only finitely many pairs of starts
up to $K$, proving (3).

Replace every occupation in (2) by $U_A(u+s_y)$. On the terms
within distance $R$ of $s_y$ the total error is $o(M)$ by (1).
For the rest it is bounded by $\epsilon M$ by (3). Letting
$\epsilon$ decrease to zero gives the shifted formula.

## The two consequences

For fixed $y$ use (1) again and take $J=\mathbb R$. The
supremum over $u$ gives the stated ratio, with positive limit
for $y$ prime to six. For nonempty $A$ with bounded $M$ choose
$u\in A$ and count the visit from $y$ to itself. Its mass is
$1/y$. The upper bound follows from (2). Exhausting an infinite
set by finite subsets increases their maximal expected counts
to $M$, by monotone convergence and interchange of suprema.
This also handles $M=\infty$.

By `mass_uniformity` in `odd_first_visits.tex`,

$$
 \limsup_{y\to\infty,\ y\ {\rm odd}} d(y)
    =\sup_{C\ {\rm escaping}} d_C .
$$

The component densities exist by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Each escaping component contains an odd site prime to three
and hence its whole visitor set, of positive density. Removing
$s_y$ costs $o(M)$ on bounded targets by (1), and at most
$\kappa M d(y)$ in the main term on larger targets. This gives
the upper bound.

For the reverse bound fix finite $A$ and $u$. Every permissible
duration is bounded. At date $t$ there are at most $2^t$
predecessors and each is at least $2^{-t}y$. Hence
$\Phi_y(A,u)(\mathbb R)\to0$ as $y\to\infty$. Taking total masses
and then the limit superior along odd targets bounds the error
supremum below by $\kappa U_A(u)\sup_C d_C$, where $C$ ranges
over escaping components. Taking the supremum over $u$ gives
the required lower bound.
