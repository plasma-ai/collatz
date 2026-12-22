---
name: theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof
desc: |
  Cut a visitor after matching the number of odd steps.
  Equal signed images give the possible new dates.
  One affine relation permits arbitrary intervening runs.
tags: []
sources: []
created: 2026-12-16T12:33:09Z
updated: 2026-12-16T12:33:09Z
---

# theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_proof

[[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/_index|..]]

***

## Signed words and exact partners

Use the shortcut $T$ and the same branch formulas on signed integers.
Let $d+1=2^a m$ with $m$ positive odd.
Take the actual parity prefix $1^a w$ of $d$, with $w$ starting
with zero, length $t$, $j$ ones and $E=t-j$ zeros. Assume
$a\ge4E$. In particular, every state after departure through
$Z=T^{a+t}d$ is above $d$, since $(3/2)^a>2^E$.
For a word $v$ use the indicated affine branches $T_v$ on rationals
regardless of parity. For $v$ of length $l$ with $k$ ones, let
$e_i$ count ones before zero number $i$. Then
$$
 T_v(x)+1=3^k2^{-l}(x+1+D_v),\qquad
 D_v=\sum_{i=1}^{l-k}2^{i-1}(2/3)^{e_i}<2^{l-k}.
$$
This follows by adding one to each state. An odd branch multiplies
by $3/2$ and an even branch adds one before halving. Put
$$
 Q_t=\{j-|v|_1:\ |v|=t,\ T_v(-1)=T_w(-1)\}.
$$
Use the corresponding prefix of $w$ to define $Q_s$ at each $s\le t$.
These sets start at $\{0\}$ and increase by inclusion, by appending
the same bit. At length $t$ every matching word starts with zero
since $T_w(-1)$ has exact denominator $2^t$. Indeed, a first
zero gives $-1/2$ and later affine branches double this
denominator at every step. A first one leaves $-1$ fixed. For $q\in Q_t$,
$3^qD_w=D_v$, so $-E\le q<E/\log_2(3/2)$ by $D_w\ge1$.

For every such $q$, the positive start $2^q(d+1)-1$ takes $a+q$
odd steps to $3^{a+q}m-1$, and then $v$ reaches $Z$.
Indeed the affine image is exactly $Z$, and integrality of the last
output forces every intermediate parity by reduction modulo two
at the first wrong bit. Thus any negative $q$ already gives a
smaller positive unit reaching $Z$, taking one more step from the
smaller start if divisible by three. For $q\ge0$ write
$$
 f_i^q=2^q(3/2)^i(d+1)-1,\qquad 0\le i\le a+q.
$$
A smaller unit reaching any $f_i^q$ also suffices.
The same statements apply at every prefix.

## An unrestricted visitor dichotomy

Suppose $Q_t$ has no negative member. Set
$$
 K=a+j,\qquad \epsilon=2^E(3/4)^{a-E}\le(27/32)^E<1.
$$
Every path of a smaller positive unit to $Z$ passes through some
$f_i^q$ with $q\in Q_t$, or has more than
$K+\log_2(1/\epsilon)/\log_2(3/2)$ odd departures.
If no such site is visited, the proof gives the more specific cut (1).

Drop leading halvings. The shortened start $y$ remains below $d$,
and there is an odd departure because $Z>d$. Retain all steps if
there are at most $K$ odd departures, otherwise start at the first
of the last $K$ odd departures. Let $u$ be the retained odd start.
Write $K-\ell$ for the retained odd count, $f$ for the even count,
$h=f-E$, $\lambda=2^h(3/2)^\ell$ and $P=a+h-\ell$. The retained
length is $P+t$. The translation formula gives
$$
 u+1+D_{\rm vis}=\lambda(d+1+(2/3)^aD_w),\qquad
 0\le D_{\rm vis}<2^f\le \lambda 2^E.
$$
When the entire shortened path is retained, $u=y<d$ gives
$\lambda\le d/(d+1-2^E)\le 1+2^{-3E}$. Thus $f\le E$ and
$\ell\le2(E-f)$, since $(3/2)^{2r+1}>(9/8)2^r$ for $r\ge0$.
In this case $P\ge a-3E$. Otherwise $\ell=0$ and $P\ge a-E$.
In either case $P\ge1$.

Write $u=2^P3^\ell m+c$ with odd signed $c$. Through the next
$P$ steps the parities agree with the signed orbit of $c$.
Let $c_P=T^P c$, with $g$ even and $p=P-g$ odd departures.
If the last $t$ visitor bits form $v$ with $j'$ ones, put
$q=j-j'=h-g$. Then $p=a-\ell+q$ and $q\ge-E$.
Cancelling the common coefficient of $m$ gives
$$
 T_v(c_P)=T_w(-1),\qquad c_P+1=3^qD_w-D_v .
