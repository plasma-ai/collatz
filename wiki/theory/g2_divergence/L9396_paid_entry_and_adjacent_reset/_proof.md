---
name: theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_proof
title: "Paid entries — proof"
desc: "The minimum excludes immediate descent; exact parity calculations give the two strips and the adjacent reset with its original payment."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Paid entries — proof

***

If a divergent H2 positive integer orbit exists, take its least initial
integer $n$. Every tail is also divergent H2, by finite-shift invariance.
Thus every tail value is at least $n$. The source cannot be even.
For $n\equiv1\pmod4$, $T^2(n)=(3n+1)/4<n$ when $n>1$;
$n=1$ is periodic. Hence $n\equiv3\pmod4$.

## Two-strip entry

For $n=8k+3$ the first three source bits are $110$ and
$T^3(n)=9k+4$. For $n=8k+7$ they are $111$ and
$T^3(n)=27k+26$. Substitution in
$m=\lfloor7(n+1)/8\rfloor-1$ gives the two asserted rows and
$0<m<n$.

With $q=3^{q_n(3)}$ and $E=q(m+1)-7(T^3(n)+1)$, the rows yield
$E=-8$ and $E=0$. In affine coordinates they read

$$
(A,B)=(7/9,-10/9),\qquad (A,B)=(7/27,-20/27).
$$

For $F_n(3)=8(T^3(n)+1)/q$ and $F_m(0)=m+1$,

$$
F_m(0)-\frac78F_n(3)=\frac E q\le0.
$$

This is an initial amplitude inequality, not an invariant. On the
literal pair $n=27,m=23$, with input shifted by three, comparison
clock six has $(x,y,q,E)=(121,10,81,37)$, before the original
first descent at clock 59.

## Adjacent output

Write $n=2^r u-1$, $u$ odd, and pay $m=n-1$ once.
After one clock,

$$
(x_1,y_1)=(3\cdot2^{r-1}u-1,\;2^{r-1}u-1),\qquad
x_1-y_1=2^r u.
$$

The next $r-1$ clocks are common odd clocks, followed by a common
even clock. Therefore

$$
(x_{r+1},y_{r+1})
=\left(\frac{3^r u-1}{2},\frac{3^{r-1}u-1}{2}\right).
$$

If $3^r u\equiv1\pmod4$, the next branch pair is $01$ and both
values become $(3^r u-1)/4$.
Otherwise it is $10$, and, writing
$v=(3^{r-1}u-1)/4$, the values become $(9v+2,v)$.
Positivity of the literal output gives $v>0$.
There have been exactly two more source odd clocks than output
odd clocks. Thus $A=1/9$, $B=-2/9$, and
$v_2(x-y)=v_2(8v+2)=1$ at this reset.
Solving for $u$ retains the original payment

$$
n+1=\frac{2^r(4v+1)}{3^{r-1}}.
$$

A new reset parameter cannot be substituted without this divisibility
and original-source relation. At a hypothetical minimum a merger
would give the same divergent H2 tail to the smaller initial $m$,
a contradiction. Thus that hypothesis forces the reset alternative.

## Controls and remaining obligation

All clocks above are literal paths from the stated positive integers.
The formulas use positive-three arithmetic and do not give the same
entries for the signed or quinary maps. Their native cycles remain
controls against inferring descent from affine bookkeeping.
The existence of this proper entry closes only the entry step; a
cofinal amplitude bound and an eventual full-depth guard remain open.
