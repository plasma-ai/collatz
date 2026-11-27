---
name: theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_proof
title: Proof of single-clock-edit redundancy
desc: Integer negative anchors exclude even edits and give an exact odd-only donor price for every paying odd insertion or deletion.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: '2026-10-27T00:00:00Z'
---

# Proof of single-clock-edit redundancy

***

## Verification record

This is a complete author-recorded proof of
[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_index|L8721]], at tier 0.
It uses elementary integer arithmetic and the displayed branches, with no
external mathematical premises. The [local evidence](evidence/_index.md)
checks finite instances and controls. There is no independent review or
formal verification, and no extension to several clock edits is asserted.

## Definitions and elementary facts

Let $E(n)=n/2$ and $O(n)=(3n+1)/2$. A native word uses $E$ on even
inputs and $O$ on odd inputs, and acts from left to right. The same formulas
also define formal affine evaluations on rational inputs.
For $m>0$ put $\kappa(m)=2^t m/3^t$, where $t=v_3(m)$.
If $\kappa(m)$ is even, it is a positive even $3$-free canonical rank.
Its head has the native path

$$\kappa(m)-1\ \xrightarrow{O^t}\ m-1.$$

Indeed, the shifted state after $h<t$ steps is
$3^h2^{t-h}(m/3^t)$ and is even, so each input to an odd step is odd.
Also $\kappa(m)\le m$.

