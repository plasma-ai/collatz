---
name: theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_proof
desc: |
  A determinant counts coefficients in one interval of
  precisions. An auxiliary polynomial excludes large arrays
  of products at separated precisions. Counting the possible
  ratios over all dates then gives both bounds.
tags: []
sources: []
created: 2026-12-15T14:33:20Z
updated: 2026-12-15T14:33:20Z
---

# theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_proof

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_index|statement]].
Write $\log=\log_2$, $\theta=\log 3$, $\beta=2-\theta$ and
$T=b/\beta$. We have
$$
 84/53<\theta<8/5,\qquad
 \log(16/5)<1.68,\qquad \log(16/15)<.094
$$
by $2^{84}<3^{53}$, $3^5<2^8$, $2^{58}<5^{25}$ and
$16^{32}<8\cdot15^{32}$. In particular $\theta/\beta>3.818$.

At one, $xD_t=-3^t x^2$ gives $A_t=1$, while $B_t=0$
by definition. Consider only $m=x_t-1>0$. Write $G=G_t$,
$D=D_t$ and $g=\gcd(x,m)$. For $v=x$ or $m$ we have
$$
  K(vD)=\frac{K(v)K(D)}{h_v^2},\qquad
  h_v=\gcd(K(v),K(D))\mid g .                                  \tag{2}
$$
Indeed $x$ is odd and $D=2^Gm-3^t x$. In particular
$K(vD)\ge K(D)/g$ and $K(vD)\ge K(v)/K(D)$.

## 1. A local count

Write $b_p(u)=v_p(u)\log p$ with $b_p(0)=\infty$.
Fix $p=2$ or $3$, $Z\ge2$, $w_0=\log Z$ and
$\lambda=L/w_0\ge3.8$. Suppose positive integers
$z\le Z$ have integer witnesses $U,V\ge1$ with $p\nmid zUV$ and
$$
   b_p(z(U/V)^2-M)\ge L,\qquad
   \log U\le H_U,\quad \log V\le H_V,\quad
              H_U+H_V\le .92L-w_0                             \tag{3}
$$
for one $p$-adic unit $M$. There are $O(Z^{.999})$ such
integers $z$, uniformly in these data, and at most two
ratios $U/V$ per $z$.

Indeed split the ratios by their residue modulo four at two
or modulo three at three. For one $z$ in either part, two
ratios have cross difference $U_iV_j-U_jV_i$ with $b_p$
at least $L-1$, by factoring the difference of squares.
Its size is at most $2^{H_U+H_V}<2^{L-1}$.

For the count take $w_0$ sufficiently large, the bounded case
being trivial. Put
$$
 \begin{gathered}
 s=\lfloor.999w_0/\log p\rfloor,\qquad
 \sigma=(s-2)\log p\ge.998w_0,\\
 d=\lfloor5\lambda\rfloor,\quad n=2d,\quad
 K_0=10^5,\quad r_0=\lceil n/K_0\rceil .
 \end{gathered}
$$
Take $K_0$ distinct $z_i$ if possible in one class modulo
$p^s$ and one part of the split above. Choose one witness
for each. At each point use rows $0\le r\le r_0$ with
two blocks of columns, $0\le j<d$ in each,
$$
       4^r\binom jr V_i z_i^j,\qquad
       4^r\binom{j-1/2}r U_i z_i^j .
$$
They are integral since $4^k\binom{-1/2}k=(-1)^k\binom{2k}k$.
The binomial convolution bounds both multipliers by $4^r2^j$.
Thus a nonzero $n$-row determinant $\Delta$ satisfies
$$
 \log|\Delta|\le w_0d(d-1)+(H_U+H_V)d+O(d^2),                 \tag{4}
$$
including $\log(n!)$, uniformly even for unbounded $d$.

