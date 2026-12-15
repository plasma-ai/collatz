---
name: theory/g0_cycles/L13889_distinct_odd_product/_proof
desc: |
  Use minimum inverse durations to count distinct odd inputs.
  Separate the two path products, then construct inverse words
  in prescribed progressions at a cycle.
tags: []
sources: []
created: 2026-12-15T10:15:41Z
updated: 2026-12-15T10:15:41Z
---

# theory/g0_cycles/L13889_distinct_odd_product/_proof

[[theory/g0_cycles/L13889_distinct_odd_product/_index|..]]

***

Use the definitions of the [[theory/g0_cycles/L13889_distinct_odd_product/_index|statement]].

## Product over distinct odd departures

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
On a finite path $x_i=T^i(x_0)$ of positive integers, suppose the
odd inputs among $x_0,\ldots,x_{t-1}$ are distinct and greater than
one. Write $a_t$ for their number. Then
$$
 P_t(x_0)=\prod_{\substack{0\le i<t\\x_i\ {\rm odd}}}
       \left(1+\frac1{3x_i}\right)
       =\frac{2^t x_t}{3^{a_t}x_0}<\frac{29}{20}.
$$
The endpoint $x_t$ is unrestricted. The identity follows by
multiplying the step ratios. The inequality uses three finite
calculations in the
[[theory/g0_cycles/L13889_distinct_odd_product/evidence/_index|evidence]]. All logarithms without a base are natural.

Put $A=2^{24}$ and $B=2^{39}$. Split the list of odd inputs just
before the first one below $B$, then just before the first one
below $A$. A missing cut leaves the rest of the list in the
current part. Each estimate allows the path to end early.

### Odd inputs before the first cut

Only the first odd input can be divisible by three. An odd step
produces a unit modulo three and halving preserves units. In this
part remove such an input if present at log cost at most $1/(3B)$.
Let $W(X)$ count the remaining inputs in this part at most $X$.
Since $B$ is even, $W(B)=0$. Using $\log(1+z)\le z$ and integrating
each input's contribution gives the upper bound
$$
 \int_B^\infty \frac{W(X)}{3X^2}\,dX
$$
for their log product.

**Inverse durations.** For a unit residue $u$ modulo $3^{j+1}$,
let $D_j(u)$ be the minimum total duration of $j$ inverse odd
returns through units. A return of duration $g\ge1$ takes $u$
to $(2^g u-1)/3$ when this is an integral unit. This loses one
ternary digit. Among $g=1,\ldots,4$ the two choices with
$2^g u\equiv1\pmod3$ differ by two, so at most one gives
$2^g u\equiv1\pmod9$. Thus $j\le D_j\le4j$. With $D_0=0$,
$$
 D_j(u)=1+\min\left\{D_j(2u),D_{j-1}((2u-1)/3)\right\},
$$
omitting an invalid second term. The first term reverses a
halving. The second reverses an odd step. These equations and
bounds certify an entire table. Following a minimizing choice
decreases the entry by one until depth zero, realizing its cost.
Following any legal sequence gives an upper bound on the entry.

Let $F_j(h)$ count unit residues with $D_j\le h$. Use exact counts
$\widehat F_j=F_j$ through $j=15$, checking the equations and
bounds on every unit residue at each depth. For $16\le j\le326$
use
$$
 \widehat F_j(h)=\min\left(2\cdot3^j,
                \sum_{s=0}^{h-1}\widehat F_{j-1}(s)\right).
$$
Indeed for each first gap $g\le h$ a parent residue $v$ modulo
$3^j$ determines just one possible $u=(3v+1)2^{-g}$ modulo
$3^{j+1}$. Hence $\widehat F_j\ge F_j$. Set
$C_{j,h}=\widehat F_j(h)-\widehat F_j(h-1)$ with the count at
$-1$ zero. These differences give an upper bound when summed
against any nonnegative decreasing weight of finite support.
Summation by parts pairs the cumulative counts with successive
drops of the weight.

**Finite integral.** In increasing order take the grid points
$i2^a$ for $32\le i<64$, $34\le a\le506$, followed by $2^{512}$.
Set $w(B)=0$. At each later $X$ start with
$w(X)=\lfloor(X-B)/3\rfloor+1$. This counts at most two odd units in
each six consecutive integers. A remainder of length one or two
contains at most one, and a longer remainder at most two.

For any earlier grid point $Y$ with $X/Y\le8$, let $d$ be the
largest integer with $3^d\le2^{\lfloor\log_2 X\rfloor}$ and take any
$d-6\le j\le d$. These depths lie in $[18,323]$. Discard the last
$j$ listed inputs, or all if fewer. The $j$th subsequent odd sites
of the retained inputs are distinct members of the list. Those
at most $Y$ cost at most $w(Y)$ by induction. For any other such
image $u$ of an input at most $X$, its actual duration is at least
$D_j(u)$ and all $j$ odd departures are above $B$. Thus
$$
 Y<u\le \frac{c3^j X}{2^{D_j(u)}},\qquad
 c=\frac{16385}{16384}>\left(1+\frac1{3B}\right)^{326}.
