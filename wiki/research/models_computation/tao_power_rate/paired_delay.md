---
name: research/models_computation/tao_power_rate/paired_delay
title: How long both members of a pair can resist improvement
desc: At each sufficiently large binary length, exponentially many pairs in each branch resist every smaller synchronized partner coprime to three for a linear number of steps beyond their length.
tags: []
sources: []
created: 2026-12-16T00:53:49Z
updated: 2026-12-16T04:04:47Z
---

# How long both members of a pair can resist improvement

***

The [[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|paired criterion]]
asks for one strict improvement on either end of a specified odd
edge. How far must a search for an improvement look? There are many
pairs where even the choice of end and arbitrary initial halvings
leave a delay proportional to the binary length.
For another infinite family neither start admits a partner coprime
to three until that start enters the ordinary cycle, after more
than twice the undelayed binary length. At entry each does.

A second reader checked both arguments, including arbitrary initial
delays and the first possible meeting date for each member. The
pairs vary with the length. Whether every fixed pair eventually
admits an improvement remains open.

## Many pairs at each length

Use the positive shortcut $T(2z)=z$, $T(2z+1)=3z+2$. Write $J_t(x)$
for the number of odd inputs among the first $t$ departures, and
$\ell(x)$ for the binary length of $x$. A partner of $X$ at date $t$
is a positive integer $y<X$ with
$$
             T^t y=T^t X,\qquad J_t(y)=J_t(X).
$$
Here a partner may be even or divisible by three. Call it admissible
if it is coprime to three. Partnership persists at every later date.

Take $q=12n+1$ and $p=(2^g q-1)/3$, where
$$
 \begin{array}{c|c|c|c}
 n\bmod3&q\bmod36&g&p\\ \hline
 1&13&2&16n+1\\
 2&25&4&64n+5
 \end{array}
$$
In particular $T^g p=q$ with one odd departure. Put $\eta=24/127$.

For every sufficiently large $N$, each row has at least $2^{\eta N}$
distinct pairs with $\ell(q)=N$ such that, for **both** $x=q,p$ and
**every** integer $b\ge0$, the start $2^b x$ has no admissible partner
through
$$
          b+\lfloor(1+\eta)\ell(x)-2\log_2 N\rfloor             \tag{1}
$$
shortcut steps. In fact $q$ in
both rows and $p$ in the first row have no partner at all in this
range, with the same initial delays. For $p$ in the second row the
only partner in the range is $2^b(p-1)$, divisible by three. It
first meets at $b+3$.

The proof is elementary. The pairs vary with $N$. This leaves open
whether at least one end of every fixed pair eventually admits an
improvement. The delay is on the shortcut clock.

### Choosing the common site

Use base two logarithms. For a large integer $r$ set
$$
 H=72r+\lceil10\log_2 r\rceil+12,\quad L=55r+3,\quad k=24r.
$$
We choose an odd $A$ with
$$
      3q+5=2^{H+1}A,\qquad Z=3^{H-1}A .
$$
For $x=q$ put $e=0$ and for $x=p$ put $e=1$. At the cut
$s=b+eg+1+H$, the reference $X=2^b x$ has made $H+e$ odd
departures and stands at $Z-1$. Indeed, after reaching $q$ its
next two sites are $2^H A-2$ and $2^{H-1}A-1$. The latter starts
$H-1$ consecutive odd departures.

Prescribe the next $L$ letters from $Z-1$ to be $011$ followed by
$55r$ letters with $50r$ ones and at least $10i/11$ ones in each
prefix of length $i$ of that block. A one denotes an odd departure.
The remaining $k$ letters through date $s+L+k$ are unrestricted.

For any word of length $l$ with ones at zero-based positions
$i_1<\cdots<i_j$, put
$$
 f=\sum_{\nu=1}^j 2^{i_\nu}/3^\nu .
