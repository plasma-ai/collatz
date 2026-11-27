---
name: theory/g2_divergence/L4935_buffered_forward_floor_depth_obstruction/_proof
title: "Proof of L4935"
desc: "A paid repaired entrance passes an arbitrarily long complete forward J9 floor, yet one fixed-anchor family has unbounded matched source full depth while both complete input depths equal six."
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Proof of L4935

***

## The old entrance and its paid repair

Use $z=x+1$, $I=110$, $R_d=1^d0$ and $F_w$ for chronological word maps.
Let $G(X)=17X/36-19/9$ and

$$
H_r=I^r0I^2R_3,\quad A_r=\frac{51}{512}(9/8)^r,\quad
M_r(N)=A_r(N+4)-\frac{257}{512}.
$$

Since $F_I(N)=(9/8)(N+4)-4$, direct composition gives

$$
F_{1111}(M_r(N))=G(F_{H_r}(N)). \tag{1}
$$

The guard is not merely rational. If the actual input follows $H_r11$,
the final $I^2R_3$ takes its integer entry $q$ to
$X=(2187q+2348)/1024$. Thus $17X-76$ is divisible by 729:
after multiplying by 1024 its numerator is
$729(51q-52)$, and 1024 is coprime to 729. The final 11 makes
$4\mid X$, so $2916\mid17X-76$. Equation (1) gives

$$
M_r(N)=\frac{16(17X-76)}{2916},
$$

an integer divisible by 16, paying all four literal source odd steps.
For $r=12$, $1/4<A_{12}<1/2$ and $N\ge4$, so $1<M_{12}(N)<N$.
The input depth is two and the source depth at least four. Consequently

$$
J_9(M_{12}(N)-1)<2^{-16}J_9(N-1). \tag{2}
$$

The old $H_4$ entrance is incompatible with a global minimum. At clock 13,
after $I^4 0$, it has

$$
X=\frac{6561}{8192}(N+4)-\frac32
 =\frac{6561N+13956}{8192}<N.
$$

Indeed the $I^4$ guard gives $N\ge4092$. The next $I$ makes this state's
depth two, equal to the original, so its $J_9$ is strictly smaller. Forward
iterates of a divergent H2 original are still divergent H2, contradicting
a global minimum. The old guarded identities and their finite counterexamples
remain valid; their entrance is simply unavailable at that minimum.

## An exact finite floor certificate

Suppose a finite actual word has original depth two. At a current cut
of depth $d(t)$ and prior odd count $O(t)$, positivity gives
$X_t\ge3^{O(t)}N/2^t$. It follows that

$$
3^{9O(t)}\ge2^{9t+8(d(t)-2)} \tag{3}
$$

suffices for $J_9(T^t n)\ge J_9(n)$. A nonpositive right exponent
makes the test automatic.

Every prefix of an $I$ run starting at depth two satisfies the floor:
completed blocks multiply the gain by $9/8$, and the two internal cuts
have still larger depth-adjusted gain. For the 47-letter head $H_{12}$,
the two exceptional entrance checks reduce to
$3^{216}>2^{333}$ after the extra zero, and $3^{252}>2^{395}$ at the
three-odd burst. The internal burst cuts and its endpoint satisfy (3)
as well. Appending $I$ preserves the floor. These are finite integer
inequalities, also checked at every head position in the evidence.

## Buffered ordinary family