$$
Odd integers in one residue class modulo $3^{j+1}$ have spacing
$6\cdot3^j$. Counting them in this half-open interval permits
replacing $w(X)$ by its minimum with
$$
 j+w(Y)+\sum_{h\ge0} C_{j,h}
 \max\left(0,\left\lceil\frac{cX/2^h-Y/3^j}{6}\right\rceil\right).
$$
The weight decreases and is zero for $h\ge516$, since
$c(X/Y)3^j<2^{516}$. Terms are nonnegative, so a candidate can
be abandoned once it cannot improve the bound.

The finite check is to obtain, over consecutive grid points $Y<X$,
$$
 \sum_{Y<X\ {\rm consecutive}}
 \left\lceil\frac{10^{10}w(X)(X-Y)}{3XY}\right\rceil
 \le 1445992578.
$$
One may minimize over all the indicated pairs and depths. It
suffices to try the earlier points at index differences
$14,20,26,32,38,45,52,59,67,76,86,96$, clipping the index
at zero. Moving back 32 indices halves the argument on this grid,
so these choices have $X/Y\le8$. Since $W$ is
nondecreasing, the sum divided by $10^{10}$ bounds the integral
through $2^{512}$.

**Infinite integral.** Put $\rho=42/43$. For $2^{k-1}<X\le2^k$,
$k\ge513$, discard the last $k$ listed inputs, or all if fewer.
The $k$-step images of the rest occur no later than the last listed
odd input and are distinct. A repeated even image would repeat
the next odd input. For $s<39k/64$ odd departures in those $k$
steps, the image of a start at most $X$ is at most
$(3+1/B)^s X/2^k\le(3+1/B)^s<(2\rho)^k$. Count these starts by their positive
integer images. For $s\ge39k/64$ count words instead. Each parity
word fixes the start modulo $2^k$, since equal parities at each
step multiply the difference by $1/2$ or $3/2$. Thus at most one
start at most $X$ gives each word. Weighting all words by
$(3/2)^s$ bounds their number in this case by
$(5/2)^k(3/2)^{-39k/64}<(2\rho)^k$. The comparisons are
$$
 (3+1/B)^{39}<(2\rho)^{64},\qquad
 (5/4)^{64}<\rho^{64}(3/2)^{39}.
$$
Consequently $W(X)\le k+2(2\rho)^k$. The integral above the grid,
including the contribution of inputs below the grid's upper end,
is at most
$$
 \sum_{k\ge513}\frac{k+2(2\rho)^k}{3\cdot2^k}
 =\frac{514}{3\cdot2^{512}}+28\rho^{512}<29\rho^{512}.
$$

### Between the cuts

The second finite check gives, for every integer $A\le x<B$,
some $1\le h\le1030$ with $T^h x\le\lambda x$, where
$\lambda=19/20$. To check whole classes use rows
$$
 T^k(2^k q+r)=pq+v,\qquad 0\le r<2^k,\quad q\ge0,
$$
starting at $(p,v,r)=(1,0,0)$ and extending $T(0)=0$. For each
bit $b=0,1$, substitute $2q+b$ for $q$. The child has residue
$r'=r+2^k b$, intercept $v'=T(v+pb)$ and slope $p'=p$ or $3p$
according as $v+pb$ is even or odd. Discharge a child if
$20p'\le19\cdot2^{k+1}$ and $20v'\le19r'$. Otherwise continue
through depth 30. For each surviving residue test $0\le q<512$,
omitting $q=0$ only when $r<A$. Check the drop at dates
$30,40,\ldots,1030$ using the same row identity for all $2^{10}$
residues at depth ten. Every tested start must pass.

Here $p\le3^k$ and $v<3^k$ by induction. At depth 30 the initial
image is below $512\cdot3^{30}<2^{57}$ and the row comparisons
fit in 64 bits. Before each ten-step advance require the image
to be below $2^{118}$. The next image is then below
$2^{108}3^{10}<2^{124}$ and fits in unsigned 128 bits.

Starting at the first cut if its value is at least $A$, take the
first actual drop by $\lambda$ from each successive block start.
Stop when a block ends below $A$. There are at most 203 blocks
since $\lambda^{203}B<A$. Each block starts in $[A,B)$ even if
it visits larger values. With $j$ odd departures in a block,
$3^j\le\lambda 2^{1030}<3^{650}$ by the product identity.
Truncate the last block at the first entry below $A$. Any entry
before a block's first drop forces that drop below $A$ as well.
Halvings from this entry to the next odd site cost nothing.
The last block costs at most $649/(3A)$ in log product. For
$r\ge1$ the block $r$ places before it has initial value at least
$A\lambda^{-r}$. Every departure there exceeds $\lambda$ times
that initial value. The total log cost is therefore at most
$$
 \frac{649}{3A}\left(1+\sum_{r\ge1}\lambda^{r-1}\right)
 =\frac{649\cdot21}{3A}.
