---
name: theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_proof
desc: |
  Counting one leading bit followed by zeros detects
  every miss of one. A shorter string detects escape.
  The length of the string selects an entry time scale.
tags: []
sources: []
created: 2026-12-13T00:07:21Z
updated: 2026-12-13T00:07:21Z
---

# theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_proof

[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|..]]

***

## 1. Cutting a word

Put $K=2^{n-L}$. The pattern says exactly that
$$
             P_w=2^n m+3^s k,\qquad m\text{ odd},\quad 0<k<K .
$$
Indeed $C_w=2^n+k$ since multiplying $2^n$ by any odd number
preserves its residue modulo $2^{n+1}$. Equality at $k=0$
is impossible since a nonzero $P_w$ has valuation at two
equal to the position of its first one. Requiring $m>0$
gives the count for $R^+$. This is automatic if $3^s K\le2^n$.

For any integer input $x$, the word $w$ is its parity
itinerary if and only if $3^q x+P_w$ is divisible by $2^n$.
Indeed the first parity is forced modulo two. Substituting
its image and dividing by two repeats the test. The output
is $(3^q x+P_w)/2^n$.

Take $m>0$. If $q\le s$, the negative integer $-3^{s-q}k$
would reach $m$, which is impossible. Split $w=vu$ just
before the $s$th one from the right. Put $b=|v|$, $h=|u|$.
Since $P_w=3^sP_v+2^b P_u$, we have
$$
             y=(P_v-k)/2^b=(2^h m-P_u)/3^s .
$$
The denominators are coprime, so $y$ is integral. It follows
$u$ to $m$ and hence is positive and odd. Thus $h=t_s(y)$,
the time of the $s$th odd return. Conversely any positive
odd $y$ with $t_s(y)=h\le n$ and prefix $v$ of length $n-h$
with $0<P_v-2^{n-h}y<K$ gives such a word by appending
the actual itinerary. Each counted word fixes $k,m$, the
split and $y$ uniquely.

Write $U_b=P_v/2^b$ under fair independent prefix bits.
Set $a_h=2^{h-L}$ and
$$
     D_h(x)=a_h^{-1}\#\{y:t_s(y)=h,\ y<x<y+a_h\}.
$$
The exact count is
$$
                  R^+(s,L)=\sum_{h=s}^n \mathbb E D_h(U_{n-h}),
                                                                    \tag{5}
$$
since $2^b/K=1/a_h$. All site sums use positive odd integers.

## 2. A real interval at the cut

Uniformly for $0\le L\le2s$,
$$
 \begin{aligned}
    R^+(s,L)&=\sum_y A(y,2^{t_s(y)-L})+O(2^{-s/3}),\\
    A(y,a)&=\frac1a\int_0^a f(y+u)\,du
           \asymp\frac{1}{y(y+a)} .                             \tag{6}
 \end{aligned}