$$
Its endpoint from $z$ is $3^j(z+f)/2^l$. Placing the ones last
gives $f\le2^{l-j}(1-(2/3)^j)$. Denote the correction for the
whole reference suffix of length $L+k$ by $f_X$. Then
$$
                         1<f_X<3.                              \tag{2}
$$
The letters $011$ contribute $10/9$. The $(i+1)$st one in the block
has at most $i+\lfloor i/10\rfloor$ preceding letters in the block.
Thus its block contributes at most
$$
 \frac8{27}\sum_{i\ge0}\frac{2^{i+\lfloor i/10\rfloor}}{3^i}
 =\frac89\frac{1-(2/3)^{10}}{1-2(2/3)^{10}}<1 .
$$
The tail contributes at most $2^{L+k}/3^{50r+2}<8/9$ since
$2^{79}<3^{50}$.

### Reflecting the rival

Suppose $y=2^j v<X$ with $v$ odd is a partner at $s+L+k$.
Write $a=H+e-J_s(y)$. The partner suffix must have $a$ more
ones than the reference, so its total number of zeros is at most
$K=29r+1-a$. Thus $a\le29r+1$ and at least three odd departures
of $y$ occur by the cut.

Write $U(z)=z/2$ on even integers and $U(z)=(3z-1)/2$ on odd
integers. Starting at $2^l A-w$, for the first $l$ steps the
subtracted term follows $U$ and determines the parity. The leading
term halves and also triples at odd steps. This holds for signed
$w$ since the leading term stays even before each step.

Remove the initial halvings of $y$ and its first $1+e$ odd
departures, stopping immediately after the last of these. Its site
is $2^{H+D}A-w$ with $H+D$ steps remaining through the cut.

* For $q$ put $D=b-j$. Then
  $$
  2w=2^D(3q+5)-3v-1>5\cdot2^D-1.
  $$
  This gives $w\ge0$. Zero would leave only even departures,
  which is impossible. In fact $w>2^{D+1}$. The bound suffices for
  $D\ge0$ and positivity suffices for $D\le-2$. At $D=-1$ use
  $2v\le q-1$ to obtain $w\ge3/2$.
* For $p$ put $d=v_2(3v+1)$, $t=(3v+1)/2^d$ and $D=b+g-j-d$.
  The second odd input is $t$. Since $v<2^{b-j}p$,
  $$
    2w=2^D(3q+5)-3t-1>
    (5+3\cdot2^{-g})2^D-1-3\cdot2^{-d}.                      \tag{3}
  $$
  Thus $w\ge-1$. Again zero is impossible. If $w=-1$ then $D<0$
  and the reflected path alternates between $-1$ and $-2$. It
  supplies at most $\lceil H/2\rceil$ odd departures, fewer than
  the required $H-1-a$. Hence $w>0$. For $D\ge0$ use (3), and for
  $D<0$ use integrality, to get $w>2^D$.

In both cases $w$ is integral since $H+D\ge1$. At the cut the
partner site is $3^{-a}Z-u$, where the positive reflected path
from $w$ to $u$ has $H-1-a$ odd and $E=D+1+a$ even departures.
Let $f_y$ be the correction on the partner suffix. Cancelling
leading terms at the common endpoint gives
$$
         f_y-u=(f_X-1)3^{-a},\qquad 0<u<f_y\le2^K .           \tag{4}
$$

### The exception when the reflection reaches one

If $u=1$ and $a>0$, the partner suffix starts even and has at
least $50r+2$ ones. Placing these as early as possible gives
$f_y\ge2(1-(2/3)^{50r+2})$. Then $f_X=1+3^a(f_y-1)>3$,
contradicting (2).

