---
name: theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof
desc: |
  Equal sums of eight binary histories force equality at
  selected phases. Prime dilations give eight approximate
  power sums. Rational approximation separates groups of
  shifts and bounds the total number of equal sums.
tags: []
sources: []
created: 2026-12-17T06:04:49Z
updated: 2026-12-17T06:04:49Z
---

# theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_proof

[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|..]]

***

We prove the [[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|odd residence estimate]]
using [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang, Theorem 1]]
at the checked-statement level. It gives the lower bound in
(9) used in Sections 5–6. Logs have
base two unless marked.

## 1. The binary histories

Set
$$
 \lambda=\log 3,\qquad c=2-\lambda,\qquad D=\log(R/2),\qquad
 a=\frac{D}{8\lambda}\log\frac{65536}{12870}.
$$
Our range is $0<D<6c-2$ since $2^{1+6c-2}=2048/729$.
We have $D<49024/100000$ and $a<1/11$. Indeed
$$
 2^{158496}<3^{100000}<2^{158497},\qquad
 65536^{20}<2^{47}12870^{20},\qquad
 11\cdot49024\cdot47<8\cdot158496\cdot20 .
$$
If the assertion fails for some $\epsilon>0$, take
$a<s<\min(a+\epsilon,1/11)$ and truncate the offending
segments to $L=\lfloor X^s\rfloor$ sites for arbitrarily
large $X$. Put $\Delta=L/X=o(L^{-10})$.

Write $y_0,\ldots,y_{L-1}$ for these odd sites in $[X,RX]$,
allowing repetitions. Let $2^{g_i}y_{i+1}=3y_i+1$ and
$E_i=\sum_{j<i}g_j$. With $z=\log(y_0/X)$,
$$
 \log(y_i/X)=z+i\lambda-E_i+\eta_i,\qquad
 0\le\eta_i=\sum_{j<i}\log(1+1/(3y_j))
                    \le\Delta/(3\ln 2).                       \tag{1}
$$

We use uniform interval frequencies for the rotation by
$\lambda$, irrational by unique factorization. Here are the
details. For any positive integer $M$, pigeonhole $M+1$
multiples into $M$ equal arcs and reduce the resulting
fraction to obtain coprime $p,q$ with
$1\le q\le M$ and $|q\lambda-p|\le1/M$. Necessarily
$q\to\infty$ as $M\to\infty$. Each block of $q$ dates is
within $1/q$ pointwise of a translated uniform grid, by
comparison with step $p/q$. Thus its count in a fixed
interval differs from the expected count by $O(1)$, uniformly
in the initial phase. Divide a long run into such blocks and
a remainder, let its length tend to infinity, then let $q$
grow. In particular a fixed positive length interval has
bounded gaps between visits, uniformly in the initial phase.

Fix the inner interval $I=[0.531,0.532]$ and the larger
interval $I^+=[0.53,0.54]$. Choose an integer $B$ such that
every block of $B$ rotation dates meets $I$. Choose eight
distinct odd primes $b>8(4^B-3^B)$ and let $P$ be the largest.
Take $C>1000P$ and a sufficiently small fixed $0<w<1/1000$
with
$$
 D+2w<6c-2,\qquad
 (D+2w)\log(65536/12870)<8s\lambda .                         \tag{2}
$$
A further smallness condition in Section 4 depends only on
the primes. Use the shifts
$$
 0\le h\le L/C,\qquad p_h=\lfloor h\lambda\rfloor,\qquad
 v_h=h\lambda-p_h\in[0,w/P].
$$
There are $J\gg L$ by the rotation estimate. All implicit
constants may depend on the fixed choices.

For $0\le t\le L/2$ put, using $f_t$ only when both dates are in range,
$$
 m_t=\lfloor z+t\lambda+2w\rfloor,\qquad
 u_t=z+t\lambda-m_t,\qquad f_t=m_{t+1}-m_t .
