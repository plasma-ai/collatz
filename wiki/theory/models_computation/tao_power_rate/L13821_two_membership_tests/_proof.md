---
name: theory/models_computation/tao_power_rate/L13821_two_membership_tests/_proof
desc: |
  Cut at an odd state. Separate all candidate cuts
  at once by comparing the adjusted counts of paths
  that start a power of three apart.
tags: []
sources: []
created: 2026-12-13T03:29:12Z
updated: 2026-12-13T03:48:31Z
---

# theory/models_computation/tao_power_rate/L13821_two_membership_tests/_proof

[[theory/models_computation/tao_power_rate/L13821_two_membership_tests/_index|..]]

***

## 1. Odd cuts

For a binary word $w$ of length $n$ with ones at
$0\le i_1<\cdots<i_q<n$, put
$$
 P(w)=\sum_{l=1}^q3^{q-l}2^{i_l}.
$$
Appending a bit gives precisely the recursion defining
$\mathcal P_n$. The shortcut formula on this parity word
is $2^nT^nx=3^q x+P(w)$. For a rational with odd denominator
use the branches by parity at two. Whenever the displayed
formula gives an integer output, these are the actual
parities, by reducing modulo two and dividing successively.

Take $B=M$ or $M'$. Put $n=s+2j$. We have $3^j B<2^n$ for
$B=M$ at all $j$, and for $B=M'$ at $j=J$. We use only
these tests. Divisibility by $4^{J-j}$ forces the first
$2(J-j)$ bits to be zero since $i_1=v_2(P(w))$ for
nonzero numerators. Stripping them, or prepending them
in reverse, gives the following equivalent condition
on $K$. There is a length $n$ word with
$$
                 P(w)=2^n m+3^jK,\qquad m\ \text{odd}.         \tag{4}
$$
Here $m>0$ by size. The word has $q=j+r$ ones with $r>0$.
Otherwise $-3^{j-q}K$ would reach $m$, impossible since
nonpositive integers stay nonpositive.

Follow the word from $-K/3^r$. Cut at the first odd state
$y$ after the $r$th odd departure. For $j>0$ this is just
before the last $j$ ones. For $j=0$ it is $y=m$ at the end.
The state is an integer by the word formula through $r$ ones
and integrality at two. It is positive since it reaches $m$.
As $m$ is odd the $j$
returns are complete. Hence $C_j(B)$ is the union over
positive odd $y$ of
$$
 E(t,y)=\{1\le K\le B:2^t y+K\in\mathcal P_t\},
       \qquad t=s+d_j(y).                                     \tag{5}
$$
Treat a negative $t$ as empty. Conversely a representing
prefix at $(t,y)$ works by appending the $j$ returns.
For every $y$ we have
$$
                  -\log_2 y\le d_j(y)\le j                      \tag{6}
$$
since $2^{H_j(y)} S^j y\le4^j y$ and each gap is at least one.

## 2. Separating all close counts

We use the fair partition from
[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_proof|the proof of L13820]].
At time $b$, follow $3^a X$ for integer $a$ and uniform
2-adic $X$. A mark is the pair of the state and the
adjusted count $p_a=a+J_b(3^a X)$ where $J_b$ counts
odd departures. Marks agreeing at one time agree thereafter.
With equal adjusted count, equality of states is equality
of numerators. For $0\le u=o(\sqrt b)$ let $F$ be the event
that **some** mark different from that of zero has
$|p_a-p_0|\le u$. This uses only the first $b$ bits of $X$,
or equivalently the first $b$ parities. We claim
$$
 \Pr(F)=o(1),\qquad
 \Pr(F,\ J_b(X)\text{ least among representations of its numerator})
                       =o(1/\sqrt b).                          \tag{7}
$$

First take the interval of indices from $-\lfloor A\sqrt b\rfloor$
through $\lfloor A\sqrt b\rfloor$, $A>0$ fixed. Its expected
number of marks is at most $1+4A/\sqrt\pi+o(1)$ by (8)
of that proof and translation invariance. Take the grid
with $m$ equal subdivisions on either side of zero, rounding
to integer indices. At fixed $m$ the expected number on
the grid tends to $1+2m\operatorname{erf}(A/m)$.
Indeed by (6) there, except on a set of probability $o(1)$,
the adjusted counts on the grid are ordered, ties are
equal marks and different marks are separated by more
than $u$. Thus it suffices to count adjacent changes.
The probability that a mark is missed by the grid is
bounded by the expected difference of the two counts.
Let $m\to\infty$. As $\operatorname{erf}'(0)=2/\sqrt\pi$,
this proves the first estimate on the interval.

