---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/source_carries
title: "Original binary carries and the exact complement boundary"
desc: "The fixed initial integer determines every source bit; an ordinary signed companion shadows it exactly until its original bit boundary, then necessarily disagrees."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Original binary carries and the exact complement boundary

***

For the odd branch $(qx+c)/2$ with odd $q,c$, write $e_t=x_t\bmod2$,
$A_t=q^{\sum_{h<t}e_h}$, and

$$
C_0=0,\qquad C_{t+1}=q^{e_t}C_t+ce_t2^t.
$$

For one fixed source $n$, induction gives
$2^tx_t=A_tn+C_t$. Let $r_t\in[0,2^t)$ be the least source residue for
the same parity word and $z_t=(A_tr_t+C_t)/2^t$. The next source digit is

$$
b_t=(e_t-z_t)\bmod2,\quad
r_{t+1}=r_t+b_t2^t,\quad
z_{t+1}=\frac{q^{e_t}(z_t+A_tb_t)+ce_t}{2}. \tag{1}
$$

This follows because $A_t$ is odd, so changing the source by $2^t$ changes
the current parity and no earlier parity. For a literal ordinary orbit,
$r_t=n\bmod2^t$ and $b_t$ is exactly the $t$-th binary digit of $n$.
With $B=\operatorname{bitlength}(n)$, all $t\ge B$ therefore have
$b_t=0$, $r_t=n$, and $z_t=x_t$.

For positive three the same identity is equivalently

$$
\frac{x_t+1}{3^{O_t}/2^t}
=n+1+\sum_{\substack{h<t\\e_h=0}}\frac1{3^{O_h}/2^h}. \tag{2}
$$

After the last source bit, (1) merely recovers (2); it does not create a
second height inequality. The factors $A_t,C_t$ can be much larger than
the divisibility modulus. An ordinary coasting exclusion needs additional
arithmetic, not the assertion that the already fixed $r_t=n$ is bounded.

There is a useful fixed-integer companion identity. For odd $q\ge3$, let
$x_0=n$ follow $(qx+1)/2$ and $w_0=2^B-n>0$ follow $(qw-1)/2$ on odd
steps, both with the even branch $x/2$. For $0\le t\le B$,

$$
x_t+w_t=2^{B-t}q^{O_t}. \tag{3}
$$

For $t<B$ the right side is even, so both values have the same parity.
Equal odd steps cancel the two additive constants and multiply the sum by
$q/2$; equal even steps halve it. Both orbits remain positive. At $t=B$
the sum is odd, so their parities disagree for the first time. Before that
disagreement the two exact carries are

$$
2^tx_t=q^{O_t}n+C_t,\qquad
2^tw_t=q^{O_t}(2^B-n)-C_t.
$$

For $n=8^N-5$, the companion is 5 and its signed ternary cycle is
$5,7,10$. The input follows $(110)^N$; at $B=3N$ it is $9^N-5$, even,
whereas the companion is 5, odd. Enlarging $B$ to postpone the mismatch
changes the companion source. Its 2-adic limit is $-n$, not a fixed positive
integer. Nor can the companion be treated as a plus-map orbit: from 5 the
plus values begin $5,8,4,2,1$, and their comparison with $5,7,10,5$
already reverses after two steps.

All these identities hold for $q=5$ as well, and (3) exchanges the signed
and positive input roles. They do not supply positive-three exclusion.
The exact [evidence](evidence/_index.md) checks the carry at literal ordinary
sources, the first mismatch at their bit boundaries, and the same behavior
for finite least representatives of the formal tape. Forced later source
bits change those representatives; they do not repair one fixed pair.
