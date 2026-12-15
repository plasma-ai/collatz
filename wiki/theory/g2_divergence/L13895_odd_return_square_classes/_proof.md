---
name: theory/g2_divergence/L13895_odd_return_square_classes/_proof
desc: |
  Compare the square root of an integer product with its
  truncated power series at two and over the reals. Use
  the first selected unit gap to fix the valuation of
  the error. Count relations using two additional bits.
tags: []
sources: []
created: 2026-12-15T13:53:41Z
updated: 2026-12-15T13:53:41Z
---

# theory/g2_divergence/L13895_odd_return_square_classes/_proof

[[theory/g2_divergence/L13895_odd_return_square_classes/_index|..]]

***

Use the notation of the
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|statement]].

## An integer product

Let $a>0$ be odd, $Q=2^G$ with $G$ a positive integer, $D\ge1$,
and $u_s=a+Qd_s$ for $1\le s\le 2m$, $m\ge1$, with integer
$|d_s|\le D$. Suppose exactly one $d_s$ is odd and
$$
                    G>m(4+\log D)+2.                           \tag{3}
$$
If $\prod_s u_s=Y^2$ for an integer $Y$ with
$Y\equiv a^m\bmod4$, then $a>QD$ and $Y<0$.

Indeed put
$$
 f(z)=\prod_s(1+d_s z),\quad
 \sqrt{f(z)}=\sum_{t\ge0} c_t z^t,\quad c_0=1,\quad
 F(z)=\sum_{t=0}^m c_t z^t,\quad R=a^m F(Q/a).
$$
Write $s(t)$ for the number of ones in the binary expansion of
$t$. Counting the powers of two in $t!$ gives
$$
 v_2\binom{1/2}{t}=-t-v_2(t!)=s(t)-2t.
$$
In $c_t$, putting the entire degree on the unique odd displacement
attains that valuation. Every other nonzero term costs at least
one extra power of two, since the digit sum is subadditive.
Thus $v_2(c_t)=s(t)-2t$. The coefficients have only powers of
two in their denominators, since for $t\ge1$,
$2^{2t-1}\binom{1/2}{t}$ is a signed Catalan number.
It follows that $R$ is integral and $R\equiv a^m\bmod4$.

In $E=F^2-f$ the first nonzero term has degree $m+1$ and
coefficient $-2c_{m+1}$. Subsequent coefficients of degree $t$
have valuation at least $-2t$. As $G-2>1+s(m+1)$ by (3), the
first term alone gives the valuation of $a^{2m}E(Q/a)=R^2-Y^2$.
Since $v_2(R+Y)=1$,
$$
             v_2(R-Y)=(m+1)(G-2)+s(m+1).                      \tag{4}
$$

Put $L=QD$. The series for $1-\sqrt{1-z}$ has nonnegative
coefficients whose sum is one by taking $z$ up to one. Hence
$\sum_t|\binom{1/2}{t}|=2$ and $\sum_t |c_t|D^{-t}\le4^m$.
If $a\le L$, then $|R|\le4^m L^m$ and $|Y|\le(2L)^m$.
If $a>L$ and $Y>0$, evaluation of the convergent series gives
the positive root, and
$$
 |R-Y|\le a^m (L/a)^{m+1}\sum_t |c_t|D^{-t}\le4^m L^m.
$$
In either case $|R-Y|\le2^{2m+1}L^m$. But (4) is finite and
exceeds $2m+1+m(G+\log D)$ by (3), which is impossible.
This proves the integer assertion. The root cannot be zero
since every factor is odd.

## Choosing a group of dates

The identity
$$
 2^{G_N}x_N=x\prod_{i<N}(3+1/x_i)\le x(22/7)^N
$$
and $(22/7)^3<32$ give $G_N<5N/3+\log x<2N$. There are at
least $2N-G_N$ unit gaps $g_i=1$. After discarding $i<N/8$
more than $N/3-\log x-\lceil N/8\rceil>N/5$ remain.

