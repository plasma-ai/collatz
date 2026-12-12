---
name: theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_proof
desc: |
  Invert the gap lists and apply the stopped count comparison.
  A Gaussian upper tail allows integration over the larger
  starting values. Off-cycle predecessors give the lower
  bound for the contribution of each cycle near zero.
tags: []
sources: []
created: 2026-12-12T09:35:41Z
updated: 2026-12-12T09:35:41Z
---

# theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_proof

[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_index|..]]

***

Use the notation of the statement. Let $T(2x)=x$ and
$T(2x+1)=3x+2$. Write $J_n(x)$ for the number of odd
departures in the first $n$ steps of $T$. For odd $x$ put
$g(x)=v_2(3x+1)$, so $Sx=T^{g(x)}x$. The time of the
$m$th complete return to odd states is
$G_m(x)=\sum_{i=0}^{m-1}g(S^i x)$.

## 1. The odd clock

Before imposing the interval, the pairs are in bijection
with positive odd $x$ having $G_m(x)\le8m$. Given $x$ use
its gaps in reverse order.
Indeed the congruence gives integrality at each inverse
step and an integral inverse of a positive odd integer using
a positive gap $a$ gives a positive odd integer $(2^a y-1)/3$.
Since $y$ is odd, $a$ is exactly the gap at that integer.
Reduction modulo three first makes this division exact.
Subtract the first gap term and multiply by $2^a/3$ to
get the congruence for the shorter list. Iterating gives
the inverse. We have
$$
 y=S^m x,\qquad y-U=\beta x,\qquad H_m=G_m(x).
$$
Use the variable
$$
      Z_m(x)=\frac{G_m(x)\ln2-m\ln3-\ln x}{\sqrt m}.
$$
For uniform odd $x$ through $X$ with
$\ln X=\ell m+w\sqrt m+o(\sqrt m)$, we claim that at $t>0$
$$
           \Pr(Z_m(x)\ge t)\ \longrightarrow\
                 \sum_C\delta_C\Phi((-w-h_Ct)/c).                \tag{3}
$$
The same holds on $(aX,X]$ for fixed $0<a<1$ by subtraction.

Apply the count process (2) of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790]]. Write $b=\log_2 X$,
$\theta=\log_2 3$, $\gamma=1-\theta/2$, $\sigma=\theta/(2\gamma)$
and $N=b/\gamma$. Use the proof there at real $b$ and
$\lfloor X\rfloor$ inputs. Section 1 of that proof takes
real log heights and rounds the corresponding population
down, so the stopped comparison applies. It suffices to use
$n=2m+(w+t)\sqrt m/\ln2+o(\sqrt m)$ and ask for $J_n\le m$
since $G_m\ge n$ iff $J_n\le m$ on odd starts. Indeed
$\ln x-\ln X=o_{\Pr}(\sqrt m)$, so use upper and lower
thresholds at $t\pm\epsilon$, then send $\epsilon$ to zero.
First use unrestricted starts in the count law. To pass to
odd starts, subtract the even half, on which the problem
is the unrestricted count at $b-1,n-1$. The same limiting
law applies, with no effect of this bounded change.

The observation time is $n=N+\sigma s\sqrt N+o(\sqrt N)$
and the threshold on $(2J_n-n)/\sqrt N$ is $D+o(1)$, where
$$
        \sigma s=(w+t)/c-\sqrt2\,w/\ell,\qquad D=-(w+t)/c .
$$
Thus $s=(t/\sigma-w)/c$ and $D<s$ since $t>0$. On an escaping
component the limiting curve is at least $s$. Indeed the
limiting function $h_A$ in L13790 satisfies $h_A(u)\ge u$
for $u\ge0$ by Section 4 there. On cycle $C$ it is
$Z+(1-a_C)(s-Z)_+$, with $Z$ a standard normal independent
of the component, $p_C$ the odd fraction of its shortcut
period and $a_C=(1-\theta p_C)/\gamma>0$. The event is
$Z\le s+(D-s)/a_C=(-w-h_Ct)/c$ by
$d_C=(1/p_C-\theta)\ln2$. There is no atom at the threshold. The limit is the same
on every extraction, proving (3).

## 2. Starts through twice the width

The cutoff holds automatically for $x\le2Q$ for large $m$.
Indeed $3x+1\le4x$ gives
$$
             1\le T^{8m}x\le 2^{-8m}x4^{J_{8m}(x)}.
$$
Thus $J_{8m}(x)>m$ whenever $x<2^{6m}$. This includes
all starts up to $\exp(\ell m+O(\sqrt m))$ for large $m$.

On the negative side the condition is exactly $x<Q$ and
$u<\beta(Q-x)$. On the positive side for $x<Q$ it is
$u<\beta x$. Thus both have the limit (1) from these
starts, using (3) after dropping a vanishing relative
neighborhood of each endpoint. On $Q<x\le2Q$ the negative
side vanishes and the positive side costs $o(1)$: off a
small neighborhood of $Q$ it requires $Z_m(x)=t+O(1/\sqrt m)$,
and (3) has no atom there. These statements also give
convergence against bounded test functions with compact
support in $(0,\infty)$ by domination.

## 3. Larger starts

