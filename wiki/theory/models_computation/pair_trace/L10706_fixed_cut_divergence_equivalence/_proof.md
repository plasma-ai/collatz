---
name: theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_proof
desc: "Finite centers on unbounded orbits give the fixed-cut equivalence; an exact polynomial refutes one-step contraction."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_proof

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
Write $x_n=T^n(j)$, $\lambda_n=3^{o_n}/2^n$, $\theta_n=x_n/\lambda_n$,
and $w_n=\lambda_n^{1/4}$. At an odd input,

$$
\theta_{n+1}=\theta_n+\frac1{3\lambda_n}
=\theta_n\left(1+\frac1{3x_n}\right),
$$

and at an even input the center is unchanged. In particular $\theta_n(j)\ge j$.
Thus the full sum $A_n(z)$ involves only the finitely many canonical sources
$j\le z$; this is an exact support bound, not a truncation.

An unbounded deterministic orbit on positive integers never repeats. For
each finite $M$ it therefore eventually avoids $[1,M]$, so $x_n\to\infty$.
L6000 applied to all finite prefixes gives
$\sum_n1/x_n\le K$, where $K=8/(1-2^{-1/40})$.
Consequently

$$
j\le Z(j):=\lim_n\theta_n(j)\le j e^{K/3}<\infty,
\qquad \lambda_n(j)=x_n(j)/\theta_n(j)\longrightarrow\infty.       \tag{1}
$$

This uses no convergence or first-descent assumption. By contrast, a bounded
positive orbit eventually cycles. If its period has coefficient $A$ and
positive additive term $B$, its cycle value satisfies $x=Ax+B$, hence $A<1$.
There is at least one odd input in a positive cycle. It follows that
$\lambda_n\to0$ and $\theta_n\to\infty$ on every bounded orbit.

If all orbits are bounded, every one of the finitely many sources $j\le z$
leaves the cut permanently. Hence $A_n(z)$ is eventually zero, which implies
boundedness in $n$. Conversely, a divergent canonical source $m$ contributes
$\lambda_n(m)^{1/4}\to\infty$ to $A_n(Z(m))$, contradicting boundedness.
A divergent noncanonical source reaches a canonical first odd output and
gives the same contradiction. An integer cutoff above $Z(m)$ also suffices.
This proves all assertions of the equivalence.

For completeness, the canonical time is $t=v_2(m)+1$, not necessarily one
step: $6\mapsto3\mapsto5$. With $y=T^t(m)$ and $H\ge t$,

$$
\lambda_H(m)=\lambda_t(m)\lambda_{H-t}(y),\qquad
\theta_H(m)=\theta_{H-t}(y)/\lambda_t(m).
$$

Thus the same original ordinary integer is retained at every horizon.

Set $a=(3/2)^{1/4}$, $b=2^{-1/4}$, $\kappa=(a+b)/2$, and $d=(a-b)/2$.
Let $E_n,O_n$ be the old even and odd masses in the fixed mask, and $X_n$
the old odd mass that exits at the next step. No even atom exits and no atom
enters. Therefore

$$
A_{n+1}(z)=bE_n+a(O_n-X_n)
=\kappa A_n(z)+d(O_n-E_n)-aX_n.                                \tag{2}
$$

Iteration gives the exact discounted signed sum. Its boundedness is open.
At $z=44,n=6$, both masks are precisely $2,5,\ldots,41$. Put $c=3^{1/4}$
and $A_n=2^{-n/4}P_n(c)$. Direct parity evaluation gives

$$
P_6=2c+4c^2+6c^3+c^4+c^5,\qquad
P_7=c+3c^2+5c^3+4c^4+c^6.
$$

Thus $2P_7-(1+c)P_6=c^4(c-1)^2>0$, proving
$A_7(44)>\kappa A_6(44)$ with $X_6=0$. This refutes the local contraction,
not the fixed-cut time bound.

The minus cycle $5,7,10$ repeats and has coefficient $9/8$; neither the
nonrepetition argument nor the positive-center monotonicity excludes it.
For $5x+1$ the analogous fair factor is at least
$(\sqrt5/2)^{1/4}>1$. No divergent five-map orbit is assumed.
