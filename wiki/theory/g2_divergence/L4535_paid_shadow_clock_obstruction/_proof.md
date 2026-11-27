---
name: theory/g2_divergence/L4535_paid_shadow_clock_obstruction/_proof
title: "The paid-source clock obstruction — argument"
desc: "A negative input shadow and a lower output-shadow bound exclude every constant real normalized slope, with an explicit ordinary finite version."
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# The paid-source clock obstruction — argument

***

Let $D_0=(5,2^{[11]},3,2)$, where brackets denote repetition, and
$D=D_0\,2^{[4]}$. Its word $\prod_{d\in D}1^d0$ has length
$58$. Composing the literal branches gives a unique residue modulo
$2^{58}$. Intersecting it with $n\equiv658\pmod{6561}$ gives
the positive progression in the [statement](_index.md). The evidence
recomputes this residue and replays both positive sources. On the
whole progression $d(n)=5$, $d(m)=2$, and

\[
 \frac{u(m)}{u(n)}
 =\frac{8(544n-16780)}{6561(n+1)}<\frac{4352}{6561}<1.
\]

Positivity follows from the least representative. Source increments
are $6561\cdot2^{58}$ for $n$ and $544\cdot2^{58}$ for $m$.
Since $v_2(544)=5$, the first $63$ output bits are fixed on this
entire progression. In particular every positive height exponent pays.

## The negative input shadow

For a depth-$d$ return the shifted coordinate $z=x+1$ evolves as
$z'=(3^d/2^{d+1})z+1/2$. Its inverse is

\[
 f_d(z)=\frac{2^{d+1}}{3^d}(z-1/2).
\]

Both $f_2$ and $f_3$ preserve $[-4,-8/11]$ and have contraction
ratio less than one. Composing successive inverses gives a unique
bounded shadow for every infinite D23 word. Prepend the initial
depth-five block. In ordinary coordinates its value $\xi_0$ lies in

\[
 \xi_{\rm lo}=-\frac{47791004701585}{22876792454961}
 \ \le\xi_0\le
 -\frac{29889199898255972339}{14859368894402912979}<-1.
\]

At every input time the shadow remains below $-1$: odd branches
multiply its negative shifted coordinate by $3/2$, and the return
endpoints are again negative. This is an auxiliary real branch orbit,
not an assertion of ordinary integer realization.

## A bound uniform over real initial slopes

At source, $\delta_0=m+1-r(n+1)\ge-12$ implies

\[
 r\le r_{\max}(n)=\frac{m+13}{n+1}.
\]

This upper bound decreases with $n$ on the progression, and

\[
 r_{\max}(n_0)=
 \frac{3517030187475501247}{42417711507402139117}.
\]

Transport the initial shadow
$\eta_0=m+r(\xi_0-n)=\delta_0-1+r(\xi_0+1)$ through the
actual output branches. Because $\xi_0+1<0$,

\[
 \eta_0\ge r_{\max}(n_0)(\xi_{\rm lo}+1)-13.
\]

All branches are increasing. Propagating this lower bound through
the forced output word gives the exact value

\[
 \eta_{61}\ge
 -\frac{206741456104707628583}{339341692059217112936}>-1.
\]

This is a finite rational calculation, independently reconstructed
by the [evidence entry point](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/evidence/main.py).
Both output branches preserve $(-1,\infty)$. For any exact anchor,
the homogeneous parts give

\[
 \eta_s=y_s+a(t,s)(\xi_t-x_t),\qquad
 \delta(t,s)=\eta_s+1-a(t,s)(\xi_t+1).
\]

For $s\ge61$, both terms on the right of the second identity are
strictly positive. This proves the arbitrary-clock conditional clause.

## An ordinary finite full-return-grid obstruction

Use $D_0\,2^{[47]}$, with $61$ return edges and input length
$187$, and append one more depth-two block as lookahead. Its least
positive joint residue gives exactly the large pair in the statement.
It lies in the previous length-$58$ progression. Choose a formal
all-depth-two continuation only to define $\xi$; it is below $-1$
throughout the actual forced input prefix. The preceding lower bound
therefore remains valid at every input anchor up to time $187$.

Any strictly increasing output clock starting at zero has reached at
least time $61$ by the $61$st return. At that anchor $\eta_s>-1$
regardless of the actual intervening output branches, and $\xi_t<-1$.
Thus its pole gap is positive. No infinite property of either ordinary
integer orbit is used in this finite contradiction.
