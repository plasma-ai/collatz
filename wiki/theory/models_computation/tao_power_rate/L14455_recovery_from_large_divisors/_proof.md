---
name: theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors/_proof
desc: |
  Short steps and a conic obstruction force decay of the
  heights. The finite-place rational Subspace Theorem bounds
  the dimension of expressions divisible by one report.
  A merger shows that the threshold is sharp.
tags: []
sources: []
created: 2026-12-23T04:20:13Z
updated: 2026-12-23T04:28:01Z
---

# theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors/_proof

***

We prove the
[[theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors/_index|sharp recovery threshold of L14455]]
using Evertse's finiteness theorem for sums of units and the
finite-place rational Subspace Theorem. The first forces large
total gaps in blocks of a suitable fixed length starting
at large height. The second excludes arbitrarily
long ambiguity by counting independent expressions divisible
by the same report. All logarithms are binary.

## 1. Two starts with the same reports

Write $x_i,y_i$ for the successive positive odd sites and
$g_i,h_i$ for their gaps, so that
$$
       2^{g_i}x_{i+1}=3x_i+1,\qquad 2^{h_i}y_{i+1}=3y_i+1 .
$$
We first use the threshold $c=1/3$. The odd successor of
one is one. At each date a shared
report $r_i$ divides both sites, with
$\max(x_i,y_i)\le3r_i^2$. For a single transition write
the sites as $ru,rv$ and the next sites as $RU,RV$ using
the two reports $r,R$. Thus $u,v\le3r$, $U,V\le3R$ and
$\gcd(3r,R)=1$. Put $q=2^{\min(g,h)}$. Subtraction gives
$qR\mid u-v$. At distinct sites we therefore have
$$
 u-v=qRt,\qquad t\ne0,\qquad 3r>qR|t|,\qquad
 (2^g/q)U-(2^h/q)V=3rt .                                       \tag{1}
$$
If the next sites coincide we may replace the second
report $R$ in (1) by that common site, which is itself
an admissible divisor. Then $qR\ge3r+1$, impossible. Thus distinct starts remain
distinct. Equal gaps would make $t$ even and
$3R>|U-V|=3r|t|$, forcing $qt^2<3$, also impossible.

Swap the tracks if necessary so that $g>h$, reversing the
sign of $t$ in (1) upon a swap. Put $A=2^{g-h}$.
For $t<0$ we get $r|t|<R$, so $r<R$. It remains to treat
$t>0$. In this case $rt<AR$, whence $qt^2<3A$. Therefore
$q/2\mid A$ since both $q,A$ are powers of two. From $qRV=3rv+1$
and (1) we get $V>tv$ and $AUv=Vv+t(qRV-1)$. Hence $q/2$
divides the positive integer $Vv-t$ and
$q/2\le Vv-t<Vv$. This gives $3rv<2RV^2v$.
Both signs give the reverse bound
$$
                          r<6R^3 .                              \tag{2}
$$

## 2. No fixed pair can share reports forever

A short step has gaps summing to three. Name the larger
site first, so $u>v$. Type A has gaps $(2,1)$ and type B
has gaps $(1,2)$. With this ordering (1) gives $t=1$.
Indeed in A we have $rt<2R$, and in B we have $rt<R$,
giving $t^2<3$ and $t^2<3/2$ respectively. Thus
$$
             u-v=2R,\qquad r/2<R<3r/2 .                       \tag{3}
$$
In A we have $2U-V=3r$. If $V\ge U$, then $V\ge3r$ and
$R\ge r$, so $v\le3r-2R\le R$ and
$2RV=3rv+1<6rR$, a contradiction. In B, $U-2V=3r$,
so $U>V$ and $R>r$. Thus both types preserve the order.

Suppose three successive steps are short, with reports
$r,a,b,c$ at dates $i$ through $i+3$. We show there is
no common report at date $i+4$. Number the sites in this
calculation from zero at date $i$.
For the first two steps let $\epsilon=1$ for first type A
and $-1$ for first type B. The quotients at report $a$
satisfy $U-V=2b$, so the first step gives
$$
 (U,V)=
 \begin{cases}
 (3r-2b,3r-4b)&\text{in A},\\
 (4b-3r,2b-3r)&\text{in B}.
 \end{cases}                                                    \tag{4}
