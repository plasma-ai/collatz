---
name: theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date
desc: |
  Group independent starts by their endpoint at one date.
  The third largest group on the shortcut clock detects an
  extra cycle. The fraction in groups of two detects escape.
  All fixed group sizes recover the escaping component densities.
tags: []
sources: []
id: L14555
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Group orbits
  meeting at arbitrary dates into components C of natural density
  d_C. A component is cyclic or escapes to infinity. Fix coprime
  nonnegative costs a and b for even and odd departures. Let t_h
  sum the first h costs, t_0=0. The state at integer n>=0 is
  (T^h x,n-t_h) for t_h<=n<t_(h+1). Let q_C be the cost of a lap
  on cyclic C. Put theta=log_2 3, g=1-theta/2, P=b+a(theta-1),
  L=log_2 X, A=(a+b)/(2g), B=P sqrt(L/g)/(2g).
  Independently sample m starts in (X,2^P X] with probabilities
  proportional to 1/x. Group the draws by equality of states at n.
  Let X,m tend to infinity with (n-AL)/B tending to z in the
  extended reals and m/B tending to finite c>=0. Write phi,Phi
  for the standard normal density and distribution function and
  alpha=Phi(z). The following limits are in probability.
  The decreasing group sizes divided by m converge in supremum
  norm to the decreasing list with q_C copies of alpha d_C/q_C
  for each cyclic C, appending zeros. For each fixed r>=1 the
  fraction in groups of size r tends to (1-alpha) 1_(r=1) plus
  sum over escaping E of d_E times the integral from -infinity
  to z of phi(u) times the Poisson(c d_E phi(u)) probability
  of r-1. If alpha c>0 these limits determine the multiset of d_E.
  The limit for pairs is then positive exactly for escape.
  For alpha>0 the limiting share of group a+b+1 is positive
  exactly when there is an extra cycle. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14158]
created: 2026-12-24T07:51:19Z
updated: 2026-12-24T07:51:19Z
---

# theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14555_group_sizes_at_one_date/_proof|_proof]]: Average the arrival law over one period. Atomlessness makes
the largest predecessor mass tend to zero at large depth.
Count the companions of one draw on each component.

***

On the positive integers put $T(2v)=v$ and $T(2v+1)=3v+2$.
Group paths that meet at possibly different dates into components.
Write $d_C$ for the natural density of component $C$. A component
contains one cycle or all its paths tend to infinity.

## One observation per draw

Take $m$ independent draws from the integers in $(X,3X]$ with
probabilities proportional to $1/x$. Put $L=\log_2 X$ and group
the draws by equality of $T^{\lceil5L\rceil}x$. Choose
$m\sim\theta\sqrt{L/\gamma}/(2\gamma)$ with
$\theta=\log_2 3$ and $\gamma=1-\theta/2$.

* The third largest group has a positive limiting share exactly
  when a cycle other than $\{1,2\}$ exists.
* The fraction in groups of size two has a positive limit exactly
  when some path escapes.
* The limiting fractions in groups of each fixed size determine
  the multiset of escaping component densities.

These are limits in probability. The tests give no inference of
convergence or escape from one finite sample.

## All departure costs

Charge $a$ for an even departure and $b$ for an odd departure,
with $a,b$ fixed coprime nonnegative integers. Let $\tau_h$
sum the first $h$ charges from a start $x$, including $\tau_0=0$.
Use integer date $n\ge0$. Record

$$
        (T^h x,n-\tau_h),\qquad \tau_h\le n<\tau_{h+1}.
$$

Thus steps of zero cost are skipped. Write $q_C$ for the
charge of one lap of a cyclic component. Put

$$
 P=b+a(\theta-1),\qquad A=\frac{a+b}{2\gamma},\qquad
 B=\frac P{2\gamma}\sqrt{\frac L\gamma}.
$$

Use $m$ independent draws on $(X,2^P X]$ with weights $1/x$
and group them by equality of the recorded states. Take $X,m$
tending to infinity with $(n-AL)/B\to z$ in the extended reals
and $m/B\to c\ge0$ finite. For the standard normal density
$\varphi$ and distribution function $\Phi$, write $\alpha=\Phi(z)$.
Write $\pi_i(t)=e^{-t}t^i/i!$, with $\pi_0(0)=1$.

The decreasing list of group sizes divided by $m$, retaining ties
and padded with zeros, converges in probability in supremum norm.
The limit lists $q_C$ copies of $\alpha d_C/q_C$ for each
cyclic component in decreasing order, again padded with zeros.
If $\alpha>0$ its entry at rank $a+b+1$ detects an extra cycle.

For fixed $r\ge1$ the fraction of draws in groups of size $r$
converges in probability to

$$
 u_r=(1-\alpha){\bf1}_{\{r=1\}}+
  \sum_{E\ {\rm escaping}} d_E\int_{-\infty}^z
   \varphi(v)\pi_{r-1}(c d_E\varphi(v))\,dv .
$$

For $\alpha c>0$, positivity of $u_2$ detects escape and the
sequence $(u_r)$ gives all escaping component densities with
multiplicity. The first example takes $a=b=c=1$ and $z=+\infty$.

## Comparison

[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_index|L14079]]
uses ranks of the exact endpoint probabilities and
[[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]]
uses changes in the counts at consecutive odd depths.
[[theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_index|L14547]]
compares two draws with a prescribed difference of odd departure
counts. Neither path may repeat a site through its own endpoint.
Here we retain only group sizes at one date. We use the same
reduction to one target per component and also count paths that
have yet to reach that target.
