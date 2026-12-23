---
name: theory/g2_divergence/L14418_single_shift_meetings/_proof
desc: |
  Remove a shift from the final odd departures of the incoming
  path. Bound the corrected size of the projected start, and
  insert a bounded number of halvings for the converse. In a
  finite sample, count first crossings separately for each
  projected start and assign it one odd count difference.
tags: []
sources: []
created: 2026-12-23T03:04:49Z
updated: 2026-12-23T03:06:34Z
---

***

For [[theory/g2_divergence/L14418_single_shift_meetings/_index|L14418]]
we use the shortcut $T$ and the odd count $J_h$ of the statement.
Multiplying the step ratios gives
$$
 P_h(x)=\frac{F_h(x)}x
 =\frac{2^h T^h x}{3^{J_h(x)}x}
 =\prod_{\substack{0\le i<h\\ T^i x\ {\rm odd}}}
       \left(1+\frac1{3T^i x}\right).
$$
Thus $F_h(x)$ is nondecreasing in $h$ and at least $x$.
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|the product estimate of L13889]],
$P_h(x)<29/20$ when the odd departures are distinct and
greater than one. This applies at every date on an escape.

## Removing the shift

For the moment allow any integers $t,n,d\ge1$. Write
$$
 X=d+6^n t,\qquad u=T^n d,\qquad K=n+J_n(d),
 \qquad Z=T^n X=u+3^K t.
$$
Indeed, adding $2^h r$ to an integer preserves its first $h$
parities and adds $3^{J_h}r$ at the endpoint. Each step divides
the difference by two and an odd step also multiplies it by
three. This holds for signed inputs by the same two formulas.

Suppose $u>2$ and $T^m y=Z$ with $m,y$ positive integers.
Write $j=J_m(y)$. The identity
$u/3^K=F_n(d)/6^n$ gives two projections.

If $j\le K$, put $v=y-2^m3^{K-j}t$. Then $T^m v=u$ and
$J_m(v)=j$. In particular $v\ge3$, since nonpositive integers
stay nonpositive and the pair $\{1,2\}$ is closed. We have
$$
 F_m(v)=\frac{2^m u}{3^j}
       =F_n(d)\frac{y-v}{6^n t}.                               \tag{1}
$$

If $j>K$, cut the incoming path immediately before the first
of its last $K$ odd departures. Let $L$ be the suffix length
and $V=T^{m-L}y$ the odd site at the cut. Put $v=V-2^L t$.
Again $T^L v=u$ and $v\ge3$. This time $v$ is odd,
$J_L(v)=K$ and $m\ge L\ge K\ge n$. Hence
$$
 F_L(v)=\frac{2^L u}{3^K}=F_n(d)\frac{2^L}{6^n}.               \tag{2}
$$

## The single shift

Let $t=1$ and take a simple witness. The condition $T^{2n}d>2$
excludes the pair through date $n$. Thus $P_n(d)<29/20$.
In fact the following argument needs only $u>2$, $P_n(d)\le2$,
the size conditions, the meeting and the odd count bound.

In the first case, (1) and $3dy<4(d+6^n)$ give
$$
 3\le F_m(v)<\frac83(1+3^{-n})<3
$$
since $d<2^n$ and $n\ge3$. This proves $j>K$. In the second
case the prefix to $V$ has $j-K\le q$ odd departures. Each
multiplies the state plus one by $3/2$ and each even step
decreases it, so
$$
 2^L<V+1\le (3/2)^q(y+1).
$$
By (2),
$$
 v\le F_L(v)
 <(3/2)^q\frac{2d(y+1)}{6^n}
 <(3/2)^q\left(\frac83+\frac{14}{3\cdot3^n}\right)
 <3(3/2)^q .                                                    \tag{3}
$$

For $q\le10$ the last bound is at most $3^{11}/2^{10}<173$.
The [[theory/g2_divergence/L14418_single_shift_meetings/evidence/_index|integer check through 172]]
gives $T^{128}v\in\{1,2\}$ throughout this range. This rules
out a simple witness at $n\ge128$ since $L\ge n$ and $u>2$.

For fixed $q$, (3) leaves only finitely many choices of $v$.
Simple witnesses at unbounded dates therefore give the same
$v$ along a subsequence with $L\to\infty$. Its
$F_h(v)$ are therefore bounded for all $h$. A repeated site
would put the path on a positive cycle. Each lap has an odd
departure, so each lap multiplies the product by the same
factor strictly greater than one. This contradicts boundedness.
A path of distinct positive integers tends to infinity.

## Extra cycles

At $q=0$ the strict inequality $j>K$ excludes simplicity.
A repeated departure gives a cycle, necessarily outside the pair
by $T^{2n}d>2$.

