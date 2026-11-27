---
name: theory/g1_tower/L3499_critical_word_integer_exclusion/_proof
title: Critical depth-shift words have no positive integer realizer — proof
desc: |
  An elementary count of distinct divisible orbit values excludes every parity-rounded critical depth shift.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Critical depth-shift words have no positive integer realizer — proof

Let $\delta_j=aS_j-E_j\in[0,2)$. Then
$g_j=ad_j+\delta_j-\delta_{j+1}$, so $g_j>0$ since $4a>2$,
and its parity is odd. Also $d_{j+1}-d_j\in\{0,1\}$ and $d_j\to\infty$.
At the start $t_j=S_j+E_j$ of an odd run, its depth is $d_j$.
The scores $3d_j-2t_j$ strictly decrease, because consecutive start times
are separated by $d_j+g_j\ge5$. Scores decrease by five within an odd run.
Every even-step position is dominated by the next run start, since

$$
3d_{j+1}-2g_j>(3-2a)d_j-4>0.
$$

Thus a remaining odd-run depth $u$ is present-dominated precisely when
$5u\ge3d_{j+1}-2g_j$. In particular every such depth exceeds
$((3-2a)d_j-4)/5$, which tends to infinity. The run starts are
present-dominated. Their times grow at least linearly while $d_j=O(\log j)$,
so all discounted future maxima are finite and attained. This proves H1.

For the literal word series put $A_j=2^{S_j+E_j}/3^{S_j}$ and
$F_j=\sum_{n\le S_j}f_n(2/3)^n$. Then $1/4<A_j\le1$, $F_0=0$, and

$$
F_j-F_{j-1}=A_j(1-2^{-g_{j-1}})<1,\qquad 0\le F_j\le j.
$$

Suppose one positive integer realizes the infinite tape, with $N=x_0+1$.
The [[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|finite orbit identity]] yields
$y_j=x_{t_j}+1=(N+F_j)/A_j<4(N+j)$. Every $y_j$ is a positive multiple
of $16$, since its exact depth $d_j$ is at least four.

The $y_j$ are distinct: any repetition of an integer orbit state makes
its future eventually periodic, with bounded depths, contradicting the
cofinal present-dominated depths just proved. Among the first $J$ anchors
the largest of these distinct multiples is at least $16J$, whereas it is
strictly less than $4(N+J-1)$. Hence $N>3J+1$ for every $J$, a contradiction.

This is an exclusion of a specified class of formal H1 words, including
the bounded-truncation example of L3497. It asserts no occurrence of that
class in an arbitrary H1 orbit. Its use of positivity and distinctness does
not exclude cycles of the minus map or general multiplier-five orbits.
