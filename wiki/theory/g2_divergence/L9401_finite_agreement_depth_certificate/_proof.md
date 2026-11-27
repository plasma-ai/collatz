---
name: theory/g2_divergence/L9401_finite_agreement_depth_certificate/_proof
title: "A finite common window certifies the full output depth — proof"
desc: "A common even endpoint and its height bound control the entire output future; cofinal joint certificates transfer divergent H2."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T19:08:25Z
---

# A finite common window certifies the full output depth — proof

***

Write $\Delta=x_t-y_t\ne0$. A shared parity $e$ gives
$\Delta'=3^e\Delta/2$. The parity of $\Delta$ therefore proves that the
two literal orbits share exactly $L=v_2(|\Delta|)$ next parities.

For a positive integer, $v_2(z+1)$ is its remaining odd-run length.
The common zero at offset $s<L$ closes every odd run beginning in
$[0,s]$. Thus the actual depths, including their future completion,
agree for every $0\le j\le s$. Their scores are at most $D_x(t)\le V$.

For either positive-three branch,
$T(z)+1\le(3/2)(z+1)$. Hence, for every $u\ge0$,

$$
\begin{aligned}
3d_y(t+s+u)-2(s+u)
&\le3\log_2(y_{t+s}+1)-2s-\gamma u,\\
\gamma&=2-3\log_2(3/2)=\log_2(32/27)>0.
\end{aligned}
$$

The terminal inequality bounds the first two terms by $V$.
This controls the entire tail, not a truncated maximum. Together
with the closed prefix it proves $D_y(t)\le V$.

On the cofinal joint set, L9387's amplitude implication gives ordinary
divergence of $y$. L4506 converts its bounded full envelopes to H2.
For each depth certificate, the source-envelope and endpoint conditions
hold at the same clock. The amplitude condition may instead hold on a
different cofinal set: it gives whole-orbit divergence of the same fixed
output, independently of the set supplying bounded output envelopes.
The joint set in the statement is sufficient, not necessary.

## Scope and controls

The common window is on one literal ordinary pair. The output's
unseen tail is bounded using positive-three growth and $27<32$.
For $5x+1$, the growth factor $5/2$ makes the corresponding $\gamma$
negative; from $1$ to $3$ its score $3v_2(4)-2=4$ already exceeds
$3\log_2(2)=3$. The native $3x-1$ cycle has a different odd-run
coordinate and does not satisfy this positive-three depth argument.
Neither arbitrary finite parity agreement nor this consumer supplies
an ordinary cofinal path.