$$
From $2^h aV=3rv+1$ and $b\mid3aV+1$ we obtain
$3r\mid8ab+\epsilon$ and $b\mid9ar+\epsilon$.
In particular $\gcd(3r,b)=1$. Therefore
$$
                    K=\frac{9ar+8ab+\epsilon}{rb}              \tag{5}
$$
is an integer divisible by three, and even by parity.
We have $9<K<30$. Indeed $a/b>2/3$, $a/r>1/2$ give
$K>10-1/(rb)\ge9$, and $a\le2b-1$, $2a\le3r-1$ give
$K\le30-9/b-4/r+1/(rb)$.

Use (4) again, with $a,c$ in place of $r,b$, for the
quotients at report $b$. In the transition from $a$ to
$b$, equating $3aV+1$ to $2$ or $4$ times the smaller
arrival gives
$$
 9ar+\epsilon=
 \begin{cases}
 18ab-8bc&\text{if the first two types agree},\\
 8bc&\text{if they differ}.
 \end{cases}
$$
Thus $Kr$ is $26a-8c$ or $8(a+c)$ respectively.
In the latter case $16\mid K$, impossible. In the former
case $K$ has exactly one factor of two, forcing $K=18$.
Then $4c=13a-9r$ gives $a\equiv r\bmod4$, while (5)
gives $ar+\epsilon\equiv2\bmod4$. Hence $\epsilon=1$,
and the first two types are AA.

Now use (5) for the last two short steps, starting with
type A, so the sign is again positive. Their integer $K'$
satisfies
$$
 K'ac=9ab+8bc+1=a(27b-9r)
$$
by $4c=13a-9r$ and $1=18rb-9ar-8ab$. Since $3\nmid c$,
we have $9\mid K'$ and thus $K'=18$. This yields
$6b=13a-7r$. Positivity of the smaller quotient $3a-4c$
at $b$ gives $a<9r/10$. Set $d=r-a>0$. We have
$b=r-13d/6$ and $c=r-13d/4$, so $6\mid d$ by integrality
and $8\mid d$ by oddness of $c,r$. Put $d=24m$.
Substitution into (5) gives
$$
 3r^2-14rd-52d^2=3,\qquad z^2-13120m^2=1,\qquad z=r-56m .
$$
The negative root would give $r<0$, so $114m<z<115m$.
As $c<b$, the third type is A too. At $b$ the quotients
from (4) are $z+140m,184m-z$. At $c$ we obtain
$$
 c=z-22m,\qquad x_3=c(z+130m),\qquad y_3=c(248m-z)
$$
by $4x_3=3b(z+140m)+1$, $2y_3=3b(184m-z)+1$ and the
equation for $z^2$.

A further report $R$ would divide $z-59m$ by (1) since
the two quotients at $c$ differ by $2(z-59m)$ and $R$ is odd.
Thus $\gcd(m,R)=1$ and modulo $R$ we have
$$
  1\equiv-9639m^2,\qquad
  0\equiv3x_3+1\equiv(3\cdot37\cdot189-9639)m^2=11340m^2 .
$$
Since $11340=2^2\cdot3^4\cdot35$ and $R$ is prime to six,
$R\mid35$. Yet
$x_3=1+10260m^2+108zm\equiv1\bmod8$ since $m(m+z)$ is even.
So $x_4=(3x_3+1)/4>3\cdot35^2$ by $z>114m$, impossible.

In an infinite ambiguous pair neither track could reach
one. The other site would then be three and would next
give five, incompatible with one. Thus neither could visit
three or five either. All sites are at least seven. In
every three successive steps the two gap sums add to at
least ten since the gaps always differ and the three steps
cannot all be short. Consequently
$$
          \frac{x_{i+3}y_{i+3}}{x_i y_i}
               \le(3+1/7)^6/2^{10}<1 .
$$
Iteration contradicts positivity and integrality. In
particular, if distinct starts give common records of lengths
tending to infinity, their maximum initial size must tend to
infinity. Otherwise some fixed pair recurs for unbounded
lengths and the full common divisors work forever.

## 3. A fixed block forces large total gaps

Write $X=x_0$, $Y=y_0$, $M=\max(X,Y)$, and let
$G_i=\sum_{j<i}g_j$, $H_i=\sum_{j<i}h_j$. We claim that
for some fixed integer $l\ge4$ and constants $\rho>0,M_0$,
any ambiguity through $l$ transitions with $M>M_0$ satisfies
$$
                         G_l+H_l\ge\rho\log M .                 \tag{6}
