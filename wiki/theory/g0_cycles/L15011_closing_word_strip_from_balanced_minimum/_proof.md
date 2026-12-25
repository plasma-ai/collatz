---
name: theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_proof
desc: |
  Rotate at a maximum of the discrepancy to bound the resulting
  carry by the carry of the balanced word. The product around
  the balanced cycle gives floor(rho_minus/D) <= M. Distinct
  cycles have distinct odd least elements.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_proof

[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|..]]

***

This page proves
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011]].
It uses clause (a) and the argument of section 3 of the proof of
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573, the pinning law, whose cycles and least elements this claim bounds again]],
and three items of the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]]:
F3 (the rotation identity), F4 (closing words are the traversals
of integer cycles, for both signs) and the remark of its section 2
(the trivial cycle has $K/A=1/2$). It does not use the statement of
L13571, and it uses no published theorem.

## 0. Conventions

Those of the statement. $1\le K\le A$ are integers, $W(A,K)$ is the
cell, $S(w)$ the carry, $\Delta=2^A-3^K$, $D=|\Delta|$ and
$\sigma=\Delta/D\in\{1,-1\}$; $D\ge1$ because $2^A\ne3^K$.
$\operatorname{rot}w=b_1\cdots b_{A-1}b_0$. A cycle is a periodic
orbit in the positive integers. For a word with letters 1 at the
positions $E_0<E_1<\cdots<E_{K-1}$, the letter 1 at $E_j$ has
$K-1-j$ letters 1 after it, so

$$
S(w)=\sum_{j=0}^{K-1}3^{\,K-1-j}\,2^{E_j}.                     \tag{0.1}
$$

Each coefficient $3^{K-1-j}$ is positive, so $S$ grows when any
$E_j$ grows and the others stay. Put
$q_j=\lfloor jA/K\rfloor$ for every integer $j\ge0$. Then
$q_{j+K}=q_j+A$, and $q_{j+1}-q_j\ge\lfloor A/K\rfloor\ge1$, so
$q_0=0<q_1<\cdots<q_{K-1}<A$. The **balanced word** $c$ has its
letters 1 at $q_0,\dots,q_{K-1}$, and by (0.1)
$S(c)=\rho_-$. $Q=\lfloor\rho_-/D\rfloor$ and
$M=\lfloor1/|2^{A/K}-3|\rfloor$.

## 1. The rotation lemma

**Lemma 1.** Every $w\in W(A,K)$ has a rotation $v$ with
$S(v)\le\rho_-$.

*Proof.* Let the letters 1 of $w$ stand at $p_0<\cdots<p_{K-1}$,
and extend by $p_{i+K}=p_i+A$ for every integer $i\ge0$. Put
$g(i)=Kp_i-Ai$. Then $g(i+K)=K(p_i+A)-A(i+K)=g(i)$, so $g$ has
period $K$. Choose $i^*\in\{0,\dots,K-1\}$ at which $g$ is largest;
by the period, $g(i^*+j)\le g(i^*)$ for every $j\ge0$. Let
$v=\operatorname{rot}^{p_{i^*}}w$. Its letters 1 stand at
$E_j=p_{i^*+j}-p_{i^*}$, $0\le j<K$, which increase and lie in
$[0,A)$ because $p_{i^*+K-1}<p_{i^*+K}=p_{i^*}+A$. Now

$$
KE_j-Aj=g(i^*+j)-g(i^*)\le0,
$$

so $E_j\le jA/K$ and, $E_j$ being an integer, $E_j\le q_j$. By
(0.1) and the positivity of its coefficients,
$S(v)\le\sum_j3^{K-1-j}2^{q_j}=\rho_-$. ∎

The lemma is not new. It is part of
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Lemma 5 of Halbeisen and Hungerbühler (1997), which has no condition on the sign of $\Delta$ and proves also that the balanced word attains the bound]];
the paper's proof rotates at the largest gap below the line of slope
$K/A$, where this one rotates at a maximum of $g$. The proof of
[[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780 takes the same step for its minimum clause at $\Delta>0$]].
The lemma is proved here in full, so the claim rests on neither.

## 2. Clause (a)

Let $w$ close. By L13573(a), the $A$ successive values starting
from $S(w)/D$ of a cycle $C$, of $T$ when $\Delta>0$ and of $T'$
when $\Delta<0$, have the parities $w$, and the least element $m$ of
$C$ is odd. By F4(a) these values are the integers
$x_t=S(\operatorname{rot}^tw)/D$, $0\le t<A$, and $x_0$ returns to
itself after $A$ steps. So $C=\{x_0,\dots,x_{A-1}\}$ and
$m=\min_tx_t$. The rotation $v=\operatorname{rot}^{p_{i^*}}w$ of
Lemma 1 is one of the $\operatorname{rot}^tw$, so

$$
m\le\frac{S(v)}D\le\frac{\rho_-}D ,
$$

and $m\le Q$ because $m$ is an integer. ∎

## 3. Clause (b)

If $Q=0$ there is nothing to prove, since $M\ge0$. Let $Q\ge1$.

*The rational cycle of $c$.* Put
$y_t=S(\operatorname{rot}^tc)/D$ for every integer $t\ge0$. The
carry of a word with a letter 1 is positive, so $y_t>0$, and
$y_{t+A}=y_t$. The first letter of $\operatorname{rot}^tc$ is
$c_t$, indices modulo $A$, so F3 gives
$2S(\operatorname{rot}^{t+1}c)=3^{c_t}S(\operatorname{rot}^tc)+c_t\Delta$;
dividing by $2D$,

