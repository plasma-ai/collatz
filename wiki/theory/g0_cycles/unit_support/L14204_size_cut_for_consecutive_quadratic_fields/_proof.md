---
name: theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_proof
desc: |
  Recover the gaps and the three square classes from Pell
  identities. Divisibility gives cubic separation. Short
  polynomial tests and Hermite interpolation exclude all
  larger inputs above each cut.
tags: []
sources: []
created: 2026-12-22T23:03:50Z
updated: 2026-12-22T23:08:05Z
---

***

Suppose $x<x'$ give the same pair in
[[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/_index|L14204]].
We first recover the actual gaps. Then we show that once
$X=9x$ is at or above a stated cut, a strictly larger $Y=9x'$
cannot satisfy the resulting three square conditions.

## What one field determines

Use the normalization in
[[theory/g0_cycles/unit_support/L14036_odd_prime_support_by_pell_indices/_proof|L14036, Odd returns and squarefree parts]].
We give the details that apply without a condition at three.

Write $t=3x$ and $t(t+1)=b v^2$ with $b$ squarefree, $v>0$.
The product lies strictly between $t^2$ and $(t+1)^2$, so $b>1$.
The field determines $b$ uniquely. Indeed, if $(u+w\sqrt b)^2$
is rational for rational $u,w$, then $uw=0$, so a nonsquare
rational with a square root in the field has class $[b]$. We have
$$
 (2t+1)^2-b(2v)^2=1,\qquad 2t+1\equiv3\pmod4 .
$$
Let $\epsilon$ be the least norm-one unit above one in
$\mathbb Z[\sqrt b]$. Such a unit exists since the displayed
solution gives one and the half-trace $(u+u^{-1})/2$ is integral
and strictly increasing for $u>1$. Every such unit is a power
of $\epsilon$ by dividing into $[1,\epsilon)$.

Put $U_j=(\epsilon^j+\epsilon^{-j})/2$. The recurrence
$U_{j+2}=2U_1U_{j+1}-U_j$ gives $U_{2i}$ odd and
$U_{2i+1}\equiv U_1\bmod2$. Also $U_{2i}=2U_i^2-1$.
If $U_1$ is odd, an even index has half-trace $1\bmod4$.
If $U_1$ is even, odd indices have even half-trace and
multiples of four have half-trace $1\bmod4$.
Take $\eta=\epsilon$ in the first case and $\eta=\epsilon^2$
in the second. Write $A_i=(\eta^i+\eta^{-i})/2$. Every
occurrence has $2t+1=A_j$ for a positive odd $j$.

For $r=(j-1)/2$ the two numbers
$$
 W_j=\eta^{-r}\frac{\eta^j-1}{\eta-1},\qquad
 V_j=\eta^{-r}\frac{\eta^j+1}{\eta+1}
$$
are odd integers. In the ordinary and alternating geometric
sums the middle coefficient is $\pm1$ and the other terms
pair to signed even integers $\pm2A_i$. Squaring gives
$$
 6x=A_j-1=(A_1-1)W_j^2,\qquad
 2(3x+1)=A_j+1=(A_1+1)V_j^2.                                  \tag{1}
$$
Consequently $D(x)$ fixes $[x]$, $a(x)=v_2(A_1+1)-1$
and $[Sx]$. Conversely, $y=Sx$ is prime to three. Its class
fixes its residue modulo three because every rational square
of valuation zero there is $1\bmod3$. Thus
$2^{a(x)}y\equiv1\bmod3$ fixes the parity of $a(x)$, and
$[x],[y]$ determine
the radicand class $[3\cdot 2^{a(x)}xy]$. Applying these facts
at both consecutive sites proves the equivalence and agreement
of the two gaps.

## A lower bound on the larger input