Split $[N/8,2N)$ into $5r$ half-open geometric intervals
of ratio $16^{1/(5r)}\le1+3/(5r)$. Indeed $(1+3/t)^t$ is
increasing and $(53/50)^{50}>16$. Choose the interval
containing most of the retained $G_i$. It contains more than
$N/(25r)$ of them. Let $l,j$ be the first and last such dates,
$h=G_j-G_l$, $\sigma$ the sign of $D_j$, and
$$
       A_k=\sigma3^{j-k}D_k,\quad a=A_j=|D_j|,\quad D=3^h
$$
for dates in this group. Here $h\le3G_l/(5r)$.

For a unit gap at $k<j$,
$$
 v_2(A_k-a)=G_k+1,\qquad
 |A_k-a|\le 2^{G_k+1}3^{G_j-G_k}\le2^{G_l+1}D.                \tag{5}
$$
For the valuation, cancel the terms containing $x$ and use
$x_k\equiv3\bmod4$ and $G_j\ge G_k+1$. For the size, put
$H=G_j-G_k$ and $d=j-k$. The $H$ shortcut steps give
$2^H x_j=3^d x_k+C$ with $0<C\le3^H-2^H$ by induction on
the steps. Thus $|A_k-a|=2^{G_k}|C+3^d-2^H|$, proving (5).

Consider any nonempty selection of $2m\le2r$ dates in the group.
For its earliest date $i$ put $G=G_i+1$. By (5), the selected
$A_k$ have the form in the integer assertion with just one
odd displacement. Since $\log 3<8/5$,
$$
 m\log D\le(24/25)G_l,\qquad
 G_l/25\ge N/200\ge5r>4r+1.
$$
These imply (3).

## The sign of the root

If the selected kernels have square product, the product of
the corresponding $A_k$ is a square times one of $1,-1,3,-3$.
Indeed the even number of factors cancels the starting factor
$x$ modulo squares. All $A_k$ are congruent to $a$ modulo eight,
so the product is one modulo eight. This leaves only a positive
square.

Give each date one bit $b_k$. If any $A_k$ in the group is
negative, (5) gives $a<2^{G_l+1}D\le QD$. In this case a square
is impossible, since one of its two odd roots has the required
residue $a^m$ modulo four. Set all bits to zero.

Otherwise let $\nu(u)$ count prime factors congruent to three
modulo four with multiplicity. Put
$$
                  b_k=(\nu(A_k)-\nu(a))/2\bmod2.
$$
The numerator is even since $A_k\equiv a\bmod4$. If the selected
bits sum to zero modulo two, the positive root $Y$ satisfies
$2\nu(Y)\equiv2m\nu(a)\bmod4$. This gives $Y\equiv a^m\bmod4$,
again impossible.

Thus any nonempty even relation of length at most $2r$ has bit
sum one. Keeping the more frequent bit gives the first claim.
Two different $k$-subsets with the same product modulo squares
would give an even relation on their symmetric difference. Taking
$r=\max(10,k)$ proves the assertion about fixed $k$ as $N$ grows.

## Rank

Now $r=\lfloor\sqrt N/10\rfloor$ lies in the stated range.
Keep $M=4r$ dates from the group before splitting by the bit,
possible since $N/(25r)\ge4r$. Append to each kernel vector
the two coordinates $1,b_k$. Let $t$ be the dimension of the
space of relations among the extended vectors. Each nonzero
relation has even weight at least $2r+2$. Across the space each
coordinate occurs in at most half the relations. Thus
$$
      (2r+2)(2^t-1)\le M2^{t-1},\qquad 2^t\le r+1 .
$$
Dropping the two coordinates decreases the rank by at most two.
This proves (1).

An odd orbit missing one avoids three and five as well, so the
hypotheses apply eventually. After a visit to one, $D_i=-3^i x$
and $K_i=1$ at every subsequent date. This proves (2).