$$

If $c_P\ne-1$, none of the signed prefix can have hit $-1$.
For negative $c$, odd steps increase the magnitude by at least
$4/3$ and $|c_P|\le1+D_v\le2^{E+q}$ by summing the geometric series in $D_v$.
For positive $c$ the growth factor is at least $3/2$ on odd steps
and $c_P\le3^q2^E$. Consequently in the two cases respectively
$$
 |c|\le2^f(3/4)^{a-\ell-E},
 \qquad |c|\le2^f(2/3)^{a-\ell}.
$$
When the entire shortened path is retained both bounds are at most
$\epsilon$, using $\ell\le2(E-f)$ and $2(3/4)^2>1$.
This contradicts $|c|\ge1$. Hence $\ell=0$ and we have the cut
$$
 u=2^h(d+1)+c,\qquad 1\le|c|\le\epsilon 2^h.
 \tag{1}
$$
In particular $h\ge\log_2(1/\epsilon)$ and $u>2^h d$.
The omitted prefix with $\nu$ odd steps has
$u+1\le(3/2)^\nu(y+1)\le(3/2)^\nu d$.
This proves the strict odd count assertion.

If $c_P=-1$, then $q\in Q_t$ and $q\ge0$. The first hit of
$-1$ from $c$ uses all $g$ even steps and some $i\le p$ odd
steps. Either $(g,c,i)=(0,-1,0)$ or $-2^g<c<0$.
The formula $u=2^{g+q}(3/2)^\ell(d+1)+c$ gives $u\ge d$.
Thus the visitor has an omitted prefix and $\ell=0$. After $i+g$
steps from $u$ it visits $f_i^q$, since the excess over the signed
path is then $3^i2^{-i-g}2^{g+q}(d+1)$.

In particular if a first contact occurs at $a+t$, no negative
member is present, and $Q_t=Q_{t-1}$, every witnessing path has
the strict surplus. A previously available $q$ would already have
provided contact at the preceding target, using the same $f_i^q$.

## A simultaneous first-contact law

In $[2^M,2^{M+1})$ choose a uniform start in $4\bmod27$ and one
binary class of precision $a+t\le p\le M/50$ prescribing $1^a w$.
Let $a\to\infty$, $w$ start with zero, and $4E\le a$.
Write $B$ for the first date on this start reached by a smaller
positive unit at any time. Identify all dates beyond $a+t$ with
infinity.

Draw one ternary integer uniform in $4\bmod27$, with subsequent
trits independent and uniform. Use that same $d$ in every test.
For each $q\ge0$ take all offsets $(g,c,i)$, where the odd
negative integer $c$ first reaches $-1$ after $g$ even and $i$
odd steps, including $(0,-1,0)$. Put $H=q+g$ and reverse from
$2^H(d+1)+c$ using $z\mapsto2z$ or $z\mapsto(2z-1)/3$
when integral at three. Success means that some such word
reaches a unit at the first length $b$ when its odd count
$l$ satisfies $3^l>2^{b+H}$. Call the event $A_q$.

* If $A_0$ holds, record the least successful $i$.
* Otherwise record the first $a+s$, $1\le s\le t$, where $Q_s$
  contains a negative member or contains $q>0$ for which $A_q$ holds.
* If none occurs, record infinity.

The total variation distance to the actual truncated $B$ is
$$
 O\big(\epsilon^2+(3/4)^a+2^{-M/700}\big)
 \tag{2}
$$
uniformly in the entire prescribed word. In particular, the
experiment can predict new dates even after several halvings.
At finite $a$ the experiment can assign an $i>a$, included in
the error.

### Verification of the comparison

Delete the exceptional rows from the late visitor estimate in
[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|L13914, Removing long visits]], with
$X=2^M$, $L=\lfloor.96M\rfloor$. Its proof uses only injectivity
of the last target in the progression, the bound
$3X(3/2)^{M/50}$ on its height and a sample of size
$S\gg X^{.98}$. The target is affine of positive slope on the
class, and each step multiplies the state plus one by at most $3/2$. The sample
size follows from the coprime moduli. A visitor of duration
at least $L$ to any intermediate target continues to the last,
so this deletion is simultaneous.

At a first meeting restart at the last visitor site below $d$.
It is an odd unit at least $d/2$ since $T(y)\le 2y$ for positive
$y$. Every subsequent site is
at least $d$. For the initial run use L13914, The cut on a visiting
path. At a first contact at $i\le a$ it gives a cut
$2^g(d+1)+c$ with signed first hit $(g,c,i)$. At date zero
use the cut $d$ itself. For a first meeting at $a+s$
use the dichotomy at that prefix unless some negative $q$
has already forced contact. This produces an omitted prefix
of length $b>0$ to a cut of the form $2^H(d+1)+c\ge2^H d$.
Here $H=h$ in (1) and $H=q+g=h$ in the other case.
In both cases the retained length is $a+s+H$, so $b+H\le L$.
For the initial run a contact at $i$ uses retained length $i+H$
as in the original argument. The inequality $3^l>2^{b+H}$
at the cut follows from the correction product at most
$\exp(2L/(3X))$ and $2^L(1-\exp(-2L/(3X)))=o(1)$.
Equality of the powers is impossible. Reverse to the first
strict crossing. This gives a unit since $T$ preserves units.