$$

### After the second cut

Put $S=2^{32}$ and $U(1)=S$. For each odd $1<x<A$ in increasing
order, follow odd returns to the first odd $v<x$. If this takes
$h$ steps and $j$ odd departures, put
$$
 U(x)=\left\lceil\frac{U(v)v2^h}{3^j x}\right\rceil.
$$
The third finite check is that each search ends within 4096 steps
and $500U(x)<627S$ throughout. Induction proves arrival at one
and bounds the product to that arrival by $U(x)/S$, allowing all
excursions. Any permitted prefix costs at most this much since
there is no departure from one.

Finally the log cost before the second cut satisfies
$$
 \frac1{3B}+\frac{1445992578}{10^{10}}+29(42/43)^{512}
       +\frac{649\cdot21}{3A}<u=\frac{1451}{10000}.
$$
Bounding the exponential series from degree five by a geometric
series gives the rational comparison
$$
 P_t(x_0)<\frac{627}{500}
 \left(\sum_{i=0}^4\frac{u^i}{i!}
       +\frac{u^5}{120(1-u/6)}\right)<\frac{29}{20}.
$$

## Exclusion off cycles

Use $C=29/20$ and write $a_t(x)$ for the odd count of $x$.
If $T^t x$ is off cycles, the path to it cannot repeat a site or
visit $1$. Thus $1\le P_t(x)<C$. Multiplying the step factors gives
$$
            2^t T^t x=3^{a_t(x)}xP_t(x).
$$
Suppose both images are off cycles. If $a_t(x)\le a_t(y)$, then
$T^t y/T^t x>(y/x)/C$. Otherwise $T^t x/T^t y>3(x/y)/C$.
For $3/2\le y/x\le2$ either lower bound is at least $30/29$.

At a meeting off cycles we would have
$$
        \frac yx=3^{a_t(x)-a_t(y)}\frac{P_t(x)}{P_t(y)}.
$$
The quotient of products lies strictly between $1/C$ and $C$.
This excludes every closed interval $3^j[C,3/C]$ with
$j\in\mathbb Z$, including the endpoints.

## Parents at a first meeting

Every cycle contains an odd input since halving decreases a
positive even integer. Every site on the cycle is prime to three
since an odd step gives a unit modulo three and halving preserves
units. At a first meeting in $[C,3/C]$ the starts are distinct,
so $t\ge1$ and the paths come from different parents of $w$.
These must be $2w$ and $q=(2w-1)/3$, requiring $w\equiv2\pmod3$.

If $w\equiv5\pmod9$, then $3\mid q$. Every reverse step from a
multiple of three must double it. With $n=t-1$, the start on this
branch is $2^n q$. Let $R$ be the other start divided by $2^n q$.
With no odd input in the first $n$ steps of the other path,
$R=2w/q>3$. With exactly one odd input, at position $D<n$,
$$
        R=\frac{2w-2^{D-n}}{2w-1}\in(1,10/9)
$$
since $w\ge5$. With at least two odd inputs the product identity
gives $R\le2w/(9q)\le10/27$. In every case both $R$ and $1/R$
miss $[C,3/C]$. This leaves only $w\equiv2,8\pmod9$, precisely
the cases in which both parents are units modulo three.

## Constructing meetings

Let $v$ be a positive unit modulo three. For each fixed integer
$j\ge1$ and all sufficiently large $N$ there is a positive $Y$ with
$$
       T^N Y=v,\qquad a_N(Y)=j,\qquad Y=2^Nv/3^j+O(1).
$$
Indeed, for proposed odd positions $0\le D_1<\cdots<D_j<N$ set
$$
       B=\sum_{i=1}^j3^{j-i}2^{D_i},\qquad Y=(2^Nv-B)/3^j.
$$
Whenever $Y$ is a positive integer it realizes the proposed word.
Reduction modulo two forces its first parity. Applying that step
leaves the same equation for the remaining word, so induction
gives the assertion.

Take $D_i=i-1$ for $i<j$. To make $Y$ integral, choose $D_j\ge j-1$
with
$$
       2^{D_j}\equiv 2^Nv-\sum_{i<j}3^{j-i}2^{D_i}\pmod{3^j}.