$$
Here and below use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
for $f(x)\asymp(1+x)^{-2}$ on $x>0$ and continuity at
positive integers. Read the bits of $v$ in reverse order
and continue independently forever. The waiting times through
successive ones are independent with probabilities $2^{-g}$
for $g\ge1$. Thus $U_b$ is a partial sum of the nonnegative
series in L13786. Its limit $U$ has density $f$, and
$$
                  U=U_b+3^{\#v}2^{-b}U',
$$
where $\#v$ counts ones and $U'$ is independent of the prefix
with the same law as $U$.

For $h>3s$ both variables contribute in total $O(2^{-s/2})$.
Indeed $D_h(x)\le\min(x,1+a_h)/a_h\ll\sqrt{x/a_h}$ for
$x\ge0$ in this range and $\mathbb E\sqrt U<\infty$.
For the remaining $h$ we have $b\ge125s$. Independence gives
$$
 \Pr(U-U_b>2^{-3s})
  \ll 2^{3s/2}\left(\frac{1+\sqrt3}{2\sqrt2}\right)^b
  \le 2^{3s/2}(0.97)^b .
$$
On the complementary event a change of count requires $U$
within $2^{-3s}$ of an integer or its translate by $a_h$.
This has probability $O(2^{-3s})$ by the quadratic bound on
$f$, uniformly in the translate. The cost on either event
is $O(2^s)$ by $h\ge s$. Summing and then integrating
$D_h(U)$ gives (6).

## 3. The return times

Write $y_i=T^{t_i(y)}y$ with $t_0=0$. Then
$$
             2^{t_s(y)}y_s
              =3^s y\prod_{i<s}(1+1/(3y_i)).                    \tag{7}
$$
The product is bounded by an absolute constant on any segment
of distinct odd states. To see this, take a segment through
the corresponding shortcut steps, stopping at the last
distinct odd state. The intervening even states are distinct
as a repeat would force a repeated following odd state.
In the shell $[2^j,2^{j+1})$ disregard the final $j$ positions
of the segment. The remaining shell sites with more than
$3j/5$ odd departures in the next $j$ steps number
$O(2^j e^{-c j})$ for some $c>0$, by the parity bijection
and the binomial tail bound. The other sites have distinct
images after $j$ steps, at most
$2\cdot3^{3j/5}+(3/2)^j$ by the affine formula, maximizing
the offset by taking all ones. Since $3^{3/5}<2$, division
by $2^j$ and summation bounds the sum of reciprocals.

On reaching one every subsequent gap is two. On a miss
$2^{t_s(y)}\le y(10/3)^s$ by (7). Thus at $L=\lfloor7s/4\rfloor$
the widths in (6) tend to infinity for hits and to zero
for misses, since $(10/3)^4<2^7$. At $L=\lceil s\log_2 3\rceil$
the widths diverge for any eventual cycle by (7). Every
other path consists of distinct states and tends to infinity,
so the widths tend to zero by the product bound. In either
case $R^+=R$ for all sufficiently large $s$. Equation (6)
supplies a summable majorant and the limits in (1) follow.

At $L=2s-J$ in (2) the width divided by $y$ for
$\sigma=\sigma(y)\le s$ is
$$
                2^J(3/4)^\sigma\prod_{i<\sigma}(1+1/(3y_i)).
$$
The product is between one and an absolute constant.
For $\sigma>s$ the width divided by $y$ is at most
$(10/3)^s 2^{-7s/4}\le1$, and $2^J(3/4)^\sigma\le1$.
Now (6) proves (2) since the term at one alone is at least
a constant times $2^{-s/4}$. For $1<r<2$ the sum of
$r^J/(1+2^{J-u})$ over $J\ge1$ is comparable to $r^u$
for every $u\ge0$, by splitting at $u$. This also holds
with infinite sums at $u=\infty$. Apply (2) with
$u=\sigma(y)\log_2(4/3)$ and sum by positivity to get (3).

## 4. Summing pattern lengths

We show
$$
       \sum_{L=0}^{2s-1}R^+(s,L)
                =\sum_y f(y)(2s-t_s(y))_++O(1).                 \tag{8}
$$
For $L<t_s(y)$, (6) bounds the sum at $y$ by
$O((1+\ln y)/y^2)$, splitting the dyadic widths at $y$.
For $L\ge t_s(y)$ use
$$
    \sup_{0\le u\le2^{-j}}|f(y+u)-f(y)|
               \ll y^{-3/2}(1+j)^{-2},\qquad j=L-t_s(y).
$$
Here is the right side version of the continuity argument in
[[theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_proof|L13811, Section 4]].
For large $j$ approximate $f$ by $d=\lfloor j^{1/3}\rfloor$
iterations of the operator of L13786 on a fixed Lipschitz
probability density supported inside $[1,2]$. The uniform
error is $O(j^{-8})$ by L13786. Each summand has factor
$3^{-d}$ and follows $x_i=(2^{g_i}x_{i-1}-1)/3$.
A path contributing at either argument has coordinates there
positive and at most $3(3/2)^d$ by forward iteration.
At $x_0=y$ every coordinate has odd numerator at denominator
$3^i$, so its absolute value is at least $3^{-i}$.
Inductively all $g_i\le6d$. Indeed previous gap bounds make
the discrepancy before this step at most $2^{6d^2-j}<3^{-d}/2$.
The contributing input is therefore at least $3^{-d}/2$ and
its output bound gives $g_i\le6d$. The Lipschitz cost over at
most $(6d)^d$ paths is $O((6d)^d 2^{6d^2-j})$.
Interpolate the resulting $O(j^{-8})$ with the quadratic
bound, giving the latter weight $3/4$. Bounded $j$ need
only the quadratic bound.

Summing the errors first in $L$ and then over $y$ proves (8).
By (7), $t_s(y)\le2s+\log_2 y$, so removing the positive
part costs $O(1)$. The identity for $H_s-s\ln2$ at the end
of the proof of L13811 now gives (4).
