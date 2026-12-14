---
name: theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair/_proof
desc: |
  Project reciprocal weights from ordinary orbits.
  In the converse direction, two choices of the odd
  branch give three binary expansions without adjacent
  ones. Apply this at two scales to recover a fixed
  ordinary integer of positive limiting weight.
tags: []
sources: []
created: 2026-12-14T13:53:53Z
updated: 2026-12-14T13:53:53Z
---

# theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair/_proof

[[theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair/_index|..]]

***

Use the notation of the statement. Since $Q$ is odd
and $Q\equiv1\bmod3$, both affine maps in (1) are
permutations. Multiplication by two moves the top
bit to the bottom because $2^p\equiv1\bmod Q$.
This also fixes the word of all ones. Thus $R^p$
is the identity and (2) is unchanged if $i$ ranges
over all nonnegative integers.

The constant vector one is feasible and the constraints
are closed in a finite cube. Both costs are continuous,
so all minima exist. Under (3), iteration gives
$w(R^i(x))\ge2^{-i}w(x)$. Hence $H'=H$ there, using
$i=0$ for the reverse bound. Also the maximum in (1)
is at most the sum. We will construct witnesses for
the maximum with (3) and recover ordinary orbits from
the sum with (2).

## 1. Affine words

For letters $b_t\in\{0,1\}$ let $J_t$ count ones among
$b_0,\ldots,b_{t-1}$. Set
$$
 P_0=0,\qquad P_{t+1}=3^{b_t}P_t+2^t b_t .
$$
For $x_0=x$ and $x_{t+1}=D_{b_t}(x_t)$, induction gives
$$
 2^t x_t\equiv3^{J_t}x+P_t\pmod Q,\qquad
 0\le P_t\le3^{J_t}(2^t-1).                                  \tag{5}
$$
Indeed the contribution of letter $b_s$ to $P_t$
is at most $2^s3^{J_t}$ for $s<t$. On the ordinary
orbit $x_t=T^t x$ with $b_t=x_t\bmod2$, the same
formula holds with equality in the integers in place
of congruence.

## 2. Weights from an ordinary failure

For $a=5/3$ let $E$ be the positive integers missing
one. For $a=3/2$ let $E$ be those escaping. Suppose
$E$ is nonempty. It is closed under $T$ and doubling.
We construct weights $0<h(n)\le1/n$ on $E$ such that
$$
 h(2n)=\tfrac12h(n),\qquad
 h(n)\le a h(Tn)\quad(n\text{ odd}).                         \tag{6}
$$
At $5/3$ take $h(n)=1/n$. An odd member is at least
three, so $Tn/n=(3+1/n)/2\le5/3$.

For escape we first show that the reciprocals along
each escaping orbit sum to a finite value. Its terms
are distinct, since any repeat would give a cycle.
Fix $d\ge1$ and consider the sites $u$ of this orbit
in $[2^d,2^{d+1})$. Their words of the next $d$
parities are distinct. By (5), matching words for
$u,v$ would give $2^d\mid3^{J_d}(u-v)$, forcing
$u=v$ in this interval.

The number with $J_d>3d/5$ is therefore at most
$$
 (3/2)^{-3d/5}\sum_{j=0}^d\binom dj(3/2)^j
       =\big((5/2)(2/3)^{3/5}\big)^d .
$$
The other sites have $T^du<3\cdot3^{3d/5}$ by (5).
These outputs are distinct, since moving all sites
on this one orbit forward by $d$ preserves distinctness.
Both $(5/2)(2/3)^{3/5}$ and $3^{3/5}$ are below two,
as seen by taking fifth powers. Multiplying the two
counts by $2^{-d}$ and summing in $d$ proves the
reciprocal bound.

Now at $a=3/2$ take
$$
 h(n)=\frac1n
   \prod_{\substack{j\ge0\\T^jn\ {\rm odd}}}
                  \frac{3T^jn}{3T^jn+1}.
$$
The product is positive since $\ln(1+1/(3u))\le1/(3u)$.
Removing the first step gives $h(2n)=h(n)/2$. For
odd $n$ the first factor gives
$$
 \frac{h(n)}{h(Tn)}=\frac{Tn}{n}\frac{3n}{3n+1}=\frac32 .
