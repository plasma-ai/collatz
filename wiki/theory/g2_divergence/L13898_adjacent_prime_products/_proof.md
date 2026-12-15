---
name: theory/g2_divergence/L13898_adjacent_prime_products/_proof
desc: |
  Bound the clocks by the quantitative Subspace Theorem.
  Separate observations in a short interval by comparing
  two square roots at two and over the reals. Use the
  next odd step for large gaps.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 2.1 and (1.1)
created: 2026-12-15T15:30:34Z
updated: 2026-12-15T15:30:34Z
---

# theory/g2_divergence/L13898_adjacent_prime_products/_proof

[[theory/g2_divergence/L13898_adjacent_prime_products/_index|..]]

***

Use the notation of the
[[theory/g2_divergence/L13898_adjacent_prime_products/_index|statement]].
Put $\theta=\log 3<1.6$. Iteration gives
$$
 0\le x_t-3^tu/2^{G_t}
 =\sum_{i<t}3^{t-1-i}2^{G_i-G_t}\le(3/2)^t-1                    \tag{3}
$$
since $G_t-G_i\ge t-i$. Also $2^{G_t}x_t\le4^tu$ by multiplying
$3x_i+1\le4x_i$.

## Two corrections and their square root

Take $t\ge128+16\log u$ with $g=g_t\ne2$ and put $p=G_t$,
$W=2^p$. Use either $r=t+1$ or the dates of (2). Set
$$
 m=r-t,\quad q=G_r-p,\quad A=3^m D_t,\quad B=D_r,\quad
 V=3^ru,\quad Z=(A+B)/2,\quad L=(B-A)/2.
$$
Write $a=0$ for $g=1$, $a=1$ for $g\ge3$. Then
$x_t\equiv3\bmod4$ in the first case and $x_t\equiv5\bmod8$
in the second. Hence $v_2(A+V)=p+1+a$ while
$2^{p+q+1}\mid B+V$ and $q\ge g$. Thus
$$
                v_2(Z+V)=v_2(L)=p+a.                          \tag{4}
$$
In particular $Z$ is odd and $L\ne0$. For consecutive dates
$$
 Z=W(3x_t-1-2^{g-1})-V,\quad L=W(2-2^{g-1}),\quad
 Z+V+2W=2^{p+g-1}(2x_{t+1}-1).                               \tag{5}
$$

Fix $k=K(D_tD_r)$. Since $AB\equiv V^2\equiv1\bmod8$, writing
$AB=Z^2-L^2=s f^2$ with $s$ signed squarefree and $f>0$ selects
one $s$ for the entire set. The four choices $\pm k,\pm3k$ have
distinct residues modulo eight and $f$ is odd. Put $Y=f\sqrt{s}$
in $F=\mathbb Q(\sqrt{s})$, of degree one or two, fixing the root.
At each place above two use $v(2)=1$. The factors $Z+Y,Z-Y$
have sum $2Z$ and product $L^2$. Their valuations must be different,
since equality would make both greater than one. They are therefore
$1,2(p+a)-1$. Separate the at most four choices of which sign
has the high valuation at each such place.

## Sizes at infinity

For consecutive dates (3) gives
$2^g\le3x_t+1\le3(3/2)^t(u+1)$. Since $p\ge t\ge128$
and $\log u\le t/16$, this gives $g\le .69p$ and
$\log V\le1.69p$. Using (3) in (5) cancels the term $V$, so
$|Z|\le4\cdot2^{1.69p}$ and $|L|\le2^{p+g}$.
For (2) we have $m\le q\le p/8$.
Here $|D_j|\le2^{G_j}(3/2)^j$ by (3), giving
$$
   \max(|A|,|B|)\le2^{p+(\theta-1)t+\theta q},\qquad
   \log V\le(9\theta/8+1/16)p.
$$
To bound $L$ more closely, write $2^q x_r=3^mx_t+C$.
By (3) on this segment $0\le C\le2^q((3/2)^m-1)$, whence
$$
    |L|=2^{p-1}|C+3^m-2^q|\le 2^{p+\theta q}.
