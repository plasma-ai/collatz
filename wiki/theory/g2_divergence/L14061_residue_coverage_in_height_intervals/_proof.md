---
name: theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof
desc: |
  Count survivors and test visits at stopping times.
tags: []
sources: []
created: 2026-12-17T15:10:16Z
updated: 2026-12-17T15:10:16Z
---

# theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof

[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|..]]

***

## The shared sample estimate

Theorem 2 (2a) of [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178)
gives the order of the full sample. Its proof in §4 also gives the
order of the smaller sample. No site through the even mark is shared
by the least ancestor. The next odd site after the halvings is below
that ancestor. For a self-contained derivation we use odd marks as
in *Collatz orbits and residue coverage*, pp. 3 to 6, retaining ballot
factors on incoming paths as well as the sampled prefix. The word estimate applies both to intervals chosen after
observing the visits and to the variation statistic of
*How much must a Collatz path deviate?*

On positive integers put $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$
for odd $x$. Write $x_i=T^i(x)$ and $w_i=x_i\bmod 2$. A site on this
path is shared if it equals $T^j(y)$ for some positive $y<x$ and
**any** $j\ge0$. Let $H(x)$ be the first shared index, or infinity.
For positive integers $n$ let

$$
S_n=\{1<x\le 2^n n^{512}:H(x)>n\}.
$$

Let $E_n$ be the subset on which the first shared odd site exists and
is the first odd site below $x$. Take either sample uniformly over starts.
Put

$$
\ell=\log_2 3,\qquad a=1/\ell=\log_3 2,\qquad b=1-a,\qquad
h=-a\log_2 a-b\log_2 b,\qquad \lambda=-\log_2 b,\qquad \chi=\lambda-h.
$$

Let $\Pr_a$ be the law of independent bits with probability $a$ of one.
For all sufficiently large $n$,

$$
|S_n|\ge |E_n|\ge 2^{hn},\qquad
\Pr_{\rm sample}\big((w_0,\ldots,w_{n-1})\in D\big)
\le n^2 2^{-hn}+2^\chi n^{512}\Pr_a(D)                         \tag{1}
$$

for every set $D$ of length-$n$ words. In particular, an event smaller
than every inverse power under $\Pr_a$ stays so in both samples.

The following rough bounds suffice. Comparing integer powers gives
$19/12<\ell<8/5$, so $a>5/8$, $\lambda>\log_2(8/3)>7/5$ and
$4\ell/(\ell-1)<11$. Binary entropy has value one and derivative zero
at $1/2$, with second derivative $-1/(u(1-u)\ln2)\le-4/\ln2$.
Thus $1-h\ge2(a-1/2)^2/\ln2>1/24$ since $\ln2<3/4$.
In particular $\chi>0$.

## Words, lifts and gains

For a length-$t$ word $w$ with $j$ ones write $z(w)=\ell j-t$ and
$w_{<i}$ for the prefix of length $i$. Its probability is
$a^j b^{t-j}=2^{-ht+\chi z(w)}$. Thus at most $2^{ht-\chi s}$ words
have $z(w)\ge s$. Direct iteration on a realizing start $u$ gives

$$
T^t(u)=2^{z(w)}(u+c_w),\qquad
c_w=\frac13\sum_{i:w_i=1}2^{-z(w_{<i})}.
$$

Each word specifies exactly one class of starts modulo $2^t$. Indeed,
the empty word imposes no condition. Adding $2^t$ to a start preserves
the first $t$ bits and adds $3^j$ to the next state, by iterating the
difference at each step. This odd difference separates the two lifts
for the next bit, proving the assertion by induction. The endpoints
therefore fill one class modulo $3^j$ above some threshold.

The gain $2^{z(w)}$ and the actual ratio are related by

$$
\frac{T^t(u)}u=2^{z(w)}
\prod_{i:w_i=1}\left(1+\frac1{3T^i(u)}\right).
\tag{2}
$$

If every input is at least $u$, the product is at most $\exp(j/(3u))$.

## The ballot estimate

For the independent bias $a$, let $Z_i=\ell J_i-i$.
For either this centered walk or its negative the probability of
staying above $-u$ through $t$ is $O((1+u)/\sqrt{t+1})$ for $u\ge0$.
For $u\le\sqrt t$ stop on leaving $[-u,\sqrt t]$. The chance of
leaving at the top is at most $(u+1)/\sqrt t$ by the martingale
identity. The expected exit duration is $O((1+u)\sqrt t)$ by
the second moment identity, since the overshoots are at most one.
Stopping first at a bounded time justifies the identities, using
bounded stopped position and monotone convergence for duration.
Markov bounds the chance of no exit. The other $u$ are immediate.

For a fixed possible terminal height $z\ge-u$, survival with this
terminal value thus has probability at most
$$
           C(1+u)(1+u+z)(1+t)^{-3/2}.                            \tag{2a}
$$
Require survival on the first third and from height $z$ on the
reversed final third. These events use independent increments.
On the middle third a prescribed binomial atom costs
$O((1+t)^{-1/2})$. The bound counts **one value**, with successive
possible values spaced by $\ell$. Each word at that value has
mass $2^{-ht+\chi z}$.

## Many words without a large competing gain

Fix a large integer $m$, take $r=\lceil am\rceil$ and write
$z_*=\ell r-m\in(0,\ell)$, using irrationality of $\ell$ by unique
factorization. Among words of length $m$ with $r$ ones there are
$\gg 2^{hm}m^{-3/2}$ with all prefix heights nonnegative. To see the
count, the binomial number of ones has mean $am$ and variance $mab$.
At least $3/4$ of its mass lies within $\sqrt m$ of its mean by the
variance bound. Its largest atom is therefore $\gg m^{-1/2}$.
The ratio of consecutive atoms at $k+1,k$ is $(m-k)a/((k+1)b)$,
so a mode is $\lfloor(m+1)a\rfloor$ and the mass at $r$ is within
a constant factor of the maximum. Divide by the common word mass
$2^{-hm+\chi z_*}$. Rotate each such word to start at a minimum
partial sum. Its total height is positive, so even after wrapping
all prefix heights are nonnegative. Each output has at most $m$
preimages. In particular its offset is in $[0,m]$.

