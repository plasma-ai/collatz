---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/residual_life
desc: |
  Conditional time to first coefficient failure after a surviving prefix:
  an exact residue-count law, phase limits, and a critical exponential
  moment. High-excess residue cylinders obstruct uniform individual bounds.
tags: []
sources: []
created: 2026-09-15T09:55:00Z
updated: 2026-09-15T09:55:00Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/residual_life

***

Use the irrational slope $\beta\in(1/2,1)$ and the counts of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]].
Here the letters are independent fair bits. Put

$$
S_j=a_j-\beta j,\qquad
\tau=\min\{j\ge1:S_j<0\},\qquad
\rho=r/2\in(0,1),\qquad t_k=\{\beta k\}.
$$

Irrationality excludes a zero positive-length height. Since
$\mathbb P(\tau>n)=N_\beta(n)/2^n\to0$, the failure time is
almost surely finite. Condition on $\tau>k$, for $k\ge1$, and
write $L_k=\tau-k\in\{1,2,\ldots\}$ for the remaining time.
All results on this page are author-recorded.

## Exact conditional law and uniform order

Counting extensions of every surviving prefix gives

$$
\boxed{\displaystyle
\mathbb P(L_k>\ell\mid\tau>k)
=\frac{N_\beta(k+\ell)}{2^\ell N_\beta(k)},
\qquad k\ge1,\ \ell\ge0.}                                \tag{1}
$$

For fixed $k$ the notation $L_k$ below always uses this conditional
law. The sharp order immediately supplies constants $0<c<C<\infty$
such that

$$
c\left(\frac{k}{k+\ell}\right)^{3/2}\rho^\ell
\le\mathbb P(L_k>\ell)
\le C\left(\frac{k}{k+\ell}\right)^{3/2}\rho^\ell.         \tag{2}
$$

At $\beta=\log_3 2$, the [effective bounds](effective_bounds.md)
allow $c=1/512$ and $C=512$, for all displayed $k,\ell$.
This retains both regimes: a geometrically decaying remaining time
when $k$ is large compared with $\ell$, and the additional
$(k+\ell)^{-3/2}$ correction at a fixed conditioning length.

## A complete phase-dependent law

For every $0\le t<1$ and integer $\ell\ge0$, define

$$
T_\ell(t)=\rho^\ell\frac{\Phi_N(t+\beta\ell)}{\Phi_N(t)},
\qquad
p_\ell(t)=T_{\ell-1}(t)-T_\ell(t)\quad(\ell\ge1).        \tag{3}
$$

The periodic profile uses its specified right-continuous values.
For every phase, $T_0=1$, the sequence $T_\ell$ decreases to zero,
and the $p_\ell$ are nonnegative probabilities summing to one.
Moreover, for each fixed $0<x<1/\rho$, there is a finite $C_x$ with

$$
\boxed{\displaystyle
\sum_{\ell\ge1}x^\ell
\left|\mathbb P(L_k=\ell)-p_\ell(t_k)\right|
\le\frac{C_x}{\sqrt k},\qquad k\ge1.}                    \tag{4}
$$

Thus the result controls the whole distribution, including a
subcritical exponential weight on its error.

Here is the direct proof. Write
$A_n=n^{3/2}N_\beta(n)/r^n=\Phi_N(t_n)+O(n^{-1/2})$.
The $A_n$ and $\Phi_N$ are uniformly bounded above and away from zero.
Substituting into (1), and using
$0\le1-(1+u)^{-3/2}\le\min(1,3u/2)$, gives

$$
\left|\mathbb P(L_k>\ell)-T_\ell(t_k)\right|
\le C_0\rho^\ell
\left(k^{-1/2}+\min(1,\ell/k)\right).                    \tag{5}
$$

This bound is uniform in $\ell\ge0$. To check that (3) defines a
law also at phases not equal to an observation phase, approach any
$t$ from the right along the dense orbit $t_k$, with $k\to\infty$.
Right continuity and (5) pass monotonicity of each finite collection
of tails to the limit. Their uniform bound $T_\ell(t)\le C_1\rho^\ell$
then proves convergence to zero. Subtract adjacent tails in (5)
and sum their errors with $x^\ell$. The geometric series and its
first moment converge when $x\rho<1$, proving (4).

### The crossing-weight description

The [exact phase transfer](phase_transfer.md) describes the same law
by the weight at its first failure. Put

$$
\lambda=1/\beta,\quad R=r^{1/\beta},\quad
\chi=\rho^{1/\beta},\quad\delta=1-t,\quad
\ell_j(t)=\lceil\lambda(\delta+j)\rceil,\qquad j\ge0,
$$

and set

$$
\omega_j(t)=
\frac{R^{\delta+j-1}2^{-\ell_j(t)}}{\beta^{3/2}\Phi_N(t)}
\Phi_W\bigl(\lambda(\delta+j-1)-\bigr).                   \tag{6}
$$

