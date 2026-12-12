---
name: theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_proof
desc: |
  Project a random series onto a circle. A telescoping
  identity counts all times through a specified odd
  return. Integration over the width gives the harmonic
  weight and truncation gives the finite word sum.
tags: []
sources: []
created: 2026-12-12T23:06:34Z
updated: 2026-12-12T23:06:34Z
---

# theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_proof

[[theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_index|..]]

***

## 1. Two arcs on the circle

Use independent positive gaps $g_i$ with probabilities $2^{-g}$
at $g$ and write $G_i=\sum_{j\le i}g_j$. Evaluate
$$
                        \sum_{i\ge1}3^{i-1}2^{-G_i}
$$
in the reals and in the 3-adic integers. Write $U,Z$ for
the answers. Use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
for the real density $f$ with zero extension, including
$f(y)\asymp(1+y)^{-2}$ on the positive line and
$\sum_{y>0\ {\rm odd}}f(y)=1/2$.

For $s\ge0$ let $c_s$ be the unique even integer in
$[0,2\cdot3^s)$ representing $Z\bmod3^s$. Put
$$
                V_s=(c_s-U)/3^s\bmod2,\qquad 0\le V_s<2.
$$
For real $l\ge0$ set
$$
 \begin{aligned}
 C_s(l)&=2^l\Pr(0\le V_s<2^{-l}),\\
 B_s(l)&=2^l\Pr(1\le V_s<1+2^{-l}),\qquad
 A_s(l)=C_s(l)+B_s(l).
 \end{aligned}
$$
The gap lengths are the waiting times through successive
ones in fair bits. Conditioning on the first bit shows
that the mixture of the two maps $x/2,(3x+1)/2$ with
equal probabilities preserves the joint law, with the
same map used for both coordinates. It follows that
$$
                 A_s(l+1)=C_s(l)+B_{s-1}(l)\quad(s\ge1).
$$
Indeed $A_s(l+1)$ tests for an integer $m\equiv Z\bmod3^s$
with $0\le(m-U)/3^s<2^{-l-1}$. Under the even map the
previous representative is $2m$, even. Under the odd
map it is $(2m-1)/3$, odd and integral by the first trit.
Both changes are reversible and double the width in
normalized coordinates. The branch probabilities cancel
the extra factor two. Summing over $s$ and over $2S$
successive widths gives, for $0\le a<1$,
$$
 \sum_{l=0}^{2S-1}(B_S(l+a)-B_0(l+a))
      =\sum_{s=1}^S(A_s(a)-A_s(2S+a)).                         \tag{3}
$$

## 2. Inverting the gap lists

For each odd $y>0$ let $t_s(y)$ be the time of its $s$th
odd return, $t_0=0$. Write $J_h(y)$ for the number of odd
departures before time $h$. All sums over $y$ below use
positive odd integers. For $L\ge0$ we have
$$
 \begin{aligned}
 A_s(L)&=\sum_y\ \sum_{h:J_h(y)=s}
               \int_0^1 f(y-2^{h-L}u)\,du &&(s\ge1),\\
 B_s(L)&=\sum_y
               \int_0^1 f(y-2^{t_s(y)-L}u)\,du &&(s\ge0).
 \end{aligned}                                                 \tag{4}
$$
Expose $s\ge1$ gaps with total $h$ and list probability
$2^{-h}$. Put $P=\sum_{i=1}^s3^{i-1}2^{h-G_i}$, so
$2^h U=P+3^s U'$ with $U'$ of density $f$. Admissibility
of $m$ means $y=(2^h m-P)/3^s$ is an integer, necessarily
odd. The condition on $U'$ is $0\le y-U'<2^{h-L}$,
requiring $y>0$. Multiplying the probability by $2^L$
gives the integral. At each $U$ at most one $m$ qualifies.