$$
Otherwise for each fixed $l$ we have examples with $M\to\infty$
and $G_l+H_l=o(\log M)$. Put $P_0=(0,0)$ and
$$
 P_i=\sum_{j<i}3^{-j-1}(2^{G_j},2^{H_j}),\qquad Z=(-X,-Y).
$$
Unfolding the two recurrences gives
$$
               P_i-Z=3^{-i}(2^{G_i}x_i,2^{H_i}y_i).             \tag{7}
$$
For $0\le i\le l$ the centers $P_i$ have bounded denominators
and numerators of size $M^{o(1)}$. Tracking the larger start
in (7) gives $r_i\ge M^{1/2-o(1)}$. We have $P_i\equiv Z$
modulo $r_i$ since $P_0$ is integral and $3\nmid r_i$ for
$i>0$. Thus $\gcd(r_i,r_j)$ for $i<j$ divides the numerator
of the positive first coordinate of $P_j-P_i$, and is at most
$M^{o(1)}$.

For $e=1,2$ take any integer polynomial in two variables
of degree at most $e$, with coefficients of size $M^{o(1)}$,
vanishing at $2e+1$ centers. Its value at $Z$ is divisible
by the least common multiple of the corresponding reports,
at least $M^{e+1/2-o(1)}$. Indeed one can divide the product
of the reports by the product of all their pairwise greatest
common divisors for a lower bound, prime by prime. The value
is at most $M^{e+o(1)}$ in absolute size, so it vanishes.
Reduction at every other center then forces zero there too
since the numerator at each has size $M^{o(1)}$.

The first two increments have different slopes by $g_0\ne h_0$.
Hence no three centers are collinear for large $M$. Otherwise
the line through them, with coefficients from cleared minors,
would contain all the centers. Five centers determine a conic
up to scalar. Indeed the five evaluation rows on the six
monomials of degree at most two have rank five, since for each
point the product of the lines pairing the other four separates
it. The minors again give small coefficients. Thus a conic
contains all the centers. It is nonsingular since two lines
even over the complex numbers cannot cover the first five.

We bound the length of any such configuration independently
of the gaps. For its equation $F$ write $M_F$ for the symmetric
matrix in homogeneous coordinates $(u,v,1)$ and choose a
nonzero coefficient $q_j$ of $u^{2-j}v^j$. If all three
were zero, the first two rows of $M_F$ would be supported
only in the final column, contradicting nonsingularity.
The ratio
$I(F)=q_j^3/\det M_F$ is independent of scalar normalization.
At each $0\le i\le l-4$ use the same $j$ in the equation
$$
 F_i(u,v)=F\big(P_i+3^{-i}(2^{G_i}u,2^{H_i}v)\big).
$$
A translation and axis scales $\lambda,\mu$ multiply the
determinant by $(\lambda\mu)^2$ and the chosen coefficient
by $\lambda^{2-j}\mu^j$. In particular this coefficient
remains nonzero and
$$
       I(F_i)=I(F_0)2^{(4-3j)G_i+(3j-2)H_i}3^{-2i}.             \tag{8}
$$

Compute $F_i$ up to scalar by the five local centers beginning
at $i$. By the definition of $P_i$ each local coordinate is
a sum of at most four powers of two divided respectively by
$3,3^2,3^3,3^4$. Form the signed minors, then the cube and
the determinant in $I$. After clearing bounded denominators
from these powers of three and the halves in the symmetric
matrix, numerator and denominator are sums of boundedly many
terms $\pm2^u3^v$ with $u,v\ge0$ and $v$ bounded absolutely.
Here we expand all products, retaining repeated terms.

Clear both denominators and any negative power of two in (8).
Each nonzero side has boundedly many signed terms of the
same form, with exponents at three equal to $2i+O(1)$ on
one side and $O(1)$ on the other. Split their difference into minimal
nonempty vanishing subsums. One subsum meets both sides since
neither side vanishes. Divide its signed terms by their common
greatest common divisor. The maximum term count over the
three choices of $j$ bounds the subsum length absolutely.
For each possible length from two to this bound,
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1]]
gives only finitely many such tuples. They are primitive, with
no proper nonempty vanishing subsum, and only the primes two
and three occur, so the product in that corollary is one.
The differences of valuations at three in the subsum are
therefore bounded absolutely, unchanged by the division.
Thus $i\le i_0$ for one absolute integer $i_0$. Now fix
$l=i_0+5$. The assumed failure of (6) gives a sequence for
this one length. Taking $i=l-4$ for a sufficiently large
member contradicts the bound. This proves (6).