Retain only words with $c_w\le C_0$ for a sufficiently large absolute
constant $C_0$. To justify this, bound the expectation of
$\sum_{i<m}2^{-Z_i}$ on the event of nonnegative prefixes and terminal
height $z_*$ without normalizing.
At a cut with height $s\ge0$, apply (2a) first with floor zero,
then to the remaining increments with floor $-s$ and endpoint
$z_*-s$. The bound is
$$
 \ll\sum_{i<m}\sum_{s\ge0}
 \frac{2^{-s}(1+s)^2}{(1+i)^{3/2}(1+m-i)^{3/2}}
 \ll m^{-3/2},
$$
where $s$ ranges over possible values. The last sum follows by
splitting the times at $m/2$. Since $c_w$ is at most a third of
this path sum and word weights are constant on the event, Markov
retains a fixed positive fraction of the stated lower bound.

## Removing high competing gains

Choose a large fixed integer $d$ after $C_0$. For $1\le j\le r$
discard an original word if its endpoint class agrees modulo
$3^j$ with that of any incoming word with $j$ odds, height
strictly greater than $d$ and all prefix heights at least $-1$.
Only such a prefix constraint is needed at the last exit below.
At fixed $j$ the number of such words is
$$
      \ll (1+d)(1+j)^{-3/2}\,2^{h\ell j-\lambda d}.
$$
Indeed $t\ge j$ and (2a) bounds the count at length $t$ and height
$z=\ell j-t$ by $O((2+z)(1+t)^{-3/2}2^{h\ell j-\lambda z})$.
Sum over $z>d$ in steps of one.

Cut the original word just before the first of its last $j$ ones.
Its prefix of length $i$ has height $s=\ell(r-j)-i\ge0$ and
there are $O((1+s)(1+i)^{-3/2}2^{hi-\chi s})$ such prefixes.
The remaining offset is at most $2^s C_0$ by the positive offset
sum. The original terminal class reduces to the suffix class
modulo $3^j$. At fixed $i,j$ the suffix gain is fixed. Two
suffixes with that same class can be lifted to a common large
endpoint. Their offsets then differ by an integer, and equal
offsets would force equal starting integers and equal words.
Thus at most $1+2^s C_0$ occur. Multiply the three bounds using
$i+\ell j=m+z_*-s$. The loss relative to $2^{hm}$ is at most
$$
 O_{C_0}\left((1+d)2^{-\lambda d}
 \sum_{i,j:s\ge0}
 \frac{(1+s)2^{-(\lambda-1)s}}{(1+i)^{3/2}(1+j)^{3/2}}\right)
 \ll_{C_0} (1+d)2^{-\lambda d} m^{-3/2}.
$$
For $s>m/2$ the numerator is exponentially small. Otherwise
$i$ or $j$ is at least a fixed positive multiple of $m$.
Extract that denominator, sum the numerator over the corresponding
index using unit or $\ell$ spacing, and sum the other denominator.
This handles also the region where $i+\ell j<m$.
Taking $d$ large retains $\gg2^{hm}m^{-3/2}$ words.

## Marks and unrestricted visitors

Take $l=\lceil(d+3)/(\ell-1)\rceil$, choose a sufficiently large
fixed integer $g$ after $d,l$, and set
$$
 m=n+g+4,\quad B=\lfloor512\log_2 n\rfloor-2g-6,\quad
 M=2^{m+B},\quad V=2^g.
$$
For large $n$ we have $2VM\le2^n n^{512}$.

For each retained word take all starts $b_0\in[VM,2VM)$ satisfying
$3^l\mid b_0+1$ and $\nu_2(3v+1)=g+5$ at $v=T^m(b_0)$.
The starts in its binary class correspond to $2^{B+g}$ consecutive
lift parameters. Increasing this parameter by one adds $2^m$ to
$b_0$ and $3^r$ to $v$. The first condition fixes one residue modulo
$3^l$. The second says $3v+1\equiv 2^{g+5}\pmod{2^{g+6}}$, fixing
one residue modulo $2^{g+6}$. The moduli are coprime.

The lift count per word is at least
$\lfloor2^{B-6}/3^l\rfloor$. At a fixed mark, the starts lie in an
interval of length $C_0$ by the common gain and offset bound.
Each start determines its word. Thus, writing $\rho=2^{h-1}$,
with a constant independent of $g$,
$$
   \#\{\text{marks}\}\gg_{C_0,d} M\rho^m m^{-3/2}. \tag{3}
$$
Since $1<2^{z_*}<3$ and the offset is bounded, each mark lies
in $[VM,7VM)$. Its next odd site $(3v+1)/2^{g+5}$ is below $M$.

For any visitor from $[1,M]$ take its last $w\le M$ before the
mark. Then $w>(2M-1)/3$ and every later state up to the mark
exceeds $M$. Over the first $\min(t,m+B)$ steps of the remaining
duration $t$, the product correction is at most
$\exp((m+B)/(3w))$. Thus all these prefix heights are at least
$-1$ for large $n$. If the total odd count $j\le r$, the product
bound over the full duration follows with $r$ in place of $m+B$.
The terminal height is then greater than $d$, impossible by the
class exclusions. In particular $j>r$ even for long visits.

For $t<m+B$ the terminal height is at least $z_0=\max(m-t,g-1)$
and $t\ge j>r\ge am$. Apply (2a) with floor $-1$ and sum the heights
with the word weights removed. Counting all $M/2^t$ lifts, the
total cost is at most
$$
 \ll M m^{-3/2}\sum_{t<m+B}\rho^t(2+z_0)2^{-\chi z_0}
 \ll M m^{-3/2}\rho^m(1+g)2^{-(\lambda-1)g}.
$$
The sum is geometric on both sides of $m-g+1$ up to the linear
factor. Choose $g$ large. For $t\ge m+B$ the first $m+B$ steps
cost $O(M\rho^{m+B}(m+B)^{-3/2})$ by (2a) summed over all
terminal heights above $-1$. Each $w$ supplies at most one
mark before returning to $[1,M]$. This cost is negligible.

## From a retained mark to a member of the smaller sample

For each remaining mark choose the least positive $x$ ever reaching
it. Then $x>M$, and $x$ is odd since an even $x$ would have the
smaller successor $x/2$ before reaching the odd mark. If $b_0$ is
any of its constructed starts, the integer

