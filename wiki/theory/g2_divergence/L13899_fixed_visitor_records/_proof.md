---
name: theory/g2_divergence/L13899_fixed_visitor_records/_proof
desc: |
  Compare two shifted corrections for each start.
  Use the Subspace Theorem first on a square root and then
  on the resulting polynomial relation. Separate the two
  powers of two when the next gap grows.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)
created: 2026-12-15T16:17:51Z
updated: 2026-12-15T16:45:51Z
---

# theory/g2_divergence/L13899_fixed_visitor_records/_proof

[[theory/g2_divergence/L13899_fixed_visitor_records/_index|..]]

***

Use the notation of the
[[theory/g2_divergence/L13899_fixed_visitor_records/_index|statement]].
All logarithms are binary. First prove part 1.

## Two columns of linear factors

Write $G_u$ for the clock at the chosen visit from $u$,
$G_*=\max_u G_u$, and $H_i$ for the clock from $z$.
At odd date $i$ from $z$, write $y=z_i$, $g=v_2(3y+1)\ne2$,
$y'=z_{i+1}$. Put
$$
 \begin{aligned}
 P&=H_i+G_*, & W&=2^P, & V&=2^{P+g}, & L&=3^{i+1},\\
 a_u&=2^{G_*-G_u}3^{n_u}u, & B&=V(y'-1), & C&=4W-V .
 \end{aligned}
$$
The $a_u$ are distinct. Their valuations at two and three determine
$G_u,n_u$, hence the remaining factor gives $u$. Since
$B-C=3W(y-1)$, at $t=i+n_u$ the two factors are
$$
 \begin{aligned}
 B-C-La_u&=2^{G_*-G_u}3D_t(u),\\
 B-La_u&=2^{G_*-G_u}D_{t+1}(u).                              \tag{1}
 \end{aligned}
$$
Thus the factors represent the two individual records. They are
nonzero and, as polynomials in $B,C,L$, pairwise nonproportional.

Suppose the asserted independence fails infinitely often. On a
subsequence fix a nonempty selection of factors whose product has
even valuations outside $S$. In the cycle case the selection uses
both factors for each selected visitor. If the degree is odd,
append $L$. Pass to a subsequence with one signed squarefree part
$s$, possible since all its prime factors are in $S$. Multiplying
the selected product by $s$ gives
$$
                 R^2=F(B,C,L),\qquad \deg F=2m,               \tag{2}
$$
with $R$ integral. The polynomial has distinct linear factors up
to scalars, and $q=F(0,0,1)\ne0$. In particular it is nonsquare.

## The Subspace Theorem and power series

Use the finite-place Subspace Theorem in the form of Evertse and
Ferretti (2013), equation (1.1). We use the following consequence.
Fix a number field $K$ and an integer $n\ge2$. At each place
above infinity, two and three fix a basis of $n$ linear forms over $K$.
Use absolute values extending the rational ones, weighting each
log by $[K_v:\mathbb Q_p]/[K:\mathbb Q]$ at $v$ over $p$.
For nonzero integer vectors of length $n$, a product of all the
form values in these weighted absolute values at most
$\|v\|_\infty^{-\epsilon}$, for fixed $\epsilon>0$, puts the
vectors in finitely many proper subspaces. Indeed the product
of local norms at the chosen places is at least the projective
height since all omitted norms are at most one, and the projective
height is at most the real sup norm. An infinite subsequence in one
subspace gives a nonzero rational relation by expanding a field
relation in a rational basis of $K$.

For (2) take $K=\mathbb Q(\sqrt q)$. At each place above two,
expand the square root of $F(B/L,C/L,1)$ at the origin.
The input coordinates have binary valuations at least $P$.
The binomial series with constant term $\sqrt q$ converges for
large $P$. The valuation of every coefficient of degree $l$ is
at least $-O_F(l+1)$ by the binomial formula. Choose the sign
at each of these finitely many places on a common subsequence so
the value is $R/L^m$. The same argument applies after a fixed
linear substitution in the two coordinates.

Use the vector of all degree $D$ monomials in the variables,
followed by $R$ times all monomials of degree $D-m$, with $D$
large and fixed. After dividing the entries by $L^D$, order of
vanishing of a linear combination at the origin imposes linear
conditions on its coefficients over $K$. Choose a basis adapted
to the nested spaces defined by successive vanishing conditions.
The sum of the orders truncated at a cutoff is the integral,
up to that cutoff, of the dimensions of the spaces of forms of
at least the given order. This follows by integrating the
indicators for the individual basis elements. Multiplication
back by $L^D$ does not change valuations at two.

## Eventual cycles

Pass to one recurring $y$ and substitute $B=(3y+1-2^g)W$,
$B-C=3(y-1)W$ in (2). The two multipliers of $W$ are positive
and distinct. As a polynomial in $W/L$ after dividing by $L^{2m}$,
the right side has a simple smallest positive root. It comes
from the least selected $a_u$ and the larger multiplier, since
both factors occur for every selected visitor. The resulting
binary form is nonsquare.

Use the vector above in $W,L$, with $n=2D-m+2$. We have
$L\ll W$ by $2^{H_i}y\ge 3^i z$, and $P=O(\log L)$ since the
gaps are eventually periodic. At infinity use the coordinates.
They have log size at most $DP+O_D(1)$ with the site and visitors
fixed. At three count only the powers of $L$ in the coordinates,
with average exponent $D/2+O_m(1)$. At two, order $j$ in $W/L$
costs at most $j$ linear conditions. Thus the sum of orders
through $n-1$ is at least $n(n-1)/2$. Each order $j$ gives
valuation at least $jP-O_{D,F,y}(1)$ by the series bound.
The total log bound per coordinate is at most
$$
 DP-(n-1)P/2-(D/2+O_m(1))\log L+O_{D,F,y}(1).
$$
This is negative by a fixed multiple of $DP$ for large fixed
$D$ and then large $i$. The Subspace Theorem gives a rational
relation $A+R A'=0$, with $A,A'$ homogeneous of degrees $D,D-m$,
not both zero. Eliminating $R$ gives a nonzero homogeneous
polynomial $A^2-F(A')^2$ in $W,L$ by nonsquareness after
substitution. This contradicts the distinct ratios $W/L$.

## Escape and the first relation

If no site repeats then $y,y'\to\infty$. The sum of the reciprocals
of the first $i$ sites is $O(\log(i+1))$ by distinctness, so
$$
       2^{H_i}y=3^i z\prod_{j<i}(1+1/(3z_j))
               =3^i z\exp(O(\log(i+1))).
$$
Apply this also at $i+1$. Put $b=\log L$ and pass to a subsequence
with
$$
 \frac P b\to\lambda,\qquad \frac{P+g}b\to\mu,\qquad
       1/\log 3\le\lambda\le\mu\le1 ,
$$
using $H_i\ge i$. In units of $b$, the upper log sizes of
$B,C,L,R$ are $1,\mu,1,m$ up to $o(1)$. The valuations at two
of $B,C$ are at least $P+g,P$, respectively.

In the vector above in $B,C,L$, the length is
$n=D^2+O_m(D)$. Each variable has one third the total degree on
average in each complete set of monomials. The coordinates at
infinity cost at most $D(2+\mu)/3+O_m(1)+o(1)$ per coordinate
in units of $b$. At three the powers of $L$ contribute at most
$-D/3+O_m(1)$ in the same units.

At two weight the exponents $(j,k)$ in $B/L,C/L$ by
$\mu j+\lambda k$. Vanishing below weight $t$ costs at most
$t^2/(2\lambda\mu)+O(t+1)$ conditions by counting lattice points
in a triangle. Integrating the dimension bound up to
$T=\sqrt{2n\lambda\mu}$ gives total weight at least
$$
      (2/3)\sqrt{2\lambda\mu}\, n^{3/2}-O(n).
$$
A form of truncated order $t$ has valuation at least $(t-o(1))b$.
For the finitely many terms of degree at most $2T/\lambda+2$
use the limits defining the weights. For larger degrees the
coefficient bound and the minimum input valuation $P$ give
valuation above $Tb$ for large $i$. All basis choices are fixed
along the subsequence.

The combined log bound per coordinate divided by $b$ is at most
$$
       D(1+\mu-2\sqrt{2\lambda\mu})/3+O_m(1)+o(1).
$$
The leading coefficient is negative. Indeed $(1+\mu)^2/\mu$
decreases for $0<\mu\le1$ and $1+\lambda<2\sqrt2\lambda$
already at $\lambda=1/\log 3$. Take $D$ large first. Since the
real norm is at most $2^{Db+o(b)}$, the Subspace Theorem gives
a relation as in the cycle case. Eliminate $R$ as before and
take a rational irreducible homogeneous factor $G(B,C,L)$
vanishing on a further infinite subsequence. It depends on $L$
since $|B/C|\to\infty$ by $y'\to\infty$. None of the variables
divides $G$ since all coordinates are nonzero.

## A second application on the polynomial relation

For bounded gaps pass to one gap, so $C=(4-2^g)W$. Work with the
irreducible polynomial $J=G(B,C,L)$ itself. Otherwise pass to
$g\to\infty$ and use
$$
                 J(B,W,V,L)=G(B,4W-V,L).
$$
This remains irreducible by adjoining a variable and applying
an invertible linear change. Put $d=\deg J$ and let $r$ count
the variables. Use a new large fixed degree $D$. At each place
take the following weights for upper log sizes at infinity and
lower divisibility at two and three, in units of $b$ up to $o(1)$.
$$
 \begin{array}{c|ccc}
 \text{variables}&\infty&2&3\\ \hline
 B,C,L &(1,\lambda,1)&(\lambda,\lambda,0)&(0,0,1)\\
 B,W,V,L &(1,\lambda,\mu,1)&(\mu,\lambda,\mu,0)&(0,0,0,1)
 \end{array}
$$
Here $\mu=\lambda$ in the first row.

In degree $D$ modulo $J$, a basis consists of the monomials
not divisible by the leading monomial of $J$, by division by
one polynomial. Evaluate any one such basis on the observations.
Every other basis gives independent rational forms on this vector.
For weights $w$ and leading exponent vector $e$ the average
weight of the basis is
$$
       \frac{D}{(r-1)d}\left(d\sum_j w_j-w\cdot e\right)+O_d(1).
$$
Indeed with $N_D=\binom{D+r-1}{r-1}$ the dimension is
$N_D-N_{D-d}$ and the weight sum is
$$
   \frac{D N_D-(D-d)N_{D-d}}r\sum_j w_j-(w\cdot e)N_{D-d}.
$$

Maximize leading weight at infinity and minimize it at each
finite place. These are term orders by first comparing degree
and breaking weight ties lexicographically. The maximum at infinity
is $d$ because $C$ does not divide $G$. The minimum at three is
zero since $L$ does not divide $G$. The minimum $M$ at two is
strictly below $\mu d$ since some term contains $L$.
The total log bound per coordinate divided by $b$ is therefore
at most
$$
         \frac{D}{(r-1)d}\big(d(1-\mu)-d+M\big)+O_d(1)+o(1).
$$
The leading term is negative. Again the real norm is at most
$2^{Db+o(b)}$. The rational Subspace Theorem gives a homogeneous
polynomial vanishing on an infinite subsequence and not divisible
by $J$.

If $J$ involves $B$, eliminate $B$ by taking the resultant with
this new polynomial. The resultant is nonzero by irreducibility
and Gauss's lemma, and homogeneous by scaling all variables
together. If $J$ omits $B$, retain $J$ itself. In the bounded case
the resulting binary relation is impossible since $C/L$ takes
infinitely many distinct values.

## The three powers

In the remaining case there is a homogeneous relation in $W,V,L$.
Choose one with as few terms as possible on an infinite subsequence,
say $\sum_{j=1}^s c_j m_j=0$ with distinct monomials and nonzero
rational coefficients. No ratio of distinct monomials can repeat
infinitely often. Indeed such a ratio is $W^a V^e L^f$ with
$a+e+f=0$. Its valuation at three forces $f=0$ for repetition.
Its valuation at two then forces $e=0$ since $g\to\infty$.

Thus $s\ge3$. Use the rational vector of the first $s-1$
monomials. At each of infinity, two and three replace a coordinate
of maximum local absolute value by the form
$\sum_{j<s}c_j X_j$. Fix these choices on a subsequence. The
forms are independent. Since all monomials are units away from
two and three, the product of the form values in absolute value
over these places is
$$
      \frac{\prod_{\nu=\infty,2,3}|c_s|_\nu}{H},\qquad
      H=\prod_{\nu=\infty,2,3}\max_{j<s}|m_j|_\nu .
$$
Dividing the vector by its common divisor preserves the product
and makes the real norm $H$, since the divisor has no other
primes. This norm tends to infinity by nonrepetition of ratios.
The rational Subspace Theorem with $\epsilon=1/2$ now gives a
shorter relation infinitely often, a contradiction. This proves
part 1.

## Separation at one site

For part 2 consider two visits at dates $t,s$ from $u,v$ with
clocks $p,q$ to the prescribed $y$. Here put
$$
 \begin{aligned}
 P&=\max(p,q), & W&=2^P, & L&=3^{N+1},\\
 a&=2^{P-p}3^{t-N}u, & b&=2^{P-q}3^{s-N}v,\\
 c&=3y-1-2^{g-1}, & h&=2-2^{g-1}, & B&=c^2-h^2 .
 \end{aligned}
$$
Different visits give $a\ne b$ by the valuations at two and three.
We have $c-h=3(y-1)$ and $c+h=2^g(y'-1)$ with $y'=(3y+1)/2^g$.
Thus $c\ge |h|>0$. Put $X=Wc-La$, $Y=Wc-Lb$. Then
$$
 X^2-W^2h^2=2^{2(P-p)}3D_t(u)D_{t+1}(u)
$$
and likewise for $Y$. After removing the indicated power of two
each expression is one modulo eight as $p,q\ge2$ and
$D_{t+1}-3D_t=2^{p+1}h$. Equal records imply the same signed
squarefree part since for any odd kernel $k$ the four choices
$\pm k,\pm3k$ differ modulo eight. The product of the two
expressions is therefore an integer square $R^2$. With
$U=XY-W^2h^2$ we obtain
$$
                (U-R)(U+R)=W^2L^2h^2(a-b)^2>0.               \tag{3}
$$

Write $\Delta=|p-q|$. Since $U\equiv L^2ab\bmod W$ and
$v_2(ab)=\Delta\le P-2$, the sum of $U\pm R$ has valuation
$1+\Delta<P$. The product has valuation at least $2P$.
Thus the two valuations are unequal. Choose the sign so that
$v_2(U+R)=1+\Delta$. Then $A=(U-R)/W^2$ has dyadic denominator
at most $2^{d+1}$.

The affine orbit identity gives $0<La/W<3y$ and the same for $b$
by positivity of the correction in $2^p y=3^t u+\sum_{j<t}3^{t-1-j}2^{G_j}$.
Hence $|X|,|Y|<3yW$ and $|U|<2(3y)^2W^2$. We have $|R|<|U|$.
One factor in (3) is divisible by $L$ since $L$ is a prime power.
As $U/W^2\equiv B\bmod L$, either $A$ or $2B-A$ vanishes modulo
$L$. Both have absolute value below $6(3y)^2$ and denominator
at most $2^{d+1}$. Under the stated size test each reduced
numerator has magnitude below $L$. Thus $A=0$ or $A=2B$.

Equation (3) excludes zero. In the second case $B>0$, so $y'\ge3$.
Then $2^g\le(3y+1)/3$ gives $2c>3y$, whence $|X|,|Y|<Wc$ and
$U/W^2<B$. If $U<0$ then $A<0$. If $U>0$ then $A<2B$.
Both contradict $A=2B$.

## The last odd step into one

For $y=5$, equal clocks and $N=2$, take $c=6$, $h=-6$, $B=0$
and $L=27$. The same sign and residue arguments apply.
Both $a,b$ are odd so (3) gives
$$
             v_2(A)=2v_2(h)+2v_2(a-b)-1\ge3.
$$
Since $27\mid A$, this is a nonzero integer divisible by 216.
But $-9<X/W,Y/W<6$, so $-90<U/W^2<45$ and $|A|<180$,
a contradiction.

For $0\le r\le k$ take the two forward gaps
$e_1=2+18(k-r)$ and $e_2=3+18r$. Put
$$
       x_1=(5\cdot2^{e_2}-1)/3,\qquad u=(2^{e_1}x_1-1)/3 .
$$
Since $2^{18}\equiv1\bmod27$, $x_1\equiv13\bmod9$ and
$u\equiv17\bmod3$. These are odd positive integers prime to
six with the prescribed returns. The different second gaps
give distinct starts at one clock $5+18k$. The common-clock
result separates their records.
