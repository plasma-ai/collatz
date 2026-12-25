---
name: theory/g2_divergence/L14513_bilateral_hankel_determinants/_proof
desc: |
  Filter a bilateral sequence before taking a Hankel
  determinant. Divide by powers of z and cyclotomic factors.
  Control every translated coefficient by an assignment
  inequality and apply the product formula to one evaluation
  or to a product over conjugates.
tags: []
sources: []
created: 2026-12-24T01:19:52Z
updated: 2026-12-24T01:19:52Z
---

# theory/g2_divergence/L14513_bilateral_hankel_determinants/_proof

[[theory/g2_divergence/L14513_bilateral_hankel_determinants/_index|..]]

Use the [card's conventions](_index.md). The series converges
since $Q>1$. The proof uses the number field product formula
$\prod_v|x|_v^{\kappa_v}=1$ for $x\ne0$, the usual sum of
local degrees over each place, and the maximum modulus
principle on a complex disk. Section 8 also uses the
multiplicativity of the polynomial maximum norm at finite
places and the unit-circle formula for Mahler measure, recalled
there. Only the parity application uses
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]].

For a positive integer $N$ take
$$
 M=\lfloor\tau N\rfloor,\quad L=\lfloor cN\rfloor,\quad
 n\in\{N,N+1\}.
$$
Both shifts $M,L$ stay fixed while we choose the order $n$.
The divisor and all bounds use the chosen order. Estimates
as $N$ grows apply to both orders. Constants may depend on
the fixed field, place, data and real parameters.

## 1. The bilateral sequence

Let $T_r=r(r+1)/2$ for every integer $r$. With variables
$z,X,Y$, impose $v_{-1}=X$ and
$$
 v_r=z^r v_{r-1}+\alpha^rY\qquad(r\in\mathbb Z).
$$
This determines the sequence over Laurent polynomials.
In fact every entry is a polynomial, since iteration gives
$$
\begin{aligned}
 v_r&=z^{T_r}X+Y\sum_{j=0}^r z^{T_r-T_j}\alpha^j
 &&(r\ge0),\\
 v_{-a}&=z^{T_{-a}}X-Y\sum_{j=1}^{a-1}z^{T_{-a}-T_{-j}}\alpha^{-j}
 &&(a\ge1).
\end{aligned}
$$
The second formula follows backwards by multiplying
$v_{1-a}-\alpha^{1-a}Y$ by $z^{a-1}$ when $a\ge2$.

Write $Bf_r=f_{r-1}$ for the backward shift and define
$$
 w_{l,r}=\left(\prod_{t=0}^{l-1}(1-\alpha z^tB)v\right)_r,
 \qquad
 W_n=\det(w_{L,i+j-M})_{0\le i,j<n}.
$$
At the same $M,L$ take $W_0=1$. Each $W_n$ is homogeneous
of degree $n$ in $X,Y$ unless zero. Put
$$
 H_L=\binom L2,\qquad
 d_L(r)=\max(T_r,T_{r-L}+H_L),\qquad
 D_a=\sum_{0\le i<a}d_L(2i-M).
$$
The $z$-degree of an entry using $a$ shifts in the product
is at most $T_{r-a}+aL-T_a=T_r+a(L-1-r)$, by taking the
largest $a$ indices. Maximizing gives $d_L(r)$. Convexity
of $d_L$ bounds the determinant degree by $D_n$.
Indeed exchanging an inversion in a permutation spreads
the two arguments with their sum unchanged, so cannot
decrease their summed bound.

For $0\le M,L\le n$, each entry expands into at most
$2^L(2n+2)$ terms, and powers of $\alpha$ have absolute
exponent at most $3n$. Thus the sum of the absolute
coefficients of $W_n$ at each infinite place is at most
$\exp(O(n^2))$, including the $n!$ in its expansion.
Take a fixed positive integer $A$ making $A\alpha$ and
$A/\alpha$ integral. Then $A^{3n^2}W_n$ has integral
coefficients. At any fixed place the same term count
bounds the coefficient sum of $W_n$ by $\exp(O(n^2))$.

## 2. Two orders cannot both vanish

Fix $z=q$ and any pair $(X,Y)\ne(0,0)$ over an algebraic
closure of $K_w$. Write $f_r=w_{L,r-M}$ and use
$D'f_r=q^{r-M}f_{r-1}$ for the weighted shift. Put
$Q_a(B)=1-\alpha q^a B$. We have
$$
 Q_L(B)f=D'Q_{-1}(B)f.
 \tag{1}
