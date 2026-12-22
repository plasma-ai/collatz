---
name: theory/g2_divergence/div/L14032_confinement_and_short_swings/_proof
desc: |
  Irrational rotation gives a uniform rate for paths in a strip.
  Two final parity choices give the lower count at full bit length.
  For directed changes, count words by the decrease of their running
  minima and contract the interval of possible values in the remaining
  case.
tags: []
sources: []
created: 2026-12-17T05:37:49Z
updated: 2026-12-17T05:37:49Z
---

# theory/g2_divergence/div/L14032_confinement_and_short_swings/_proof

***

We prove the [[theory/g2_divergence/div/L14032_confinement_and_short_swings/_index|confinement and directed bounds]]
using binary words, irrational rotation and the
affine maps on parity classes. Write
$$
 T(2u)=u,\qquad T(2u+1)=3u+2,\qquad
 p=\log_3 2,\qquad B=\log_3 C .
$$
For a binary word let $J_i$ count the ones in its first $i$ positions
and put $S_i=J_i-ip$. The span is the maximum minus the minimum of
these sums, including $S_0=0$ and the final sum. Confinement bounds
the span up to a small correction. If there are few short rises,
we can still bound the span on most pieces unless the whole word
has substantial negative drift. That drift contracts the interval
of possible images. For falls we reverse the sign of the sums and
bound the interval of possible predecessors.

## Paths in a fixed strip

Let $B\ge1$. Start at $z=u+d\in[0,B]$ with $0\le u<1$ and $d$
integral. Write $f_k(u,d)$ for the number of words of length $k$
with $z+S_i\in[0,B]$ throughout. At date $i$ the allowed levels
$d+J_i$ form the integer interval
$$
 A_i=[L_i,U_i]\cap\mathbb Z,\qquad
 L_i=\lceil ip-u\rceil,\qquad U_i=\lfloor ip+B-u\rfloor .
$$
This interval is nonempty. Each end advances by zero or one. From
$d$ the reachable levels are exactly $A_i\cap[d,d+i]$. Indeed, at
each step add $\{0,1\}$ to the previous interval and intersect with
the new one. The old lower wall and the old upper wall plus one
are then redundant. The intersection stays nonempty since
$L_i\le d+i$ and $U_i\ge d$. In particular every word counted by
$f_k$ extends at least one step, by the same argument from its
final position.

Fix $B_*\ge B$ and an integer $h$ with
$h\min(p,1-p)\ge B_*$. Then $L_h\ge U_0$ and $U_h\le L_0+h$.
Every initial level reaches every level of $A_h$, each with
multiplicity between $1$ and $2^h$. For $k\ge h$, summing the
remaining continuation counts with these multiplicities gives
$$
 1\le \frac{M_k(u)}{m_k(u)}\le 2^h,\qquad
 m_k(u)=\min_{d\in A_0}f_k(u,d),\quad
 M_k(u)=\max_{d\in A_0}f_k(u,d).
 \tag{1}
$$

The phase at date $i$ is the fractional part $\{u-ip\}$ of the
position for every word. Break a word of length $N=lk+t$, $0\le t<k$,
into full blocks and a remainder. Each path at a block boundary
has between the minimum and maximum numbers of continuations at
its phase. Thus
$$
 \prod_{j=0}^{l-1}m_k(\{u-jkp\})
 \le f_N(u,d)\le
 2^t\prod_{j=0}^{l-1}M_k(\{u-jkp\}).
$$
At fixed $k$ both $\log_2 m_k$ and $\log_2 M_k$ lie in $[0,k]$.
They are step functions with possible breaks only at
$\{ip\}$ and $\{ip+B\}$ for $0\le i\le k$.

The rotation by $-kp$ has interval frequencies tending to interval
lengths uniformly in the initial phase and in both endpoints. Indeed
$p$ is irrational by unique factorization. At each nonzero integer
frequency $v$ the geometric sum gives an absolute average at most
$2/(l|1-\exp(-2\pi\mathrm{i}vkp)|)$. Approximation by trigonometric
polynomials gives convergence for continuous functions, and continuous
upper and lower bounds give it for each fixed interval. Bracketing
intervals by a finite grid gives uniformity in their endpoints.
Each isolated point occurs at most once. The number of breaks is
bounded in terms of $k$, so this applies uniformly for $1\le B\le B_*$.

