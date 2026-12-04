---
name: theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay/_proof
desc: |
  Proof of L9754, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay/_proof

***

Let k=floor(h/5). Since y=-1 modulo 2^(k+1), its first k native
valuations are 1 and its corresponding odd iterates strictly increase.
For t=h,a=h+1, a legal word has exactly one valuation 2. If that
valuation is at position i, L9755 gives the carry

\[
c_i=3^h+2^i3^{h-i}-2^{h+1},\qquad1\le i\le h.
\]

These carries strictly decrease. The retained prefix requires i>=k+1.
Set

\[
G=c_{k+1}-c_{k+2}=2^{k+1}3^{h-k-2},\quad
L=c_{k+2}+G/3,\quad U=c_{k+2}+2G/3,
\]

and K=ceil(h/3)+3, M_0=2^K. Choose the least integer
z>=(3^h y+L)/2^(h+1) with z=-1 modulo M_0. If z is one below a
power of 2, replace it by z+M_0. The two choices cannot both be one
below a power of 2: both exceed 2^h but their difference is M_0<2^h.
Set c=2^(h+1)z-3^h y.

The gap thirds are integers, and

\[
\frac{U-L}{2^{h+2}M_0}
=\frac{2^{k+1}3^{h-k-3}}{2^{h+2+K}}
>2^{h/15-19/2}>1.
\]

Here 3>2^(3/2), k<=h/5 and K<=h/3+4. The total grid displacement
is less than 2M_0, so L<=c<U. Consequently the carry lies strictly
between two consecutive legal values and full native membership fails.

Nevertheless 1<c/3^h<4/3. For the lower bound use
2^(k+2)3^(h-k-2)>2^(h+1), since h-k>=2. For the upper bound use
c<c_(k+1)<3^h(1+(2/3)^(k+1))<4*3^h/3. Also
lambda=3^h/2^(h+1)>=4, so z>y. Put delta=2^(h+1)-y.
Then 3^h-z=(3^h delta-c)/2^(h+1)>2, since delta>=2^(k+3)
and lambda>=4. Hence z<=3^h-2 as required.

After stripping the exact k-edge prefix, the residual carry is
(c-3^(h-k)(3^k-2^k))/2^k. It is an odd integer: the affine formula
and y=-1 modulo 2^(k+1) give numerator/2^k=1 modulo 2.
Writing m=h-k, its value is between the carries with extra-bit positions
2 and 1 in the residual word, and therefore within the exact one-extra-bit
extrema [3^m-2^m,3^m+2*3^(m-1)-2^(m+1)]. Thus the partial native
parser followed by a residual interval accepts it.

The cap gives the next height h'<8h/5. Therefore
K>=floor(h'/5)+3. The congruence on z supplies its next native prefix.
Its dyadic complement is 1 modulo 2^K; because the choice excluded
complement 1, it is at least 2^K+1. This proves the next margin and
closes the invariant for infinitely many proposed transitions.

For the stated starting x, the invariant holds. If P_r is the product
of the preceding r proposed multipliers, exact cumulative transport gives

\[
q_j=C_j/3^{T_j}=\sum_{r=0}^{j-1}\frac{c_r/3^{t_r}}{P_r}
<\frac43\sum_{r\ge0}4^{-r}=\frac{16}{9}.
\]

No original is reset. Since T_j>=720, this is also less than T_j/3,
and hence satisfies the geometric and, when defined, rational R=1
carry bounds of L9749 at every proposed boundary. Retained native
prefixes start above x and increase. On the first one its added q is
1-(2/3)^i<=i/3; on each later one its added q is less than 1/P_r.
They do not remove the missing full-word condition.

The evidence constructs sixteen such transfers, ending at height 1139022
with T=1945969, checking full integer identities and rejection by exact
support. The actual first block of this same x has t=442,a=723 and
endpoint height 697, so it descends immediately. The infinite proof
concerns only the precisely stated relaxation. All standing is tier 0.