$$
Thus $-2w\le u_t<1-2w$ and $f_t\in\{1,2\}$. For $b=1$ and
for each chosen prime define
$$
 A^{(b)}_{t,h}=2^{1+E_{t+bh}-bp_h-m_t},\qquad
 X^{(b)}_{t,h}=A^{(b)}_{t,h}y_{t+bh}
              =X\,2^{1+u_t+bv_h+\eta_{t+bh}} .                \tag{3}
$$
The last equality follows from (1). All indices are available
for large $X$. Since $0\le bv_h\le w$ and $\eta_i<w$,
the integer $\log A^{(b)}_{t,h}$ lies strictly between
$-1$ and $2$, using $0\le\log(y_{t+bh}/X)\le1+D$.
The factor is therefore one or two. It must be two if
$u_t>D$. Substitution in the odd equation gives
$$
  2^{f_t}X^{(b)}_{t+1,h}=3X^{(b)}_{t,h}+A^{(b)}_{t,h}.
$$

Let $t_0=\lfloor L/2\rfloor$ and $n=\lceil\log_3(128X)\rceil$.
For each shift $h$ record the bits $A^{(1)}_{t,h}-1$ at dates
$t_0-n\le t<t_0$ with $u_t\le D$, called eligible dates.
This gives a vector $H_h$ of common length
$$
                N\le (D+2w+o(1))n                             \tag{4}
$$
by uniform interval frequencies.

## 2. Returning to zero

Consider two ordered eight-tuples of shifts, with repeats,
giving equal sums of the $H_h$. Write $d_h$ for the difference
of their multiplicities. Put
$$
 U^{(b)}_t=\sum_h d_h X^{(b)}_{t,h},\qquad
 V^{(b)}_t=\sum_h d_h A^{(b)}_{t,h}.
$$
Then
$$
 2^{f_t}U^{(b)}_{t+1}=3U^{(b)}_t+V^{(b)}_t,\qquad
 |U^{(b)}_t|\le16RX,\qquad |V^{(b)}_t|\le8.                   \tag{5}
$$
On ineligible dates $V^{(b)}_t=0$ since $\sum d_h=0$.
Omit the superscript for $b=1$. The vector equality makes
$V_t=0$ on all $n$ dates before $t_0$. Hence $3^n$ divides
$U_{t_0}$ and exceeds its absolute value. We claim
$$
                  U_t=0\quad(7\le t\le t_0,\ u_t\in I^+).    \tag{6}
$$

Work backwards from $U_{t_0}=0$. If $U_{t+1}=0$ and
$U_t\ne0$ at $t\ge7$, interchange the tuples if necessary
so that $U_t=-v$, $V_t=3v$, $v=1$ or $2$.
Also $V_{t-1}\ne0$, since otherwise $3\mid U_t$.
Both dates are eligible. Since $1-c>D+2w$, we must have
$f_{t-1}=2$ and
$$
               -2w\le u_t=u_{t-1}-c\le D-c<5c-2.
$$
For $1\le j\le7$ the preceding phases equal $u_t+\{jc\}$,
where braces denote fractional part. Indeed by the bounds
on $\lambda$ above the fractions lie successively in
$$
 (0.415,0.416),\ (0.830,0.831),\ (0.245,0.246),
 \ (0.660,0.661),\ (0.075,0.076),\ (0.490,0.491),
 \ (0.905,0.906).
$$
Adding $u_t\in[-2w,0.076)$ keeps them in $[-2w,1-2w)$.
Thus $f_{t-j}$ are $2,2,1,2,1,2,2$ in that order. The dates
$t-2,t-4,t-6,t-7$ are ineligible. At distance six this uses
$\{6c\}=6c-2>D+2w$.

Ineligibility at $t-2$ implies $3\mid U_{t-1}$. Thus
$V_{t-1}\equiv-4v\bmod9$. Its only possible values are
$-4v$ and $9-4v$, giving $U_{t-1}=0$ or $-3$. In the latter
case $U_{t-2}=-4$. Then $3\mid U_{t-3}$ by ineligibility
at $t-4$, so $V_{t-3}$ is $-8$ or $1$. Again $U_{t-3}=0$
or $-3$, with $U_{t-4}=-4$ in the second case. Repeat at
$t-5$. The nonzero option would give $U_{t-6}=-4$, impossible
since ineligibility at $t-7$ implies $3\mid U_{t-6}$.