Consequently for fixed $k$, as $N$ grows,
$$
 \frac1k\int_0^1\log_2 m_k(v)\,dv-o(1)
 \le \frac{\log_2 f_N(u,d)}N
 \le \frac1k\int_0^1\log_2 M_k(v)\,dv+o(1)
 \tag{2}
$$
uniformly in width and starting point on this range. By (1) the
integrals after division by $k$ differ by at most $h/k$ for $k\ge h$.
Taking $k$ arbitrarily large proves convergence to a common rate
$\gamma(B)$, independent of the starting point, with the same
uniformity. At each fixed $k$ both integrals are continuous in $B$.
Outside the finitely many breaks at a given width, all the walls
through date $k$ are locally constant in the width, so bounded
convergence applies. The uniform gap bound now gives continuity of
$\gamma$, including right continuity at $1$.

Let $F_k(B)$ count words of span at most $B$. Every such word fits
in the strip at initial position $-S_i$ for some minimum date $i$.
For each $i$ there are at most $1+\lfloor B\rfloor$ possibilities
for this position in $[0,B]$, since $J_i$ is integral. Hence one
fixed starting point gives a lower bound and a sum over $O_{B_*}(k+1)$
starting points gives an upper bound. It follows that
$$
 F_k(B)=2^{k\gamma(B)+o(k)}. \tag{3}
$$
The rate is nondecreasing. It is strictly below one at every finite
width, since a block of $l>B/p$ zeros is forbidden even when testing
only disjoint blocks of that fixed length.

## Small widths

Put $q=1-p$ and $b=B-1$. For $0\le b<p$, a position of phase $v$
has integer part zero, with the additional choice one exactly when
$v\le b$. The next phase is $\{v-p\}$. When $v<p$ the phase increases
by $q$, so the integer part can stay fixed or decrease by one.
When $v\ge p$ the integer part can stay fixed or increase by one.
Thus a transition with only one optional end allows either choice
at that end. Both ends are optional exactly when $0\le v\le b-q$,
and then three of the four pairs work. These edges are disjoint
since $b<p<2q$, using $2^3<3^2$.

Count all paths at one phase, summing over initial levels. Each
optional position contributes a factor two and each edge with two
optional ends contributes a correction factor $3/4$. The sum over
initial levels has the same rate as each summand by (2). Rotation
frequencies and continuity at $b=p$ give
$$
 \gamma(1+b)=b+\max(0,b-q)\log_2(3/4)\qquad(0\le b\le p).
$$
In particular $\gamma(1)=0$, and $\gamma(B)=B-1$ for
$3\le C\le9/2$, including $C=4$. Monotonicity gives positivity for
all $B>1$.

For $3<C<6$ this agrees with the positive gap count in
[[theory/g0_cycles/L2444_raw_strip_entropy/_index|L2444]], with the
endpoint $C=6$ obtained here by continuity. To compare units, put
$\theta=\log_2 3$. Trim exterior zeros from a word containing a one.
Let $a_j$ be the distance from the first one to the $(j+1)$st one.
In binary logarithms the departure heights relative to the first
are $j\theta-a_j$. Each one raises the height by $\theta-1$ and
each intervening zero lowers it. The trimmed span is therefore
$\theta-1$ plus the span of these departure heights. At bounded
span the trimmed ends have bounded length and the number of gaps is
$k/\theta+O_B(1)$ for a word of length $k$. Thus the gap width is
$1+\theta b$ and the rate per gap is divided by $\theta$ to compare
with the rate per bit. The direct count above treats closed strips.
For $B>1$, strict span bounds give the same rate by squeezing between
the counts at $B-\epsilon$ and $B$ and using continuity.

## Positive starts at a prescribed bit length

Use the chronological parities of the departures. A word of length
$k$ with $J$ ones gives the affine map
$$
 v'=T^k v=3^J2^{-k}v+A,\qquad
 2^kA\in\mathbb Z,\qquad 0\le A\le(3/2)^J-1 .
 \tag{4}
$$
Indeed an even step halves the intercept. On an odd step the new
intercept $A'=(3A+1)/2$ satisfies $A'+1=3(A+1)/2$. The denominator bound follows at
each step. The word specifies exactly one starting class modulo
$2^k$. Induct from the empty word. The two lifts of a class modulo
$2^k$ to classes modulo $2^{k+1}$ have images at date $k$ differing
by $3^J$ for representatives a distance $2^k$ apart. Their next
parities are opposite and constant on each lift.

