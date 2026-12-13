---
name: theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_proof
desc: |
  Partition entrances by the last strict record
  on odd states. Count the delays in full binary periods
  and transfer the location estimate between heights.
tags: []
sources: []
created: 2026-12-13T04:16:17Z
updated: 2026-12-13T04:24:19Z
---

# theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_proof

[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|..]]

***

## 1. An odd state strictly before entrance

Write $Q=2^d3^e$, $\sigma=1/128$, $\theta=\log 3$,
$\gamma=1-\theta/2$ and $\nu=2-\theta$.
Recall from [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
that $x$ is a strict arrival at an odd $v=x_r$ if
$x_i>2^{\sigma(r-i)}v$ for $0\le i<r$. Thus every
earlier tilted value is larger than the value at $r$.
We allow $r=0$. When $t<\infty$, the one-step
lower bound gives
$$
                         Y/2<x_t\le Y.                         \tag{5}
$$
Indeed $x>X/5>Y$ for large $B$. Take $\epsilon$
sufficiently small. Positive constants in exponential
bounds may decrease between uses. Call integers prime
to three units.

On finite entrance, take $v=x_r$ at
the earliest minimum of $2^{i/128}x_i$ over the odd
states with $0\le i<t$. Exclude the entrance itself. Every
even state before $r$ has strictly larger tilted value
than the next odd one, so $x$ is a strict
arrival at $v$. Conversely, an odd $v>Y$ qualifies
exactly when the following forward test holds. Its
first entrance time $D=D(v)$ to $[1,Y]$ is finite
and at every odd state before then
$$
                        2^{j/128} T^j v\ge v.                 \tag{6}
$$
Every strict arrival at such a $v$ has $v$ as its
selected state, since before reaching $v$ all values
are strictly larger than $v$ itself. This partitions
all entrances, disjointly. Once $v$ is specified,
both the site $T^D v$ and the condition $t\le p$
are determined, the latter by $P(v)\le Y$. Indeed
$p=r+p(v)$ on strict arrivals. In general $t\le p$
is equivalent to $P(x)\le Y$ because a site after
entrance with a smaller tilted value must be smaller
also in ordinary size.

Put $h=\lfloor\log v\rfloor$. In shells $h\le.995 B$
L13814 gives probability
$$
                 (2 b_v+o(1))/v                               \tag{7}
$$
for this choice of $v$, with $b_v$ bounded above,
bounded below on units and zero on multiples of three.
This uses (1) there at $X$ and $X/5$ with $d-1$ specified
bits beyond oddness. For the digit allowance coefficient
$\eta$ of L13814 take $\epsilon<.004\eta$. Rounding the endpoints costs
$O(Qv/X)=o(1)$ in the numerator in (7). For $h>.995B$
use an upper bound
$O(2^d3^e/v)$, by unrestricted strict arrivals including
the trivial bound at bounded $X/v$. The first step
from $x$ leaves a unit. This property persists.
Thus no entrance is a multiple of three, and neither is
any selected $v$ on a lower shell, since $v=x$ belongs
to a higher shell.

## 2. The delay

For $1\le l\le h$, among the whole shell the fraction
of candidates with $D\ge l$ is $\ll \exp(-c l)$. Indeed
(6) for $j<l$ either has no odd observation for
$l/2\le j<l$, or implies
$$
 (\theta/2-1+1/128)j+\theta(J_j(v)-j/2)+O(j/Y)\ge0
$$
there at some odd state, with $\theta=\log 3$. The
first $l$ parities are fair in the whole shell. Indeed
adding $2^i$ keeps the first $i$ bits and changes the
state after them by $3^{J_i}$, toggling the next bit.
Both events have exponentially small probability by the
binomial tail bound summed over the indicated $j$.
Also $D\ge h-b$ by (5). For $h>.995 B$ take
$l=\lfloor h-b\rfloor$. Since $h-b>.005B$, this
absorbs the factor $Q$ for small enough $\epsilon$
and gives total probability $O(\exp(-c' B))$.
On $t\le p$, one has $D\le128\log v$, since the
tilted value at $p(v)$ is at most $v$. For any $L\ge1$
this gives
$$
             \Pr(t\le p,\ D>L)\ll \exp(-c L).                    \tag{8}
$$
Indeed on each lower shell when $D>L$ use
$l=\min(h,\max(\lfloor L\rfloor,\lfloor h-b\rfloor))$.
In a contributing shell $h\ge L/128-1$, and the geometric
mean of the two exponential bounds in $L$ and $h-b$
sums. The higher shells also have $L\le128B$.

Finally $\Pr(P(x)>Y)\ll Y^{-c}$ by summing strict arrivals
at $v>Y$ with $P(v)=v$. These states are odd by the
halving test. The sum of $1/v$ there is $O(Y^{-\beta})$
by L13814 proof (11). Above $2^{.995 B}$ the factor
$2^d3^e$ is absorbed by this power decay on taking
$\epsilon$ smaller. This proves the first part of (1).

## 3. Control of small sets

Write $I=(Y/2,Y]$. Put $\mu_0(A)=\Pr(t\le p,\ x_t\in A)$.
For a unit $y\in I$ take $g$ from 4 through 9 with
$v=(2^g y-1)/3$ integral and prime to three, using the
order six of two modulo nine. This odd $v>2Y$ reaches
$y$ in $g$ steps, before the next odd return when $y$
is even and at that return otherwise, with intervening sites
strictly above $Y$. The tilted value at $y$ beats those
at $v$ and all intermediate sites. Thus $t\le p$ and (7) gives
mass $\gg1/Y$ at each such $y$, proving the lower bound.

For $1\le L\le C_0 b$, the total probability at a single
$y\in I$ from $D\le L$ in shells $h\le.995 B$ is
$$
                             \ll L^2/Y.                       \tag{9}
$$
To see this, replace $X$ by $R=Y2^{K(L+1)}$ for a large
absolute $K$ and use all odd inputs in $(R/5,R)$.
Every relevant $v$ satisfies $Y<v\le Y2^L$. The samples
need no inclusion in either order. The original weight
of a particular unit $v$ is at most a constant
times its probability in the new experiment by L13814,
choosing $K$ large enough for the uniform lower bound.
Nonunits contribute nothing on these lower shells.
A strict arrival at $v$ takes at most $128\log(R/v)$
shortcuts. Therefore in the new experiment all these
disjoint events reach $y$ by time $O_K(L)$.
At odd count $j$ and time $i$ all such inputs are within relative
$O_K(L/Y)$ of $y2^i/3^j$ by multiplying the steps before
first entrance. All contributing centers
are between $R/5$ and $2R$ and double for fixed $j$.
Thus there are $O(1)$ possible times per $j$ and
$O_K(LR/Y)$ inputs per $j$ including rounding costs.
Sum over $O_K(L)$ possible counts and divide by the
number of odd inputs to get (9).

Choose $L=\lceil C_1\log(2/a)\rceil$ with $C_1$ large
and $C_0$ larger still. The contribution of (8) is
$O(a)$. For the higher shells, if $L<.005B$ none
can have $D\le L$ since $h-b>.005B$. Otherwise use
the elementary argument directly in the original
class. Strict arrival at $v$ takes at most
$128\log(X/v)$ steps, so $t\le128B+L=O(L)$.
The widths at each time and count can be divided
by $2^d3^e$ with
cost one in counting integers. The rounding loss
is absorbed since $X/Y\ge2^{.01 B}\ge2^d3^e$.
This gives (9) for those shells as well. Summing
over $A$ completes (1).

## 4. The law after entry

First, $b_v$ for large odd $v$ is uniformly approximable
by a function of finitely many low ternary digits. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|the approximation in L13814 §4, (8)]],
$(2-\theta)(\ln 2)b_v$ is uniformly approximated by
the total $K_j(\mathbb R)$ as $j\to\infty$. For fixed
$j$ truncate the inverse totals to a fixed range. The
tails are uniformly small by $D_j\gg1$ on strict words
and summability of $3^j 2^{-H_j}$ over the words. In
the notation there, integrality depends only on $v$
modulo $3^j$. For any remaining inverse word, as
$v\to\infty$, $D_i\to1$ at every cut, and the strict
tests become $2^{(1-1/128)H_i}>3^i$ with no equality
possible by unique factorization. Its weight $w_j/D_j$
tends to $w_j$. This proves the approximation. In
particular the mean $\overline b$ over odd arguments
exists, with multiples of three included at weight zero.

Fix the word $w$ of $D\ge1$ departures at $v$ up to
entry, with first bit one. Write
$A_i=3^{J_i(w)}2^{-i}$ for $0\le i\le D$.
Condition (6) at its odd positions $i<D$ reduces to
$2^{i/128}A_i\ge1$ for large $Y$, since
$T^i v=A_i v+O_w(1)$ and equality for $i>0$ is impossible.
Discard words failing this comparison. The other
inequalities, before and at entrance, prescribe
$$
            \max_{0\le i<D} A_i^{-1}<v/Y\le A_D^{-1},           \tag{10}
$$
with each endpoint shifted by $O_w(1/Y)$. Let $I_w$ be
the interval in (10) intersected with $(1,\infty)$,
possibly empty. Fixing also $T^D v\equiv r\bmod 2^m$
selects exactly one residue of $v$ modulo $2^{m+D}$
by the parity bijection, necessarily odd. As long as
$2^m=o(Y)$, each such progression samples the finite
ternary approximation uniformly on the scale of (10)
by coprimality. The bounded endpoint errors contribute
$o(1)$ after multiplying by $2^m$. Thus (7) gives,
uniformly in $r$,
$$
  2^m\Pr(\text{selected word }w,\ x_t\equiv r\bmod 2^m)
             \to 2^{1-D}\overline b\int_{I_w}\frac{ds}{s}.     \tag{11}
$$
One can retain any subinterval of (10). The same holds
for $m=0$. By (8) and $1-\mu_0(I)\ll Y^{-c}$ the right
sides sum to one. Truncating to any finite number of
words first and then using this total proves the total
variation assertion, jointly with the selected word.

For the relative assertion take $m\le c_0 b$ with $c_0$
small. In (11) one can sum the tails uniformly even
after multiplying by $2^m$. The high shells $h>.995B$
and $t>p$ cost $o(1)$ by the exponential estimates.
For $D>h/2$ among the remaining shells the delay test
with $l=\lfloor h/2\rfloor$ gives $O(\exp(-c h))$ in each,
also summable after this multiplication. For $D\le h/2$
we have $D+m\le h$ for large $b$. The necessary
atypical event in the delay estimate at $l=D$ uses
only the first $D$ parities of $v$. In counting the
whole shell the next $m$ are independent fair bits.
The restriction on $T^D v$ therefore contributes an
extra factor $2^{-m}$ in the bound. Since $b-1<h\le b+D$
up to rounding, summation after multiplication costs
$O((D+2)\exp(-c D))$ at delay $D$. This proves the
unconditional estimate in (2) by the parity bijection.

## 5. Conditioning on the tilted minimum

For every odd $z\le Y^{c_1}$ prime to three with $P(z)=z$,
and $0\le m\le c_1 b$, we show, for some absolute $c_1>0$,
$$
 \Pr(t<\infty,\ x_t\equiv r\bmod 2^m,\ P(x)=z)
       =(1+o(1))2^{-m}\pi(z)                                  \tag{12}
$$
uniformly over these $z$ and $r$. Here
$\pi(z)=2b_z/z\asymp1/z$.

In fact $x$ reaches $z$ strictly at its minimum exactly
when $P(x)=z$. Its probability in this sample is
$(2b_z+o(1))/z=(1+o(1))\pi(z)$ by L13814. On selected
words $P(x)=P(v)$. For fixed $w$ in (11), restrict its
sum to $P(v)=z$. The finite trit approximation for
$b_v$ and the progression for $v$ are still admissible
in L13814 (1) at target $z$. Indeed $m+D-1$ and any
fixed trit depth are below $\eta\log(Y/z)$ on taking
$c_1$ small enough. In every one of the resulting odd
classes through $sY$, for $s$ bounded above and away
from zero, the fraction with this tilt minimum equals
$(1+o(1))\pi(z)$ uniformly. Here the relative error
uses $b_z\gg1$ and the class size tending to infinity.
Take endpoint differences in (10) with error measured
on the whole $Y$ scale, or approximate $Y/v$ by steps
on this scale. Applying the same estimate without
ternary weights first bounds the sum of $1/v$ over the
restricted progression by $O_w(2^{-m}\pi(z))$. This
is the multiplier of both the uniform error in (7)
and the error in the trit approximation. Send the
latter error to zero after taking the limit for each
fixed depth. The fixed-word limit (11) follows with
the additional restriction and division by $\pi(z)$.

To sum over $D$, take a small fixed $\xi>0$. For
$D>\xi b$ or $h>.995B$ or $p<t$, an exponentially
small cost in $b$ before imposing either restriction
suffices. Choose $c_1$ after $\xi$ so that this
dominates $2^m/\pi(z)\ll Y^{2c_1}$. For $D\le \xi b$
the necessary condition on the first $D$ bits in
the delay estimate and the prescribed next $m$ bits
are a union of odd classes modulo $2^{D+m}$.
Take $\xi$ and $c_1$ small so the same L13814 bound
applies to each class on the full shell of $v$.
The fraction with $P(v)=z$ among all $v$ in this
union is at most $C\pi(z)$. This supplies the extra
factor required in the summable majorant of (11),
proving (12) and hence (2) by the parity bijection.

## 6. Fluctuations on the path to the minimum

Take $\sqrt B\le b\le .99 B$ and $0\le a\le b$.
We first deduce
$$
 \Pr\left(t<\infty,\
   \max_{0\le j\le\lfloor b/4\rfloor}
              |J_{t+j}-J_t-j/2|>a\right)\ll \exp(-c a^2/b).     \tag{13}
$$
Indeed in a full binary period of length $2^{\lfloor b/4\rfloor}$
the fraction of integers with such a deviation is
$O(\exp(-c a^2/b))$. For fair bits, stop at the first positive
crossing by the centered sum and apply the exponential
moment bound $\mathbb E e^{\lambda(\xi-1/2)}\le e^{\lambda^2/8}$
for a bit $\xi$. The remaining increments contribute a
factor at least one in expectation. Optimizing $\lambda$
and repeating with the opposite sign gives the bound.
Cover $(Y/2,Y]$ by full periods of total length $O(Y)$.
Now use both estimates in (1), absorbing the squared log
loss by reducing the exponential constant.

For $i\ge d$ set
$$
 F_i=B+\theta J_d-d-\gamma(i-d),\qquad W_i=J_i-J_d-(i-d)/2.
$$
Take $\sqrt B\le u\le B/4$ and $b_i=.99^i B$, ending at
the last $k$ with $b_k\ge u$. Take $t_0=d$, and $t_i$
for $1\le i\le k$ the first crossing at $b_i$. No crossing
can occur through $d$ since $x_d\ge X2^{-d}/5$ and the
same lower bound holds at all earlier times. When $t_i$
is finite, require the maximal centered count for the
next $\lfloor b_i/4\rfloor$ bits to be at most
$$
                a_i=\min(b_i/100,\ u(b_i/B)^{1/4}).
$$
For $i=0$ the distribution of these bits is dominated
by twice fair counting, since the fixed odd progression
cycles through all continuations modulo $2^{d+\lfloor B/4\rfloor}$
with spacing odd after dividing by $2^d$. It has many full
periods. Apply the maximal inequality here and (13) for
$1\le i<k$. The total failure probability is at most
$$
 C\sum_{0\le i<k} \left(\exp(-c b_i)
              +\exp(-c(u^2/B)(B/b_i)^{1/2})\right)
                        \ll \exp(-c' u^2/B).
$$
The first sum uses $b_i\ge u\ge u^2/B$ and the second
uses $u^2/B\ge1$.

On success the next crossing always occurs within these
bits. Otherwise every departure remains above $2^{b_{i+1}}$,
so the log height drops by at least
$\gamma\lfloor b_i/4\rfloor-\theta a_i-O(b_i2^{-b_{i+1}})$,
more than $.02 b_i$ for large $B$. The initial height is
at most $b_i$ in logarithms, except at $i=0$ where it is
at most $B+\theta d$. This too suffices. Thus $t_k=O(B)$
exists and throughout $d\le i\le t_k$,
$$
        |W_i|\le\sum a_j\ll u,\qquad
        \log_2 x_i=F_i+\theta W_i+O(1).
$$
The second formula uses $x_0\in(X/5,X)$ and a total
logarithmic correction $O(B2^{-u})$ up to the crossing.

Now $b_k-1<\log_2 x_{t_k}\le b_k<2u$. No tilted minimum
is earlier than $d$ on this event. Indeed
$t_k\le d+\sum b_j/4\le d+25B$, so the tilted logarithm
at $t_k$ is below $.8 B$ while through $d$ it exceeds
$.9B$. If $p<t_k$, subtract the two log formulas at $p$
and $t_k$. Then $(\gamma-\sigma)(t_k-p)\ll u$ by the
minimum property. If $p\ge t_k$, positivity gives
$\sigma(p-t_k)\le b_k$ and the log height and centered
count change by $O(1)$ per step. These facts prove (3).
Apply the estimate at $u=B/4$ to cover larger $u$.

## 7. Blocks with separate deadlines

A block of $2^n$ consecutive integers in $(X/5,X)$
contains one $x\equiv-1\bmod2^n$. Use $d=n$, $e=0$
and $1\le n\le\epsilon B$. Then $J_d=d$ since
$T(x)+1=3(x+1)/2$ on odd steps. Take $u=\alpha n$
for a sufficiently small absolute $\alpha>0$, treating
$u<\sqrt B$ by the trivial bound on the number of blocks.
At $t_k$ the formulas above imply
$\log x_{t_k}=B+n-\nu J_{t_k}+O(u)$, and hence
$$
         J_{t_k}=(B+n)/\nu+O(u).
$$
The threshold $2^{n/1024}$ may exceed $2^{b_k}$. At the
first visit to a state at most $2^{n/1024}$, if earlier
than $t_k$, the same formulas give
$J_i\ge (B+n-n/1024)/\nu-O(u)$. In either case the
visit requires more than $B/\nu+n/16$ odd departures on
the good event. Each exceptional $x$ occurs in at most
$2^n$ blocks. Thus at most
$$
                  CX \exp(-c n^2/B)                            \tag{14}
$$
blocks can have every member visit such a small state by
that deadline, giving (4).