On this $p$-adic class use the binomial series
$f(z)=(U_1/V_1)(z/z_1)^{-1/2}$ about $z_1$.
The coefficient of $(z-z_1)^k$ in $z^jf(z)$ has valuation
at least $-2k$. Thus the series converges and $f(z_i)$
agrees with $U_i/V_i$ modulo four or three, since $s\ge4$.
Their squares agree to precision $L$ in $b_p$ by (3).
Consequently
$$
 e_i=(U_i/V_i)/f(z_i)-1,\qquad b_p(e_i)\ge L-1 .
$$
At $z_i$ the local series $(U_i/V_i)(z/z_i)^{-1/2}$
equals $(1+e_i)f(z)$ by squaring and matching constant terms.
The row takes the Taylor coefficient of order $r$ of
$z^j$ and $z^j(1+e_i)f(z)$ at $z_i$, multiplied by
$(4z_i)^rV_i$. In particular $e_i$ stays fixed at all orders.

Multiply each row temporarily by $p^{sr}$. On expansion about
$z_1$ the only vectors used, up to scalar, are
$$
 A_k(i,r)=p^{sr}(4z_i)^r V_i\binom kr(z_i-z_1)^{k-r},
                    \qquad e_i A_k(i,r),
$$
zero for $k<r$. Including the scalar coefficient, their
entries have $b_p$ at least $\sigma k$ and $\sigma k+L-1$,
respectively. These bounds justify the termwise expansions.
In a nonzero determinant term the indices must be distinct
within each list. If $u$ columns use the second list and
$S$ is the sum of the selected row orders, the lower bound
after undoing the scaling is
$$
 \begin{aligned}
 &\sigma\left(\binom{2d-u}2+\binom u2\right)+(L-1)u-w_0 S\\
 &\qquad\ge \sigma d(d-1)+(L-1)d-\frac{(L-1)^2}{4\sigma}-w_0 S .
 \end{aligned}
$$
The right side bounds $b_p(\Delta)$ by multilinearity.

If the rows span, choose a basis. When $n\le K_0$ extend
$d$ independent rows of order zero, available by Vandermonde
in the first block. Here $r_0=1$ and $S\le d$.
Otherwise $S\le2n^2/K_0\le.002\lambda^2$ for any basis.
By (3), the lower bound exceeds (4) by at least
$w_0\lambda^2$ times
$$
 .08(5-1/3.8)-.002\cdot25-1/(4\cdot.998)-.002-O(1/w_0)>0 .
$$
This is impossible. A column dependence gives rational
polynomials $F,H$ of degrees below $d$, not both zero, with
$$
        F(z)+H(z)(U_i/V_i)(z/z_i)^{-1/2}
