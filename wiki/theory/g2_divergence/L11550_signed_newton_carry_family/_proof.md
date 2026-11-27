---
name: theory/g2_divergence/L11550_signed_newton_carry_family/_proof
title: Signed Newton carries and an exponential ordinary-origin family — proof
desc: Complete author argument, with its ordinary-integer scope and remaining limitations.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Signed Newton carries and an exponential ordinary-origin family — proof

***

Write $d_m=\Delta^m s_0=\sum_{j=0}^m(-1)^{m-j}\binom mj s_j$.
For any finite path the original congruence is

$$
h_0\equiv-\sum_{j<N}s_j\frac{8^j}{9^{j+1}}\pmod{8^N}.
$$

The finite binomial identity

$$
\frac1{(1+q)^{j+1}}
 \equiv\sum_{k=0}^{N-j-1}(-1)^k\binom{j+k}{j}q^k
 \pmod{q^{N-j}}
$$

at $q=8$ shows that its right side is
$-\sum_{m<N}8^m d_m$. This proves integrality of $C_N$ and,
conversely, recovers every prefix guard. It is a coordinate change
of the same fixed original, not an independent continuation theorem.
Subtraction gives $8C_{N+1}=C_N+d_N$, whose iteration gives the
stated coupled identity.

## Sparsity and height

As a linear functional on the digits the $L$ coupled rows have
polynomial

$$
(X-1)^N\sum_{j=0}^{L-1}[8(X-1)]^j
 \equiv\frac{(X-1)^N}{9-8X}\pmod{8^L}.
$$

The inverse is finite in this residue ring because $8(X-1)$ is
nilpotent. No analytic interpretation is needed.
For $N=2^r$ and $0<j<N$,

$$
v_2\binom Nj=r-v_2(j).
$$

Use $\binom Nj=(N/j)\binom{N-1}{j-1}$ and the fact that every
coefficient in $(1+X)^{2^r-1}$ is odd. Consequently the number of
nonzero coefficients of $(X-1)^N$ modulo $8^L$ is exactly
$2^{\min(r,3L-1)}+1$. In particular for $r\ge2$ the row modulo eight is

$$
1+4X^{N/4}+6X^{N/2}+4X^{3N/4}+X^N.
$$

The coefficient of $s_j$ in $\sum_{m<N}8^m d_m$ is
$w_{N,j}=\sum_{m=j}^{N-1}(-1)^{m-j}\binom mj8^m$.
Successive term magnitudes grow by a factor at least eight, so
its sign is $(-1)^{N-1-j}$. The two alternating Boolean words
therefore maximize and minimize the sum. Their finite geometric sums
give the explicit bound

$$
|C_N-h_0/8^N|\le\frac{2^N+18\,8^{-N}}{34}.
$$

For completeness, for the word $s_j=j\bmod2$, $d_0=0$ and
$d_m=(-1)^{m+1}2^{m-1}$ for $m\ge1$. Thus the sum before division
by $8^N$ is $8(1-(-16)^{N-1})/17$. The complementary word has
sum one minus this quantity. These are the two extrema and imply
the displayed bound for either parity of $N$.

## An ordinary family reaching exponential carry

Take $N=2^r$, $r\ge3$, and $h_0=8(8^N-1)/17$.
Since $8^8\equiv1\pmod{17}$, this is a positive integer.
For the alternating prefix,

$$
h_i=\frac{8\,9^i8^{N-i}-c_i}{17},\qquad
c_i=\begin{cases}8&i\text{ even},\\9&i\text{ odd}.\end{cases}
$$

These are integers: $8\cdot9^i8^{N-i}\equiv8(-1)^i\pmod{17}$.
They are positive and satisfy $8h_{i+1}=9h_i+(i\bmod2)$.
Their endpoint is $h_N=8(9^N-1)/17$. The alternating difference
formula above yields

$$
C_N=\frac{2^N+16}{34}.
$$

Factorization of $9^{2^r}-1$ gives valuation $r+3$; hence
$v_2(h_N)=r+6$. The same unchanged origin therefore follows
$\lfloor(r+6)/3\rfloor$ further zero digits. Moreover
$0<z_0=2h_0-4<8^N$, so its native canonical original is fully
exposed before those digits. Exponential carry at that cutoff is
compatible with an increasing legal continuation window.

## Exact scope and controls

A sign restriction is false even for small positive originals:
$h_0=9664$ follows $0010010$ and has carries
$9664,1208,151,19,2,1,-1,1$. The large retained original in the
evidence has 247 valid digits and 31 negative carries, first at 187.
The coupled rows retain the full signed carry; reducing it to a
fixed residue requires another theorem.

The same coordinate construction at $q=2$, $p=3$, has the positive
whole path from $h_0=1$, with a negative carry already at index four.
Neither the identities nor an exponential height estimate force
escape. The sparse modulus-eight arithmetic has not supplied the
missing all-time guard failure. Different $N$ in the family mean
different originals; no infinite positive 9/8 path is constructed.