For $u=1$ and $a\le0$, odd steps of $U$ never decrease a positive
site, so $w\le2^E\le2^{D+1}$. This excludes $q$. For $p$ positivity
gives $D\ge-1$ and (3) gives $(1+3\cdot2^{-g})2^D<1+3\cdot2^{-d}$,
so $D\le1$. In these three cases (3) and integrality force
$w=2^{D+1}$. Hence $a=0$ and $3t=2^D(3q+1)-1$. Reduction modulo
three forces $D$ even, also after clearing a possible denominator
two. Therefore $D=0$, $t=q$ and $v=(2^d q-1)/3$. The strict
saving forces $d<g$ and integrality forces $d$ even. Only $d=2$,
$g=4$ remains. Here $q\equiv7\bmod9$ gives $3\mid v$, and
$y=2^b(p-1)$. After the common $b$ halvings the words $100$ and
$001$ first agree in both site and count at $2q$ after three steps.

### How many prefixes can have another partner?

If $u>1$ then the reflected path never visits one. An odd input
of three can occur only at the last odd departure. All others are
at least five, and consecutive odd inputs cannot both be five since
$U(5)=7$. Each disjoint pair of successive odd departures among
these contributes a factor at least $(7/5)(10/7)=2$, apart from
halvings at even departures. Discarding at most two odd factors,
$$
 u\ge (w/2^E)2^{(H-3-a)/2}>2^{(H-5-3a)/2}.
$$
Comparison with $2^K$ gives $a>H-58r-7$, in particular $a\ge13r$.
This also handles arbitrarily long initial delays.

The partner's first $L$ suffix letters contain $J\ge L-K\ge39r+2$
ones. Write $f_L$ for their correction. The remaining word has at
most $K-(L-J)$ zeros, so
$$
                 0\le f_y-f_L\le 2^K(2/3)^J=o(1)
$$
uniformly since $K\le16r+1$. By (2) and (4), $f_L$ determines $u$
as its unique nearest integer for large $r$. Also $f_L\ge u/2$.

A word of length $L$ fixes one input residue modulo $2^L$. Indeed,
two lifts differing by $2^i$ agree on the first $i$ letters, after
which the two sites differ by $3^{J_i}$, an odd integer. Thus the next
bits differ. Consequently for fixed $a$ the partner prefix
determines $3^{-a}Z-u$ modulo $2^L$, hence $Z$ and the reference
prefix modulo the same power of two. No count of possible heights,
initial delays, second gaps or continuations is needed.

To count prefixes, sample $L$ independent letters with probability
$1/11$ of zero. Before letter $i$ put $M_i=2^i/3^{J_i}$. Then
$$
 \mathbb E M_i^3=(8/11+80/297)^i=(296/297)^i.
$$
Since $f_L\le\sum_{i<L}M_i/3$, the triangle inequality in $L^3$
bounds $\mathbb E f_L^3$ by an absolute constant. Thus the fraction
under this sampling law with $f_L\ge2^{(H-7-3a)/2}$ is
$O(\min(1,2^{-3(H-3a)/2}))$. Each eligible partner prefix has
probability at least $(10/11)^L10^{-K}$.

The number of allowed reference prefixes is at least
$$
 \frac{\binom{55r}{5r}}{55r}\ \ge\
 \frac{11^{55r}}{10^{50r}\,55r(55r+1)}.                       \tag{5}
$$
For the first inequality rotate each block after a minimum of its
partial sums, scoring a one by $1$ and a zero by $-10$. A given
image has at most $55r$ preimages. For the second, the maximum
term of the binomial expansion of $(10+1)^{55r}$ occurs at $5r$
choices of the second summand.

Dividing the partner count by (5), the fraction of reference
prefixes excluded for a fixed $a$ is at most
$$
          O(r^2)\,10^{24r-a}\min(1,2^{-3(H-3a)/2}).
$$
The factor after $O(r^2)$ increases up to $a=H/3$ and decreases
thereafter, since $2^{9/2}>10$. Its maximum is
$10^{24r-H/3}\le10^{-(10/3)\log_2 r}$. There are $O(r)$ possible
deficits, so the total excluded fraction tends to zero. The same
count covers both ends and both residue classes.

### Returning to integers

