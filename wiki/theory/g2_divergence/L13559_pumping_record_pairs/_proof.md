---
name: theory/g2_divergence/L13559_pumping_record_pairs/_proof
desc: |
  The proof of L13559: the two families of record pairs whose binary
  numerals differ by the length of one run; why they exist for every
  threshold and every period; the inequality that a max-plus reader
  without a negative cycle on one digit satisfies when a long run of
  that digit is made longer by a multiple of its periods; and the
  reader with three states that falls on every pair of one family.
  Complete on the page.
tags: []
sources: []
created: 2026-12-03T09:24:59Z
updated: 2026-12-03T09:24:59Z
---

# theory/g2_divergence/L13559_pumping_record_pairs/_proof

[[theory/g2_divergence/L13559_pumping_record_pairs/_index|..]]

This page proves
[[theory/g2_divergence/L13559_pumping_record_pairs/_index|L13559]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem.

$T$ is the shortcut map, and $y=x+1$ throughout. A **record pair** is
a pair of positive integers $(x,x')$ with $x'=T^t(x)$ for some
$t\ge1$ and $x'>T^s(x)$ for $0\le s<t$. $\theta=\log_2\tfrac32$,
which is irrational.

## 1. The pairs

Let $K\ge1$ and $a\ge1$ be integers, $t=K+a$, and suppose

$$
D=3^K-2^t>0 .
$$

$D$ is odd, so there are integers $N\ge1$ with
$D\mid(2^a-1)(2^N-1)$: every multiple of the order of 2 modulo
$D/\gcd(D,2^a-1)$. For such an $N$ put

$$
M=\frac{(2^a-1)(2^N-1)}D,\qquad x=2^a\,(2^KM-1),\qquad x'=3^KM-1 .
$$

**Clause (a).** $x'=T^t(x)$, along $a$ even steps and then $K$ odd
steps; $(x,x')$ is a record pair; and $y'-y=(2^a-1)\,2^N$.

*Proof.* $x/2^i$ is even for $i<a$, so the first $a$ steps are even
and reach $2^KM-1$. For $i<K$ the integer $2^{K-i}3^iM-1$ is odd and
$T$ sends it to $2^{K-i-1}3^{i+1}M-1$; after $K$ such steps the value
is $3^KM-1$. Next,
$x'-x=(3^K-2^t)M+2^a-1=(2^a-1)(2^N-1)+2^a-1$. Finally the terms of
the even steps are at most $x$, the terms of the odd steps increase to
$x'$, and $x'>x$. $\square$

## 2. The two shapes

**Clause (b), zeros.** Suppose moreover that

$$
0<\Delta<D,\qquad\Delta=2^{t+a}-3^K,
$$

and let $n\ge0$ be the integer with $2^{-n-1}<\Delta/D<2^{-n}$. If
$N\ge n+a+2+\log_2D$, then in binary

$$
y=1\,0^n\,s,\qquad y'=1\,0^{n+a}\,s,
$$

for one word $s$ of $N-n$ digits that begins with 1.

*Proof.* $D$ and $\Delta$ are odd, and $D=\Delta$ would give
$2\cdot3^K=2^t(2^a+1)$ with $t\ge2$; so $\Delta/D$ is not a power of
$\tfrac12$ and $n$ exists. $D+\Delta=2^t(2^a-1)$, so
$2^tM=(D+\Delta)(2^N-1)/D$ and

$$
y=2^tM-2^a+1=2^N+S,\qquad S=\frac{\Delta\,(2^N-1)}D-2^a ,
$$

an integer. $S<2^N\Delta/D<2^{N-n}$. And $S\ge2^{N-n-1}$ is
$2^N(\Delta/D-2^{-n-1})\ge\Delta/D+2^a$; the bracket is
$(2^{n+1}\Delta-D)/(2^{n+1}D)\ge1/(2^{n+1}D)$ and the right side is
below $2^{a+1}$, so the bound on $N$ suffices. Hence $S$ has exactly
$N-n$ binary digits, $y=2^N+S$, and by clause (a) $y'=2^{N+a}+S$.
$\square$

**Clause (b), ones.** Suppose instead that
$\Delta'=3^K-2^{t+a}>0$ and $\Delta'<D/2$, and let $n\ge1$ be the
integer with $2^{-n-1}<\Delta'/D<2^{-n}$. If $N\ge n+a+1+\log_2D$,
then

$$
y=1^n\,0\,r,\qquad y'=1^{n+a}\,0\,r,
$$

for one word $r$ of $N-n-1$ digits.

*Proof.* $D$ and $\Delta'$ are odd and $\Delta'<D/2$, so
$\Delta'/D$ is not a power of $\tfrac12$ and $n\ge1$ exists.
$D-\Delta'=2^t(2^a-1)$, so $y=2^N-Z$ with
$Z=\Delta'(2^N-1)/D+2^a$. Then $Z>2^{N-n-1}$, because
$2^N(\Delta'/D-2^{-n-1})>0>\Delta'/D-2^a$; and $Z<2^{N-n}$, because
$2^N(2^{-n}-\Delta'/D)\ge2^N/(2^nD)>2^a$ by the bound on $N$. So
$2^N-2^{N-n}<y<2^N-2^{N-n-1}$: $y$ has $N$ digits, the first $n$ are
ones, the next is zero, and the last $N-n-1$ are those of
$2^{N-n}-Z$, which is below $2^{N-n-1}$. For $y'=2^{N+a}-Z$ the same
holds with $n+a$ ones and the same last digits. $\square$

In both shapes the digits of $y$ and $y'$ below the run that differs
are the same, and the digit above them is a one in the first shape
and the zero below a one in the second. So $v_2(y')=v_2(y)$.

## 3. Every threshold and every period

**Clause (c).** For all integers $n_0\ge1$ and $\sigma\ge1$ there are
infinitely many pairs $(K,a)$ of the first shape, and infinitely many
of the second, with $\sigma\mid a$ and $n\ge n_0$.

*Proof.* $3^K=2^{K(1+\theta)}$, so $D>0$ is $K\theta>a$ and
$\Delta>0$ is $K\theta<2a$. As $\theta$ is irrational, the numbers
$K\theta$ are dense modulo $2\sigma$: there are infinitely many $K$
with $K\theta=2\sigma q-\varepsilon$, $q\ge2$ an integer and
$0<\varepsilon<2^{-n_0-1}$. Take $a=\sigma q$. Then
$\Delta/3^K=2^\varepsilon-1\le\varepsilon$ and
$D/3^K=1-2^{\varepsilon-a}\ge\tfrac12$, so
$0<\Delta/D\le2\varepsilon<2^{-n_0}$ and $n\ge n_0$. For the second
shape take $K\theta=2\sigma q+\varepsilon$:
$\Delta'/3^K=1-2^{-\varepsilon}<\varepsilon$ and
$D/3^K=1-2^{-a-\varepsilon}\ge\tfrac12$. $\square$

## 4. Readers that cannot lose on a longer run

A **max-plus reader** of dimension $d$ is given by a row $u$, a
column $v$ and two $d\times d$ matrices $M_0,M_1$ with entries in
$\mathbb R\cup\{-\infty\}$. Its value $G(w)$ on a binary word $w$ is
the largest weight of a walk: a choice of states
$q_0,\dots,q_{|w|}$, with weight
$u_{q_0}+\sum_iM_{w_i}[q_{i-1},q_i]+v_{q_{|w|}}$, or $-\infty$ if
every walk has an entry $-\infty$. It reads the digits of $y$ in one
fixed order, from the highest or from the lowest. Its **0-graph** has
an edge $i\to j$ of weight $M_0[i,j]$ for each finite entry; likewise
its 1-graph. A deterministic automaton with real edge weights is the
case of one finite entry in each row of each matrix, and a maximum of
finitely many readers is a reader.

**Lemma 4.1.** Let $G$ be a max-plus reader of dimension $d$ whose
0-graph has no cycle of negative weight, and $c$ a multiple of
$\operatorname{lcm}(1,\dots,d)$. Then
$G(p\,0^{k+c}\,s)\ge G(p\,0^k\,s)$ for all words $p,s$ and every
$k\ge d$. The same holds for runs of ones when the 1-graph has no
cycle of negative weight.

*Proof.* If $G(p\,0^k\,s)=-\infty$ there is nothing to prove. Take a
walk that attains it. Along $0^k$ it has $k\ge d$ edges and $k+1>d$
states, so it visits a state twice and contains a cycle of the
0-graph, of some length $l\le d$ and weight at least 0. Going round
that cycle $c/l$ more times gives a walk for $p\,0^{k+c}\,s$ of
weight at least the old one. The order of reading plays no part.
$\square$

**Clause (d).** Let $G_1,\dots,G_m$ be max-plus readers of dimension
at most $d$. Suppose that none of them has a cycle of negative weight
in its 0-graph, or that none has one in its 1-graph. Then there are
infinitely many record pairs $(x,x')$ with $v_2(x'+1)=v_2(x+1)$ and
$G_k(x'+1)\ge G_k(x+1)$ for every $k$.

*Proof.* In the first case take pairs of the first shape with
$n\ge d$ and $\operatorname{lcm}(1,\dots,d)\mid a$, by clause (c),
and apply Lemma 4.1 with $p=1$, the run $0^n$ and $c=a$. In the
second case take the second shape, the run $1^n$ and $p$ empty.
$\square$

This covers every reader all of whose finite weights are at least 0,
of any dimension, with any number of walks.

## 5. A reader that the pairs do not defeat

For $y\ge1$ let $|y|$ be its number of binary digits and $z(y)$ the
length of the run of zeros after its leading run of ones, 0 if there
is none. Put

$$
G(y)=\max\bigl(0,\ |y|-1-2\,z(y)\bigr).
$$

It is the maximum of 0 and of one deterministic automaton with three
states that reads from the highest digit, with the initial weight
$-1$: weight 1 on each digit, except $-1$ on each zero of the first
run of zeros. The states are the leading run of ones, the first run
of zeros, and the rest. So $0\le G(y)\le\log_2y$, and its 0-graph has
a cycle of weight $-1$.

**Clause (e).** On every pair of the first shape with $n\ge1$,
$G(y')<G(y)$.

*Proof.* $|y|-1=N$ and $z(y)=n$; $|y'|-1=N+a$ and $z(y')=n+a$. So
$G(y)=N-2n$ and $G(y')=\max(0,N-2n-a)$. And $N-2n>0$: the bound on
$N$ gives $N>n+\log_2D$, and $2^n<D/\Delta\le D$. $\square$

So the hypothesis of clause (d) cannot be replaced by "bounded below
on the positive integers".