$$
Indeed $Q_0$ kills the forcing term of the recurrence.
Apply all factors $Q_0,\ldots,Q_L$ to the shifted recurrence
and commute them through $D'$ using $BD'=q^{-1}D'B$.

The formal series $\sum_{r\ge0}f_rt^r$ cannot be rational.
Otherwise undoing the finite filter and the shift makes
$V(t)=\sum_{r\ge0}v_rt^r$ rational. The filter multiplies
the shifted series by $\prod_{a=0}^{L-1}Q_a(t)$ up to
a polynomial of initial terms. But
$$
 V(t)-qtV(qt)=X+\frac{Y}{1-\alpha t}.
$$
If $Y\ne0$, a rational $V$ must have a finite pole and is
regular at zero. A pole of largest modulus survives on the
left, as does one of smallest modulus divided by $q$.
These are distinct because $Q>1$. The right side has just
one. If $Y=0$, the coefficients $Xq^{T_r}$ exceed every
exponential bound in modulus. A rational series satisfies a
constant coefficient recurrence eventually, which gives an
exponential bound by induction.

Suppose the two orders vanish. Let $a<N$ be the last
preceding nonzero order, possibly zero. In particular
$W_{a+1}=W_{a+2}=0$. Choose $P(t)=1+\sum_{i=1}^a c_i t^i$
so $y=P(B)f$ vanishes at indices $a,\ldots,2a-1$. The
coefficient matrix for these $a$ conditions is the order
$a$ matrix with reversed columns. For $a=0$ take $P=1$.

For $j=1,2$, apply $P$ to columns $a,\ldots,a+j-1$ of
order $a+j$ in descending order. If $y$ vanishes from $a$
through $2a+j-2$, the upper right block is zero and the
bottom right $j$ by $j$ block has zeros before its reverse
diagonal, where the entries equal $y_{2a+j-1}$. Thus
$$
 W_{a+j}=(-1)^{j(j-1)/2}W_a\,y_{2a+j-1}^{\,j}.
$$
Successive use gives $a+2$ zeros of $y$ starting at $a$.
Now apply $P(B)P(qB)$ to (1). Commutation gives
$$
 Q_L(B)P(qB)y=D'Q_{-1}(B)P(q^{-1}B)y.
$$
The coefficient of $y_r$ is one and the remaining terms
use at most $a+2$ preceding entries. Hence all $y_r$ vanish
for $r\ge a$, forcing the series of $f$ to be rational.
This contradiction proves nonvanishing for one of our two
orders with the same $M,L$.

## 3. Orders at zero and roots of unity

The same commutation at variable $z$ gives, for $l\ge1$,
$$
 w_{l,r}=z^r w_{l-1,r-1}-\alpha z^{r-1}w_{l-1,r-2}.
$$
Thus $\operatorname{ord}_0 w_{l,r}\ge lr-l^2$ by induction
from polynomiality. The two terms have lower bounds
$lr-l^2+l$ and $lr-l^2$ respectively. Put
$$
 s=n-1-M,\qquad u_i=\min(L+i,\max(L,\lfloor s/2\rfloor)).
$$
Extend the filter in row $i$ from length $L$ to $u_i$
using at most $i$ earlier rows, working in descending order.
The change has diagonal one. For a permutation $\sigma$ the
order is bounded below by
$\sum_i(u_i(i-M)-u_i^2)+\sum_i u_i\sigma(i)$.
Since $u_i$ is nondecreasing, the reverse permutation
minimizes the second sum by pairwise exchanges.
Together with polynomiality this gives the divisor $z^{e_0}$
with
$$
 e_0=\max\left(0,\sum_{i=0}^{n-1}(s u_i-u_i^2)\right).
$$

Fix a primitive $\ell$th root $\zeta$ for $\ell\ge1$.
In this section put $J=B^\ell$,
$U=1-(-1)^{\ell-1}J$, $V=1-\alpha^\ell J$.
For the sequence of derivatives evaluated at $\zeta$ we claim
$$
 U^{2a+1}V^{a+1}v^{(a)}(\zeta)=0\qquad(a\ge0).
 \tag{2}
$$
Iterating the recurrence at all integer indices gives
$$
 v_r=z^{\ell r-\binom\ell2}v_{r-\ell}
     +Y\sum_{j=0}^{\ell-1}z^{jr-\binom j2}\alpha^{r-j}.
