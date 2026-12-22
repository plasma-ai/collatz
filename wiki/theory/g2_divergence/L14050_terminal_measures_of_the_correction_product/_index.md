---
name: theory/g2_divergence/L14050_terminal_measures_of_the_correction_product
desc: |
  Harmonic mass weighted by the correction product recovers
  the uniform laws on cycles with their basin densities.
  Long increments converge in total variation at all offsets.
tags: []
sources: []
id: L14050
statement: |
  Put B=64/27 and fold 2^n T^n(x)/(x 3^J) by powers of B
  into [1,B), where J is the number of odd departures.
  Give each start 1<=x<=2^n mass 3f(folded value)/x and push
  to T^n(x), obtaining mu_n. Interpolate f linearly through
  (1,0),(3/2,0),(5/3,1),(2,1),(20/9,0),(64/27,0).
  Each mu_n is supported on cycles. Uniformly over integers
  M>=0, (mu_{M+H}-mu_M)/H tends in l1 as H tends to infinity
  to ln(4/3)/2 times the sum over cycles of the uniform cycle law
  multiplied by the natural density of its basin. A fixed tent
  of log mean one above 16/9 supported off the principal closed
  null set recovers the same sum restricted to extra cycles.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13826, L13863, L13889, L13897, L14039]
created: 2026-12-17T11:12:36Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14050_terminal_measures_of_the_correction_product

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14050_terminal_measures_of_the_correction_product/_proof|_proof]]: Split the first step and average the correction product around each cycle.

***

## Terminal measures

Use the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Write $J_n(x)$ for the number of odd departures before time $n$. Put $r=4/3$, $B=r^3$, and let $[w]_B$ be the unique element of $wB^{\mathbb Z}$ in $[1,B)$. Set
$$
 W_n(x)=\frac{2^n T^n x}{x3^{J_n(x)}},\qquad
 \mu_n^g=\sum_{1\le x\le 2^n}\frac{g([W_n(x)]_B)}{x}\,\delta_{T^nx}.
$$
Let $f$ be the linear interpolation in the ordinary real coordinate through
$$
 (1,0),\ (3/2,0),\ (5/3,1),\ (2,1),\ (20/9,0),\ (B,0).
$$
For a cycle $C$ let $p_C$ be the natural density of all positive starts eventually entering $C$, and $u_C$ the uniform probability measure on its sites. Put $c=\tfrac12\ln(4/3)$.

At every date $\mu_n^{3f}$ is supported on cycle sites. For integer $H\to\infty$,
$$
 \sup_{M\in\mathbb Z_{\ge0}}
 \left\|\frac{\mu_{M+H}^{3f}-\mu_M^{3f}}H
       -c\sum_C p_C u_C\right\|_1\longrightarrow0 .
$$
The norm is the sum of the absolute masses on the positive integers. There is no finiteness hypothesis on the collection of cycles.

Restricting the terminal sum to $y>2$ already recovers the mass of the extra cycles. In particular
$$
 \lim_{n\to\infty}\frac1n\sum_{y>2}\mu_n^{3f}(y)
 =c\sum_{C\ne\{1,2\}}p_C .
$$
Every cycle has positive basin density. A sublinear upper bound along any unbounded sequence of dates would therefore exclude all extra cycles. This leaves open the possibility of escape.

For a general Lipschitz weight $g$ on the circle vanishing through $29/20$, the proof gives the extra-cycle terms multiplied by the logarithmic mean of $g$. It computes the ordinary term from the first-hit measure of L13863.

## Restriction to extra cycles

For each $x$ hitting one let $a(x)$ be its first hitting time. Take the closure $K$ in the circle with $1$ identified with $B$ of
$$
 \{[r^i W_{a(x)}(x)]_B:x\text{ hits one},\quad 0\le i\le2\}.
$$
It is a compact null set. Choose a continuous tent $g$ with support in $(16/9,B)$ disjoint from $K$, normalized by
$$
 \frac1{\ln B}\int_1^B g(z)\,\frac{dz}{z}=1.
$$
Then $\mu_n^g$ is supported on extra cycles at every date. The same limit holds with $3f$ replaced by $g$ and the sum restricted to cycles other than $\{1,2\}$. This choice is existential. No particular numerical gap in $K$ is required.

## Roadmap

The limit recovers the mass of extra cycles. Proving that this
mass vanishes is a separate question.