The exponents $h-G_i$ in increasing order give precisely
the one positions of the parity word of $y$ of length $h$.
Indeed for a prescribed word the affine formula gives
$T^h y=(3^s y+P)/2^h$. Its integrality specifies one class
modulo $2^h$. The parity words give a bijection on these
classes since changing input bit $k$ changes parity $k$
after the shared prefix, by the odd numerator of its slope.
Conversely each such $y,h$ gives one gap list and $m=T^h y$.
For $B_s$ we require $m$ odd, which picks $h=t_s(y)$ exactly.
At $s=0$ the last formula follows from the law of $-U\bmod2$.

## 3. The large intervals

We claim uniformly for $0\le a<1$ that
$$
                 \sum_{s=1}^S A_s(a)=S+O(1).                  \tag{5}
$$
By (4) the left side counts the times $h\ge1$ with
$J_h(y)\le S$, using weights $X^{-1}\int_{y-X}^y f$,
$X=2^{h-a}$. Replacing them by $X^{-1}[y\le X]$
costs $O((1+h)2^{-h})$ at each $h$. Indeed a translation
of the interval by $u>0$ changes $O(1+\min(X,u))$ sites.
Integrate against $f(u)$.

On the full dyadic block $[0,2^h)$ the proportion among odds
is $p_h=\Pr(1+\operatorname{Bin}(h-1,1/2)\le S)$.
Then $\sum_{h\ge1}p_h=2S$ by the mean waiting time to
$S$ fair ones. To compare to $[0,X)$, partition by the
binary expansion of $2^{-a}$, taking at most one aligned
block of length $2^{h-d}$ for each $0\le d<h$ and a remainder
of length at most two. On each such block the first $h-d$
bits are still fair after the forced one. Couple the count
with the full count using these common bits. The discrepancy
in threshold probabilities is at most
$$
       \Pr(S-d<1+\operatorname{Bin}(h-1,1/2)\le S+d).
$$
Summed over $h$ this is at most $4d$ by the same waiting-time
identity. The block has normalized odd mass $2^{a-d-1}$.
Sum over $d$ and include endpoint and remainder errors
$O(2^{-h})$ per $h$. The answer is
$\tfrac12\sum_{h\ge1}p_h+O(1)$, proving (5).

## 4. The small intervals

For $j\ge1$, $0\le u\le2^{-j}$ and every positive integer $y$,
$$
                   |f(y-u)-f(y)|\ll_A (1+j)^{-A}              \tag{6}
$$
for every $A$. Use a fixed Lipschitz probability density $F$
supported inside $[1,2]$. By L13786 it suffices to check
$L^d F$ for $d=\lfloor j^{1/3}\rfloor$ large, where
$LF(x)=\tfrac13\sum_{g\ge1}F((2^g x-1)/3)$.
A summand has factor $3^{-d}$ and arguments along the inverse path
$x_i=(2^{a_i}x_{i-1}-1)/3$, $i=1,\ldots,d$. Consider only
paths that contribute at $y$ or $y-u$. On the contributing
path $0<x_i\le3(3/2)^d$ by the forward maps starting with
$x_d\le2$.

In either case the path from $y$ has positive coordinates,
each at least $3^{-i}$ by integrality of its scaled numerator.
Inductively every $a_i\le 6d$ for large $d$. Indeed the first
$i-1$ bounds keep the difference of the two inputs to this
step below $2^{6d^2-j}<3^{-d}/2$. Thus the contributing
input is at least $3^{-d}/2$, and the upper bound on its
output gives the asserted gap bound. The final argument
changes by at most $2^{6d^2-j}$, and there are at most
$(6d)^d$ paths. Lipschitz continuity and the uniform inverse
powers of $d$ from L13786 give (6).

The quadratic bound on $f$ gives a second bound $O(y^{-2})$.
Take the geometric interpolation with weight $3/4$ on this
bound and $A=8$ in (6). The resulting $O(y^{-3/2}(1+j)^{-2})$
is summable in $y,j$. At $j=0$ use the quadratic bound alone,
with the bounded case $y=1$ included.