$$
At $\zeta$ the first multiplier equals $(-1)^{\ell-1}$.
Differentiate $a$ times and collect $U v^{(a)}$ on the left.
The differentiated sum is $\alpha^r$ times a polynomial in
$r$ of degree at most $a$ on each residue modulo $\ell$,
so $V^{a+1}$ kills it by finite differences. This also proves
the case $a=0$. Each other term is a product $P(r)Jv^{(b)}$
with $b<a$ and $\deg P\le a-b$, since the multiplier was
differentiated $a-b$ times.

Apply the remaining factors $U^{2a}V^{a+1}$. For either
choice of coefficient $\rho$ use
$$
 (1-\rho J)(Pg)=P(1-\rho J)g+\rho(P-JP)Jg .
$$
In any surviving term at most $a-b$ factors can difference
the polynomial. At least $2a-(a-b)\ge2b+1$ copies of $U$
and $a+1-(a-b)=b+1$ copies of $V$ remain on a shift of
$v^{(b)}$. Induction proves (2), including when $U=V$.

Let $t_i$ be the largest integer $t\ge1$ with
$(2t-1)\ell+(t\ell-L)_+\le i$, or zero if none. Put
$s_j=\lfloor j/(3\ell)\rfloor$ and
$e_\ell=\sum_{i<n}t_i+\sum_{j<n}s_j$, using indices from zero.
Apply in row $i$ with $t=t_i$ and column $j$ with $s'=s_j$
the respective operators
$$
 U^{(2t-1)_+}\prod_{a=L}^{t\ell-1}(1-\alpha\zeta^a B),
 \qquad U^{2s'}V^{s'} .
$$
Both transformations have diagonal one and fit the available
indices. Perform each in descending order. Within an entry,
row and column shifts act on the same sequence index. The
new factors are constant in $z$. Together the original and
appended filter factors have at least $t$ complete successive blocks
of length $\ell$, each equal to $V$ at $\zeta$.

In an entry derivative of order $a<t+s'$, let $b$ derivatives
hit $v$. At most $a-b$ blocks are differentiated. At least
$s'+\max(0,t-a+b)\ge b+1$ powers of $V$ and
$(2t-1)_+ + 2s'\ge2b+1$ powers of $U$ remain. All the
polynomials in $B$ commute, so (2) kills the term. Every
permutation therefore gives order at least $e_\ell$ at
$\zeta$. This holds at every primitive root. Consequently
$$
 \Delta_n(z)=z^{e_0}\prod_{\ell=1}^{n}\Phi_\ell(z)^{e_\ell}
$$
is a monic integer polynomial dividing $W_n$ in $K[X,Y][z]$.
Here $\Phi_\ell$ is the cyclotomic polynomial. For $\ell>n$
there is no contribution. We have $\Delta_n(q)\ne0$ since
$Q>1$.

## 4. Sizes of the removed degrees

Recall $b=\tau+c$ and $h=(1-\tau)/2$. For both orders,
$M=\tau n+O(1)$ and $L=cn+O(1)$. Uniformly for $0\le a\le n$,
$$
 D_a=n^3 I(a/n)+O(n^2),\qquad
 I(u)=\int_0^u\left(\frac{(2x-\tau)^2}{2}+c(b-2x)_+\right)dx .
$$
Indeed each summand differs by $O(n)$ from $n^2$ times
the integrand at $i/n$, and the integrand is Lipschitz.
Integration gives $I(1)=D$ and, for $u\ge b$,
$I(u)=D-((2-\tau)^3-(2u-\tau)^3)/12$. Similarly
$u_i/n=\min(c+i/n,h)+O(1/n)$ since $c\le h$.
Thus $e_0=\beta n^3+O(n^2)$ with
$$
 \beta=\int_0^1\left(h^2-(h-c-x)_+^2\right)dx
       =h^2-\frac{(h-c)^3}{3}.
$$

Write $Z_*=\sum_{i\ge1}i^{-2}$. For $x\ge0$,
$$
 \sum_{1\le\ell\le x}\varphi(\ell)
 =\sum_{d\le x}\mu(d)\sum_{j\le x/d}j
 =\frac{x^2}{2Z_*}+O(x\log(2+x)).
$$
Here $\mu$ is the Möbius function. The first equality
counts coprime pairs by inversion. For $x\ge1$ the inner
error is $O(x/d)$ and extending the quadratic sum to
infinity costs $O(x)$, using
$\sum_{d\ge1}\mu(d)/d^2=1/Z_*$ by absolute convergence.
For $x<1$ the estimate is immediate.

