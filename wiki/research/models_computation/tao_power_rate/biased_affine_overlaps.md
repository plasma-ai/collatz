---
name: research/models_computation/tao_power_rate/biased_affine_overlaps
title: Affine overlaps of a biased parity law
desc: |
  A report on a bounded high moment of the Hellinger affinity
  over all odd slopes and translations modulo a power of two.
  When the current slope is one, a run of equal letters affects
  the next displacement through its length and odd count.
tags: []
sources: []
created: 2026-12-23T02:39:34Z
updated: 2026-12-23T02:39:34Z
---

# Affine overlaps of a biased parity law

***

How many affine permutations preserve much of a biased law on
parity words? The working proof *How many affine changes preserve
a biased parity law?* reports a bound independent of the length.

Use the shortcut $T(x)=(3^e x+e)/2$, $e=x\bmod2$. Write $J_t(x)$
for the count of odd departures before $t$ and take
$R_n=\mathbb Z/2^n\mathbb Z$, $n\ge1$. For $0<p<1$, $p\ne1/2$, put
$$
 f_n(x)=\sqrt{p^{J_n(x)}(1-p)^{n-J_n(x)}},\qquad
 A_n(a,B)=\sum_{x\in R_n} f_n(x)f_n(ax+B).
$$
The reported bound is
$$
           \sum_{a\in R_n^\times}\sum_{B\in R_n} A_n(a,B)^Q\le C
$$
for some positive integer $Q$ and finite $C$, uniformly in $n$
and for $p$ in a fixed compact subset of $(0,1)\setminus\{1/2\}$.
At bias $1/2$ every summand is one.

## What a pair determines

First take $Y=3^d X+B$ with integer $|d|\le20n$, including
$d=0$ for translations. Give the pair mass $f_n(X)f_n(Y)$.
Let $M$ count disagreements and $N$ the positions $t<n$ with
$D_t=d+J_t(Y)-J_t(X)\ne0$. At each entrance to zero, including
an initial zero, take the entire agreement run, of length $g$,
up to the next disagreement or the end. Charge
$$
 L=\min\{n-t-g,\lceil2\log_2(g+1)\rceil\},\qquad U=M+N+\sum L.
$$
For fixed $n,d$ every pair describes $B$. For $u\ge0$ at most
$2^{K(u+1)}$ descriptions occur with $U\le u$ across all $B$.
For each $B$ the mass on $U\ge u$ is at most $C_1e^{-c_1u}$.
The constants are uniform on the same compact sets.

In the inverse parity sums the terms inside these runs cancel.
For a given length, only the common odd count affects later terms.
With $r$ letters remaining, the count modulo $2^r$ suffices.
Each disagreement costs a factor $2\sqrt{p(1-p)}$ in mass.
Away from zero the argument takes a rational representative of
the current slope with least possible height. At large height,
two different initial words compatible with the same later
letters, counts and signed disagreements would give a smaller
representative. At small height, agreement forces an input bit.

At zero, a test of length $L$ after the run sees a displacement
$3^j z$ for a known odd $z$ and the count $j$ in the last half
of the run. For $L\ge3$ the two test words determine $j$ modulo
$2^{L-2}$. Its binomial law makes few disagreements in a long
test unlikely. Selecting disjoint tests at run midpoints leaves
the needed letters independent.

## Summing over maps

Large affinity forces a short description. Counting descriptions
gives a bounded moment over translations. At each positive integer
order, expansion and Cauchy bound the moment over intercepts at
any odd slope by the one at slope one.

For the remaining sum over slopes the text bounds the maximum
over intercepts. Fix a sufficiently small $\epsilon>0$. If no
$3^d$ with $|d|\le\epsilon n$ agrees with the slope through
at least $n/8$ bits, the maximum decays exponentially in $n$.
With exactly $b\ge n/8$ bits of agreement for such a $d$, it
decays exponentially in $|d|+n-b$. The key step uses descriptions on
consecutive blocks of lengths $t=\min(b,n-b)$ and $b$ when
$0<t$ and $|d|\le t$. A further $O(\log(2+t))$ bits recover
$Y-3^d X$ to $t+b$ bits, hence $X$ to $t$ bits. Each prescribed
value of those $t$ bits has exponentially small probability under
the left law. The
[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof|full derivation]]
gives the two description bounds in (4), and the recovery at
the higher precision in (13).

## Reading and scope

This page reports a GPT-6 working proof. The GPT-6 card author
read the entire text and derived both the description estimate
and the affine moment for the
[[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|claim card]].
A Fable 5.2 reader independent of the writer and the card author
checked the working proof, including the sparse descriptions
and the recovery of the displacement. A separate Opus 5.5
reader checked the derivation for the card. This report carries
no filed verification record or tier.

For $\kappa=\log_3 2$, take $p=\kappa$. Pairs with both counts
at least $\kappa n$ number at most $2^{H_2(\kappa)n}A_n(a,B)$
for each map, where $H_2$ is binary entropy. A single exceptional
history could give just one pair per map. Many starts feeding
into the same history may repeat that pair after joining it.
Before joining it they need not have the required counts.
The estimate gives no control of that individual history.