In $\sum_{s=1}^S A_s(2S+a)$ the times in (4) range over
$1\le h\le t_S(y)$ exactly. We have
$$
 2^{t_S(y)}T^{t_S(y)}y
     =y\prod_{i<S}(3+1/T^{t_i(y)}y)\le4^S y .                   \tag{7}
$$
Thus $t_S(y)\le2S+\log_2 y$. For $y\ge3$ the shift in (4)
is at most $5y/6$ even at the last time by the first factor.
For $y=1$ use boundedness of $f$. Hence replacing the
integrals by $f(y)$ for $h\ge2S$ costs
$O((1+\log_2 y)y^{-2})$ per site. For smaller $h$ use
the summable bound from (6) with $j=2S-h$. This gives
$$
 \sum_{s=1}^S A_s(2S+a)=\sum_y f(y)t_S(y)+O(1),\qquad
                       B_S(2S)\ll1.
$$
The same bound from (6) in (4) at $s=0$ gives
$\sum_{l=0}^{2S-1}B_0(l+a)=S+O(1)$. Thus by (3) and (5)
$$
 \sum_{l=0}^{2S-1} B_S(l+a)= S+\sum_y f(y)(2S-t_S(y))+O(1)     \tag{8}
$$
uniformly.

## 5. The harmonic sum

Integrate (8) over $a$ and multiply by $\ln2$. The left
side becomes the expectation on $1<V_S<2$ of
$\min(4^S,1/(V_S-1))-1$, taking zero elsewhere.
Dropping the subtracted one costs at most one. Dropping
the region $0<V_S-1<4^{-S}$ costs at most $B_S(2S)$.

Truncate the series to the first $n$ fair bits. Its real
value is $P_w/2^n$ when the bits are read in reverse order
to form $w$. Indeed if the exposed ones have positions
$G_i$ counted from one, their reversed positions from
zero are $n-G_i$. When the word has at least $S$ ones the
truncation agrees with $Z$ modulo $3^S$. The probability
of fewer ones is at most $2^S(3/4)^n$ by Markov. The mean
square root of the real remainder is
$O(((\sqrt2+\sqrt6)/4)^n)$ by independence of the remaining
series, the finite half moment and the mean square root of
a branch slope. Thus the probability of real error exceeding
$2^{-6S}$ is $O(2^{3S}(0.97)^n)=o(4^{-S})$.

On the good event the point on the circle moves by at
most $2^{-6S}/3^S$. A crossing of either endpoint of
$[1+4^{-S},2)$ requires $U$ within $2^{-6S}$ of a translate
of the integers. Each such probability is $O(2^{-6S})$ by
the quadratic bound, uniformly in the translate. Off these
exceptions the change in the restricted reciprocal is at
most $16^S2^{-6S}$. On every exception the cost is at most
$4^S$.

For the truncated series, $2^n(V_S^{\rm trunc}-1)$ modulo
$2^{n+1}$ is exactly $t_w$ by the even choice of the
representative. Thus averaging the restricted reciprocal
over the $2^n$ words gives $H_S$, and
$$
                 E_S=(\ln2)\sum_y f(y)(2S-t_S(y))+O(1).
$$

Let $\sigma(y)$ be the first odd return index at one,
allowing zero and infinity. Each gap before entry is at
least one and subsequent gaps are two. Taking logs in (7)
gives
$$
 \log_2(6/5)\min(S,\sigma(y))-\log_2 y
    \le 2S-t_S(y)\le\min(S,\sigma(y)).
$$
For finite positive $\sigma$, $\tau(y)=t_\sigma(y)-1$
since the trajectory enters at two. Thus
$\sigma\le\tau(y)\le2\sigma+\log_2 y$ by the final gap of
at least two and (7). Sum with $f(y)\asymp y^{-2}$ and use
$\tau(2^j y)\le j+\tau(y)$ to obtain (1). Dividing by $S$
and using dominated convergence proves (2) since a single
infinite time contributes a fixed positive amount to the
normalized sum. Monotone convergence gives the bounded
subsequence test.