$$
In both cases $|Y|\le |Z|+|L|$ and
$1\le|Z\pm Y|\le2^{1.9p}$ at each infinite place. The lower
bound follows from the upper bound and $L^2\ge2^{2p}$.

## A bounded number of subspaces

Use Evertse and Ferretti's
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_1|Theorem 2.1]]
with the [[../library/evertse_ferretti_2013_quantitative_subspace/definitions|normalizations (2.4) to (2.15)]].
For clarity the needed form follows. In dimension $n=3$ or $4$
take independent linear forms $L_{iv}$ over $F$ at each place,
at most ten distinct forms altogether. Use ordinary local absolute
values raised to $a_v=[F_v:\mathbb Q_\ell]/[F:\mathbb Q]$
above the rational place $\ell$, denoted by $\|\cdot\|_v$.
Write $\Delta$ for the product of the local norms of the local
determinants, $\mathcal H$ for the product of the local maximum
norms of all maximal minors of the list of distinct forms.
Take real weights of finite support with $\sum_i c_{iv}=0$
and $\sum_v\max_i c_{iv}\le1$. For $\delta=.003$ a bounded
number of proper linear subspaces over $F$ covers all $z\in F^n$
satisfying
$$
 \prod_v\max_i\big(\|L_{iv}(z)\|_v Q^{-c_{iv}}\big)
 \le \Delta^{1/n}Q^{-\delta},\qquad
 Q\ge\max(\mathcal H^{1/10},n^{1/\delta}).
$$
The bound depends only on the dimension, form count and saving.
For fixed forms, field and weights the list is fixed before $Q$ varies.

For (2) and for consecutive dates with $g\le p/4$ take
$z=(Z,Y,V)$. For consecutive dates with $g>p/4$ take
$z=(Z,Y,V,W)$. The exponents below bound the ordinary local
absolute values by $2^{p b}$ before applying the local weight.

- At infinity take $Z+Y,Z-Y,V$ and also $W$ in dimension four.
  Use their exact log absolute values divided by $p$.
- Above two in dimension three use $V,Z+V,Z\pm Y$ with exponents
  $0,-1,-2+1/p$, using the high sign.
- Above two in dimension four use $V,W,Z+V+2W,Z\pm Y$ with
  exponents $0,-1,-1-g/p+1/p,-2+1/p$ by (5).
- Above three use the coordinates with exponents zero except
  $-r\theta/p$ for $V$. Elsewhere use coordinates with exponent
  zero. All entries are algebraic integers.

The weights above each rational place sum to one. The two signs
at infinity contribute $2\log |L|/p$ together. The contributions
from $V$ at infinity and three total $\log u/p$. Thus the weighted
total of exponents is bounded above, respectively, by
$$
\begin{aligned}
 -1+2g/p+1/16+1/p &\quad (r=t+1,\ g\le p/4),\\
 -1+g/p+1/16+2/p &\quad (r=t+1,\ g>p/4),\\
 -1+2\theta q/p+1/16+1/p &\quad \text{in (2)}.
\end{aligned}
$$
All three are at most $-.23$. Round each exponent upward to
a multiple of $.01$, at total cost at most $3n/100\le .12$.
There are absolutely boundedly many lists, since the exponents
lie in $[-2,2]$ and the field has degree at most two.

For a rounded list $b_{iv}$ take its local means $\bar b_v$,
$Q=2^{8p}$ and $c_{iv}=a_v(b_{iv}-\bar b_v)/8$.
The local sums vanish. Each local range is at most two, so the
sum of local maxima is at most $6/8$. Each term in the local
maximum is bounded by $2^{pa_v\bar b_v}$. The resulting product
is at most $2^{-.11p/n}<Q^{-.003}$. The local matrices have
determinant of absolute value two at infinity and one elsewhere,
so $\Delta=2$. The coordinates, two signs and one extra form
give at most ten forms. Their maximal minors are integers of
size at most $n!2^n\le384$ and include one. Thus $\mathcal H\le384$
and $Q\ge2^{1024}$ exceeds the required threshold. This gives
an absolute bound on the number of subspaces for fixed $k$,
also when $u$ varies.

