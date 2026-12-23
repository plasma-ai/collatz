---
name: theory/g2_divergence/L14450_unrestricted_first_contact_records/_proof
desc: |
  Truncate both dates by counting how long each visitor survives.
  Mark every change from failure to success. Bound the extra
  marks and compare adjacent tests on each binary prefix.
tags: []
sources: []
created: 2026-12-23T02:49:01Z
updated: 2026-12-23T02:50:43Z
---

# theory/g2_divergence/L14450_unrestricted_first_contact_records/_proof

***

Use the notation of
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450]].
We give the word counts and the integer comparison directly.
Write $X=2^b$. It suffices to treat large $b$ and
$D<2^{\eta b}\sqrt b$, since total variation is at most one.
Take
$$
 L=b-\lceil\log b\rceil-6,\qquad
 E=D\,2^{-\eta b}b^{-1/2}.
$$
Thus $p<L$ for large $b$, since $p\le\eta b+(\log b)/2$
and $0<\eta<1$. All implied constants are absolute.

A word of $t$ departure bits specifies one residue modulo $2^t$.
Indeed if the word has $j$ ones, shifting a start in that
residue by $2^t$ changes its value after $t$ steps by $3^j$.
The next parity distinguishes the two lifts. Induction from
the empty word proves the assertion. The prescribed class
therefore has $X/D+O(1)$ members by coprimality.

## 1. Word counts

For a word let $J_j$ count the ones among its first $j$ bits.
Write
$Z_j=J_j-\alpha j$. The prefix slope $G_j=3^{J_j}2^{-j}$
has $\log G_j=Z_j/\alpha$. Put
$\chi=\alpha\log(\alpha/(1-\alpha))$. We need
$$
 \begin{aligned}
 \#\{w\in\{0,1\}^t\mid \min_{j\le t} Z_j\ge-1\}
   &\ll \frac{2^{ht}}{(1+t)^{3/2}},\\
 \#\{w\in\{0,1\}^t\mid \min_{j\le t}Z_j\ge0,\quad
               H\le\log G_t<H+1\}
   &\ll \frac{(1+H)2^{ht-\chi H}}{(1+t)^{3/2}}
      \qquad(H\ge0).
 \end{aligned}                                                     \tag{3}
$$

Give each bit probability $\alpha$ of being one independently.
For either sign of the centered walk, survival at or above
$-a$ for $m\ge1$ steps costs $O((1+a)/\sqrt m)$ for $a\ge0$.
Stop at the first exit from $[-a,\sqrt m)$ or at $m$.
The stopped value $V$ and time $\tau$ satisfy
$$
 \mathbb EV=0,\qquad
 \alpha(1-\alpha)\mathbb E\tau=\mathbb EV^2
                 \le(a+1)(\sqrt m+1).
$$
The identities follow by conditioning each increment on the
past. The bound follows by averaging
$(V+a+1)(\sqrt m+1-V)\ge0$. On survival either $\tau=m$
or $V\ge\sqrt m$. Apply Markov's inequality to $\tau$ and
$V+a+1$.

For $t\ge3$, impose $\min Z_j\ge-1$ and
$Z_t\in[r,r+1)$ with $r\ge-1$. The first $\lfloor t/3\rfloor$
increments have partial sums at least $-1$. The last
$\lfloor t/3\rfloor$ read backwards have partial sums at most
$r+2$. These independent conditions cost $O((r+3)/t)$ together.
Given both outer blocks, the independent middle sum must hit
an interval of length one at cost $O(t^{-1/2})$. Indeed a
binomial atom for $m$ trials is bounded by
$$
 \frac{1}{2\pi}\int_{-\pi}^{\pi}
       |1-\alpha+\alpha e^{iu}|^m\,du\ll m^{-1/2}
$$
by extracting its coefficient and using
$|1-\alpha+\alpha e^{iu}|^2=1-4\alpha(1-\alpha)\sin^2(u/2)$.

