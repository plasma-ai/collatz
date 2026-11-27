---
name: theory/g0_cycles/L2539_four_phase_cyclotomic_return/_proof
desc: "An actual run identity cancels the named prime; a unit source row supplies four-phase corrections whose full literal returns are checked exactly."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2539_four_phase_cyclotomic_return/_proof

Let $x_0,\ldots,x_{14}$ be the cycle of $a=(1^{12},2,3,7)$,
in that order. Its determinant and reduced conductor are
$D=q=2428309=13\cdot186793$. The initial actual run of ones gives

$$
x_j+1=(3/2)^j(x_0+1),\qquad 0\le j\le12.
$$

Since $p=186793=2^{16}+2^8 3^5+3^{10}$, the three-phase expression

$$
S=64x_0+8x_5+x_{10}
 =\frac{p}{2^{10}}(x_0+1)-73
 =\frac{15539}{13}                                      \tag{1}
$$

cancels p. This alone is not a descent: S exceeds the source maximum
$2188171493/2428309$.

## The integer return

The actual unit-forcing row $2x_1-3x_0=1$ rewrites $S-1134$ as

$$
y_0=3466x_0-2268x_1+8x_5+x_{10}=797/13.                 \tag{2}
$$

The complete primitive target is

$$
\frac{797}{13}\xrightarrow{2}\frac{601}{13}
\xrightarrow{3}\frac{227}{13}
\xrightarrow{1}\frac{347}{13}
\xrightarrow{1}\frac{527}{13}
\xrightarrow{1}\frac{797}{13}.                          \tag{3}
$$

For each arrow $u\xrightarrow{e}v$, direct multiplication gives
$3u+1=2^e v$. The odd numerators and odd denominator make e the
exact valuation. The five distinct values prove primitive period
five. Its maximum $797/13$ is below the original source maximum;
the source word is primitive of period fifteen. The conductor drops
from $13p$ to 13. Thus the original primitive rank strictly falls.

For the specified finite search, let $M=\max x_i$. For each
$t=0,\ldots,4$, enumerate the integers

$$
S-2^tM<c<S
$$

in increasing order. Retain candidates whose reduced numerator and
denominator are odd. Decode exactly fifteen odd steps, rejecting
zero forcing, a nonpositive exponent, exponent sum exceeding 24,
any phase outside $(0,M)$, or failure to close with total 24.
All decisions are exact integer or rational operations. The retained
checker exhausts the candidates preceding $t=0,c=1134$; the latter
is the 420th eligible candidate and produces (3) three times. The
source is still primitive fifteen, not a repeated comparison source.

The evidence also directly verifies

$$
\frac{S-1155}{4}
=\frac{3529x_0-2310x_1+8x_5+x_{10}}4=131/13,
$$

whose primitive target word is
$(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)$ and maximum is $1853/13$.
Every adjacent row and the last row are checked; this second target
also has lower original rank.

If an ordinary source gives any literally closed target through
these dyadic coefficient relations, each target phase lies in
$\mathbb Z[1/2]$. Its closed positive-exponent word also has odd
denominator, so every phase is an odd integer. This is an
integrality implication, not an ordinary realization of the fixed
rational source or a theorem guaranteeing a successful correction.

## General cancellation identity and its boundary

Suppose a positive source has totals $K=3h$, $A=3a$, and an actual
initial run of at least $2h$ ones. Then $a>h$ and

$$
F=2^{2a}+2^a3^h+3^{2h},\qquad D=(2^a-3^h)F.
$$

Using the same actual run identity at h and $2h$ gives

$$
2^{2(a-h)}x_0+2^{a-h}x_h+x_{2h}
=\frac{F(x_0+1)}{2^{2h}}
 -(2^{2(a-h)}+2^{a-h}+1).                               \tag{4}
$$

The left side has odd denominator dividing D. The right side has
denominator dividing $2^{2h}(2^a-3^h)$. Their intersection shows
that its reduced denominator divides $2^a-3^h$. Formula (4) proves
cancellation, but neither literal closure nor rank. It does not
apply to arbitrary coprime totals.

## Native controls and the remaining input

Both fixed relations and the full declared signed correction search
are evaluated on positive $3x-1$ through 5 and 17, $5x+1$ through
13 and 17 and its least cycle, negative $3x+1$ cycles, and the
ordinary offset-59 source. In the native map use its actual forcing
row in place of 1. Neither fixed relation excludes a required control.
The search finds the legitimate nonleast $5x+1$ descent from the
cycle through 13 to the cycle through 17, at root 43 and word 331.
It finds no strict-height return from the latter or from the other
positive minimal controls. Negative sources fail positivity.

These tests use the operation on actual control phases. They do not
substitute an even-even eligibility restriction for a test. The
open ordinary-source input is nonemptiness of an appropriate
source-conditioned filter-and-return search with the original rank;
the finite success (2)--(3) does not prove it.