## 4. Heights along a sequence of ambiguous pairs

Assume henceforth that common records for distinct starts
have unbounded lengths. Take a sequence with lengths tending
to infinity and write $L=\log M\to\infty$ by Section 2.

We specify a single subsequence for working with rational
sequences. For $p/q$ in lowest terms with $q>0$ write
$h(p/q)=\log\max(|p|,q)$. Start with all the $x_i,y_i,r_i$
and $2^{G_i},2^{H_i}$ at fixed dates and rational constants.
Ignore the finite initial segments where a date is absent.
Close under rational operations, numerator, denominator and
$u\mapsto2^{v_2(u)}$, defining inversion and the last operation
arbitrarily at zero, say as zero. These countably many
expressions have height $O(L)$ each. Indeed $x_i\le2^i X$,
$2^{G_i}x_i\le4^i X$, with the same bounds on the other track,
and each closure operation preserves the height bound.

Pass diagonally so that each expression is eventually zero
or eventually nonzero, and for the latter expressions
$$
              h(u)/L,\qquad v_2(u)/L,\qquad \log|u|/L
$$
all converge. Each quantity is bounded for a fixed nonzero
expression. Modulo eventual equality the sequences thus form
a field. In particular any fixed rational relation among them
holding on a further infinite subsequence holds eventually.
Consequently restriction to such a subsequence preserves
the field operations, independence and all the limits above.
Use $\nu(u)=\lim v_2(u)/L$ and $\nu(0)=+\infty$. This valuation
adds under products and has the minimum rule for sums with
unequal valuations, by the corresponding properties at two.

Set $a_i=\lim(\log x_i)/L$, $b_i=\lim(\log y_i)/L$ and
$\lambda_i=\lim(\log r_i)/L$. Both site heights are
nonincreasing in $i$ on this scale. Since $M\le3r_0^2$,
(2) gives
$$
                \min(a_i,b_i)\ge\lambda_i\ge1/(2\cdot3^i).
                                                                    \tag{9}
$$
In particular (6) applies starting at each fixed date for
all sufficiently large $L$. On that block each update before
division increases a site by at most a factor four. Thus,
decreasing $\rho$ to at most one,
$$
  a_{i+l}+b_{i+l}\le a_i+b_i-\rho\max(a_i,b_i)
                   \le (1-\rho/2)(a_i+b_i) .
$$
So $a_i+b_i\le C e^{-\eta i}$ for some fixed $C,\eta>0$.

Put $\alpha=a_0$, $\beta=b_0$, and let $(S_n,T_n)=-P_n$.
By (7)
$$
 X-S_n=3^{-n}2^{G_n}x_n,\qquad Y-T_n=3^{-n}2^{H_n}y_n .
                                                                    \tag{10}
$$
Since $3^nX\le2^{G_n}x_n\le4^nX$ and $x_n$ is odd,
$$
       \nu(X-S_n)=\lim G_n/L=\alpha-a_n=:\gamma_n .
$$
Likewise $\nu(Y-T_n)=\lim H_n/L=\beta-b_n=:\zeta_n$.
As $n$ increases the two sequences of weights approach
$\alpha,\beta$ from strictly below. Each level occurs only
finitely often.

## 5. Algebraic dependence forces an affine relation

The elements of height $o(L)$ form a subfield $k$. Its nonzero
elements have valuation zero. Let $\mathcal R$ be the ring of
finite sums of terms $c2^p$, where $c\in k$ and $2^p$ belongs
to the sequence field with integer exponents $p=O(L)$ of
either sign. Let $K$ be its fraction field. A nonzero term
has valuation and limiting real log size on scale $L$ both
equal to its weight $\lim p/L$. Terms of the same weight
combine into a single term since the ratio of their powers
of two has height $o(L)$. After removing zeros, the smallest
weight gives the valuation of a sum. Its scaled real log size
is at most the largest weight. The odd part of its denominator
has log size $o(L)$.

Conversely suppose $u\ne0$ has odd denominator part of log
size $o(L)$ and
$$
                       \lim(\log|u|)/L\le w\le\nu(u).