A word has probability
$2^{-ht}(\alpha/(1-\alpha))^{Z_t}$. Divide by the lower bound
at $Z_t=r$ and sum over integers $r\ge-1$ for the first count
in (3), since $\alpha>1/2$. For the second take $r=\alpha H$,
as the terminal interval has width $\alpha<1$. The finitely
many shorter lengths satisfy the same estimates.

For any $t\le b$, the number of integers $w\in[X/2,2X)$ with
$T^j w\ge w/2$ throughout $0\le j\le t$ is
$$
                      \ll X2^{-\eta t}(1+t)^{-3/2}.               \tag{4}
$$
Indeed, on any positive path,
$$
 T^j w=G_j w\prod_{\substack{0\le k<j\\ T^k w\ {\rm odd}}}
                       (1+1/(3T^k w)).
$$
On the indicated paths the product is at most
$\exp(4b/(3X))$, so all $G_j>1/3$ and all $Z_j>-1$.
Each word has $O(X2^{-t})$ representatives in this interval.
Apply (3).

## 2. Exact comparison up to a cutoff

First restrict both dates $i,s$ to $[0,L]$. Call the resulting
record the truncated record. Distinct slopes of words of length
at most $L$ have ratio at least $1+2^{-L}$ when the larger
is divided by the smaller. After cancellation the denominator
is one, a power of two at most $2^L$, or a power of three
smaller than a numerator $2^a$ with $a\le L$. On any such segment whose
departures are at least $X/2$, the correction product is at most
$$
               \exp(2L/(3X))<1+2^{-L}.                            \tag{5}
$$
Here $2^{-L}\ge64b/X$. Consequently the first $g_i<1$ and
the first $T^i x<x$ coincide through $L$. Until either happens,
all departures are at least $x$ and the product cannot reverse
the comparison to slope one. No site repeats before that first
descent through $L$. A nonempty intervening word has slope
different from one, and (5) prevents its actual ratio from
being one.

At any actual positive target the congruence in (1) evaluated
at $z=x$ is equivalent to a legal incoming word. Inverting a
last even step doubles the target. Inverting a last odd step
at $u$ requires $3\mid 2u-1$ and gives the positive odd
predecessor $(2u-1)/3$. The full congruence implies that first
division since all remaining powers of two are units modulo
three. Dividing out this factor of three gives the congruence
for the preceding word at the new target. Induction proves the
claim, including the converse.

At a date before descent, every word passing (1) with $s\le L$
gives a source $y<x$. For $G>g_i$ use
$Gy\le T^i x\le g_i x\exp(2L/(3X))$ and slope separation.
At equality compare offsets exactly. Conversely take any
shortest actual visitor at this date with $s\le L$.
It has $s\ge1$ and every site after its start through arrival
is at least $x$, since otherwise restarting there shortens it.
Thus $y\ge(2x-1)/3\ge x/2$. By (5) and separation every
prefix slope of this visitor is at least one, and
$$
                         1\le G/g_i<2.                            \tag{6}
$$
Indeed $G<g_i$ would give $T^s y<g_i x$, while the upper bound
uses $G/g_i\le x\exp(2L/(3X))/y$. A tie in slope requires
$C>C_i$ since $y<x$. Thus the first words agree in the full
tie order. At the first descent the empty word wins in both
tests. We have compared local winners even at dates preceded
by another success, up to and including descent.

For any fixed finite cutoff, these conclusions hold on all
sufficiently large octaves. The comparison experiment through
that cutoff uses only finitely many bits and trits. Every such
choice lifts to arbitrarily large integers by coprimality and
parity coding, and its relative frequency tends to the product
probability. This also holds jointly for several fixed cutoffs.

## 3. Removing the two cutoffs

