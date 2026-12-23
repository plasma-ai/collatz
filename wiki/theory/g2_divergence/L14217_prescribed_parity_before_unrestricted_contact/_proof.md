---
name: theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof
desc: |
  A dyadic denominator forces enough even steps in every
  long inverse history. Cut 32 odd returns beyond the
  prescribed odd count and sum first crossings over the cuts.
  Count late targets by a fractional moment on complete binary
  periods. Use aligned blocks to separate the two period costs.
tags: []
sources: []
created: 2026-12-22T23:16:19Z
updated: 2026-12-22T23:19:37Z
---

***

For [[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
we work directly with the two branches of $T$. We first fix the
parities and the first 32 ternary digits of the start. We then
exclude unwanted visitors by counting additional ternary classes
for short visits and distinct possible endpoints for long visits.

## The prescribed word

Keep $w,D,k,N$ from the statement. Write $|w|_1$ for the number
of ones and put
$$
 h=7D+8,\qquad a=1+2D+|w|_1,\qquad R=h+a,\qquad b=32 .
$$
The word $1^{h+1}0\,1^{2D}w$ has $R$ ones and $D$ zeros, so
$k=R+D\ge20$. Prescribe these $k$ bits and one more bit equal to
one, making $y=T^k n$ odd. This fixes one class modulo $2^{k+1}$.
Indeed, adding $2^i$ to a start preserves its first $i$ bits
and adds $3^j$ to its site at date $i$, where $j$ counts the
ones in those bits. The two lifts therefore split the next bit.
On this class $y$ is affine in $n$ with slope $3^R/2^k$.

Require $n\equiv1\pmod{3^b}$ and $N\le n<2N$. Every visitor to
an earlier site continues to $y$. To bound the sources of $y$
it suffices to treat odd starts, since an even start must reach
its odd part before or upon arrival at $y$. Let $U$ be the next
odd iterate of an odd integer, at a strictly positive date.

Use the coordinate $P=x+1$. An odd step multiplies $P$ by $3/2$,
and an even step sends it to $(P+1)/2$. In particular the first
$h+1$ ones give $2^{h+1}\mid n+1$. After the first $h$ ones,
the rest of the word gives
$$
 y+1=F(3/2)^h(n+1)+Y,\qquad F=(3/2)^a2^{-D}.                    \tag{3}
$$
Here $Y$ is the result of applying the affine branches of
$1\,0\,1^{2D}w$ formally to $P=0$. We have
$$
       0<Y<2F,\qquad
       \text{reduced denominator of }Y=2^{a+D-1}.                \tag{4}
$$
The first zero contributes $3^{a-1}/2^{a+D-1}=2F/3$. A later
zero with $j$ preceding zeros and $u$ ones since the first zero
contributes $2^j(2/3)^u$ times this amount. These ratios sum to
at most $\sum_{j=1}^{D-1}2^j(2/3)^{2D}<(8/9)^D$.
For the denominator, the first zero gives $1/2$. Each subsequent
step doubles the denominator and leaves an odd numerator.

## A lower bound on even departures

Reverse any actual path from a positive odd integer to $y$.
Write $M_0=y$ and $M_j$ for the site after reversing $j$ odd
returns. The $j$th gap in reverse order has length $1+e_j$,
meaning one odd and $e_j$ even departures in forward order.
Thus $M_j=(2^{1+e_j}M_{j-1}-1)/3$. Put $E_j=\sum_{l=1}^j e_l$
and $C_0=0$. Iteration gives
$$
\begin{aligned}
 M_j+1&=(2/3)^j2^{E_j}(y+1)-C_j,\\
 C_j&=(2/3)(2^{e_j}C_{j-1}+2^{e_j}-1),\\
 0&\le C_j\le(2/3)(2^{E_j}-1).
\end{aligned}                                                     \tag{5}
$$
The inequality follows by substituting $C_{j-1}\le2^{E_{j-1}}-1$.

Put $m=5D$. We claim that every history reaching depth $a+m$
has $E_{a+m}\ge D$. Suppose instead $E_{a+m}<D$. For $D\le i\le m$
consider
$$
\begin{aligned}
 B_i&=M_{a+i}+1-2^{E_{a+i}-D}(3/2)^{h-i}(n+1)\\
    &=(2/3)^{a+i}2^{E_{a+i}}Y-C_{a+i}.
\end{aligned}                                                     \tag{6}
$$
These numbers are integers since $h-i+D-E_{a+i}\le h$.
By (4) each is less than $2(2/3)^i2^{E_{a+i}-D}\le(2/3)^i$.

None can vanish. If $B_i=0$, following those $a+i$ gaps forward
from formal input $P=0$ would give $Y$, since their linear term
on the actual input would be the first term in (3). With no
zeros the formal output is zero. Otherwise the exact denominator
forces length $a+D-1$ from the first zero inclusive. With fewer
than $D$ zeros there are then at least $a$ ones after that zero.
Its contribution alone is at least $3^a/2^{a+D-1}=2F$, contrary
to (4).

Thus $B_i\le-1$. At $i=D$ we have
$|B_D|\le(2/3)2^{E_{a+D}}$ by (5). For $D<i\le m$,
with $e=e_{a+i}$, the recurrence gives
$$
 |B_i|=(2/3)(2^e|B_{i-1}|+2^e-1)
           \le (2/3)2^{2e}|B_{i-1}|.
$$
This uses $2^{e+1}-1\le 2^{2e}$. The total exponent of two
in these bounds is $E_{a+D}+2(E_{a+m}-E_{a+D})\le2D$. Thus
$$
 1\le |B_m|\le (2/3)^{4D+1}2^{2D}=(2/3)(64/81)^D<1,
$$
a contradiction.

At depth $j<R$ the coefficient of $n+1$ in $M_j+1$ is
$\lambda=(3/2)^{R-j}2^{E_j-D}$. It is at least $3/2$.
For $j\ge a+m$ use the claim, and for $j<a+m$ use
$R-j>h-m=2D+8$ and $(3/2)^2>2$. Also
$C_j\le(2/3)2^D\lambda$. Hence
$$
 M_j+1\ge\lambda\big(n+1-(2/3)2^D\big)>4n/3+1,
$$
since $n\ge2^{512k}>6\cdot2^D$. This excludes all such sources.
It also proves distinctness of the prescribed sites. Omitting
a loop from the path from $n$ to $y$ would remove at least
one odd departure, since halvings alone cannot form a loop.

## The cut at the prescribed odd count

If the history reaches depth $R$, set $\delta=E_R-D\ge0$.
Let $E_*=E_{a+m}\ge D$. The contribution of $C_{a+m}$ to
$C_R$ is $(2/3)^{h-m}2^{E_R-E_*}C_{a+m}$. The rest is bounded
by (5) starting from zero with $E_R-E_*\le\delta$. Thus
$$
 C_R\le (2/3)\big((1+2^D(2/3)^{h-m})2^\delta-1\big)
     \le (2/3)\big((17/16)2^\delta-1\big),
$$
using $2^D(2/3)^{h-m}=(8/9)^D(2/3)^8<1/16$.

Use the formula (6) at $i=h$ without the earlier assumption on
$E_{a+m}$. Now $-C_R\le B_h<2(2/3)^h2^\delta<2^\delta/10$.
Therefore
$$
 M_R=2^\delta(n-1)+A,\qquad
 A=2^{\delta+1}-1+B_h,\qquad
 2^\delta\le A<(21/10)2^\delta.                                \tag{7}
$$
Indeed $A$ is odd, and at $\delta=0$ integrality gives $B_h=0$.
At $\delta\ge1$ the lower bound follows from
$A\ge(31/24)2^\delta-1/3$. In particular $A=1$ exactly when
$\delta=0$.

Each $(A,\delta)$ gives at most one history of these $R$ gaps
across the entire prescribed binary class. Increasing $n$ by
$2^{k+1}$ increases $y$ by $2\cdot3^R$. With the same reverse
gaps this adds $2^{1+j+E_j}3^{R-j}$ to $M_j$ for $j\le R$,
preserving positivity, integrality and oddness. The shift at
$R$ agrees with (7). Thus any two histories for the same pair
lift to a common larger $n$, where they must agree by forward
determinism from the same $M_R$.

## Thirty-two more odd returns

For $0\le t\le b$ further reverse gaps of total length $f$,
reverse the same gaps from $A$. This yields a positive odd
integer $j$. Indeed the starting difference $2^\delta(n-1)$
is divisible by $3^b$. At each reverse step it is multiplied
by the corresponding power of two and divided by three,
so it stays even and integral. The reverse formula on a
positive odd input is positive whenever integral. Thus
$$
 M_{R+t}=\gamma(n-1)+j,\qquad
 \gamma=2^{\delta+f}/3^t,\qquad U^t j=A,\qquad
 j\le 2^f A/3^t<(21/10)\gamma .                                \tag{8}
$$
If $j\ge3$ then $\gamma>10/7$, excluding a source through $4n/3$.
If $j=1$, then $A=1$, $\delta=0$, $f=2t$ and the source is
$(4/3)^t(n-1)+1$. Only $t=0,1$ lie in range. These are $n$
and $(4n-1)/3$. The latter is odd and maps to $2n$ and then $n$.

For deeper histories cut at $t=b$. Each residual $j$ fixes
$A=U^b j$ and the $b$ extra gaps. By (7) there are at most two
possible exponents $\delta$, since the ratio of the largest to
the smallest possible $2^\delta$ is less than $21/10<4$. Each
choice fixes at most one cut by uniqueness above. For odd
$j<11$, use the two lists of odd returns
$$
              9,7,11,17,13,5,1\qquad\text{and}\qquad 3,5,1 .
$$
All five reach one within six returns, so $A=1$, $\delta=0$
and the final 26 forward gaps have length two. In particular
$\gamma^{-1}\le(3/2)^6(3/4)^{26}$. Summing over the cuts gives
$$
 \sum_{\rm cuts}\gamma^{-2}
 \le 2(21/10)^2\sum_{\substack{j\ge11\\j\ {\rm odd}}}j^{-2}
       +5(3/2)^{12}(3/4)^{52}
 \le \frac{2(21/10)^2}{20}+5(3/2)^{12}(3/4)^{52}
 <\frac9{20}.                                                   \tag{9}
$$
Convexity bounds the odd sum by half the integral of $x^{-2}$
from 10 to infinity, using intervals $[j-1,j+1]$.

## Counting short arrivals by ternary classes

Take $s=192k$. For a fixed cut in (8) at $t=b$ put
$z=(n-1)/3^b$. Its site is $2^{\delta+f}z+j$. Extend backwards
by individual inverse shortcuts $x\mapsto 2x$ or
$x\mapsto(2x-1)/3$. Stop the first time the coefficient of
$n$ is at most $4/3$. Thus after $l$ further steps, $u$ of
them odd inversions, the stopping test is
$$
                        \gamma 2^l/3^u\le4/3 .
$$
Keep stops with $l\le s$. The inverse expression at that point
is $(2^l(2^{\delta+f}z+j)-c)/3^u$ with integral $c$ independent
of $z$. Integrality forces a single class of $z$ modulo $3^u$.
Counting even those classes that might fail other conditions,
their relative costs among the $3^s$ residues of $z$ satisfy
$$
                   3^{-u}\le(4/3)^2\gamma^{-2}\,3^u/4^l .
$$
For each cut the stopped words are prefix free. With probabilities
$3/4$ for an odd inversion and $1/4$ for a doubling, the weights
$3^u/4^l$ sum to at most one. By (9) the union over all cuts
therefore costs less than $(4/3)^2(9/20)=4/5$.

If any additional odd source in range reaches $y$ within $s$
shortcuts, $z$ belongs to this union. Indeed such a source needs
more than $R+b$ odd returns by (8). For a visit of duration $d\le s$
with $v$ odd departures the source is affine in $n$ with
coefficient $2^d3^R/(2^k3^v)$. Its constant term is at least
$-2^s$, since the forward constant in $y$ is nonnegative and
each inverse step at worst doubles the magnitude of a negative
term and subtracts one. A coefficient greater than $4/3$ exceeds
it by at least $1/(3\cdot2^k3^s)$. This is impossible in range
since $3\cdot2^k6^s<N$ by $6^{192}<2^{497}$. So the stopping
test must have succeeded.

Put $M=N/(2^{k+1}3^b)$. Each residue of $z\bmod3^s$ together
with the prescribed binary class fixes one class of $n$ modulo
$2^{k+1}3^{b+s}$. Its count in $[N,2N)$ differs from $M/3^s$
by less than one. We retain at least $M/5-3^s$ starts.

## Removing late targets without a time limit

Let $X=2^{k+1}N$. Every source in range and each target $y$ lie
in $I=[1,X]\cap\mathbb Z$, since $T(x)\le2x$. At most
$s\,\#T^s(I)$ distinct targets in $I$ can be reached from $I$
at any date $d\ge s$. Take the last visit to $I$ at a date
$i\le d-s$. From the site at $i+s$ the target occurs among the
first $s$ visits to $I$, counting that site if applicable.
If $i=d-s$ the site is the target itself. Otherwise there are
no visits from $i+1$ through $d-s$, so all the visits counted
up to arrival lie in the final $s$ dates.

On $I$ every length-$s$ word occurs equally often, since $2^s\mid X$.
For the multiplier $G=3^v/2^s$ with $v$ ones we have
$$
 \mathbb E\sqrt G=\theta^s,\qquad
 \theta=(1+\sqrt3)/(2\sqrt2).
$$
At most $X\theta^{2s/3}$ starts have $G>\theta^{2s/3}$ by
Markov's inequality. All other images are at most
$X\theta^{2s/3}+(3/2)^s$, since the forward constant is bounded
by $\tfrac12\sum_{i<s}(3/2)^i$. Now $\theta^4=(7+4\sqrt3)/16<7/8$
and $(7/8)^{16}<1/8$, giving $\theta^{2s/3}=\theta^{128k}<2^{-6k}$.
Also $(3/2)^s<X2^{-6k}$. Thus fewer than $3sX2^{-6k}$ targets
need be removed. Each costs at most one start because $y$ is
injective on the binary class.

Using $3^{32}<2^{51}$ and $3^{192}<2^{308}$, the relative loss is
$$
 \frac{3^s+3sX2^{-6k}}M
 \le 2^{52-203k}+12s\,3^{32}2^{-4k}<\frac1{10}.
$$
At $k=20$ the second term is below $2^{-13}$, and its ratio at
successive $k$ is $(k+1)/(16k)$. The first term is smaller than
$2^{-13}$ throughout. This leaves at least $M/10$ starts.
Neither permitted odd source has an even multiple through $4n/3$,
and both reach every prescribed site, proving (1).

## The two period costs

For the stated $u$ and $w=1^{t-9z-19}u$, we have $D=z+1$
and $k=2t$. All bits preceding $u$ depend only on $t,z$.
For $t=20\cdot2^q$ use blocks $A,B$ of length 20 with zeros
exactly at $\{2,5\}$ and $\{2,6\}$ respectively, indexed from zero.
Both choices below have $z=2^{q+1}$, so the padding length is
$2^{q+1}-19\ge0$. Repeating $A$ gives a single piece of period 20.

For the second choice read a binary de Bruijn cycle of order $q$
once, replacing its two symbols by $A,B$. Such a cycle is obtained
by taking an Euler circuit on the words of length $q-1$, with each
$q$-bit word an edge from its prefix to its suffix. Each vertex has
two incoming and two outgoing edges, and appending the desired bits
reaches any vertex. The successive appended bits therefore contain
each $q$-bit word exactly once cyclically.

If two equal factors of length at least 20 start at a displacement
$d$, each factor contains a compulsory zero at an index congruent
to 2 modulo 20 in the full word. The matching bit must be at
index 2, 5 or 6 modulo 20. Applying this in both directions puts
$d$ and $-d$ modulo 20 in $\{0,3,4\}$. Thus $20\mid d$. A repeat
of length $20(q+1)$ at distinct starts would now repeat $q$
consecutive aligned blocks, which the cycle forbids. This allows
overlapping copies. Each piece of length $l$ and period $p<l$
repeats a factor of length $l-p$, so $l-p\le20(q+1)-1$ even
allowing $p=l$. Summing over at most $r$ pieces proves (2).
Finally $P_r(u)\le t$ by using one piece of full period.
Dividing by $t$ gives both limits for fixed $r$.
