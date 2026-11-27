---
name: theory/g2_divergence/L8790_formal_floor_paid_bank/_proof
title: "A whole formal floor does not supply a paid bank member \u2014 argument"
desc: "Argument, hypotheses and limits at author standing."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# A whole formal floor does not supply a paid bank member — argument

***

Use the shortcut branches $x/2$ and $(3x+1)/2$, where a prescribed one means
the latter branch even if the current value is not an odd integer. Let
$P(t)=3^{O(t)}/2^t$ and $H(t)=x_t/P(t)$. At odd clocks,
$$
H(p_K)=63+\sum_{k<K}\frac{2^{p_k}}{3^{k+1}}.
$$
The input-clock calculation in
[[theory/g2_divergence/L8787_formal_growth_infinite_edit_charge/_index|L8787]]
gives increments one or two, $p_0=0$, and $p_{k+8}-p_k\ge9$.
Consequently odd runs have length at most eight and the complete formal
depth envelope is at most 24.

The defining floor gives $P(p_k)\ge(k+5)^2/25$. Between two odd clocks
the only possible intervening state is immediately after an odd branch,
whose multiplier is $3/2$ times the previous one. Thus $P(t)\ge1$
everywhere and $P(t)\to\infty$. Positive carry gives $x_t\ge63$ at every
clock, with divergence. Moreover
$$
0<\sum_{k\ge0}\frac{2^{p_k}}{3^{k+1}}
\le\frac{25}{3}\sum_{j\ge5}j^{-2}
<\frac{25}{3}\left(\frac1{25}+\int_5^\infty x^{-2}\,dx\right)=2.
$$
Hence $63<R:=\lim H<65$.

For an ordinary member $m<63$, write $q_k$ for its odd clocks. Define
$$
Q_K^\pm=\sum_{k<K}\frac{( \pm(2^{q_k}-2^{p_k}))_+}{3^{k+1}}.
$$
Telescoping gives
$$
H_m(q_K)-H(p_K)=m-63+Q_K^+-Q_K^-,
\qquad Q_K^-<2.
$$
The exact finite evidence iterates every $m=1,\ldots,62$ until its first
state 1, recording the time $t_1$ and preceding odd count $k_1$.
It certifies $\max k_1=41$ and
$\min_m 2^{t_1-2k_1}=2^{-12}$. The displayed $1\to2\to1$ cycle then gives,
for every $K\ge41$,
$$
H_m(q_K)=2^{t_1-2k_1}(4/3)^K,\qquad
\min_{m<63}Q_K^+\ge2^{-12}(4/3)^K-64\longrightarrow\infty.
$$
The loose constant 64 follows directly from $H(p_K)<65$ and $m\le62$.

For clarity, the whole signed clock maps odd clocks by $\sigma(p_k)=q_k$.
If consecutive input/output gaps contain $g,h$ zeros, an intervening
input time $p_{k-1}+j$ maps to
$q_{k-1}+\min(j,h+1)$. Its drawdown is the supremum of earlier minus
later values of $\sigma(t)-t$. A nonempty input zero gap is wholly
erased exactly when $h=0$; its guard is the maximum of the two
**complete** adjacent input odd-run lengths.

The evidence computes every guard through the member's entry into its
cycle and uses enough following input clocks to complete each adjacent
run. It obtains maximum drawdown three and maximum guard six over the
entire bank. These are all-future certificates: after cycle entry each
output odd gap is two, while input odd gaps are at most two. The odd lag
cannot decrease, an intervening input zero cannot create a drawdown,
and no new input gap is wholly erased. The retained member data are
in the shared evidence's formal_floor.json fixture.

The first six prescribed bits are odd and the next is even, as for
ordinary 63. At clock seven its actual state is 364, but the prescription
requests an odd branch, giving $1093/2$. This explicitly fails input
integrality. The example refutes only suppliers based on formal growth,
finite height, bounded depth and a whole numerical floor. It does not
refute a supplier conditioned on an ordinary divergent minimum.