For (1), sum over all pairs $(H,c)$ just once. Indeed
$2^{E_s}(3/4)^{a-E_s}\le\epsilon$ for every earlier prefix with
$E_s$ zeros. At level $H$ there are at most $2\epsilon 2^H$
nonzero offsets and none below $\log_2(1/\epsilon)$. Each
stopped word costs at most $18/3^l+O(1/S)$ by the ternary
congruence. Indeed, the inverse endpoint has denominator $3^l$
and numerator of slope $2^{b+H}$ in $d$. Exactly two classes
modulo $3^{l+1}$ give an integral unit. The main term is
bounded by $18\cdot4^{-H}$
times its probability $3^l/4^b$ with independent letters of
odd weight $3/4$. The stops are prefix free. The total main cost is
$O(\epsilon^2)$. At every level $H$ all the remaining families
together supply $O(\sum_{q=0}^H 2^{H-q})=O(2^H)$ offsets,
including possible multiplicities. The rounding errors sum
to $O((L+1)2^L/S)$ since the prefix-free words of length at most
$L-H$ number at most $2^{L-H}$ per offset. Only necessary witnesses on the
finite sample use this cutoff.

Keep $H\le R=\lfloor a\log_2(4/3)\rfloor$ and $b\le B_0=\lfloor M/2\rfloor$.
The main cost for larger $H$ is $O(2^{-R})$ in each sample.
For $H\le R$ and $b>B_0$ the first $B_0$ letters have at most
$(B_0+R)\log_3 2\le .65B_0$ odd inversions. Their weight is
$O(\exp(-.02B_0))$ by the binomial lower-tail bound
with odd probability $3/4$. The samples
through $B_0+1$ trits couple with error $O(3^{B_0+1}/S)$ by
counting residues in a progression of step $27\cdot 2^p$.
The retained tests together need only these trits.
Each retained success gives an actual smaller unit. Indeed
$2^{b+H}<d$ and the reverse image is at most
$2^{b+H}(d+1)/3^l<d$. Also $i\le g/\log_2(4/3)\le a$
since each negative odd step before the hit increases
magnitude by a factor at least $4/3$. Since $a+H\ge i+g$, the cut
agrees with $c$ modulo $2^{i+g}$ and follows the signed word
to $f_i^q$. Family zero gives contact by
$i$, and each other family by its first appearance in $Q_s$.
The deterministic negative case needs no reverse test.
Conversely every earlier actual first contact outside the
discarded cases produced a test at or before that date.
This proves (2) without multiplying the error by the number
of candidate dates. In particular $\epsilon\le(27/32)^{a/4}$
by maximizing over $E\le a/4$.

## Two delayed continuations

Let $W_n,V_n$ be as in the statement. Write
$U=010000\,1^n$ and $V=010111\,1^n$. At length six their
signed states from $-1$ are $-1/64$ and $125/64$. The second
is three times the first plus two. The map $x\mapsto3x+2$
commutes with the odd affine branch, so after any $n$ ones
this relation still holds. Thus
$$
 T_{U01}(-1)=T_{V00}(-1)
$$
by taking $(3x+2)/4$ from the first state and one quarter
of the second. The two complete words differ by two ones.

We claim $Q_s=\{0,1\}$ on both branches for $2\le s\le n+7$.
The first two letters $01$ admit exactly the alternative $00$.
By nesting it suffices to exclude extra shifts at the penultimate
date. First drop its zero. Appending ones preserves $D$, giving
$$
        D_U=21,\quad E_U=5,\qquad D_V=7/3,\quad E_V=2 .
$$
For either word the shift $q$ requires a matching word with $E+q$
zeros and $1\le 3^qD<2^{E+q}$. This excludes $q\ge2$ on both
branches and all negative shifts on $V$. On $U$ only $-1,-2$
remain to check. Put $b=2/3$.

* For $-1$ four zeros would give
  $1+2b^i+4b^j+8b^k=7$ with $0\le i\le j\le k$.
  The case $k=0$ fails. For $k>0$, multiplying by $3^k$
  and reducing modulo three forces $j=k>i$. Indeed the
  possible sums of the coefficients at exponent $k$ are
  $8,12,14$. Hence $2b^i+12b^k=6$. For $k=1$ the left side
  is too large. At $k=2$ the required $b^i=1/3$ is impossible.
  For $k\ge3$ the left side is at most $2+12b^3<6$.