These are strictly positive probabilities summing to one by the
phase-transfer theorem. They satisfy $\omega_j(t)=\Theta(\chi^j)$
uniformly in phase. Consecutive $\ell_j$ differ by one or two, so
their possible failure lengths remain explicit.

For the finite conditional law let
$J_k=a_\tau-\nu(k)$, where $\nu(k)=\lfloor\beta k\rfloor+1$.
The first-crossing bijection gives exactly

$$
\mathbb P(J_k=j)
=\frac{2^{k-\lceil\lambda(\nu(k)+j)\rceil}
W_\beta(\nu(k)+j-1)}{N_\beta(k)},\qquad j\ge0.           \tag{7}
$$

On that event $L_k=\ell_j(t_k)$. For every $0<x<1/\chi$,

$$
\sum_{j\ge0}x^j
\left|\mathbb P(J_k=j)-\omega_j(t_k)\right|
=O_x(k^{-1/2}).                                           \tag{8}
$$

Indeed the normalized form of (7) is the summand in the finite
phase transform, divided by $A_k$. Its ratio and weight-profile
errors have size $O(k^{-1/2}+(j+1)/k)$ times $\chi^j$.
At the actual weight phase $\lambda d$, changing $\Phi_W$ to its
left limit removes just its jump
$\beta(2\pi v)^{-1/2}W_\beta(d)/R^d=O(d^{-3/2})$.
This smaller error is uniformly summable as well. These estimates
apply for $k\ge2$; (2) absorbs the finite remaining conditioning
length into the constant.

For all phases the two descriptions agree:

$$
T_\ell(t)=\sum_{j:\ell_j(t)>\ell}\omega_j(t).              \tag{9}
$$

One can pass the finite identity through (5) and (8) at common
continuity points and then take right limits. This passage also
holds at crossing resets: the ceiling is left-continuous in
$\delta$, so $\ell_j(t)$ and the summands use the correct right
limits in $t$. Uniform geometric tails justify the infinite sum.
This is why both one-sided conventions in (6) matter.

### The terminal-height mixture

There is a second exact interface to the earlier endpoint theorem. Let
$B_\ell(y)$ be the probability that fair future letters, started at
height $y$, stay strictly positive through $\ell$ steps, with
$B_0(y)=1$. If $\pi_e(t)$ is the complete excess law in
[renewal_profiles.md](renewal_profiles.md), then

$$
T_\ell(t)=\sum_{e\ge0}\pi_e(t)B_\ell(1-t+e),
\qquad0\le t<1,\quad\ell\ge0.                            \tag{9a}
$$

For a finite conditioning length, partition its surviving prefixes by
$E_k=a_k-\nu(k)$. The continuation probability depends only on the
resulting height, giving the exact same mixture with
$\mathbb P(E_k=e)$ in place of $\pi_e(t_k)$.
The endpoint total-variation estimate and $0\le B_\ell\le1$ pass
to the displayed mixture at actual observation phases. Equation (5)
identifies its limit. For every fixed $\ell$, $B_\ell(y)$ is
left-continuous in $y$: a strict path is lost at a boundary equality.
Consequently the mixture is right-continuous in $t$, as are the
renewal probabilities. The geometric excess tail makes the sum uniform,
so density and right limits prove (9a) at every phase.

Truncation after $e=h-1$ has absolute error at most
$\sum_{e\ge h}\pi_e(t)=O((1+h)q^h)$, uniformly in $t$ and
$\ell$, where $q=(1-\beta)/\beta$. This is a finite approximation
with a controlled absolute error. Since $T_\ell(t)$ itself decays
geometrically, a fixed truncation does not provide a uniform relative
error over unbounded continuation horizons.

## The critical exponential moment

Every phase law in (3) has $T_\ell(t)=\Theta(\rho^\ell)$
uniformly in phase. Its exponential moments are finite for
$0<x<1/\rho$ and infinite for $x\ge1/\rho$.
The finite-conditioning law has a different boundary behavior:

$$
\mathbb E[\rho^{-L_k}]<\infty,\qquad
\mathbb E[\rho^{-L_k}]=\Theta(k),                         \tag{10}
$$

while $\mathbb E[x^{L_k}]=\infty$ for every $x>1/\rho$.
These claims follow already from (2) and the tail identity

$$
\mathbb E[x^L]=1+(x-1)\sum_{\ell\ge0}x^\ell\mathbb P(L>\ell)
\quad(x>1),                                               \tag{11}
$$

under monotone summation. At $x=1/\rho$, the sum in (2) is
comparable to $\sum_{\ell\ge0}(k/(k+\ell))^{3/2}=\Theta(k)$.
For a larger $x$, even its summands fail to tend to zero.

There is also an exact phase prefactor. Put
$c_n=N_\beta(n)/r^n$, $C_N=\sum_{n\ge0}c_n$, and let

$$
\overline\Phi_N=\int_0^1\Phi_N(t)\,dt
=\frac{g C_N}{\log(\beta/(1-\beta))}.
$$