For $x>2Q$ the positive condition in $t$ is precisely
$$
 Z_m(x)<t<Z_m(x)+\frac1{\sqrt m}\ln\frac{x}{x-Q}.
$$
For a continuous compactly supported test $\phi$ in
$(0,\infty)$, extended by zero, its main contribution is
$$
 \frac2{\sqrt m}\sum_{x>2Q,\ x\ {\rm odd}}
           \frac1x\,\phi(Z_m(x)).                              \tag{4}
$$
For now keep $G_m\le8m$. The log expansion costs
$O(\|\phi\|_\infty Q\sum_{x>2Q}x^{-2}/\sqrt m)=o(1)$.
Uniform continuity replaces the test by its left endpoint
value on bounded ranges of $w=(\ln x-\ell m)/\sqrt m$.
We give a tail bound below. On any such bounded range,
the clock cutoff in (4) is automatic by Section 2.
Split into shells of fixed logarithmic length one. By (3),
partial summation within each shell, and a Riemann sum in
$w$, the limit for $v<w<M$ is
$$
    \int_v^M \sum_C\delta_C
     \int_0^\infty \phi(t)\frac{h_C}{c}
         \phi_0((w+h_Ct)/c)\,dt\,dw
$$
where $\phi_0$ is the standard normal density. To justify the
uniform shell estimate, any sequence of violating shells has
a subsequence on which $w$ converges. Apply (3) on that
subsequence and approximate $1/x$ by constants on finitely
many relative subintervals. The two partial shells cost
$O(m^{-1/2})$. The moving lower limit caused by the
$o(\sqrt m)$ in $\ln Q$ costs $o(1)$ as well.

Here is a uniform upper tail. The cutoff and positive support
bound $\ln x\le 8m\ln2+O(1)$. On a shell of log length one
with lower endpoint $X=e^{\ell m+w\sqrt m}$, $w\ge M\ge1$,
only $Z_m>0$ is relevant for large $m$, since the support
is bounded away from zero. Such an odd $x$ has
$$
   J_n(x)\le m,\qquad n=\lfloor 2m+w\sqrt m/\ln2\rfloor.
$$
The fraction in the shell is $O(e^{-c_1w^2}+m^{-3})$ for
some absolute $c_1>0$. Use (3) in the proof of L13790 on the full interval through
$eX$ with stopping height $m^{1/4}$.
Up to time $n$ the mean fair log height is bounded below
by $\theta w\sqrt m/(2\ln2)+O(1)$. By the maximal exponential
bound for the centered fair walk the chance of stopping by
then is $O(e^{-c_1 w^2})$ since $n=O(m)$. Without a stop
the fair height at time $n$ is $O(m)$ and the count
comparison costs $O(m^{1/4})$ in the threshold,
except with probability $O(m^{-3})$. The ordinary binomial
tail gives the same exponential bound. Restricting to the
shell and odd starts costs a bounded factor. There are
$O(m)$ possible shells, each with total normalized width
$O(m^{-1/2})$, so the polynomial error sums to $O(m^{-5/2})$.
The tail of
the normalized integrals in (4) is therefore bounded by an
integrable Gaussian tail plus $o(1)$, uniformly also before
replacing the test by its left endpoint.

Let $M\to\infty$. The integral in $w$ gives $h_C B_C(t)$.
Adding (1) proves (2). The limiting measure has no atoms
on $(0,\infty)$, so the formula holds on compact intervals
there as well.

## 4. The consequences of the two limits

By [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]],
every positive cycle has positive basin density, and
a single exception to full convergence gives $\rho<1$
where $\rho$ is the density reaching 1. All odd sites on
a cycle are prime to three, since $S$ always gives a unit.
For $C=\{1\}$ we have $h_C=1$, while for any other cycle
$h_C\ge\ell/\ln(10/9)>2$. Thus at $v=-t$ the right side
of (1) is at least
$$
          \frac12+(1-\rho)\left(\frac12-\Phi(-t/c)\right).
$$
Under full convergence it equals $1/2$ at that point.

The series in (2) converges locally uniformly for $t>0$,
since on compact intervals there the factors $h_C B_C(t)$
are bounded by Gaussian decay and $\sum_C\delta_C\le1$.
Every term after the constant from a cycle other than 1
is positive and strictly decreasing. It remains to justify
the criterion near zero, where monotone convergence gives
$$
       F_v(0+)=1+\Phi(-v/c)\sum_C\delta_C(h_C-1).
$$
For each $y\in C$ choose a positive odd unit $z_y$ outside
$C$ with $Sz_y=y$ and $z_y\le 2^6 y$. Indeed exactly three
of $1\le a\le6$ have $2^a y\equiv1\bmod3$, and of the
three numbers $(2^a y-1)/3$ exactly one is divisible by
three since 4 has order three modulo nine. At most one of
the other two lies on the cycle. Orbits visiting the chosen
$z_y$ for different $y$ are disjoint as sets of starts,
since the next return enters $C$. Apply L13782 at each
$z_y$ with no residue prescribed. This gives
$$
 \delta_C\gg\sum_{y\in C}1/y\ge3|C|d_C .
$$
The constant is absolute, and the argument uses only finitely
many targets at a time. Thus $\delta_C(h_C-1)\gg |C|$
for each extra cycle. This gives the stated finiteness test,
including the interval version by monotonicity.