Conversely fix $d$ on such a cycle. If a lap has length $p$
and $r$ odd departures, then $3^r/2^p=1/P_p(d)<1$. Thus
$3^{J_n(d)}/2^n\to0$ by writing $n$ as full laps and a bounded
remainder. Use $m=1$ and $y=2Z$. The step is even and
$$
 \frac{dy}{6^n}
 =2d\left(\frac{T^n d}{6^n}+\frac{3^{J_n(d)}}{2^n}\right)\to0 .
$$
Both size conditions hold eventually, and survival holds always.

## Producing meetings on escape

We use the following observation twice. For integers $q\ge1$
and $V>0$ with $3^{q+1}\mid V+1$, set
$$
                     y=(2/3)^q(V+1)-1 .                       \tag{4}
$$
This is a positive odd integer prime to three. For $0\le h\le q$
the state plus one equals $2^{q-h}3^h(V+1)/3^q$. It is even
for $h<q$, proving by induction that the first $q$ departures
are odd and $T^q y=V$.

Take an escaping $b$ with $3\nmid b+1$, doubling an escaping
start once if it is $2\bmod3$. Fix $q$ so $2b(2/3)^q<1$.
Choose a date $a$ with $J_a(b)=n$. Such dates exist since no
positive path can halve forever. With $z=T^a b$,
$$
 2^a z=3^n F_a(b)<2b3^n,\qquad
 n\le a\le n\log_2 3+\log_2(2b).
$$
Choose $0\le c<2\cdot3^q$ so that, with $L=a+n-c$,
$$
                      b+2^L+1\equiv0\pmod{3^{q+1}}.
$$
For large $n$ the possible $L$ are positive and run through
a full period of two modulo $3^{q+1}$. Indeed two has order
two modulo three and $4^{3^h}-1$ has valuation $h+1$ at three
by induction, since cubing $1+3u$ raises the valuation of its
difference from one by exactly one when $u\ne0$. Thus the
order at $3^{q+1}$ is $2\cdot3^q$, the full unit group size.

Put $d=2^c z$. Since $c$ is bounded independently of $n$,
$$
            d<2^{c+1}b(3/2)^n<2^n
$$
eventually. For $n\ge c$ the first $c$ steps from $d$ halve
to $z$, so
$$
 T^L b=T^n d,\qquad J_L(b)=n+J_n(d)=K.
$$
With $V=b+2^L$, the next $L$ steps after (4) reach $Z$ by
lifting. The duration $m=q+L$ is at most $4n$ eventually and
the odd count is exactly $K+q$. Since $(2/3)^q(b+1)<1$,
$$
 dy<d(2/3)^q2^L
    =(2/3)^q F_a(b)6^n<6^n.
$$
The path from $d$ escapes, hence it is simple and survives
through $2n$. Its minimum through $n$ tends to infinity since
the initial halvings end at $T^a b$, $a\ge n$, and the entire
tail of $b$ stays above any fixed bound eventually.

Every positive orbit either reaches the pair, repeats outside
it or escapes. A nonsimple witness forces the second possibility,
and unbounded dates with simple witnesses at fixed $q$ force
the third. Conversely either failure of convergence supplies
witnesses at every sufficiently large date for one fixed $q$.
This proves the convergence criterion, also for the ordinary
map since its odd step followed by a halving is one shortcut.

## Corollary on moving starts

Let $b$ be an escaping odd integer prime to three. Write
$H_i$ for the date of $S^i b$ on this path, with $H_0=0$ and
$J_{H_i}(b)=i$. Take $d=S^i b$ and $n\ge1$, with the sample
$3^{3n}<t\le2\cdot3^{3n}$ in the statement.

### Counting at one projected start

Put $M=3^{J_n(d)}/2^n$. For any successful $t$, let $y,m$
witness its success and write
$$
 Z=B y+C,\qquad B=3^{j}/2^m,\qquad j=J_m(y).
$$
The additive part starts at zero and is at most the all-odd
value $(3/2)^m-1$, by induction on the word. Since
$Z>3^{4n}$ and $m\le4n$, we have $C/Z<16^{-n}\le1/16$.
Also $Z\ge MX$. Applying $3dy<4X$ gives
$$
 \frac{M}{B}=\frac{My}{Z-C}<\frac{16y}{15X}<\frac{64}{45d}.   \tag{5}
$$
If $j\le K$, the first projection gives
$M/B=F_m(v)/F_n(d)\ge3/(dP_n(d))$, contradicting (5) since
$P_n(d)<29/20$. Thus (2) applies.