$$
u=2^l(b_0+1)/3^l-1
$$

is positive for large $m$. For $0\le i\le l$, the values
$2^{l-i}3^i(b_0+1)/3^l-1$ start at $u$ and end at $b_0$.
The first $l$ are odd and the shortcut sends each to the next.
Hence $x\le u<b_0/(4\cdot2^d)$ since $(2/3)^l\le1/(8\cdot2^d)$.

Take the first arrival from $x$ to $v$. Every site through it is
at least $x$, and a smaller visitor at any such site would also
reach $v$. If there were at most $r$ odd inputs, every prefix height would be
at least $-1$ by (2) with start $x$. Thus the class exclusion and
$v\ge b_0$ would imply
$v/x\le 2^d\exp(r/(3x))<4\cdot2^d$, impossible. Thus the duration $t$
satisfies $2^{m-t}<v/x<7V$, giving $t>m-g-3$. The next odd site is
below $M<x$ and is itself a smaller start. This proves the required
first shared odd site property, even if an intermediate even site
is shared. Distinct retained marks give distinct least ancestors.
Otherwise the orbit from their common ancestor would reach the later
mark from $[1,M]$ after the earlier mark.

We have $m-g-3>n$ and $2VM\le 2^n n^{512}$. Thus all these
starts belong to $E_n$. Since $d,g$ are fixed, the retained
count in (3) has lower bound a constant times
$2^{hn}n^{512-3/2}$.

## Transfer of word estimates

In either sample $x_i\ge x$ through $n$, since any smaller site would
be shared. Discard $x\le n^2$ at cost at most $n^2 2^{-hn}$. For every
remaining start and $i\le n$, (2) gives

$$
0\le\log_2(x_i/x)-z(w_{<i})\le n/(3x\ln2).
$$

In particular $z(w_{<n})\ge-1$. Every such word has independent
mass at least $2^{-hn-\chi}$, and at most $n^{512}$ starts in the
size range can realize it. Thus the number of remaining starts in
$D$ is at most $n^{512}2^{hn+\chi}\Pr_a(D)$. Dividing by the sample
size proves (1). One may take $D$ to be a union of word events.
If $\Pr_a(D)=o(n^{-A-512})$, the sample probability is $o(n^{-A})$
for any fixed $A>0$. No independence under survivor sampling is used.

## Terminal and maximal heights

For $x>n^2$ the first $n$ heights stay above $-1$. Summing (2a)
with $u=1$ against $2^{hn-\chi z}$ and multiplying by $n^{512}$
gives $O(2^{hn}n^{512-3/2})$, the matching upper bound for $S_n$.
The terminal tail above $z\ge K$ costs a further factor
$O((K+2)2^{-\chi K})$ for fixed $K\ge0$ in upper limit.

For a fixed terminal $z\ge-1$, replace first-third survival in
(2a) by the event of reaching $K\sqrt n$ before falling below $-1$
during the first half. The stopped walk bounds its probability
by $O(1/(K\sqrt n))$. Use a reversed final quarter and a free
quarter for the other factors. Treat a second-half maximum by
reversal with distance $K\sqrt n-z$, valid for $z\le K\sqrt n/2$.
Larger $z$ are negligible by the terminal tail. After summing
and using the full lower bound after (3), the maximum tail is $O(1/K)$ for fixed $K\ge1$
in upper limit. Product correction changes the normalized height
by $o(1)$ outside the negligible small starts.