Let $C>3$, $0<a\le1$, $w=1+\lfloor\log_2 x\rfloor$ and
$n=\lceil aw\rceil$. For $x_i=T^i x$ the exact log identity is
$$
 \log_3(x_i/x)=S_i+e_i,\qquad
 e_i=\sum_{\substack{j<i\\x_j\ \mathrm{odd}}}
       \log_3\left(1+\frac1{3x_j}\right).
$$
If the actual ratio of maximum to minimum through $n$ is at most
$C$, then $x_i\ge x/C$ throughout. The same bound follows if the
ideal span is at most $B$, since $S_0=0$ and $e_i\ge0$. Under
either condition,
$$
 0\le e_i\le e_n\le Cw/(3x\ln 3)=O_C(w2^{-w}).
$$
The spans of $S_i$ and $S_i+e_i$ differ by at most $e_n$.
Fix $0<\epsilon<B-1$. For all sufficiently large $w$, ideal span
at most $B-\epsilon$ suffices for actual confinement, which in turn
requires ideal span at most $B+\epsilon$.

Let $H_w$ count the confined starts in $[2^{w-1},2^w)$. For $a<1$
we eventually have $n<w$, so each word has exactly $2^{w-n-1}$
representatives there. This bounds $H_w$ below and above by that
factor times $F_n(B-\epsilon)$ and $F_n(B+\epsilon)$, respectively.

For $a=1$ each word gives at most one representative in the interval.
For the lower bound work in the narrower strip of width $B-\epsilon$
and take $h$ as in (1). Start at position $\{wp\}$. Choose any
admissible prefix of length $w-1-h$. The phase at date $w-1$ must be
$p$. From the end of the prefix, use the next $h$ steps to reach
position $p$, possible by the reachability proved above. Choose one
such continuation per prefix. Both final bits are allowed, giving
positions zero and one. The corresponding representatives in
$[0,2^w)$ differ by $2^{w-1}$ since the words agree through $w-1$
departures. Exactly one is in the required interval. Distinct prefixes
give distinct starts. Uniformity in the initial position thus gives
$$
 2^{(w-1-h)\gamma(B-\epsilon)+o(w)}
 \le H_w\le F_w(B+\epsilon).
$$
In both cases let $w$ tend to infinity and then $\epsilon$ decrease
to zero. By (3) and continuity,
$$
 H_w=2^{w(1-a+a\gamma(B))+o(w)}.
$$
For the upper count through $X$ sum over $w\le1+\lfloor\log_2 X\rfloor$.
For the lower count use the complete interval at $w=\lfloor\log_2 X\rfloor$.
The result is $X^{1-a+a\gamma(B)+o(1)}$ regardless of where $X$
falls in the last interval.

## Counting words with few short gains

Return to $B\ge1$. Use either $Y_i=S_i$ or $Y_i=-S_i$. A gain on
$[i,j)$ is $Y_j-Y_i$. Disjointness refers to these half-open
departure intervals, so consecutive intervals may touch. Fix
$\gamma(B)<r<1$ and $\lambda>0$. We claim there are an integer
$Q\ge1$ and constants $c_0,\delta>0$ with the following properties
for both signs and all sufficiently large $k$.

Consider words of length $k$ for which the largest disjoint family
of intervals of lengths $1$ through $Q$ with gain strictly above $B$
has size less than $c_0k$. All these words satisfy $Y_k\le\lambda k$.
Among them at most $2^{rk}$ satisfy $Y_k\ge-\delta k$.

Choose $\gamma(B)<r_0<r$. By continuity and (3), take $\epsilon>0$
and then an integer $b$ large enough that
$$
 F_b(B+\epsilon)\le2^{r_0b},\qquad r_0+1/b<r .
$$
Reflection preserves span, so the same count works for both signs.
Fix $\xi>0$ with $r_0+1/b+\xi<r$. Partition into full blocks of
length $Q$, a large multiple of $b$, and a remainder. Discard any
full block containing an interval of gain above $B$. Each such block
supplies a disjoint witness. Including the remainder, the total
discarded length $L$ satisfies $L\le Qc_0k+Q$.