The deep word and clearing identity are the literal transport of
[[theory/g2_divergence/L4925_deep_graph_original_budget/_index|L4925's changed-clock tile]]
and [[theory/g2_divergence/L4926_original_price_first_integer_anchor/_index|L4926's clearing construction]].
At depth seven the comparison $-17/3^5$ first reaches native anchor 1
along $w_7=100000101000101$. Its length is 15. The source word through
the deep tile is 00101. For $j\ge10$ put

$$
V=6j,\quad L=2j-1,\quad p_j=-\frac{4(3^{j+11}+17)}{17}.
$$

Let $w_j$ be the first $6j+3$ literal bits of this odd-denominator rational,
and $f_j$ the opposite next bit. For $R\ge14$ define

$$
u_*=H_{12}I^RR_7I^5,\qquad
v_*=1111I^R00101w_7,\qquad
u_j=u_*I^Lw_jf_j,\quad h_j=|u_j|.
$$

Choose $R$ large enough that (3) holds at every position of $u_j$,
including its endpoint with the next prescribed zero. Such $R$ exists:
the fixed head and each prefix of the buffer $I^R$ already satisfy the
floor; each additional $I$ multiplies the gain at every position of the
remaining fixed finite suffix by $9/8$, leaving its depth unchanged.
This gives a terminating exact integer search, not an empirical assertion
of termination.

Take the least positive ordinary $N=n_j+1$ in cylinder $u_j0^{4h_j}$
with $n_j\equiv0\pmod3$, and put $m_j=M_{12}(N)-1$. Every binary
cylinder has one residue modulo its power of two, so this original exists
and $N<3\cdot2^{5h_j}$. It is positive and paid by (2).
The source and its original affine formula stay fixed through all cuts.

The literal landing identity, proved by composition of the deep and
clearing words, is

$$
t_*=70+3R,\quad s_*=24+3R,\qquad
Y=2+\frac{34}{3^{12}}(X+4),\quad
X+4=3^{12}2^{6j-1}k, \tag{4}
$$

where $k$ is positive and odd. The shadow-and-flip calculation in
[[theory/g2_divergence/L4927_fixed_anchor_full_depth_obstruction/_index|L4927's fixed-anchor family]]
uses only (4) and the following finite suffix. Explicitly, after $I^L$
the input is $4(3^{10+4j}k-1)$; its rational root is $p_j$ at
$k_0=-(17\cdot3^{3j-1})^{-1}$. The matching $6j+3$ bits and flipped
next bit force

$$
k\equiv k_0+2^{6j+1}\pmod{2^{6j+2}}.
$$

Thus $Y=2+17\cdot2^{6j}k$. It follows the anchor word $(10)^{3j}$,
then one even step, reaching $z=(3+17\cdot3^{3j}k)/2$ of depth $6j$.
Its complete landing envelope satisfies $D(T^{s_*}m_j)\ge6j-2$.
The argument supplies the actual source guard, rather than replacing this
source by the anchor.

## Full input depth, finite floor, and matched source depth

At the input landing the $I^L$ part has depth contributions at most six.
The rational shadow obeys

$$
|17p_j(t)|+17\le(3/2)^t(4\cdot3^{j+11}+85).
$$

Its numerator never vanishes, since its reduced denominator retains 17.
The next flipped bit can extend an odd run by at most one before the
prescribed zero. Subtracting twice the delay from $3L$ bounds all these
actual shadow contributions by
$(354-36j)/5-t/5<6$. The preceding head has only depth-two or
depth-three bursts, followed by the delayed depth-seven burst;
$R\ge14$ ensures all their original-clock contributions are at most six.

The $4h_j$-zero completion bounds the remaining, unprescribed future
exactly as in L4927. For odd count $O\le h_j$, the endpoint after the
zeros is less than $4\cdot3^O$. At least $4h_j$ steps have elapsed
from either relevant cut. The universal growth bound
$z_{t+s}\le(3/2)^sz_t$ then bounds every remaining contribution by
$6+(24/5)h_j-8h_j<6$. Therefore

$$
D(n_j)=D(T^{t_*}n_j)=6,\qquad
J_9(T^t n_j)\ge J_9(n_j)\quad(0\le t\le h_j). \tag{5}
$$

The latter inequality is (3), not a truncated future census. The fixed
comparison anchor 1 is originally paid, since $J_9(1)=2<J_9(n_j)$.
In the fixed clearing word its additive deposit is constant while the
actual pre-clearing source value tends to infinity by (4). Its relative
first debit therefore tends to zero.

At $t_*$ the input has consumed $R+22$ even steps, whereas at $s_*$
the source has consumed $R+13$. Nine further source 10 cycles are literal
because $6j\ge60$. They align the even indices at

$$
s=s_*+18=t_*-28,\qquad D(T^s m_j)\ge6j+34. \tag{6}
$$

By [[theory/g2_divergence/L4933_paired_even_original_envelope/_index|L4933's full-depth inequality]],
the future displacement charge at this matched cut must satisfy
$E\ge6j+28$, despite the fixed current displacement $e=-28$.

## Finite witnesses, controls and exact limitation

The retained generator chooses its buffer with an exact certificate.
Representative witnesses are

| $j$ | $R$ | Input bit length | $t_*$ | Matched $s$ | Complete source $D$ | Floor through |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 14 | 1163 | 112 | 84 | 94 | 233 |
| 16 | 26 | 1707 | 148 | 120 | 130 | 341 |
| 24 | 186 | 4585 | 628 | 600 | 178 | 917 |
| 40 | 165 | 5231 | 565 | 537 | 274 | 1046 |
| 64 | 252 | 7977 | 826 | 798 | 418 | 1595 |

A floating estimate only initializes the buffer search; every accepted
floor inequality is exact. Full depths use a universal future bound.
The acquisition identities fail for both native $3x-1$ and $5x+1$ when
both affine coefficients are compared. Their cycles are replayed literally.
The family uses the ternary positive anchor cycle and denominator 17.

The originals vary with $j$, and their zero completions ultimately drop
the original floor. These witnesses refute a uniform landing estimate
even under an arbitrarily long finite original floor. They do not refute
an estimate depending on the entire ordinary original, a later adaptive
exit, or the complete minimum-conditioned supplier. No divergent ordinary
realization or counterexample to L528 is asserted.