$$
vanishing to order at least $r_0+1$ at every $z_i$.
If either polynomial were zero, the other would have at
least $K_0(r_0+1)$ zeros with multiplicity, which is
impossible. Apply $2zH\,d/dz-(2zH'-H)$.
The polynomial $2z(HF'-H'F)+HF$ vanishes to order at least
$r_0$ at each point and has degree at most $2d-2$. Its
leading coefficient is nonzero since $1+2(\deg F-\deg H)$
is odd. This contradicts $K_0r_0\ge2d$. Summing over at
most $2p^s$ classes proves the count.

## 2. Two ratios at late dates

We will bound the number of ratios across all dates beyond
a sufficiently large fixed multiple of $b$. For $t>10^6b$
use the following two representations $R=c(U/V)^2$ with
$c$ signed squarefree and $U,V$ positive integers.
$$
 \begin{array}{c|c|cc|c|cc}
 \text{kernel}&R&p&q&l&a&h\\ \hline
 A_t&-D/(3^t x)&2&3&t&.79&.841\\
 B_t&D/(2^Gm)&3&2&\theta(t-v_3(m))&.31&.550
 \end{array}
$$
In each row $|c|$ is at most three times the kernel. With
$|c|\le X^2$ we have
$$
 R\ne1,\quad p\nmid cUV,\quad b_p(R-1)\ge l,\quad
 b_q(V)\ge al,\quad \log\max(U,V)\le hl .                    \tag{5}
$$
The reduced rational $U/V$ also has log height at least $.49l$.
Here the log height is the log of the larger absolute coordinate
in lowest terms.

Indeed $x_{i+1}+1\le(3/2)(x_i+1)$. No earlier site is one,
and only the first can be three. Hence
$$
 |D|\le 2^G x_t=x\prod_{i<t}(3+1/x_i)\le 2x(16/5)^t .
$$
For $A_t$ put $e=t\bmod2$ and use
$-3^e xD=cU^2$, $V=3^{(t+e)/2}x$. Then $|c|\le3A_t$,
$U,V$ are odd and $G\ge t$ gives the precision at two.
The size bounds follow from
$\log U\le t\log(16/5)/2+b+O(1)$ and
$\log V\le\theta t/2+b+O(1)$.

For $B_t$ put $j=v_3(m)$. Then $l\ge t-b-2$, so $j<t$
and $v_3(D)=j$. Take $U/V$ reduced. The signed squarefree
representative $c$ of $R$ has absolute value $B_t$ with
at most the factor two inserted or removed. The precision
at three follows from $R-1=-3^t x/(2^Gm)$ and
$2v_2(V)=G+v_2(m)+v_2(c)\ge l/\theta$. The reduced height
of $R/c$ gives
$$
 2\log\max(U,V)\le\log |c|+\log\max(|D|,2^Gm)-\theta j
             \le l+t\log(16/15)+3b+O(1)<1.1l .
$$
In both rows, with $u,v$ the reduced coordinates,
$c u^2-v^2$ is nonzero with $b_p$ at least $l$.
This gives the asserted lower height by $|c|\le X^2$.

Fix one row and keep $|c|\le X^2$. In any interval
$L\le l\le1.001L$ with $L\ge10^6 b$, each $c$ permits
at most two ratios. For any fixed integer $C\ne0$, the number of
different integers $z$ with $c=Cz$, $1\le z\le Z\le2X^2$, is
$$
                              O(Z^{.999}).                   \tag{6}
$$
Indeed $W=q^{\lceil aL/\log q\rceil}$ divides every $V$.
For $c=Cz$, the quantities $z(U/(V/W))^2$ agree with the
unit $W^2/C$ to precision $L$ at $p$.
The sum of the two log bounds after division is at most
$(2.002h-a)L<.90L$ in either row. Apply (3) since
$\log Z\le2b+1<.02L$, using $Z=2$ if needed.
The uniformity in $C$ will allow us to fix either factor.

## 3. A polynomial at a rational point

For degrees $d_i\ge1$ in $r$ variables define the index of
a polynomial at a point to be the least $\sum_i j_i/d_i$
over nonzero Taylor coefficients of multiorder $j$ there.
Index adds under products by the lowest weighted parts.
A Taylor derivative, meaning a partial derivative divided
by the multiorder factorial, lowers index by at most its
weight. Let $\|P\|_1$ sum the absolute coefficients.

For fixed $r$ and $0<\eta<1$ there exists $\delta>0$ with
the following property. Let $P$ be a nonzero integer polynomial
of degrees at most $d_i$, and $y_i$ rationals of log heights
$h_i$. Its index at $y$ is below $\eta$ if for some $B>0$
$$
 d_{i+1}\le\delta d_i,\qquad d_i h_i\ge B,\qquad
             \log\|P\|_1+\sum_i d_i\le\delta B .              \tag{7}
$$

For $r=1$ a zero of order $k$ forces divisibility over the
integers by the $k$th power of the primitive linear factor.
The leading and lowest nonzero coefficients give
$\log\|P\|_1\ge k h_1$, so take $\delta=\eta/2$.

For $r>1$ write $P=\sum_{a=1}^s F_a(Y')G_a(Y_r)$ by matrix
rank, with both lists independent over the rationals, $Y'$
the first $r-1$ variables and $s\le d_r+1$.
Choose $s$ partials of total order at most $s-1$ in $Y'$
whose rows on $(F_a)_a$ are independent over $\mathbb Q(Y')$.
Indeed the spans of the row and its derivatives through
successive orders increase until full. A stationary span
is closed under all partials, so its reduced echelon basis
is constant. Each derivative of a basis row belongs to the
span and has all pivot entries zero. A proper constant span
would contradict independence. In one variable this gives
independent rows on $(G_a)_a$ for orders $0,\ldots,s-1$.

Take the determinant $W$ of the Taylor derivatives of $P$
with the selected partials indexing rows and the last
variable orders indexing columns. By matrix multiplication
$W$ is a nonzero product of a polynomial in $Y'$ and a
polynomial in $Y_r$. It is integral, of degrees at most
$s d_i$, and
$$
             \log\|W\|_1\le s(\log\|P\|_1+2\sum_i d_i)
$$
by the binomial coefficients and $\log(s!)\le s d_r$.
Taking a nonzero coefficient in the opposite variables gives
each factor up to scalar with integer coefficients and norm
at most $\|W\|_1$. Apply induction to both with degrees
$s d_i$, parameter $sB$ and tolerance $\eta^2/32$.
This works for $\delta\le\eta/8$ with $3\delta$ at most
both inductive constants. In the original weights $W$ has
index strictly below $s\eta^2/16$.

If $P$ had index at least $\eta$, the row derivatives
would cost at most $(s-1)/d_{r-1}\le\delta$. The number
of columns of order at most $\eta d_r/4$ is
$\min(s,1+\lfloor\eta d_r/4\rfloor)\ge s\eta/8$ since
$s\le2d_r$. Every entry in these columns has index at least
$\eta/2$, counting a zero entry as infinite. This forces
index at least $s\eta^2/16$ for $W$, proving (7).

## 4. Products at separated precisions

Take $k=3000$ and $r=k^2$. For either fixed row of (5)
there are absolute $C_*,J>1$ such that no $r$ observations
with $|c_i|\le X^2$ can have both of the following properties.

* In some order their coefficients form an array
  $c_{uv}=\epsilon A_u B_v$ for $1\le u,v\le k$ with
  $\epsilon=\pm1$ fixed and positive integer factors.
  Repetitions are allowed.
* In increasing order of precision they satisfy
  $l_1\ge C_* b$ and $l_{i+1}\ge Jl_i$.

Suppose such observations exist, indexed in the second
order. Write $y_i=U_i/V_i$ and take $p$-adic units
$\alpha_i=y_i R_i^{-1/2}$ using the series at one.
Then $\alpha_i^2=1/c_i$ and $b_p(y_i-\alpha_i)\ge l_i-1$.
At two the first term after the constant loses one bit and
terms of degree $j\ge2$ have at least $j(l_i-2)$ bits.
At three the binomial coefficients are integral.

Put $M_0=1000l_r$, $d_i=\lceil M_0/l_i\rceil$, so
$M_0\le d_i l_i\le1.001M_0$. We construct a nonzero integer
polynomial $P$ of degrees at most $d_i$ such that
every monomial with nonzero coefficient has exponent
vector $e$ satisfying $\sum_i(d_i-e_i)/d_i\ge.48r$, and
$$
 \text{index of }P\text{ at }\alpha\ge .48r,\qquad
                  \log\|P\|_1\ll b\sum_i d_i .               \tag{8}
$$

Among the $N_0=\prod_i(d_i+1)$ exponent vectors, the fraction
with $\sum_i e_i/d_i<.48r$ is at most $\exp(-.0008r)$.
Indeed for independent uniform exponents each centered
summand has exponential moment at $u$ bounded by
$\cosh(u/2)\le\exp(u^2/8)$ by convexity. Use $u=-.08$.
The same bound holds for the reflected exponents $d_i-e_i$.

To kill a Taylor coefficient of multiorder $j$ at $\alpha$,
multiply its equation by $\prod_i c_i^{d_i}$. Each nonzero
entry then has the form
$$
       \prod_i\binom{e_i}{j_i}(\sqrt{c_i})^{2d_i-e_i+j_i},
       \qquad \sqrt{c_i}=1/\alpha_i .
$$
Choose square roots of all $A_u,\epsilon B_v$ in an algebraic
closure of the local field. Each $\sqrt{c_i}$ is a signed
product of two of them. Collect terms by the parities of
the exponents of these $2k$ roots and set each resulting
integer coefficient to zero. These sufficient equations
have entries bounded by $H_0=2^{(1+2b)\sum d_i}$, since
each root has absolute size at least one in a complex embedding.

Counting also the excluded monomials, fewer than
$N_0/4$ equations suffice since
$(1+2^{2k})\exp(-.0008r)<1/4$. On integer vectors with
entries from zero to $T_0=\lceil3N_0H_0\rceil$ each output
coordinate has at most $2N_0H_0T_0+1<(T_0+1)^2$ possibilities.
Two vectors have the same outputs. Their difference gives
(8) since $\log N_0\le\sum d_i$.

Apply (7) with $\eta=.005$ and $B=.49M_0$ by the reduced
height bound in Section 2. Choose $J$ with $1.001/J\le\delta$,
then $C_*\ge10^6$ sufficiently large, using
$b\sum d_i\le1.001rM_0/C_*$. This ensures the size bound
in (7) and $\log\|P\|_1+\sum d_i\le.001rM_0$.
Thus a Taylor derivative $P_j$ of weight below $.005$
gives a nonzero integer
$$
                 W=P_j(y)\prod_i V_i^{d_i-j_i}.
$$
Use the original denominators here. In each term their
remaining exponents are $d_i-e_i$, giving $b_q(W)\ge.48arM_0$.
At $p$ the Taylor expansion of $P_j$ about $\alpha$ has
integral coefficients there and index at least $.48r-.005$.
Hence
$$
       b_p(W)\ge(1-1/l_1)M_0(.48r-.005)\ge.474rM_0 .
$$
The real size including derivative multipliers gives
$\log|W|\le(1.001h+.001)rM_0$. This contradicts
$.474+.48a>1.001h+.001$ for both rows.

## 5. Counting over all precisions

For each row of (5), the observations with $l\ge C_* b$
and $|c|\le Y$, $X\le Y\le X^2$, use at most
$$
                  O(Y/\log Y)\quad\text{different ratios }R. \tag{9}
$$
First fix $c$. Cover its precisions greedily by intervals
$[l,Jl]$, taking the least uncovered precision each time.
The precisions are discrete. Fewer than $r$ intervals suffice
by Section 4 with a constant array. Each uses $O_J(1)$
intervals of Section 2 and hence gives $O_J(1)$ ratios.

Select one observation per $c$ and separate the signs.
Choose one factorization $|c|=AB$ per value. In a bipartite
graph on the two factor sets give edge $(A,B)$ its precision.
Call two precisions close when the larger is at most $J$
times the smaller. At any vertex and any specified precision,
the number of incident edges close to that precision with
other factor at most $Z\le2X^2$ is $O_J(Z^{.999})$ by (6).
Indeed the allowed interval above $C_* b$ needs only
$O_J(1)$ intervals of Section 2, and the fixed multiplier
contains the vertex and sign.

Suppose this local count at every vertex is at most a
fraction $\epsilon_0$ of the opposite vertex set. Write $d$
for the edge density. Draw $k$ independent uniform vertices
with replacement on each side. The probability of all $k^2$
edges is at least $d^{k^2}$. Given the first side draws it
is the $k$th power of their common neighbor fraction. That
fraction has mean at least $d^k$ by averaging the $k$th
powers of the normalized degrees on the second side.
Apply convexity again.

In a complete array two different cells must have close
precisions by Section 4. For any specified pair of cells,
expose all draws except one used in the second cell and
absent from the first. Given the first edge its precision
is fixed, as is one endpoint of the second, so the probability
of the pair with close precisions is at most $\epsilon_0$.
The draws are independent even when values can repeat. Thus
$$
                         d^{k^2}\le k^4\epsilon_0 .
$$

Discard $|c|\le Y^{3/4}$ at trivial cost. If all prime
factors are at most $\sqrt Y$, multiply to first reach
$Y^{1/8}$. The product is at most $Y^{5/8}$, so both it
and its cofactor are at least $Y^{1/8}$. Group the two
factors in dyadic intervals $[U,2U),[V,2V)$, using all
integers in those intervals as vertices. Then $UV\le Y$
in a nonempty group and
$\epsilon_0\ll_J\min(U,V)^{-.001}\ll_J Y^{-.001/8}$.
This saves a fixed power after summing $O((\log Y)^2)$
groups.

Otherwise $|c|=A p'$ for a prime $p'>\sqrt Y$. Group
$U\le A<2U$ dyadically, $U\le\sqrt Y$. The prime side
can be padded with isolated vertices to size comparable
to $Y/(U\log Y)$ since $p'\le Y/U$. The prime upper bound
follows by summing over dyadic intervals the bound from
$\prod_{n<p'\le2n}p'\le\binom{2n}n\le4^n$.
The two local fractions are
$O_J(U^{-.001})$ and $O_J((Y/U)^{-.001}\log Y)$,
both $O_J(U^{-.0005})$. Thus this group has at most
$$
                 O_{J,k}((Y/\log Y)U^{-.0005/k^2})
$$
edges. Summing over powers of two starting at one proves (9).

## 6. The return times and a progression

We may strengthen (1) by replacing $w$ by $\min(w,b)$.
Make this replacement and put $t_0=\lfloor\sqrt{\log w}\rfloor$.
By (3) and (4) of the
[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof|proof of L13890]],
outside $o(X)$ starts we have uniformly
$$
              \max_{s\le t}|G_s-2s|=o(t)
                   \qquad(t_0\le t\le N).                   \tag{10}
$$
Also for fixed $\varepsilon>0$, outside $\varepsilon X$ starts
for large $b$ we can assign one visit
$$
    x_n=z\le C_\varepsilon,\quad
    n=T+O_\varepsilon(\sqrt b),\quad
    G_n=2T+O_\varepsilon(\sqrt b).                            \tag{11}
$$
These estimates precede the arithmetic argument there.

Fix $t,G,m$ and the sign of $D$. If $j=v_3(m)<t$, then
$D/3^j$ is a unit at three and
$$
  |D|/3^j=K(D)u^2\equiv
          \operatorname{sgn}(D)2^Gm/3^j\pmod{3^{t-j}} .
$$
For $L=\theta(t-j)$ suppose
$$
           L\ge 3.8\log Z,\qquad |D|/3^j\le 2^{1.28L},
                      \qquad Z\ge2.                         \tag{12}
$$
There are $O(Z^{.999})$ starts with $K(D)\le Z$ for this
tuple under (12). Use (3) at three with variable $K(D)$,
$U=u$, $V=1$, since $.64+1/3.8<.92$. Each pair fixes $x$
by the signed equation for $D$.

## 7. Dates through the transition

Use (10) and
$$
             x_t=3^t x/2^G+\sum_{s<t}2^{G_s-G}3^{t-1-s}.
$$
The number of positive $v\le M$ with $K(v)\le H$ is
$O(\sqrt{MH})$, by writing $v=3^e K(v)u^2$, $e=0,1$,
and summing $2\sqrt{M/k}$ over $k\le H$.

For $t\le t_0$ we have $G\le3t_0$ by (10) at $t_0$.
Thus $m\le X2^{O(t_0)}$ and $|D|\le2^{O(t_0)}$.
For fixed $t,G,m$ the corrections are spaced by $3^t$
or more. The square count therefore removes all failures
of $K(x),K(m)>X/\sqrt w$ over these dates and durations
at cost $O(X2^{O(t_0)}w^{-1/4})=o(X)$. Since
$|D|<\sqrt w$ for large $b$, (2) gives (1) here.

For $t_0\le t\le N$ put $U=2^{\beta t}$ and $V=X/U$.
The sum in the return formula is at most $2^{o(t)}$
by (10) and a geometric series of ratio $3/4$.
Using $V\ge2^{-o(t)}$ gives uniformly
$$
 m\le V2^{o(t)},\quad |D|\le2^{2t+o(t)},\quad
          |m/x-3^t/2^G|\le2^{o(t)}/X .
$$
For fixed $t,G$ each $m$ permits at most $U2^{o(t)}$
starts by spacing in $D$. Put $\xi=10^{-5}$. The square
count bounds the cost of $K(m)\le V2^{-\xi t}$ by
$X2^{-\xi t/2+o(t)}$. For $A\le g<2A$ distinct reduced
fractions $m/x$ have spacing at least $A^2/(4X^2)$ and
each permits $O(A)$ starts. Sum the resulting
$O(A+X2^{o(t)}/A)$ over successive doublings from
$2^{\xi t}$ through $V2^{o(t)}$. This costs
$O((V+X2^{-\xi t})2^{o(t)})$.

All costs sum to $o(X)$ by geometric decay even after
$O(t)$ choices of $G$ per date. Also $K(x)>X2^{-\xi t_0}$
off $o(X)$ starts by the square count. Since $3^j K(m)\le m$,
the surviving starts have $\theta j\le\xi t+o(t)$.
Thus (12) holds with $Z=U^{1.0004}$, using
$(\theta-\xi)/\beta>3.8\cdot1.0004$ and
$2<1.28(\theta-\xi)$. Over all tuples at this date the
cost of $K(D)\le Z$ is at most
$$
                O(tV2^{o(t)} U^{.999\cdot1.0004}).
$$
This again sums to $o(X)$. By (2) both kernels now exceed
$X U^{.0004}2^{-3\xi t}>X$.

## 8. All later dates

Use (11) at fixed $\varepsilon$. All $t>N$ follow the
visit for large $b$. Write $i=t-n$, $z_i=x_t$,
$H_i=G_t-G_n$. The sequences $z_i,H_i$ depend only on $z$.
For every $i$ under consideration we have
$$
       m\le(z+1)(3/2)^i,\qquad 2^G x_t\le2^{G_n+1}z(16/5)^i .
$$
With $j=v_3(m)$ and $L=\theta(t-j)$ this gives
$$
 \begin{aligned}
 L&\ge\theta n+i-O_\varepsilon(1),\\
 \log(|D|/3^j)&\le L+b+.094i+O_\varepsilon(\sqrt b)\le1.28 L .
 \end{aligned}
$$
Indeed $G_n-\theta n=b+O_\varepsilon(\sqrt b)$ and
$\theta n>3.818b$ for large $b$. Thus (12) with
$Z=X^{1.0004}$ applies for fixed $z,n,G_n,i$ and sign,
even with no upper bound on $i$.

Choose a fixed $C_1$ large enough that $t>C_1 b$ implies
$l\ge C_*b$ in both rows of Section 2, using $l\ge t-b-2$
in the second. For $N<t\le C_1 b$ there are
$O_{\varepsilon,C_1}(b^2)$ tuples. Each fixes $m$ of size
$X^{O_{\varepsilon,C_1}(1)}$ with $X^{o(1)}$ divisors.
Indeed for any $\delta>0$ we have $a+1\le p^{\delta a}$
for all sufficiently large primes and all $a\ge0$, with
bounded ratios at each smaller prime. Counting multiples
of divisors of $m$ above $X^{.0001}$ costs at most
$2X^{.9999+o(1)}$ starts per tuple. This and (12) remove
$o_\varepsilon(X)$ starts in total. Both kernels then exceed
$X^{1.0003}$ by (2).

For $t>C_1 b$ a failure of (1) gives $|c|\le Y=3Xb/w$
in the corresponding row. Since $X\le Y\le X^2$ eventually,
(9) gives $O(X/w)$ possible values of
$$
 \rho=D/(3^t x),\qquad
        1+\rho=\frac{2^{G_n+H_i}(z_i-1)}{3^{n+i}x}
$$
over all failures. Indeed $\rho=-R$ or $R/(1-R)$ in the
first or second row respectively. For fixed $\rho$ and site
$z_i>1$, the valuation at two fixes $G_t$ and hence $3^t x$.
At most one $x\in(X,2X]$ is possible. Thus all eventually
periodic $z$ together cost $O_\varepsilon(1)$ starts per
ratio, since each has only finitely many sites.

On an escaping path move each observation to the end of
its run of gaps two. Each step sends $(m,D)$ to $(3m/4,3D)$,
preserving $\rho$ and both kernels and decreasing $v_2(m)$
by two. At retained indices $f_i=v_2(z_i-1)$ is one for gap
one and two for gap at least three, by the residues three
modulo four and five modulo eight. Hence $H_i+f_i$ increases
strictly between retained indices. For fixed $\rho,z$ these
labels equal $v_2(1+\rho)-G_n$ and lie in an interval of
width $C\sqrt b$ by (11), for some $C=C(\varepsilon)$.

Take $Y_0=2^{A\sqrt b}$ with $A>400\theta C$. Apply the
large site deletion in the
[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof|proof of L13890, Counting starts at a fixed ratio]].
It uses only the displayed equation for $1+\rho$, the label
bound and escape. For two distinct starts at retained sites
above $Y_0$ for one $\rho,z$, equation (7) there gives
$y-1\mid kx$ for one of those starts and its site $y$, with
$1\le k\le8\cdot3^{C\sqrt b+1}$. The same proof gives
$\sum_{z_i>Y_0}1/(z_i-1)\ll Y_0^{-1/200}$. Counting at most
$2Xk/(y-1)$ multiples per $y,k$ and deleting once over all
escaping $z$, independently of $\rho$, costs
$$
             O_\varepsilon(X3^{2C\sqrt b}Y_0^{-1/200})
                         =o_\varepsilon(X).
$$
At most one start with a retained site above $Y_0$ remains
per $\rho,z$.

At the remaining retained escaping sites $0<m\le Y_0$.
A failure forces $K(D)\le XbY_0<X^{1.0004}$ by (2).
An escaping path has distinct sites, so (11) gives only
$O_\varepsilon(bY_0)$ tuples $z,n,G_n,i$ and signs here.
By (12) they cost $O_\varepsilon(bY_0 X^{.999\cdot1.0004})
=o_\varepsilon(X)$ in total.

Summing the remaining starts over the ratios, the full
exception is at most
$\varepsilon X+o_\varepsilon(X)+O_\varepsilon(X/w)$.
Let $b$ grow and then decrease $\varepsilon$. This proves (1).

## 9. Sharpness and convergence

At date zero $D_0=-1$. For any $c>0$ choose an odd
$d>0$ with $2/d^2<c$. A positive fraction of the sample
satisfy $d^2\mid x$, giving $A_0=K(x)\le x/d^2<cX$.
Another positive fraction satisfy $d^2\mid x-1$, giving
$B_0=K(x-1)\le(x-1)/d^2<cX$.

If every start reaches one take $w=b$. At arrival both
values are at most $1\le X/b$. Conversely any stated
small-value hypothesis and (1) leave $o(X)$ odd starts
missing one in $(X,2X]$ along the subsequence.

Let $E$ be the set of all positive integers missing one.
It is invariant under the shortcut map, which halves an even
input and sends an odd $v$ to $(3v+1)/2$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
it has natural density $\pi(E)$, positive if $E$ is nonempty.
Indeed remove powers of two from a miss and take one odd return
to get a miss prime to three. Its subsequent shortcut states
stay prime to three. Let $z$ be the state at the first
minimum of the state times $2^{h/128}$ after $h\ge0$ shortcuts
from this miss. Then $z\in E$, it is odd since a halving
decreases the tilted value, and starting at $z$ gives the
first minimum at zero. Thus $\pi(z)>0$ by that result.
Subtracting even starts, which correspond
to $E$ in $(X/2,X]$, gives $\pi(E)X/2+o(X)$ odd misses
in $(X,2X]$. The subsequence forces $\pi(E)=0$, so $E$ is empty.