$$
The right side is a unit. Two has order $2\cdot3^{j-1}$ modulo
$3^j$, since $\nu_3(4^{3^s}-1)=s+1$ by successive cubing and
two has order two modulo three. Thus $D_j$ can be bounded
independently of $N$. For large $N$ the positions fit and $Y>0$.

Now let $w$ be cyclic of period $p$. Let $u$ be the parent of $w$
on the cycle and $v$ any parent prime to three. One can always take
$v=u$. For $w\equiv2,8\pmod9$ choose $v\ne u$ to obtain a first
meeting. For fixed integers $k\ge0$ and $j\ge1$, put
$$
         x=2^{t-1-kp}u
$$
and take $y=Y$ from the construction at $N=t-1$. After its initial
halvings the first path goes around the cycle $k$ times. At time
$t-1$ the paths are at $u,v$, respectively, so they meet at $w$
at time $t$. Distinct parents preclude any earlier meeting.
As $t$ increases,
$$
         \frac yx\longrightarrow 2^{kp}\frac vu\,3^{-j}.
$$
These limits are dense in the positive reals. Indeed
$p\log_3 2$ is irrational, so its nonnegative multiples are dense
modulo one even after deleting any initial segment. Taking $k$
large allows a positive integer $j$ to shift the logarithm into
any prescribed open interval. Choose the limit strictly between
$3/2$ and $2$ and then take $t$ sufficiently large. This proves
both converses.

## Prescribed starting progressions

Let $w$ be cyclic. Fix two arithmetic progressions of positive
integers with positive common differences, and any nonempty open
interval $I\subset(0,\infty)$. At every sufficiently large time
$t$ there is a meeting at $w$ with $x$ in the first progression,
$y$ in the second and $y/x\in I$. If $w\equiv2,8\pmod9$, the meeting
can be required to be the first. The two odd counts can be chosen
once for all these times. This construction uses no product bound.

It suffices to strengthen the construction of $Y$ for a unit $v$ to require
$Y\equiv c\pmod{2^d3^e m}$, where $d,e\ge0$ and $\gcd(m,6)=1$.
Take $c$ positive. We will obtain the same asymptotic formula for
every sufficiently large fixed $j$ and all sufficiently large $N$
depending on $j$. The growing start then lies in the progression.

Prescribe the first $d$ parities of $c$, using their $b$ odd
positions as $D_1,\ldots,D_b$. All later positions will be at
least $d$. This enforces the binary congruence because two starts
with these parities have difference divisible by $2^d$. Indeed
their difference after $d$ steps is $3^b$ times their original
difference divided by $2^d$.

Let $h$ be the order of two modulo $m$, taking $h=1$ for $m=1$.
Put $r=1+\nu_3(h)$ and choose $j\ge b+r+m-1$. The remaining
congruence, including integrality of $Y$, is
$$
  2^{D_j}\equiv 2^Nv-3^jc-\sum_{i<j}3^{j-i}2^{D_i}
                     \pmod{3^{j+e}m}.
$$
For $j-r<i<j$ prescribe $D_i$ to be zero modulo both $h$ and
$2\cdot3^{r-1}$. The right side modulo $3^r$ is now fixed and
prime to three, since terms with $i\le j-r$ vanish there. Thus
$D_j$ is determined modulo $2\cdot3^{r-1}$. Choose a compatible
residue for $D_j$ modulo $h$.

To satisfy the congruence modulo $m$, let each $D_i$ with
$b<i\le j-r$ be zero or one modulo $h$. The change in its summand
is the unit $3^{j-i}$ modulo $m$. Adding $\{0,a\}$ for a unit $a$
enlarges every nonempty proper subset of $\mathbb Z/m\mathbb Z$
by at least one element, since translation by $a$ has a single
orbit. The $j-r-b\ge m-1$ free positions therefore suffice to
reach every residue.

For $m=1$ there is no condition. Realize the chosen positions
before $D_j$ in increasing order, taking the least allowed position
at each step.

Finally solve the congruence modulo $3^{j+e}$ for $D_j$. The
resulting class modulo $2\cdot3^{j+e-1}$ agrees with the chosen
class modulo $h$ on their common divisor, which divides
$2\cdot3^{r-1}$. Take the least simultaneous representative at
least $d$ and beyond all earlier positions. All positions are
bounded independently of $N$ because the moduli and $j$ are fixed.
This proves the strengthened construction.

Use it for the two targets $u,v$ above, with lengths $t-1-kp,t-1$
and fixed counts $j_x,j_y$ respectively. The starts now satisfy
$$
            \frac yx\longrightarrow 2^{kp}\frac vu\,3^{j_x-j_y}.
$$
Any integer difference is possible with both counts sufficiently
large. Choose $k$ and this difference to put the limit in $I$,
then fix the counts and let $t$ grow. The extra laps and final
steps contribute fixed odd counts. The same distinct-parent
argument gives the first-meeting assertion.