Resume from the new zero. All intervening nonzero terms
have phases among $u_t+\{jc\}$ for $0\le j\le4$.
These avoid $I^+$ by the displayed bounds. This proves (6)
without a restriction on the gaps $g_i$.

## 3. Prime dilations

Fix one of the chosen primes $b$. Write $G_t=2^{E_t}y_t$
and let $T$ shift time forward.
For $A=\sum_h d_h 2^{-p_h} T^h$ we have
$U_t=2^{1-m_t}(AG)_t$. At dates $L/10\le t\le L/3$
with $u_t\in I$, every evaluation of $AG$ used in
$A^{b-1}(AG)$ is at a date from (6). Indeed the added time
is at most $(b-1)L/C$, and the phase advances modulo one
by at most $(b-1)w/P<w$, staying in $I^+$. Therefore
$(A^bG)_t=0$ at these dates. Reduce modulo the odd prime
$b$. The coefficients have only powers of two as
denominators. By the binomial formula in characteristic $b$
and $x^b=x$ in the prime field,
$$
        U^{(b)}_t=2^{1-m_t}\sum_h d_h 2^{-bp_h}G_{t+bh}
                         \equiv0\pmod b .                     \tag{7}
$$
The left side is integral by (3).

For successive visits to $I$ in this time range, say $t$
and $t+r$ with $r\le B$, put $F_i=m_{t+i}-m_t$. Then
$$
 2^{F_r} U^{(b)}_{t+r}-3^r U^{(b)}_t
     =\sum_{i=0}^{r-1}3^{r-1-i}2^{F_i}V^{(b)}_{t+i}.
$$
The left side is divisible by $b$ by (7). The right side
has absolute value at most $8(4^r-3^r)<b$ by $F_i\le2i$.
Thus both sides vanish. From first to last visit the span
is $\gg L$, so a power of three with exponent $\gg L$
divides the final $U^{(b)}$. By (5) this forces zero.
Using (3) there, dividing by $X2^{1+u_t}$ and applying
$\eta_i=O(\Delta)$ yields, for every chosen prime,
$$
                    \left|\sum_h d_h 2^{bv_h}\right|
                          \ll\Delta .                         \tag{8}
$$

## 4. From powers to polynomial coefficients

For the two tuples form the monic polynomials $F,G$ of
degree eight with roots $x_i=2^{v_{h_i}}$ from their
respective shifts, counted with multiplicities. We show
that corresponding coefficients differ by $O(\Delta)$.

For one tuple let $e_j$ be the elementary symmetric
functions of $z_i=x_i-1$, and $s_k=\sum_i z_i^k$.
For $E(t)=\prod_i(1-z_i t)=1+\sum_{j=1}^8(-1)^j e_j t^j$,
the formal identity
$$
             \sum_{k\ge1}s_k t^k=-tE'(t)/E(t)
$$
follows by summing geometric series. In particular every
$s_k$ for $k\ge1$ is polynomial in the $e_j$, with linear
part $(-1)^{k-1}k e_k$ for $k\le8$ and zero linear part
otherwise. Conversely, for a list of $u$ numbers the first
$u$ power sums recover all $u$ coefficients, by multiplying
through by $E$ and comparing coefficients successively.

The vector of the eight sums $\sum_i(1+z_i)^b$ has linear
part in the $e_j$ with matrix
$$
                 M_{bj}=(-1)^{j-1}j\binom bj,\qquad
                          1\le j\le8 .
$$
It is invertible. A linear combination of the columns
vanishing at the eight primes gives a polynomial in $b$
of degree at most eight vanishing also at zero. The column
polynomials have distinct degrees, so the combination is
trivial. On a small ball around zero the nonlinear terms
have Lipschitz constant less than $1/(2\|M^{-1}\|)$ since
their derivatives vanish at zero. Choose $w$ small enough
that all tuples lie in this ball in $e$-coordinates.
Subtract the two expansions and use (8). The difference
of the vectors of $e_j$ is $O(\Delta)$. Translation of the
polynomial variable by one gives the desired coefficient
bound. This argument works also at repeated roots.

