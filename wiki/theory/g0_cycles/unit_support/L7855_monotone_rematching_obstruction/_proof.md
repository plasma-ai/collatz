---
name: theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction/_proof
desc: |
  Self-contained author proof with its exact scope and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction/_proof

***

Multiplying the source equations and cancelling the state product gives

\[
 \prod_i\left(1+\frac{c}{\mu n_i}\right)=\frac{2^E}{\mu^k}.
\]

If the proposed rematched equations held, cancellation through the permutation
would give the same right side for $\prod_i(1+c/(\mu m_i))$.
For $c>0$, every new factor is at least the old factor and at least one is
strictly larger. For $c<0$, every new factor is at most the old factor and at
least one is strictly smaller. Positivity of all factors makes equality
impossible in either case.

For clarity, the local Pell operation is not excluded. The actual ordinary
edge

\[
3\cdot391757527+1=2\cdot587636291
\]

has pair $A=1175272581=21\cdot7481^2$,
$B=1175272582=22\cdot7309^2$. Neither entry is a square, yet it is the
index-five inflation of $(21,22)$ and descends to $7\to11$ without a new
prime. Indeed with $x=43$,

\[
 \frac{T_5(x)-1}{2}=\frac{x-1}{2}(4x^2+2x-1)^2,\qquad
 \frac{T_5(x)+1}{2}=\frac{x+1}{2}(4x^2-2x-1)^2.
\]

Here $T_5(x)=16x^5-20x^3+5x$, and $43+2\sqrt{462}$ is the fundamental
Pell solution: the only smaller positive $y$ is $1$, and $463$ is not a
square. The displayed numbers prove the index independently of a numerical
Pell search. A local support descent therefore exists; it does not supply
the rematched cycle prohibited above.