In each retained block restart the running minimum at the left
endpoint. At any date the walk is at most $B$ above that minimum.
If the block has gain $G$ and the minimum decreases by $d$, then
$0\le G+d\le B$. Since each discarded step gains at most one,
$$
 Y_k\le Bk/Q+L,\qquad
 \sum d\le Bk/Q+\delta k+L\quad\text{if }Y_k\ge-\delta k .
 \tag{5}
$$
The sum is over retained blocks. In each such block take consecutive
pieces of length $b$. The values throughout a piece lie between
the running minimum at its right end and $B$ plus the running
minimum at its left end. A piece has span at most $B+\epsilon$
unless the minimum decreases there by more than $\epsilon$.
These decreases telescope within each block. By (5) the total
length requiring unrestricted bits is at most
$$
 L+\frac b\epsilon(Bk/Q+\delta k+L).
$$
Choose $Q$ large, then $\delta,c_0$ small, and finally $k$ large.
This makes the last bound at most $\xi k$ and $Bk/Q+L\le\lambda k$,
since $L/k\le Qc_0+Q/k$. We may take $\delta<1/10$.

All full pieces use the same grid. One bit per piece specifies
which pieces are unrestricted. Write the unrestricted pieces
literally and use the span count for each other piece. Allowing a
further $b$ bits for the final incomplete piece gives at most
$2^{k/b+\xi k+r_0 k+b}\le2^{rk}$ words for large $k$. This proves
both assertions. The lower drift condition in the count matters.
At $B=1$ any concatenation of $00$ and $10$ avoids adjacent ones.
Its gain for the positive sign on any length $l$ is at most
$\lceil l/2\rceil-lp<1$. This gives $2^{k/2}$ words at even lengths
although $\gamma(1)=0$.

## One interval of integers

We adapt the interval iteration of
[[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_index|L13911]],
which treats $C=3$. We give the full argument for any $C\ge3$.
Fix $\gamma(B)<s<1$ and choose
$$
 \gamma(B)<r<e<s<1,\qquad
 \lambda>0,\qquad r+\lambda\log_2 3<e ,
$$
and take $Q,c_0,\delta$ as just proved. A rise on $[i,j)$ means
$x_j>Cx_i$. A fall means $x_j<x_i/C$. We read the parities in
chronological order for either test, including when processing the
last part of a history first.

For $Y=S$, gain above $B$ gives multiplier greater than $C$ and
hence a rise by (4). For $Y=-S$ it gives multiplier $\mu<1/C$.
Among words of lengths $1$ through $Q$ there are only finitely
many such affine maps. Choose an integer $M\ge1$ at least as
large as every $A/(1/C-\mu)$ for these maps. Starting above $M$,
each gives a fall. For a total history of $n$ steps, set aside
the endpoints
$$
 \{T^j u\mid 1\le u\le M,\ 0\le j\le n\}.
$$
They number at most $M(n+1)$. Every positive history of length $n$
to any other endpoint stays above $M$ throughout. This removes the
small starts for all tested subintervals at once.

Let a current interval have $U$ consecutive positive integers,
$k=\lceil\log_2 U\rceil$, with $U$ large. Take $v'=T^kv$ and
$J=J_k$. Forward, $v$ is in the interval. Backward, $v'$ is in it.
Consider only paths failing to give $c_0k$ disjoint rises or falls,
respectively, of lengths at most $Q$. In the backward direction
take paths from the histories remaining after the exclusion above.
In either direction the word has fewer than $c_0k$ disjoint gains
above $B$ of these lengths.

**If $Y_k\ge-\delta k$**, there are at most $2^{rk}$ words. Forward,
each fixes $v$ modulo $2^k$ and so gives at most one current value.
Backward, (4) fixes $v'$ modulo $3^J$ since $2^k$ is invertible
there. The separate bound $pk-J=Y_k\le\lambda k$ allows at most
$$
 1+U/3^J\le 1+3^{pk-J}\le1+3^{\lambda k}
$$
current endpoints per word. Thus in either direction these words
account for $O(U^e)$ current values, using $2^k<2U$.

**If $Y_k<-\delta k$**, group the paths by $J$. In the direction
being tested the slope is $3^{Y_k}<3^{-\delta k}$ and is common
to the entire group. Thus the initial position of the interval
does not enter the diameter estimate. Forward, by (4) the new
values $v'$ have diameter at most
$$
 U3^{-\delta k}+(3/2)^k .
