---
name: theory/g2_divergence/L10278_fixed_window_pair_collapse/_proof
title: Proof of fresh pair quality collapses in fixed postburst windows
desc: Complete author argument with original-height costs and the precise scope of the obstruction.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:14:25Z
---

# Proof of fresh pair quality collapses in fixed postburst windows

This is the complete author-recorded argument for [[theory/g2_divergence/L10278_fixed_window_pair_collapse/_index|L10278]].

We use [[theory/g2_divergence/L4913_original_pair_content/_index|L4913's full pair content]].

## A fixed word and a uniform nonzero bound

Choose $m_0\equiv6\pmod{16}$, $m_0\ge3H+6$.
For $n=2^m-1$, write the actual rows from time $m-1$ as
$$
F_{m-1+t}=3^{m-1+q_t}(z+1)+2^{m-1}b_t,\qquad
2^tX_{m-1+t}=2\cdot3^{m-1+q_t}+b_t.             \tag{1}
$$
At $t=0$, $q_0=0,b_0=-1$. An odd step sends
$(q_t,b_t)$ to $(q_t+1,3b_t+2^t)$; an even step leaves them unchanged. Induction gives
$|b_t|\le2\cdot3^t-2^t<2\cdot3^t\le2\cdot3^H$:
the initial bound is equality, an odd step preserves the stronger bound
because $3(2\cdot3^t-2^t)+2^t=2\cdot3^{t+1}-2^{t+1}$,
and an even step also preserves it since that bound increases with $t$.
Initially freeze the word at $m=m_0$, with these $q_t,b_t$.

For a pair in this word with $O=q_j-q_i>0$, set
$$
\alpha=2^{d_+}3^{q_i}-2^{d_-}3^{q_j},\qquad
\beta=2^{d_+}b_i-2^{d_-}b_j.
$$
The raw row and evaluation are
$$
A=3^{m-1}\alpha,\quad
B=A+2^{m-1}\beta,\quad
E=2^{m-1}\bigl(2\cdot3^{m-1}\alpha+\beta\bigr).    \tag{2}
$$
Always $\alpha\ne0$. Put $B_H=\max_{t\le H}|b_t|$.
For $a=2^{d_+},b=2^{d_-}$, one of $a,b$ is one, and
$$
\frac{a+b}{|a-3^Ob|}\le3^O+2.
$$
If $d\ge0$, the nonzero integer denominator and
$a+b\le|a-3^O|+3^O+1$ prove this. If $d<0$, the ratio is
$(1+b)/(3^Ob-1)\le1$. Therefore
$$
|\beta/\alpha|\le B_H(3^H+2).                    \tag{3}
$$
Our choice of $m_0$ ensures
$2\cdot3^{m_0-1}>2\cdot3^H(3^H+2)>B_H(3^H+2)$.
Thus every evaluation in (2) is nonzero at the base exponent, for every weight.

## Freeze the parity word and every possible valuation spike

Let $e_i=v_2(X_{m_0-1+t_i})$.
For a pair, the only weight at which the two dyadic summands of $E$ have equal valuation is
$$
d_c=t_j-t_i+e_j-e_i.
$$
At every other weight,
$$
v_2(E/2^{m_0-1})\le\max(t_i+e_i,t_j+e_j).
$$
Define $V$ to be the maximum of all the $t_i+e_i$ and the valuations of the finitely many nonzero normalized evaluations in (2) at their critical weights $d_c$. Set
$$
R=\max(H+1,V+1,6),\qquad K=\max(4,R-2).
$$
For $m=m_0+\ell2^K$, $\ell\ge0$,
$$
3^{m-1}\equiv3^{m_0-1}\pmod{2^{K+2}},
$$
because $v_2(3^{2^K}-1)=K+2$; the congruence also holds for every multiple of $2^K$. The valuation identity follows by successively factoring
$3^{2^{a+1}}-1=(3^{2^a}-1)(3^{2^a}+1)$, whose second factor has valuation one for $a\ge1$, starting from $v_2(3^4-1)=4$.

The initial state $2\cdot3^{m-1}-1$ is congruent to its base value modulo $2^{K+3}$, which determines at least the first $H$ parities. Hence the frozen word, and therefore its $q_t,b_t$, persist. Equation (1), reduced modulo $2^R$, preserves every $t_i+e_i<R$, so the $e_i$ persist as well. Each critical normalized evaluation from (2) also persists modulo $2^R$, with valuation at most $V<R$. Thus its valuation is unchanged. Away from the unchanged critical weight, the unequal-valuation bound still applies. We conclude, simultaneously for every pair and every weight,
$$
v_2(E)\le m-1+V.                                 \tag{4}
$$
The nonzero conclusion at every lifted exponent also follows directly from (3).

## Primitive height and source floor

If $\beta=0$, (2) gives $A=B\ne0$, so the primitive row is
$\pm(1,1)$ and its quality is $2^{m-1}$.

If $\beta\ne0$, the ternary valuation of $A$ is $s_i=m-1+q_i$.
Since $B-A=2^{m-1}\beta$, truncation gives
$\rho=\min(s_i,v_3(\beta))$; consequently $3^\rho\le|\beta|$.
The intervening deposits depend only on the frozen word, not on $m$.
Let $C_{\max}\ge1$ be their maximum. L4913 gives
$\gamma\le C_{\max}$.
Together with $|A|+|B|\ge3^{m-1}|\alpha|$, (3)--(4) imply
$$
Q\le
2^V B_H(3^H+2)C_{\max}\,(2/3)^{m-1}.
$$
This proves the stated conclusion with the explicit positive constant
$C_H=2^V B_H(3^H+2)C_{\max}$.

The initial odd run increases. Thereafter each step is at least a halving, so throughout the window
$$
X_{m-1+t}\ge\frac{2\cdot3^{m-1}-1}{2^H}>2^m-1
\quad(0\le t\le H),
$$
at our choice of $m_0$, and the inequality strengthens with $m$. This proves the full prefix floor.

Restricting the proven all-pair statement to full-pd cuts preserves it, without asserting that particular cuts are full pd throughout the family. Each source is an ordinary positive integer, but it changes with $m$. The proposition therefore blocks a uniform bounded-window renewal rule from these local data; it is not an obstruction to unbounded reselection on one divergent H2 original.
