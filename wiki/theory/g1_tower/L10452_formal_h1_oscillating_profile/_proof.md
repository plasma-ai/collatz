---
name: theory/g1_tower/L10452_formal_h1_oscillating_profile/_proof
title: Full positional H1 and oscillating coefficient slopes
desc: Anchor scores control every future maximum; explicit cumulative even counts have two distinct normalized limits.
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Full positional H1 and oscillating coefficient slopes

Use the word in [[theory/g1_tower/L10452_formal_h1_oscillating_profile/_index|L10452]].
Start its exit series just before even block zero. With
$S_i=\sum_{j=1}^i d_j=i(i+9)/2$ and
$E_i=\sum_{j<i}r_j$, its nonzero coefficients are precisely

$$
c_{S_i}=2^{E_i}(2^{r_i}-1).                       \tag{1}
$$

Let $t_i$ be the start of odd run $i$ in the full word and
$B_i=3d_i-2t_i$. Then
$B_{i+1}-B_i=3-2(d_i+r_i)<0$ and $B_i\to-\infty$.
Every even position is strictly dominated by the next anchor, since
$3d_{i+1}>2r_i$. An odd position $s$ steps into run $i$ has score
$B_i-5s$. The later odd positions of that run have smaller scores;
among subsequent runs the largest score is $B_{i+1}$. Thus the position
is pd exactly when

$$
0\leq s<d_i,\qquad 5s\leq2(d_i+r_i)-3.
$$

All future maxima are attained, since their anchor scores tend to minus
infinity. Every pd position in run $i$ has depth at least

$$
\frac{3d_i-2r_i+3}{5}\geq\frac{2d_i+2}{5}\longrightarrow\infty.
$$

This is the full tending-pd assertion, including interior run positions.

For every $i$, $E_i\leq S_i/2$ and $r_i=O(i)=o(S_i)$.
The multiplier product at the corresponding boundaries therefore has
logarithm at least $(\log_2 3-3/2)S_i$, up to an initial constant.
The coefficient is positive because $3^2>2^3$; within each block
the even loss is only $O(i)$ bits. The product tends to infinity at
all times. Equation (1) also gives
$\log_2 c_{S_i}\leq S_i/2+O(i)$, so the positive real series at
$2/3$ converges.

The closed sum of the high choices before index $N$ is

$$
\sum_{i=0}^{N-1}\left\lfloor\frac{i+5}{2}\right\rfloor
=\left\lfloor\frac{(N+4)^2}{4}\right\rfloor-4.
$$

At the end $N=a_{j+1}=a_j^2$ of a low stage, the preceding even
count is $O(a_j^2)=O(N)$ and the new count is $O(N)$, whereas
$S_N\sim N^2/2$. Hence $E_N/S_N\to0$ along these ends.
At a high-stage end, the displayed sum contributes
$N^2/4+o(N^2)$; the preceding part is negligible. Thus
$E_N/S_N\to1/2$ along the other ends.
Since $v_2(c_{S_i})=E_i$ and
$0\leq\log_2 c_{S_i}-E_i<r_i=o(S_i)$, both slopes have these
two limit points. No fixed $W_\beta$ can hold. Nothing in this
argument produces an ordinary integer with this infinite word.
