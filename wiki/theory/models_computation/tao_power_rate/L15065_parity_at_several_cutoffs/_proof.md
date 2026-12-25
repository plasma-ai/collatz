---
name: theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_proof
desc: |
  Retain the odd dates in an irrational rotation. Minimize
  against the increasing exponential kernel and compare two
  shifts. Bound the quantiles for arbitrary cutoffs.
tags: []
sources: []
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_proof

***

For [[theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_index|L15065]]
## Phase integral

Apply L15063 with $h=1,m(w)=1$. Before arrival the
contribution is $(1-R)/2$. Each cycle contributes $R$
times its density times its odd fraction by summing over
progressions. The cycle of one has odd fraction $1/2$.
Dropping the parity condition on all other components
gives the upper bound. By L15064 any other cycle has odd
fraction at least $\log_{10/3}2>4/7>c_2$.

For a fixed escaping component put $i=t-j$ and
$$
 z_i=\{(t-i-L+\log_2(u_C/D_\infty(u_C)))/\theta\},\qquad
 B_0(z)=(\ln3)3^{\{z\}}/2 .
$$
The weights $g(t-i)/R$, $0\le i\le t$, have asymptotic
mass one and maximum and variation $O(1/\sqrt t)$. Their
image under $z_i$ tends to uniform measure by the geometric
sum at every nonzero frequency. Retain only odd dates.
Each weak limit has density $0\le q\le1$. Since
$J_l\ge\lambda l-O_C(1)$, partial summation gives
$\int q\ge\lambda$. The weights decrease with $i$ except
possibly up to $o(\sqrt t)$, where flattening costs $o(1)$.
The contribution divided by $R d_C$ therefore tends on
this subsequence to
$$
 \int\!\int q(z)B_0(z+s)\,dz\,d\nu_C(s).
$$
Translated jumps are null for the limiting density. Fixed
changes of $t,L$ alter the weights by $o(1)$ in first norm,
so use the same $q$ with the phase change $(\Delta t-\Delta L)/\theta$.
This gives $-a/m$ for the cutoffs and $1/2$ for
the consecutive dates. We may truncate to finitely many
components with arbitrarily small omitted density.

## Lower bounds

Averaging over the grid gives $K(\{mz\})$, with $Q=3^{1/m}$
and $K(v)=(\ln Q)Q^v/(Q-1)$ on $[0,1)$. The pushforward
of $q(z)\,dz$ under $v=\{m(z+s)\}$ still has density at most
one. Filling $[0,\lambda]$ minimizes the integral at $c_m$.

For two shifts take $d=\|m(s-s')\|$ and exchange them if
needed to obtain $K(v)$ and $K(\{v+d\})$. The two increasing
arcs of lengths $1-d,d$ are filled from the left. With $y$
the mass on the short arc, $A=1+Q^d$ and $B=1+Q^{1-d}$,
the minimum of the mean is
$$
 F(d)=\min_{\max(0,\lambda+d-1)\le y\le d}
   \frac{A(Q^{\lambda-y}-1)+B(Q^y-1)}{2(Q-1)} .
$$
The unconstrained minimizer $y_0=(\lambda+\log_Q(A/B))/2$
has derivative in $(0,1)$, $y_0(1/2)=\lambda/2$ and
$y_0(0)\ge0$ by $(1+Q)/2\le2^{1/m}$. It always exceeds
$\lambda+d-1$. Use $y=d$ until $y_0\le d$, then $y=y_0$.
With $W=Q^\lambda,U=AB$, the resulting numerators are
$W+Q-2+(W-Q)Q^{-d}$ and $2\sqrt{WU}-U+Q-1$.
Both are concave. The second is decreasing and concave in
the convex variable $U>W$. The derivatives agree by
stationarity. Interlacing grids gives $F(1/2)=c_{2m}$.
The chord from zero to $1/2$ and two independent shifts
give the claimed gain.

## Optimality

For a convex combination $Y$ of $m$ translates of $B_0$
choose the shift law to be a point mass. Between at most
$m$ jumps, $\ln Y$ has slope $\ln3$. Its distribution
under uniform input has density at most $m/\ln3$.
Consequently the increasing quantile $Y^*(v)$ divided by
$3^{v/m}$ is nondecreasing. Since $Y$ has mean one, the
integral of $Y^*$ on $[0,\lambda]$ is at most $c_m$, with
equality only for constant ratio almost everywhere.
Choose $q$ on the lowest fraction $\lambda$ to attain
this integral. Atomless shift laws give the same infimum
by averaging on shrinking arcs.

Equality forces the essential range of $\ln Y$ to have
width $(\ln3)/m$. Every arc thus has length at most
$1/m$, so there are $m$ arcs of length $1/m$ crossing
the same range. The jumps of $Y$ are equal and each has
size $\ln3$ times the corresponding weight. This proves
uniqueness.
