---
name: theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_proof
desc: |
  Decompose the difference into summable sources. The interval
  indicators telescope on escaping rays. On cycles they move
  to heights proportional to the number of returns.
tags: []
sources: []
created: 2026-12-24T05:57:51Z
updated: 2026-12-24T05:57:51Z
---

# theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_proof

***

For [[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]]
we use the source decomposition in
`paper/parts/p04_backward_tree/inverse_mass.tex`, as in the proof of
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]].
The uniform comparison with levels is `mass_uniform_first` in
`paper/parts/p04_backward_tree/odd_first_visits.tex`, from the
first-visit estimates used for
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]].
All sums below include the target one.

## The common cutoffs

Let $M_j(y)$ sum $1/x$ over all odd starts with $S^jx=y$ and
$F_j(y)$ count only first visits with these weights. With
$I(a)$ the indicator of $[0,a)$, the distance between $I(a)$
and $I(b)$ in $L^1$ is $|a-b|$. Thus replacing each $A_{j,n}$
by $M_j/\kappa$ costs at most the omitted normalized mass in
$L^1$. The corresponding first-visit cost is no larger.

Suppose $2^b\le x<2^{b+1}$ with $b\ge3n$, and $S^jx=y\le3^n$
for $j=n,n+1$. The shortcut time $H$ of that return satisfies
$2^Hy>3^j x$. Thus $H>b$ and the first $b$ steps include at
most $j\le n+1$ odd departures. The parity bijection gives one
start per word in this interval if even starts are allowed.
Since $1/x\le2^{-b}$, for $B$ binomial with parameters $b,1/2$
the reciprocal mass in the interval is at most

$$
 \Pr(B\le n+1)\le 2^{n+1}\mathbb E[2^{-B}]=2^{n+1}(3/4)^b .
$$

The sum over $b\ge3n$ is bounded by $8(27/32)^n$.

## Where the changes occur

In each escaping component take the forward ray $z_{C,m}$,
$m\ge0$, from its least positive integer prime to six. On a cycle take these points on the cycle. For
$S^a x=z_{C,b}$ put $L(x)=b-a$, reducing modulo $k_C$ on a
cyclic component. Define $a_{C,q}$ on an escaping component
to be the sum of $1/x$ at level $L(x)=q$ over all odd sites.
By `mass_expansion`, on $y\le3^n$ we have

$$
 M_{n+1}(y)-M_n(y)=\sum_{\substack{0\le i\le n,\,x\\S^{n-i}x=y}}
          \psi_i(0)(x),\qquad
 \sum_{i,x}|\psi_i(0)(x)|<\infty .
$$

The cutoff term $\beta_{n+1}$ vanishes there. Choose finitely
many sources $(i,x)$ with omitted absolute weight below
$\kappa\epsilon$. For large $n$ their images are $z_{C,n+q}$
for a fixed finite set of pairs with $q=L(x)-i$. These images
lie below the cutoff since $Sx+1\le3(x+1)/2$. Include whole
cycles for the selected cyclic components. Elsewhere the sum
of norms of individual indicator differences for all visits is
at most $\epsilon$. Use full masses at selected sites.

At each selected site the difference of unnormalized masses
tends to the sum $\nu_{C,q}$ of the sources in that class by
`mass_levels`. These sums have finite absolute sum, with
$\sum_q\nu_{C,q}=\kappa d_C$ by `mass_component`.

At a selected nonperiodic site the two masses tend to
$a_{C,q}$ and $a_{C,q-1}$, because the sets of starts increase
to the full levels. Here all visits are first visits.
The limit of the indicator difference is

$$
       I(a_{C,q-1}/\kappa)-I(a_{C,q}/\kappa)
$$

in $L^1(0,\infty)$. Its norm is $|\nu_{C,q}|/\kappa$ and the
omitted classes have sum of these norms at most $\epsilon$.
By `mass_levels`, $a_{C,q}$ tends to $\kappa d_C$ at negative
infinity and to zero at positive infinity. Telescoping and
letting $\epsilon$ decrease to zero gives $K$ in $L^1$.
Component densities sum to one by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]].
In particular $\int K=\delta_e$ and the nonperiodic contribution
to the scaled integral tends to $\delta_e f(0)$.