* For $-2$ three zeros give $b^i+2b^j=2/3$, $0\le i\le j$.
  At $j\le1$ the left side is too large. At $j>1$ reduction
  modulo three after multiplying by $3^j$ forces $i=j$.
  Then $b^j=2/9$, impossible.

Appending the penultimate zero does not introduce any shift.
If the preceding bit was one, the numerator over $2^l$ at
length $l$ is $2^{l-1}$ modulo three. A matching final odd
branch at length $l+1$ would require that numerator to equal
$2^l$ modulo three. For $U$ at $n=0$, its numerator $-1$
also differs from $2^6$ modulo three. Thus every matching
word there ends with zero, and cancellation gives the claim.

At the final state any matching word must end with zero or one.
The two inverse affine images are exactly the two penultimate
states already classified. Counting ones gives the exact final
sets $\{-2,-1,0,1\}$ on $W_n$ and $\{0,1,2,3\}$ on $V_n$.
Both words have at most six zeros. Hence (2) applies once
$a\ge24$. The only new shifts after $a+2$ appear at the
last date. Apart from the negligible tail of family zero
with $i>a$, the masses at that date are therefore
$$
 \Pr((A_0\cup A_1)^c),\qquad
 \Pr((A_2\cup A_3)\setminus(A_0\cup A_1)),
$$
respectively. By L13914 the first exceeds $.84793$.
The second is estimated below.

## A pointwise restriction at any date

For any odd unit $v>1$ with $a=v_2(v+1)\ge2$ and actual
continuation $W_n$ after the initial $a$ ones, the unit
$y=(v+1)/4-1$ is positive and satisfies
$$
           T^{a+n+6}y=T^{a+n+8}v .
$$
Indeed $v\ne3$, $y\equiv v\bmod3$, and after $a-2$ ones
from $y$ the word $V_n$ gives the same endpoint by the
affine equality above. The integer output forces the whole
word, including when $a=2$. This argument needs neither
$a\ge24$ nor a distribution hypothesis. If $d>1$ were a least
nonconverging unit, every odd visit $v$ on its orbit below
$4d+3$ must avoid this entire family whenever $a\ge2$.
The inequality uses $y=(v-3)/4<d$.

## Exact bounds for the second mass

The [[theory/g2_divergence/L13915_first_meetings_after_prescribed_words/evidence/_index|finite calculation]]
uses two disjoint ternary classes. Each word is read **backwards from the
cut**, with one meaning the odd parent. The cut and source are
evaluated at the displayed residue representative.

| $q,g,c$ | Residue | Modulus | Cut | Word | Source |
| --- | ---: | ---: | ---: | --- | ---: |
| $2,0,-1$ | 8995 | 531441 | 35983 | 000110111111111 | 6655 |
| $3,2,-3$ | 995413 | 1594323 | 31853245 | 01101111111111 | 982015 |

With $l$ odd inversions the modulus is $3^{l+1}$. Changing the
representative by this modulus adds $3\cdot2^{b+q+g}$ to the
source, preserving integrality and its unit condition. The strict
stopping comparison first holds at the last bit of each word.
For the second cut, $-3$ goes through $-4,-2,-1$ so $i=1$.
In the two classes the old families together cost at most
$.057450$ and $.134309$, respectively. Their complements
weighted by $27$ divided by the corresponding moduli give more
than $.00006254$ in total. The sum of the full family upper
bounds for $q=2,3$ is below $.003116$. These rational bounds
use L13914, Finite upper and lower bounds, with signed
first hits through $g=11$ and reverse words through length 36.
Conditional on a class modulo $3^r$, charge a
compatible unit stop with $l\ge r$ the mass $2\cdot3^{r-1-l}$.
A compatible unit stop with $l<r$ would give the trivial upper
bound one. Unfinished prefixes at depth 36 cost at most their
full weight $2\cdot3^{r-1}4^{-H}3^l/4^{36}$.
For $g>11$ a stop needs at least $r$ odd inversions since
$3^r<2^{r+11}$ for $r=3,12,13$. Through those $r$ inversions
a word fixes one offset class modulo $3^r$, hence at most
$2^{g-1}/3^r+1$ odd offsets in $(-2^g,0)$.
At offset level $g$ the shift $q$ increases the stopping exponent
to $g+q$. The number of possible offsets in any one residue
class is unchanged, so the omitted-level tail acquires the
factor $4^{-q}$. Thus the full tail is bounded by
$$
 4^{-q}\left(\frac{1}{3\cdot2^{11}}+
                    \frac{2\cdot3^{r-1}}{3\cdot4^{11}}\right).
$$
