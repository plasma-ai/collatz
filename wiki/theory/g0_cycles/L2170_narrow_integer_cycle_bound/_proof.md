---
name: theory/g0_cycles/L2170_narrow_integer_cycle_bound/_proof
desc: >-
  Proves the shared-context separation and exact strip-counting bound,
  then combines odd-integer spacing, the logarithm estimate, and finite
  rotation occupancy with an explicit uniform tail.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T09:56:48Z
---

# theory/g0_cycles/L2170_narrow_integer_cycle_bound/_proof

Write a=min y_i, b=max y_i, Delta=b-a, and R=209/100. All logarithms
without a base are natural. Assume K>=2^36; a contradiction will prove
the statement. The cycle is primitive because its K states are distinct.

## Shared contexts force separation

If two different positions have the same L successive exponents, let d_j
be the difference of their values after j steps and s the common sum of
those L exponents. Subtracting the actual rows gives

\[
 2^s d_L=3^L d_0.
\]

The same integer at each intermediate position participates in both rows;
independent incoming and outgoing witnesses would not give this identity.
Since 2 and 3 are coprime, 3^L divides d_L. The two states at position L
are distinct odd integers, so d_L is nonzero and even. Consequently

\[
 2\,3^L\le |d_L|\le\Delta. \tag{1}
\]

Thus all K cyclic contexts of length L are different whenever
2 times 3^L > Delta. The same argument works with any odd multiplier m
in place of 3 and either forcing sign. It is an integer necessary
condition, not a sign distinction.

## Two size bounds with different uses

Put E=sum e_i and Lambda=E log 2-K log 3. Multiplication of the rows gives

\[
 0<\Lambda=\sum_i\log\left(1+\frac1{3y_i}\right)
 <\frac K{3a}.
\]

By the stated L328 input, Lambda>log 2/(360 K^(133/10)). Hence
a<(120/log 2)K^(143/10)<174K^(143/10). The last strict inequality
follows from log 2>56/81>20/29; the first of these follows by keeping
two terms in the positive atanh series for log 2.

Ordinary odd-integer spacing gives a different inequality:

\[
 2(K-1)\le\Delta\le(R-1)a,
 \qquad a\ge\frac{2(K-1)}{R-1}. \tag{2}
\]

In particular Delta/2 < (9483/100) K^(143/10). If r is the least
nonnegative integer with 2 times 3^r > Delta, then

\[
 r<7+\frac{91}{10}\log_2 K. \tag{3}
\]

Indeed 9483/100<3^5 and log_3 K<(7/11)log_2 K, the latter because
3^7>2^11. The slack in (3) is deliberate.

## Counting walks in a strip

Let N(L) count positive-integer exponent words of length L for which the
L+1 numbers H_t=t log 3-(sum of the first t exponents) log 2 have range
at most log(21/10). This section concerns arbitrary finite words.

Modulo log 2, the heights are the fixed rotation t log 3. Choose an index
j where the minimum height occurs and translate that minimum to zero.
In the strip [0,log(21/10)], each residue modulo log 2 has one possible
representative, except in the arc [0,log(21/20)], where it has two.
At t=j the representative must be zero, removing one binary choice.
Any choice of representatives determines at most one exponent word;
choices giving nonpositive exponents are simply overcounted.

For 0<=t<q put

\[
 x_t=\frac{3^t}{2^{\lfloor\log_2(3^t)\rfloor}}\in[1,2),
\]

and let C(q) be the maximum number of these q circular points in a
closed multiplicative arc of ratio 21/20, with C(0)=0. Sorting these
exact rational numbers and comparing endpoints proves C(53)=4. Every
block of 53 consecutive indices is a rotation of this same configuration.
For L+1=53u+v, 0<=v<53, it follows that

\[
 V(L)=4u+C(v),\qquad
 N(L)\le(L+1)2^{V(L)-1}. \tag{4}
\]

There are at most L+1 choices for j. For each j, at most V(L) indices
lie in the two-representative arc, one of them j, proving (4). The
finite occupancy calculation covers arbitrary arc positions: a maximizing
closed arc can have its first endpoint at one of its contained points.
The evidence recomputes every C(v), including C(53), with exact fractions.
No numerical logarithm comparison enters that calculation.

## The actual cycle contexts lie in the strip

Let n=floor(log_2 K), so n>=36, and choose

\[
 L_n=\left\lfloor7+\frac{91}{10}(n+1)\right\rfloor.
\]

By (3), L_n>=r, so (1) makes all K contexts of length L_n distinct.
Also 1000 L_n<2^n-1<=K-1. For n=36 this is the exact comparison
343000<2^36-1. Increasing n raises L_n by at most 10, whereas the
right side more than doubles; induction proves it for every n>=36.
In particular L_n<K.

For a context beginning at any cyclic position, the exact row equations
give H_t=log(y_(i+t)/y_i)-A_t, where A_0=0, the A_t are increasing,
and A_(L_n)<L_n/(3a). Therefore its height range is at most

\[
 \log R+\frac{L_n}{3a}
 \le\log R+\frac{109L_n}{600(K-1)}
 <\log R+\frac{109}{600000}<\log(21/10). \tag{5}
\]

For the last inequality, 109/600000<1/210<log(210/209).
This bound applies separately to every cyclic context, including those
crossing the chosen start. It does not assume that an anchored full-word
walk bounds all its cyclic factors.

Combining distinctness, (4), and (5) yields

\[
 K\le (L_n+1)2^{V(L_n)-1}. \tag{6}
\]

## Finite bins and the uniform tail

For each integer 36<=n<=63, the exact certificate computes L_n and V(L_n)
and verifies

\[
 (L_n+1)2^{V(L_n)-1}<2^n.
\]

For example n=36 gives L_n=343, V(L_n)=27, and the left side is
23085449216<68719476736. These are 28 finite integer inequalities,
not an enumeration of cycles or exponent words.

For n>=64, C(v)<=4 gives V(L_n)-1<=4(L_n+1)/53+3. The defining
bound L_n+1<=(91n+171)/10, followed by direct rational comparison,
gives V(L_n)-1<=3n/4+5. Also L_n+1<10n+20. Consequently

\[
 V(L_n)-1\le\frac34 n+5,
 \qquad (L_n+1)2^{V(L_n)-1}
 <(10n+20)2^{3n/4+5}<2^n. \tag{7}
\]

The last inequality holds at n=64 because 660<2048. Its left side
relative to 2^n decreases at every subsequent integer: the linear factor
increases by at most 67/66, and (67/66)^4<2. This proves the entire
tail, without extrapolating a finite count.

Equations (6)--(7) contradict 2^n<=K. Thus K<2^36, as claimed.

The proof supplies no corresponding strip for cycles of arbitrary spread.
The source-qualified exclusion of the finite remainder is the separate
corollary on the [claim card](_index.md).