At row level $t\ge1$ sum this formula with
$x=\min(i/(2t-1),(i+L)/(3t-1))$ over $0\le i<n$.
For $t\le n$ the error is $O(n^2\log(2n)/t)$.
Replacing $L$ by $cn$ and summing the quadratic part by
integration each cost $O(n^2/t^2)$, since the cutoff
changes by $O(1/t)$ over a unit interval and is $O(n/t)$.
The switch in the minimum occurs at $i/n=(2t-1)c/t$
in $[0,1]$. Integrating the two squares gives
$$
 \frac{n^3}{6Z_*}
 \left(\frac{(1+c)^3}{(3t-1)^2}-\frac{c^3}{t^2}\right).
$$
For the column levels use $x=j/(3t)$, giving
$n^3/(6Z_*(3t)^2)$ with the same error. No levels $t>n$
occur, and extending their main terms costs $O(n^2)$. Hence
$$
\begin{aligned}
 \sum_{\ell\le n}\varphi(\ell)e_\ell
   &=n^3\left((1+c)^3 Z+\frac1{54}-\frac{c^3}6\right)
      +O(n^2\log^2(2n)),\\
 D_n-\deg\Delta_n&=R n^3+O(n^2\log^2(2n)).
\end{aligned}
$$
In particular $R\ge1/6-(3/2)^3Z-1/54>0$ by the rational
bound in Section 9.

## 5. All translated coefficients

Let $C_k=[z_0^k]W_n(q,-\theta+z_0,1)$,
$m=n-k$, $P=M+L$. For $0\le M,L\le n$ we prove
$$
 |C_k|_w\le\exp(O(n^2))Q^{D_n-G_m},\qquad
 G_m=\begin{cases}
 0 & (m<P),\\
 D_m+T_m(m-P)-mH_L & (m\ge P).
 \end{cases}
 \tag{3}
$$
The $O$ term is uniform in these indices. Multilinearity
chooses $k$ rows of $X$ coefficients and $m$ rows evaluated
at $(-\theta,1)$. Call these derivative and tail rows,
respectively. The coefficient bounds of Section 1 at $w$
give the estimate with gain zero for every $m$, since the
translation by the fixed $\theta$ adds at most an exponential
in $n$. This handles $m<P$.

Assume $m\ge P$. In each resulting determinant transform
column $j$ by $\prod_{t=1}^j(1-\alpha q^{-t}B)$ in the
backward column shift, again in descending order. At index
$r=i+j-M$ the unfiltered tail is
$$
 v_r(q,-\theta,1)=-\sum_{s\ge1}q^{-rs-T_s}\alpha^{r+s}.
$$
It equals $-\theta$ at $r=-1$ and satisfies the recurrence
at all integers by separating $s=1$. Each summand is a
$B$-eigenvector of eigenvalue $q^s/\alpha$. The column
operation kills $s\le j$. After both filters the term for
$s>j$ is
$$
 (-1)^{L+j+1}\alpha^{i+j-M+s}q^{-E_s}
 \prod_{u=0}^{L-1}(1-q^{-s-u})
 \prod_{t=1}^j(1-q^{t-s}),\qquad
 E_s=(i-P)s+T_s+T_j-H_L.
$$
Each product is bounded by $\prod_{a\ge1}(1+Q^{-a})$.
Take $s_*=\max(j+1,P-i)$. This minimizes $E_s$, allowing
a tie, and $E_s-E_{s_*}\ge\binom{|s-s_*|}2$ by taking
successive differences. Put $A_*=\max(1,|\alpha|_w,|\alpha|_w^{-1})$.
Since $|r+s_*|\le3n$, summation costs at most the factor
$A_*^{3n}\sum_{a\in\mathbb Z}A_*^{|a|}Q^{-\binom{|a|}2}$
times the fixed product bound squared. The entry is thus
bounded by $\exp(O(n))Q^{-f_0(i,j)}$, where
$$
 f_0(i,j)=E_{s_*}=
 \begin{cases}
 (j+1)(i+j-P+1)-H_L & (i+j\ge P-1),\\
 -T_{i-P}+T_j-H_L & (i+j<P-1).
 \end{cases}
$$

A derivative row begins with $q^{T_r}$ before both filters.
Choosing $t$ shifts from the column gives a $q$-exponent
at most $d_L(r-t)-T_t$ by the degree bound of Section 1
and the sum of the $t$ smallest positive indices.
The maximum over $0\le t\le j$ is at an endpoint, since
$$
 d_L(r-t)-T_t=\max\big(T_r-(r+1)t,\,
                    T_{r-L}+H_L-(r-L+1)t\big).
