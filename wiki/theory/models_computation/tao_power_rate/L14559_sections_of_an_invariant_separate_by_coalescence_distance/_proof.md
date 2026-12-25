---
name: theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_proof
desc: |
  A pair that coalesces lies in one component, so two sections
  differ only at pairs that never coalesce. The product law of
  the two components gives the proportion of those with unequal
  values, and positive component densities make it positive.
tags: []
sources:
  - "u/lean_assurance_lab, The asymptotic frequency of permanent disagreements between affine Collatz starts, version 1, main display and C1358"
created: 2026-12-24T07:08:48Z
updated: 2026-12-24T09:24:30Z
---

# theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]].
The proof uses the pair law of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]],
the positive component densities of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
and the metric of
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]].
Section 1 uses no unproved hypothesis. From Section 2 on the
Subspace Theorem is assumed, as L14311 requires for the law of
the two components.

## 1. Level sets and the constant

Put $x,y$ in the same component if $T^ix=T^jy$ for some
$i,j\ge0$, and write $C(x)$ for the component of $x$. If
$f(Tx)=f(x)$ for all $x$, then $f(x)=f(T^ix)=f(T^jy)=f(y)$ on a
component. So $f$ is a function of $C(x)$, and each level set of
$f$ is a union of components.

By L13901 every component $A$ has a positive natural density
$p_A$, and these densities have sum one. Let $U$ be a union of
components. Its lower density is at least the sum of $p_A$ over
any finitely many $A\subseteq U$, so at least
$\sum_{A\subseteq U}p_A$. The same holds for the complement,
whose lower density is at least $1-\sum_{A\subseteq U}p_A$. So
$U$ has a natural density, equal to $\sum_{A\subseteq U}p_A$.
Let $\mu$ be the probability on components with $\mu(A)=p_A$.
It is the limiting law of $C(x)$ for $x$ uniform on
$1,\ldots,X$, which is the law $\mu$ of L14311. Write $\nu(c)$
for the density of the level set $\{f=c\}$. Then
$\sum_c\nu(c)=1$ and $s(f)=\sum_c\nu(c)^2$.

If $f$ is constant, $s(f)=1$ and $\kappa(f)=0$. Let $f$ be not
constant, and take components $A,B$ with different values. By
L13901 both have positive density. So $\nu$ is positive at two
values, every $\nu(c)$ is less than one, and
$s(f)=\sum_c\nu(c)^2<\sum_c\nu(c)=1$. This proves (a).

## 2. The count for one pair of maps

Let $\alpha=(a,I)\ne\beta=(b,K)$. The count $N_f$ is symmetric in
the two maps, so let $a\le b$. Put $\delta=(b-a,K-3^{b-a}I)$ and
$w=\alpha(n)$, so that $\beta(n)=\delta(w)$. By Section 6 of the
proof of L14558, as $n$ runs over $1,\ldots,X$ with
$\alpha(n),\beta(n)>0$, the integer $w$ runs over the positive
integers at most $Y=3^aX+I$ in the class of $I$ modulo $3^a$ with
$\delta(w)>0$, up to $O(1)$ exceptions. Let $\tau$ be the time of
L14311 for the pair $w,\delta(w)$.

If $\tau<\infty$, then $T^\tau w=T^\tau\delta(w)$. The two starts
are in one component and $f(w)=f(\delta(w))$. So $N_f$ counts,
up to $O(1)$, the $w$ in the class with $\tau=\infty$ and
$f(w)\ne f(\delta(w))$.

By L14558 (f), the number of $w$ with $\tau=\infty$
is $\bigl(2L(\delta)+o(1)\bigr)\sqrt{\gamma/(\pi\log_2X)}\,X$.
By L14311 (3) on the
class, the law of $(C(w),C(\delta(w)))$ given $\tau=\infty$
tends in total variation to $\mu\otimes\mu$. The event
$f(w)\ne f(\delta(w))$ is the event that this pair of components
lies in the set $E$ of pairs with unequal values of $f$. So its
conditional probability tends to
$$
 (\mu\otimes\mu)(E)=1-\sum_c\nu(c)^2=1-s(f).
