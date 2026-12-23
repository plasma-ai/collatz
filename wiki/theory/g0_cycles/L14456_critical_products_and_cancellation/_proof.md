---
name: theory/g0_cycles/L14456_critical_products_and_cancellation/_proof
desc: |
  Compare positive weight sums at two cuts. Exchange subwords
  on coprime periods and sum the resulting geometric series.
  Count prefixes after deleting a suffix of prescribed length.
tags: []
sources: []
created: 2026-12-23T05:53:30Z
updated: 2026-12-23T05:53:30Z
---

# theory/g0_cycles/L14456_critical_products_and_cancellation/_proof

***

For [[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
write $l_a,k_a$ for the length and weight of $a$, and likewise
for $b$. We use the shortcut map with odd branch $(3x+1)/2$
and even branch $x/2$.

## Two cuts

Let $V(v)=(D(v),N(v))$. The concatenation law is
$$
 V(uv)=3^{k_v}V(u)+2^{l_u}V(v).
$$
As in [[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_proof|L14154]],
$N(ab)-N(ba)=\det(V(a),V(b))$. After interchanging labels to
make the slope determinant one, $ab$ and $ba$ differ only by
swapping adjacent bits $01$ and $10$. Reversal gives the same
property for the upper pair in the opposite order. Thus the
determinant is a signed product of powers of two and three.

Give each block occurrence weight $2^i3^j$ for $i$ letters
before it and $j$ ones after it. At any starting cut on a
block boundary, with $A,B$ the weight sums by type,
$$
 V(w)=A V(a)+B V(b).
$$
The word contains a one, so $G$ is prime to six. Taking
determinants gives $G\mid A,B$. Rotation by the first bit
$e$ replaces $N$ by $(3^eN+eD)/2$. Thus every rotation has
the same $G$. Also a word is determined by $N,n,k$. The
exponent of two dividing a positive $N$ identifies the
position of the first one. Subtract its contribution and
iterate, with the positions still measured from zero.

Relabel so that $u,v$ copies of $a,b$ occur with $u\le v$.
The two slopes must both be below $\lambda$ since their
weighted mean is below it. Put $x=l_a\lambda-k_a$ and
$y=l_b\lambda-k_b$. Both are positive. Then
$$
 \delta=n\lambda-k=ux+vy\in(0,1),\qquad
 n\delta>uv|l_a y-l_b x|=uv.
$$
Every term of $A$ is at most $2^{n-l_a}$ because a suffix
made of complete blocks has slope below $\lambda$. Some
cyclic gap between copies of $a$ starts with $j\ge v/u$
copies of $b$. At the start of that gap $2^{jl_b}\mid A$.
Since $G$ is odd,
$$
 G2^{jl_b}\le u2^{n-l_a},\qquad
 q\ge(1-3^{-\delta})2^{l_a+jl_b}/u>
 \frac{2v}{3n}2^{n/u}.
$$
Here $1-3^{-\delta}\ge 2\delta/3$ by concavity.
As $u<\sqrt n$ this proves the first bound, and the
primitive bound too if $u<n^{1/4}$.

Now assume primitivity and $u\ge n^{1/4}$. Choose the block
$c$ accounting for at least half the letters. Let $J$ be
its multiplicity and $K$ the other multiplicity. Write $h$
for the shortest tuple length distinguishing the $J$ starts
in the cyclic list of gaps between copies of $c$, each gap
counting the intervening blocks. A full lap distinguishes
them by primitivity. Put $r=K/J$. On nonnegative $h$-tuples
of sum $s$ assign mass $(1+r)^{-h}(r/(1+r))^s$ to each.
The geometric series gives total mass one. The observed
tuples have mean sum $hr$, since they count each gap $h$
times. The geometric mean of their masses is at most $1/J$,
so
$$
 \ln J\le h(\ln(1+r)+r\ln(1+1/r))\le2h\sqrt r
$$
using $\ln(1+t)\le\sqrt t$. Two starts agree on $h-1$ gaps.
The shared prefix through $h$ copies of $c$ has length
$$
 L\ge h|c|\ge n\ln J/(4\sqrt{JK})>\sqrt n\ln n/16.
$$
The two values of $A$ agree modulo $2^L$ by the weights.
Equality would give equal $B$ since $D(b)>0$, hence equal
$N$ and identical rotations. Thus $G2^L$ divides a nonzero
difference bounded in magnitude by $u2^{n-l_a}$. The same
calculation gives $q>2^L 2v/(3n)$.

## Superposing exchanges

In a block of length $L$ and weight $H$ with $\gcd(L,H)=1$
and $H/L<\lambda$, mark disjoint intervals. For each choose
a different word of the same length and weight. Take pairwise
coprime $t_i\ge2$, one for each of $m\ge1$ intervals, and
$R=\prod t_i$. In copy $j$, for $0\le j<R$, make change $i$
exactly when $t_i\mid j$. The least cyclic period $d$ of the
concatenation divides $RL$ and has weight $dH/L$. Thus
$L\mid d$. A shift by $d$ must preserve all the changes in
copy zero, so $R\mid d/L$. The word is primitive.

With $X=2^L$, $Y=3^H$ write $F_t=X^t-Y^t$. By concatenation,
the unchanged numerator $C$ of one block changes by an
integer $c_i$ for each replacement, independent of the other
changes. For the whole word geometric summation gives
$$
 \frac ND
 =\frac1{F_R}\sum_{j=0}^{R-1}X^jY^{R-1-j}
 \left(C+\sum_{i:t_i\mid j}c_i\right)
 =\frac C{F_1}+\sum_i\frac{c_i Y^{t_i-1}}{F_{t_i}}.
$$
Hence $q\mid\prod_i F_{t_i}$ and $\log_2 q\le L\sum_i t_i$.

Take consecutive convergents $p'/d,p/\ell$ to $\lambda$,
respectively above and below it. Choose $a,b$ in either
common convention with vectors $(\ell,p),(\ell-d,p-p')$.
Their determinant has magnitude one and
$$
 0<x<1/\ell,\qquad y=(1+l_b x)/\ell\in(1/\ell,2/\ell).
$$
Thus the slopes lie in $(0,\lambda)$ for large $\ell$.
Repeating $ab$ exactly $\lfloor\ell/4\rfloor$ times gives
$n\asymp\ell^2$, $\delta\in(0,1)$ and the same return as
$ab$, with $q<2^{2\ell}$.

For the primitive examples take the block $(ab)^m a$,
replacing each marked pair $ab$ by $ba$. The counts $m+1,m$
are coprime, so unimodularity gives $\gcd(L,H)=1$.
Let $P_m$ be the product of the first $m-1$ odd primes and
$p_m$ the next one. Take $m$ maximal with $2P_m\le\ell/(4m)$.
Use those $m-1$ primes and the largest power $2^e$ with
$R=2^eP_m\le\ell/(4m)$. Then
$$
 \ell/(8m)<R\le\ell/(4m),\qquad
 2\le2^e<2(m+1)p_m/m.
$$
The second upper bound follows by testing $m+1$.
Since $P_m\ge m!$ and $p_m\ll m\ln m$ by the prime number
theorem, $m\ll\ln\ell/\ln\ln\ell$ and
$\sum_i t_i\ll m^2\ln m$. Now $L\asymp m\ell$ and
$$
 n\asymp\ell^2,\qquad
 1/8<\delta=R((m+1)x+my)<1,\qquad
 \log_2 q\ll\ell m^3\ln m.
$$
This proves the two upper estimates.

## Moments

Write $h=H_2(k/n)$. For $d\mid D$ rotate to the minimum of
the prefix count minus $k/n$ times the prefix length.
Every prefix then has at least the full slope and every
suffix at most that slope. Delete a suffix $v$ of length
$$
 l=\max(0,\lfloor\log_2 d\rfloor-\lceil\log_2(n+1)\rceil).
$$
In $N(v)$ each summand is at most $2^{l-1}$ by the slope of
the suffix after its position. Thus $N(v)<d$. Given the
remaining prefix, $d\mid N(w)$ fixes $N(v)$ modulo $d$ by
concatenation since $d$ is odd. Its weight too is known,
so $v$ is fixed. This is the deletion argument of
[Hong, Lemma 9](https://hexagonmath.org/pdf/2612.04976v1#page=9).

Since $k/n\ge1/2$, at most $(n+1)2^{(n-l)h}$ prefixes occur.
Allow $n$ rotations and divide by the number of primitive
words, at least $\binom nk-n2^{nh/2}\gg2^{nh}/n$, counting
proper powers by their bases. Hence
$$
 \Pr(d\mid G)\le n^{O(1)}d^{-h},\qquad
 \mathbb E G^s\le n^{O(1)}\sum_{d\mid D}d^{s-h}
 \le 2^{n\max(0,s-h)+o(n)}
$$
by the divisor bound. Indeed $D<2^n$, and for each fixed $B>1$
primes up to $B$ contribute at most $(n+1)^B$ choices of exponents.
Larger primes contribute at most $2^{n/\log_2 B}$.

For a matching lower rate $G\ge1$ always, and a single word
with $G=2^{n-o(n)}$ contributes at least $2^{n(s-h)-o(n)}$.
At the critical weight the primitive products above suffice.
To have $\delta\to0$ take $m=2$ instead and periods
$\lfloor\ell^{1/4}\rfloor$ and its successor. Then
$n\asymp\ell^{3/2}$, $\delta\asymp\ell^{-1/2}$ and
$\log_2 q\ll\ell^{5/4}$. Again $G=2^{n-o(n)}$.

For $1/2\le\alpha<\lambda$ let $L$ grow through primes and
put $H=\lceil L\alpha\rceil$. Use $0101$ followed by $H-2$
ones and $L-H-2$ zeros. Replace the two initial $01$ pairs
by $10$ with periods $L,L+1$ respectively. Then $n=L^2(L+1)$,
$k/n=H/L\to\alpha$, $D\sim2^n$ and $\log_2 q\le L(2L+1)$.
This proves the asserted moment and maximum rates.