$$

In either case put
$$
 A=\max_{n\in E} h(n),\qquad
 w(x)=A^{-1}\max_{\substack{n\in E\\n\equiv x\bmod Q}}h(n)
$$
with empty maxima zero. The nonempty maxima exist
because $0<h(n)\le1/n$. In particular $A>0$ is
independent of $p$ and $\max_X w=1$. For an attaining
$n$ in the class of $x$, the class of $2n$ gives (3)
and that of $Tn$ gives the maximum inequality in (1),
by (6). The parity used here is that of $n$.
The inequalities are automatic for an empty class.
If $x\in B$ then every lift $n\in E$ has $n\ge x>3Q/4$,
so $QH\le4/(3A)$.
This bounds all four scaled minima at every modulus.

## 3. A restriction on binary expansions

On the circle $\mathbb R/\mathbb Z$ let
$$
 C=\{u:\{2^j u\}\le2/3\text{ for all integers }j\ge0\},
$$
where braces around a number denote fractional part.
We claim
$$
             z,3z,9z\in C\quad\Longrightarrow\quad
                       3z\in\{0,1/2\}.                       \tag{7}
$$

Take $u,3u\in C$. Write the fractional part of $u$
in binary, ending in zeros for a dyadic rational.
Its digits $c_1,c_2,\ldots$ have no consecutive ones,
since shifting such a pair to the front gives at least
$3/4$. Thus the following sum has binary digits
$c_j+c_{j+1}$, even when it ends in ones.
$$
             3\{u\}=c_1+\sum_{j\ge1}(c_j+c_{j+1})2^{-j}.
$$
If $3u$ were nondyadic this would be its unique
fractional expansion. Any $c_j=1$ for $j\ge2$ would
give two adjacent ones in it, impossible for $3u\in C$.
With no such digit, $u$ itself would be dyadic.
Thus $3u$ is dyadic, allowing for an expansion of the
sum ending in ones.

If $u$ is dyadic and $u,3u\in C$, its denominator
cannot exceed two. Otherwise, doubling to denominator
four gives $1/4$ and $3/4$ in some order from $u,3u$.
Both would have to lie in $C$. Apply the first
conclusion to $u=z$ and the second to $u=3z$ to
obtain (7).

## 4. Rotations of a site of positive weight

Suppose along a sequence of odd $p\to\infty$ we have
weights satisfying the sum in (1), $\max_X w=1$ and
$QH'(w)\le M$ for a fixed $M$. Take any sequence
$x\in X$ with $w(x)\ge\delta>0$, and any integers
$i\ge0$ with $2^i=o(Q)$. We prove that every limit
$z$ of $2^i x/Q$ on the circle satisfies
$$
                            3z=0.                             \tag{8}
$$

Pass to a subsequence giving $z$. We first show
that every such limit is in $C$. For each fixed
$k\ge0$, the rotation $R^{i+k}(x)$ eventually lies
outside $B$. Otherwise (2) would give
$M\ge Q\delta\,2^{-i-k}$, whose right side tends to
infinity. For $y\in X$ the real number $y/Q$ has
the binary expansion repeating the $p$ bits of $y$,
by the geometric series. The all-ones word gives one.
For fixed $k\ge0$ and $N\ge1$, the first $2N$ digits of
$R^{i+k}(x)/Q$ eventually have no consecutive ones,
using the exclusion for $k$ through $k+2N-2$.
Each successive pair contributes at most the digits
$10$. Thus the upper limit of the real ratios is at
most
$$
             \sum_{j=1}^N2^{1-2j}+2^{-2N}.
$$
Letting $N$ increase gives $2/3$. On the circle these
ratios tend to $2^k z$ along the chosen subsequence.
The image of $[0,2/3]$ on the circle is closed, so
$z\in C$.

