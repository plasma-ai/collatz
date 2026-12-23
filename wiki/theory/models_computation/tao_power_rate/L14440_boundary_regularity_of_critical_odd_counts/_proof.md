---
name: theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_proof
desc: |
  Disjoint visitors give a lower bound on each basin density.
  The resulting frequency gaps isolate a term of an absolutely
  convergent series. Transfer to the two boundary rays and
  identify the smoothed ratio with a normalized derivative.
tags: []
sources: []
created: 2026-12-23T03:05:52Z
updated: 2026-12-23T03:05:52Z
---

# theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_index|L14440]].
We first relate the weight of a Gaussian to the period of any
cycle contributing to it. We use the real limits of L13790 and
L14364 and the first-visit bound of L13782. All analytic extensions
below apply to the limits.

## 1. Cycle weights and separation

For each positive cycle $C$ write $n_C$ for its least shortcut
period, $k_C$ for its number of odd sites, $p_C=k_C/n_C$ and
$\delta_C$ for the natural density of its basin. Multiplying
the ratios of successive states on one lap gives
$$
 n_C-\theta k_C
   =\sum_{\substack{y\in C\\ y\ {\rm odd}}}
                    \log_2(1+1/(3y))>0.                         \tag{1}
$$
Indeed every cycle has an odd site. Also $n_C\le2k_C$, since
$2^{n_C}$ is the product of $3+1/y\le4$ over the odd sites.
Group equal fractions into distinct values $p_j$ and put
$$
 w_j=\sum_{p_C=p_j}\delta_C,\qquad
 \lambda_j=\frac{\gamma}{1-\theta p_j}\ge1,\qquad
 \mu_j=\lambda_j^2 .
$$
By [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790 (1)]],
with $\Phi$ the standard normal distribution function,
$$
 F(z)=\sum_j w_j\Phi(-\lambda_j z)\qquad(z>0).                   \tag{2}
$$
The disjoint basins give $\sum_j w_j\le1$.

We give the predecessor argument of
[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_proof|L13791, Section 4]]
in shortcut notation. Let $S$ send an odd number to the odd part
of three times that number plus one. Each odd $y$ on $C$ is prime
to three since it is in the image of $S$. Among $1\le a\le6$,
three exponents give $2^a y\equiv1\pmod3$. Exactly one of the
three gives $2^a y\equiv1\pmod9$ since $4$ has order three
modulo nine. Of the other two odd predecessors $(2^a y-1)/3$,
at most one lies on $C$. Choose one outside $C$ and call it
$z_y$. It is prime to three, $z_y\le64y$ and $Sz_y=y$.

An odd start visiting $z_y$ cannot visit any other selected
predecessor, since its next odd return enters $C$. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with no residue prescribed, for all sufficiently large $X$ at
least a constant times $X/z_y$ odd starts below $X$ visit $z_y$.
Sum over the finitely many odd sites of this cycle before taking
$X\to\infty$. By (1) and $\ln(1+u)\le u$ for $u\ge0$,
$$
 \delta_C\gg \sum_{\substack{y\in C\\y\ {\rm odd}}}1/y
     \gg n_C-\theta k_C=\gamma n_C/\lambda_j\quad(p_C=p_j).     \tag{3}
$$
The constants are absolute. Only finitely many cycles have scale
$\lambda_j$ below any fixed bound, since each then has a uniform
positive lower bound on its density.

If there are finitely many cycles, (2) extends to an entire
function by integrating the entire Gaussian density. For the
separation argument suppose there are infinitely many cycles.
Order the distinct scales increasingly and choose a period $n_j$
at each scale. Then
$n_j\to\infty$ since there are only finitely many fractions of
bounded denominator, and $w_j\lambda_j\gg n_j$ by (3).
For $j\ne k$ this gives
$$
 |\lambda_j-\lambda_k|
 =\frac{\theta}{\gamma}\lambda_j\lambda_k|p_j-p_k|
 \ge \frac{\theta}{\gamma}\frac{\lambda_j\lambda_k}{n_j n_k}
 \gg \frac1{w_j w_k}.                                          \tag{4}
$$

## 2. A trace on the imaginary axis

Include zero among the frequencies used to measure separation.
Set
$$
 2g_j=\min\bigl(\mu_j,\min_{k\ne j}|\mu_j-\mu_k|\bigr).
$$
The key estimate is
$$
                  g_j w_j/\lambda_j\longrightarrow\infty .    \tag{5}
