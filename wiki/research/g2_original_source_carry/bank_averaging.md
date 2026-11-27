---
name: research/g2_original_source_carry/bank_averaging
title: Finite paid banks and the missing uniform continuation
desc: Exact parity-word means expose a finite comparison failure while leaving the conditional fixed-bank supplier open.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Finite paid banks and the missing uniform continuation

***

This account is author-recorded, tier 0. Finite positive examples do
not refute a statement conditioned on an actually divergent minimum.

## Payment and exact finite averaging

Payment alone is always possible: the original bank contains $1$
whenever $n>1$. More usefully, if $L\ge d(n)+1$, every positive
$m=n-2^Lc$ has $d(m)=d(n)$ and $J_9(m)<J_9(n)$. These originals
share the first $L$ input parities and satisfy

$$
T^L(m)=T^L(n)-3^{O_n(L)}c.
$$

Their states at that clock form an arithmetic progression with odd
step. Payment does not supply favorable future behavior.

[[theory/g2_divergence/L4684_complete_parity_bank_mean/_index|All parity words have exact first moments]]:
for length $h$, $\sum_w3^{O(w)}=4^h$ and
$\sum_wE_w=h4^{h-1}$. For a complete bank of $N\ge2^h$ states
whose shifted values at the shared cut are at most $Z$, the actual
mean shifted value after $h$ further steps is at most

$$
(1+2^h/N)(Z+h/4).
$$

The proof bounds each starting size by $Z$ before summing, so it
does not assume that word and size are independent.

## A finite-floor family with vanishing mean ratio

Let $P=11110110111011011110$ and prescribe
$w_R=P(1^80)^R$, of length $H=20+9R$. The retained zero-tail
completion constructs a positive $n_R\equiv0\pmod3$ with this
prefix, depth four, full initial $D(n_R)=12$, and the forward price
floor through $H$.

Here is the exact construction and why those finite statements hold.
Let $o$ be the number of ones in $w_R$. Choose

$$
c=\left\lfloor\frac{\operatorname{bitlength}((5\cdot3^o+1)^3)}2\right\rfloor+2,
\qquad M=2^{H+c}.
$$

Take the least parity-cylinder residue $r$ for $w_R0^c$ modulo $M$,
and choose the unique $a\in\{1,2,3\}$ for which $n_R=r+aM$ is
divisible by three. The final state is less than $5\cdot3^o$:
$n_R<4M$, and the unshifted affine deposit is less than $3^oM$.
Consequently $(x_{H+c}+1)^3<2^{2(H+c)}$ by the chosen padding.
For every positive ternary orbit,

$$
D(x)\le3\log_2(x+1),
$$

because $T^s(x)+1\le(3/2)^s(x+1)$ and $27<32$.
Thus the whole tail after the padding contributes negatively to
$D(n_R)$; the padding itself consists of even states. In the specified
prefix the maximum $3d(x_t)-2t$ is twelve, attained at time zero.

For the price floor, positive affine deposits give
$J_9(x_t)/J_9(n_R)\ge3^{9O(t)}2^{-9t+8(4-d(x_t))}$.
The twenty positions in $P$ satisfy this bound directly. At the
first subsequent depth-eight start, the needed inequality is
$3^{135}>2^{212}$. Each later $1^80$ block increases shifted size
by at least $3^8/2^9>1$ at the same phase. Within each odd run the
price increases, and its even endpoint has depth zero. These facts
prove the floor throughout every $w_R$.

Now use the complete paid bank $m=n_R-32c'>0$. It has
$N=\lfloor n_R/32\rfloor\ge2^{H-5}$, since $n_R\ge2^{H+c}$.
After its shared five-step prefix put $h=H-5=15+9R$ and
$Z=T^5(n_R)+1$. The input's homogeneous multiplier on the remainder is

$$
P_{\rm tail}=\frac{3^{11}}{2^{15}}
             \left(\frac{3^8}{2^9}\right)^R,
\qquad T^H(n_R)+1\ge P_{\rm tail}Z.
$$

The ratio of the bank mean to the input is therefore at most
$2(1+h/4)/P_{\rm tail}$, which tends to zero. For
$R=0,1,2,4,8$, the tighter exact bound has approximate base-two
logarithms $-2.435,-6.114,-9.794,-17.153,-31.872$.
No uniform positive-fraction comparison follows from these finite
floor and full-initial-$D$ hypotheses. This does not exclude
nonuniform weighting, other banks, or a divergent-minimum hypothesis.

## The separate small banks and the remaining input

For those same five originals choose
$L=\max(d(n_R)+1,\operatorname{bitlength}(n_R)-9)$ and exhaust
all positive $m=n_R-2^Lc'$. Their sizes and largest clocks to reach
$1$ are respectively

| R | Complete bank size | Largest stopping clock |
| --- | --- | --- |
| 0 | 350 | 371 |
| 1 | 456 | 557 |
| 2 | 319 | 570 |
| 4 | 321 | 926 |
| 8 | 270 | 1242 |

All 1716 originals reach $1$; none meets its input's stated finite
prefix. These are complete results for those smaller finite banks.
They are not counterexamples to the divergent-minimum supplier.

The missing averaging input is a time-uniform estimate for one fixed
finite bank after the parity horizon exceeds its size's binary
logarithm, strong enough to force one member's unboundedness. A
separate full-depth exit or H2 argument for that same member is still
required. The
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared exact evidence]]
rebuilds the originals, checks the finite floors and whole initial
envelopes, and verifies every stated small-bank stopping result.