## Extracting clocks and dates

Fix a subspace, a choice of signs and one place over two. In
dimension three the valuations of the three local forms in order
are $(0,p+a,2(p+a)-1)$. Three rows with distinct values of
$p+a$ have nonzero determinant. Indeed each successive column
difference of valuations increases strictly with the row parameter.
The same holds for any later column minus any earlier column. A
pairwise exchange shows that matching columns in reverse order
to increasing rows uniquely minimizes the valuation. This determinant
term cannot cancel. The forms are independent, so the corresponding
points cannot all be in the subspace. There are at most two values
of $p+a$ and hence at most four clocks. On one orbit $p+a$ increases
strictly on the selected dates, since $p$ advances by at least $g$.

In dimension four the row is $(0,p,p+g-1,2p+1)$.
The adjacent differences $p,g-1,p-g+2$ all strictly increase
between successive rows with $p'\ge4p$ by $p/4<g\le .69p$.
Four such rows are impossible by the same determinant argument.
Select the smallest remaining clock $P$ and remove $[P,4P)$.
Three such intervals therefore suffice per subspace. On one
orbit the clock after each selected date exceeds $5p/4$, so
each interval contains at most seven selected dates since
$(5/4)^7>4$. This proves (1). It also covers the clocks in part 3
with an absolute number of intervals $[P,4P)$ for a fixed $k$.

On a path missing one the odd sites are at least seven since
$1,3,5$ reach one. Multiplying the updates gives
$G_t\le\log u+t\log(22/7)$. The number of gaps one among the
first $t$ is at least $2t-G_t$, which tends to infinity.
For each finite list of kernels (1) permits only finitely many
occurrences at the counted dates. At gap two the recurrence
gives $D_{t+1}=3D_t$.

For (2) fix one of the at most two first dates per subspace on
this orbit. Put $c=A/V=D_t/(3^tu)\ne0$. In the coordinates
$z=Z/V$, $y=Y/V$ the subspace lies in a nonzero affine linear
equation, and
$$
                         y^2=c(2z-c).
$$
Substituting $z=(y^2+c^2)/(2c)$ in the linear equation gives
a nonzero polynomial of degree at most two. Each point fixes
$B/V=2z-c$. On the selected second dates $v_2(1+B/V)=G_r+1+a_r$
increases strictly, where $a_r$ is defined by the gap at $r$.
Thus at most two second dates are possible per first date in
this subspace. This proves (2).

## Counting small individual kernels

On the clock interval of part 2 give each retained date with
$K(D_t)\le X$ one factorization $K(D_t)=A_t B_t$ in positive
integers. Two dates with the same second factor give
$K(D_tD_r)=K(A_t A_r)$. Hence in any group with $A_t\le A$
the multiplicities $d_b$ of the second factors satisfy
$$
                 \sum_b\binom{d_b}2\ll A^2.                   \tag{6}
$$
Indeed (2) bounds the number of pairs for each ordered pair of
first factors across all $b$ combined.

When there is a prime above $X^{3/4}$, use it as $B_t$. It is
unique and $A_t\le X^{1/4}$. By (6) at most $O(X^{1/2})$ dates
share such a prime with another date. There are at most $\pi(X)$
others in this group.

In the remaining group choose $A_t\le B_t\le X^{3/4}$.
If the kernel is at most $X^{3/4}$ use $A_t=1$. Otherwise
a prime between $X^{1/4}$ and $X^{3/4}$ and its complement
work after sorting. If all primes are smaller, multiply primes
until first reaching $X^{1/4}$, then use the product and its
complement. For $A_t\le A$, $B_t\le B$, (6) and Cauchy-Schwarz give
$$
           \sum_{b\le B} d_b
            \le B+\left(2B\sum_b\binom{d_b}2\right)^{1/2}
            \ll B+A\sqrt B .
$$
The dates with $A_t\le X^{1/4}$ therefore cost $O(X^{3/4})$.
For the rest take $A_t\in(A/2,A]$ with $A=2^{-j}\sqrt X>X^{1/4}$
and $j\ge0$ integral. Use $B=2X/A$. Summing $O(X/A+\sqrt{XA})$
over these intervals gives $O(X^{3/4})$ by two geometric series.

