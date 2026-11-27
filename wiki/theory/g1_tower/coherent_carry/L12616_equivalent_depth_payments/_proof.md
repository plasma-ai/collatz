---
name: theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments/_proof
desc: Universal original-height bill, bounded accumulated depth, and fresh-depth second-moment bounds are equivalent with changed constants.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments/_proof

***

## Potential and accumulated depth

Write $A(n)=D(n)-2n$. By
[[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612]],
$W\ge0$, $W(M)\le3B^2/8$, and the earliest maximizing horizon for
$W(x_N)$ is at most $\max(0,2b_N-5)$, where
$b_N=\operatorname{bitlength}(x_N)\le B+N$.
Consequently (i) gives
$D(N)\le(2+C_0)N+G_0(B)+3B^2/8$, proving (ii).

Conversely, for an earliest maximizing horizon $h$,
$W(x_N)+A(N)=A(N+h)-(S(N+h)-S(N))^2\le A(N+h)$.
Bound (ii), together with $h\le2(B+N)$ and $W(M)\ge0$, gives
$$
W(x_N)-W(M)+A(N)
\le \max(C-2,0)(3N+2B)+G(B).
$$
This has form (i), with $C_0=3\max(C-2,0)$ and
$G_0(B)=2B\max(C-2,0)+G(B)$.
The horizon-zero case is included.

## Fresh-depth second moments

Set $\Phi_n=d_n(d_n+1)/2$. At an odd step $d_{n+1}=d_n-1$,
so $\Phi_{n+1}-\Phi_n=-d_n$. At an even step $d_n=0$ and
$d_{n+1}=f_n=v_2(x_n+2)-1\ge0$. Summing gives
$$
2D(N)=2\Phi_0-2\Phi_N+Q(N)+F(N),
\qquad F(N)=\sum_{n<N,\ x_n\ {\rm even}} f_n.
$$
Since $f_n$ is a nonnegative integer, $0\le F(N)\le Q(N)$.
Thus (iii) implies (ii) with the same linear constant and the
additional reserve $\Phi_0\le B(B+1)/2$.

For the reverse implication, the next $d_N$ odd letters have
total depth $\Phi_N$. This is also true when $d_N=0$.
Therefore
$$
Q(N)\le Q(N)+F(N)=2D(N+d_N)-2\Phi_0.
$$
Use $d_N\le b_N\le B+N$ and (ii) to obtain
$Q(N)\le4CN+2CB+2G(B)$. This has form (iii).

## Literal pd hypothesis and the conditional exclusion

For a positive integer orbit the future envelope
$E_n=\max_{t\ge0}(3d_{n+t}-2t)$ is finite and attained.
Indeed $T(x)+1\le(3/2)(x+1)$, and
$3\log_2(3/2)<2$. A maximizing future time is itself pd,
so there are arbitrarily late pd times.

The recursion $E_n=\max(3d_n,E_{n+1}-2)$ shows that $E$ increases
by two after a non-pd time. After a pd time,
$E_{n+1}\ge3d_{n+1}\ge3d_n-3$. If all sufficiently late pd
depths exceed $V$, the most recent such pd time before any
later clock gives $E_n\ge3V-3$. Hence pd depths tending to
infinity imply $E_n\to\infty$. The converse follows from
$E_n=3d_n$ at pd times; ties are included.

[[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_index|L12610]]
then gives $D(N)/N\to\infty$ along complete pd-run ends.
This contradicts (ii) for the one unchanged $M,B$.
Deleting a finite initial even prefix reduces any positive
integer source to an odd one and preserves the hypothesis.
This proves the conditional exclusion, not any of (i)--(iii).