$$
Backward, the intercept in the inverse map lies between
$-2^{k-J}$ and zero since $2^k3^{-J}A\le2^{k-J}$. Thus the new
values $v$ have diameter at most
$$
 U3^{-\delta k}+2^{k-J},\qquad J>pk .
$$
Both bounds are $o(U^{1-\delta})$. Indeed the three terms are
$O(U^{1-\delta\log_2 3})$, $O(U^{\log_2(3/2)})$ and $O(U^{1-p})$,
respectively, and $\delta<1/10$. Each nonempty group therefore
fits inside $\lfloor U^{1-\delta}\rfloor$ consecutive positive
integers for large $U$, starting at its least realized value.
There are at most $k+1$ groups.

## Iteration and visits

Start with any interval $I$ of $X\ge2$ consecutive positive
integers. Put $K=\lceil\log_2 X\rceil$. Take a positive integer
$D$ with $(1-\delta)^D\le e$ and set
$$
 n=DK,\qquad c=c_0e/3 .
$$
At size $U>X^e$ apply the preceding split, continuing only on the
smaller intervals of size $\lfloor U^{1-\delta}\rfloor$. Stop at
size at most $X^e$. This takes at most $D$ rounds. For large $X$
each round uses $eK/2\le k\le K$ steps, so all rounds fit in $n$
steps. If the full path has fewer than $cK$ disjoint blocks of
the required sign and lengths, then each tested part has fewer
than $c_0k$. Blocks crossing a cut are immaterial to this implication.

Forward, process the steps from the start. After $j$ steps each
current value $v$ determines the requested image $T^{n-j}v$.
Backward, process the steps from the end. Each current value $v$
then determines the original endpoint $T^j v$. This works for
every failing history, even when one endpoint has many histories.
In particular we can stop following the $O(U^e)$ current values
in the first case of the split. Each final interval also contributes
at most $X^e$ outputs, even if some steps remain unused.

The total number of intervals is at most $(D+1)(K+1)^D$.
Including the endpoints set aside earlier, the number of outputs
in each direction is
$$
 O_{C,s}\big((K+1)^D X^e+n+1\big)=O_{C,s}(X^s).
$$
Bounded $X$ is covered by enlarging the constant since each requested
set has at most $X$ members. This proves the forward bound on
**different images** and the backward bound on **endpoints admitting
at least one failing history**.

On a segment of distinct states, at most $2n$ dates lack room for
one of the two windows. Among the rest, distinct dates give distinct
images $n$ steps later and distinct current endpoints. Thus outside
$O_{C,s}(X^s)$ visits to $I$, the preceding $n$ steps contain the
required falls and the following $n$ steps contain the required rises.
On the union of periodic sites the map is a permutation, so the
same argument works with periodic continuations, counting each site
once. For windows of $n$ steps with **both** endpoints in $I$ on
a distinct trajectory, apply the rise test at the left endpoint and
the fall test at the right. Outside the same order of exceptions
both conclusions hold inside the window. Disjointness here is
required separately for each sign.

## Numerical bounds from two successive depths

Set $f_0=1$ on allowed levels and define
$$
 R_k(u,d)=\frac{f_{k+1}(u,d)}{f_k(u,d)},\qquad
 a_k(u)=\min_{d\in A_0}R_k(u,d),\qquad
 b_k(u)=\max_{d\in A_0}R_k(u,d).
$$
Every path has one or two extensions, so $1\le R_k\le2$.
At phase $u'=\{u-p\}$ let $d'$ range over the integer parts of
the allowed successors of $u+d$. Splitting at the first step gives
$$
 R_{k+1}(u,d)=
 \frac{\sum_{d'} f_k(u',d')R_k(u',d')}{\sum_{d'}f_k(u',d')}.
$$
Hence $a_{k+1}(u)\ge a_k(u')$ and $b_{k+1}(u)\le b_k(u')$.
Translation preserves the phase integral. Thus the integrals of
$\log_2 a_k$ increase weakly and those of $\log_2 b_k$ decrease
weakly. Level zero is always allowed. Integrate
$\log_2 f_N(u,0)=\sum_{j<N}\log_2 R_j(u,0)$ and divide by $N$.
For $j\ge k$ the integrated summands are bounded by the two
integrals at $k$. The first $k$ terms contribute at most $k/N$
after division. By the uniform limit,
$$
 \int_0^1\log_2 a_k(u)\,du\le\gamma(B)
 \le\int_0^1\log_2 b_k(u)\,du . \tag{6}
