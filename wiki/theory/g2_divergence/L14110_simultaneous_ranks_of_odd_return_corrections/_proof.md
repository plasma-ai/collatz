---
name: theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_proof
desc: |
  Choose the truncation after seeing the relation. Use one
  determinant to bound the total loss at large primes.
tags: []
sources: []
created: 2026-12-19T04:05:30Z
updated: 2026-12-19T04:05:30Z
---

# theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_proof

[[theory/g2_divergence/L14110_simultaneous_ranks_of_odd_return_corrections/_index|..]]

***

## 1. Keeping the auxiliary columns

Use the notation of the card. Take any group in part 1. Use $s_0$ for
its size, reserving $m$ for a degree below. Write
$l_0,j_0$ for its first and last dates,
$H=G_{j_0}-G_{l_0}\le3G_{l_0}/(5r)$ and
$$
 D=3^H,\qquad A_i=\operatorname{sgn}(D_{j_0})3^{j_0-i}D_i,\qquad
 a=A_{j_0}>0.
$$
The [[theory/g2_divergence/L13895_odd_return_square_classes/_proof|proof of L13895]]
gives, for each selected $i<j_0$,
$$
 v_2(A_i-a)=G_i+1,\qquad |A_i-a|\le2^{G_{l_0}+1}D.             \tag{1}
$$
These are its (5) with the chosen last date as reference.

Attach the columns $1,v_3(A_i),b_i$ to $V_i$, taking $b_i$ to be
the sign bit of that proof lifted to zero or one. Its square-root
argument applies to this group since
$r\log D\le(24/25)G_{l_0}$ and $G_{l_0}/25\ge N/200>4r+1$
for large $N$. Specifically any nonempty even selection of at most
$2r$ rows summing to zero modulo two on the prime columns must
have sign-bit sum one. In an even selection the common $x$ in
the kernels of L13895 cancels. Thus the rows with just $1,b_i$
adjoined are independent modulo two.

For any odd prime $\ell\le2^{r/100}$ we show independence with
just $1,v_3(A_i)$ adjoined. Suppose a nonzero relation.
Write its nonzero coefficients in increasing order of dates $i_s$
as $1\le e_s<\ell$ for $1\le s\le w$. The two additional
coordinates, oddness and the availability of either sign give
$$
              \sum_s e_s=m_0\ell,\qquad \prod_s A_{i_s}^{e_s}=Y_0^\ell
$$
with $Y_0$ an odd integer. Negating the relation and taking
positive lifts again replaces $e_s$ by $\ell-e_s$ and $m_0$
by $w-m_0$. Choose the sign giving $1\le m_0\le w/2\le r$
and take $Y_0$ for those lifts.
Now $w\ge2$, so $i_1<j_0$. Set $G=G_{i_1}+1$ and $Q=2^G$.
By (1), $A_{i_s}=a+Qd_s$ with $d_s$ integers, $|d_s|\le D$
and only $d_1$ odd.

## 2. A strict minimum

For $1\le e<\ell$ and integer $t\ge0$, the denominator of
$\binom{e/\ell}t$ divides $\ell^{t+v_\ell(t!)}$.
For $p\ne\ell$ prime and $b\ge1$, exactly $\lfloor t/p^b\rfloor$
or $\lceil t/p^b\rceil$ of the terms $e-j\ell$, $0\le j<t$,
are divisible by $p^b$. All terms are nonzero of magnitude
below $t\ell$. Subtract the valuations of $t!$ to get
$$
 u_t=v_2\binom{e_1/\ell}t,\qquad u_0=0,\qquad
             0\le u_t\le\log(t\ell)\quad(t\ge1).
$$
Take $T=\lfloor1.02r\rfloor+1$ and choose the **first** minimizer
$t$ of $u_s-s$ over $0\le s\le T$. Since $u_T-T<-r$ eventually,
$t>r$. Put $m=t-1$, $Y=a^{m-m_0}Y_0$,
$$
 f(z)=\prod_s(1+d_s z)^{e_s},\qquad
 f^{1/\ell}=\sum_{j\ge0}c_j z^j,\qquad F(z)=\sum_{j\le m}c_j z^j
$$
with constant term one. Every term in $c_t$ using $k>0$ degrees
away from the first factor has valuation at least $u_{t-k}+k>u_t$.
Hence $v_2(c_t)=u_t$. The choice of truncation is made after the
relation, and the power of $a$ permits changing it.