A finite first contact later than $L$ requires survival without
descent through $L$. By (4), its probability is
$O(D2^{-\eta L}L^{-3/2})$. For a first contact at $i\le L$
missed by truncation, the least visiting duration $s$ exceeds
$L$. Discard starts staying at least $x/2$ through $b$, at cost
$O(D2^{-\eta b}b^{-3/2})$ by (4). Assign each remaining missed
start $x$ to its winning source $y$. Again $X/2\le y<2X$ and
every positive-time site through arrival is at least $x$.
This restart argument has no length restriction.

At a fixed $y$ and $s$ at most one $x$ is assigned. Otherwise
the smaller reference reaches $T^s y$ in at most $L$ steps,
providing a short witness for the larger one. At the earliest
assigned duration the source reaches $T^i x$ for some assigned
$x$. No descent occurred through $i$, since it would supply
a shorter contact. Thus within the next $b-i$ steps the orbit
falls below $x/2\le y$. No assignment can extend through that
fall. Consequently $y$ serves at most $b$ starts. If it serves
at least $j$, it stays above itself at all positive times through
$t_j=\min(b,L+j)$ since its latest assigned duration is at
least $L+j$.

Sum (4) for these $t_j$ over $1\le j\le b$ and divide by the
sample size. The terms before $t_j=b$ decay geometrically and
at most $b$ terms use $t_j=b$. Including both earlier discards,
the probability of changing the integer record is
$$
       \ll D\big(2^{-\eta L}L^{-3/2}+2^{-\eta b}b^{-1/2}\big)
       \ll E .                                                    \tag{7}
$$
The last step uses $2^{\eta(b-L)}\ll b^\eta$ and $\eta<1$.

The same bound applies in the comparison law. Freeze
$b,L,p,d$ and the prescriptions. Sample in larger octaves,
retaining $b$ as the survival horizon in (4) and (7) and
replacing $X$ by the new octave size. The estimates still
hold. For any fixed $L'>L$, disagreement of the two truncated
integer records implies disagreement of the first with the
unrestricted record. Pass to the larger-octave limit by §2,
then let $L'$ grow. The records stabilize pointwise by least
date and least incoming word, including perpetual absence.
In fact the comparison record is finite almost surely. Absence
through date $t\ge p$ requires all reference slopes at least
one, since otherwise the empty word passes. By (3) this has
probability $O(2^p2^{-\eta t}(1+t)^{-3/2})$, tending to zero
at fixed $p$.

## 4. Adjacent dates

At each date $0\le i\le L$ let $A_i$ indicate success with
incoming duration at most $L$. Stop testing at first descent
(first $g_i<1$ in the comparison), keeping $A_i=1$ thereafter.
Set $A_{-1}=0$. At each change from zero to one, mark the date,
reference prefix and local winning word. The first mark is
the truncated record if present. Extra marks number at most
the changes from one to zero.

In the integer sample a change from one at $i$ to zero at
$i+1$ requires a winner of duration exactly $L$ at $i$,
since any shorter path extends one step. Its source $y$ serves
only one reference start across all such changes. If two starts
used it, the smaller reaches $T^{L+1}y$ in at most $L$ steps,
contradicting failure for the larger. Even for one start there
is only one such date, since $T^L y$ cannot repeat before
descent by §2. Every such $y$ survives through $L$. Hence (4)
bounds the expected number of extra marks by
$O(D2^{-\eta L}L^{-3/2})$. This holds for the comparison too
by taking the larger-octave limit at fixed $L$.

It therefore suffices to compare expected counts of marks in
$\ell^1$ over all nonempty records. In each law, deleting the
extra marks changes this vector by at most their expected
number. The discrepancy of the absence probabilities is bounded
by the sum of absolute discrepancies on nonempty records.

## 5. Counting tests on one prefix

Fix a reference prefix of length $i$ with $j$ ones and no
earlier descent. At a first descent the winner is known.
Otherwise the local winner or absence is determined by at most
$$
                  O\left(1+
                L\frac{2^{h(L-i)}}{(1+L-i)^{3/2}}\right)          \tag{8}