To exclude farther indices, on each interval $I$ of
$\lceil\sqrt b\rceil$ consecutive indices we have
$$
             \mathbb E\max_{a\in I}|J_b(3^aX)-b/2|^2\ll b .
$$
Indeed, on each dyadic block from $i$ to $\min(2i,b)$
choose the least index of $I$ for each mark there at
time $i$, using only $X\bmod 2^i$. Given these low bits
each representative's count increment is binomial.
Subtract half the block length from each increment.
By integrating the binomial union bound, the conditional
expected square of the largest absolute centered increment
is $O(i\ln(2Q_i))$ for $Q_i$ representatives.
Section 3 of the same proof gives
$\mathbb E Q_i\ll1+\sqrt{b/i}$. Pay one for the first
step and sum the $L^2$ norms over dyadic $i<b$. The sum
is $O(\sqrt b)$ as claimed. On a block at distance
$l\lceil\sqrt b\rceil$, $l\ge2$, the event in question
requires deviation $\gg l\sqrt b$ at zero or on this
block. Sum $O(l^{-2})$ over the outer blocks on both
sides and let $A\to\infty$.

Finally $F$ has the same value on all representations
of one numerator. Changing from count $q$ to $q'$ amounts
to replacing $X$ by $3^{q-q'}X$, moving the origin to
a member of the same class and shifting all adjusted
counts by the same amount. Among numerators with at least
$\epsilon\sqrt b$ representations the number satisfying
$F$ is therefore at most $2^b\Pr(F)/(\epsilon\sqrt b)$.
The others form a limiting fraction $1-e^{-\epsilon^2}$
of distinct numerators by [[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]].
Each numerator contributes one least-count word, since
at fixed count peeling off the lowest power of two recovers
the word. Use $|\mathcal P_b|\sim2^{b+1}/\sqrt{\pi b}$
and let $\epsilon\downarrow0$ to get (7).

## 3. Counting at an odd cut

Write $w=J+1+\lceil\log_2s\rceil$ and $Y=2^{10w}$.
All pairs from (5) with $y>Y$ together cost $o(L(B))$.
Indeed for a fair word $p$ of length $t$ let
$U_t=2^{-t}P(p)$. Its update on bit $\xi$ is
$U\mapsto(3^\xi U+\xi)/2$. Thus $\mathbb E\sqrt{U_t}$
is uniformly bounded because the expected square root of
the multiplier is $\alpha=(1+\sqrt3)/(2\sqrt2)<1$.
A word can give at most $1+B2^{-t}$ pairs $(y,K)$ and
needs $U_t>Y$ for any discarded pair. Summing over
$0\le t\le s+J$ costs
$O((2^{s+J}+(s+J+1)B)Y^{-1/2})=o(L(B))$.
This sum over all lengths and pairs $(y,K)$ covers
the discarded tail in every test simultaneously.

For $y\le Y$ we have $s-10w\le t\le s+J$. Take an integer
$h=o(\sqrt s)$ with $h/w\to\infty$ and put $b=s-h$.
For any event $G$ on the first $b$ parities the number
of representing words at $(t,y)$ satisfying $G$, divided
by $B$, is
$$
 c(t,y)\Pr_{\rm fair}(G)+O(e^{-c_0 h}),\qquad
 c(t,y)=\frac1z\int_y^{y+z} f(x)\,dx,\quad z=B2^{-t},            \tag{8}
$$
where $c_0>0$ is absolute. Indeed the required range is
$y<U_t\le y+z$. Replace $U_b$ by an independent variable
with density $f$ before applying the last $t-b$ updates.
The new output is independent of $G$ and has density $f$.
This stationarity follows by splitting off the first fair
bit of the real series in [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]], with geometric
gaps between ones. Both inputs have bounded half moments
by the contraction and $f(x)\ll(1+x)^{-2}$. The square
root of the displacement has expectation $O(\alpha^{t-b})$.
At displacement threshold $\alpha^{t-b}$ the cost of
an excessive displacement or a boundary strip is
$O(\alpha^{(t-b)/2})$ by Markov's inequality and the
bounded density. The factor $1/z\le 2^w$ in converting
probability to the stated count is absorbed in (8).
The errors remain smaller than every inverse power
of $s$ after summing over the retained pairs.

