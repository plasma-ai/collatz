---
name: theory/models_computation/pair_trace/L10707_mandatory_even_window_bank/_proof
desc: "Exact odd-run arithmetic yields bounded shifts, monotone fixed-cut banks and the activation equivalence."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10707_mandatory_even_window_bank/_proof

Use the positive shortcut map and the notation $x_n,\lambda_n,\theta_n,w_n$
of the statement, with $w_n=\lambda_n^{1/4}$ and $\lambda_0=1$.
For fixed $z$ set $y_n=\lambda_nz-x_n$. With $\epsilon_n=x_n\bmod2$,

$$
y_{n+1}=\frac{3^{\epsilon_n}y_n-\epsilon_n}{2},\qquad
\frac{x_{n+1}+1}{\lambda_{n+1}}-\frac{x_n+1}{\lambda_n}
=\frac{1-\epsilon_n}{\lambda_n}.                               \tag{1}
$$

The atom survives exactly when $y_n\ge0$. On $0\le y_n<1$, its gap
$g_n=(x_n+1)/\lambda_n-z=(1-y_n)/\lambda_n$ is positive and nondecreasing.
The bank $g_n^{-1/4}$ dominates $w_n$ and does not increase before exit.
This simple region is insufficient: at $z=44,n=6$ source $41$ has slack $97/16$.

For an ordinary positive integer $x$, its next $r=v_2(x+1)$ inputs are odd,
followed by one even input. Indeed
$T^r(x)=3^r(x+1)/2^r-1$ is even. Applying that even step gives the positive
integer $V(x)$ in the statement. This proves that every finite iteration
defining $\phi_K$ is legitimate. An infinite all-odd tail would require
arbitrarily high powers of two to divide one fixed positive integer $x+1$.

Induction in $K$ proves $1\le\phi_K\le2^K$ and strict increase in $K$.
For the upper bound use $(2/3)^r\le1$; for strictness subtract two successive
recurrences, whose multiplier is positive. If $x$ is odd, $r$ drops by one
after applying $T$, while $V(x)$ is unchanged. Therefore for all $K\ge0$,

$$
\frac{1+2\phi_K(Tx)}3=\phi_K(x).                               \tag{2}
$$

For even $x$ and $K\ge1$,

$$
\phi_K(x)=2\phi_{K-1}(x/2),\qquad
2\phi_K(x/2)-\phi_K(x)=2(\phi_K-\phi_{K-1})(x/2)>0.             \tag{3}
$$

For $K=0$ the difference in (3) is 1. Equations (2)-(3) give the asserted
monotonicity of $\rho_{K,n}=(x_n+\phi_K(x_n))/\lambda_n$.
When $g_{K,n}=\rho_{K,n}-z>0$ and the atom survives,

$$
0<\lambda_n g_{K,n}=\phi_K(x_n)-y_n\le2^K.
$$

Thus $Q_{K,n}=2^{K/4}g_{K,n}^{-1/4}\ge w_n$ and $Q_{K,n}$ is nonincreasing.
Equivalently, subtract the killed mass
$w_n\mathbf1_{\theta_n\le z}$ from $Q$ to obtain a nonnegative bank $P$.
At exit set $Q=P=0$; the killed mass then vanishes too.
The factor $2^{K/4}$ is essential for this uniform
domination; it cannot be omitted when $\phi_K-y>1$.

Let $\tau_K$ be the time just after the $K$-th even input, with $\tau_0=0$.
Every positive integer orbit has infinitely many even inputs, by the all-odd
argument above. Iterating (1) or the defining odd-run recurrence gives

$$
\phi_K(j)=1+\sum_{\substack{k<\tau_K\\x_k\text{ even}}}\frac1{\lambda_k}
=\theta_{\tau_K}(j)-j+\frac1{\lambda_{\tau_K}(j)}.              \tag{4}
$$

If $j+\phi_K(j)>z$, the initial gap is positive. Perpetual survival would
bound $\lambda_n$ by the bank. But a positive integer orbit has infinitely
many odd inputs (otherwise it is halved forever), and each odd input then
increases $\theta_n$ by at least a fixed positive amount. This contradicts
$\theta_n\le z$. Conversely, if $\theta_L>z$, choose $\tau_K\ge L$.
Monotonicity of $(x_n+1)/\lambda_n$ and (4) give $j+\phi_K(j)>z$.
This proves the activation equivalence without a divergence premise.

If $\theta_n\to Z<\infty$ and $\lambda_n\to\infty$, equation (4) gives
$\phi_K(j)\uparrow Z-j$. The same statement applied to the orbit at any
later time shows that none of these banks activates at a cutoff $z\ge Z$.
Thus increasing $K$ is not an unconditional termination argument.

For moving $z_n$, the gap instead satisfies

$$
g_{K,n+1}-g_{K,n}=\rho_{K,n+1}-\rho_{K,n}-(z_{n+1}-z_n).         \tag{5}
$$

The query debit must be retained. At anchor $m=2,n=21,K=0$, its gap decreases
from $2097152/59049$ to $4194304/177147$. Companion $41$ enters the mask
while its gap changes from $4194304/531441$ to $-167772160/43046721$.
At the anchor itself the $K=0$ bank is exactly its weight, not a payment
that cancels that weight's growth.

For $j=2^H-1,z=j+1$, the first $H$ odd steps have slack exactly 1.
The next even step gives slack $1/2$ and the simple bank has fourth power
$(3/2)^H$. Already $\phi_1(j)=1+(2/3)^H$ supplies a positive initial gap,
with reciprocal gap $(3/2)^H$. This is a source-dependent deposit, not a
translation-uniform bound.

The minus map fails (2): along $5\mapsto7$,
$[-1+2\phi_1(7)]/3-\phi_1(5)=-92/81$.
The cycle $5,7,10$ is therefore not covered. For $5x+1$, the fair factor
exceeds 1 and the odd-run identity used here is not the same identity.
All phase and window data in this proof belong to the same ordinary integer;
no Haar-typical or changing finite realizer is used in a time inequality.
