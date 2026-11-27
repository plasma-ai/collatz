---
name: theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_proof
desc: "Summation by parts pays positive marked variation and retains the fixed-source conditional consumer."
tags: []
sources: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:00:00Z
---

# theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_proof

***

This proves the
[[theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_index|conditional consumer]].
All marked means are formed from the actual root tree of L7795 before
taking a positive part.

## Tail-weighted variation

Put $c=3^{1/4}$, $z=(c-1)/(c+1)$ and
$d_{n,k}=M_{n,k+1}-M_{n,k}$. Equation (1) of
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_proof|the marking identity]]
and finite summation by parts give

$$
 H_n(c):=\frac{P_n(c)}{(1+c)^n}
 =M_{n,0}+\sum_{k=0}^{n-1}\Pr\{Z>k\}d_{n,k},
 \qquad Z\sim{\rm Bin}(n,z).                         \tag{1}
$$

Since $(4/3)^4>3$, $c<4/3$ and $z<1/7$.
Couple Bernoulli variables of parameters $z$ and $1/7$ by the same uniform
variables; their sums are ordered pointwise. Thus
$\Pr\{Z>k\}\le\tau_{n,k}$.
Discard negative increments only after their complete marked averages:

$$
 H_n(c)\le M_{n,0}+V_n.
$$

The positive loss of L7795 gives
$M_{n,0}\le f(2,3)+n\delta/2$ without any two-time loss estimate.
The normalization $w_n=\kappa^nH_n(c)/3$ proves the first assertion.

The rational bounds

$$
 (841/1000)^4>1/2,\qquad (1107/1000)^4>3/2
$$

give $\kappa<(841+1107)/2000=487/500=:\rho<1$.
If $\rho^nV_n\le C$, then

$$
 w_n\le \frac{\kappa^n}{3}[f(2,3)+n\delta/2]
          +\frac C3(\kappa/\rho)^n ,
$$

which is uniformly bounded above. A polynomial bound on $V_n$ would be
a stronger sufficient estimate. Neither is assumed proved.

## Positional form

For $i\in\{0,\ldots,n-1\}$ choose a uniform $k$-subset of the other
positions, force those positions odd, and average all remaining free bits.
Let $D_{n,k,i}$ be the difference when position $i$ is set odd rather
than even.

Equivalently, choose a uniform $k$-subset and then a uniform additional
position outside it. The terminal mean with that position still fair is
$M_{n,k}$; the mean with it forced odd is $M_{n,k+1}$.
The difference is one half the odd-minus-even mean. By double counting,
the additional position is uniform over all $n$ positions and the
other marked subset is uniform over its complement. Hence

$$
 d_{n,k}=\frac1{2n}\sum_iD_{n,k,i}.
$$

Taking the positive part after this average gives
$(d_{n,k})_+\le(2n)^{-1}\sum_i(D_{n,k,i})_+$.
Multiplying by the nonnegative $\tau$ and summing proves $V_n\le W_n$.

## Fixed-source consequence and its premise

Use L7778's notation $\beta=2^{-5/4}<1$,
$\gamma=3(3/2)^{1/4}/2$ and its scalar feedback variable $\bar P_n$.
That exact identity says

$$
 \bar P_0=0,\qquad \bar P_{n+1}=\beta\bar P_n+w_n,
$$

$$
 B_n:=\sum_{1\le m<2^n}\frac{\lambda_n(m)^{1/4}}{\theta_n(m)}
 =\gamma\bar P_n+
 \frac{(3/2)^{1/4}\log3}{2}n\kappa^{n-1}+\varepsilon_n,
 \qquad 0\le\varepsilon_n\le\kappa^n.                \tag{2}
$$

The middle term is zero when $n=0$.
If $w_n\le C$, positivity of $\beta$ gives
$\bar P_n\le\max(C,0)/(1-\beta)$. Since $\kappa<1$, (2) bounds $B_n$.

Finally assume the distinct-prefix bound of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 at its recorded standing]].
On a divergent positive integer orbit the states are distinct; L6000
bounds its increasing carry $\theta_n(m)$ above by a finite positive
constant depending on $m$. Thus $\lambda_n(m)\to\infty$ and its individual
positive term $\lambda_n(m)^{1/4}/\theta_n(m)$ tends to infinity.
The same fixed $m$ lies in $[1,2^n)$ for every sufficiently large $n$,
contradicting boundedness of $B_n$.

This proves the stated qualified implication to L529. It is not a proof
of L6000, the variation hypothesis or exclusion of positive cycles.
