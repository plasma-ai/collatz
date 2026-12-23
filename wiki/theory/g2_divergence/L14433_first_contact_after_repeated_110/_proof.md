---
name: theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof
desc: |
  Translate a path ending at the even cut to the cycle of minus
  five. Sum the first crossings after 76 odd inversions. A count
  of parity words controls every longer visit, allowing all dates
  before the next drop from a typical target.
tags: []
sources: []
created: 2026-12-23T03:05:36Z
updated: 2026-12-23T03:05:36Z
---

# theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof

***

Use $T$, $M$, $k$, $p=3k$ and the sample of the
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_index|statement]].
The argument uses elementary counting and the
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/_index|finite sum and integer comparisons]].

## The two paths at equal dates

Write $X=2^M$, $R=M-p$ and $q=3^{2k-1}m=15+64t$.
The condition on $q$ fixes one odd residue of $m$ modulo 64.
It fixes $d$ in a single class modulo $2^{p+6}$. The ternary
condition therefore leaves
$$
                         2^{R-6}/3^{76}+O(1)                         \tag{1}
$$
starts. This tends to infinity uniformly in the stated range.

On signed integers adding $2^a c$ to an input preserves its
first $a$ departure bits and adds $3^s c$ to its image at $a$,
where $s$ is the number of ones. This follows by applying the
two branches in sequence. In particular the first $a$ bits
run through all words once on a complete set of residues
modulo $2^a$. Indeed adding $2^i$ preserves the first $i$
bits and toggles the next one.

The cycle $-5,-7,-10,-5$ gives the bits $(110)^k$ for
$d=2^p m-5$. At date $p$ its image is the **even** integer
$$
                      Z=3^{2k}m-5=3q-5>d .
$$
The smaller start $d-9$ is positive and prime to three. It
halves to $2^{p-1}m-7$. Starting the signed cycle at $-7$
gives $2k-1$ odd departures in $p-1$ steps ending at $-5$,
so $T^p(d-9)=q-5$. The next six steps give the following pairs.

| Date | From $d$ | From $d-9$ |
| --- | --- | --- |
| $p$ | $40+192t$ | $10+64t$ |
| $p+1$ | $20+96t$ | $5+32t$ |
| $p+2$ | $10+48t$ | $8+48t$ |
| $p+3$ | $5+24t$ | $4+24t$ |
| $p+4$ | $8+36t$ | $2+12t$ |
| $p+5$ | $4+18t$ | $1+6t$ |
| $p+6$ | $2+9t$ | $2+9t$ |

Since the pair differs at $p+5$, its first equality at equal
dates is exactly at $p+6$. This proves the upper deadline for
the whole sample. Each triple on the original path makes two
rises and ends higher than it started, by multiplication of
the state plus five by $9/8$. For $k\ge36$ even $Z/64>d$
since $(9/8)^{36}>64$.

## Translating an early arrival

A smaller visitor to any date through $p$ continues to $Z$.
Restart its path at the last site $w<d$ before that arrival.
For some $n\ge1$ we then have
$$
              T^n w=Z,\qquad T^i w\ge d\quad(1\le i\le n).          \tag{2}
$$
Allow any $n$. We bound the fraction admitting (2).

Consider any path of length $a$ with $s\le 2k$ odd steps
ending at $Z$. Subtract $2^a3^{2k-s}m$ from its start.
It now ends at $-5$ with the same bits, so its start is
negative, say $-v$. Taking absolute values gives the map
that halves evens and sends odds $u$ to $(3u-1)/2$.
None of $1,2,3,4$ reaches five. Thus $v\ge5$, and before
the first five each odd factor $3-1/u$ is at least
$20/7>\sqrt8$. Each subsequent lap $5,7,10,5$ contributes
exactly eight from its two odd factors. Multiplying yields
$$
     2^a\ge(v/5)(\sqrt8)^s,\qquad
     2^a3^{2k-s}m-v\ge(v/5)(8^k m-5)\ge d.                         \tag{3}
