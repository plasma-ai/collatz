---
name: theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/_proof
desc: |
  At mismatches the adjusted count follows a biased walk. A table
  of three successive waits bounds the mean cost away from zero.
  At zero, the random odd count in a long wait makes a second long
  wait unlikely. A height bound then controls the total delay.
tags: []
sources: []
created: 2026-12-23T03:05:15Z
updated: 2026-12-23T03:05:15Z
---

***

For [[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/_index|L14428]],
we use the
[[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/_index|exact finite table]]
and derive the probability estimates below. Keep shortcut dates
and indices of mismatches separate. A wait counts agreements only.

## 1. The walk at mismatches

For every $h$, the first $h$ parity bits specify one residue
modulo $2^h$. Indeed, changing the start by $2^h z$ preserves
those bits and adds $3^{J_h}z$ at date $h$, by induction on the
steps. The two lifts of a residue therefore have opposite next
bits. This proves the bijection by induction from $h=0$.
Nested residues give a unique $X\in\mathbb Z_2$ for the infinite
sequence of independent bits with odd probability $3/4$.

At date $t$ use the level and offset
$$
 a_t=j_0+J_t(X)-J_t(Y),\qquad
 E_t=3^{a_t}(T^tY+1)-(T^tX+1).
$$
At level $a$ and offset $E$ let $x,y$ be the two parity bits.
The shortcut identity for a state $z$ of parity $x$ is
$2(Tz+1)=3^x(z+1)+1-x$. Hence
$$
 a'=a+x-y,\qquad 2E'=3^xE+3^{a'}(1-y)-(1-x).
 \tag{1}
$$
A mismatch is known before reading $x$ since $y=x+E\bmod 2$.
The four updates are
$$
\begin{array}{c|c|c}
 xy & a' & E'\\ \hline
 11 & a & 3E/2\\
 00 & a & (E+3^a-1)/2\\
 10 & a+1 & 3(E+3^a)/2\\
 01 & a-1 & (E-1)/2 .
\end{array}
$$
The bits determine $a,E$ at the next date without any use of
future bits. At $a=0$, $E=0$ gives permanent agreement and a
merger. For $a=0$, $E\ne0$ the wait is exactly $v_2(E)$.

For $a\ne0$ put
$$
 v(a)=v_2(3^a-1)=
 \begin{cases}1 & a\text{ odd},\\ 2+v_2(a) & a\text{ even}.\end{cases}
$$
Odd powers are $3\bmod 8$, and even powers are $1\bmod 8$.
Factoring the difference of squares at each doubling gives
the formula, unchanged by negating $a$. If $v_2(E)<v(a)$,
every agreement lowers the valuation by one until the next
mismatch. Otherwise exactly one agreement branch leaves
$2^{v(a)}\mathbb Z_2$ at each trial, with probability at
least $1/4$. On leaving, the valuation is $v(a)-1$.
Thus the wait is bounded in law by $v(a)-1$ plus a geometric
variable of mean four on the positive integers. In particular
the conditional mean is at most $w(a)=v(a)+3$. An infinite
wait away from a merger has probability zero, even taking
the union over starting dates.

Write $Z_i$ for the level before mismatch number $i$, starting
with $Z_0=j_0$. Equivalently $Z_i$ is the level after $i$
mismatches, including the wait there. The change has law $+1$
with probability $3/4$ and $-1$ with probability $1/4$.
The signs are fresh because the decision to use a bit for a
mismatch precedes its exposure. After merger continue the walk
with independent signs. Its transition operator is
$$
 Pf(a)=\tfrac14(3f(a+1)+f(a-1)).
$$

## 2. Cost of three mismatches

Let $W_i$ count the agreements immediately following mismatch $i$,
so its level is $Z_{i+1}$. First suppose the level $a$ just
before a mismatch has both neighbors nonzero. Put $r=a\bmod2$
in $\{0,1\}$. At least one of the two possible successor offsets
has valuation at most $r$. Otherwise $E+3^a$ and $E-1$ would
both be divisible by $2^{r+2}$, whereas
$v_2(3^a+1)=1+r$. Both neighbors have $v>r$. It follows that
the conditional expected following wait is at most
$$
 o(a)=\tfrac14\max\{3w(a+1)+r,\ 3r+w(a-1)\}.
 \tag{2}
$$

Clip $v$ at 12, using 12 for the residue of zero, and write
$v_c,w_c,o_c$ for these table functions. They and $3^a\bmod
4096$ are periodic modulo 1024 by the valuation formula. The
actual wait at zero has no such bound.

At precision $h$ the table retains $a\bmod1024$, $E\bmod 2^h$
and a budget $s\in\{0,1,2,3\}$. It counts the current wait,
then $s$ mismatches with their following waits. At $h=0$ use
the value
$$
 w_c(a)+e_s(a),\qquad e_0=0,\qquad e_s=o_c+P e_{s-1}\quad(s>0).
$$
At $h>0$, if $E$ is odd and $s=0$, stop with value zero.
Otherwise take the average of the next values with weights
$3/4,1/4$ for $x=1,0$ in (1), adding one on agreement.
Decrease $h$ by one and decrease $s$ only on a mismatch.
The division by two in (1) leaves exactly the required precision.

Let $M(a)$ be the maximum at $s=3,h=12$ over odd $E$.
The initial bit is a mismatch, so this counts just the three
following waits. The finite computation gives
$$
 4^{15}\sum_{a=0}^{1023} M(a)=9728785360960,\qquad
 \frac{\overline M}{3}
 =\frac{9728785360960}{3\cdot1024\cdot4^{15}}
 =\frac{152012271265}{51539607552},
 \tag{3}
$$
where $\overline M$ is the uniform mean. The leaves have
denominators dividing $4^3$, and precision $h$ uses scale
$4^{3+h}$. At most 12 exposed agreements and four leaf
costs at most 15 each give an upper bound $72\cdot4^{15}$
on every scaled entry.

## 3. Restoring the omitted valuations

Put
$$
 \Delta(a)=\sum_{l\ge11}{\bf1}_{\{a\ne0,\ 2^l\mid a\}} .
$$
Off zero, $w-w_c=\Delta$. If both neighbors avoid zero,
$o-o_c\le P\Delta$ by (2). At a leaf from which the next $s$
moves cannot reach zero, with current level also nonzero,
the conditional cost is therefore at most the table value
plus $\sum_{l=0}^sP^l\Delta(a)$. Indeed, after the first wait,
(2) bounds the wait after the next mismatch and the new
level has law $P$. Iterate on the remaining budget.

Let $\mathcal F_i$ be the history just before exposing the
bit of mismatch $i$, including any preceding agreements.
Use the independent continuation for missing mismatches.
At a real mismatch with $|Z_i|>3$, all three following levels
avoid zero. If precision expires, the initial mismatch has
already been read. The current wait at the leaf belongs to
one of the three successor levels. Each further wait belongs
to the next level in order. Conditional on the leaf, the
unread signs are fresh. The leaf correction thus charges
each remaining wait once. Including the nonnegative charges
for any waits already completed proves
$$
 \mathbb E\left[
 \sum_{u=0}^2 W_{i+u} - \sum_{u=1}^3\Delta(Z_{i+u})
 \ \middle|\ \mathcal F_i\right]\le M(Z_i).
 \tag{4}
$$

The spatial mean of $\Delta$ is $\sum_{l\ge11}2^{-l}=1/1024$.
More precisely $g=\Delta-1/1024$ sums to $O(\ln(2+R))$ on
every integer interval in $[-R,R]$. Each power at most $R$
has bounded counting error, including deletion of zero,
and the remaining mean terms total $O(1)$ there.
Define $f(0)=0$ and
$$
 f(a+1)-f(a)=\frac43\sum_{l\ge0}3^{-l}g(a-l).
$$
The interval bound applied after translating by $-l$ gives
$f(a)=O(\ln(2+|a|))$. Substitution gives $(P-I)f=g$.
For the finite table there is a bounded periodic solution
of $(P^3-I)F=M-\overline M$. Indeed the chain modulo 1024
sampled every three moves can step by one in either direction.
Thus the kernel of $P^3-I$ consists of constants by the
maximum principle, and its range is the whole space of
mean-zero functions by uniform stationarity and dimension.

## 4. Uniform estimates except for the waits at zero

Fix $A,C,\eta>0$, take $|j_0|\le C\ln n$ and allow any
prescribed $E_0\in\mathbb Z_2$. Throughout this section the
bounds hold together outside probability $O_{A,C,\eta}(n^{-A})$.
They are unconditional on survival.

We give the concentration argument explicitly. For centered
martingale differences bounded in absolute value by $D$,
convexity bounds each conditional exponential moment at $t$
by $\cosh(tD)\le\exp(t^2D^2/2)$. Iterating and optimizing $t$
bounds the two-sided tail at $u$ in $k$ terms by
$2\exp(-u^2/(2kD^2))$. With $k\le n+3$, $D=O(\ln n)$ and
$u=\eta n$, even summing over all such $k$ costs less than
any fixed inverse power for large $n$.

In particular the discrepancy walk satisfies
$Z_k-j_0=k/2+O(\eta n)$ for $k\le n+3$, and
$J_n(X)=3n/4+O(\eta n)$. Also $|Z_i|\le3$ can occur only for
$i\le B\ln n$ with $B=B(A,C)$ sufficiently large. For larger
$i$ the deviation needed is at least $i/4$, giving a summable
exponential tail starting at $B\ln n$. All nonzero-level waits
through $n+3$ moves, including the initial wait where applicable,
are at most $D_0\ln n$ for a sufficiently large $D_0=D_0(A,C)$.
This follows by the conditional geometric bound in §1 since
$|Z_i|\le |j_0|+i$.

Apply concentration also to the differences
$f(Z_{i+1})-Pf(Z_i)$ and $F(Z_{3i+3})-P^3F(Z_{3i})$.
The first are $O_C(\ln n)$ through the required range,
the second bounded. Telescoping the equations of §3, with
endpoint terms at most $O_C(\ln n)$, gives simultaneously
for $3q\le n+3$
$$
 \sum_{i=1}^{3q}\Delta(Z_i)=3q/1024+O(\eta n),\qquad
 \sum_{i=0}^{q-1}M(Z_{3i})=q\overline M+O(\eta n).
 \tag{5}
$$
The first sum uses the levels after the moves, changing the
pre-move sum by two endpoint terms.

For $i=0,3,6,\ldots$ use the wait sum in (4) with each wait
truncated at $D_0\ln n$. Take this sum to be zero for a
fictitious starting mismatch or $|Z_i|\le3$. Subtract the three
$\Delta$ terms in all cases. The result has conditional mean
at most $M(Z_i)$ and is known by $\mathcal F_{i+3}$. Centering
it gives another sequence of differences bounded by $O_{A,C}(\ln n)$.
Thus the total retained waiting through $3q$ moves is at most
$$
 3q b+O(\eta n),\qquad
 b=\overline M/3+1/1024=\frac{152062602913}{51539607552},
 \tag{6}
$$
by (5). Truncation has no effect on the retained waits on
the stated good event. The omitted triples contain only
$O_{A,C}(\ln^2 n)$ nonzero-level agreements, since they start
among the first $B\ln n$ real moves or are fictitious.

Let $D_n$ count mismatches during the first $n$ steps and
$U_n$ count agreements at level zero during these steps.
On no merger through date $n$, round $D_n$ up to a multiple
of three in (6). Complete retained triples have nonnegative
costs even if they extend past date $n$. Adding the omitted
nonzero-level agreements and any initial nonzero-level wait gives
$$
 n\le (1+b)D_n+U_n+O(\eta n).
$$
Here and below the constants multiplying $\eta n$ can be
absolute once $n$ is large in terms of the fixed parameters.
Since $J_n(Y)=J_n(X)-(Z_{D_n}-j_0)$, we obtain
$$
 J_n(Y)\le
 \left(\frac34-\frac{1}{2(1+b)}\right)n+
 \frac{U_n}{2(1+b)}+O(\eta n).
 \tag{7}
$$

For a fixed $j_0,E_0$, take $A=2$ and let $\eta$ range over
reciprocals of positive integers. Summability gives the estimates
eventually almost surely for each such $\eta$. The walk visits
zero only finitely often almost surely by its positive drift.
On no merger every such wait is finite. Thus $U_n$ stays bounded
on this event, proving the almost sure assertion by (7).

## 5. A second long wait at zero

We bound the probability of many long **finite** zero-level waits
even before imposing a height limit. For fixed large $n$ put
$$
 L=\lceil\sqrt n\rceil,\qquad h=\lceil\log_2(n+1)\rceil+3 .
$$
Call a finite wait at zero long when its length is at least $L$.
Count each wait at its start, including date zero if applicable.
At any such start the length $l$ and the odd 2-adic unit
$q=2^{-l}E$ are known. The next $l$ bits agree, leaving
offset $3^F q$ where $F$ is their number of ones.

Temporarily condition on the last $l-L$ reference bits in this
wait and on the $h$ reference bits immediately following it.
The first $L$ bits still have their original independent law.
The largest atom of their count is $O(L^{-1/2})$. Indeed each
coefficient of $(1/4+3z/4)^L$ is bounded by the circle average
of its modulus. The squared modulus of the base at $z=e^{it}$
is $1-(3/4)\sin^2(t/2)$, giving the bound by integrating
$\exp(-cLt^2)$ on $[-\pi,\pi]$.

The order of 3 modulo $2^h$ is $2^{h-2}$ by §1, greater
than $L$. Distinct counts in the free bits give distinct
offsets modulo $2^h$. At the end of the wait the level is
still zero, so the companion state is the reference state
plus that offset. The fixed $h$ reference bits determine
the reference residue. The resulting length-$h$ companion
words are therefore distinct by parity coding.

At most
$$
 \sum_{i\le h/100}\binom hi
 \le 64^{h/100}(1+1/64)^h<2^{h/8}
$$
words differ from the reference in at most $h/100$ positions,
by weighting the binomial sum at $1/64$. Thus the probability
of so few mismatches in that block is $O(n^{-1/8})$ given
the starting history, after removing the temporary conditioning.

If a later long wait begins after at most $h/100$ mismatches,
this comparison succeeds. If it starts within the block it
covers the rest, since $L>h$ for large $n$. If it starts
later, the entire block already has that few mismatches.
Any other later long wait requires a return of the walk from
zero after $i>h/100$ moves. The probability of return at
move $i$ is at most $(\sqrt3/2)^i$ by the binomial formula.
Summing the tail gives $O(n^{-\kappa})$ for some absolute
$\kappa>0$, which we may take smaller than $1/8$.

Consequently, given the history at any long start, the chance
of another long start is at most $O(n^{-\kappa})$. The event
of arriving at the next long start is known there before reading
its bits. Iterating the conditional estimate at these successive
starts bounds the probability of at least $m$ long waits by
$(C_1 n^{-\kappa})^{m-1}$ for an absolute $C_1$. In particular
there are at most $O_A(1)$ long waits except on probability
$O_A(n^{-A})$.

## 6. Rational offsets

Suppose $E_0=u/v$ with $v>0$ odd and
$\log_2(1+|u|+v)\le n^{1-\rho}$. Write
$H=1+|j_0|+\log_2(1+|u|+v)$. At date $t$,
$$
 v3^{|j_0|+t}E_t\in\mathbb Z,\qquad
 |v3^{|j_0|+t}E_t|\le 2^{O(H+t)}
$$
in the usual real absolute value. Equation (1) introduces only
powers of two and powers of three with exponent bounded by
$|j_0|+t$ in the denominator beyond $v$. Integrality in
$\mathbb Z_2$ cancels the powers of two. For the size bound
iterate $2|E_{i+1}|\le 3|E_i|+3^{|j_0|+i+1}+1$.
At level zero before merger the displayed integer is nonzero,
so the full waiting length there is at most $C_2(H+t)$
for an absolute $C_2$.

On the good events of §§4 and 5 all zero waits through date $n$
begin among the initial wait and the first $O_{A,C}(\ln n)$
moves. The total time before the last such start, apart from
long zero waits, is $O_{A,C}(\ln^2 n+L\ln n)$, including the
mismatches. The same budget covers all short zero waits.
Start with $H$ plus this budget. Each long wait can increase
the bound on elapsed time plus $H$ by a factor at most $1+C_2$.
On no merger through $n$ all waits started by then are finite,
even if a wait extends beyond $n$. There are only $O_A(1)$
long waits. Hence
$$
 U_n=O_{A,C}(H+\sqrt n\ln n+\ln^2 n)=o(n)
$$
uniformly under the height restriction. Use (7) with $\eta$
sufficiently small relative to $\varepsilon$. This proves
the finite probability bound. Finally
$$
 \frac34-\frac1{2(1+b)}
 =\frac{507727416291}{814408841860}
 < \frac{623431}{10^6}<\frac58<\log_3 2,
$$
where the last inequality follows from $3^5<2^8$.