Fix $R=2^i w$, $i\ge2$, $\gcd(w,6)=1$, $U=3^i w$.
The original head reaches its first even state $U-1$ by $O^i$.
For positive odd $U'$ divisible by $3$, the incoming head of rank
$Q=\kappa(U')$ similarly reaches its first even state $U'-1$.
All clocks below start at these respective first even states, and the
rank to be paid is always this original $R$.

A useful denominator fact is the following. The first prescribed letter
that violates parity on an integer produces a reduced denominator $2$.
For a later reduced rational $N/2^d$, with $N$ odd and $d\ge1$,
either branch doubles that denominator. Consequently an integer formal
endpoint from an integer input implies that every letter was native.

## Cancellation and empty prefixes

Cancel the common suffix $S$ using the injectivity of its affine map.
Call $A O$ on the original and $A$ on the incoming path a deletion;
call $A$ on the original and $A O$ on the incoming path an insertion.
The analogous terminology applies to $E$.

If $A$ is empty, an $E$ deletion or insertion requires respectively
$U'=(U+1)/2$ or $U'=2U-1$. Neither is divisible by $3$.
An $O$ deletion or insertion requires respectively $U'=3U/2$ or
$U'=2U/3$. The first is not an integer and the second is even;
neither is a canonical first-even shift. Hence $A$ is nonempty.

Write $j=|A|$, let $r$ count its odd letters, and put $e=j-r$.
Since $A$ starts with $E$, $e\ge1$. Define $D$ by

$$A(U-1)=\frac{3^rU+D}{2^j}.$$

Starting with $D=-1$, an $E$ leaves $D$ unchanged, and an $O$ at
zero-based position $h$ replaces $D$ by $3D+2^h$. Since the first
letter is $E$, induction gives $D\ge-1$.

## Even edits are impossible

Set $a=D/3^r$. An $E$ deletion requires $U'=(U-a)/2$;
an $E$ insertion requires $U'=2U+a$. In either case $a$ is integral:
its denominator divides a power of $3$, while the meeting equation
makes it integral directly or after multiplication by $2$.
The formal identity is

$$A(-a-1)=0.$$

The denominator fact makes this a native integer path. The only integer
preimage of $0$ is $0$ under $E$; the $O$ preimage is $-1/3$.
Working backwards forces $A$ to consist entirely of $E$ and $a=-1$.
The two possible shifts are again $(U+1)/2$ and $2U-1$, neither
divisible by $3$. Thus no canonical even edit occurs.

## Odd anchors and the donor

For an $O$ edit set

$$a=\frac{D+2^j}{3^r}.$$

The meeting equations are

$$
\begin{array}{ll}
\text{deletion, actual }AO\text{ and incoming }A:
   &U'=(3U+a)/2,\\
\text{insertion, actual }A\text{ and incoming }AO:
   &U'=(2U-a)/3.
\end{array}
$$

They make $a$ an integer. Since $D\ge-1$ and $j\ge1$, it is positive.
Now

$$A(-a-1)=-1.$$

The denominator fact makes this a native negative integer path.
In reverse absolute values, an $E$ inverse doubles and an $O$ inverse
sends $z\ge1$ to $(2z+1)/3\le z$. There are $e$ even letters, so

$$a+1\le2^e.\tag{1}$$

Let $y=A(U-1)>0$. Subtracting the anchor evaluation gives

$$y+1=3^r\frac{U+a}{2^j},\qquad 2^j\mid U+a.\tag{2}$$

We prove that $Q_*:=\kappa(y+1)$ is canonical and less than $R$ in
every paying case. This meets the original at clock $j$.

## All valuation cases

Put $k=v_3(a)$ and $a=3^k h$, where $3\nmid h$.
For a deletion, $2U'=3U+a$ and $3\mid U'$ force $k\ge1$.
If $k\le i$, then

$$Q=2^{k-1}(3^{i+1-k}w+h)>2^i w=R.$$

The expression in parentheses is not divisible by $3$, so its valuation
is exact. The strict comparison follows already from its first term,
whose ratio to $R$ is $(3/2)^{i+1-k}>1$.
Thus a paying deletion has $k\ge i+1$.

For an insertion, $3U'=2U-a$ and $9\mid U$ force $k\ge2$.
First treat either direction when $k\ge i$. Write

$$\frac{U+a}{2^j}=3^i v,\qquad
w=2^jv-\frac a{3^i},$$

with $v$ a positive integer. Equation (2) gives
$Q_*\le2^{i+r}v$ and makes $Q_*$ canonical. Since $e\ge1$,

$$\frac a{3^i}\le\frac{2^e-1}{3^i}
<2^r(2^e-1)v.$$

As $j=e+r$, this is exactly $2^{i+r}v<R$. Hence $Q_*<R$.

The only remaining algebraic case is insertion with $2\le k<i$.
Write $(U+a)/2^j=3^k v$, where $v$ is positive and $3$-free.
The exact valuations give

$$Q=2^{k-1}(2^{j+1}v-3h),\qquad Q_*=2^{k+r}v.$$

By (1) and $k\ge2$,

$$3h\le\frac{2^e-1}{3}
<2^{r+1}(2^e-1)v.$$

Therefore

$$Q-Q_*=2^{k-1}\bigl(2^{r+1}(2^e-1)v-3h\bigr)>0.$$

Under the paying hypothesis this gives $Q_*<Q<R$. This comparison
does not presume that such a paying case is realized in a finite scan.

In every possible paying case, the canonical-head identity now proves
that $Q_*-1$ reaches $y$ in $v_3(y+1)$ native odd steps. For a deletion,
this actual clock $j$ precedes the edited step at clock $j+1$. For an
insertion with empty common suffix, $y$ is the actual merger itself;
the donor need not meet at a strictly earlier actual clock. A common
suffix does not change the donor or its comparison with $R$.

## Scope and controls

The conclusion supplies an odd-only donor for the unchanged original.
It does not assert ordinary forward-normalization payment or a classification
of multiple insertions, deletions, or arbitrary substitutions.

For a literal insertion fixture, $R=484$, $U=1089$, $U'=705$,
and actual/incoming words $E^6$, $E^6O$ meet at $17$.
Here $Q=470<R$, and the odd-only donor $Q_*=8$ also meets at
actual clock $6$. For $(3x-1)/2$ the same native words end at
$17,16$; for $(5x+1)/2$ they end at $17,28$.
These controls concern these fixed inputs and words only, not all possible
identities for either changed map.
