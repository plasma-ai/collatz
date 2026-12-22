---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/five
title: "Five odd inversions before the sweep"
desc: |
  The two layouts of a 186-step row control the noise left by a 31-step row.
  The remaining interval comes from five copies of the short translations.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T05:48:51Z
---

# Five odd inversions before the sweep

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

The short option has 31 shortcuts and the long option has 186.
Both use **five odd inversions**. Each has an arbitrary prescribed unit
output trit, which can be different in the two options. The estimate is
$$
                   P_{155}(Z)\le 11.75 h_L+5h_S+.197.              \tag{1}
$$
Here $Z$ is the output free coordinate of the short option. On each
input slice choose either an entropy-maximizing short transport or a
single deterministic short translation. The quantities $h_L,h_S$
are the means of the respective maximal entropy gains on the input
slices. One can replace either by an upper bound on the entire deficit
drop along that option, including any gain from forgetting the input
slice. For example, on a law of deficit $\delta$ supported on failures
at $n,C$, use $h_L\le\delta-X(n-5,C-186)$ and
$h_S\le\delta-X(n-5,C-31)$ when $X$ denotes the corresponding lower
bound on failure deficit.

The carry estimate below applies to [the variable-budget argument](sweep.md).
The local arithmetic is checked by [five.py](evidence/util/five.py) and
[five.cpp](evidence/util/five.cpp).

## Setup

Use base-two entropy, $[s]=\{0,\ldots,s-1\}$ and independent uniform
integer noise $U_s$ on $[s]$. On a fixed unit digit $i$ write
the input as $i+3X$ modulo $3^n$ and write $X=v+243Y$ with
$v\in[243]$. For $z=i+3v$ the admissible translations in the
free group $G=\mathbb Z/3^{n-6}$ are the integers
$$
 t=\frac{2^D z-243 y-N}{729},\qquad
 N=\sum_{j=1}^5 3^{5-j}2^{b_j},
 \qquad 0\le b_1<\dots<b_5<D
$$
reduced in $G$. Here $y$ is the prescribed output trit for the duration
$D$. Indeed integrality gives a genuine inverse path with output
$y+3(2^D Y+t)$ by the [inverse word identity](headers.md).

On this slice let $S,T$ be the short and long translation sets. Write
$\mathcal C_S(V)$ for the maximal entropy gain among couplings from
$V$ to $V'$ with $V'-V\in S$, and similarly for other sets. Take
$$
 V=2^{31}Y,\qquad A=2^{123},\qquad B=2^{32},\qquad M=1025000.
$$
Then $h_S,h_L$ are the means over $v$ of $\mathcal C_S(V)$ and
$\mathcal C_T(ABV)$. These means are bounded by the full drops of
deficit by conditional entropy and $H(v)\le\log_2 243$.

## Reduction to three entropy differences

The gain $P_{155}(Z)=H(ABZ+U_{AB})-H(Z)$ is at most the average of
the corresponding gains conditional on the input slice. This follows
by data processing for the slice label. Work on one slice.

For a deterministic translation $Z=V+t$, add the independent
noise $AB U_M$ inside the first entropy. This gives
$P_{155}(Z)\le H(ABV+U_{ABM})-H(V)$.
The same bound holds for an entropy-maximizing short output. Indeed
$$
 H(ABZ+U_{ABM})-H(ABV+U_{ABM})
 \le\mathcal C_{AB S}(ABV+U_{ABM})
 \le\mathcal C_S(V)=H(Z)-H(V).
$$
The second inequality is contraction under convolution, followed by
division by the group unit $AB$. Contraction follows by conditioning
the transport on the added noise and applying data processing to the
mutual information with the noise. Consequently in either case
$$
 \begin{aligned}
 P_{155}(Z)&\le E_1+E_2+E_3,\\
 E_1&=H(AB V+U_{ABM})-H(BV+U_{BM}),\\
 E_2&=H(BV+U_{BM})-H(V+U_M),\\
 E_3&=H(V+U_M)-H(V).
 \end{aligned}                                                     \tag{2}
$$

## Two layouts in the long option

We use the following form of the sharper carry estimate. If $R$ on
$[b]$ expands every relative size $p$ to at least $p^{1-c}$, and
each edge $i\to i'$ has
$i+t-t_0=i'+b u$ with $t\in T$ and the integer carries $u$ in an
interval of span $K$, then
$$
 c\big[H(W+U_b)-H(W)\big]
 \le\mathcal C_T(U)+\log_2(1+K/L),\qquad W=U+b U_L.
                                                                    \tag{3}
$$
The span is the largest carry minus the smallest.