$$
Then $u$ is a single term. Indeed $u2^{-v_2(u)}$ has the
same odd denominator part and no two in its denominator.
Its numerator therefore has log size $o(L)$ as well, so
this quotient belongs to $k$.

Neither $X$ nor $Y$ belongs to $\mathcal R$. For $X$ the
truncations $S_n$ contain successive weights $\gamma_i$ for
$i<n$, and every completed group of equal weights has
nonzero coefficient since its terms all have the same sign.
A finite expression for $X$ would miss some such weight.
Choose $n$ with $\gamma_n$ strictly above it. Then
$\nu(X-S_n)$ would be at most the missed weight, contrary
to (10). The argument for $Y$ uses the $\zeta_i$.

We claim that each of $X,Y$ is transcendental over $K$,
and that either they are algebraically independent over $K$
or there is a relation
$$
                    AX+BY=E,\qquad E\in\mathcal R,               \tag{11}
$$
where $A,B$ are nonzero single terms. A relation with just
one nonzero coefficient of this kind is already excluded
since its inverse is a single term.

Suppose there is no such relation. For each nonconstant
polynomial $P$ over $\mathcal R$ we show by induction on
degree that, with values taken at $(X,Y)$,
$$
        \nu(P)<\tau=\min\{\nu(P_X)+\alpha,\nu(P_Y)+\beta\}.
                                                                    \tag{12}
$$
A nonzero constant has nonzero value. Thus by induction
every nonzero first derivative polynomial has nonzero value
and $\tau$ is finite. For every nonzero partial derivative
$P_{ij}$ of orders $i,j$ with $i+j\ge2$,
$$
              \nu(P_{ij})+i\alpha+j\beta>\tau .
$$
Indeed apply (12) successively starting at a first derivative
from which $P_{ij}$ descends. This gives the strict inequality
also with the weighted valuation of that first derivative
in place of $\tau$. Factorials have valuation zero.