$$
If $r\ge L-1$, both slopes are nonpositive and the first
intercept is larger or equal. Otherwise the second line
starts above or at the first and has positive slope at
least that of the first. Thus the derivative entry is at
most $\exp(O(n))Q^{-f_1(i,j)}$ in modulus, where
$$
 f_1(i,j)=
 \begin{cases}
 -T_r & (i+j\ge P-1),\\
 f_0(i,j) & (i+j<P-1).
 \end{cases}
$$
Here at most $2^{L+j}$ terms occur, with powers of $\alpha$
between zero and $L+j$.

### Summing the entry bounds

The following inequalities account at once for all choices
of derivative rows and permutations. Define
$$
\begin{aligned}
 U_0(i)&=-i^2+2mi,\\
 V_0(j)&=j^2+2(m-P+1)j+2(1-P)-(m-1)^2-2H_L,\\
 U_1(i)&=-2i^2+(2M-1)i+C_U,\\
 V_1(j)&=-2j^2+(2M-1)j+C_V,\\
 C_U&=3m^2-2mM+m,\\
 C_V&=4m^2-2m(P+M)+5m-2P+1-2H_L,\\
 \Lambda&=-M(M-1)-C_U-C_V.
\end{aligned}
$$
Here $\Lambda<0$ since $C_U\ge0$ and
$C_V=4m(m-P)+L(2m-L+1)+5m-2P+1>0$.
Take $U=\min(U_0,U_1)$, $V=\min(V_0,V_1)$. The differences
$$
\begin{aligned}
 U_0-U_1&=(i-m)(i+3m-2M+1),\\
 V_0-V_1&=(j-m)(3j+5m-2P-2M+3)
\end{aligned}
$$
have positive second factors. For $i+j\ge P-1$, expansion
gives
$$
\begin{aligned}
 2f_0-U_0(i)-V_0(j)&=(i+j-m+1)^2,\\
 2f_1-U_1(i)-V_1(j)-\Lambda&=(i-j)^2.
\end{aligned}
$$
If $a=P-1-i-j>0$, the first difference instead equals
$(m-P)^2+(2(m-P)+1)a\ge0$ and $f_1=f_0$. Hence for either
row type $e=0,1$ we have
$$
 2f_e(i,j)\ge U(i)+V(j)+e\Lambda .
$$
Summed over an assignment the right side is independent
of its permutation and of the locations of the $k$ derivative
rows. Equality holds for tails on $i<m$, $j=m-1-i$ and
derivatives on $i\ge m$, $j=i$. In that assignment the tails
sum to $T_m(m-P)-mH_L$ and the derivatives to $D_m-D_n$,
because $d_L(2i-M)=T_{2i-M}$ there. This includes the empty
blocks at $m=0,n$. Thus the sum of costs is always at least
$G_m-D_n$. The $n!2^n$ possible terms and the entry constants
fit $\exp(O(n^2))$, proving (3).

With our fixed floors the estimate needed at the cutoff is
one-sided. Uniformly in $0\le m\le n$,
$$
 G_m\ge n^3 F(m/n)-O(n^2).
 \tag{4}
$$
Indeed for $m/n\ge b$ we have $m\ge M+L$, and inserting
$I(m/n)$ from Section 4 gives the polynomial branch with
error $O(n^2)$. For $m/n<b$, $F(m/n)=0$ and $G_m\ge0$,
since $d_L(r)\ge H_L$ for every integer $r$. Even if
$m/n<b$ and $m\ge M+L$ simultaneously, this lower bound
is sufficient.

## 6. The normalized forms at all places