For the opposite tail take $H=\epsilon\sqrt n$ with $0<\epsilon\le1$.
Require the walk to stay in $[-1,H]$. Reserve the first and reversed
last quarters for survival, and one middle quarter for an exact atom.
In the other quarter every disjoint block of length
$\lceil C_1(H+2)^2\rceil$ must have increment of absolute value
at most $H+1$. The largest binomial atom bound makes the probability
of each such restriction at most $1/2$ for $C_1$ large. Independence
gives a further factor $O(\exp(-c n/(H+2)^2))$ in (2a). Summing over
$z$ as above gives an upper limit $O(\exp(-c'/\epsilon^2))$ for
confinement of the actual log heights below $H$, since the correction
in (2) is nonnegative.

## Events on interior bits

For a word event $D$ the same count gives
$$
 \Pr_{\rm sample}(D,x>n^2)
 \ll n^{3/2}\sum_{v\ge-1}2^{-\chi v}
       \Pr_a(D,\min_{i\le n}Z_i\ge-1,Z_n=v),                   \tag{3a}
$$
summing over possible terminal heights. In particular if $D$ depends
only on dates in $[\delta n,(1-\delta)n)$ for fixed $0<\delta<1/2$,
then the left side is $O_\delta(\Pr_a(D))$. Require forward and
reversed survival on the first and last $\lfloor\delta n/3\rfloor$
increments respectively. Use the same number of free increments
just after the first block to impose the terminal atom. The cost
besides $\Pr_a(D)$ is $O_\delta((2+v)n^{-3/2})$, since the atom
bound is uniform in the value required after exposing all other
increments. This also works for a free set of that size anywhere
outside the initial and final blocks, with the remaining bits
available to the event.

### A prescribed block at any position

Fix a word $w$ in positions $[i,i+k)$, put $q=n-i-k$ and $z=z(w)$.
Write $p(w)=2^{-hk+\chi z}$. If $q\ge n/3$, then
$$
 \Pr_{\rm sample}(w\text{ at }i,x>n^2)
        \ll p(w)(1+z_+/\sqrt{1+i}).
$$
Indeed if the independent path reaches $y$ at $i$ above the floor,
the suffix after the prescribed block must start at $y+z\ge-1$.
At terminal value $v$ its weight is at most
$O((2+y+z)(2+v)n^{-3/2})$ by (2a). On survival to $i$ the
unnormalized first moment of $2+y$ is at most two, by stopping the
martingale $2+Z$ at the first passage below $-1$ or at $i$.
The stopped value is nonnegative. Survival itself costs
$O((1+i)^{-1/2})$. Use (3a) and sum over $v$.

If $i\ge n/3$ reverse the whole calculation at fixed $v$, starting
at $v$ with negated increments and finishing at zero. The specified
reversed block has probability $p(w)$ under that law, and its
increment is $-z$. The stopped moment is bounded by $2+v$.
Summation gives $O(p(w)(1+(-z)_+/\sqrt{1+q}))$.

If $k\le n/3$ and both margins are at least $c k$ for fixed $c>0$,
sum the appropriate bound over words in any event on this block.
Since $\mathbb E_a Z_k^2=O(k)$, Cauchy gives
$$
       \Pr_{\rm sample}(D,x>n^2)\ll_c\Pr_a(D)^{1/2}.           \tag{3b}
$$

### Overlapping copies

Inside a prescribed interval of $r\to\infty$ consecutive bits,
a prescribed $k$-word with $k=O(\log r)$ has expected count on
$x>n^2$ at most $O(p(w)(r+k\sqrt r))$. Sum the two position
bounds, using $|z|\le k$ and the sum of the reciprocal square
roots of the margins.

Let $w_k$ be the prescribed tape prefix and $I(k)=-\log_2 p(w_k)$.
For fixed large $u$ use the first $k$ with
$I(k)\ge\log_2(r/R)+u$. This has length $O(\log r)$. Markov
gives upper tail $O(2^{-u})$ for the probability of at least $R$
copies, plus the negligible probability of small starts.

For the other tail take the first $k$ with
$I(k)\ge\log_2(r/R)-u$, unless this target is nonpositive.
Then $rp(w_k)\ge b2^uR$. Count copies inside the central
$\lfloor r/4\rfloor$ bits of the prescribed interval. Under
$\Pr_a$ their mean is comparable to $rp(w_k)$, exceeding $2R$
for large $u$. The variance is $O(rp(w_k))$. Disjoint occurrences
are independent. For shifts $1\le j<k$ the joint probability is
at most $p(w_k)a^j$ by the $j$ fresh bits. Chebyshev and (3b)
on this central block give lower tail $O((2^u R)^{-1/2})$
apart from small starts. This proves the claimed tightness,
including $R=1$.

## Least probability of a unit

Write $\ell=\log_2 3$, $a=1/\ell$, $b=1-a$ and $\lambda=-\log_2 b$.
First use independent bits of mean $a$ on the integers. At date zero
let $G_1<\cdots<G_k$ be the distances to the preceding ones, starting
with the nearest. With $G_0=0$ the gaps $g_i=G_i-G_{i-1}$ are independent
with probabilities $a b^{g_i-1}$. Iterating the shortcut from the
oldest one gives the site at zero modulo $3^k$ as
$$
                 Y_k=\sum_{i=1}^k 3^{i-1}2^{-G_i}\pmod{3^k}.
$$
Indeed the initial state has coefficient $3^k2^{-G_k}$, and the
addition at $-G_i$ undergoes $G_i$ halvings and $i-1$ later triplings.
In particular $Y_k$ is a unit.

Let $m_k$ be the minimum of $\Pr_a(Y_k=y)$ over units modulo $3^k$.
For an odd positive representative $y$, the equality of residues is
equivalent to the success of $k$ successive inverse steps
$v\mapsto(2^{g_i}v-1)/3$ from $y$. Reduction modulo three admits
the first step, whose result is positive odd. Multiplying the congruence
by $2^{g_1}$, subtracting one and dividing by three gives the remaining
test. This also proves the converse. Requiring the final predecessor
to be prime to three depends only on $y$ modulo $3^{k+1}$.

Let $u_k$ be the minimum probability of this strengthened test over
unit lifts modulo $3^{k+1}$. For a fixed lift, increasing $g_k$ by two
sends each admitted word with final predecessor $v$ divisible by three
injectively to one ending at $4v+1$, with weight multiplied by $b^2$.
Thus
$$
       \frac{b^2}{1+b^2}m_k\le u_k\le m_k,\qquad
       u_{k+j}\ge u_k u_j .
$$
For the last inequality require a unit after $k$ steps and use the
independent next $j$ gaps from that unit. Both classes modulo three
occur already at $k=1$ by the two gap parities. Hence $u_1>0$ and
supermultiplicativity gives a finite limit
$\tau=\lim_k -k^{-1}\log_2 m_k$.

The $k$ bits starting at zero specify the site modulo $2^k$
bijectively by parity lifting. The odd classes correspond to words
starting in one. Since $a>b$, the least probable such word has
$k-1$ following zeros. These bits are independent of the strict past.
By the Chinese remainder theorem the least probability of a unit
modulo $6^k$ is therefore
$$
      \omega_k=a b^{k-1}m_k=2^{-k/c_*+o(k)},\qquad
      c_*=(\lambda+\tau)^{-1}.
$$

## Reduction to finitely many word tests

Call a probability negligible if it is $o(n^{-A})$ for every fixed
$A>0$. We prove all the word estimates under $\Pr_a$ and apply (1)
to their combined exception. In either sample discard $x\le n^2$
at negligible cost by (1). Write $w_i=x_i\bmod 2$ for the bits and put
$H_t=\log_2(x_t/x)$ and $Z_t=\ell\sum_{0\le i<t}w_i-t$ on the
length-$n$ word. All $x_i\ge x$
through $n$, so multiplication of the odd step corrections gives
$$
 0\le H_t-Z_t\le \frac{n}{3x\ln2}=O(1/n)\qquad(0\le t\le n).
$$

Set $L=\lceil(\log_2 n)^2\rceil$. At depth $k\asymp\log n$ a window
$[i-L,i+k)$ certifies a unit if the first $L$ bits contain at least
$k$ ones and the preceding formulas give that unit at $i$. The test
is exact for every realizing integer when there are enough ones.
At fixed $i$ the deficiency probability is $\exp(-\Omega(L))$ by
the binomial tail bound, so each unit has certification probability
at least $\omega_k/2$ for large $n$. The probability of a family is at
most its two-sided probability. We may exclude deficient complete
pasts at all dates and depths used below by a union bound.

For a visited $I$ of width at least one, clip to $[-n-1,n+1]$
and round the ends inward to multiples of $1/16$, obtaining a closed
interval $J$. The heights lie in $[-n,n]$ by the step ratios, so
the clipped width is at least one and $|J|\ge7/8$. There are
$O(n^2)$ choices of $J$. Count
$$
 R=R(J)=\#\{0\le t<n:\operatorname{dist}(Z_t,J)\le L+2\}.
$$
Every actual visit is counted, as is its window start $i-L$ when
the window fits, since $Z$ moves by at most one per step. Every
$Z_i$ at least $0.1$ inside $J$ gives an actual visit for every
original interval producing $J$, regardless of endpoint conventions.

Fix $0<\eta<c_*$. For each power of two $m$ in $[n^\delta/2,n]$
test the implications below for $m\le R<2m$. Put
$$
 k_-=\lfloor(c_*-\eta)\log_2 m\rfloor,\qquad
 k_+=\lceil(c_*+\eta)\log_2 m\rceil .
$$
Uniformly these depths are of order $\log n$, and for some fixed
$\epsilon>0$ we have $\omega_{k_-}\ge m^{-1+\epsilon}$ and
$\omega_{k_+}\le m^{-1-\epsilon}$. Fix $J,m$ before reading the bits.
Whether $t$ is counted is known from the bits strictly before $t$.
At any stopping time for that filtration the remaining bits are fresh,
as follows by summing over its possible values. We never condition
on the final value of $R$.

## Lower bound and visit count

Put $B=L^2+2+L+k_+$. Start a trial at the first counted $t\le n-B$,
then search again from $t+B$. These are stopping times. If $R\ge m$,
at least $M=\lfloor m/(2B)\rfloor$ trials fit for large $n$, since
each trial skips at most $B$ counted dates and fewer than $B$ remain
at the end.

At a start $t$ choose a length $0.65$ subinterval of $J$ trimmed by
$0.1$ at each end, as close to $Z_t$ as possible. It fits since
$7/8-0.2>0.65$. Choose $r\in\{0,1,2\}$ and an integer $j$ with
$$
         Z_t-(L^2+r+L)+\ell j
$$
in that subinterval. The three shifts $0,-1,-2$ modulo $\ell$ have
gaps $\ell-1,\ell-1,2-\ell$, all below $0.65$. Make these choices
from the past alone, breaking ties deterministically. The chosen
height differs from $Z_t$ by $O(L)$ even for arbitrarily wide $J$.

Take $L^2+r$ padding bits, followed by the $L+k_-$ certification
bits. Place the site at $i=t+L^2+r+L$ by requiring $j$ ones before
it from $t$. For any realization of the certification bits, with
$d$ ones among their first $L$, the required padding count satisfies
$$
             j-d=a(L^2+r)+O(L).
$$
The independent binomial padding has probability $\gg 1/L$ at this
count by Stirling's formula, uniformly within this fixed multiple of
its standard deviation. Consequently placement alone has conditional
probability at least $p=c/L$, and placement with certification of
any specified unit has probability at least $p \omega_{k_-}/2$ for some
absolute $c>0$.

Fill missing trials among the first $M$ with automatic successes
at time $n$. Previous outcomes are known by the next start. Iterating
the conditional bounds gives failure to place a given target with
probability at most $\exp(-Mp \omega_{k_-}/2)$. For the placement count
$D$, the same iteration gives
$\mathbb E_a e^{-D}\le\exp(-(1-e^{-1})Mp)$, so
$\Pr_a(D<Mp/2)\le\exp(-(1/2-e^{-1})Mp)$. Both errors are negligible.
On $m\le R<2m$ there is no filling, and placements are distinct dates.
Union over the at most $6^{k_-}$ targets gives simultaneously
$$
                 K(I)\ge k_-,\qquad m/(BL)\ll V(I)<2m
$$
for every corresponding $I$, outside a negligible word exception.

## Upper bound in the same interval

At $k=k_+$ pair a ternary class of mass $m_k$ with every binary
word beginning in one and having exactly five further ones.
These $\binom{k-1}{5}$ units have total certification probability
at most $q=\binom{k-1}{5}(a/b)^5\omega_k$. Every unit lifts to
all greater depths. Coverage at depth at least $k$ therefore lets
us choose one witnessing date per family member. These dates are
distinct. Discard witnesses with $i<L$ or $i>n-k$, losing at most
$L+k-1$ dates. Outside the deficient-past exception each remaining
witness certifies its member. Taking the earliest window and skipping all
overlapping later ones repeatedly costs at most $L+k$ dates per
selection. This leaves at least $s=\lfloor\log_2 n\rfloor$ disjoint
windows for large $n$, since $k\asymp\log n$ and $L=O(\log^2 n)$.

Rank the window starts among **all** counted dates for $J$.
For fixed increasing ranks, the event that the last prescribed start
occurs at $t$, fits, follows all earlier windows disjointly, and that
the earlier windows are disjoint and successful is known before bit
$t$. Its fresh window succeeds with probability at most $q$.
Sum over $t$, then drop the requirement of this last start. Iteration
bounds the probability of $s$ disjoint successful windows at these
ranks by $q^s$. The only use of $R<2m$ is to cap the ranks for the
union bound. The resulting probability is at most
$$
          (2m q)^s\le\exp(-\Omega_{\delta,\eta}((\ln n)^2)).
$$
Thus $K(I)<k_+$ outside another negligible word exception.

Take the union over the grid intervals and dyadic bins. Any $I$ in
the supremum has $R\ge V(I)\ge n^\delta$ and therefore falls into
one of the tested bins. Uniformly $\log_2 V(I)=\log_2 m+O(\log\log n)$.
The two depth bounds give the first limit by (1) and arbitrary $\eta$.

## Best width

Take $W=n^u$ for fixed $0\le u\le1/2$ and use half-open grid cells.

Under $\Pr_a$ the centered walk $Z_t$ has maximum absolute value
$O(\sqrt n\ln n)$ outside a negligible event by the bounded increment
tail bound and a union over $t$. For a fixed unit interval, from
any stopping time the expected number of remaining visits is at most
$C\sqrt n$. Indeed after $j$ more steps the binomial count has at
most one value putting $Z$ in the interval since $\ell>1$, with
mass $O((1+j)^{-1/2})$ by Stirling's formula. Restart just after
each group of $\lceil2C\sqrt n\rceil$ visits. Markov's inequality
bounds the conditional probability of completing another group by
$1/2$. Taking $\lceil(\ln n)^2\rceil$ groups and a union over the
$O(n)$ integer unit cells gives a simultaneous $O(\sqrt n\ln^2 n)$
bound with negligible error.

By (1) and the height correction, every width-$W$ interval therefore
has $O(n^{1/2+u}\ln^2 n)$ visits, since its enlargement by one on
either side meets $O(W)$ unit cells. The height range meets only
$O(1+\sqrt n\ln n/W)$ half-open grid cells of width $W$, so one has
$\gg n^{1/2+u}/\ln n$ visits. Choose
$0<\delta<\min(1/2+u,(1/2+u)c_*)$. The simultaneous law gives the
lower bound on that grid cell and the upper bound on every interval
with at least $n^\delta$ visits. For smaller counts, coverage at
$k\ge1$ needs at least $6^k/3$ dates, giving
$k\le(\delta\log_2 n+\log_2 3)/\log_2 6$. This proves both width
limits. These sample laws allow exceptional fixed starts.

## Evaluation of the constant under L13848

Let $s_*>1$ solve
$$
   g(s_*)=\ell,\qquad g(s)=s\log_2 s-(s-1)\log_2(s-1).
$$
The function increases from zero to infinity and $g(\ell)<\ell$
since the binary entropy at $1/\ell$ is strictly below one.
By [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
(2), assuming the finite-place rational Subspace Theorem, every
positive odd target prime to three admits an arrival from a positive
odd source in $k$ odd returns of total duration at most
$(s_*+o(1))k$, uniformly in the target. Choose an odd representative
of each ternary unit class and read the gaps backwards. One such
word contributes at least $a^k b^{(s_*-1+o(1))k}$ to that class.

Conversely fix $\ell<s<s_*$. There are
$\binom{\lfloor sk\rfloor}{k}=2^{kg(s)+o(k)}=o(3^k)$ gap lists
of duration at most $sk$, by choosing the partial sums. Thus
$(2/3-o(1))3^k$ unit classes receive only longer words. Their total
mass is at most the duration tail with terms
$\binom{d-1}{k-1}a^k b^{d-k}$ for $d>sk$. Consecutive ratios
$bd/(d-k+1)$ are bounded above by $bs/(s-1)+o(1)<1$ since $s>1/a$.
Divide the resulting geometric bound by the number of these classes
and use Stirling's formula to get
$$
              m_k\le 2^{k(g(s)-\ell+o(1))}a^k b^{(s-1)k}.
$$
Letting $s$ increase to $s_*$ and combining the bounds gives
$$
 \tau=-\log_2 a-(s_*-1)\log_2 b,\qquad
 c_*=\frac{1}{-\log_2 a-s_*\log_2 b}.
$$
For a numerical enclosure use $z=(x-1)/(x+1)$ and
$$
 \left|\ln x-2\sum_{j=0}^{50}\frac{z^{2j+1}}{2j+1}\right|
 \le \frac{2|z|^{103}}{103(1-z^2)}.
$$
Applying this to $\ln2/\ln3$ and bracketing the root by the sign
of $s\ln s-(s-1)\ln(s-1)-\ln3$ gives
$0.63092975357145<a<0.63092975357146$ and
$1.64179412077247<s_*<1.64179412077249$. Using the extreme values
of $a,b,s_*$ separately in $\ln2/(-\ln a-s_*\ln b)$ gives
$0.3305345569888<c_*<0.3305345569889$.

## Upward variation

For a word let $P_n$ be the maximum over disjoint half-open intervals
$I\subset[0,n)$ with integer endpoints of the sum of
$(\sum_{i\in I}(w_i-a)-1)_+$, where $r_+=\max(r,0)$. Changing one
bit changes each candidate sum by at most one, hence also the maximum.
Under $\Pr_a$ expose the bits in order and take the conditional means
of $P_n$. Each centered increment given the past has range of length
at most one by coupling the remaining bits identically. Its conditional
log moment generating function has value and derivative zero at zero
and second derivative at most $1/4$ everywhere, since the second
derivative is a variance under exponential reweighting and the squared
distance to the range midpoint is at most $1/4$. Iterating this bound
gives a moment generating function at most $\exp(n\theta^2/8)$ for
the centered sum. Applying the exponential tail bound with
$\theta=\pm4u/n$ gives

$$
\Pr_a(|P_n-\mathbb E_a P_n|\ge u)\le2e^{-2u^2/n}.
$$

At $u=20\sqrt{n\ln n}$ this is $2n^{-800}$. The corresponding bound
in **each** sample is

$$
n^2 2^{-hn}+2^{1+\chi}n^{-288}.                                  \tag{4}
$$

For the stationary centering, start a buffer at $s_0=0$. At step $i$
clip $s_i+w_i-a$ to $[0,1]$ to get $s_{i+1}$. Count the excess above
one as overflow and the deficit below zero as refill. Summing the
balance over an interval bounds its score by its overflow. Between
successive positive refills, take the interval from just after the
preceding refill (or time zero) through the last positive overflow,
if any. Include the final group after the last refill. Each chosen
interval starts with buffer zero and ends with one, with no refill,
so these intervals realize all overflow. Its sum equals $P_n$.

Two zeros reset every initial buffer because $2a>1$. In a two-sided
independent sequence such a pair occurs in the past almost surely
by testing disjoint pairs. Starting after the last reset therefore
defines a stationary buffer. Write $\mu$ for its mean one-step overflow.
Couple it to the zero-start buffer with the same future bits. The
stationary buffer stays weakly larger, so its overflow is at least
as large and its refill at most as large. By balance, its cumulative
extra overflow is bounded by the initial buffer difference, at most
one. Thus $0\le n\mu-\mathbb E_a P_n\le1$. For the exact threshold
$20\sqrt{n\ln n}$ around $n\mu$, use $u=20\sqrt{n\ln n}-1$ instead.
The second term in (4) gains only a factor
$\exp(80\sqrt{\ln n/n}-2/n)=1+o(1)$.

## Computation of the stationary mean

Let $p_0,p_1$ be the stationary masses at the endpoints. Both
endpoints have the same sole interior successor $h_1$.
From $h_k$ precisely one choice stays inside, namely one if
$h_k<a$ and zero otherwise. The next state is $h_{k+1}$.
Irrationality excludes ties and repeated interior states. Almost
sure reset gives mass $c q_k$ at $h_k$, with $c=ap_0+bp_1$,
since the first $k-1$ steps after entry use $\lceil ak\rceil-1$
ones. Balance at one gives $bp_1=acB$. By normalization,
$c(1+aA+(a-b)aB/b)=a$. Only a one can give positive overflow,
so its mean is $abp_1+ac(D_*-aB)=acD_*$, as claimed.

For each sum the tail after 150 terms is at most $a^{150}/b$,
since $q_k\le a^{k-1}$. For the finite sum determine the ceiling
by comparing $3^j$ with $2^k$, and the condition $h_k>a$ by
comparing $3^{\lceil ak\rceil}$ with $2^{k+1}$. Bound $\ln2,\ln3$
by the first 50 odd terms of the series for twice the inverse
hyperbolic tangent at $1/3,1/2$, respectively. Bound the remaining
terms by the first omitted term divided by one minus the squared
argument. Rounding $a$ outward to 28 decimal places and using
separate lower and upper sums gives the displayed bracket.

## Meetings with prescribed visitors

Use binary logs. For fixed $0\le c<1$ and $d\ge0$ write
$$
 t=\lfloor cn\rfloor,\quad r=\lfloor dn\rfloor,\quad
 \gamma=1-\ell/2,\quad A=\min\{(1-c)h,(1-\gamma d)_+\}.
$$
Let $\Pi$ be the first $t$ parities, $Y=T^{n+r}x$ and
$u=\lceil n/\gamma\rceil$. Use $\mathsf H$ for Shannon entropy.
The size $M_n$ of either sample satisfies
$$
         M_n\asymp n^{512-3/2}2^{hn}.
$$

### Two endpoint entropies

Take any event on starts with probability $p=2^{-o(n)}$ along a
subsequence. We can restrict it to a set $F$ with one prefix
$\pi$ and one block $B+[0,2^n)$, $B$ a nonnegative multiple of
$2^n$, such that
$$
 \log |F|=h(n-t)+o(n),\qquad \Pr(F\mid\Pi=\pi)=2^{-o(n)}.
$$

Indeed, discard $x\le n^2$ and retain only prefixes with
$J_t=at+o(n)$, where $J_t$ counts ones. By (1) and the binomial
tail estimate, for each fixed positive tolerance times $n$ the
tail is exponentially small. Choose the tolerance tending to zero
slowly enough to discard $o(p)$ in total. Each remaining prefix
has independent mass $2^{-ht+o(n)}$, so there are at most
$2^{ht+o(n)}$ of them. Discard prefixes for which the conditional
probability of the retained event is below $p/2$, losing at most
$p/2$. Choose a prefix with the largest retained count, then its
largest block among the at most $n^{512}+1$ blocks. This gives
the lower size bound and the conditional probability bound.

Inside this block write $x=B+s+2^t V$ with $0\le s<2^t$ fixed by
the prefix and $0\le V<2^N$, $N=n-t$. The remaining $N$ bits are
distinct as words across $F$ by parity lifting. Their individual
independent probabilities are at least $2^{-hN-o(n)}$ by dividing
the full word bound $2^{-hn-\chi}$ by the prefix probability.
This proves the upper size bound. On the uniform law on $F$ the
relative entropy of these words from independent bias $a$ is at
most $hN+o(n)-\log |F|=o(N)$.

At the restart,
$$
     T^t x=T^t(B+s)+3^{J_t}V .
$$
The step is supported on three and bounded by $2^{O_c(N)}$.
In L13841 (1) the height parameter is
$D_N=N+\ell J_t=n+o(n)$ and the entropy cap is $hN$.
Use its finite-place rational Subspace Theorem input. At the two
extra durations $r$ and $r+u$ the formula gives
$$
       \mathsf H_F(Y)=An+o(n),\qquad
       \mathsf H_F(T^uY)=o(n).                                 \tag{5}
$$
One can pass to strictly increasing $N$ and fill omitted lengths
by lifting independent words of bias $a$ into a full binary block.

### Unrestricted visitor dates

Fix the list $Z=Z(\pi)$ and write
$\mathcal Y=\bigcup_{i\ge0} T^i Z$. For every finite
$D\subset\mathcal Y$,
$$
                         |D|\le |T^uD|+u|Z|.                   \tag{6}
$$
Enclose $D$ in $\mathcal Y_l=\bigcup_{i=0}^l T^i Z$ for $l$
large enough. Its image contains all but at most the first $u$
levels of $\mathcal Y_l$. Removing the sources outside $D$
costs at most $|\mathcal Y_l|-|D|$ images.

Contact by $n+r$ is equivalent to $Y\in\mathcal Y$ since the
visitor can advance with the sampled path. Suppose $b_0<A$
and the contact probability fails to be exponentially small
uniformly over lists of size at most $2^{b_0 n}$. Choose violating
rules along a subsequence with probability $2^{-o(n)}$ and form
$F$ inside this event. By (6) each fiber of $T^u$ on the support
of $Y$ has at most $1+u|Z|$ points. Consequently
$$
 \mathsf H_F(Y)\le\mathsf H_F(T^uY)+\log(1+u|Z|)
                   \le b_0 n+o(n),
$$
contradicting (5).

### Endpoint probabilities and lists at equal dates

Write $p_\pi(y)=\Pr(Y=y\mid\Pi=\pi)$. For each fixed $\epsilon>0$,
$$
 \Pr\{ |-\log p_\Pi(Y)-An|>\epsilon n\}\le 2^{-\Omega(n)}.       \tag{7}
$$
For the lower tail, at most $2^{(A-\epsilon)n}$ endpoints per
prefix have such large mass. List them as visitors at date zero
and apply the exclusion just proved. If $\epsilon>A$ the tail
is empty. If the upper tail fails the bound, form $F$ inside it.
Every atom of $Y$ on $F$ then has probability at most
$2^{-(A+\epsilon)n}/\Pr(F\mid\Pi=\pi)$, contradicting (5).

For $b_0>A$ choose $0<\epsilon<b_0-A$. For each prefix list the
least sampled start with this prefix for every endpoint of
conditional mass at least $2^{-(A+\epsilon)n}$. By (7) these lists
succeed except with exponentially small probability, with both
clocks at $n+r$.

The size of the sampled prefix class is $2^{h(n-t)+O(\epsilon n)}$
except with exponentially small probability for each sufficiently
small fixed $\epsilon>0$. Indeed take $|J_t-at|\le\epsilon n$
as above. There are at most $2^{ht+O(\epsilon n)}$ such prefixes.
The full word bound and the number of blocks give the upper
size estimate, with an additional $n^2$ harmless starts. For the
lower estimate discard classes smaller than
$2^{h(n-t)-C\epsilon n}$ for a sufficiently large constant $C$
and sum over prefixes. Multiplying class size by $p_\Pi(Y)$
therefore gives the asserted size of the common endpoint class.
Conditional on the prefix and endpoint, the rank of the sampled
start in this class is uniform. Falling below $2^{-\epsilon n}$
times the class size costs at most $2^{-\epsilon n}$. This proves
the same exponent for the rank.

### Equality without disclosure at the original deadline

Let $c=d=0$ and $b_0=h$. Listing $\lfloor2^{hn}\rfloor$ sampled
starts gives success probability $\gg n^{-510.5}$. For the upper
bound the endpoints at date $n$ are distinct. Otherwise the larger
start would already have a smaller visitor. By (7) applied at
$d=1/\gamma$, with the later date rounded down, all but an
exponentially small fraction have their later endpoints in a set
of size at most $2^{hn/2}$. Advancing one more step if needed
gives the same bound at $n+u$. Apply (6) to the contacted date
$n$ endpoints among this fraction. Their number is at most
$2^{hn/2}+u2^{hn}$. Division by $M_n$ gives $O(n^{-509.5})$.
The same bounds hold at any earlier nonnegative deadline by
immediate contact on the listed starts and monotonicity.

### Equality with a disclosed prefix

Take $t=\lfloor cn\rfloor$ with fixed $0<c<1$. On $x>n^2$
the number of possible prefixes is $O_c(2^{ht}n^{-3/2})$
by summing (2a) against inverse word weights. Apply (7) once
without disclosure at $d=1/\gamma$, with tolerance $h(1-c)/2$.
Outside an exponentially small exceptional set the terminals at
$n+u$ lie in one common set of at most $2^{h(1-c)n/2}$ points.
For each prefix, (6) bounds the distinct contacted date-$n$
endpoints by this number plus $u2^{h(1-c)n}$ when the list
exponent is $h(1-c)$. Multiplying by the prefix count and
dividing by $M_n$ gives $O_c(n^{-511})$.

## The transition at the original deadline

Here only elementary estimates are needed. Write $X=2^n n^{512}$.
For a deterministic $\delta n\le t\le(1-\delta)n$ put
$B_t=h(n-t)+511\log n$. At a specified prefix height $z$ and
terminal height $v$, the independent probability of the two
heights and survival above $-1$ is $O_\delta((2+v)n^{-2})$.
For the prefix use survival on the first half and an exact atom
on the second. For the suffix use reversed survival from $v$
on its last half and another free atom. Summing with (3a) bounds
each sample atom of $Z_t$ by $O_\delta(n^{-1/2})$. Applying (2a)
to both pieces instead gives $O_\delta((2+z)^2 n^{-3/2})$
for $z\ge-1$, plus the negligible small-start error.

At any fixed prefix at height $z\ge-1$, each suffix ending at $v$
has independent mass $2^{-h(n-t)+\chi(v-z)}$. The reversed half
bound just used on the suffix, summed over $v$ with these weights
removed, gives at most
$$
          n^2+C_\delta 2^{B_t+\chi z}
$$
sampled starts with that prefix. Thus whenever $\chi z$ is
below $\log L-B_t$ by a sufficiently large constant, the list
can include every start with that prefix and succeed at equal
dates. The fixed-width strip costs $O_\delta(n^{-1/2})$.

For the opposite inequality set $s=B_t+\chi z-\log L$.
For $s>0$ put $q=\min(\lfloor256\log n\rfloor,1+\lfloor s\rfloor)$.
At each such height discard
$$
 x<X2^{-q/32},\qquad Z_n>q/32,\qquad J_{n+q}-J_n>9q/16
$$
if any of the three conditions hold. At fixed $z$ with $x>n^2$,
the cost in sample probability is
$$
 \ll_\delta n^{-1/2}\left(
    2^{-q/32}+n^{-512}+(2+q)2^{-\chi q/32}+e^{-q/128}\right).
$$
Indeed for the first condition replace the lift count per word by
$n^{512}2^{-q/32}+1$. For the second truncate the sum over $v$.
For the third use at most $2^q e^{-q/128}$ extensions of any word
by the fair binomial tail, each with at most $n^{512}2^{-q}+1$
lifts, since $2^q\le n^{256}$. This counts all possible starts
before imposing sample membership. There are $O(1)$ heights per
uncapped $q$ by spacing. At the cap the parentheses are $o(n^{-1})$
since $\chi>2/5$ and there are at most $n+1$ heights. Hence the
total cost is $O_\delta(n^{-1/2})$.

For $q\ge64$ every retained endpoint $y=T^n x$ satisfies
$y\le 2X 2^{q/32}$ by (2). Its next $q$ steps have gain at
most $2^{-q/10}$ since $\ell<8/5$. The affine correction in the
output is at most $(3/2)^q$ by iteration, so
$$
        T^q y\le 2X2^{q/32-q/10}+(3/2)^q<X2^{-q/32}
$$
for all large $n$. On a single visitor path, the first such
endpoint for a given prefix precludes any retained endpoint for
that prefix at least $q$ steps later. The intervening low state
would be a smaller visitor to the later endpoint, impossible.
Thus each prefix of this height has at most $qL$ retained
contacts, even allowing unlimited visitor time. The heights with
$q<64$ cost $O_\delta(n^{-1/2})$ by the atom bound.

At height $z$ the number of eligible prefixes is at most
$C_\delta 2^{ht-\chi z}/n$ by the forward half and free atom
estimate. The retained probability there is at most
$$
       C_\delta 2^{ht-\chi z}qL/(nM_n)
              \ll_\delta n^{-1/2}(1+s)2^{-s}.
$$
Sum over $s>0$ by spacing to obtain the stated error.
The maximum estimate and the sharper atom bound near zero imply
that $Z_t/\sqrt n$ is tight and bounded away from zero in probability
on these dates. This establishes the scale of the transition without
identifying a limiting distribution.
