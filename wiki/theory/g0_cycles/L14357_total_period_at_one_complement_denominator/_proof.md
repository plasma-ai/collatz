---
name: theory/g0_cycles/L14357_total_period_at_one_complement_denominator/_proof
desc: |
  Sum a shifted logarithmic potential over distinct cuts.
  Count large contributions by a binomial tilt after first
  entry below eight times the denominator. Count arbitrary
  numerators separately with the unshifted potential.
tags: []
sources: []
created: 2026-12-23T00:42:09Z
updated: 2026-12-23T00:42:09Z
---

# theory/g0_cycles/L14357_total_period_at_one_complement_denominator/_proof

***

For [[theory/g0_cycles/L14357_total_period_at_one_complement_denominator/_index|L14357]]
we use the affine equations for a word, the cycle product and
an elementary count of words by weight. Write $\ln$ for the
natural logarithm. Keep $\beta,p,H$ from the statement and put
$c=\ln(4/3)$.

## 1. Distinct complementary numerators

For a source cycle of least period $L$ with $k$ odd departures,
multiplication around a lap gives
$$
 3^k<2^L=\prod_{x\ {\rm odd}}\left(3+\frac1x\right)\le4^k.
$$
Both parities occur, since halving alone decreases and the odd
branch alone increases. The complementary weight $r=L-k$ thus
satisfies $pL<r\le L/2$. Hence $E=2^L-3^r$ is positive and
prime to six.

The complementary composition, using just the prescribed branches,
is $y\mapsto(3^r y+F)/2^L$ by iteration. Its unique fixed point
is $F/E$. Write $F_i$ for the carry of the word cut at $i$ and
$b_i$ for the complementary bit there. The formula for the carry
gives
$$
 2F_{i+1}=3^{b_i}F_i+b_i E.
$$
In particular $F_i$ has parity $b_i$. Since $E$ is prime to six,
$\gcd(E,F_i)$ is constant around the lap. Dividing by this gcd
gives $z_i=F_i/\gcd(E,F_i)$ of parity $b_i$ and $z_{i+1}=S(z_i)$
for the common denominator $q$.

Among the $A$ cuts of the family all $z_i$ are distinct. Equal
numerators would give identical future $S$ itineraries and hence
identical source parities. Over a common period these parities
determine the source uniquely from its affine fixed point equation.
A source site occurs once in its least lap and belongs to only
one cycle. Thus a shift by any fixed number of steps permutes
the $A$ distinct numerators, even for shifts longer than a lap.

Let $K$ count all odd source departures and write $r_*=A-K$.
The distinct positive integer source sites give
$$
 0<D=A\ln 2-K\ln 3=(r_*-pA)\ln 3
 =\sum_{x\ {\rm odd}}\ln\left(1+\frac1{3x}\right)
 \le \frac{1+\ln A}{3}.                                        \tag{3}
$$
Indeed the $i$th smallest odd source is at least $i$.
The sum ranges over all the source cycles.

## 2. Counting words by odd count

For any positive odd $q$ a length $j$ parity word for $S$ fixes
one residue class modulo $2^j$. In the affine expression for
$2^j S^j(z)$ the slope is odd and the constant is fixed by the
word, so at most one class is possible. The $2^j$ inputs from
0 to $2^j-1$ therefore give every word exactly once. Adding
$2^j$ preserves the word by iteration.

Set
$$
 s=\log_3(\beta/p),\quad u=\frac{1+3^{-s}}2,\quad
 R=2^s u,\quad V=2^{1-s}u,\quad a=\ln(10/9).
$$
We have $0<s<1/2$. Indeed $1/2<\beta<19/30$ by $3<4$
and $2^{30}<3^{19}$, and $19/11<\sqrt3$. Consequently
$$
 V>\frac{1+1/\sqrt3}{\sqrt2}>1,\qquad
 R\ge(2/\sqrt3)^s>e^{sa},\qquad
 2R e^{-sc}=(1+3^{-s})3^{sp}=2^H.                              \tag{4}
$$
The lower bound on $R$ uses the arithmetic and geometric means.
The identity uses $3^p=3/2$ and $3^{-s}=p/\beta$.

For any $j\ge1$ and $Y>0$ the number of words with
$3^{J_j}\le Y$ satisfies
$$
 \sum_{0\le h\le j,\ 3^h\le Y}\binom jh
 \ll \frac{(2u)^jY^s}{\sqrt{j+1}}.                              \tag{5}
$$
In fact $\binom jh 3^{-sh}/(2u)^j$ is a binomial probability
with parameter $p$. Its maximum is at $h=\lfloor(j+1)p\rfloor$
by the ratio of consecutive terms. For $h=pj+O(1)$ it is of
order $(j+1)^{-1/2}$ by the factorial estimate
$m!\asymp \sqrt m(m/e)^m$ for $m\ge1$. The estimate follows by
integrating $\ln t$ from $1$ to $m$ by trapezoids, whose errors
on $[i,i+1]$ sum to $O(\sum_{i\ge1}i^{-2})$. Finally the sum of
$3^{sh}$ up to the cutoff is at most $Y^s/(1-3^{-s})$.
This proves (5) with absolute constants.

## 3. The shifted height and its first small value

Let $J_j=J_j(z)$ as on the card, $J_0=0$, and define
$$
 P_m(z)=\ln\left(\frac{2^m(S^m z+q)}{3^{J_m}(z+q)}\right).
$$
This is the sum of $m$ one-step contributions. An odd departure
contributes zero and an even one at $y$ contributes
$\ln(1+q/(y+q))$. Each shift permutes the cuts and $r_*$ of
them are odd on the complementary side. Thus
$$
 \sum_{\rm cuts} P_n=n(A\ln 2-r_*\ln 3)=n(Ac-D),
 \qquad n=\lceil\log_2(4q)\rceil.                              \tag{6}