$$
In particular (2) requires more than $2k$ odd steps.

Cut (2) at the odd site $u$ just before its last $2k$ odd
departures. Apply (3) to the suffix of length $p+h$. Then
$5\le v\le 5\cdot2^h$, so $h\ge0$ and
$$
             u=2^h d+b,\qquad b=5\cdot2^h-v .
$$
For $h=0$ we have $b=0$. For $h>0$ the offset $b$ is odd
and $0<b<5\cdot2^h$.

## A necessary crossing for short visits

Put $\ell=M-\lceil\sqrt M\rceil$. First take $n\le\ell$.
The path from $w$ to $u$ has length $a=n-p-h>0$ and
$j\ge1$ odd steps. Since $Tw\ge d$, we have $w\ge d/2$.
Multiplication of the step ratios gives
$$
 \frac{2^{a+h}}{3^j}
 =\frac{2^h w}{u}
   \prod_{\substack{0\le i<a\\T^i w\ {\rm odd}}}
       \left(1+\frac{1}{3T^i w}\right)
 < \exp\left(\frac{2\ell}{3X}\right).
$$
If $2^{a+h}>3^j$, the difference is less than
$2^\ell\cdot2\ell/(3X)=o(1)$. Equality is impossible.
Thus $3^j>2^{a+h}$ for all sufficiently large $M$.

Reverse from $u$, using the parents $2z$ and $(2z-1)/3$
whenever integral. Stop at the first length $r$ with $s$
odd parents for which $3^s>2^{r+h}$. The last parent is
odd. For a fixed $h,b$ the stopped words are prefix-free,
since stopping depends only on the bits.