## Comparing different starts

Return to consecutive dates, now with $t\ge128+32\log u$.
Use the cover by intervals $[P,4P)$ for a fixed $k$. Within each
interval first separate gap one from gaps above two, then partition
$(t,p,g)$ into boxes of side at most $P/1000$. Only an absolute
number is needed since $t\le p$ and $g\le .69p$. We work for
sufficiently large $P$, with the threshold absolute. For smaller
$P$ both $t$ and $u$ are absolutely bounded.

In a nonempty box let $H$ be the least clock, $m$ the greatest
date, $h$ the least gap. In this comparison use the common scales
$W=2^H$, $L=3^{m+1}$ and write
$$
 d_0=3^{m-t}2^{p-H},\quad d=d_0(2-2^{g-1}),\quad
 A=d_0(3x_t-1-2^{g-1}),\quad Z=WA-Lu .
$$
Thus $Z-Wd=3^{m-t+1}D_t$ and $Z+Wd=3^{m-t}D_{t+1}$.
All $Z^2-W^2d^2=s f^2$ have the same signed squarefree part
as before, with $f>0$. For positive $s$ label the points by
$|Z|/f$ modulo four, using the inverse of the odd denominator.
There are at most two labels. For negative $s$ use one label.

Take two observations with the same label. For the second write
$v,r,e_0,e,C,V$ in place of $u,t,d_0,d,A,Z$. Choose the sign of
the odd integer $R$ satisfying
$$
  R^2=(Z^2-W^2d^2)(V^2-W^2e^2),\qquad R\equiv ZV\bmod4.
$$
Since $v_2(ZV+R)=1$, $j=2(ZV-R)/W^2$ is integral. Put
$D=\max(|d|,|e|)$ and $B=\max(D,|Z|/W,|V|/W)$. Then
$|j|\le4DB$. Indeed for positive $s$ the label equality and
$s\equiv1\bmod4$ ensure that $R$ has the sign of $ZV$.
Replacing $|Z|$ by $\sqrt{Z^2-W^2d^2}$ costs at most $W|d|$,
and likewise for $V$. For negative $s$, both $|ZV|$ and $|R|$
are at most $W^2|de|$.

Expanding the square gives
$$
 e^2 Z^2+d^2 V^2-jZV=W^2(d^2e^2-j^2/4).                       \tag{7}
$$
Substitute $Z=WA-Lu$, $V=WC-Lv$. Reducing modulo $W$ first
gives an integer $l$ with $e^2u^2+d^2v^2-juv=Wl$ since $L$ is odd.
Dividing the expansion by $W$ then gives
$Ll\equiv 2e^2uA+2d^2vC-j(vA+uC)\bmod W/4$.
Multiply by $uv$ and eliminate $juv$ to get
$$
        Luvl\equiv P_*=(e^2u^2-d^2v^2)(vA-uC)\pmod{W/4}.      \tag{8}
$$
In particular $vA-uC=(vZ-uV)/W$ eliminates the large terms
involving the starts.

## A small or large next gap

The differences of dates, clocks and gaps in the box are at
most $.001H$. Thus for all sufficiently large $H$,
$$
 u,v\le2^{.032H},\quad d_0,e_0\le2^{.003H},\quad
 D\le2^{h+.004H},\quad B\le2^{.65H}.
$$
Indeed $t\le1.001H$, $2^g\le3(3/2)^t(u+1)$, and
$Z/W=d_0(3(x_t-3^tu/2^p)-1-2^{g-1})$. Apply (3), and likewise
for the second start. The bounds on $j$ and $vA-uC$ now give
$$
             |uvl|\le2^{h-.21H},\qquad |P_*|\le2^{2h+.76H}.     \tag{9}
$$
For the first bound use $D^2\le DB$ and
$.004+.65+4\cdot.032-1<-.21$. For the second use
$.008+.65+3\cdot.032<.76$.