$$
If $2g_j\ge\mu_j/2$, the expression is at least
$w_j\lambda_j/4\gg n_j$. Otherwise a nearest neighbor satisfies
$\mu_k>\mu_j/2$. Factoring the difference of squares and using
(4) gives $g_jw_j/\lambda_j\gg1/w_k$. Here $k\to\infty$ since
$\mu_j\to\infty$, and $w_k\to0$ by summability.

The series
$$
 U(s)=\sum_j \frac{w_j}{\lambda_j} e^{-\mu_j s}
$$
converges absolutely and uniformly on $\Re s\ge0$.
Suppose at some fixed real $t$ there is a bound
$|U(i(t+h))-U(it)|\le C|h|$ for sufficiently small real $h$.
Since $U$ is bounded we can increase $C$ to cover all real $h$.
Take a Schwartz function $\psi$ whose Fourier transform
$\widehat\psi(\xi)=\int_{\mathbb R}\psi(v)e^{-i\xi v}\,dv$
is smooth, supported in $(-1,1)$ and equal to one at zero.
Termwise integration gives
$$
 \int_{\mathbb R}\psi(v)e^{i\mu_j v/g_j}
       \bigl(U(i(t+v/g_j))-U(it)\bigr)\,dv
       =\frac{w_j}{\lambda_j}e^{-i\mu_j t}.                    \tag{6}
$$
Every other term evaluates the transform at
$(\mu_k-\mu_j)/g_j$ of modulus at least two. The subtraction
evaluates it at $-\mu_j/g_j$, also outside the support. The
integral has modulus at most $C\int |v\psi(v)|\,dv/g_j$.
This contradicts (5) at every proposed $t$.

## 3. Transfer to the rays

For any number of cycles let $\phi(z)=e^{-z^2/2}/\sqrt{2\pi}$
and put
$$
 G(s)=\sum_j w_j\lambda_j e^{-\mu_j s}.
$$
This series converges normally on $\Re s>0$, since for every
$\eta>0$ the function $u e^{-\eta u^2}$ is bounded on $u\ge1$.
Thus $U'=-G$ inside the half-plane, with the same definition
of $U$ for a finite sum. The same bound justifies
differentiation of (2) on compact positive real intervals, giving
$F'(z)=-\phi(0)G(z^2/2)$. Integration from $z=1$ in the simply
connected sector $|\arg z|<\pi/4$ gives the holomorphic extension.

Use the square root with positive real part. Inside the right
half-plane the chain rule gives
$$
 \frac{d}{ds}\left(F(\sqrt{2s})-\phi(0)\frac{U(s)}{\sqrt{2s}}\right)
             =\phi(0)U(s)(2s)^{-3/2}.
$$
At any $it\ne0$ choose a disk centered there of radius less than
$|t|$. The derivative is bounded in its open right half. This
half disk is convex, so the difference in parentheses extends
Lipschitz continuously to its closure. Continuity of $U$ now
gives the asserted continuous trace of $F$.

On the axis $s=it$ the radial coordinate of $\sqrt{2s}$ is
$\sqrt{2|t|}$. Away from zero this change of parameter and its
inverse are locally Lipschitz, as are the nonzero square root
factor and its reciprocal. A pointwise Lipschitz bound on the
ray would therefore give one for $U$ at $it$. In the infinite
case this contradicts Section 2. A holomorphic continuation
across that point would give such a bound.

## 4. A smoothed local count

For the second experiment in the statement use
[[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364 (2)]].
Its scale is
$$
 a_C=\frac{n_C\ln2-k_C\ln3}{\gamma n_C\ln2}
     =\frac{1-\theta p_C}{\gamma}=\lambda_j^{-1}
            \quad(p_C=p_j).
$$
For fixed real $z>0$ the ratio therefore tends to
$$
 R(z)=\sum_j w_j\lambda_j e^{-(\lambda_j^2-1)z^2/2}
     =e^{z^2/2}G(z^2/2)=-\frac{F'(z)}{\phi(z)} .
$$
The right side is holomorphic on the sector by Section 3 and
entire for a finite mixture. This identifies the extension
without applying the integer count limit at complex arguments.

Suppose $R$ is bounded inside the sector in some disk centered
on either open ray. Shrink the disk to avoid zero and the other
ray. The identity $F'=-\phi R$ bounds $F'$ on the intersection,
which is convex. Integrating on segments and taking boundary
values would give a Lipschitz bound on that part of the ray.
In the infinite case this contradicts Section 3. Thus every
such disk contains interior values of arbitrarily large modulus.