## 5. Local moments at a rational approximation

Use Section 1 with $M=L$ and put $\sigma=q\lambda-p$.
Our only external input is
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014), Theorem 1, p. 266]]
(statement checked, proof assumed). For every $\delta>0$
and integers $a_0,a_1,a_2$ of sufficiently large
$H=\max(|a_1|,|a_2|)$ depending on $\delta$, it gives
$$
      |a_0+a_1\ln 2+a_2\ln 3|\ge H^{-4.1163051-\delta}.
$$
Use $(a_0,a_1,a_2)=(0,-p,q)$ and $\delta=1/100$.
We have $H\asymp q\to\infty$, so division by $\ln 2$ gives
$$
                   q^{-4.13}\ll|\sigma|\le1/L .              \tag{9}
$$

Label a shift by $a_h=hp-qp_h$. Then
$$
       v_h=\frac{a_h+h\sigma}q,\qquad |h\sigma|\le1/C .
$$
There are $O(q)$ possible integer labels, all nonnegative
since $v_h\ge0$. Each fixes $h$ modulo $q$ and has $O(L/q)$
possible shifts. Fix any label $d$ used by either tuple.
Its center $z_d=2^{d/q}$ has distance at least $(\ln 2)/q$
from every other center. The shifts of label $d$ give
roots at distance at most $2/(Cq)$ from $z_d$, by the mean
value theorem. On the circle with center $z_d$ and radius
$\rho=1/(4q)$, distances to all roots are therefore at
least $1/(5q)$.

We give an elementary calculation on this circle. In
particular it will show that the number of roots with label
$d$ agrees for the two tuples. For $|z-z_d|=\rho$,
$$
 \left|\frac{F'(z)}{F(z)}-\frac{G'(z)}{G(z)}\right|
       \ll \Delta q^9 .                                       \tag{10}
$$
Indeed $|F|\ge(5q)^{-8}$ and $|G'/G|\le40q$ by summing
the reciprocals of the root differences. The numerator
$F'-G'-(F-G)G'/G$ after putting $F$ in the denominator
is $O(\Delta q)$ by Section 4 and boundedness of $z$.

Write $h=h_0+qk$ for shifts with this label, with
$0\le h_0<q$. Then $0\le k\le L/q$. For $0\le j\le8$
set
$$
 W_j(z)=\left(\log(z/z_d)-h_0\sigma/q\right)^j ,
 \qquad W_0=1 .
$$
Use the convergent series
$\log(1+u)=\sum_{i\ge1}(-1)^{i-1}u^i/(i\ln 2)$
at $u=(z-z_d)/z_d$, obtained by integrating the geometric
series. It agrees with the binary logarithm at positive real
arguments near one. On the circle $|W_j|\ll q^{-j}$ by
$|\sigma|\le1/L$.

Average over $\xi=\exp(2\pi\mathrm i t)$ for uniform
$t\in[0,1]$, with $z=z_d+\rho\xi$. For each root $x$,
the mean of
$$
                         W_j(z)\frac{\rho\xi}{z-x}
$$
equals $W_j(x)$ if $|x-z_d|<\rho$ and zero otherwise.
Indeed in the first case the fraction expands as
$\sum_{i\ge0}((x-z_d)/\rho)^i\xi^{-i}$, in the second
as a series with only positive powers of $\xi$. All
series converge absolutely and the mean selects the
constant term. Inside the circle $W_j(x)=(k\sigma)^j$
for $j>0$. Thus averaging the difference of logarithmic
derivatives with weight $\rho\xi W_j$ and applying (10)
gives, for the difference $D_j(d)$ of the two sums of
$k^j$ at this label, counting entries for $j=0$,
$$
       |\sigma|^j |D_j(d)|\ll\Delta q^{8-j},\qquad
       |D_j(d)|\ll\Delta q^{8+3.13j}.                         \tag{11}