Write $A_n(X,Y)=W_n(q,X,Y)/\Delta_n(q)$ and let
$\|\cdot\|_v$ denote coefficient sum of absolute values
at infinite places and maximum at finite places. Set
$D'_n=D_n-\deg\Delta_n$, positive for large $N$.
At finite places division by a monic polynomial preserves
integrality after clearing the denominator in Section 1.
Consequently
$$
 \|A_n\|_v\le |A|_v^{-3n^2}\max(1,|q|_v)^{D'_n}.
$$

At an infinite place evaluate the polynomial quotient on
the circle $|z|=\rho=\max(|q|_v,1+1/n)$. Möbius inversion
in the factorization of $z^\ell-1$ gives
$$
 \Phi_\ell(z)/z^{\varphi(\ell)}
   =\prod_{a\mid\ell}(1-z^{-a})^{\mu(\ell/a)} .
$$
Each factor before exponentiation has modulus in
$[1/(n+1),2]$. With $d_0(\ell)$ the number of divisors,
$e_\ell\ll n^2/\ell$ by Section 3 and
$\sum_{\ell\le n}d_0(\ell)/\ell\le(\sum_{a\le n}1/a)^2$.
Thus
$$
 \log|\Delta_n(z)|=(\deg\Delta_n)\log\rho+O(n^2\log^3(2n)).
$$
Use the length bound of Section 1 for
the numerator and the maximum modulus principle for each
of the $n+1$ coefficient polynomials of the quotient. Since
$\rho\le(1+1/n)\max(1,|q|_v)$ and $D'_n=O(n^3)$, this gives
$$
 \|A_n\|_v\le\max(1,|q|_v)^{D'_n}\exp(O(n^2\log^3(2n))).
$$

At $w$ the modulus of $\Delta_n(q)$ equals $Q^{\deg\Delta_n}$
at a finite place by monicity and integrality. At infinity
the same logarithmic estimate applies since $Q>1$ is fixed.
Combining with (3), (4) and Section 4 gives
$$
\begin{aligned}
 \|A_n\|_w &\le Q^{(R+o(1))n^3},\\
 \prod_{v\ne w}\|A_n\|_v^{\kappa_v/\kappa_w}
   &\le Q^{((\lambda-1)R+o(1))n^3},\\
 |[z_0^k]A_n(-\theta+z_0,1)|_w
   &\le Q^{(R-F(1-k/n)+o(1))n^3}.
\end{aligned}
\tag{5}
$$
In the second line the product of the $\max(1,|q|_v)$
with these weights is $H(q)^d/Q=Q^{\lambda-1}$.
The total denominator cost is at most $A^{3dn^2}$.
The error term remains even when $\lambda=1$.
The last line is uniform in $k$. None of these errors
depends on an approximant.

## 7. Excluding field elements

Suppose $F(1)>\lambda R$. The polynomial branch of $F$
has $F''(u)=7u-3\tau-c\ge0$ for $u\ge b$. Thus $E=F(1)$
and $S=\max(F'(1),E/(1-b))$ give an admissible line by
convexity and its nonpositive value at $b$. Fix any line
in the statement.

Given $\eta\in K$, Section 2 allows us to take one of the
two orders with $A_n(-\eta,1)\ne0$. Applying the product
formula away from $w$ and (5) yields
$$
 |A_n(-\eta,1)|_w\ge
 H(\eta)^{-dn}Q^{-((\lambda-1)R+o(1))n^3}.
 \tag{6}
$$
If $\eta=\theta$, take $N$ to infinity at fixed height.
The constant Taylor coefficient in (5) then gives
$F(1)\le\lambda R$, impossible. This excludes equality at
every height.

For $H=H(\eta)$ large and a fixed small $\delta>0$, take
$$
 N=\left\lceil\sqrt{\frac{d\log_Q H}
                      {E-\lambda R-\delta}}\right\rceil ,
 \qquad 0<\delta<E-\lambda R.
$$
If $|\theta-\eta|_w\le Q^{-Sn^2}$, then term $k$ of the
Taylor expansion is bounded by $Q^{(R-E+o(1))n^3}$ because
$F(1-k/n)+Sk/n\ge E$. The sum obeys the same bound. By (6)
this would give
$$
 1\le H^{dn}Q^{-(E-\lambda R+o(1))n^3}
    \le Q^{(-\delta+o(1))n^3}.
$$
Thus $|\theta-\eta|_w>Q^{-Sn^2}$. Since
$n^2=d\log_Q H/(E-\lambda R-\delta)+O(\sqrt{\log H})$,
choosing $\delta$ sufficiently small proves the asserted
exponent for any prescribed $\varepsilon>0$.

For rational data over $\mathbb Q$ at $p$, select the
nonzero order at $(-a,r)$, $r>0$. The product of pair
maximum norms away from $p$ is at most $H_*$. Taylor
coefficient $k$ is multiplied by
$r^{n-k}(r\theta-a)^k$ by homogeneity and $|r|_p\le1$.
The same argument gives the homogeneous estimate even
when the pair has a common factor.

## 8. Degree and length for rational data

Now $K=\mathbb Q$. Use one line with $E>3\lambda R$
for all three degrees. Let $f\in\mathbb Z[X]$ be primitive
irreducible of degree $j$ between one and three, with leading
coefficient $a$ and roots $\eta_i$ in the local algebraic
closure at each place. Write
$$
 \mathcal M(f)=|a|_\infty\prod_{i=1}^j\max(1,|\eta_i|_\infty).
$$
At each finite place $v$,
$$
 |a|_v\prod_{i=1}^j\max(1,|\eta_i|_v)=\|f\|_v=1 .
$$
Indeed the maximum norm is multiplicative, by scaling
each polynomial to norm one and multiplying the nonzero
reductions. The last equality uses primitivity.
Consequently $\mathcal M(f)=H(\eta_1)^j$ since the local
embeddings count each place of $\mathbb Q(\eta_1)$ with
multiplicity its local degree and $\prod_v|a|_v=1$.

At $w$ specify any root $\eta_1$. Put $P_n(X)=A_n(-X,1)$.
For each $N$ choose an order with $P_n(\eta_1)\ne0$ by
Section 2. Its coefficients are rational, so all conjugate
evaluations are nonzero. The product formula applied to the
nonzero rational $a^n\prod_{i=1}^j P_n(\eta_i)$ gives
$$
 1\le \mathcal M(f)^n
 Q^{(j\lambda R-R+o(1))n^3}|P_n(\eta_1)|_w .
 \tag{7}
$$
To see this, at every place use the coefficient norm bound
times $\max(1,|\eta_i|_v)^n$ except on the chosen factor at
$w$. Restoring its omitted root maximum can only increase
the bound. The height factors with $a^n$ give $\mathcal M(f)^n$.
The norms in (5) occur $j$ times away from $w$ and $j-1$
times at $w$, giving the displayed exponent. The error
is independent of $f$.

If $|\theta-\eta_1|_w\le Q^{-Sn^2}$, (5) and the line
bound give
$$
 1\le\mathcal M(f)^n Q^{-(E-j\lambda R+o(1))n^3}.
$$
Equality $\theta=\eta_1$ is impossible on sending $N$ to
infinity for fixed $f$. For $\mathcal M(f)$ large take
$$
 N=\left\lceil\sqrt{\frac{\log_Q\mathcal M(f)}
                           {E-j\lambda R-\delta}}\right\rceil
$$
with $\delta>0$ sufficiently small. As in Section 7 this
gives, for any $\varepsilon>0$,
$$
 |\theta-\eta_1|_w\gg_\varepsilon
 \mathcal M(f)^{-\mu_j-\varepsilon}.
 \tag{8}
$$
Bounded measures contribute only finitely many polynomials,
since expansion over their roots gives
$\mathcal L(f)\le 2^j\mathcal M(f)$. Thus (8) holds at
all heights.

Take $\eta_1$ closest to $\theta$ at $w$. For $i>1$ the
distance from $\theta$ to $\eta_i$ is at least half the
distance from $\eta_1$ to $\eta_i$ at infinity, and at
least that whole distance at finite places. Consequently
$$
 |f(\theta)|_w\ge 2^{1-j}
   |\theta-\eta_1|_w |f'(\eta_1)|_w .
$$
For $j=3$ the discriminant $\mathcal D$ is a nonzero integer
and
$$
 |\mathcal D|_w^{1/2}=
 |f'(\eta_1)|_w\,|a(\eta_2-\eta_3)|_w.
$$
The last factor is at most $2\mathcal M(f)$ at infinity
and at most one at finite places since $a\eta_i$ are
algebraic integers. At infinity
$1\le|\mathcal D|_\infty\le64\mathcal M(f)^4$ by bounding
each pair difference by twice the product of the two root
maxima. Also $|\mathcal D|_p\ge1/|\mathcal D|_\infty$.
Thus the derivative is at least $1/(2\mathcal M(f))$ at
infinity and $1/(8\mathcal M(f)^2)$ at a finite place.
For quadratics its modulus is $|\mathcal D|_w^{1/2}$,
with $1\le|\mathcal D|_\infty\le4\mathcal M(f)^2$.
For linears use $|a|_\infty\ge1$ and $|a|_p\ge1/\mathcal M(f)$.

Since $R>0$, the $\mu_j$ increase with $j$. Apply (8) with
$\varepsilon/2$ to each irreducible factor of $A$, with
repetitions. The positive content $g$ contributes at least
$1/g$, and $\mathcal M$ is multiplicative with $\mathcal M(g)=g$.
As $\mu_3+e_w>1$, we get
$$
 |A(\theta)|_w\gg_\varepsilon
 \mathcal M(A)^{-\mu_3-e_w-\varepsilon/2}.
$$
This also covers constants. Finally $\mathcal M(A)\le\mathcal L(A)$.
Indeed the circle mean of $\log|\rho e^{it}-z|$ for
$\rho>0$ and $\rho\ne|z|$ is $\log\max(\rho,|z|)$,
by factoring out the larger modulus and integrating the
convergent logarithm series. Apply this to each root with
$\rho>1$ avoiding the root moduli, bound $|A|$ on the circle
by $\rho^3\mathcal L(A)$ and send $\rho$ down to one.
Absorbing the fixed constant at large length proves the
stated polynomial bound.

## 9. Numerical choices and the parity word

Here are rational checks of all margins. For
$\sum_{i\ge0}(ai+b')^{-2}$ with $(a,b')=(3,2),(1,1)$ sum
the first $256$ terms and put $x=256+b'/a-1/2$. Bound the
remaining tail below by $A_0(x)/a^2$ and above by
$A_1(x)/a^2$, where
$$
 A_0(x)=x^{-1}-x^{-3}/12,\qquad A_1(x)=A_0(x)+7x^{-5}/240 .
$$
For $D'=x(x+1)$, the differences $A_i(x)-A_i(x+1)$
minus $(x+1/2)^{-2}$ are respectively
$$
 -\frac{7D'+1}{48(D')^3(D'+1/4)},\qquad
 \frac{155(D')^2+63D'+7}{960(D')^5(D'+1/4)}.
$$
Telescope and divide the opposite endpoints to obtain
$0.034492831445<Z<0.034492831446$.

For the parameters below use $S=F'(u)$,
$E=F(u)+(1-u)S$, with
$$
 2S=(2u-\tau)^2+3u^2-2bu-c^2.
$$
In each row $S>0$ and $E-S(1-b)<0$. Together with
convexity on $[b,1]$ this checks the full line constraint.
Substitution with the lower bound on $Z$ for an upper
bound on $R$ gives the following strict comparisons.
The [exact evidence](evidence/_index.md) replays them
using the rational tail bounds before decimal truncation.

| $\tau$ | $c$ | $u$ | Comparison |
|---|---|---|---|
| $0.287$ | $0.052$ | $1$ | $E/R>3.05471925>3\cdot1.01823$ |
| $0.275$ | $0.056$ | $0.995$ | $E>3R$, $3S<580(E-3R)$ |
| $0$ | $0.115$ | $0.815$ | $0<S<5.380005(E-(485/306)R)$ |

The second row at $\lambda=1$ gives $3\mu_3<580$,
$\mu_3+1<195$ and $\mu_3+2<196$, leaving room for the
positive slack. The third uses $\log_2 3<485/306$ by
$3^{306}<2^{485}$.

For a word starting with the prescribed runs,
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]]
gives its unique start in $\mathbb Z_2$. Let $y_j$ be the
state at the start of run $j$ plus one. An odd step multiplies
the state plus one by $3/2$. Reversing the run and the $G$
subsequent even steps gives
$$
 y_j=(2/3)^{D_0+gj}\big(2^G y_{j+1}-(2^G-1)\big).
$$
On iteration the coefficient of the terminal $y$ tends
to zero in $\mathbb Q_2$ and all $y$ are integral there.
The starting state is therefore
$$
 -1-(2^G-1)(2/3)^{D_0}\theta,\qquad
 q=(3/2)^g,\quad\alpha=2^G(2/3)^{D_0}.
$$
Indeed term $j$ contains $2^{Gj}$ and a power of $2/3$
with exponent $(j+1)D_0+gT_j$. Here $Q=2^g$ and
$H(q)=3^g$, so $\lambda=\log_2 3$.

A finite prefix composes the inverse branches $2x$ and
$(2x-1)/3$ in the prescribed order. Thus the full start
is $\xi=(a_0+b_0\theta)/c_0$ for fixed integers with
$b_0c_0\ne0$, and is irrational by Section 7. For the
pair $(a,r)$ we have
$$
 c_0(r\xi-a)=rb_0\theta-(c_0 a-ra_0).
$$
Change both signs if necessary to make the new denominator
positive. The pair size changes by bounded factors in both
directions since this linear map is invertible over
$\mathbb Q$. The valuation changes by a fixed constant.
The third row and the homogeneous estimate of Section 7
thus give $v_2(r\xi-a)<5.3801\log_2 H_*$ for all sufficiently
large $H_*$. For odd denominators, agreement of $k$ shortcut
parities is precisely congruence modulo $2^k$ by L30(ii).
The finitely many pairs below the cutoff have bounded
agreement since $\xi$ is irrational. This proves the
prefix interpretation as well.
