---
name: theory/g2_divergence/L9333_pointwise_transport_variation/_proof
title: "Pointwise transport variation — proof"
desc: "An exact multiplicative balance, reciprocal summability, and convexity give finite total logarithmic variation and a sublinear count of nonexact edges."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Pointwise transport variation — proof

***

Use the notation of [[theory/g2_divergence/L9333_pointwise_transport_variation/_index|L9333]].
Write $y_s=T^s(m)$, $X_t=x_t+1$, $Y_s=y_s+1$, and
$\beta_t=b_t+1-a_t$. Then $Y_{s_t}=a_tX_t+\beta_t$.
The minimum slope is positive and the offsets are bounded, so
$y_{s_t}\to\infty$. Consequently $s_t\to\infty$ and the entire
ordinary output orbit diverges. Indeed, infinitely many visits to a bounded
set would repeat a state and make the orbit eventually periodic.

Put $P_x(t)=3^{O_x(t)}/2^t$ and $H_x(t)=X_t/P_x(t)$, and similarly for
the output. An odd input step leaves $H_x$ unchanged; an even step adds
$1/P_x(t)$. Equivalently its multiplicative increment is $1+1/X_t$ at
an even step and one at an odd step. Define

$$
G^x_t=\begin{cases}1+1/X_t,&x_t\text{ even},\\1,&x_t\text{ odd},\end{cases}
\quad
G^y_t=\prod_{\substack{s_t\le j<s_{t+1}\\y_j\text{ even}}}(1+1/Y_j),
\quad \eta_t=\frac{Y_{s_t}}{a_tX_t}>0.
$$

Direct division of the two endpoint evolutions gives the exact identity

$$
R_t=\frac{G^x_t\eta_{t+1}}{G^y_t\eta_t},\qquad
\log R_t=\log G^x_t-\log G^y_t+
\log\eta_{t+1}-\log\eta_t. \tag{1}
$$

Every interior output state is present in this product, even on a long
edge. The identity also holds when $k_t=0$, with an empty output product.

By [[theory/spine_potential/L683_garcia_tal_floor/_index|L683's reciprocal-sum conclusion]],
$\sum_t1/X_t$ and $\sum_s1/Y_s$ converge. The disjoint output intervals
and $0\le\log(1+u)\le u$ give finite sums for both nonnegative deposit
terms in (1). Moreover $\eta_t=1+\beta_t/(a_tX_t)$, so on a tail
$|\log\eta_t|\le C/X_t$. Taking absolute values in (1) and summing
proves $\sum_t|\log R_t|<\infty$.

The same product argument makes $H_x,H_y$ converge to finite positive
limits $K_x,K_y$. The normalized label satisfies

$$
\sigma_t=\frac{a_tP_x(t)}{P_y(s_t)}
=\frac{H_y(s_t)}{H_x(t)\eta_t}\longrightarrow\frac{K_y}{K_x},
\qquad \frac{\sigma_{t+1}}{\sigma_t}=\frac1{R_t}.
$$

Thus (1) bounds the total logarithmic variation of the label, a stronger
statement than convergence alone. It does not construct the label's actual
integer incidences.

If slope ratios are $2,3$-units, write
$R_t=2^{p_t}3^{r_t}$. The finite slope bank and $0\le q_t\le k_t$
give $|p_t|+|r_t|\le C(k_t+2)$. When $r_t\ne0$,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's irrationality measure]]
applied after division by $|r_t|$ gives

$$
|\log R_t|\ge c(k_t+2)^{-\kappa},\qquad \kappa=133/10,
\quad R_t\ne1. \tag{2}
$$

When $r_t=0$, the nonzero integer $p_t$ gives a constant lower bound;
adjusting $c$ includes this case. Thus
$\sum_{R_t\ne1}(k_t+2)^{-\kappa}<\infty$.

Assume $s_t=O(t+1)$. Let $b$ count the nonexact edges in $[J,N)$.
Convexity yields

$$
\frac{b^{\kappa+1}}{[C(N+1)]^\kappa}
\le\sum_{\substack{J\le t<N\\R_t\ne1}}(k_t+2)^{-\kappa},
$$

since the sum of their $k_t+2$ is at most $C(N+1)$. Divide by $N^\kappa$,
take the upper limit as $N\to\infty$, and then let $J\to\infty$.
This proves $B(N)=o(N^{\kappa/(\kappa+1)})=o(N^{133/143})$.
Without the linear-clock assumption the same inequality involves
$s_N-s_0+2N$, not a bound in $N$ alone.

For clarity, $R_t=1$ makes the associated actual edge an affine branch
identity: its two slopes agree, and agreement at the actual input then
forces agreement of the constants. This fact does not bound $k_t$ at a
nonexact edge. Infinitely many nontrivial units can have summable logarithms:
take a sufficiently sparse subsequence of continued-fraction approximants to
$\log_2 3$. Placing the corresponding long advances at sufficiently late
input times is consistent with a linear cumulative clock. This is an
arithmetic clock example, not an ordinary affine bridge.

For $(qx+c)/2$, the shifted coordinate is $x+h$ with $h=c/(q-2)$.
The local identity replaces $1/X$ by $h/X$. On tails with positive shifted
values and summable reciprocal values its absolute-variation argument still
works. No reciprocal-sum theorem for the signed or quinary controls is
assumed. The positive ternary premise here is the specifically consumed L683,
not a distinction supplied by the algebra.
