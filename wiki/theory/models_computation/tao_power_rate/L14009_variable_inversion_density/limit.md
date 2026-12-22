---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/limit
title: "Extending a central mass bound to all large odd depths"
desc: |
  Spacing of odd sources pays for the change of precision in L13795.
  Odd harmonic mass gives a factor greater than 2^(-72) per reciprocal sum.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T04:11:06Z
---

# Extending a central mass bound to all large odd depths

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

For a finite family of incomparable nonperiodic receivers $t\ge1024$
in the [common set](inputs.md) visiting one, we show
$\rho\ge2^{-72}\sum_t1/t$. Write $\log=\log_2$.
Each argument below fixes one $t$ until the disjoint union.

Read the bits backwards from $t$, ending at an odd source.
A zero doubles and a one applies $x\mapsto(2x-1)/3$. Number the
positions from one. A gap counts positions up to and including
the next one. Write
$H_i$ for the position of the $i$th one, $Y_j=\sum_{i=1}^j
3^{i-1}2^{-H_i}$, $w_j=3^j2^{-H_j}$ and $a_j=(t-Y_j)/w_j$.
A word is admissible if $t\equiv Y_j\bmod 3^j$. This makes $a_j$
an odd integer. All shorter congruences hold by reduction and
the successive inversions have exactly the specified parities.
Here we can require $0<Y_j<1$, hence $a_j>0$.

Let $\beta=2-\log_2 3$. Use the departure block endpoints
$$
 p_0=211308591,\quad q_0=38539885,\quad p_{i+1}=p_i+q_i,\quad
 q_i=\lfloor p_i/20\rfloor\ (i\ge1),\quad S=3\cdot2^{65}.
$$
Start with the family $W$ of LateInput. A prefix at $p_i$ consists
of a member of $W$ followed by full blocks of $q_k$ gaps,
$0\le k<i$, with total duration in $[1.99q_k,2.01q_k]$ in each
block. Let $K_i B$ be the sum of $w_{p_i} B(a_{p_i})$ over
these admissible prefixes. Let $f_r$ be the density of the
offset modulo $3^r$ for $r$ independent geometric gaps with law
$2^{-d}$, $d\ge1$, normalized to mean one on residues. With the [central mass hypothesis](inputs.md),
$$
                          S K_0 f_{q_0}\ge .004.
$$
Indeed the sum takes all suffixes, so includes the central ones.
The last one of the prefix determines the cut uniquely. For each
prefix, admissibility of a suffix is exactly its offset congruence
with the prefix source. Its weight equals $3^{q_0}$ times its
probability, which gives the density factor.

Here is the useful spacing estimate for nonnegative $B$ of
period $3^r$, $r\le q_i+q_{i+1}$, with uniform average $\bar B$.
$$
                        S K_iB\le .021p_i\,\bar B.              \tag{D}
$$
The initial duration differs from $2p_0$ by at most $1172892$,
so $H_{p_i}\in[1.99p_i,2.01p_i]$ and $w_{p_i}<2^{-.405p_i}$.
Also $q_i+q_{i+1}<.242p_i$ even at $i=0$.
The offset increment of any next $r$ gaps is at most
$w_{p_i}((3/2)^r-1)<2^{-.263p_i}$. These errors are summable
since $p_{i+1}\ge1.049p_i$. Starting with the certified width
$2^{-67}+2^{-78}$ above $59/64$, the entire interval needed
has width $2^{-66}$. At fixed $H_{p_i}$ the sources are distinct,
since their common length and the forward map recover the word.
They are odd and occupy an interval of length at most
$2^{-66}/w_{p_i}$. Thus the weighted sum for this duration is
at most
$$
             (2^{-67}+3^r w_{p_i})\bar B\le S^{-1}\bar B.
$$
There are at most $.021p_i$ durations. This proves (D).

Let
$$
  E(q)=.0014(q/30000)^{-4.1}+1.12\cdot10^{-9}(q/30000)^{-2.5},
  \qquad B(q)=2\exp(-.000024q).
$$
The probability that a block of $q\ge .049p_0$ gaps misses
its duration window is at most $B(q)$, by the fair-bit tail
at the two endpoints. Indeed the $q$th one falls too early or too
late only if the number of ones at one of those fixed times differs
from its mean by at least $(.01q-1)/2$. Apply the exponential
tail bound from Section 1 of L13795's counting argument. The exponent uses
$(.01q-1)^2/(2\cdot2.01q)>.000024q$. Appending $q_i$ gaps and
pricing $f_{q_{i+1}}$ at the resulting address gives exactly
$f_{q_i+q_{i+1}}$ if all durations are allowed. The discarded
part is a nonnegative function of $q_i+q_{i+1}$ trits of mean
at most $B(q_i)$. For each fixed gap word its congruence has
fraction $3^{-q_i}$ and the remaining address is uniform by
a unit affine map. Apply (D) to that part and also to the
absolute density difference, using [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|the comparison (11) of L13795]]
at test function one. More explicitly the $L^1$ difference of
$f_d$ and the pullback of $f_q$ for $d\ge q\ge30000$ is at most
$E(q)$ by Cauchy–Schwarz on the first part. The first $q$ gaps
fix the residue modulo $3^q$. This gives
$$
       S K_{i+1}f_{q_{i+1}}\ge S K_i f_{q_i}
                     -.021p_i\big(E(q_i)+B(q_i)\big).           \tag{E}
$$
For every $p_{i+1}\le j<p_{i+2}$ use the same argument at
$p_i$ with a single final block of $j-p_i\ge q_i$ gaps and its
own duration window, ending the count there. This costs at most
the same error for index $i$ in place of that step of (E).

The sum of the errors is below $.000003$. For the power terms
replace $q_i$ by $.049p_i$ and $p_i$ by $1.049^i p_0$ after
combining the powers. The two geometric ratios are $1.049^{-3.1}$
and $1.049^{-1.5}$ and [integer comparisons](evidence/util/price.py) bound their combined sum by $.000002$.
The exponential terms start with exponent greater than 248
and sum to less than $10^{-90}$ even including the factors.
Indeed $p\exp(-.000024\cdot.049p)$ is decreasing here and falls
by a factor greater than two when $p$ increases by $4.9$ percent.
Thus for **every** $j\ge p_1$ there are admissible odd sources
of total $w_j$ at least $.00399/S$, all with $H_j\le2.01j$.

For nonperiodic $t$ the source sets at different $j$ are
disjoint, since two different dates hitting $t$ would give a
period. This also handles different durations at fixed $j$.
Distinct receivers in any antichain cannot share a source.
Each source contributes $1/a_j\ge w_j/t$, and $a_j\le2^N$
for $j\le (N-\log t)/(\beta+.01)$. Divide by the sum of
reciprocals of odd integers up to $2^N$, asymptotic to
$N\ln 2/2$. The basin $V$ of one is invariant in both directions under $T$,
so [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b) gives its natural density]] $\rho$.
The even count through $X$ is exactly the total count through
$X/2$. Thus the odd count is $\rho X/2+o(X)$, and partial
summation gives the same proportion $\rho$ in odd harmonic mass.
For any finite such antichain of receivers in $F$
that visit one, this proves
$$
                  \rho\ \ge\
          \frac{2\cdot .00399}{S(\beta+.01)\ln2}\sum_t\frac1t.   \tag{F}
$$


The coefficient in (F) exceeds $2^{-72}$ by $\ln2<.694$ and
$\log_2 3>1.58496$. This is the factor used in [the count](_proof.md).