Fix $n$ large enough for these finitely many strict bounds
to persist on replacing the weights on the left by
$\gamma_n,\zeta_n$. We also require, for each nonzero first
derivative, that the positive-order terms of its Taylor
expansion at $(X,Y)$ evaluated at $(S_n,T_n)$ have higher
valuation than its constant term. This is possible by the
same strict inequalities relative to that derivative.
Consequently $A'=P_X(S_n,T_n)$ and $B'=P_Y(S_n,T_n)$
in $\mathcal R$ preserve the two derivative valuations.
We have
$$
 P(X,Y)=P(S_n,T_n)+A'(X-S_n)+B'(Y-T_n)+E',
                  \qquad \nu(E')>\tau .
$$
In fact expanding the right-hand polynomial terms back at
$(X,Y)$ cancels all first-order terms and leaves only terms
of order at least two beyond $P(X,Y)$, with the strict bounds
just obtained.

If (12) fails, the affine expression on the right has
valuation at least $\tau$. Keep just the lowest-weight
term of each derivative coefficient attaining the minimum
in (12), and keep zero for any other coefficient. Call
these $A,B$. At least one is nonzero. With $A',B'$ now
fixed choose $m$ so large that
$$
  \nu((A'-A)(X-S_m))>\tau,\qquad
  \nu((B'-B)(Y-T_m))>\tau .
$$
This is possible since the discarded weights plus the
respective $\alpha,\beta$ strictly exceed $\tau$. Absorbing
$(A'-A)S_m,(B'-B)T_m$ into the constant gives
$\nu(AX+BY-E_0)\ge\tau$ with $E_0\in\mathcal R$. Delete
all terms of weight at least $\tau$ from $E_0$, preserving
the inequality. Now the difference, if nonzero, has scaled
real log size at most $\tau$ and odd denominator part of
log size $o(L)$. By the converse above it too belongs to
$\mathcal R$. This yields the excluded relation and proves
(12), including degree one where no higher terms occur.

Thus no nonzero polynomial over $\mathcal R$ vanishes, and
clearing coefficient denominators gives independence over
$K$. For a polynomial in only one variable the same induction
uses only the exclusion of a relation with one nonzero
coefficient. This proves individual transcendence even when
(11) holds.

## 6. Independent expressions divisible by one report

Take $d$ integer sequences $z_j$ in our field, independent
over $\mathbb Q$, with bounds
$$
 \lim\frac{\log|z_j|}{L}\le A_*,
 \qquad \lim\frac{\log(|z_j|\,|z_j|_2)}{L}\le B_* ,
$$
where $|2|_2=1/2$. Let $r$ be an odd positive integer
sequence in the field with $\lim(\log r)/L\ge\lambda>0$.
Suppose $s\ge2$ independent fixed integer rows give
combinations divisible by $r$ eventually. Then
$$
                    s\lambda\le dB_*+(d-s)A_* .                \tag{13}
$$

Let $C$ be the matrix of the rows and $w=Cz/r$. Its entries
are integer sequences independent over $\mathbb Q$. At
each of infinity and two order the columns by decreasing
local absolute value of $z_j$, fixing the two orders along
one infinite subsequence. Row reduction of $C$ in each
order gives invertible rational row operations, hence a
basis of fixed rational linear forms on $w$ at that place.
Each form has local absolute value at most a fixed constant
times that of its pivot $z_j$ divided by $|r|_v$, because
all earlier columns vanish on that row.

At infinity omitting the nonpivot columns costs nothing
in an upper bound by the product of all $|z_j|$ since the
$z_j$ are eventually nonzero integers. At two the omission
costs at most $2^{((d-s)A_*+o(1))L}$ by
$v_2(z_j)\le\log|z_j|$, and $|r|_2=1$. The product of the
absolute values of all forms at both places is at most
$$
                   2^{(dB_*+(d-s)A_*-s\lambda+o(1))L}.
$$
If (13) failed, put $\kappa=s\lambda-dB_*-(d-s)A_*>0$
and $\delta=\kappa/(2(A_*+1))$. Since $A_*\ge0$ and
$1\le\|w\|_\infty\le2^{(A_*+o(1))L}$, the product is at most
$\|w\|_\infty^{-\delta}$ for sufficiently large $L$. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity and two applies in dimension $s$ to these
eventually nonzero integer vectors without primitivity.
One of finitely many proper rational subspaces would contain
$w$ infinitely often. The diagonal choice in Section 4 makes
the resulting fixed rational relation eventual, contradicting
independence. This proves (13).

We will use (13) with monomials. For each large integer $n$,
given $O(n)$ integer sequences as generators, let $V_j$ be
the rational span of all their monomials of total degree
at most $j$, including one. Put $d_j=\dim V_j$. We only
need monotonicity and $1\le d_j\le(j+1)^{O(n)}$. For
$D=n^4$, $J=n^6$, there is $J\le k\le2J$ with
$$
 d_{k+2D}\le2d_k,\qquad
 d_{k+D}-d_{k+D-1}\ll d_k n\log n/J.                             \tag{14}
$$
Indeed the nonnegative increments of $\log d_j$ up to
$2J+2D$ sum to $O(n\log n)$. The averages over $k$ of
$\log(d_{k+2D}/d_k)$ and $\log(d_{k+D}/d_{k+D-1})$ are
therefore $O(Dn\log n/J)=o(1)$ and $O(n\log n/J)$.
Choose $k$ with both quantities at most three times their
respective averages. Then $2^u-1=O(u)$ for small $u\ge0$
gives (14).

## 7. Contradiction in both cases

First suppose $X,Y$ algebraically independent over $K$. Put
$$
 \begin{aligned}
 U&=2^{G_n}x_n,& A_n&=\sum_{i<n}3^{n-i-1}2^{G_i},\\
 V&=2^{H_n}y_n,& B_n&=\sum_{i<n}3^{n-i-1}2^{H_i}.
 \end{aligned}
$$
By (10), $U-A_n=3^nX$ and $V-B_n=3^nY$. In particular
$U,V$ are algebraically independent over $K$. Use the
$2n$ powers of two in $A_n,B_n$ as generators in (14).
Multiply a monomial basis of $V_k$ by every $U^iV^j$ with
$0\le i,j\le D$. These $d=d_k(D+1)^2$ integer sequences
are independent over $\mathbb Q$. Indeed grouping a rational
relation by the two exponents gives coefficients in $K$,
which must all vanish, and the original basis is independent.

Formally replacing $U,V$ by $A_n,B_n$ gives a rational
linear map to $V_{k+2D}$. Its kernel has dimension
$s\ge d-2d_k$. Clear fixed denominators in a basis of
kernel rows. Each resulting combination at the actual
$U,V$ is divisible by $r_0$ since the substituted value
vanishes eventually and both differences are multiples
of $r_0$. Every generator and both $U,V$ have scaled log
size at most one. The generators have odd part one. Thus
in (13) we can take
$$
 A_*=k+2D,\qquad B_*=D(a_n+b_n),\qquad \lambda=1/2 .
$$
But $s/d\to1$, $B_*\to0$ by exponential decay, and
$$
          \frac{d-s}{d}A_*\le\frac{2(k+2D)}{(D+1)^2}\to0
$$
as $n\to\infty$. This contradicts (13) for sufficiently
large fixed $n$.

Now suppose (11) holds. If $E\ne0$, use date $t=0$.
Otherwise write $Y=aX$ with $a$ a single term, $a\ne1$
since the starts are distinct. Use $t=1$ and the identity
$$
                     2^{h_0}y_1-a2^{g_0}x_1=1-a\ne0 .
$$
At the chosen date we have a combination of $x_t,y_t$
with single-term coefficients equal to a nonzero element
of $\mathcal R$. Clear the small-height rational coefficient
denominators on both sides and multiply by a common power
of two to make all exponents nonnegative. Use the product
of the denominators of the finitely many powers of two on
both sides. The denominator of $2^p$ is $2^{\max(0,-p)}$,
in the field by the closure in Section 4.
This gives a nonzero integer sequence
$$
       W=\sum_{j=1}^m c_j2^{p_j},\qquad r_t\mid W ,               \tag{15}
$$
where $m$ is fixed, $c_j$ are nonzero integer sequences
of height $o(L)$ and $0\le p_j=O(L)$. Both coefficients
of $x_t,y_t$ are now integral.

Use $n$ further steps on the first track, writing now
$$
 U=2^{G_{t+n}-G_t}x_{t+n},\qquad
 A_n=\sum_{i<n}3^{n-i-1}2^{G_{t+i}-G_t}.
$$
Then $U-A_n=3^n x_t$. Thus $U$ is transcendental over
$K$ since $x_t$ is an invertible affine function of $X$
over $K$ by (10). Use as generators the $n$ powers of two
in $A_n$ and the $m$ terms in (15). All are in $K$. Their
scaled log sizes and that of $U$ are bounded by some fixed
$C_0\ge1$ independent of $n$, by (10) and the fixed choice
in (15). The generators have odd parts of log size $o(L)$.

Multiply a monomial basis of $V_k$ by $1,U,\ldots,U^D$,
obtaining $d=d_k(D+1)$ independent integer sequences.
Substitute $A_n$ for $U$ and take the image in
$$
                          V_{k+D}/W V_{k+D-1}.
$$
This quotient is defined since $W\in V_1$, and multiplication
by $W$ is injective. Hence the kernel dimension $s$ satisfies
$d-s\le d_{k+D}-d_{k+D-1}$. For each kernel basis row the
substituted value is $W$ times a fixed rational combination
of integer monomials. Clear the fixed denominators of the
row and of that combination. By (15) and $r_t\mid U-A_n$
the value at the actual $U$ is divisible by $r_t$.
In (13) we can now take
$$
 A_*=C_0(k+D),\qquad B_*=D a_{t+n},\qquad
 \lambda=1/(2\cdot3^t)
$$
by (9). Again $B_*\to0$, and (14) gives
$$
       \frac{d-s}{d}A_*
          \ll\frac{C_0(k+D)n\log n}{J(D+1)}\to0 .
$$
As $s/d\to1$, this contradicts (13) as well.

In both cases the limits in $n$ only select one fixed $n$,
with $s\ge2$. The dimensions, rows, local orders and pivot
choices are fixed before applying the Subspace Theorem
along a subsequence with $L\to\infty$. Hence the lengths of
ambiguous records are bounded by an absolute constant.
Taking $N$ above that bound proves recovery. The argument
gives no effective value for the cutoff.

## 8. Sharpness

For any fixed $0<c<1/3$ take an integer $j\ge1$ and put
$s=(4^j-1)/3$. The distinct positive odd starts
$s$ and $s(3s+2)$ both admit the report
$s$ for large $j$ under the rule $r^2\ge cx$, since
$s/(3s+2)$ tends to $1/3$ from below. Their updates before
halving are $4^j$ and $(3s+1)^2=16^j$. Thus both next
reach one and report one forever. This proves sharpness
for identifying the starting integer.