Put $B=\ell^{m+v_\ell(m!)}$, $R=Ba^m F(Q/a)$, integral by the
denominator bound and multinomial integrality. The first nonzero
coefficient of $F^\ell-f$ is $-\ell c_t$ in degree $t$. All later
coefficients are integral at two and $u_t<G$. As
$Y^\ell=a^{m\ell}f(Q/a)$ and $R,BY$ are odd,
$$
 v_2(R-BY)=v_2(R^\ell-(BY)^\ell)=tG+u_t.
$$
On the real side $\sum_j|c_j|D^{-j}\le2^w$, since the absolute
binomial series of any exponent in $(0,1)$ sums to two at one.
If $a>QD$, the convergent series evaluates to the positive root
and its tail gives $|R-BY|\le B2^w(QD)^m$. Otherwise
$|R|\le B2^w(QD)^m$ and
$|Y|\le a^{m-m_0}(2QD)^{m_0}\le2^w(QD)^m$. Both contradict
the valuation since
$$
 m\log D\le 1.02(24/25)G_{l_0},\quad
 G-m\log D\ge .0208N/8,\quad
 \log B+w+1\le1.53r^2/100+2r+1<.0208N/8
$$
eventually. This proves the first rank assertion by dropping the
two columns used in the relevant characteristic.

## 3. All primes on the same rows

Take all three extra columns. Choose an odd determinant of size
$s_0$ on these augmented rows. Its absolute value is at most
$(6N)^{2r}$ by Hadamard when $G_N<2N$. Indeed the affine formula
from the start gives $|D_i|\le3^{G_i}$, by the same correction
bound as in L13895 (5). Thus $|A_i|\le3^{G_i+j_0-i}\le3^{G_{j_0}}$
and the row one-norm is at most $2+G_{j_0}$.

For each prime $\ell>2^{r/100}$ the rank deficiency of this minor
modulo $\ell$ is at most its determinant valuation. Subtract
integer lifts of row-basis combinations to make each remaining
row divisible by $\ell$. The sum of these deficiencies is at
most $200\log(6N)$. For each such prime delete the complement
of a row basis for the minor, taking the union of the deletions.
The surviving augmented rows are independent over every prime
field. At the small primes this follows from sections 1 and 2
on the whole group. Dropping the three columns loses at most
three dimensions, completing part 1.

Under the assumptions of part 2 split $[N/8,2N)$ into $5r$
half-open geometric intervals as in L13895. Their common ratio
is at most $1+3/(5r)$. By counting the $G_i$ of unit dates
some interval contains more than $N/(25r)\ge2r$ of them.
Apply part 1 with any $2r$ of those dates. By Smith normal
form, the number of unit invariant factors is the minimum
rank over the prime fields. Indeed the first nonunit factor,
if there is one, has a prime divisor common to every later
factor. This proves part 2.

## 4. Common local ratios

In that same group the $2r-O(\log N)$ survivors lie in a
$G$-interval of length $H=O(r)$ since $G_N<2N$. Partition
into boxes of sufficiently large fixed integer width $W$. In each
box discard at most one row so that all remaining $v_3(D_i)\le W+2$.
Indeed for two unit dates $i<j$ in the box,
$3^{j-i}D_i-D_j$ is $2^{G_i}$ times a nonzero integer of absolute
value at most $2\cdot3^W$, by (1) with reference $j$ and first date $i$.
Choose $W$ large enough to leave $\gg r$ rows. Restrict to one
common value of $v_3(D_i)$ and of $b_i$ retaining $\gg r$ rows.

These dates are dense in an interval of length $O(r)$. Partition
it into intervals of a sufficiently large fixed size $L$. As
long as a fixed positive fraction of the dates remains, some
interval contains more than $3\sqrt L$ of them. Two different
unordered pairs of distinct dates there have the same sum, since
there are at most $2L$ sums. These pairs are disjoint. Remove the
four dates and repeat. By pigeonhole keep one shape up to
translation, chosen for this path and horizon, among the $\gg r$
quadruples. Their signed combinations
with coefficients $(1,1,-1,-1)$ annihilate all three extra
coordinates over the integers, since $v_3(A_i)=v_3(D_i)+j_0-i$. The supports are disjoint, so
these combined rows are independent in every prime field even
after the extra coordinates are removed. The finite union of
prime supports suffices. The maximal minors have gcd one, so
the matrix has an integer right inverse by Bezout and adjugates.
This proves the matrix assertion of part 3. Each ratio is a unit at three
by the common valuation, and is a unit at two. Multiplying an
exponent row by the valuation matrix and its right inverse
recovers that row, including modulo composite $q$. This gives
the power assertion in both directions.