$$
Since $L(\delta)=d(\alpha,\beta)$, the product of the two
estimates is (b).

## 3. Section words

Let $f$ be not constant, so $\kappa(f)>0$.

**Distinct labels.** Let $(j,s)\ne(j',s')$ with $0\le s<3^j$ and
$0\le s'<3^{j'}$. These are different elements of $M$, so their
distance is positive by L14558 (a). By (b) the two functions
$n\mapsto f(3^jn+s)$ and $n\mapsto f(3^{j'}n+s')$ differ at a
number of $n\le X$ that tends to infinity.

**Reduction.** Let $A=2^i3^j$ with $i\ge1$ and $0\le s<A$, and
let $n\ge1$. If $s$ is even, $An+s=2\bigl((A/2)n+s/2\bigr)$ and
$f(An+s)=f((A/2)n+s/2)$. If $s$ is odd, $An+s=2m+1$ with
$m=(A/2)n+(s-1)/2$, and $T(2m+1)=3m+2=(3A/2)n+(3s+1)/2$. In both
cases the new offset is at least zero and less than the new
slope, and the function of $n\ge1$ is unchanged. After $i$ steps
the slope is a power of three. So two words with equal reduced
pairs agree at every $n\ge1$. Two words with different reduced
pairs equal two functions with distinct labels, which differ at
infinitely many $n$.

**Dimension.** Let $f$ take values in a finite set $F$ of
rational numbers, and let $V$ be the rational span of the
functions $n\mapsto f(An+s)$ on $n\ge1$. By the reduction, $V$
is the span of the functions with labels $(j,s)$. Suppose
$\dim V=r<\infty$. The evaluations at single arguments separate
the members of $V$, so $r$ of them, at $n_1,\ldots,n_r$, give an
injective map from $V$ to $\mathbb Q^r$. A member of $V$ with
values in $F$ is then determined by its $r$ values at these
arguments, so at most $|F|^r$ members of $V$ have values in $F$.
But the labelled functions are infinitely many, pairwise
different, and have values in $F$. This contradiction proves
(c).

## 4. The conjecture and the harmonic sum

**Clause (d).** If every positive integer reaches 1, then $G=1$
and every count is zero. Otherwise $G$ is not constant,
$\kappa(G)>0$ by (a), and by (b) and L14558 (a) the count for
every pair $\alpha\ne\beta$ is of exact order $X/\sqrt{\log X}$.

**Clause (e).** Since $T(2n+1)=3n+2$, the start $2n+1$ reaches 1
exactly when $3n+2$ does. Use Section 2 with $\alpha=(0,0)$ and
$\beta=(1,2)$, so $w=n$ and $d(\alpha,\beta)=L(1,2)$. Let $C_1$
be the component of 1, with $\mu(C_1)=\rho$. The starts counted
by $\mathrm{Lo}$ have $\tau=\infty$, $C(n)=C_1$ and
$C(3n+2)\ne C_1$. Under $\mu\otimes\mu$ this set of pairs has
mass $\rho(1-\rho)$. So
$$
 \mathrm{Lo}(X)=\bigl(c_0+o(1)\bigr)\frac{X}{\sqrt{\log_2X}},
 \qquad c_0=2L(1,2)\sqrt{\gamma/\pi}\,\rho(1-\rho).
$$
By partial summation,
$$
 \sum_{n\le X,\ \mathrm{counted}}\frac1n
   =\frac{\mathrm{Lo}(X)}X+\int_1^X\frac{\mathrm{Lo}(t)}{t^2}\,dt .
$$
The first term is $o(1)$. With $y=\log_2t$ we have
$dt/t=\ln2\,dy$ and
$\int_2^X dt/(t\sqrt{\log_2t})=2\ln2\,\bigl(\sqrt{\log_2X}-1\bigr)$.
The $o(1)$ in $\mathrm{Lo}$ contributes $o(\sqrt{\log_2X})$ to
the integral, since the integrand is $o(1/(t\sqrt{\log_2t}))$ as
$t$ grows and the integral of that bound diverges. Hence the sum
is $\bigl(2\ln2\,c_0+o(1)\bigr)\sqrt{\log_2X}$, which is (e).
