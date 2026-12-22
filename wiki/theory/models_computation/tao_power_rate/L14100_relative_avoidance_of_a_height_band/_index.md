---
name: theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band
desc: |
  The relative error near full width depends on approximation
  to log base two of three. At a fixed terminal the product
  correction cancels frequencies that can persist at growing
  terminals.
tags: []
sources: []
id: L14100
statement: |
  For strict positive shortcut arrivals as in L14099 write
  H=log2(X/u), theta=log2 3. Use a prescribed central odd
  count or all counts. For each b>0 the avoidance fraction
  at log width 1-H^(-b) is asymptotic to its limiting function
  uniformly over terminals and durations iff
  q^(1/(2b)) ||q theta|| tends to infinity. Equivalently the
  comparison holds uniformly at all gaps from H^(-b) to 1/5.
  For a convergent denominator Q tending to infinity and a
  prescribed odd unit u_Q, on any fixed band of positive
  multiples of Q^2 in H with gap H^(-1/2), uniform comparison
  holds iff the first convergent denominator above C u_Q is
  o(Q) for each fixed C>=1. In particular it holds for each
  fixed u. Each statement holds also for either nonzero
  last-crossing residue contribution with the whole row as
  denominator. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14006, L14031, L14099]
created: 2026-12-18T06:02:40Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14100_relative_avoidance_of_a_height_band/_proof|_proof]]: Count arrivals in short intervals. Keep the actual
correction in the rotation sum. Integrating over one octave
of thresholds detects a surviving frequency.

***

**At the same log height and gap, fixing the terminal can
restore a relative estimate that fails uniformly over terminals.**

## Setting

Use the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, and binary logs.
Put $\theta=\log 3$, $\beta=\theta-1$, $\gamma=1-\theta/2$.
Use the strict arrivals of
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|L14099]].
Take any odd $u$ prime to three, $H=\log(X/u)\to\infty$,
duration $l\ge(\gamma^{-1}+\epsilon)H$ for fixed $\epsilon>0$
and all positive starts $x$ with
$$
    T^l x=u,\qquad T^i x>2^{(l-i)/128}u\quad(0\le i<l).
$$
Use weight $u/x$. Either prescribe the odd count $j$ with
$|j-l/2|\le A\sqrt l$ for fixed $A>0$, or use all counts.

Write $g$ for the gap and $d=1-g$ for the width,
$0<g\le1/5$. Let $P_*(g)$ be the fraction of this row
avoiding $(X,2^d X]$. For $r=1,2$ use the same denominator
in $P_r(g)$, requiring also that the last site above $X$
exists and is $r\bmod3$. Use the fair walk $S$ with
steps $-1,\beta$, starting at zero. Set
$$
 \begin{aligned}
 F_*(t)&=\Pr(\sup_{i\ge0}S_i\le t),\\
 F_r(t)&=\sum_{k\in I_r}2^{-k-1}F_*(t+k-\beta),\\
 I_1&=\{1,3,\ldots\},\qquad I_2=\{2,4,\ldots\}.
 \end{aligned}
$$
For $\rho=*,1,2$ the comparison in question is
$$
 P_\rho(g)\sim B_\rho(g)
     =\frac1{2\gamma}\int_0^g F_\rho(t)F_*(g-t)\,dt.           \tag{1}
$$
By [[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof|L14099 §5]], $B_\rho(g)\sim D_\rho g$ as $g\downarrow0$,
where $D_\rho=F_\rho(0)F_*(0)/(2\gamma)>0$.

## Uniform over terminals

Fix $b>0$. The following are equivalent, separately for
each $\rho$ and either choice of count.

* (1) holds uniformly over the allowed terminals, durations
  and counts at the single gap $g=H^{-b}$.
* It holds uniformly also over $H^{-b}\le g\le1/5$.
* With $\|\cdot\|$ distance to an integer,
  $$
         q^{1/(2b)}\|q\theta\|\longrightarrow\infty
                 \qquad(q\to\infty,\ q\text{ integral}).      \tag{2}
  $$

## Prescribed terminals

Let $Q$ tend to infinity through convergent denominators
of $\theta$. For a fixed odd unit $u$, (1) holds uniformly
for $Q\le C\sqrt H$, $c/Q\le g\le1/5$ with fixed $c,C>0$.

More precisely, prescribe one odd positive $u_Q$ prime to
three for each $Q$, independently of $H$. Fix $0<a_0<a_1$.
Use $u=u_Q$, $a_0Q^2\le H\le a_1Q^2$ and $g=H^{-1/2}$.
For each $\rho$ and either count convention, (1) holds
uniformly on these ranges if and only if
$$
 \begin{gathered}
 \text{for every fixed }C\ge1,\text{ the first convergent}\\
 \text{denominator of }\theta\text{ above } C u_Q
                       \text{ is }o(Q).                       \tag{3}
 \end{gathered}
$$
For example, every sequence $u_Q\ge\epsilon' Q$ with
fixed $\epsilon'>0$ fails uniform comparison on this band.

## Roadmap

The equivalences persist if $X$ must be integral. They concern
fractions in a row of inverse paths. They do not give a
bound for the forward trajectory of an individual start.
