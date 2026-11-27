---
name: theory/g2_divergence/L4560_finite_source_completion_descent/_proof
title: "Finite sources, cofinal clocks and the completion minimum"
desc: "Complete extraction proof and the finite certificate tools."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Finite sources, cofinal clocks and the completion minimum

***

## Completion and its proper sublevels

Write $z_t=x_t+1$ and $P_t=3^{O_t}/2^t$. Direct calculation gives

$$
K_n(t+1)-K_n(t)=
\begin{cases}
0,&x_t\text{ odd},\\
1/P_t,&x_t\text{ even}.
\end{cases}
\tag{1}
$$

In particular $K_n(t)\ge n+1$. The separate identity

$$
\frac{x_t}{P_t}
=n\prod_{\substack{i<t\\x_i\ {\rm odd}}}
\left(1+\frac1{3x_i}\right)
\tag{2}
$$

and L683's reciprocal-sum conclusion give a finite positive limit
$\kappa(n)$ on every divergent ordinary positive source. Since
$x_t\longrightarrow\infty$, this also gives $P_t\longrightarrow\infty$.
Thus $K_n(t)\longrightarrow\kappa(n)\ge n+1$. This application retains
L683's author-recorded standing and its stated kernel/fidelity limitations;
no formal-H2 completion premise is used.

Let $\mathcal S$ be the class of divergent ordinary positive H2 sources.
If $n_0\in\mathcal S$, the set
$\{m\in\mathcal S:\kappa(m)\le\kappa(n_0)\}$ is nonempty and finite,
since $m+1\le\kappa(n_0)$. Its minimum of $\kappa$ is a global
minimum over $\mathcal S$. This is integer local finiteness, not
compactness of a real or two-adic source space. No computation of
$\kappa$ is needed. The exact shift law is

$$
\kappa(T^t n)=P_n(t)\kappa(n).
\tag{3}
$$

Tail invariance of $\mathcal S$ therefore makes every prefix multiplier
of a minimizing source at least one. The minimum-completion idea also
appears for one tail-equivalence class in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_efficiency|the inverse-efficiency argument]].
Here the minimum ranges over all components of $\mathcal S$.

## Fixed output extracted from varying sources

Put $r_j=|v_j|$. Literal realization and (1) give

$$
m_j+1\le K_{m_j}(r_j)
=\frac{y_j+1}{P(v_j)}
\le\theta K_n(t_j)\le\theta\kappa(n).
\tag{4}
$$

All $m_j$ lie in the same finite set of positive integers. An infinite
subsequence has one fixed source $m$. Along it $y_j\to\infty$ still
holds. The finitely many values $T^r(m)$ with $r\le A$ are bounded
for each fixed $A$, so $r_j\to\infty$ on this subsequence. This
supplies the cofinal output clock; it is not an omitted hypothesis.

Monotonicity and (4) then bound $K_m(r)$ by $\theta\kappa(n)$
at every time $r$. A positive integer orbit which does not tend to
infinity visits some finite set infinitely often, repeats a state and
is eventually periodic. Every positive cycle has period multiplier
less than one: its affine identity is $u=P_{\rm per}u+c_{\rm per}$
with $c_{\rm per}>0$. An all-even positive cycle is impossible.
Consequently on an eventually periodic orbit $P_m(r)\to0$ and
$K_m(r)\to\infty$, contradicting the bound. Hence $m$ diverges.

The bounds $D(T^{r_j}m)\le W$ hold at cofinal actual times of this
single output. L4506 gives H2, without assuming that those cuts
themselves are pd. Taking the limit in (4) gives
$\kappa(m)\le\theta\kappa(n)<\kappa(n)$. This contradicts
minimality when $n$ was chosen to minimize completion in $\mathcal S$.

This proof does not identify unrelated finite realizers with one infinite
integer. Equation (4) is exactly the finite-source argument permitting
the subsequence. The hypothesis $y_j\to\infty$ can instead be replaced
by $r_j\to\infty$; the same proof then begins with that cofinal clock.

## A sufficient affine-window certificate