Here is a direct proof for powers of two $b$. Sample
the ideal cube transport from $W$ with fresh randomness. Its result
$Z'=W+t-bu$ satisfies
$H(Z')-H(W)\ge c[H(W+U_b)-H(W)]$.
For this ideal step draw $j$ uniformly on $[b]$ independently
of $W$ and put $z=W-j$. Conditional on $z$, move $j$ along $R$
to maximize output entropy. This gains at least $c$ times its
conditional deficit. Indeed use the minimizing output density $g$
and the minimum $f$ on available edges as in the [row proof](sweep.md).
The image bound gives $\int_0^\infty\mu(f>s)^{1-c}\,ds\le1$.
For the input density $p$, Hölder on these level sets gives
$\int p^c f\,d\mu\le1$, so Jensen gives the asserted gain.
The average conditional deficit equals $H(W+U_b)-H(W)$.
Given $j'$, the translation $z\mapsto Z'=z+j'+t_0$ is bijective.
Thus $H(Z',j')=H(z,j')$. Forgetting $j'$ costs at most $\log b$,
the original entropy of $j$. Since $H(z,j)=H(W)+\log b$, this proves
the ideal step.

Put $V'=U+t$. Conditional on $W$, the moves are independent of $U$.
Hence
$$
 H(V'\mid Z')\ge H(V'\mid Z',W,t,u)=H(U\mid W).
$$
Also $Z'-V'=b(U_L-u)$ has at most $L+K$ values. If $L\le|G|$,
then $H(W)=H(U)+\log_2 L-H(U\mid W)$, since $b$ acts bijectively.
The entropy chain rule now gives
$$
 H(Z')-H(W)\le H(V')-H(U)+\log_2(1+K/L).
$$
The displacement $V'-U=t$ is allowed, proving (3). For larger $L$,
lift $U$ uniformly through the fibers of a larger cyclic group of
order a power of three. This adds the same entropy to both smoothed
laws and preserves capacity by projection and lifting of transports.

The Python replay enumerates the following high numerators
$\sum_{j=1}^s3^{s-j}2^{b_j}$ with $s$ marks. Every unit modulo 729
occurs. In each residue choose its least numerator.

| Marks | Positions | Largest of the chosen numerators |
| ---: | ---: | ---: |
| 2 | 56 | 36029209335824384 |
| 3 | 24 | 9175616 |
| 4 | 19 | 270700 |
| 5 | 15 | 17857 |

For $E_1$ allow up to three low marks in $[123]$. The high marks
start at 123. Their required residue after subtracting the low part
and dividing by $A$ modulo 729 is always a unit, so the table gives
a valid completion within $123+56\le186$ positions. The translation
differences from the no-low-mark choice reduce modulo $A$ to
$-729^{-1}$ times the low numerator, with odd ordered coefficients
$81,27,9$. Hence the [translated cube hypothesis](inputs.md)
applies at width 123 and radius three. The replay checks the tangent
bounds for $c=100/794$. The span of $u$ is at most
$$
 2+(36029209335824384+117)/729\le11508 B,
$$
since $0\le N/A\le36029209335824384+117$. Use (3) at
$b=A$, $U=ABV$, $L=BM$ to get
$$
 E_1\le7.94\big[\mathcal C_T(ABV)+\log_2(1+11508/M)\big].
$$

For $E_2$ leave the lowest 123 positions empty, then use up to two
low marks in the following 32 positions. Complete starting at 155
with three to five high marks from the table. Here
$155+24\le186$. All translation differences from a reference choice
are divisible by $A$. After dividing by $A$ the same construction
applies at width 32 and radius two with coefficients $81,27$.
The checked exponent uses $c=100/381$. The carry span after division
is at most $2+(9175616+108)/729\le12590$. Apply (3) at
$b=B$, $U=BV$, $L=M$. Multiplication by $A$ and a fixed translation
give admissible moves in $T$, so
$$
 E_2\le3.81\big[\mathcal C_T(ABV)+\log_2(1+12590/M)\big].
$$

## Interval from five short copies

For each of the 486 unit residues $a\bmod729$ the C++ replay forms the
set of $\lfloor N/729\rfloor$ for all five-mark words in 31 positions
of residue $a$. Translate the set to have minimum zero. Start with
the singleton zero, and take a union of bitset shifts by this set five
times. The computation truncates at $2^{23}$ and counts only runs of
whole 64-bit words. The truncation is safe since all summands are
nonnegative. Early stopping with a run of length at least $2^{22}$ is
safe because the remaining copies can use zero.

The minimum certified run is 1,025,856 positions. Thus $5S$, the sum
of five copies of $S$, includes a translate of $[M]$ even after
reflection and modular reduction. By [capacity subadditivity](inputs.md),
$$
 E_3\le\mathcal C_{5S}(V)\le5\mathcal C_S(V).
$$
Adding the estimates in (2) and using $\ln2>.693$ gives a total
error at most $774119/3946250<.197$. Average over input slices to
obtain (1).