$$
In particular $D_0(d)=0$ for large $X$ by integrality
and $\Delta=o(L^{-10})$. The estimates are uniform over
the tuples and labels.

## 6. Counting the equal sums

Write $\alpha=\log q/\log L$. We bound the number of
ordered pairs of eight-tuples giving equal sums of histories
by $O(L^8)$. First suppose $\alpha\le4/5$. In the following
table $D_j(d)=0$ for $1\le j\le r$ at every occupied label.
Indeed each upper endpoint times $8+3.13r$ is below ten,
so (11) is $o(1)$.
$$
 \begin{array}{c|c}
               \alpha & r\\ \hline
  [0,3/10] & 8\\
  (3/10,21/50] & 5\\
  (21/50,1/2] & 3\\
  (1/2,4/5] & 1
 \end{array}
$$

Consider a group of $u$ shifts on each side with common
label. Its total number of choices, including the label,
is at most
$$
                O\!\left(q(L/q)^{2u-\min(u,r)}\right)
                     =O(L^u).
$$
In fact, fix all entries on the first side and all but
$\min(u,r)$ on the second. Their missing power sums
determine the remaining multiset by Section 4, costing
at most $u!$ orders. If $u\le r$ the bound follows from
$q^{1-u}\le1$. Otherwise it requires
$\alpha\ge(u-r)/(2u-r-1)$. For $u>r$ this fraction is
nondecreasing in $u$. Its values at $u=8$ for $r=5,3,1$
are $3/10,5/12,1/2$, at most the respective lower endpoints.

Now suppose $\alpha>4/5$. Join occupied labels whose
centers are at distance at most $q^{-1/2}$, taking
connected components. In an isolated label with one
entry per side, let $x$ be the first root and $x'$ the
second. We have $|G(x)|=O(\Delta)$ since $F(x)=0$.
All seven other factors have size $\gg q^{-1/2}$, so
$|x-x'|\ll\Delta q^{7/2}$. Unequal shifts at this label
would give distance at least $(\ln 2)|\sigma|\gg q^{-4.13}$
by the mean value theorem. This is impossible since
$\Delta q^{7/2+4.13}=o(1)$. Thus these two entries are
identical and cost $O(L)$ choices.

For a component of $j$ labels with $u\ge2$ shifts per
side in all, the count is at most
$$
      O\!\left(q^{1+(j-1)/2}(L/q)^{2u}\right)=O(L^u).
$$
Choose the first label in $O(q)$ ways. Along a spanning
tree each further label has $O(\sqrt q)$ choices by
the spacing of centers. Then choose all shifts. Since
$j\le u$, the bound requires at most
$\alpha\ge 2u/(3u-1)$, true for $u\ge2$.

There are only boundedly many assignments of the sixteen
positions to groups, components and trees. Multiplying the
bounds gives $O(L^8)$ pairs as asserted.

## 7. The moment bound

On the $N$-dimensional unit torus with probability measure,
let $S(\xi)=\sum_h\exp(2\pi\mathrm i\,\xi\cdot H_h)$.
The sum runs over shift indices, even when histories repeat.
By orthogonality $\int |S|^{16}$ counts exactly the pairs
in Section 6. Flip the bits at each coordinate independently
with probability one half, using the same flips for every
shift. In each flipped position a sum of eight bits changes
from $a$ to $8-a$, so the integral is unchanged.
At fixed $\xi$ the mean of the new sum is
$J\prod_{j=1}^N\frac{1+\exp(2\pi\mathrm i\,\xi_j)}2$.
By convexity, integrating the sixteenth power of its
absolute value gives
$$
 J^{16}\left(\frac{12870}{65536}\right)^N
             \le \int |S(\xi)|^{16}\,d\xi \ll L^8 .
$$
The one-coordinate factor follows by taking the constant
coefficient, $4^{-8}\sum_{j=0}^8\binom8j^2=4^{-8}\binom{16}8$.
Since $J\gg L$, (4) now gives
$$
              8s\lambda\le(D+2w)\log(65536/12870),
$$
contradicting (2). This proves the bound.