$$
Here $\sum_{\rm cuts}\ln(S^n z+q)=\sum_{\rm cuts}\ln(z+q)$
and $\sum_{\rm cuts}J_n=nr_*$. The one-step identity for the
shifted height gives the exact sum
$$
 e^{P_m(z)}-1
 =\frac q{z+q}\sum_{j=1}^m
 \mathbf 1_{\{S^{j-1}z\ {\rm even}\}}\,2^{j-1}3^{-J_j}.           \tag{7}
$$
To see it, at an odd departure twice the next shifted height
is three times the current one. At an even departure it is the
current shifted height plus $q$. Normalize at step $j$ by
$2^j3^{-J_j}$ and telescope.

Let $\epsilon=(c-a)/2>0$. For $v\ge0$ consider cuts satisfying
$P_n>nc-\epsilon+v$. There is a first offset $0\le\ell<n$ at
which the numerator $z$ is below $8q$. Otherwise every contribution
is at most $a$ and $na<nc-\epsilon$. Up to that offset the cost
is at most $a\ell$. The remaining $m=n-\ell$ steps satisfy
$$
 P_m(z)>nc-\epsilon+v-a\ell\ge\epsilon.
$$
Thus the left side of (7) is at least
$(1-e^{-\epsilon})e^{P_m(z)}$. The weights $e^{-a(m-j)}$ have
sum at most $1/(1-e^{-a})$. Some summand in (7) is therefore
at least $(1-e^{-a})e^{-a(m-j)}$ times the whole sum.
Using $q/(z+q)\le1$ gives a witness $1\le j\le m$ with
$$
 3^{J_j(z)}\ll 2^j\exp(-nc-v+a(n-j)).                          \tag{8}
$$

## 4. Summing the offsets and periods

At fixed $\ell$ the shifted numerators are still distinct.
Since $8q\le2^{n+1}$, at most $2^{n+1-j}$ positive numerators
below $8q$ realize a given $j$-word. Apply (5) to (8).
For each $j$ there are at most $n-j+1$ choices of $\ell$.
By (4), the number of cuts with $P_n>nc-\epsilon+v$ is at most
a constant times
$$
 \begin{aligned}
 &2^n e^{-s(nc+v)}
 \sum_{j=1}^n\frac{(n-j+1)R^j e^{sa(n-j)}}{\sqrt{j+1}}\\
 &\quad=2^{nH} e^{-sv}
 \sum_{j=1}^n\frac{(n-j+1)(e^{sa}/R)^{n-j}}{\sqrt{j+1}}
 \ll \frac{q^H e^{-sv}}{\sqrt n}.
 \end{aligned}
$$
Here $\sqrt{n/(j+1)}\le\sqrt{1+n-j}$ and the geometric ratio
is less than one. Also $4q\le2^n<8q$.

Integrating over $v\ge0$ and applying (6) yields
$$
 A\epsilon-nD
 \le\sum_{\rm cuts}\max(0,P_n-nc+\epsilon)
 \ll q^H/\sqrt n .
$$
If $A>n^2$, then by (3),
$nD/A\le(1+\ln A)/(3\sqrt A)$, below $\epsilon/2$ for all
sufficiently large $A$. Bounded $A$ is absorbed into the
absolute constant. For $A\le n^2$, use
$A\sqrt n\le n^{5/2}\ll q^H$. This gives the first bound in
(1). It implies $\ln(2A)\ll\ln(2q)$, giving the second.

## 5. The count without periodicity

For any positive odd $q$ now use the unshifted height
$G_n(z)=\ln(2^n S^n(z)/(3^{J_n(z)}z))$. As in (7),
$$
 e^{G_n(z)}-1
 =\frac qz\sum_{j=1}^n
 \mathbf 1_{\{S^{j-1}z\ {\rm odd}\}}\,2^{j-1}3^{-J_j(z)}.
$$
For $0<z<4q$ put $2^{t-1}\le z<2^t$, so $1\le t\le n$.
If $G_n>nc$, the same geometric weights give a $j\le n$ with
$$
 3^{J_j(z)}\ll 2^{n-t+j}e^{-nc+a(n-j)}.
$$
Use the first $k=\min(j,t)$ bits, since $J_k\le J_j$ and
each such word occurs at most $2^{t-k}$ times below $2^t$.
By (5) the count $N_{j,t}$ for this pair satisfies
$$
 N_{j,t}\ll\frac{2^t u^k 2^{s(n-t+j)}e^{-snc+sa(n-j)}}{\sqrt{k+1}}
 \le\frac{2^{nH} V^{-(n-t)}(e^{sa}/R)^{n-j}}{\sqrt{k+1}}
$$
by (4), $k\ge j-(n-t)$ and $u<1$.
Both geometric sums converge even after absorbing
$\sqrt{n/(k+1)}\le\sqrt{1+(n-t)+(n-j)}$. This proves the upper
bound in (2).

For the lower bound take $n$ sufficiently large and put
$h=\lfloor p(n-1)\rfloor-4$. Use all words of length $n-1$
ending odd with exactly $h$ ones. Each occurs at one integer
$0<z<2^{n-1}<4q$. The last prescribed odd term gives
$$
 e^{G_n(z)}-1\ge(q/z)2^{n-2}3^{-h}
 >\frac{81}{8}e^{(n-1)c}>e^{nc}.
$$
There are $\binom{n-2}{h-1}\asymp 2^{nH}/\sqrt n$ such words
by the factorial estimate in Section 2. For prime $q$, restricting
to numerators coprime to $q$ loses at most three starts. The
argument imposes no periodicity.