## The cycles

The densities are positive by
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
At each selected cycle site the normalized masses divided by
$n$ both tend to $d_C/k_C$ by `mass_levels`. Hence the signed
interval leaves every compact set. Its integral against $f(t/n)$
tends to $\nu_{C,q}f(d_C/k_C)/\kappa$. The error for all omitted
cycles is at most $\epsilon\sup|f|$ both before and after taking
limits. Summing gives the claimed cyclic contribution. Each
complete cycle contributes nonnegatively since $S$ permutes
its sites and $M_{n+1}(Sy)\ge M_n(y)$. Thus the negative part
tends to zero in $L^1$. Taking $f=1$ proves the norm limit.

For first visits at periodic $y$, subtract `mass_visits` at
consecutive dates. The sources occur only at $i+\tau_y(x)=n$,
where $\tau_y$ is the first visit to $y$. Each source has at
most one such target at any date, and makes only finitely many
first visits to periodic sites. Their total absolute contribution
there tends to zero by dominated convergence.

At $y\le3^n$ the boundary term is
$\beta_{n+1}(y)-\beta_{n+1-k_C}(y)=-\beta_{n+1-k_C}(y)$,
with negative indices zero. The total absolute sum of $\beta_i(y)$ over
$i\ge0$ and periodic $y$ is finite. Indeed `cor_periodic_points`
in `paper/parts/p05_non_reaching_orbits/sparse_values.tex`
bounds the count of periodic sites through $Y$ by $O(Y^{1-\eta})$
for some $\eta>0$. This covers $\beta_0(y)=1/y$. Choose
$D>\max(2,1/\eta)$. For $i\ge1$ the weights vanish through
$3^{i-1}$. Up to $2^{Di}$ use the bound $O(i^{-4})$ on each
of $O(i)$ dyadic intervals in the proof of `mass_source`. Above
$2^{Di}$ combine $|\beta_i(y)|\ll2^i/y$ with the periodic point
count to obtain $O(2^{i(1-D\eta)})$. Each delayed weight occurs
at only one date, giving the required decay.

## Exact counts and squares

Write $d(y)$ for the density of starts that visit $y$. Take

$$
 E=\{0\}\cup\{d(y):y\text{ odd}\}\cup
 \bigcup_{C\text{ escaping}}\left(\{d_C\}\cup
              \{a_{C,q}/\kappa:q\in\mathbb Z\}\right).
$$

The escaping densities and levels have no other limit points
since $\sum_C\sup_q a_{C,q}\le\sum_{C,q}|\nu_{C,q}|$.
By `mass_uniform_first`, as $y$ grows the densities tend to
zero off the chosen rays and differ from $d_C$ by $o(1)$ on
them. Thus $E$ is countable and compact. Likewise $F_j(y)$
is within $o(1)$ of zero off the rays and of $a_{C,m-j}$ at
$y=z_{C,m}$ uniformly in $j$. For fixed $y$ we have
$F_j(y)\to\kappa d(y)$ by `mass_visits`. With the cutoff
bound this puts all entries of both first-visit rows within
$o(1)$ of $E$ after normalization. On each closed interval of
positive length disjoint from $E$ both integer counts are
eventually constant in the threshold. The integral limit forces
equality, and finitely many such intervals cover any compact
set in the complement.

Finally $\sup_y M_j(y)\ll j+1$ by `mass_source`. Thus $f(s)=s$
can be continued constantly above a fixed bound in the scaled
integral. Integration gives the claimed squares.
The local limit gives $e_K=\delta_e$ since $K$ vanishes above
one. The sum of the squares of the cyclic densities is at most
the square of their sum $(1-e_K)^2$, with strict inequality if
two or more cyclic components exist. If there is just one cycle
its odd period is one, so $m_K=(1-e_K)^2$. By positivity $e_K=0$
exactly in the absence of escape. This proves the final criterion as well.