Group the words at $(t,y)$ by their numerator on the
first $b$ bits and their exact remaining bits. Each
group gives one $K$. Count it once by imposing on
those first bits the least-count condition in (7).
Any other representation of that partial numerator
can be substituted without changing $K$. The probability
of the condition under fair bits is
$2^{-b}|\mathcal P_b|\sim2/\sqrt{\pi s}$.

Discard groups for which $F$ holds with $u=h+J$.
By (7) and (8) their number at the pair is at most
$o(L(B))c(t,y)+O(B e^{-c_0 h})$, uniformly.
Every remaining group gives a distinct $K$ with no
competing group anywhere on the retained list.
To check this, let the two prefixes have counts
$r,r'$ at cuts $t,t'$ and put $x=-K/3^r$. Their
starts are $x$ and $3^{r-r'}x$. At time $b$ the
adjusted counts $J_b(x)$ and $r-r'+J_b(3^{r-r'}x)$
both lie in $[r-u,r]$. Since $F$ fails, the two
states and adjusted counts agree. The two prefixes
must still make the same number of odd departures.
After those departures the first odd state is the
cut, including the current state if already odd
with zero departures remaining. This forces the same
cut time and state, and the same bits from $b$ to
the cut. Equality of marks also forces equality of
the partial numerators. This proves the assertion.

## 4. Reading all the tests at once

For $B=M$ use all tests, and for $B=M'$ only test $J$.
Fix a test $i$ in this list and use its pairs $(s+d_i(y),y)$.
The sum of $c(t,y)$ over these pairs is bounded since
$c(t,y)\ll(1+y)^{-2}$. By the preceding counts, up to
$o(L(B))$ integers we may assign each $K$ passing this
test a unique pair, with mass in units of $L(B)$ equal to
$$
                  2c(s+d_i(y),y)
$$
up to errors tending to zero in summed absolute value.
Here we have also excluded every $K$ from any discarded
large-$y$ pair in any of the tests. Repetition of the same
pair across tests counts as one pair. Consequently the
other tests passed are exactly those with $d_j(y)=d_i(y)$.
The error paid for competing retained pairs was charged
only at $i$, uniformly in the choice of $i$.

For $B=M$, (6) gives $z\le y/(2s)$, so for each fixed
$y$ the coefficient $c(t,y)$ tends to $f(y)$ uniformly
in $i$ by continuity there. Summable domination proves
the first limit of (1) and the total variation claim (2).
For a fixed visitor $d_j(y)$ is eventually constant since
the gap at one is two. For a miss, all odd departures
are at least three, so
$$
         d_j(y)\ge j\log_2(6/5)-\log_2 y
$$
by multiplying $3x+1\le(10/3)x$ along the returns.
Since $\log_2(6/5)>1/4$, eventually $d_J(y)>a\ge d_a(y)$
on each miss. This proves the intersection limit by (2).

For $B=M'$ use only $i=J$. Now $z=2^{a-d_J(y)}$.
It tends to infinity at each visitor, giving $c(t,y)\to0$
since $f$ is integrable. It tends to zero at each miss,
giving $c(t,y)\to f(y)$. Domination proves the last limit.

Finally count the first membership at each $i$ by (2)
and sum. This yields the mean number of distinct values
of $d_j(y)$ divided by $J$, up to $o(1)$. Starting at zero
these integers increase by at most one, and their minimum
is at least $-\log_2 y$. Hence their number is between
$1+\max_j d_j(y)$ and $1+\max_j d_j(y)+\log_2 y$.
The logarithm is summable against $\pi$, giving (3).
The maximum divided by $J$ lies in $[0,1]$, tends to zero
at visitors and has lower limit at least $\log_2(6/5)$
at misses. This proves the two bounds.
