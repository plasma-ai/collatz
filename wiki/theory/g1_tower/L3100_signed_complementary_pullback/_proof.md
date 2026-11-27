---
name: theory/g1_tower/L3100_signed_complementary_pullback/_proof
desc: |
  Signed endpoint cancellation, the complementary factor, complete seed
  pullback, parity precision, and the admissible-root exception.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3100_signed_complementary_pullback/_proof

***

## Coordinates and the original prefix

For the generalized shortcut map, the branches in
$y=(a-2)x+\eta$ are

$$
1:\ y\longmapsto ay/2,
\qquad 0:\ y\longmapsto(y+\eta)/2.
$$

A word $W$ has unsigned integer deposit $E_W$ characterized by

$$
2^{|W|}y'=a^{O_W}y+\eta E_W,
\qquad E_{vw}=a^{O_w}E_v+2^{|v|}E_w,
\qquad E_0=1,\quad E_1=0.
$$

The original x-seed is always $M$; after a completed prefix of length $t$
and odd count $o$ its transformed coordinate is

$$
y_t=\frac{a^o((a-2)M+\eta)+\eta E_t}{2^t}.
$$

An odd bank at an anchor $c$ of depth $d$ is instead $m=y_c/2^d$.
It is an affine rational function of $M$, not the same coordinate. In the
5x+1 control every actual endpoint also retains $y\equiv1\pmod3$.

## Four signed rows

Write $Y_j=y_{t+jL}$. The actual rows are

$$
QY_{j+1}=PY_j+\eta E_j.
$$

Set $S_j=Y_j+Y_{j+k}$ for $0\le j\le k$. The constant-pair hypothesis
gives $QS_{j+1}=PS_j+\eta C$ for $0\le j<k$. Consequently, with
$D_j=S_{j+1}-S_j$,

$$
QD_{j+1}=PD_j\qquad(0\le j\le k-2).
$$

Since every $Y_j$ is an integer at an actual integer realizer and $P$ is
odd, $D_{k-2}\in Q\mathbb Z$. Explicitly this is the signed four-row
combination in the statement: its carry sum is $-C+C=0$.

Let $E_u$ be the deposit of the first $k$ macros. Substituting
$Q^kY_k=P^kY_0+\eta E_u$ in $D_0=S_1-S_0$ yields

$$
Q^{k+1}D_0
=(P-Q)(P^k+Q^k)Y_0
 +\eta\bigl((P-Q)E_u+Q^kC\bigr)
=AY_0+B.
$$

Transport by the difference recurrence now gives

$$
D_{k-2}
=\frac{P^{k-2}(AY_0+B)}{Q^{2k-1}}
=\frac{P^{k-2}F(M)}{2^tQ^{2k-1}}.
$$

The membership $D_{k-2}\in Q\mathbb Z$ and oddness of $P$ prove
$2^tQ^{2k}\mid F(M)$. This derives precision from signed actual rows.

For endpoints whose bank depths are finite, put $Y_j=2^{d_j}m_j$.
When a macro contains a zero, its starting depth $d_j$ is its first-zero
offset. Whenever both endpoint banks are defined, the normalized row is

$$
2^{L+d_{j+1}-d_j}m_{j+1}
=Pm_j+\eta E_j/2^{d_j}.
$$

The same cancellation has signed bank coefficients $2^{d_j}$. Their dyadic
weights must be retained: an unweighted minimum row modulus can lose the
precision just proved. Endpoints and banks remain functions of one $M$.

## Period identity and further agreement

Put $R=(P^k-Q^k)/(P-Q)$. The deposit $E_v$ of the second half satisfies
$E_v+E_u=CR$, because the same geometric coefficients multiply the paired
deposits. Thus the complete deposit is

$$
E_{uv}=P^kE_u+Q^kE_v
=R\bigl((P-Q)E_u+Q^kC\bigr).
$$

Also $P^{2k}-Q^{2k}=RA$. The full period polynomial therefore is

$$
\Phi(M)=2^{t+2kL}(y_{t+2kL}-y_t)=RF(M).
$$

Here $R$ and the slope $Aa^o(a-2)$ of $F$ are odd and nonzero. In
particular its content is odd. Two integer states whose next $\lambda$
parities agree are congruent modulo $2^\lambda$: induction through a
common branch reduces their difference by two and multiplies by an odd
number. Apply this to the endpoints, and cancel the odd $R$ and the odd
content, to obtain the stated primitive precision.

For the primitive form $UM+V$, nonzero integer evaluation gives

$$
2^{t+2kL+\lambda}\le |UM+V|\le |U|M+|V|.
$$

This proves the bound. Actual vanishing is equivalent to equal endpoints
by the period identity. Thus a root must be checked for admissibility;
on a nonperiodic positive-integer orbit it cannot occur. The lower bound
uses one original positive integer, not a density or a two-adic seed.

For $k=1$ the ordinary period identity still holds and $R=1$, but there
is no four-row construction or nontrivial complementary factor of this form.

## Why two composite rows do not suffice

Eliminating the two half-block carries gives
$E_vY_0-E_uY_k\in Q^k\mathbb Z$, whose cleared numerator is

$$
(Q^kE_v-P^kE_u)Y_0-\eta E_u^2.
$$

Modulo the odd $R$, its slope is $-2Q^kE_u$. The common $R$-content is
exactly $\gcd(R,E_u)$, not necessarily $R$. For 3x+1 with positive macro
odd count, this assertion survives a completed prefix: the coefficient
change is invertible modulo every prime factor of $R$.

For macros 10 and 01, take the first half 1001 and the second 0110.
Then $P=3$, $Q=4$, $k=2$, $E_u=18$, $E_v=17$, and $R=7$.
Without a prefix the two-row raw polynomial is $110M-214$, of content
two, whereas the period polynomial is $-175M+259$, of content seven.

After prefix 1110, the least realizer of the complete word is 2567.
The two-row primitive polynomial is $1485M-667$ at precision 11. The
four-row image is $(-675M+117)/1024\in4\mathbb Z$; its primitive
polynomial is $-75M+13$ at precision 12, with inadmissible root $13/75$.
At the realizer its value is $-47\cdot4096$.

The initial bank is $m_0=(M+1)/8=321$. In that coordinate the primitive
direction is $-75m_0+11$ at precision nine. This explicitly pays the
coordinate factor eight. In original x coordinates the isolated window
has primitive height 62 and precision eight, while the completed prefix
has height 88 and precision twelve. The exact change in surplus is
$4-\log_2(88/62)$; no uniform gain from a prefix is asserted.

## Controls and verification standing

All identities retain the sign $\eta$ and hold for the three stated
controls. Period forms of their bounded cycles vanish at the actual cycle
seeds. In particular the primitive forms are $1-M$ at 3x+1 seed 1,
$M-5$ at 3x-1 seed 5, and $1-M$ at 5x+1 seed 1. The 3x-1 fixed point 1
has $y=0$ and lies outside a positive odd-bank chart.

This is an author-recorded algebraic proof. The finite evidence checks
identities, prefix content, actual realizers and controls; it does not
establish occurrences on infinite H1 words.
