---
name: theory/g2_divergence/L8785_guarded_signed_edit_height_consumer/_proof
title: "Guarded signed edits transfer bounded envelopes with finite height charge \u2014 argument"
desc: "Exact argument, scope and controls at author standing."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Guarded signed edits transfer bounded envelopes with finite height charge — argument

***

Write $T(z)=(3z+1)/2$ on odd integers and $T(z)=z/2$ on even integers,
$P_x(t)=3^{O_x(t)}/2^t$, and $d_x(t)=v_2(x_t+1)$.
The latter is the remaining consecutive odd-run length. Leading output
zeros are allowed; the clock starts at its first matched odd position when
the input starts odd. More generally match leading zeros in the same manner.

An output odd run either stays inside one input run or merges several.
In the latter case each input run has length at most $V$. Between the first
and last matched ones in this output run, the clock lag drops by the total
number of intervening input zeros. There are no output zeros in the run.
The drawdown bound therefore permits at most $C$ intervening input zeros
and at most $C+1$ input runs. At an output one $u=\sigma(v)$ its remaining
depth is bounded by $\max(d_x(v),(C+1)V)$.

For $u\ge\sigma(t)$ its matching input position has $v\ge t$, and
$u-\sigma(t)\ge v-t-C$. Thus the contribution from $d_x(v)$ is at most
$D_x(t)+2C$, whereas a merged-run contribution is at most $3(C+1)V$.
Output zeros contribute nonpositive scores. Taking the complete supremum
proves the displayed envelope inequality. The clocks are cofinal since
positive integer orbits have infinitely many odd steps.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts cofinally bounded complete envelopes into H2]].

For the height conclusion, put $a_k=2^{p_k}/3^{k+1}$ and
$\delta_k=q_k-p_k$. Exact positive-carry telescoping gives
$$
H_x(p_K)=n+\sum_{k<K}a_k,\qquad
H_y(q_K)=m+\sum_{k<K}a_k2^{\delta_k}.
$$
Let $Q_K^+=\sum_{k<K}a_k(2^{\delta_k}-1)_+$ and
$Q_K^-=\sum_{k<K}a_k(1-2^{\delta_k})_+$. Then
$$
H_y(q_K)-H_x(p_K)=m-n+Q_K^+-Q_K^-,\qquad
Q_\infty^-\le R-n.
$$
Consequently bounded output height is equivalent to $Q_\infty^+<\infty$.
Heights are unchanged on even steps, so odd samples cover the full orbit.

A positive ordinary orbit that does not tend to infinity repeats some
bounded value and is eventually periodic. Its cycle has affine return
$z\mapsto az+b$ with $b>0$, hence $a<1$. Its multiplier tends to zero
along the cycle while its positive state is bounded away from zero;
its normalized height is unbounded. Bounded output height therefore
forces divergence. No converse height theorem is needed for this deduction.

The finite input-height hypothesis is explicit, not proved here from
divergence. The construction uses one ordinary output to invoke periodicity;
an arbitrary formal word need not have that property. If additionally
$0<m<n$ and $n$ is the least ordinary divergent H2 source, the conclusion
contradicts minimality. There is no proof here that such an $m$ exists.

For $3x-1$ the positive-carry argument fails: positive cycles can have
multiplier above one and bounded height. For $5x+1$ positive carry works
conditionally, but a paid source with the hypotheses has not been supplied.