Write $a=a(x)=a(x')$, $c=2^a$, $h=3+c$, $y=Sx$ and $y'=Sx'$.
The three entries
$$
 (X,X+3,X+h)=(9x,3cy,c(3y+1))
$$
have the same classes as the corresponding entries at $Y$ by
(1) at the two departures. For
$f(u)=\sqrt{(X+u)(Y+u)}$ this makes $f(0),f(3),f(h)$ integers.
They are multiples of $9,3c,c$, respectively, since each
indicated divisor divides both factors before taking the
square root of their product. Here both starts must have
the prescribed gap.

Use $f''(u)=-(Y-X)^2/(4f(u)^3)$. The second divided difference
at $0,3,h$ gives, for some $0<\xi<h$,
$$
 0<h f(3)-3 f(h)-c f(0)
   =-\frac{3hc}{2}f''(\xi)
   <\frac{3hc}{8}\sqrt{Y/X^3}.
$$
The middle integer is divisible by $3c$, so
$$
                         Y>64X^3/h^2.                           \tag{2}
$$

## Polynomial tests near the lower bound

Assume $X>2h$, as holds in each exclusion below. Put $t=1/X$,
$z=1/Y$. For integer polynomials $P_u$ of degree at most $d_0$
at $u=0,3,h$ form
$$
 G=\sum_u P_u(t)\sqrt{1+ut}\sqrt{1+uz},\qquad
 I=X^{d_0}\sqrt{XY}\,G=\sum_u X^{d_0}P_u(t)f(u)\in\mathbb Z .
$$
Choose the three polynomials so that
$$
 \begin{aligned}
 \sum_u P_u(t)\sqrt{1+ut}&=A t^n+O(t^{n+1}),\\
 \sum_u (u/2)P_u(t)\sqrt{1+ut}&=B t^k+O(t^{k+1}).
 \end{aligned}                                                  \tag{3}
$$
Write $P_{u,r}$ for the coefficient of $t^r$. In column order
$u=0,3,h$, then $r=0,\ldots,d_0$, put
$$
 M(p,j)_{u,r}=
 \begin{cases}
 \binom{1/2}{j-r}u^{j-r+p}&r\le j,\\
 0&r>j .
 \end{cases}
$$
Use $0^0=1$. For $p=0,1$ the rows applied to the coefficient
vector give the coefficients of the first sum and of **twice**
the second sum, respectively.

Let $S_0=\sum_{u,r}|P_{u,r}|$. For $Y\ge d X^{n-k}$, $d>0$,
$$
 \left|X^n G-A-B\frac{X^{n-k}}Y\right|\le E,\qquad
 E=\frac{2S_0 h^{n+1}}X+\frac{S_0h^{k+2}}{dX}
                       +\frac{4S_0h^2}{d^2X^{n-2k}}.             \tag{4}
$$
Indeed $|\binom{1/2}j|\le1$, so degree $j$ in the two sums
has magnitude at most $S_0 h^j$ and $S_0 h^{j+1}/2$.
Summing their tails geometrically gives the first two terms.
The terms of degree at least two in $z$ cost at most
$4S_0 h^2 z^2$ before scaling since $ht,hz<1/2$.

### The two numerical cuts

For $n=4,6,7,8$ respectively use
$$
 (d_0,k,d)=(1,1,64/h^2),\quad(2,2,1),\quad(2,1,100),\quad(2,0,16).
$$
Here are the coefficient lists in ascending degree and the
values in (3).

| $h,n$ | $P_0$ | $P_3$ | $P_h$ | $A$ | $B$ | $e$ |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 5,4 | 8,16 | -20,-55 | 12,39 | -285/16 | 45 | 6 |
| 5,6 | -608,-3456,-3302 | 1520,6360,-2935 | -912,-2904,2817 | 264885/64 | 3360 | 14 |
| 5,7 | 43200,126592,67320 | -108000,-684250,-1534125 | 64800,557658,1180035 | -448875/8 | 529770 | 17 |
| 5,8 | 7232,19200,9000 | -50000,-393750,-871875 | 42768,342630,674325 | -11390625/512 | 31920 | 16 |
| 7,4 | 16,40 | -28,-91 | 12,51 | -777/8 | 126 | 8 |
| 7,6 | 2368,22080,27820 | -4144,-32424,-13951 | 1776,10344,4779 | -2841825/32 | 18480 | 17 |
| 7,7 | 338688,817280,292320 | -592704,-3383009,-9522366 | 254016,2565729,6213564 | 18846135/8 | 5683650 | 23 |
| 7,8 | 91648,268800,141120 | -117649,-453789,-1058841 | 26001,270459,678699 | -61261515/64 | -85470 | 21 |

Apply the rows $M(0,j)$ through $n$ and $M(1,j)$ through $k$.
Only the last value in each list survives, giving $A,2B$.
At $X_5=2^{42}$ and $X_7=2^{71}$ respectively, substitution
in (4) gives, in every row,
$$
                 |B|/d+E<|A|,\qquad |A|+|B|/d+E<2^e .
$$
The error decreases as $X$ grows. Hence $0<|X^nG|<2^e$
throughout the indicated lower range at $X\ge X_h$.
It follows that $0<|I|<1$ on each interval
$$
              d X^{n-k}\le Y\le 2^{-2e}X^{2n-2d_0-1}.           \tag{5}
$$
These intervals are impossible. The upper exponents are
$5,7,9,11$ and the lower exponents $3,4,6,8$. At $X_h$ each
upper endpoint exceeds the next lower endpoint. The last
exceeds $256X^{10}$ for five and $16\cdot5^{10}X^{10}$ for
seven. All comparisons persist at larger $X$ by the exponents.
The [[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/_index|finite checks]]
use these exact endpoint expressions.

## Hermite interpolation for large ratios

The following construction adapts the
[[theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_proof|divided differences of L10642]]
to products of radicals at the two inputs. For $n=8,10,11,\ldots$
put $m=\lfloor n/3\rfloor$, $r=n-3m$, $\alpha=m+1/2$ and
$b_n=|\binom{\alpha}n|$. We have
$$
                           4^{-n}\le b_n\le1.
$$
In fact $4^j\binom{\alpha}j$ is integral by expanding
$(1+t)^{m+1}(1+t)^{-1/2}$ and the coefficient never vanishes.
At $j=m+1$ the absolute binomial is
$4^{-m-1}\binom{2m+2}{m+1}\le1$, and it decreases thereafter.

Take $(u_0,u_1,u_2)=(0,3,h)$, $q_i=X+u_i$. Choose integers
$0\le v_i\le m$ with $\sum_i(v_i+1)=n+1$. Put
$$
 \begin{aligned}
 c_{ij}&=\binom{\alpha}j [t^{v_i-j}]
               \prod_{\ell\ne i}(u_i-u_\ell+t)^{-v_\ell-1},\\
 C_i&=\sum_{j=0}^{v_i}c_{ij}q_i^{m-j}.
 \end{aligned}                                                  \tag{6}
$$
Interpolate $s^\alpha$ at the nodes $q_i$, matching through
derivative $v_i$ there. There is a unique polynomial of degree
at most $n$ doing so, since a polynomial in the kernel has
$n+1$ zeros counted with multiplicity. Divide the interpolant
by $\prod_i(s-q_i)^{v_i+1}$. In the partial fractions the
coefficient of $(s-q_i)^{-1}$ is $C_i\sqrt{q_i}$ by expanding
at $q_i$ through degree $v_i$. Their sum is the coefficient of
$s^{-1}$ at infinity, hence the leading degree-$n$ coefficient
of the interpolant. Repeated Rolle applied to the interpolation
error gives
$$
 \sum_i C_i\sqrt{q_i}=\binom{\alpha}n \xi^{\alpha-n},
                      \qquad X\le\xi\le X+h.
$$
A common denominator $D_n$ for the $c_{ij}$ is
$$
 4^m \prod_{i<\ell}|u_i-u_\ell|^{v_i+v_\ell+1}.                  \tag{7}
$$
Indeed the coefficient of degree $j$ in
$(\Delta+t)^{-v-1}$ is $(-1)^j\binom{v+j}j/\Delta^{v+1+j}$.
At node $i$ the extra exponent of any one difference is at most
$v_i$. Multiplying the separate factors in (7) also works when
they share primes.

Compare the integer $D_n\sum_i C_i f(u_i)$ with
$M=D_n\sqrt Y\binom{\alpha}n\xi^{\alpha-n}$ using any such
common denominator. For
$$
                 R_i=\prod_{\ell\ne i}
                   (|u_i-u_\ell|-1)^{-v_\ell-1}
$$
we have $|C_i|\sqrt{q_i}\le (X+h+1)^\alpha R_i$. Indeed
$C_i\sqrt{q_i}$ is the coefficient of order $v_i$ in
$(q_i+t)^\alpha\prod_{\ell\ne i}(u_i-u_\ell+t)^{-v_\ell-1}$.
Bound that coefficient by the maximum modulus on $|t|=1$,
where all series converge since the node distances are at
least two. Using $\sqrt{Y+u_i}-\sqrt Y\le u_i/(2\sqrt Y)$ gives
$$
 \frac{|D_n\sum_i C_i f(u_i)-M|}{|M|}
 \le\frac{(X+h+1)^n}{2 b_nY}\sum_i u_iR_i .                     \tag{8}
$$
If this relative error is below $1/2$ for $Y\ge L_nX^n$,
the integer has absolute value strictly between zero and one on
$$
               L_n X^n\le Y\le
                  \frac{X^{2n-2m-1}}{4D_n^2 b_n^2}.             \tag{9}
$$
Indeed $0<|M|\le1/2$ there. If $q$ is the next degree used,
the upper endpoint reaches the next lower one provided
$$
                 X^{2n-2m-1-q}\ge4D_n^2 b_n^2 L_q.             \tag{10}
$$

### Joining all degrees at five and seven

For $h=5$ take $n=8$ and every $n\ge10$. For $h=7$ use
every $n\ge10$. Take $v_i=m$ if $i\le r$ and $v_i=m-1$
otherwise. Use
$$
              D_n=4^m(3h(h-3))^{2m+1},\qquad L_n=16\cdot5^n
$$
except as specified below. The denominator covers (7).
Since $R_i\le1$, $\sum_i u_i\le10$ and
$(X+h+1)/X<5/4$, (8) is at most $5/16$ in the required
range.

For $h=5$ use these four smaller common denominators from (6).

| $n$ | $(v_0,v_1,v_2)$ | $D_n$ |
| ---: | --- | ---: |
| 8 | 2,2,2 | 16200000 |
| 10 | 3,3,2 | 874800000 |
| 12 | 4,3,3 | 131220000000 |
| 15 | 5,4,4 | 787320000000000 |

At $h=5,n=10$ also take $L_{10}=256$. Here
$$
 b_{10}=\frac{77}{262144},\qquad
 c_{1,0}=-\frac{19}{69984},\qquad c_{2,0}=\frac{9}{20000}.
$$
For $i=1,2$, (6) gives
$\sum_j |c_{ij}|(X+u_i)^{3-j}<X^3/1024$ at $X=2^{42}$.
Dividing by $X^3$ makes each summand nonincreasing.
Thus the two terms with nonzero error in (8) satisfy
$|C_i|\sqrt{q_i}\le (X+6)^{7/2}/1024$.
The relative error is at most
$4(X+6)^{10}/(1024 b_{10}Y)<1/2$ for $Y\ge256X^{10}$,
as $8(1+6/2^{42})^{10}<1024 b_{10}\cdot256$.

For the finite part of (10), the table gives the degrees
to check and a strict lower bound for the ratio of its left
side to its right side at $X=X_h$.

| $h$ | $n$ | $q$ | Lower bound |
| ---: | --- | --- | ---: |
| 5 | 8 | 10 | 3 |
| 5 | 10 through 20 | $n+1$ | 3 |
| 7 | 10 through 12 | $n+1$ | 5 |

These rational comparisons follow by the expansion after (7).
The [[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/_index|replay of (6) and (10)]]
checks all 15 ratios and the denominators including the four
exceptions. For $n\ge18$ at five and $n\ge10$ at seven,
increasing $n$ by three increases the exponent on the left of
(10) by one and multiplies $D_n$ by $4(3h(h-3))^2$. Also
$$
 \frac{b_{n+3}}{b_n}
    =\frac{(\alpha+1)(n-\alpha)(n+1-\alpha)}
           {(n+1)(n+2)(n+3)}<1,\qquad
 X_h>\big(4(3h(h-3))^2\big)^2 5^3 .
$$
Since $L_{q+3}=5^3L_q$, the ratio increases. The last three
degrees in each finite range start the induction in all
three residue classes. The exponent on $X$ in (10) is positive,
so the inequalities hold throughout $X\ge X_h$.

The upper end of (5) at $n=8$ reaches the lower end of (9)
at $n=10$ in both cases. At five it also reaches the lower
end at $n=8$, since $16\cdot5^8 X^8<256 X^{10}$.
The lower ends of (9) tend to infinity, so the impossible
intervals cover every $Y$ in (2). This proves both numerical
cuts.

## A uniform cut for all gaps

Now take any $h=3+2^a$, $a\ge1$, and suppose $X\ge Ch^{17}$.
All implied constants below are absolute. We increase $C$
a finite number of times. In particular take $X>4(h+1)$.

### Integer polynomials with a common divisor

Use (3) at $n=4,6,7$ with the same $d_0,k$ as before.
At four take the coefficient lists
$$
 (4(h-3),(h-3)(h+3)),\quad(-4h,-h(h+6)),\quad
 (12,3(2h+3)).
$$
The rows $M(p,j)$ give
$$
 A=-3h(h-3)(h^2-3h+9)/32,\qquad B=9h(h-3)/2 .
$$
For $d=64/h^2$ the margin
$|A|-|B|/d=3h(h-3)(h-6)^2/128$ is comparable to $h^4$
on the allowed integers $h$.

At six and seven use nine columns, $r=0,1,2$ at each
node. Take in order $M(0,j)$ for $0\le j<n$ and $M(1,j)$
for $0\le j<k=8-n$. Clear each row by $4^7$ and use
the signed maximal minors of this eight-row matrix as a
coefficient vector, with signs from expansion along row nine.
It annihilates all eight rows. Divide every entry by
$h^2(h-3)^2$.

This division leaves integer polynomials. In each minor at
least two column pairs with the same $r$ at nodes $0,h$
survive. Subtracting the corresponding columns extracts
$h^2$. Pairing nodes $3,h$ instead gives $(h-3)^2$.
The two monic factors are coprime over $\mathbb Q$, and
division by their product is monic division over $\mathbb Z$.
If the deleted column belongs to node zero all three pairs
at $3,h$ survive, so **every coefficient at node zero retains
a factor $h-3$**. The fourth-order list also has this property.
Since $f(3),f(h)$ are multiples of $h-3$, it follows that
$h-3$ divides the testing integer $I$ at all three orders.

In a term of a minor the degree is at most the sum of the
row weights $j+p$ minus the sum of the surviving column
indices $r$. The former sums are $18,22$ and the latter sum
is at least seven. After division the degrees are therefore
at most $7,11$ respectively.

Let $\Delta_n$ be the determinant obtained by appending
$M(0,n)$ to the eight rows **before** clearing. Then
$A=4^{56}\Delta_n/(h^2(h-3)^2)$. The formulas are
$$
 \begin{aligned}
 P(h)&=h^6-9h^5+162h^4-837h^3+1458h^2-729h+729,\\
 \Delta_6&=\frac{27}{2^{22}}h^3(h-3)^3P(h),\\
 \Delta_7&=\frac{243}{2^{32}}h^5(h-3)^5(h-6)(h+3)
                         (2h-3)(h^2-3h+9).
 \end{aligned}                                                  \tag{11}
$$
For an exact finite expansion, only three columns involve
$h$, each of degree at most seven. Hence equality at
$h=0,\ldots,21$ proves both identities by interpolation.
The [[theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/_index|determinant check]]
uses rational elimination at those integers. We have
$P(5)=17659$, $P(7)=135325$ and $P(h)>0$ for $h\ge11$
by grouping the first six terms in consecutive pairs.
The allowed $h$ are $5,7,11,\ldots$, so neither determinant
vanishes there.

### Sizes and the first three intervals

At orders $4,6,7$ the degree bounds and (11) give
$$
 \begin{aligned}
 S_0&\ll h^{s_n},& (s_4,s_6,s_7)&=(2,7,11),\\
 |A|&\asymp h^{p_n},& (p_4,p_6,p_7)&=(4,8,11).
 \end{aligned}
$$
At six and seven, $|B|\ll S_0 h^{k+1}$ gives
$|B|/|A|\ll h^2$ at both orders. Take $d=\kappa h^3$ there
with one absolute $\kappa\ge1$ large enough for
$|B|/d\le |A|/2$ at every allowed $h$. This choice covers
the small $h$ as well. At four keep $d=64/h^2$.
Substituting in (4), the three error bounds in order are
$$
 \begin{aligned}
 E_4&\ll h^7/X+h^8/X^2,\\
 E_6&\ll h^{14}/X+h^3/X^2,\\
 E_7&\ll h^{19}/X+h^7/X^5.
 \end{aligned}
$$
Thus $E_n/h^{p_n}\ll h^8/X$ uniformly. Taking $C$ large
compared with the margins gives $0<|X^nG|\ll h^{p_n}$
for $Y\ge dX^{n-k}$.

Since $h-3\ge2h/5$, we get $0<|I|<h-3$ throughout each of
the following intervals for a fixed sufficiently small
$\delta>0$. Indeed $|I|\ll h^{p_n} X^{d_0+1/2-n}\sqrt Y$.
Each interval is therefore impossible by the common divisor.

| $n$ | Lower endpoint | Upper endpoint |
| ---: | --- | --- |
| 4 | $64X^3/h^2$ | $\delta X^5/h^6$ |
| 6 | $\kappa h^3 X^4$ | $\delta X^7/h^{14}$ |
| 7 | $\kappa h^3 X^6$ | $\delta X^9/h^{20}$ |

The first two joins need $X\ge(\kappa/\delta)h^9$ and
$X\ge(\kappa/\delta)h^{17}$.

### All higher degrees uniformly

For (9) take $n=8,10,11,\ldots$ with the new choices
$$
 (v_0,v_1,v_2)=(m,m,m-2+r),\quad
 D_n=4^m3^{2m+1}\{h(h-3)\}^{2m-1+r},\quad
 L_n=2000\cdot5^n h^{-3}.
$$
The three multiplicities sum to $n+1$ after adding one to
each index, and (7) gives this denominator. The index
$v_2=m-2+r$ at the last node is at least two for every
listed $n$ (this is why nine is skipped). In (8) the
zero node costs nothing. At three we have $R_1\le(h-4)^{-3}$.
At $h$ we have $R_2\le(h-4)^{-2m-2}$. Thus
$$
 3R_1+hR_2\le8(h-4)^{-3}\le1000h^{-3}.
$$
Using $(X+h+1)/X<5/4$ and $b_n\ge4^{-n}$ in (8)
now gives relative error at most $1/4$ on the lower range
of (9). The join from the seventh-order test to degree
eight needs $X\ge(2000\cdot5^8/\delta)h^{17}$.

Finally, for $q$ the next listed degree and
$t_n=2n-2m-1-q$,
$$
             4 D_n^2 b_n^2 L_q\le C_1^n h^{8m-7+4r}
$$
for an absolute $C_1>1$, by $b_n\le1$ and $q\le n+2$.
At $n=8$ we have $t_n=1$ and $8m-7+4r=17$.
For $n\ge10$ we have $t_n=m+r-2$ and
$$
 17t_n-(8m-7+4r)=9m+13r-27\ge0,\qquad
 8t_n-n=5m+7r-16\ge0,
$$
since $m\ge4$ or $m=3$ and $r\ge1$.
Consequently $C\ge C_1^8$ suffices for (10) at every
degree. Choosing $C$ to meet all the lower requirements
joins the intervals from (2) to infinity and excludes a
second input. This proves the uniform cut.