This is the [proved Cesaro constant](fluctuations.md). Equations
(1) and (11) give the exact identity

$$
\mathbb E[\rho^{-L_k}]
=1+(\rho^{-1}-1)\frac{\sum_{n\ge k}c_n}{c_k}.             \tag{12}
$$

The Cesaro limit of $A_n=n^{3/2}c_n$ implies

$$
\sum_{n\ge k}c_n
=2\overline\Phi_N k^{-1/2}+o(k^{-1/2}).                   \tag{13}
$$

For completeness, let $B_m=\sum_{n\le m}(A_n-\overline\Phi_N)=o(m)$.
Summation by parts bounds the tail with coefficients
$A_n-\overline\Phi_N$ by a constant times
$\sup_{m\ge k-1}|B_m|/(m+1)$ times $k^{-1/2}$.
This is $o(k^{-1/2})$; the constant part uses
$\sum_{n\ge k}n^{-3/2}=2k^{-1/2}+O(k^{-3/2})$.
Substitute (13) into (12), using the uniformly positive denominator:

$$
\boxed{\displaystyle
\frac{\mathbb E[\rho^{-L_k}]}k
=\frac{2(\rho^{-1}-1)\overline\Phi_N}{\Phi_N(t_k)}+o(1).} \tag{14}
$$

No quantitative rate for this last Cesaro-tail error is asserted.
The critical finite moment and its divergence in the limiting law
explain the strict inequality in the weighted convergence range (4).

## Arithmetic meaning and a failure of uniformity

Now specialize to $\beta=\log_3 2$ and any odd integer offset $b$.
The [affine/residue realization theorem](arithmetic.md) identifies every
length-$k$ word with one residue

$$
n\equiv-bC(w)3^{-a_k}\pmod{2^k},\qquad
T_{3,b}^k(n)=\frac{3^{a_k}n+bC(w)}{2^k}.
$$

Among residues modulo $2^{k+\ell}$, exactly
$2^\ell N_3(k)$ have a surviving first $k$ letters and exactly
$N_3(k+\ell)$ also survive through $k+\ell$. Therefore (1) is
the exact fraction for a uniformly sampled member of that finite
residue set. Each class has positive integer representatives. This
interpretation uses no uniform distribution over all positive integers.

There is also a bound within a specified residue cylinder. If its
surviving prefix $w$ has height $y=a_k-\beta k$, let $A_w(\ell)$
be the number of its $2^\ell$ extensions that still survive. The
[two-height bound in the positive-walk toolkit](positive_walk_toolkit.md)
gives, with $\theta=\log(\beta/(1-\beta))$,

$$
\frac{A_w(\ell)}{2^\ell}
\le\min\{1,C_\beta(1+y)e^{\theta y}\ell^{-3/2}\rho^\ell\},
\qquad\ell\ge1.                                          \tag{15}
$$

This is uniform over all prefixes with height at most a specified $Y$,
with constant $C_\beta(1+Y)e^{\theta Y}$. For each fixed height,
the lower bound from a zero start gives the same sharp order.
Thus a bounded-height restriction restores a uniform continuation
estimate. It still counts possible residue lifts, rather than deciding
which lift belongs to a fixed integer.

The averaging over surviving prefixes is essential. Fix a horizon
$\ell\ge1$ and choose $k$ so that

$$
(1-\beta)k>\beta\ell.
$$

The all-ones prefix has height $(1-\beta)k$. Even an all-zero
continuation stays positive for the next $\ell$ steps. Thus every
one of its $2^\ell$ residue lifts survives that horizon. In particular,
the supremum of the conditional continuation probability over individual
surviving residue cylinders is one for all sufficiently large $k$.
No bound tending to zero with $\ell$, uniformly over those cylinders
and all $k$, follows from the aggregate estimate (2); this construction
refutes such a bound directly.

For this prefix the residue is $n\equiv-b\pmod{2^k}$.
At $b=+1$ its least positive representative is $2^k-1$; at
$b=-1$ it is the positive fixed point 1. The exact
[positive 3n-1 cycle controls](arithmetic.md) remain additional tests
of any proposed all-orbits consequence. Multiplication by odd $b$
permutes the residues, so all the averaged laws above are sign-independent.

Finally, coefficient failure is not actual descent for $3n+1$.
The latter still requires the exact threshold
$n>C(w)/(2^j-3^{a_j})$ at a first coefficient failure of length $j$.
The sharp laws locate and count the coefficient event; they supply
neither the carry nor compatibility with one fixed positive integer
through all lengths. The separate L328-based descent-count consequence
and its scope remain those of [arithmetic.md](arithmetic.md).

The common finite evidence verifies the conditional residue fractions,
crossing weights, terminal remainders and high-excess cylinder control
by exact arithmetic. The infinite distributions, moment domains and
phase asymptotics rest on the arguments above.