$$

At $k=59$, the lower and upper bounds for $10^9\gamma(\log_3 C)$,
rounded outwards, are

| $C$ | Lower | Upper |
| ---: | ---: | ---: |
| $39/4$ | 666665436 | 666665437 |
| $10$ | 672398319 | 672398320 |
| $41$ | 832207186 | 832207218 |
| $42$ | 833580633 | 833580673 |

The [finite calculation](evidence/main.py) uses $z=3^u\in[1,3)$.
At date $i$ a level $j$ has multiplicative height $z3^j/2^i$ and
must lie in $[1,C]$. To $1,3$ add the numbers $2^i$ and $C2^i$
for $0\le i\le60$, each divided by a power of three to put it in
$[1,3)$. Sort the distinct rational cuts. Between adjacent cuts
$l,r$ all allowed levels are constant, and the cell has phase
length $\log_3(r/l)$. The cuts themselves have measure zero.

At $z=(l+r)/2$, for each initial height $z3^d\in[1,C]$ start with
one path. At every step send each count to both heights obtained by
multiplication by $1/2$ or $3/2$, dropping exits and adding counts
at equal heights. Divide the total at depth $60$ by the total at
depth $59$ **for the same initial height**. Take the minimum and
maximum of these ratios. Multiply their binary logarithms by the
cell length and sum for the two integrals in (6).

For clarity, the rounding uses $L_g(x)=\lfloor 2^{48}\log_g x\rfloor$
with $1\le x\le g$ and $g=2$ or $3$. At $x=g$ this is $2^{48}$.
Otherwise start with $x$, square and record one if the square is
at least $g$, zero otherwise. In the first case divide the square
by $g$. Repeat for $48$ bits. This doubles the remaining fractional
logarithm and removes its integer part at each step. Enclose the
initial value and every result between multiples of $2^{-220}$
by rounding down and up. A bit is certified only if the entire
interval lies below $g$ or its lower end is at least $g$.
For the lower sum use $2^{-48}L_g(x)$ for each logarithm and for
the upper sum use $2^{-48}(L_g(x)+1)$. All factors are nonnegative.
This gives the stated outward bounds by integer arithmetic.

## Consequences for one escape

Suppose a fixed positive orbit escapes and satisfies
$x_i\le A(1+i)^\beta$ with fixed $A,\beta>0$. Its states are
distinct, since any repetition forces periodicity from then on.
Thus $\beta\ge1$. Through the first $N$ dates the number of starts
confined by $C>3$ over the next $\lceil a(1+\lfloor\log_2 x_i\rfloor)\rceil$
steps is at most
$$
 N^{\beta(1-a+a\gamma(B))+o(1)} .
$$
Indeed these starts are among the positive integers through
$\lceil A(1+N)^\beta\rceil$ counted above. Their windows may
overlap or extend past date $N$. Whenever the exponent is strictly
below one, the maximum exceeds $C$ times the minimum at a set of
starting dates of density one. The order of the two extrema is free.

For $C\ge3$ with $\beta\gamma(B)<1$ take
$\gamma(B)<s<1/\beta$. Apply the directed bounds with
$X=\lceil A(1+2N)^\beta\rceil$, $I=[1,X]\cap\mathbb Z$ and the
corresponding $K,n=DK$. For large $N$ all dates $i<N$ satisfy
$i+2n\le2N$. Thus the windows $[i,i+n)$ have both endpoints in
$I$. Outside $O_{C,s,A,\beta}(N^{\beta s})=o(N)$ dates, each such
window contains at least $cK$ disjoint rises and at least $cK$
disjoint falls of lengths at most $Q$. If disjointness across signs
is required, apply the same conclusion to both halves of $[i,i+2n)$
and use one sign in each half, in either prescribed order. The
exception bound changes by at most a constant factor.

The table gives
$$
 \gamma(\log_3(39/4))<2/3<\gamma(\log_3 10),\qquad
 \gamma(\log_3 41)<5/6<\gamma(\log_3 42).
$$
In particular the pairs $(\beta,C)=(3/2,39/4)$ and $(6/5,41)$
give both the unordered conclusion at $a=1$ and the repeated
directed changes on the longer logarithmic windows. The upper
estimate on the number of confined starts gives no such saving at
the two larger displayed ratios. A fall compares its landing only
with its own departure. Neither conclusion forces descent below
the original integer.
