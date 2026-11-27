---
name: theory/g2_divergence/L9342_late_original_merger/_proof
title: "Literal merger certificate and original-source gate"
desc: "An exact finite parity-word identity supplies a late common future; its original-price congruence extends without changing either original along a history."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Literal merger certificate and original-source gate

***

This is an author-recorded argument, with finite arithmetic certified by
the linked evidence; it has no independent review or formal verification.
Throughout, $T$ is the positive shortcut three map.

## The frozen finite certificate

For a literal binary word $w=e_0\cdots e_{l-1}$ put $o(w)=\sum e_i$
and compute its deposit by $C_0=0$,

$$
C_{i+1}=3^{e_i}C_i+e_i2^i.
$$

Its affine branch is $(3^{o(w)}X+C_w)/2^l$. The legal sources are
exactly the residue $r_w=-3^{-o(w)}C_w\pmod{2^l}$. This follows by
induction: each additional parity imposes one new bit, since all odd
multipliers are units modulo two. Thus this residue condition verifies
the entire literal word, not merely endpoint integrality without a
parity argument.

The two exact strings $w,v$ are retained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|the merger-word certificate]].
They have lengths 713 and 712, each with 360 ones. Direct application of
the displayed integer recurrence gives

$$
C_w+3^{360}=2C_v,\qquad r_w=2r_v+1,
\qquad r_w=8R-1,
\quad R=61\,3^{6894}\bmod 2^{710}.                 \tag{1}
$$

Here all residues are their least nonnegative representatives. The
checker independently recomputes (1) from the frozen strings and checks
that the strings are precisely those of the fixed ordinary base pair.
The supplied strings, recurrence and tests are the finite certificate
for (1); the remainder is algebra.

For any positive $N\equiv r_w\pmod{2^{713}}$, set $M=(N-1)/2$.
Then $M\equiv r_v\pmod{2^{712}}$, and (1) gives

$$
T^{713}(N)=\frac{3^{360}N+C_w}{2^{713}}
=\frac{3^{360}M+C_v}{2^{712}}=T^{712}(M).          \tag{2}
$$

## Retaining the original price

If $n=2^d u-1$, $u$ positive odd, and $d\ge3$, then its fixed
half-prefix is $m=2^{d-1}u-1$. Its price is $(u,d-1)<(u,d)$.
Let $h=d-3$. The positive-three identity

$$
T(2^a b-1)=3\,2^{a-1}b-1\quad(a\ge1)
$$

shows that both sources have $h$ initial odd steps. They reach
$N=8\,3^h u-1$ and $M=4\,3^h u-1=(N-1)/2$.
The assumed congruence $3^h u\equiv R\pmod{2^{710}}$ puts them
in (1), and (2) proves the claimed original clocks $d+710,d+709$.
Both integers are fixed before any of these steps are taken.

If a class of positive originals is closed under having a common future,
a member satisfying this gate cannot minimize price in that class: this
same cheaper $m$ belongs to it. Eventual GE membership is one such class.
The gate itself does not prove that the fixed example belongs to that
class, and it is not a theorem that every minimum meets the congruence.

## The fixed ordinary witness

Take $h=6894$, $u=61$, $n=61\,2^{6897}-1$ and
$m=61\,2^{6896}-1$. The evidence computes the complete output orbit
to repetition, indexes every one of its states, and scans the input to
1. The first input state in this complete output future occurs at
7607/7606, with 7254 odd steps on each side. Its value $Z$ has 10794
bits and $Z>n$. The output predecessor is three times the odd input
predecessor plus one; it is even. The merger therefore includes a real
step of each orbit.

The input first reaches 1 at 58538 and first loses its original price
at 58493. The output has cycle start 58536 and first repetition 58538.
These are complete finite certificates, not a horizon treated as an
infinite future. L9336's cutoff for $Z$ is
$13\operatorname{bitlength}(Z+1)=140322$; direct evaluation gives
$D(Z)=6$ and reaches 1 after 50931 more steps. The subsequent 1,2
tail cannot increase the weighted depth maximum.

The prescribed GE segment begins at $h$ and contains exactly three
blocks. It ends at 6915, and the first $00$ starts at 6914. In the
aligned carry coordinates, the merger enters $(0,0)$ from $(-1,1)$.
These facts prevent confusing it with a no-$00$ cylinder exclusion.

## Arbitrarily late examples, with scope fixed

Repeated squaring gives
$3^{2^r}\equiv1\pmod{2^{r+2}}$ for $r\ge1$.
Hence every $h=6894+2^{708}k$ has $61\,3^h\equiv R\pmod{2^{710}}$.
The original bit lengths are $h+9,h+8$, whereas the merger clocks
are $h+713,h+712$. Each is 704 past its own last-bit boundary.

The common endpoint is
$Z_h=(3^{360}(488\,3^h-1)+C_w)/2^{713}$.
Since $C_w\ge0$ and $488\,3^h-1\ge487\,3^h$, it exceeds
$488\,2^h>61\,2^{h+3}-1$ whenever

$$
487\,3^{h+360}>488\,2^{h+713}.                    \tag{3}
$$

The checker verifies (3) at 6894, and its left/right ratio increases
with $h$. This proves the family claim. First-merger minimality and
$D=6$ were checked only for the base member, not for the whole family.

The odd-prehistory identity fails on the same originals for signed three
and native five: both take an even step immediately after their first
odd step. Their own literal carries at the return and merger cuts are
checked and do not merge there. The depth cutoff used above is ternary
and uses $27<32$; it gives no quinary exclusion.