If $h\le .115H$, (9) gives $l=0$ and then (8) gives $P_*=0$.
If $|e|u\ne|d|v$ we would have $vA=uC$ and hence $Z/u=V/v$.
The left side of (7) would vanish since $l=0$, whereas
$juv=e^2u^2+d^2v^2$ gives $j>2|de|$. This is impossible. Thus
$$
                          |e|u=|d|v.                          \tag{10}
$$
For a common gap this gives $e_0u=d_0v$.

If $h>.115H$, put $S=2^{h-1}$, which divides $W/4$ for large
$H$. The next step gives $d\equiv 2d_0$ and $A\equiv-2d_0$
modulo $S$, and likewise for $e,C$. Consequently
$$
   Luvl\equiv P_0=8(e_0u-d_0v)^2(e_0u+d_0v)\pmod S,\qquad
   |P_0|\le2^{.106H}.                                        \tag{11}
$$
Suppose $l\ne0$ and write $X'=Luvl$, $Y'=X'-P_0$.
Since $H\le p\le2t+\log u$, $m\ge .48H$. Thus
$|X'|\ge3^{.48H}$, $Y'\ne0$ for large $H$, and (9) gives
$M=\max(|X'|,|Y'|)\le2^{3H}$.

Use the rational finite-place Subspace Theorem, as in (1.1)
of Evertse and Ferretti. For two fixed independent rational
forms at each of infinity, two and three, the integer pairs
with the product of the six absolute values below $M^{-\epsilon}$
for fixed $\epsilon>0$ lie on finitely many lines. If a primitive
pair is required, division by the common divisor cannot increase
that product, by the product formula. Use $X',X'-Y'$ at infinity
and the two coordinates at two and three. By (9) and (11) the
product is at most
$$
              |X'P_0|/(SL)\le 2^{1-.104H}<M^{-.03}.
$$
The forms and saving are independent of $k$ and the box.
Since $Y'/X'$ tends uniformly to one, only the diagonal can
remain for large $H$. But then $S\mid uvl$, impossible by (9).
It follows that $l=0$. Now (11) gives $P_0=0$, hence $e_0u=d_0v$
even with different gaps.

Whenever $e_0u=d_0v$, taking binary valuations gives equal clocks.
The ratio of starts is then a power of three. It is one since both
starts are prime to three or both belong to one $(X,2X]$. This
also gives equal dates. There are at most two labels in each box,
proving the prescribed-gap count. When pooling $g_t\ge .12G_t$
take only those observations in defining the box minima. Then
$h\ge .12H$ and the large-gap comparison applies. This proves part 3.

## Counting exceptional starts

Assume $X/w\ge1$, since otherwise the list is empty. Bounded
initial clocks allow absolutely boundedly many starts. There
are $O(X/w)$ choices of kernel, box and label for the other
observations. Gap one and the boxes with $h>.115H$ already
cost $O(X/w)$ starts. In a remaining choice with gaps above
two let the smallest gap be $j+2$. For any larger gap $n+2$ in
this choice, (10) shows that its start is divisible by
$$
 B_{n,j}=\frac{A_{n,j}}{3^{v_3(A_{n,j})}},\qquad
 A_{n,j}=\frac{2^n-1}{\gcd(2^n-1,2^j-1)} .
$$
Indeed the ratio of the larger-gap start to the smaller-gap
start is $(2^n-1)/(2^j-1)$ times powers of two and three.
The gcd is $2^{\gcd(n,j)}-1\le2^{n/2}$ by the Euclidean algorithm.
For even $n$, $v_3(2^n-1)=1+v_3(n/2)$ by lifting the exponent
on $4^{n/2}-1$. For odd $n$ it is zero. Thus $B_{n,j}\gg2^{n/2}/n$.

Retain the smallest gap and the indices $n\le8\log(2w)$ per
choice. These cost $O(X\log(2w)/w)$ by uniqueness at a given
gap. Across the whole list, all remaining starts are multiples
of some $B_{n,j}$ with $1\le j<n$ and $n>8\log(2w)$. Counting
each set of multiples through $2X$ once gives at most
$$
                 O\left(X\sum_{n>8\log(2w)} n^2 2^{-n/2}\right)
                 =O(X/w).
$$
This proves part 4.
