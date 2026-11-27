---
name: theory/g1_tower/coherent_carry/L12615_linear_phase_obstruction/_proof
desc: Resonant rational binary patterns force nonpositive phase coefficients, while Mersenne sources force the opposite payment sign.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12615_linear_phase_obstruction/_proof

***

Put $V_j(x)=V(3^j(x+1)-1)$ and $d=v_2(x+1)$. For odd $x$,
the virtual integer at phase $j+1$ ends in exactly $d$ ones.
Halving its value minus one shortens that run by one, so

$$
V_j(Tx)=V_{j+1}(x)-d. \tag{1}
$$

Fix $k\ge1$ and let $b$ tend to infinity through multiples of
$2\cdot3^{k-1}$. The congruence $3^k\mid2^b-1$ follows inductively
from $2^2\equiv1\pmod3$: cubing $1+3^kz$ gives 1 modulo $3^{k+1}$.
The positive odd integers

$$
x_{b,k}=\frac{2(2^b-1)}{3^k}-1
$$

have depth 1. For each fixed $j<k$, the virtual argument has the
periodic binary digits of a fixed rational with denominator
$3^{k-j}$, apart from bounded endpoint changes. That period contains
both digits, so its one-runs have bounded length and $V_j(x)=O_k(b)$.
For fixed $j\ge k$ the exact formula

$$
3^j(x+1)-1=3^{j-k}2^{b+1}-(2\cdot3^{j-k}+1)
$$

has a one-run of length $b-O_j(1)$, while the remaining high and low
blocks have bounded size. Therefore
$V_j(x)=b^2/2+O_j(b)$. The bitlength upper bound gives
$V_j(x)/b^2=O_k((1+j)^2)$ uniformly in $b$, permitting dominated
convergence against the assumed absolute weighted sum.
Using (1),

$$
\lim_b\frac{\sum_j a_j(V_j(Tx_{b,k})-V_j(x_{b,k}))}{b^2}
=\frac{a_{k-1}}2.
$$

Adjacent actual bitlengths differ by at most one. The quadratic and
linear height contributions vanish after division by $b^2$, as does
the proposed constant right side. Thus every $a_j\le0$.
Write $A=\sum_j a_j\le0$.

Now take $x=2^B-1$. Exact binary concatenation gives

$$
V_j(x)=\frac{B(B+1)}2+V(3^j-1),
$$

$$
V_j(Tx)-V_j(x)=-B+V(3^{j+1}-1)-V(3^j-1).
$$

The absolute weighted moment makes all remaining sums finite and
independent of $B$. Nonnegativity of $\Phi(x)$ as $B\to\infty$
requires $\alpha+A/2\ge0$. Since $B(Tx)=B+1$, dividing the claimed
step inequality by $B$ requires $2\alpha-A\le-1$. But
$2\alpha-A\ge-2A\ge0$, a contradiction.