At a shallow pd input cut $t_j$ of depth at most $V$, let an ordinary
output $T^{r_j}(m_j)$ be paired with it by one exact positive slope
through an entire synchronous window. Set $\delta=b+1-a$.
Assume its nonzero gaps lie between $e_j$ and $M_j$ in absolute value,
with a common ratio bound $M_j/e_j\le R$. Let $B=B(R)$ be L4557's
constant. Require

$$
(y_j+1)^3\,27^{H_j}\le32^{H_j},\qquad
N_j\ge H_j+V+\left\lfloor\frac{2(H_j+B)}3\right\rfloor+2B+1.
\tag{5}
$$

Then L4557 proves the FULL envelope bound $D(y_j)\le3V+8B$.
No reset inside the window is allowed. If $\delta_{j,0}\le0$ and

$$
C_j=\frac{a_jP_n(t_j)}{P_{m_j}(r_j)}\le\theta<1,
$$

the exact starting identity gives

$$
K_{m_j}(r_j)
=C_jK_n(t_j)+\frac{\delta_{j,0}}{P_{m_j}(r_j)}
\le\theta K_n(t_j).
\tag{6}
$$

Thus growing endpoints or cofinal output clocks give the preceding
extraction. Absolute gap scales may vary. Compared with a fixed
smaller-source supplier, this allows varying sources and removes
$m<n$, but strengthens a subexponential normalized cost hypothesis
to a uniform strict cap. No quantitative implication between those
structured suppliers is claimed.

## Exact finite budget and depth tests

At fixed cuts of two ordinary sources, the simultaneous requirements
$\delta_0\le0$ and $C\le\theta$ are exactly

$$
\frac{y+1}{x+1}\le a\le\theta\frac{P_m(r)}{P_n(t)}.
\tag{7}
$$

This interval is nonempty precisely when
$K_m(r)\le\theta K_n(t)$. Candidate original sources satisfy the
finite bound $1\le m\le\lfloor\theta K_n(t)-1\rfloor$.

For finite gap rows
$p_s=(P_y(s)/P_x(s))(x_{t+s}+1)$, $q_s=y_{r+s}+1$,
the gaps are $q_s-ap_s$. L4558's arrangement minimizes their
largest-to-smallest-nonzero ratio on (7) by checking its endpoints,
roots $q_s/p_s$, and pair intersections

$$
\frac{q_i+q_j}{p_i+p_j},\qquad
\frac{q_i-q_j}{p_i-p_j}
$$

when defined and in the interval. Exact zeros are omitted only at their
own point; an all-zero row family has ratio one. Between critical points
the extrema are fixed affine functions, so their ratio is monotone
or constant. Compactness of (7) removes the infinite-slope candidate.

An affine certificate is sufficient, not necessary for (4). Direct
envelope calculation is finite independently of eventual convergence:
$z_s\le(3/2)^sz$ and $d_s\le\log_2z_s$ imply

$$
3d_s-2s\le\log_2\!\left(z^3(27/32)^s\right).
\tag{8}
$$

Taking $H=13\,\operatorname{bit\_length}(z)$ makes the right side
nonpositive for all $s\ge H$, since $8\,27^{13}<32^{13}$.
The maximum over the actual prefix through $H$, including its
nonnegative initial score, is therefore the full $D(y)$.

## Open supplier and controls

The theorem supplies no unbounded family of endpoints satisfying (4).
A universal supplier on the hypothetical divergent H2 class is equivalent
to L528 by this consumer and vacuity, not a strictly weaker keystone.
Literal inverse words and (8) are concrete tools for proposed certificates.

At $\theta=1$ the same-clock self-output $m=n,a=1$ has zero gaps;
it gives no strict descent. A fixed $\theta<1$ excludes it.
Integer local finiteness and the eventual-cycle alternative are essential.
Real or two-adic bounded source sets cannot replace them.
The ternary growth factor $27/32<1$ becomes $125/32>1$ for the
quinary comparison, so this depth cutoff is unavailable there.
The unchanged pole-gap identity also fails for the signed and quinary
maps. Abstract finite-source extraction alone supplies no cousin exclusion.