Fix a possible projected $v$. It reaches $u$ at a unique
duration $L$, since $u$ lies on an escape and cannot repeat.
The prefix from $y$ to $V=v+2^Lt$ has multiplier
$W=B2^L/3^K$. Put $R=45v/(64P_n(d))$. By (2) and (5),
$$
 \frac MB=\frac{F_L(v)}{W F_n(d)},\qquad
 W>R>1 .
$$
Read this prefix backward from $V$. Accumulate the product
of the forward multipliers, starting at one. Stop when it
first exceeds $R$. This must happen by the end of the prefix
and the last inverse step at the crossing must undo an odd
departure. Thus the stopped word is a sequence of gaps
$g\ge1$, each undoing $g-1$ halvings and then an odd step.

With $r$ such gaps and total length $l$, the stopped product
is $W'=3^r/2^l>R$. Each gap takes a site $w$ to
$(2^g w-1)/3$, so integrality at the stop requires
$$
                  2^{L+l}t+c'\equiv0\pmod{3^r}
$$
for a constant $c'$ fixed by $v,L$ and the word. This one
class costs exactly $3^{-r}$ of the sample since
$r\le m-L\le4n-K\le3n$. It suffices to count the whole class
even if further conditions reject some of its members.

The first crossing words are prefix-free. The weights $3/4^g$
sum to one over positive gaps, so the sum of their products
$3^r/4^l$ over these words is at most one. For instance extend
each stopped word to $3n$ gaps and use disjointness of the
extensions. As $3^{-r}=(W')^{-2}3^r/4^l$, a union bound gives
a total fraction for this $v$ at most
$$
                 R^{-2}=\left(\frac{64P_n(d)}{45v}\right)^2
                     <\frac5{v^2}.                            \tag{6}
$$

### Each projected start has one diagonal

At a projection we have $T^L v=T^{H_i+n}b$ and
$$
 J_L(v)-J_{H_i+n}(b)=K-i-J_n(d)=n-i.
$$
Extend any two such meetings from the same $v$ to the later
endpoint on $b$. The durations from $v$ must now agree, since
two different durations would repeat that endpoint. The
odd count differences are unchanged by extension and hence
agree. Thus all occurrences of $v$ have the same $s=n-i$.

For each $s$, sum (6) over all $v$ occurring anywhere on that
diagonal. This bounds every fraction there, hence their
supremum. The sets of $v$ for different $s$ are disjoint.
Each $v$ is odd and escapes because it joins $b$. In
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|L13889, after the second cut]],
the finite descent check and induction give arrival at one
for every odd start below $2^{24}$. Thus $v>2^{24}$, proving
the claimed sum.

### A positive fraction on every fixed diagonal

Fix an integer $s$. For $s\ge0$, choose an odd $v$ prime to
three reaching $b$ in $s$ odd returns of total duration $a$.
At each inverse return from an odd unit $w$, two choices of
$1\le g\le4$ give $2^g w\equiv1\pmod3$. They differ by two,
so at most one gives $2^g w\equiv1\pmod9$. The other gives a
positive odd unit $(2^g w-1)/3$. For $s<0$, use $v=S^{-s}b$
and the signed duration $a=-H_{-s}$.

Put $n=i+s$ and $L=H_i+n+a$. For all sufficiently large $i$,
$$
 T^L v=T^n d,\qquad J_L(v)=i+J_n(d)+s=K,\qquad
 \frac{d2^L}{6^n}=F_{H_i}(b)2^a3^{-s}.
$$
Indeed the part of the path from $v$ to $d$ has duration
$H_i+a$ and $i+s$ odd departures in either case.
Choose a fixed positive $q$ with
$$
 (2/3)^q\max\{v+1,(29/20)b\,2^a3^{-s}\}<1 .
$$
When $V=v+2^Lt\equiv-1\pmod{3^{q+1}}$, (4) gives $y$
reaching $V$ in $q$ steps. Then the lift reaches $Z$ in $L$
more steps. The choice of $q$ gives
$$
 dy<d(2/3)^q2^Lt<6^nt .
$$
Also $H_i\le i\log_2 3+\log_2(2b)$ by the product bound, so
$L+q\le4n$ eventually. The congruence is one class modulo
$3^{q+1}$. For $3n\ge q+1$ it has fraction $3^{-q-1}$
in the sample. This proves the positive lower limit.

Restricting to even $i$ decreases the suprema weakly and
preserves the eventual lower bounds. On a word in blocks
$110,101$, consecutive block starts are odd and two odd
departures apart. Each block multiplies the state by at
least $9/8$, so an infinite such path escapes. After the
first odd step the sites are prime to three, as required.