$$
ternary cylinders, each fixing finitely many low trits.
It suffices to keep candidates that ever win on this prefix.
The tests are sound wherever they pass by §2, and all winners
in the finite comparison experiment lift to actual winners
in arbitrarily large octaves.

For $q\le j$ the congruence is constant on the prefix, since
the coefficient of $z$ has ternary valuation $j$. Keep only
the first passing word of this kind, if any. For $q>j$, cut
the visitor just before the last $j$ odd departures, taking
the cut at the target if $j=0$. Write $i+H$ for the remaining
length and $l=s-i-H$ for the approach length. Then $l\ge1$
and the remaining slope is $2^{-H}g_i$. At the cut the site
$v=T^l y$ is at least $x$. Applying (5) to the reference and
the remaining visitor segment on an integer lift gives
$$
             v=2^H x(1+O(L/X)).
$$
Thus $H\ge0$ and $v=2^H x+B$ with integer $|B|\ll L2^H$.
Here the same bound holds on every larger lift, using its own
octave size in place of $X$. Given $H,B$, the prefix fixes
$v\bmod 2^{i+H}$ since it fixes $x\bmod 2^i$. This determines
the whole remaining word.

The approach has all prefix slopes at least one. By (6) its
terminal slope is $2^H G/g_i$ with log in $[H,H+1)$.
Multiply the second count of (3) by $O(L2^H)$ choices of $B$
and sum over $l+H\le L-i$. To see (8), put $n=L-i$ and
$a=n-l-H$. After factoring out $L2^{hn}/(1+n)^{3/2}$ the
remaining sum is bounded by
$$
 \sum_{H,a\ge0}(1+H)^{5/2}(1+a)^{3/2}
        2^{-(h+\chi-1)H-ha}\ll1.
$$
Indeed $1+n\le(1+l)(1+H)(1+a)$ and
$h+\chi=-\log(1-\alpha)>1$.

## 6. Rounding on one ternary input

There are $O(2^{hi}/(1+i)^{3/2})$ prefixes that can carry a
mark at date $i$ since all proper prefixes survive. Use (3) up to $i-1$
and allow the last bit freely, counting the empty prefix once.
On each prefix a mark depends only on the tests at $i$ and
$i-1$, using just $i$ at zero. Together these obey (8) since
shifting the date by one changes its bound by at most a
constant factor.

Each nonconstant congruence in (1) fixes one class modulo
$3^{q-j}$ when consistent, using the reference odd count at
its own date. Intersect with the prescribed trits. On this
fixed binary prefix all the resulting ternary cylinders are
nested or disjoint. Include their root and remove duplicates.
For each cylinder, subtract its maximal proper children in
this family to obtain a cell. The cells partition the root and
determine the mark or its absence.

For a cylinder together with the binary prefix the absolute
probability discrepancy is $O(D/X)$. Inconsistent prescriptions
give zero in both laws. Otherwise, within the given progression
the event selects one class of index $m$ by coprimality.
Each further prescribed bit costs a factor of two in the index
and each further trit a factor of three, so its product
probability is $1/m$. The integer count differs from the full
sample size divided by $m$ by at most one.
In summing absolute cell discrepancies
each cylinder is charged at most twice, once for itself and
once for its parent. This argument always divides by the full
sample size, even on a rare binary prefix.

Each cell contributes to at most one mark at its date. Summing
the bounds gives total $\ell^1$ discrepancy of expected counts
at most a constant times
$$
 \frac{D}{X}\sum_{i=0}^L\frac{2^{hi}}{(1+i)^{3/2}}
       \left(1+L\frac{2^{h(L-i)}}{(1+L-i)^{3/2}}\right)
       \ll\frac{D2^{hL}}{X\sqrt L}\ll E .
$$
For the product term split the convolution at $L/2$ and sum
the smaller index with exponent $-3/2$. The first term is
bounded by geometric summation. Combining this with §4 and
(7) proves (2).
