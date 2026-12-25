---
name: theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_proof
desc: |
  Split the first gap at one, bound binary entropy by the square
  root of a product and isolate the mixed terms before taking
  fractional powers.
tags: []
sources: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_proof

***

For [[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|L15046]], all integrals use Haar
probability $m$ on $\mathbb Z_3$. Write $g=g_1$ and
$H_n=H(g\mid Y_n)$, retaining the full gap, even when several
gaps give the same residue action.

## A binary entropy estimate

The density $R_n$ is the conditional mean of $R_{n+1}$ on
residue classes modulo $3^n$. Thus $D_n$ and $M_n(p)$ for
$p\ge1$ increase by Jensen. Given $g$, the residue $Y_n$ is
an injective image of the independent tail residue at level
$n-1$, via $x\mapsto(1+3x)/2^g$. The chain rule and
$H(g)=2\ln2$ give
$$
 D_n-D_{n-1}=\ln3-H(Y_n)+H(Y_{n-1})=H_n-\ln(4/3).
$$
The $H_n$ decrease. Conditional probabilities of each gap
converge almost surely to those given $Y$. For $h(t)=-t\ln t$
with $h(0)=0$, Jensen bounds the expected sum of $h$ over
posterior probabilities for $g>G$ by
$(G+2)2^{-G}\ln2$, also at the limit. This proves the asserted
entropy limit. In particular $H(g\mid Y)=\ln(4/3)$ if $D_n=o(n)$.

Write $b_l$ for the joint density at depth $n$ with $g=l$.
Explicitly,
$$
 b_l(y)=3\,2^{-l} R_{n-1}((2^l y-1)/3)
 \mathbf1_{\{2^l y\equiv1\bmod3\}},
$$
taking the value zero off the indicated domain.
Each inverse argument is Haar distributed conditional on that
domain. Hence $\int\sum_l b_l^2=M_{n-1}(2)$. Put $B=\sum_{h>1}b_h$.
As $b_l(y)=2^{1-l}b_1(2^{l-1}y)$, the same scaling takes $B$
to the tail after $l$. Therefore
$$
 \Delta_n=2\sum_{l<h}\int b_l b_h=\tfrac83\int b_1 B.
$$
Conditional on $g>1$, the pair $(g-1,2Y_n)$ has the original
law of $(g,Y_n)$. The chain rule splitting at $g=1$ gives
$H_n=2H(\mathbf1_{\{g=1\}}\mid Y_n)$.

Binary entropy obeys
$h(t)+h(1-t)\le2\ln2\sqrt{t(1-t)}$.
Indeed the derivative of its ratio to $\sqrt{t(1-t)}$ has
the sign of $(1-t)\ln(1-t)-t\ln t$, concave on $[0,1/2]$
and zero at both ends. Apply symmetry. For $n\ge2$ the support
of $b_1$ has mass at most $2/9$, since $R_{n-1}$ vanishes on
multiples of three. Consequently
$$
 \ln(4/3)\le H_n\le4\ln2\int\sqrt{b_1B}
 \le4\ln2\sqrt{(2/9)(3/8)\Delta_n}.
$$
For $n=1$ the two nonzero densities are 1 and 2 on the
two unit classes, so $\Delta_1=2/3$.

## A comparison at one depth

For $1<p<2$ put $q=p/2$. Then
$\int\sum_l b_l^p=f(p)M_{n-1}(p)$.
The function $\ln f$ is strictly convex and vanishes at 1
and 2, so $f(p)<1$. With $U=2\sum_{l<h} b_l b_h$, subadditivity
of the power $q$ and Jensen give
$$
 (1-f(p))M_{n-1}(p)
 \le M_n(p)-f(p)M_{n-1}(p)
 \le\int U^q\le\Delta_n^q .
$$
Take lower limits and use
$\liminf\Delta_n\le\liminf M_n(2)/n$ by averaging.
The $L^p$ martingale convergence theorem then applies if the
latter is finite, and $D_n\le\ln M_n(p)/(p-1)$ by Jensen under
$R_n\,dm$. This proves the additional entropy conclusion.

## Keeping finitely many shifts

Write $c_j(r)=\int R_j(x)R_j(\phi_r x)\,dm(x)$. Only pairs
$h=l+2r$, $r\ge1$, have common support. Substituting
$x=(2^l y-1)/3$ there makes the second argument $\phi_r x$.
Summing first over $l$ gives the exact identity
$$
 \Delta_{j+1}=2\sum_{r\ge1}4^{-r}c_j(r).
$$
All terms are nonnegative, so $c_j(r)\le4^r\Delta_{j+1}/2$.
Also $\Delta_{j+1}=\|R_{j+1}-R_j\|_2^2$ by orthogonality
of the martingale differences.

Instead, split the square into individual terms before using
subadditivity. The mixed terms in the bound for $M_{j+1}(p)$
contribute at most
$$
 2^q f(p)\sum_{r\ge1}2^{-pr}\int
 (R_j(x)R_j(\phi_r x))^q\,dm(x).
$$
For $r\le k$ the integral is at most $c_j(r)^q$ by Jensen.
For $r>k$ it is at most $M_j(p)$ by Cauchy-Schwarz and Haar
invariance. Thus for $C=\sup_{j,1\le r\le k}c_j(r)$,
$$
 M_{j+1}(p)\le
 \theta M_j(p)+\frac{2^q f(p)}{2^p-1}C^q,\qquad
 \theta=f(p)\left(1+\frac{2^{q-pk}}{2^p-1}\right).
$$
The [[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/evidence/_index|interval check]] gives $\theta<1$
at $(p,k)=(1.92,3),(1.99,5)$. Iterate at the endpoint and
use nesting on a probability space for the smaller powers.
