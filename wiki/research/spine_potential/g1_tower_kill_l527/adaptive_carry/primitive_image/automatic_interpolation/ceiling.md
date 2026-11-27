---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/ceiling
desc: A finite reciprocal-sum bound transfers uniformly to every complete primitive carry image at the same original integer.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/ceiling

***

## Conditional uniform transfer

Assume one positive shortcut orbit $x_0=M$ has the finite-prefix property

$$
\sum_{s<t}\frac1{x_s}\le K\qquad\hbox{for every }t.
$$

For a divergent positive integer orbit all states are distinct. The
author-recorded L6000 supplies this property with
$K=8/(1-2^{-1/40})$ at **lower floor one**, not at floor $M$.
The [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|focused reading]]
retains its full source subject, checks that input and the transfer, and
awards no tier. The transfer below is explicit about this dependency.
It is not an independent proof of the reciprocal-sum premise.

Put $Y=M+1$ and $A_t=3^{o_t}/2^t$, where $o_t$ counts odd inputs before $t$.
Multiplying the two branches gives

$$
\frac{x_t}{MA_t}
=\prod_{\substack{s<t\\x_s\text{ odd}}}
 \left(1+\frac1{3x_s}\right)\le e^{K/3}.
$$

Therefore

$$
\Omega_t:=\frac{x_t+1}{YA_t}
=\frac{M}{M+1}\left(1+\frac1{x_t}\right)
  \prod_{\substack{s<t\\x_s\text{ odd}}}
  \left(1+\frac1{3x_s}\right)
\le \frac{2M}{M+1}e^{K/3}.
$$

Let $t_j=j+E_j$ be the zero-indexed odd times, where $E_j$ counts earlier
even steps, and set $E_{-1}=0$,
$c_j=2^{E_j}-2^{E_{j-1}}$, $f(q)=\sum c_jq^j$, $q_*=2/3$.
For $P(q)=\sum_{i=0}^n p_iq^i$ put

$$
B_P=[Pf]_{\le n},\quad
\pi_n(P)=3^n(P(q_*),B_P(q_*)),\quad
D_n(P)=\sum_{i=0}^n|p_i|2^i3^{n-i}.
$$

The complete bank $K_{n,N}$ imposes $[Pf]_k=0$ for $n<k<N$.
Define $Z_j=Y+\sum_{\ell\le j}c_\ell q_*^\ell$.
The finite identity in
[[theory/g1_tower/L3181_weighted_carry_ceiling/_index|L3181]]
is

$$
\ell_Y(\pi_n(P))
=\sum_{i=0}^n p_i2^i3^{n-i}Z_{n-i},\qquad
Z_j=\frac{x_{t_j}+1}{A_{t_j}},\quad
\ell_Y(a,b)=Ya+b.
$$

The $Z_j$ are positive and nondecreasing, so even before imposing the
kernel constraints,

$$
|\ell_Y(\pi_n(P))|
\le D_n(P)Z_n
\le C_M D_n(P),\qquad C_M=2M e^{K/3}.
$$

For an integer row with full image gcd $g>0$, its primitive image
$z=\pi_n(P)/g$ is integral and has cost $D_n(P)/g$. When
$\ell_Y(z)\ne0$ it is an ordinary nonzero integer, hence

$$
\frac{2^{v_2(\ell_Y(z))}}{D_n(P)/g}
\le \frac{|\ell_Y(\pi_n(P))|}{D_n(P)}\le C_M.
$$

Taking the optimal rational lift gives the same bound with quotient cost
$h_{n,N}(z)$; [[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184]]
uses the explicit rational-lattice hypothesis to clear that lift.
The direct bound is uniform in $n,N$, and does not need rank two.
Rank two is needed for identifying the gain supremum with evaluation width.

Thus a cofinal **unbounded** nonzero gain supplier would suffice for L527.
A positive polynomial power is unnecessary under this stronger input.
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195]]
remains a separate subpolynomial argument; it is not a stronger ceiling.

If $x_t\to\infty$, the monotone product $x_t/(MA_t)$ converges to a
finite positive number. Since $x_t/A_t$ is bounded, $A_t\to\infty$,
so $(x_t+1)/A_t$ has the same finite limit. Convergence of the even-deposit
sum is therefore automatic on this divergent integer slice under the
reciprocal premise. No additional fast-growth case hypothesis is needed.

## Zero-deposit windows

Let $0\le i_0\le i_1\le n<N$ and suppose

$$
c_\ell=0\quad(n-i_1<\ell<N-i_0).
$$

Every polynomial $P$ supported in $[i_0,i_1]$ belongs to $K_{n,N}$:
each coefficient used in $[Pf]_k$, $n<k<N$, lies in that zero interval.
All truncated values $\sum_{\ell\le n-i}c_\ell q_*^\ell$ for
$i_0\le i\le i_1$ agree. Consequently

$$
\pi_n(P)=3^nP(q_*)\bigl(1,Z_{n-i_1}-Y\bigr).
$$

This image has rank at most one. For $P\in\mathbb Z[q]$, it is zero
exactly when $(3q-2)$ divides $P$ in $\mathbb Z[q]$, by the rational-root
theorem and primitive polynomial division. Its evaluation width is at
most $Z_{n-i_1}$ by the weighted triangle inequality. This is a complete
zero-window statement; it gives no lower gain and requires no moment
positivity hypothesis. The finite evidence checks 716 qualifying rows
on actual integer prefixes.

## Original-bank charge for the interpolation forms

The separate interpolation family in [the calibration](calibration.md)
uses ordinary two-coefficient height. No equality with the carry quotient
is asserted. At a fixed-gap anchor of depth $D=d_n$, write

$$
m_n=\frac{3^S m_0+E}{2^T},\qquad
\alpha_n=-\frac{3^Dm_n}{2^g-1}.
$$

The complete original prefix gives $S,T,E$, not a restarted suffix.
A primitive local form $U\alpha_n+V$ pulls back to

$$
A=-U3^{D+S},\qquad
B=V(2^g-1)2^T-U3^DE
$$

in the original odd bank. Since $M=2^{d_0}m_0-1$, its original-seed
pair is $(A,A+2^{d_0}B)$. Divide its full coefficient gcd $g_0$.
The original valuation is the local valuation plus $T+d_0-v_2(g_0)$.

A nonzero ordinary primitive form $aM+b$ always satisfies
$2^{v_2(aM+b)}\le(M+1)(|a|+|b|)$. Thus a successful unbounded
ordinary-height surplus would suffice without embedding this family in
$K_{n,N}$. No such unbounded family is supplied for the automatic word.

## Controls and integrality

Every equation uses the same original positive integer $M$.
Two-adic seeds, arbitrary real trajectories, and independent finite
realizers do not give the reciprocal premise on one integer orbit.
A repeated cycle violates the distinct-prefix condition needed by L6000.

The signed coordinate is $y=(a-2)x+\eta$; odd inputs multiply it by
$a/2$ and even inputs send it to $(y+\eta)/2$.
The minus map has negative deposits, and the five-map uses $y=3x+1$.
L6000's counting comparison has no threshold between $1/2$ and
$\log_5 2$. The exact cycle controls and the preserved seed-seven zero
are specified in [the automatic account](automatic.md). No control
root is discarded by a change of coordinates.