Write $d=1+3^{76}e$ and $V=2^h+b$. Up to and including
the 76th odd parent we may replace $d$ by one. At a reverse
prefix of length $i$ with $j'$ odd parents the site decreases
by $2^{i+h}3^{76-j'}e$. All the resulting sites are positive
integers, since either integral inverse of a positive integer
is positive. The target $V$ is odd even though $Z$ is even.
We allow the enlarged set of levels
$$
 \mathcal H(V)=\{0:V=1\}
       \ \cup\ \{h\ge1:2^h<V<(17/2)2^h\}.                         \tag{4}
$$

A stop with $s\le76$ would now have an odd source
$y<V/2^h$ by the strict slope inequality and the positive
forward addition. At $h=0$ this is impossible. Otherwise
$y$ is one of $1,3,5,7$. Their odd sites up to first arrival
at one are respectively
$$
            (1),\quad (3,5,1),\quad (5,1),\quad (7,11,17,13,5,1).
$$
Each further return to one multiplies the slope by $3/4$.
Only $7$ to $17$ has slope above two from the indicated
source to an odd site. Its slope $9/4$ requires $h=1$,
where (4) excludes $17$.

## Counting the remaining crossings

Cut the reverse word at its 76th odd parent, after $a'$
steps. Let $y$ be that parent with $d$ replaced by one.
Both $y$ and $V$ are odd. Hence $V$ is the 76th successive
odd site after $y$, and $y$ determines $V$, $a'$ and the
whole word to that cut. Each $h\in\mathcal H(V)$ fixes
$b=V-2^h$. The actual cut site is $y+2^{a'+h}e$.

For a fixed continuation of length $r'$ with $s'$ odd
parents, integrality requires at most one residue of $e$
modulo $3^{s'}$. Indeed its total inverse numerator has
coefficient $2^{r'+a'+h}$ on $e$, prime to three. The
fraction of the sample in this class is $3^{-s'}$ up to
one start of rounding, since $e$ runs along a progression
of stride $2^{p+6}$. At the stop,
$$
           3^{-s'} <
             \frac{9^{76}}{4^{a'+h}}\,\frac{3^{s'}}{4^{r'}} .
$$
The latter weights $3^{s'}/4^{r'}$ sum to at most one for
each cut. They are probabilities of disjoint initial words
under independent choices of odd parent with probability
$3/4$ and even parent with probability $1/4$.

The total fraction before rounding is therefore at most
$$
     \sum_{y\ge1,\ y\ {\rm odd}}\ \sum_{h\in\mathcal H(V(y))}
                          \frac{9^{76}}{4^{a'(y)+h}} .             \tag{5}
$$
There are at most four levels in (4), since four doublings
exceed $17/2$. The forward path gives $3^{76}y/2^{a'}<V$.
Starting at the least allowed level, the sum for one $y$
is at most
$$
           \frac{(17/2)^2}{y^2}\sum_{i=0}^3 4^{-i}
                         =\frac{24565}{256y^2}.
$$
By convexity, $2/y^2\le\int_{y-1}^{y+1}v^{-2}\,dv$
for $y>1$. Thus the tail over odd $y>1024$ is at most
$24565/(512\cdot1024)$. The
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/_index|exact sum for the 512 smaller odd sources]]
plus this tail is below $468541/10^7<1/20$.

At each $h$ there are $O(2^h)$ possible offsets. For each
offset there are at most $2^{\ell-p-h}$ stopped words of
length at most $\ell-p-h$, by prefix freeness. Rounding
therefore costs $O((\ell+1)2^{\ell-p})$ starts. Relative
to (1) this is $O(64\cdot3^{76}(\ell+1)2^{\ell-M})=o(1)$
uniformly in $p$.

## Longer visits with no deadline

Write $J_a(w)$ for the number of odd departures in $a$
steps. Expansion gives
$$
                 T^a w<3^{J_a(w)}(w/2^a+1)
$$
since the additions contribute at most
$3^{J_a(w)}\sum_{i<a}2^{i-a}$. For $n>\ell$ in (2) we
have $T^\ell w\ge X$ and $w<2X$, so
$J_\ell(w)\log_2 3>\ell-2$. Thus $J_\ell(w)>\rho\ell$
eventually for $\rho=6309/10000$.

Write $H(u)=-u\log_2 u-(1-u)\log_2(1-u)$. For $1/2<u<1$,
at most $2^{aH(u)}$ words of length $a$ have at least
$au$ ones. Each has probability at least $2^{-aH(u)}$
under independent bits of bias $u$. The strict bounds
$\rho\log_2 3<1$ and $H(\rho)<19/20$ follow from
$$
  3^{6309}<2^{10000},\qquad
  10000^{10000}<2^{9500}6309^{6309}3691^{3691}.
$$
By the parity bijection the number of possible restarts $w$
is at most $2^{M+1-(1-H(\rho))\ell}$. Even multiplied by
$M$ this is $o(2^R)$ uniformly, since $p\le M/20$ and
$\ell=M-O(\sqrt M)$.

To bound how many dates one restart can supply, drop the
six further bits and the ternary condition for a moment.
On the full class $d\equiv-5\pmod{2^p}$, $Z$ advances by
the odd stride $3^{2k}$ over $2^R$ terms. Its next $R$ bits
therefore exhaust all words once. At most $2^{RH(3/5)}=o(2^R)$
targets have more than $3R/5$ ones. For all others, since
$m\le2^{R+1}$ and $\log_2 3<8/5$,
$$
             T^R Z<3^{3R/5}(Z/2^R+1)
                    <2^{24R/25+8p/5+2}<X
$$
for large $M$, using $p\le R/19$.

Fix $w$ and the first date $n_0>\ell$ of a visit satisfying
(2) to one of these remaining targets, if any. At date
$n_0+R$ its path is below $X$. No visit satisfying (2)
from this restart can end at or after that date, for any
$d$ in the sample. Count **all** dates $n_0$ through
$n_0+R-1$. Each determines at most one $d$ by strict
increase of $Z$ with $d$. This costs at most $R\le M$
per restart. Together with the discarded targets this gives
$o(2^R)$ starts, negligible in (1). Adding the short visits
leaves a fraction strictly below $1/20$ with contact through
$p$, proving the result.