Given $N$, take the largest $r$ with $H+L\le N-8$. Then
$r=N/127-O(\log N)$ and $H+L=N-O(1)$. Each remaining reference
prefix gives one class of $A$ modulo $2^L$ because the multiplier
$3^{H-1}$ is odd. The initial zero forces $A$ odd. Independently,
for $c=13$ or $25$, the condition
$2^{H+1}A\equiv3c+5\bmod108$ fixes $A$ modulo $27$.
For $2^{N-1}\le q<3\cdot2^{N-2}$ the interval of $A$ has length
$2^{N-H-L-3}/9$ times the combined modulus, more than one full
period. Thus each word gives a distinct $q$ in either chosen class.

The count (5) after the exclusions is at least $2^{\eta N}$ for
large $N$ since $11^{55}>2^{24}10^{50}$. On this interval $p$
has $N+g-2$ bits. The deadline is
$b+eg+1+H+L+24r$. Since $H+L=127r+\lceil10\log_2 r\rceil+15$
and $N-H-L=O(1)$, the deadline equals
$$
    b+(1+\eta)\ell(x)-\frac{240}{127}\log_2 N+O(1).
$$
This proves (1), since $240/127<2$.

## Pairs that first admit an improvement at two

There is a different infinite family with a longer delay. Here we
do not prescribe the row or binary length. Both members $x$ of each
pair reach one. For every integer $b\ge0$, the earliest date at
which $2^b x$ has an admissible partner is the first date at which
$2^b x$ reaches two. This takes at least
$$
       b+\frac{3}{3-\log_2 3}\log_2 x-O(1)                     \tag{6}
$$
shortcuts, with coefficient greater than two.

### Minimizing at a first arrival

Use the odd return $Sx=(3x+1)/2^{g(x)}$ with $g(x)=v_2(3x+1)$
and write $H_n(x)$ for the sum of the first $n$ gaps. Here a unit
is odd and coprime to six. For each $n\ge1$ choose $x_n$ minimizing
$x/2^{H_n(x)}$ over units **first** reaching one at odd depth $n$.
Write $h_n=H_n(x_n)$. The sources are distinct, since their first
arrival depths differ.

These minima exist. At the final step to one disallow the predecessor
one, leaving five as the predecessor with least gap. At every earlier
step, for a unit target $q>1$, choose any predecessor $(2^g q-1)/3$
which is a unit. For residues $1,2,4,5,7,8$ modulo nine the first
admissible gaps are respectively $2,1,2,3,4,1$, by reduction modulo
nine. At fixed terminal $z$ and depth $j$ maximizing the offset
$z-3^j x/2^{H_j(x)}$ minimizes the stated price. A last gap $g$
takes an offset $E$ to $(1+3E)/2^g$. Offsets start at zero and
are bounded by $(3/2)^j-1$ at depth $j$, so the candidates tend
uniformly to zero with the last gap. Induction gives a positive
attained maximum at every positive depth. Oddness gives uniqueness.

Write $q=x_n$, $u=x_{n+1}$, $d=h_{n+1}-h_n$, and let $p$ be the
first unit predecessor of $q$, of gap $g$. Comparing with $p$ and
then comparing $Su$ with $q$ gives
$$
                  3u<2^d q\le3u+1.
$$
If $u=p$ call the transition direct, with $d=g$. Otherwise the
first comparison gives $3u<2^d q-2^{d-g}$, so $d<g$. A nonnegative
$d$ would force $2^d q=3u+1$ by integrality, contradicting the
choice of $g$. Thus every other transition has $d=-k<0$ and
$q=3\cdot2^k u+c$ with $0<c<2^k$.

The decreasing weight argument of the
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_proof|paired proof]]
now applies to these finite minima. For clarity its weight $W(q)$
is $q$ for $q\equiv2\bmod3$, $(3q-1)/2$ for $q\equiv7\bmod12$,
and the odd part of $q-1$ for $q\equiv1\bmod12$. For a nondirect
step $W(q)\ge3u>W(u)$, since $v_2(q-1)\le k$. On a direct step
the first-gap table gives $W(u)<W(q)$ except at the two rows in
the statement. Indeed the residues $2,5,8$ modulo nine give
$W(u)=q-1,(2q-1)/3,(2q-1)/3$ respectively. Residue one gives
the odd part of $q-1$ divided by three, strictly below $W(q)$.
For residues four and seven put $q=1+6m$.
Then $W(u)=1+8m$, smaller than $1+9m$ for odd $m$, while even
$m$ gives exactly the two rows. Thus infinitely many consecutive
minima are prescribed pairs.

