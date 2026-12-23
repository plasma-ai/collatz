---
name: theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof
desc: |
  The return numerator and a divisibility condition bound the depth and
  period together. Two integer comparisons exclude every remaining pair.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-12-22T21:03:25Z
---

# theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_proof

***

## Closure and rotation

Suppose a word in [[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_index|L10769]]
has a positive integer periodic point. The composition is strictly increasing,
so that point is fixed. Put $Q=3^d$, $A=2^h$, $N=ht+E$ and
$\Delta=2^N-Q^t$. By
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762's closure and rotation formulas]],
we may put the letter $h+E$ last. Indeed, if $S$ is the numerator over
$\Delta$ and $S'$ is the numerator after moving the first letter $K_0$
to the end, then $2^{K_0}S'=QS+\Delta$. Since $\gcd(2Q,\Delta)=1$,
integrality is unchanged by rotation. All numerators are positive.

In this order the first $i$ letters sum to $hi$ for $0\le i<t$, so the
rotated point $m_0$ satisfies

$$\Delta m_0=P_t=\sum_{i=0}^{t-1}Q^{t-1-i}A^i
=\frac{Q^t-A^t}{Q-A}.$$

Thus $\Delta>0$ and $\Delta\mid P_t$. For $E=0$ cancellation gives
$(A-Q)m_0=1$. This would make $A=Q+1$, impossible since $Q+1>4$
and $Q+1$ is $2$ or $4$ modulo eight.

## Two necessary inequalities

Take $E>0$. Since $(Q-A)P_t+\Delta=A^t(2^E-1)$ and $\gcd(A,\Delta)=1$,

$$\Delta\mid2^E-1. \tag{1}$$

It follows that $0<\Delta<2^E\le2^{N-1}$. Hence
$2^{N-1}<Q^t<2^N$, fixing $N$ as the bit length of $Q^t$.
In particular $A^t\le2^{N-1}<Q^t$, so each summand of $P_t$ is at most
$Q^{t-1}$. Using $A\ge2$ and $m_0\ge1$ gives

$$2^t\Delta\le A^t\Delta<2^N,\qquad
\Delta\le P_t\le tQ^{t-1}. \tag{2}$$

Both tests $2^t\Delta<2^N$ and $\Delta\le tQ^{t-1}$ depend only on
$d,t$, even when $h$ and $E$ vary.

## A common cutoff for the depth and period

Write $r=dt$. Since $\Delta>0$, the effective measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] at $N/r$
gives $N-r\log_2 3>1/(360r^{133/10})$ without requiring reduction
to lowest terms. Using $e^x-1>x$ for $x>0$ and $\ln2>1/2$ gives

$$\frac{\Delta}{Q^t}=2^{N-r\log_2 3}-1>
\frac{\ln2}{360r^{133/10}}>\frac1{720r^{14}}.$$

In (2) use $2^N=Q^t+\Delta$ for the first bound and divide the second
by $Q^t$. We obtain

$$2^t\le A^t<1+720r^{14}\le721r^{14},\qquad
2^d<Q<720tr^{14}. \tag{3}$$

For $b=\max(d,t)$ we have $r\le b^2$, so $2^b<721b^{29}$.
But $721\cdot256^{29}<2^{242}<2^{256}$ and $2^x/x^{29}$ increases for
$x\ge256$ since $\ln2-29/x>0$. Thus $d,t\le255$.

One can also exclude $d\ge256$ separately from (3). The first bound
forces $t<d^2$ since $2^x/x^{14}$ increases for $x\ge d^2$ and
$2^{d^2}>721d^{42}$. The second would then give $3^d<720d^{44}$.
At $d=256$ we have $2^{d^2}>721d^{42}$ and
$3^d>2^{384}>2^{362}>720d^{44}$. Both comparisons persist since
$2^{d^2}/d^{42}$ and $3^d/d^{44}$ increase thereafter.

## Finite exclusion

For each $2\le d\le255$ start at $Q^0=1$ and multiply by $Q$ once per
$t=1,\ldots,255$, retaining the preceding power $Q^{t-1}$. Subtract
$Q^t$ from the next power of two to obtain $\Delta$. The
[[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/evidence/_index|exact integer check]]
finds 456 of the 64,770 pairs with $2^t\Delta<2^N$ and none of those
with $\Delta\le tQ^{t-1}$. This contradicts (2), including when $t=1$.

## Scope

At $d=1$ the word $(2)$ fixes $1$. The divisibility (1) with $|\Delta|$
holds for either unit toll and for powers of five, but the exclusion uses
$Q=3^d$ and toll $+1$. With toll $-1$ and $Q=9$, the word $(3)$ fixes $1$.
With toll $+1$ and $Q=5$, the word $(1,1,5)$ closes at $13$ and
$(1,4)$ at $1$.

## Verification record

Author-recorded proof. The pair check proves the finite step after the
reduction. The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared checks]]
test rotation, the separate large-depth comparisons and the control cycles.