To obtain the other two points in (7), start at $x_0=x$.
Use $b_t=0$ if $w(D_0(x_t))\ge(3/2)w(x_t)$ and
$b_t=1$ otherwise. In the latter case the sum in (1)
gives $w(D_1(x_t))\ge w(x_t)/(4a)$. Consequently
$$
 1\ge w(x_t)\ge\delta(3/2)^{t-J_t}(4a)^{-J_t}.
$$
While $J_t\le2$ this bounds $t$ in terms of $\delta,a$.
In particular the first two choices of $D_1$ occur in
bounded time. At $t_0=0$ and the times $t_1,t_2$ just
after those choices the weights are at least
$\delta/(4a)^2$.

Apply the rotation argument at $x_{t_j}$ with exponent
$i+t_j$, for $j=0,1,2$. We still have $2^{i+t_j}=o(Q)$.
By (5), on the circle,
$$
 \frac{2^{i+t_j}x_{t_j}}Q
     =3^j\frac{2^ix}Q+\frac{2^i P_{t_j}}Q
                     \longrightarrow 3^j z .
$$
The $P_{t_j}$ are bounded since the times are bounded,
so the error tends to zero even when $i$ grows.
This gives $z,3z,9z\in C$, so $3z\in\{0,1/2\}$.

Pass to a further subsequence fixing $b_0$ and a
circle limit $z'$ of $2^i x_1/Q$. The same argument
starting at $x_1$ gives $3z'\in\{0,1/2\}$, since
$w(x_1)\ge\delta/(4a)$. The first step gives
$2z'=3^{b_0}z$ as $2^i/Q\to0$. Thus
$0=2(3z')=3^{b_0}(3z)$. The multiplier is odd,
so this excludes $3z=1/2$ and proves (8).

## 5. Recovering an ordinary orbit

Take a maximizing site $x$ and set $y=D_1(x)$.
The selection above must choose $D_1$ first since
$w(x)=1$, so $w(y)\ge1/(4a)$. At scale $i=0$,
let $z,v$ be any joint circle limits of $x/Q,y/Q$.
By (8), $3z=3v=0$. Also $2v=3z$ by the odd branch,
so $v=0$. The words $y$ eventually avoid $B$, hence
$y/Q\to0$ also in the reals.

If $y$ were unbounded, take a subsequence with
$y\to\infty$. At the second scale choose $i\ge0$
with
$$
                     1/16\le2^i y/Q<1/8 .
$$
This is possible by successive doubling and gives
$2^i/Q<1/(8y)\to0$. Thus (8) applies to $y$ with
this moving exponent. A real limit $r$ lies in
$[1/16,1/8]$, so $3/16\le3r\le3/8$, contradicting
$3r=0$ on the circle. Hence $y$ is bounded.

Fix $y$ on a subsequence. By a diagonal subsequence
let $w(n)\to w_*(n)$ for every fixed positive integer
$n$, eventually in $X$. We have $w_*(y)\ge1/(4a)$.
For $b=n\bmod2$, eventually $D_b(n)=Tn$. With
$c=1-b$ the other branch has representative
$$
                    D_c(n)=(Q+3^c n+c)/2 ,
$$
since $3^c n+c$ is odd and eventually below $Q$.
Its ratio to $Q$ tends to $1/2$. Its weight tends
to zero by (8) with $i=0$, as any positive lower
bound on a subsequence would force $3/2=0$ on the
circle. Passing to the limit in the sum gives
$$
 w_*(n)\le
 \begin{cases}
  \tfrac12 w_*(Tn)&n\text{ even},\\
  a w_*(Tn)&n\text{ odd}.
 \end{cases}
$$
Every ordinary iterate of $y$ therefore has positive
weight. The return from one through two has product
$a/2<1$, so $y$ misses one. At $a=3/2$, any cycle
of length $d$ with $j$ odd steps has product $3^j/2^d$.
It has an odd step since halving alone decreases every
positive integer. Thus at a cycle site $n$ we have
$2^d n=3^j n+P_d$ with $P_d>0$ by (5). The product
is strictly below one, excluding every cycle of
positive weight. The orbit then has no repeat and
escapes.

Failure of divergence in any test gives the bounded
subsequence used in Section 4. The resulting ordinary
failure gives the uniform bound of Section 2 for
all four tests. This proves (4).