### Controlling the shortcut duration

We prove $h_n\le3n+O(1)$. Read the direct gaps in order of increasing
depth, so $3x_i+1=2^{g_i}x_{i-1}$ on a direct transition. Ignore
the first two depths, at bounded cost. Split at nondirect steps.
Inside a direct block split further into stretches with no gap one.

**After the second and each later four in a stretch, the next direct
gap, if present, must be two.** At such a four let $a=x_{i-1}$,
so $x_i=(16a-1)/3$. The table gives $a\equiv7\bmod9$, hence
$x_i\equiv1\bmod12$ and $v_2(x_i-1)=2$. If $x_i\equiv1\bmod9$
the conclusion follows at once. Otherwise $u=(x_i-1)/12$ is a unit.
If the next transition is direct of gap $h$, the candidate
$2^{h+2}u$ is smaller than $x_{i+1}$ by $(2^h-1)/3$.

To check the clocks put $R(t)=3t+2^{v_2(t)}$ on positive dyadic
rationals. It commutes with scaling by powers of two, and
$R^j(v)=2^{H_j(v)}S^jv$ for positive odd $v$. At a reference odd
site $v$ divide both paths by the accumulated reference power of
two and call the difference $D$. After a reference gap $g$ it is
$$
             D'=(3D+2^{v_2(v+D)}-1)/2^g .
$$
After one application of $R$, dividing by $2^h$ gives excess $3$
at $x_i$. These intermediate comparisons use the number of odd
departures. The shortcut times need only agree when the excess
vanishes.
The four sends this to $1$ since $x_i+3=8(2a+1)/3$. Continue
toward the earlier four in the stretch. On a gap $g\ge2$ the
reference input is one modulo four, so excess $1$ goes to
$4/2^g$. Twos preserve it. A four gives $1/4$. If a three occurs
first, it gives $1/2$ and the following gap in this direction is
two, giving $1/4$ again. Indeed in the order of increasing depth
a three cannot immediately follow a three or four, since either
produces a unit one modulo three. There is an earlier four in
the stretch, so this two exists.

Excess $1/4$ becomes zero on the next odd step. That step occurs
strictly before the terminal because the first two depths were
omitted. Equality of $R$ iterates means equality both of the odd
sites and of the shortcut times including the candidate's initial
halvings. The common odd site is still above one, so the rival
could not have reached one earlier. Continuing to one gives a
strictly lower price at the same first arrival depth, a contradiction.

In a stretch without ones each four after the first two thus has
a distinct preceding two, in order of increasing depth. The gap
sum exceeds three times the length by at most two. A terminating
one pays for this excess. Each whole direct block therefore has
excess at most two, and a nondirect step has increment at most
$-1$. Summing the increments proves the bound on $h_n$.

### The first meeting

For $x=x_n$ we have $3^n x<2^{h_n}$ by the affine identity.
The bound on $h_n$ gives (6) for $b+h_n-1$, the first date at two.
A smaller admissible partner earlier would reach one for the first
time with the same odd count and total duration. Indeed its common
site was outside the cycle. Removing initial halvings would give a
lower price at depth $n$, which is impossible.

Both members of a prescribed pair are one modulo four. Thus
$2^b T^2x=2^b(3x+1)/4$ is smaller and coprime to three. The two
paths agree at the reference's first visit to two, with equal odd
counts since $J_2(x)=J_2(2)=1$. This proves the exact date.
The argument uses no estimate for the size of a nontrivial cycle
or the duration of a computation.
