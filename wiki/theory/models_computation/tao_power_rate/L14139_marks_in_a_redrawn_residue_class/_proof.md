---
name: theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_proof
desc: |
  Weight each ordered pair by the reciprocal class size.
  Sum the large shifts by the uniform translate law, control
  the diagonal exactly and recover the vector law by polarization.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_proof

***

We prove the [residue law](_index.md) using the pair sum
`shifts_and_residues_pairs` of
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
We derive the moving interval estimate there directly from
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|the uniform shift law L14137]].

## 1. Sampling weights

Let $I=[X,2X)\cap\mathbb Z$, $L=|I|=X+O(1)$ and
$m(u)=\#\{v\in I:v\equiv u\pmod Q\}$. The natural laws and
means exist by `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The defects of a vector lie in the finite union of the defects
of its entries, and $f^2$ can change only where $f$ does.
Subtracting prefix sums gives the same limits on $I$.

Write $g=f-d(f)$ on the positive integers and set $g=0$
elsewhere. This is a mark of mean zero. Given the observed
residue, both draws are independent and uniform on its class.
Thus the required mean square equals
$$
 \mathbb E[g(x)g(x')]
 =\sum_{\substack{u\in I,\ t\in\mathbb Z\\ u+tQ\in I}}
                \frac{g(u)g(u+tQ)}{L\,m(u)} .
$$
For $t=0$ the weights in each occupied class sum to $1/L$.
Consecutive integers occupy $\min(Q,L)$ classes, so the total
diagonal weight is $w_Q=\min(1,Q/L)$.

## 2. Uniform bounds on subintervals

Fix $0<\epsilon<1$. For every consecutive subinterval $K$
of $I$ and every integer $\epsilon L\le h\le L$ we have
uniformly
$$
 \sum_{u\in K}g(u)g(u+h)=o(L),\qquad
 \sum_{u\in K}g(u)^2=|K|\operatorname{Var}_d(f)+o(L).
$$
For the first bound write $K$ by differencing prefixes
$1\le u<tX$, $1\le t\le2$, using the original real endpoints
at the ends of $I$. Fix $J\ge1$. Each prefix is the union of
the integer samples $[Y,2Y)$ for $Y=tX/2^j$, $1\le j\le J$,
and a remainder below $tX/2^J$. On these samples
$$
          (\epsilon/2)Y\le h\le 2^{J+1}Y
$$
for large $X$, since $X/2^J\le Y\le X$ and $|L-X|\le1$.
Apply L14137 to the one-entry vector $g$ and the bounded
product test. Its independent limit has mean zero. The
resulting $o(Y)$ sum is uniform since the smallest possible
$Y$ tends to infinity and both shift constants are fixed.
The remainder costs $O_f(2^{-J}X)$. Let $X$ grow and then
$J$ grow. The second bound follows by subtracting prefix
sums of $g^2$ at endpoints comparable to $X$. Both errors
are measured against $L$, even if $K$ contains one site.

## 3. All moduli

Take any sequence of $X\to\infty$ and integers $Q\ge1$.
Pass to a subsequence where $Q/L$ has a limit in $[0,\infty]$.

If $Q/L\to0$, replace every pair weight by $Q/L^2$.
Since $m(u)=L/Q+O(1)$ the sum of the absolute weight
errors is
$$
             \frac1L\sum_{u\in I}|1-Qm(u)/L|=O(Q/L).
$$
The terms with $|t|Q\le\epsilon L$ now cost
$O_f(\epsilon+Q/L)$, including the diagonal. For each
of the other $O(L/Q)$ shifts, take the smaller site first.
Its range is an interval in $I$. Section 2 bounds each sum
by $o(L)$ uniformly, giving $o(1)$ after weighting.
Let $\epsilon$ decrease. The whole mean square tends to zero,
as does $w_Q$.

If $Q/L$ stays bounded below by a positive constant, only
boundedly many shifts occur. Since $m(u)$ counts those
translates $I-tQ$ containing $u$, their endpoints split $I$
into boundedly many intervals of constant class size.
Every nonzero shift has absolute size at least $\epsilon L$
for some fixed $\epsilon>0$. Its contribution on each
piece is $o(1)$ by Section 2 and $1/(Lm(u))\le1/L$.
On the diagonal the second bound there gives
$w_Q\operatorname{Var}_d(f)+o(1)$ after summation.
This includes $Q\ge L$.

Every sequence admits such a subsequence. A sequence with
error bounded away from zero would contradict these bounds,
so the estimate with $w_Q$ is uniform in $Q$.

## 4. Recovering the joint law

Use the polarization in `erased_digits_joint_law` in
`paper/parts/p02_two_starts/erased_digits.tex`.
The pair is exchangeable with uniform marginals on $I$,
and the weight $w_Q$ is the same for every mark. Since
$\mathbb E f(x)=d(f)+o(1)$,
$$
 \begin{aligned}
 \operatorname{Cov}(f(x),f(x'))
   &=\mathbb E[g(x)g(x')]-(\mathbb E f(x)-d(f))^2\\
   &=w_Q\operatorname{Var}_d(f)+o(1).
 \end{aligned}
$$

For a vector value $s$ let $p_s$ be the indicator of that
value on the positive integers, zero elsewhere. Each $p_s$
and each $p_s+p_t$ is a mark with defects in the same finite
union. Subtract the covariance formulas for $p_s$ and $p_t$
from that for their sum. The two cross terms coincide by
exchangeability, and $d(p_sp_t)=1_{\{s=t\}}\mu(s)$. Therefore
$$
 \mathbb E[p_s(x)p_t(x')]
 =w_Q1_{\{s=t\}}\mu(s)+(1-w_Q)\mu(s)\mu(t)+o(1)
$$
uniformly in $Q$ for each fixed $s,t$. Sum over a finite square
whose coordinate set has $\mu$-mass at least $1-\epsilon$.
Both laws give its complement mass at most $2\epsilon+o(1)$
by the marginal limits. Let $\epsilon$ decrease to obtain
total variation convergence to the stated mixture with $w_Q$.

Finally $|w_Q-\min(1,Q/X)|\le |L-X|/\min(L,X)$ by splitting
at the two cutoffs. This is $O(1/X)$ uniformly in $Q$, and
changing the mixture weight costs at most this much in total
variation. The same replacement proves the mean square formula.