$$
y_{t+1}=\frac{3^{c_t}y_t+\sigma c_t}2 .
$$

So $y_{t+1}/y_t$ is $1/2$ when $c_t=0$ and
$(3/2)\bigl(1+\sigma/(3y_t)\bigr)$ when $c_t=1$. The product of the
$A$ ratios for $0\le t<A$ is $y_A/y_0=1$, and $c$ has $K$ letters 1,
so

$$
\prod_{t<A:\ c_t=1}\Bigl(1+\frac\sigma{3y_t}\Bigr)=\frac{2^A}{3^K}.
                                                              \tag{3.1}
$$

*The one-phases of $c$.* The $t<A$ with $c_t=1$ are the $q_i$,
$0\le i<K$. The letters 1 of $\operatorname{rot}^{q_i}c$ stand at
$q_{i+j}-q_i$, $0\le j<K$: for $i+j<K$ this is the position
$q_{i+j}$ moved back by $q_i$, and for $i+j\ge K$ it is the position
$q_{i+j-K}$ moved forward by $A-q_i$, which equals $q_{i+j}-q_i$
because $q_{i+j}=q_{i+j-K}+A$. These positions increase, and
$\lfloor x+y\rfloor\ge\lfloor x\rfloor+\lfloor y\rfloor$ with
$x=iA/K$, $y=jA/K$ gives $q_{i+j}-q_i\ge q_j$. By (0.1),
$S(\operatorname{rot}^{q_i}c)\ge\rho_-=S(c)$, that is

$$
y_t\ge y_0=\frac{\rho_-}D\ge1\qquad\text{whenever }c_t=1.      \tag{3.2}
$$

*The case $\Delta>0$.* Then $\sigma=1$, and by (3.2) each of the
$K$ factors of (3.1) is at most $1+1/(3y_0)$. So
$2^A/3^K\le\bigl(1+1/(3y_0)\bigr)^K$, and taking positive $K$-th
roots, $2^{A/K}\le3+1/y_0$. As $2^{A/K}>3$, this reads
$y_0\le1/(2^{A/K}-3)$.

*The case $\Delta<0$.* Then $\sigma=-1$, and by (3.2) each factor of
(3.1) is at least $1-1/(3y_0)\ge2/3>0$. So
$2^A/3^K\ge\bigl(1-1/(3y_0)\bigr)^K$, and taking positive $K$-th
roots, $2^{A/K}\ge3-1/y_0$. As $2^{A/K}<3$, this reads
$y_0\le1/(3-2^{A/K})$.

In both cases $\rho_-/D=y_0\le1/|2^{A/K}-3|$, and taking integer
parts, $Q\le M$. ∎

## 4. Clause (c)

By F4(c) the closing words of the cell correspond to the points of
the cycles that are met, and $H$ is the sum of their least periods.
The points $x$ of a cycle that is met satisfy $T^A(x)=x$ (or
$T'^A(x)=x$), so its least period divides $A$ and is at most $A$.
Distinct cycles are disjoint, so they have distinct least elements.
By clause (a) these are odd integers in $[1,Q]$, of which there are
$\lceil Q/2\rceil$. Hence $H\le A\lceil Q/2\rceil$.

Now let $\Delta>0$ and $A\ne2K$, let $X_0\ge0$ be an integer, and
suppose that every positive integer up to $X_0$ reaches 1 under $T$.
As in section 3 of the proof of L13573: a cycle of $T$ with an
element at most $X_0$ contains 1, so it is the cycle $\{1,2\}$,
whose traversals have $K/A=1/2$ by the remark of section 2 of the
proof page of L13571; as $A\ne2K$, it is not met. So the least
elements of the cycles that are met are odd integers in
$(X_0,Q]$. When $Q\ge X_0$ there are
$\lceil Q/2\rceil-\lceil X_0/2\rceil$ of them, since
$\lceil n/2\rceil$ counts the odd integers in $[1,n]$ for an
integer $n\ge0$; when $Q<X_0$ there are none, and then
$\lceil Q/2\rceil-\lceil X_0/2\rceil\le0$. Hence
$H\le A\max\bigl(0,\lceil Q/2\rceil-\lceil X_0/2\rceil\bigr)$. ∎

The hypothesis on $X_0$ is used as stated and is not proved here.

## 5. The comparison with L13573(b)

For an integer $Q\ge0$, $\lceil Q/2\rceil\le Q$, so by clause (b)
$A\lceil Q/2\rceil\le AM$. For the second bound: if $Q\le X_0$ the
left side $A\max(0,\lceil Q/2\rceil-\lceil X_0/2\rceil)$ is 0; if
$Q>X_0$, the number $\lceil Q/2\rceil-\lceil X_0/2\rceil$ of odd
integers in $(X_0,Q]$ is at most $Q-X_0\le M-X_0$. In both cases
$A\max(0,\lceil Q/2\rceil-\lceil X_0/2\rceil)\le A\max(0,M-X_0)$. ∎

## 6. What the proof does not give

The bound $H\le A\lceil Q/2\rceil$ excludes no closing word on a
strip cell with $A\le300$: $Q\ge2$ there, by computation, and the
bound allows $H\ge A$. The second sentence of clause (c) is
conditional on its cutoff, and its bound is 0 only when no odd
integer lies in $(X_0,Q]$. With $X_0=1$, which needs no computation,
these are the cells with $Q\le2$. The ratio $Q/M$ is computed
at the cells named on the card, and no limit of it is proved here;
the card names the limit that L86 and L363 give on the best
approximations of $\log_23$.
