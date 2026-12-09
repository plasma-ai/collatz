---
name: theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_proof
desc: Native parity-prefix counting proves the first-block weight and Chernoff upper bounds.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_proof

***

## Native parity coding and carry

Use the unabsorbed shortcut map T(n)=n/2 for even n and (3n+1)/2 for odd
n when defining a parity code. On a fixed length-i parity cylinder,
T^i(n)=(3^k n+c)/2^i. The two lifts of a residue modulo 2^i differ by
2^i; their next iterates differ by the odd integer 3^k. Thus one lift
has either prescribed next parity, proving inductively that length-h
parity words biject with residues modulo 2^h. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The odd sources in [2^h,2^(h+1)) represent each odd residue modulo 2^h
once. Their first h parities therefore have first bit one and all
remaining words equally represented. Their odd count is
K_h=1+Bin(h-1,1/2). This is a count of finite positive integers, not an
assumption about later conditional laws.

For a block word of length t, proper sums A_i<=h and A_0=0 give

\[
C=\sum_{i=0}^{t-1}3^{t-1-i}2^{A_i}
 \le 2^h(3^t-1)/2 <3^t x/2.
\]

If its endpoint survives against x, it has not absorbed at 1, so its
total A>=h+1 and B(x)/x<(3/2)3^t/2^A. Its odd edges start at shortcut
times at most h. At most one starts at h itself, hence t<=K_h+1.

## Weighted bound

On a surviving first block,

\[
\sqrt{B(x)/x}
 <\sqrt{3/2}\,3^{(K_h+1)/2}2^{-(h+1)/2}.
\]

Sum and enlarge the positive upper sum to every odd original in the
height interval. The binomial identity yields

\[
\frac{W_1}{W_0}
 \le \frac{3\sqrt6}{4}\lambda^{h-1}
 =\frac{3\sqrt3}{1+\sqrt3}\lambda^h <2\lambda^h.
\]

The last coefficient comparison is sqrt(3)<2. Also
lambda^2=(2+sqrt(3))/4<(29/30)^2 follows from
sqrt(3)<782/450, verified by 3*450^2<782^2. Empty survivor sets cause
no exception, since the claimed right side is positive.

## Unweighted Chernoff bound

Survival implies 2^A<(3/2)3^t, so t>(h+1-log2(3/2))/L>h/L.
Put n=ceil(h/L)-1>=0. Then t-1>=n and A_n<=h.

For a prescribed positive valuation prefix a_1,...,a_n of sum s<=h,
the shortcut bits specify odd starts at its renewal times, zeros between
them, and an odd endpoint at time s. Among odd residues modulo 2^(h+1),
this cylinder has proportion 2^-s. Thus the count of residues with
A_n<=h is exactly 2^h times Pr(G_1+...+G_n<=h), for independent
positive geometric G_i with Pr(G_i=a)=2^-a. At n=0 the event is certain.
The native height interval is a subset of these residues, so

\[
N_1(h)\le 2^h\Pr(G_1+\cdots+G_n\le h).
\]

For theta>1, the transform is E[2^(-(theta-1)G)]=1/(2^theta-1).
Markov's inequality and n>=h/L-1 give

\[
\Pr(G_1+\cdots+G_n\le h)
 \le 2^{(\theta-1)h}(2^\theta-1)^{-n}
 \le (2^\theta-1)M^{h/L},
\quad M=\frac{3^{\theta-1}}{2^\theta-1}.
\]

Differentiation minimizes M at 2^theta=L/(L-1). Since 1<L<2,
this theta lies strictly between 1 and 2. Strict convexity of log M,
whose endpoint values are zero, gives M<1 and I=-log_3 M>0. Since
M^(h/L)=2^(-Ih), multiplication by 2^h proves the second bound.
No matching native lower exponent has been established.

## Controls and scope

The signed 3x-1 map has the same native parity bijection and a negative
carry, so these upper estimates also hold there. They do not eliminate
its cycles. The corresponding homogeneous half-moment for 5x+1 has
(1+sqrt(5))/(2sqrt(2))>1 and gives no decaying estimate. Neither proof
assumes all internal odd iterates remain above the original; only the
stated boundary endpoint is required to survive.
