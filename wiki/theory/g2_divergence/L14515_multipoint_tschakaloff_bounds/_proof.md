---
name: theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_proof
desc: |
  Apply polynomial differences at several points to a bilateral
  sequence. Bound its common factors, then use two quadratic
  inequalities to bound the translated Hankel determinant.
  The product formula gives the linear form estimate.
tags: []
sources: []
created: 2026-12-24T02:14:26Z
updated: 2026-12-24T02:14:26Z
---

# theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_proof

[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|..]]

We prove [[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|L14515]]
with the notation of the statement. We derive the determinant
estimates directly. We use the product formula for number fields.
All constants in the estimates can depend on the fixed data of
the statement and are uniform in the coefficient vector.

## 1. A sequence indexed by all integers

Take variables $X=(X_0,X_{a,r})$ for the coefficients of the form.
Write $(k)_r=k(k-1)\cdots(k-r+1)$, with $(k)_0=1$, and define
$$
 u_k=\sum_{a=1}^m\sum_{0\le r<s_a}(k)_r\alpha_a^{k-r}X_{a,r},
 \qquad v_{-1}=X_0,\qquad v_k=z^k v_{k-1}+u_k .
$$
Use this recurrence in both directions. At $k<0$ the backward
step multiplies $v_k-u_k$ by $z^{-k}$. Thus every $v_k$ is
polynomial in $z$, homogeneous linear in $X$, of $z$-degree at
most $P(k)=k(k+1)/2$, and $[X_0]v_k=z^{P(k)}$.

Write $B$ for backward shift in $k$ and put
$$
 Q_r(B)=\prod_{a=1}^m(1-\alpha_a z^r B)^{s_a},
 \qquad w_{l,k}=\left(\prod_{r=0}^{l-1}Q_r(B)\right)v_k.
$$
Here and below the shift acts only on the sequence. Since
$Q_0(B)u=0$ by finite differences and moving $B$ through $z^k$
replaces $B$ by $B/z$, we have $Q_r(B)z^k=z^kQ_{r-1}(B)$.
Thus, including $l=0$,
$$
 w_{l+1,k}=Q_l(B)w_{l,k}
     =z^k Q_{-1}(B)w_{l,k-1}.                                      \tag{1}
$$
Note that $c\le1/s^2$ and $\tau+(s+1)c=\rho+c\le1$,
so $c\le\min(1/2,h)$. For each positive integer $N$ choose
$$
 M=\lfloor\tau N\rfloor,\quad L=\lfloor cN\rfloor,\qquad
 V_n(z,X)=\det(w_{L,i+j-M})_{0\le i,j<n},\quad N\le n\le N+s.
$$
The same $M,L$ work throughout this interval. Thus
$M=\tau n+O(1)$ and $L=cn+O(1)$.

## 2. One nonzero evaluation

Fix $z=q$ and $X=\eta\ne0$ in $K$. The formal series
$G(T)=\sum_{k\ge0}v_k T^k$ satisfies
$$
 G(T)-qT G(qT)
 =\eta_0+\sum_{a,r}\frac{r!\eta_{a,r}T^r}{(1-\alpha_a T)^{r+1}} .
$$
If any point coefficient is nonzero, the highest order at that
point gives a pole. A rational $G$ would then have a finite pole.
In any orbit of its poles under multiplication by $q$, let $b_-,b_+$
have smallest and largest $w$-absolute value, extending the absolute
value to an algebraic closure. Both $b_-/q$ and $b_+$ survive on
the left, giving distinct poles in one orbit on the right. This
contradicts the point hypothesis. If only $\eta_0$ is nonzero,
$v_k=q^{P(k)}\eta_0$ grows faster than exponentially, impossible
for a constant-coefficient recurrence. Hence $G$ is never rational.
Define $a_i=w_{L,i-M}$ for all integers $i$. The generating
series for $i\ge0$ is also nonrational.
Shifting the start changes the series by a power of $T$ and a
polynomial, and filtering multiplies it by a nonzero polynomial
up to finitely many coefficients.

All shift polynomials below act on this bilateral sequence,
including at indices below the degree of the polynomial.
In this section only, $d$ denotes a matrix size. Call order
$d$ regular when $\det(a_{i+j})_{0\le i,j<d}\ne0$, including
order zero. At any regular order solve for a polynomial $P_*(T)$
of degree at most $d$ with $P_*(0)=1$ such that
$y=P_*(B)a$ vanishes on $d\le i<2d$. The linear system is the
regular matrix with columns reversed. Let $b\ge2d$ be the first
later nonzero index of $y$, finite by nonrationality. At order
$b-d+1$, apply $P_*(B)$ to columns from the last down to $d$.
Their entries are $y_{i+j}$. Above row $d$ these vanish, and
the lower right square has nonzero antidiagonal $y_b$ with zeros
before it. This order is regular.

Suppose $b\ge2d+s+1$. Applying $P_*(B)$ to (1) gives
$$
 Q_L(B)y_i=q^{i-M}z'_{i-1},
 \qquad z'=P_*(B/q)Q_{-1}(B)a
$$
with the $Q_r$ now specialized at $q$. Consequently $z'_j=0$
for $d+s-1\le j\le b-2$, while $z'_{b-1}\ne0$.
But $P_*(B)z'=P_*(B/q)Q_{-1}(B)y$ at $b-1$ has left side
$z'_{b-1}$ and right side zero since $b-1-d-s\ge d$.
Thus $b-d+1\le d+s+1$. Starting at zero and repeating proves
that at least one $V_n(q,\eta)$ in the specified interval is
nonzero.

## 3. Degree and the factor at zero

A term with $j$ shifts in $w_{L,k}$ has degree at most $P(k-j)$
plus the sum of the largest $j$ members of $s$ copies of
$0,\ldots,L-1$. In passing from $j$ to $j+1$ this bound gains
$j-k+L-1-\lfloor j/s\rfloor$, nondecreasing in $j$. The endpoints
therefore give the bound
$$
 d_L(k)=\max\{P(k),P(k-sL)+sL(L-1)/2\}.
$$
It is convex in $k$, so pairing larger rows with larger columns
maximizes the sum. Indeed the increment over a fixed distance is
nondecreasing in the starting index. Put
$D_n=\sum_{i<n}d_L(2i-M)$, an upper bound for $\deg_z V_n$.
With $w_*=(2\tau+(s+1)c)/4$, the scaled diagonal integrand is
$$
 \frac{(2x-\tau)^2}{2}+2sc(w_*-x)_+ .
$$
Here $0\le w_*\le1$ and $t_+=\max(t,0)$. Integration gives
$D_n=Dn^3+O(n^2)$.

For the lower end, (1) gives
$$
 \operatorname{ord}_0 w_{l,k}\ge
 lk-\frac{s+1}{2}l^2-\frac{s-1}{2}l .
$$
Indeed, starting at $l=0$, each term at the next step is a
constant times $z^{k-a}w_{l,k-1-a}$ for $0\le a\le s$.
The least inductive bound occurs at $a=s$. In descending row
order extend the product of filters in row $i$ from $L$ to
$$
 l_i=\min\left(L+\lfloor i/s\rfloor,\
        \max\left(L,\left\lfloor\frac{n-1-M}{s+1}\right\rfloor\right)\right).
$$
This costs at most $i$ shifts and preserves the determinant.
The nondecreasing $l_i$ give the least sum of bounds on pairing
row $i$ with column $n-1-i$. Take $e_0$ to be this sum or
zero, whichever is larger. With $h=(1-\tau)/(s+1)$,
$l_i/n=\min(c+i/(sn),h)+O(1/n)$. Thus
$$
 \frac{e_0}{n^3}=
 \int_0^1\frac{s+1}{2}\bigl(h^2-(h-c-x/s)_+^2\bigr)\,dx
 +O(1/n)=\beta+O(1/n),
$$
since $0\le s(h-c)\le1$.

## 4. Factors at the roots of unity

Fix a primitive $\ell$th root $\zeta$. Write
$$
 U=1-\zeta^{-\binom{\ell}{2}}B^\ell,\qquad
 F_a=1-\alpha_a^\ell B^\ell .
$$
For each $b\ge0$ we claim
$$
 U^{2b+1}\prod_a F_a^{s_a+b}\,v^{(b)}(\zeta)=0,                    \tag{2}
$$
where derivatives are in $z$. For every integer $k$ iteration gives
$$
 v_k-z^{\ell k-\binom{\ell}{2}}v_{k-\ell}
  =\sum_{j=0}^{\ell-1}z^{jk-\binom j2}u_{k-j}.
$$
Differentiate $b$ times at $\zeta$ and isolate $Uv^{(b)}$.
For each $a$ the differentiated right side on each residue class
modulo $\ell$ is $\alpha_a^k$ times a polynomial of degree at most
$s_a-1+b$. The stated powers of $F_a$ kill these terms. This
proves the base case. Each remaining term is a polynomial of
degree at most $b-e$ times $B^\ell v^{(e)}$ for $0\le e<b$.
For a factor $F=1-\gamma B^\ell$ use
$$
 F(Pg)=P Fg+\gamma(P-B^\ell P)B^\ell g.
$$
At most $b-e$ factors can take a difference of the polynomial
in a surviving term. From $U^{2b}\prod_a F_a^{s_a+b}$ at least
$2b-(b-e)\ge2e+1$ copies of $U$ and at least $s_a+e$ of
**each** $F_a$ act on the shifted sequence. Induction proves
(2), even if some of the factors coincide.

We now describe two ways to allocate row orders $t$ and one
way to allocate column orders $v$. At each index choose the
largest order whose shift cost fits that index. Order zero is
the identity and costs zero. All operations use coefficients
constant in $z$ and diagonal entries one. A row shift and a
column shift each act on the sequence as $B$, so their effects
on the original entry multiply.

For $v>0$ use $U^{2v}\prod_a F_a^{s_a+v-1}$ in the column.
Its cost is $\ell(s+2+(m+2)(v-1))$.

* In the first row choice use $U^{2t-1}\prod_a F_a^{s_a+t-1}$
  for $t>0$, at cost $\ell(s+1+(m+2)(t-1))$.
* In the second use $U^{2t-1}$ for $t>0$ and complete the
  original filter with $Q_r(B)$ frozen at $\zeta$ for
  $L\le r<t\ell$. Its cost is $(2t-1)\ell+s(t\ell-L)_+$.

The second choice works over $K(\zeta)$, which preserves
vanishing orders. In either choice every entry vanishes through derivative order
$t+v-1$ at $\zeta$ when $t+v>0$. To see this, let $b$ derivatives
hit the sequence and $e$ hit the original filter, $b+e<t+v$.
There are at least $2b+1$ copies of $U$. For the first choice,
the row and column together supply at least $s_a+t+v-1$ copies
of $F_a$. In the second choice each of the first $t$ complete
blocks of $\ell$ consecutive $Q_r$ evaluates to $\prod_a F_a^{s_a}$
when left untouched. At least $(t-e)_+$ blocks survive. With
$v>0$ this gives at least $s_a+v-1+s_a(t-e)_+\ge s_a+b$ copies.
For $v=0$, $t-e\ge b+1$ so $s_a(t-e)\ge s_a+b$ as well.
Now apply (2).

Take the same row choice for the whole matrix. Each determinant
term then has order at least the sum of the row and column
orders. Denote this sum by $e_\ell$. The bound holds at every
primitive root and so gives divisibility by $\Phi_\ell^{e_\ell}$
over $K$, without an irreducibility assumption over $K$.

To count degrees put $J=\sum_{j\ge1}j^{-2}$. For $b>0$ and
$X\ge0$ write
$$
 S_b(X)=\sum_{\ell\ge1}\varphi(\ell)(X-b\ell)_+.
$$
For fixed $b$, $S_b(X)=X^3/(6Jb^2)+o(X^3)$ as $X\to\infty$.
Indeed $\sum_{\ell\le Y}\varphi(\ell)=Y^2/(2J)+O(Y\log(2Y))$
for $Y\ge1$ by summing
$\varphi(\ell)=\ell\sum_{d\mid\ell}\mu(d)/d$ and using
$\sum_d\mu(d)/d^2=1/J$ by absolute convergence. Integrate the
summatory function to $X/b$ and multiply by $b$. Also
$S_b(X)\ll X^3/b^2$ uniformly by $\varphi(\ell)\le\ell$.

For the first choice, summing the numbers of indices reaching
each positive level gives $\sum_{j\ge0}S_{s+1+(m+2)j}(n)$ for
the rows. The columns give the same sum with $s+2$ in place
of $s+1$. For the second choice, row level $t\ge1$ contributes
$$
 S_{(s+2)t-1}(n+sL)-s S_t(L).
$$
Indeed when $t\ell<L$ both the first summand's linear count and
the corrected count $n-(2t-1)\ell$ are positive since $c\le 1/s^2$ gives $2L\le n$.
Else the first count with its positive part is already exact.
The uniform bound by a constant times $n^3/t^2$ permits passage
to the limit in these sums. Choose the row method giving the
larger limiting degree. We get
$$
 \sum_{\ell\ge1}\varphi(\ell)e_\ell=(C+o(1))n^3 .
$$
In particular
$\Delta_n=z^{e_0}\prod_\ell\Phi_\ell^{e_\ell}$ is a monic
integer polynomial dividing $V_n$ and
$D_n-\deg\Delta_n=(R+o(1))n^3$. Here $Z(a,b)\le1/54$ for
$a,b\ge3$ by termwise comparison. Since $s\ge2$, $m\ge1$
and $sc\le1/2$, we have $C\le1/54+(3/2)^3/54$. Together
with $D\ge7/24$ and $\beta\le1/6$ this gives $R>0$.

## 5. Costs of the translated entries

Write $\eta'$ for the point coefficients, $\omega$ for minus
their linear combination of the series values and derivatives,
and $Y=\|\eta\|_w$. Expand $V_n(q,\omega+\delta,\eta')$ in
$\delta$. For its coefficient of order $k$ choose $k$ rows of
$X_0$ coefficients and take the other $n-k$ rows at the center.
Call these derivative and tail rows respectively. Write
$u=1-k/n$. Before either filter, the tail sequence is
$$
 v_p(q,\omega,\eta')=-\sum_{r\ge1}q^{-pr-P(r)}u_{p+r}(\eta').
                                                                    \tag{3}
$$
This converges for every integer $p$, has value $\omega$ at
$-1$, and satisfies the recurrence. The derivative sequence is
$q^{P(p)}$.

At column $j$, in descending order, apply
$\prod_{r=1}^{l}Q_{-r}(B)$ with $l=\lfloor j/s\rfloor$,
specialized at $q$. This is a determinant-preserving operation.
For $p=i+j-M$, write $x=i/n$, $y=j/n$, $\rho=\tau+sc$.
We bound a tail entry by $Y Q^{-n^2 f+O(n)}$ and a derivative
entry by $Q^{-n^2 g+O(n)}$, where $Q=|q|_w$.

**Tail.** For fixed $r$ and $a$, the summand of (3) as a
function of $p$ is $(\alpha_a q^{-r})^p$ times a polynomial
of degree below $s_a$. Hence the column operator kills all
$r\le l$. For $r>l$ expand both filters. Shifting the index
down by one adds a factor $q^r$ to the varying power of $q$.
Thus a column factor at level $d$ can cost at most $r-d$
powers of $Q$, and a factor at level $d$ in the original
filter at most $r+d$. The remaining factors, including
$\alpha_a^{p+r}$ with the relevant shifts, the falling
factorials and the number of terms, cost $Q^{O(n+r)}$
after taking out $Y$. We obtain the lower exponent
$$
 (p-sl-sL)r+P(r)+sP(l)-sL(L-1)/2-O(n+r).
$$
For $t=r/n$ the scaled quadratic main term is
$$
 (x-\rho)t+t^2/2+y^2/(2s)-sc^2/2 .
$$
The minimum on $t\ge y/s$ occurs at $t_*=\max(y/s,\rho-x)$.
Every surviving $r$ satisfies this constraint. The excess above
the minimum before scaling is at least $(r-nt_*)^2/2$.
Since $t_*$ is bounded, summing with the linear error costs
only $Q^{O(n)}$ by completing the square. The resulting cost is
$$
 f=\frac{y(x+y-\rho)}s-\frac{s-1}{2s^2}y^2-\frac{sc^2}{2}
      -\frac{(\rho-x-y/s)_+^2}{2}.                                  \tag{4}
$$

**Derivative.** Using $b$ column factors costs at least $b^2/(2s)$
in negative powers, by taking the smallest $b$ levels with
multiplicity $s$. The remaining degree is at most $d_L(p-b)$
by Section 3. The difference $b^2/(2s)-d_L(p-b)$ is the
minimum of two quadratics, concave since $s\ge2$, so the endpoints $0,sl$
suffice. The number and fixed coefficients of the terms cost
$Q^{O(n)}$. Up to this error we may use
$$
\begin{aligned}
 g&=\min_{\substack{a\in\{\tau,\rho\}\\ b\in\{0,y\}}}g_a(b),\\
 g_a(b)&=-\tfrac12(x+y-a-b)^2+\frac{b^2}{2s}
            -\mathbf1_{a=\rho}\frac{sc^2}{2}.
\end{aligned}                                                       \tag{5}
$$
The last subtraction is zero if $\tau=\rho$.

Define $g_* = g_\tau(0)$. If $x+y/s\ge\rho$, then $g=g_*$.
If $x+y/s<\rho$, then $g\ge\min(g_*,f)$. To check this, use
$$
\begin{aligned}
 g_a(y)-g_a(0)&=y\left(x-a+\frac{s+1}{2s}y\right),\\
 g_\rho(b)-g_\tau(b)&=sc\left(x+y-b-\rho+\frac{s-1}{2}c\right).
\end{aligned}
$$
In the first region $g_a(y)\ge g_a(0)$ and $g_\rho(0)\ge g_*$.
In the second, $f=g_\rho(y)$. If $x+y\ge\rho$ then
$g_\rho(0)\ge g_*$, otherwise $g_\rho(0)\ge f$. If $x\ge\tau$
then $g_\tau(y)\ge g_*$, otherwise $g_\tau(y)\ge f$.

## 6. Summing over permutations

When $u\ge s\rho$ set
$$
\begin{aligned}
 U_0(x)&=-x^2/(2s)+ux/s,\\
 V_0(y)&=y^2/(2s^2)+(u-\rho)y/s-u^2/(2s)-sc^2/2,\\
 U_1(x)&=-x^2+\tau x+C_U,\qquad C_U=U_0(u)+u^2-\tau u,\\
 V_1(y)&=-y^2+\tau y+C_V,\qquad C_V=V_0(u)+u^2-\tau u .
\end{aligned}
$$
Write $U=\min(U_0,U_1)$ and $V=\min(V_0,V_1)$. Each minimum
uses branch zero up to $u$ and branch one thereafter. The
differences factor as
$$
\begin{aligned}
 U_0-U_1&=(x-u)((1-1/(2s))(x+u)+u/s-\tau),\\
 V_0-V_1&=(y-u)((1+1/(2s^2))(y+u)+(u-\rho)/s-\tau)
\end{aligned}
$$
with nonnegative second factors. Put
$\Lambda=-\tau^2/2-C_U-C_V\le0$. Indeed $C_U\ge0$ and
$C_V\ge u^2(1-3/(2s)-1/(2s^3))\ge0$, using
$u\ge s\rho\ge s^2c$ and $s\ge2$.

For either type of row the needed inequalities follow from
$$
\begin{aligned}
 f-U_0-V_0
   &=(x+y-u)^2/(2s)-(\rho-x-y/s)_+^2/2\ge0,\\
 g_*-U_1-V_1-\Lambda&=(x-y)^2/2\ge0 .
\end{aligned}                                                       \tag{6}
$$
For the first, when the positive part is nonzero we have
$u-x-y\ge s(\rho-x-y/s)$. Thus $f\ge U+V$, and by (5)
and its comparison with (4), $g\ge U+V+\Lambda$.

Summing over any permutation uses each $U$ and $V$ once and
adds $k\Lambda$. After dividing by $n$, the sum of the lower
bounds is
$$
 \int_0^1(U+V)+(1-u)\Lambda+O(1/n)=F(u)-D+O(1/n).
$$
To evaluate the integral, pair $x$ with $u-x$ on $[0,u]$ and with
$x$ on $[u,1]$. Both squares in (6) vanish on their respective
pieces, and $x+(u-x)/s\ge\rho$ on the first. The integrals are
$$
 \frac{2s+1}{6s^2}u^3-\frac{\rho u^2}{2s}-\frac{sc^2 u}2,
 \qquad -\frac{(2-\tau)^3-(2u-\tau)^3}{12}.
$$
The Riemann sum error is uniform because all branch slopes
are bounded. For $u<s\rho$ instead use the original matrix,
without column operations. In each permutation its degrees
sum to at most $D_n$. The entries cost at most $Q^{O(n)}$ in
addition to the degree powers and the factors $Y$ on tail rows. Indeed
$|\omega|_w\ll Y$, and each unfiltered linear coefficient has
$O(n+1)$ terms with point powers of size $O(n)$ in the exponent.
The original filter contributes at most $2^{sL}$ summands per
entry. Hence in both cases
$$
 |[\delta^k]V_n(q,\omega+\delta,\eta')|_w
 \le Y^{n-k}Q^{(D-F(u))n^3+O(n^2)}.                                \tag{7}
$$
The choice of rows and the permutation count cost at most
$2^n n!$, absorbed in this error. No continuity at $s\rho$
from below is required.

There is also a bound valid through the endpoint $s\rho=1$.
Use $U_0,V_0$ at parameter **one** for every $k$. Then
$f\ge U_0+V_0$ and $U_0+V_0\le1/s+1/(2s^2)\le1$. Each
endpoint in (5) is at least $-3$ since $-\rho\le x+y-a-b\le2$.
A derivative row therefore loses at most four in the scaled
cost. The integral now gives $A$ before the loss. We can use
$W-4(1-u)$ in place of $F(u)$ in (7), even when $s\rho=1$.

## 7. Heights and the choice of order

Put $P_n(X)=(V_n/\Delta_n)(q,X)$ and let $L_v(P_n)$ be the
sum of the absolute values of the coefficients at infinite
places and their maximum otherwise. We need
$$
\begin{aligned}
 \prod_{v\ne w} L_v(P_n)^{\kappa_v/\kappa_w}
 &\le Q^{((\lambda-1)R+o(1))n^3},\\
 |\Delta_n(q)|_w&=Q^{(\beta+C+o(1))n^3}.
\end{aligned}                                                       \tag{8}
$$
At finite $v$ the polynomial coefficients of $V_n$ in $z,X$
are bounded by $B_v^{O(n^2)}$ with
$B_v=\max(1,\max_a|\alpha_a|_v,\max_a|\alpha_a^{-1}|_v)$.
Indeed every point exponent in an entry is $O(n)$ and the
other scalar coefficients are integers. Monic division by
$\Delta_n$ preserves the bound. Evaluation costs at most
$\max(1,|q|_v)^{D_n-\deg\Delta_n}$ in addition. Only finitely
many $B_v$ differ from one. At finite $w$ the divisor has
absolute value exactly $Q^{\deg\Delta_n}$.

At an infinite $v$ the full coefficient sum of $V_n$ is
$\exp(O(n^2))$ by the same entry count as in Section 6.
On $|z|=r\ge1+1/n$ the identity
$$
 \Phi_\ell(z)/z^{\varphi(\ell)}
   =\prod_{j\mid\ell}(1-z^{-j})^{\mu(\ell/j)}
$$
bounds the absolute log modulus of this ratio by
$O(d(\ell)\log(2n))$, where $d(\ell)$ counts divisors.
Here $e_\ell=0$ for $\ell>n$, $e_\ell\ll n^2/\ell$ otherwise,
and $\sum_{\ell\le n}d(\ell)/\ell=O(\log^2(2n))$ by summing
over divisor pairs. Thus the log modulus of $\Delta_n$ differs
from $\deg\Delta_n\log r$ by $o(n^3)$, also giving the second
bound in (8) at infinite $w$ for $r=Q$, since $Q\ge1+1/n$
for large $n$.
On $r=\max(1+1/n,|q|_v)$ divide each coefficient in $X$
by the divisor and apply the maximum modulus principle to
the polynomial quotient. There are only $O((n+1)^s)$
coefficients, so the resulting bound is
$\max(1,|q|_v)^{D_n-\deg\Delta_n}\exp(o(n^3))$ including
the enlargement of the radius. For the first bound in (8)
use $\prod_{v\ne w}\max(1,|q|_v)^{\kappa_v/\kappa_w}
=H(q)^d/Q$.

Choose $n$ as in Section 2, so $P_n(\eta)\ne0$. Homogeneity
and the product formula give
$$
 \frac{|P_n(\eta)|_w}{Y^n}
 \ge H(\eta)^{-dn} Q^{-((\lambda-1)R+o(1))n^3}.                    \tag{9}
$$
Write $\delta=\eta_0-\omega$. From (7), (8), for every
admissible $(E,S)$ each Taylor term divided by $Y^n$ has
absolute value bounded by
$$
 Q^{(R-E+o(1))n^3+Skn^2}(|\delta|_w/Y)^k.
$$
When $\delta=0$, comparison at $k=0$ with (9) as $N$ tends to
infinity at fixed $\eta$ would force $E\le\lambda R$. This
proves independence, taking $(E,S)=(W,4)$.

For the measure put $H=H(\eta)$, choose $\epsilon_0>0$ with
$B_0=E-\lambda R-3\epsilon_0>0$, and take
$N=\lceil\sqrt{d\log_Q H/B_0}\rceil$. If
$|\delta|_w/Y\le Q^{-Sn^2}$, the ratio of the summed upper
bound to (9) is at most
$$
 (n+1)Q^{-(E-\lambda R-2\epsilon_0)n^3+dn\log_Q H}
 \le(n+1)Q^{-\epsilon_0 n^3}<1
$$
for sufficiently large $H$. This is impossible.
Since $n^2=d\log_Q H/B_0+O(\sqrt{\log H})$, taking
$\epsilon_0$ sufficiently small proves the claimed exponent.

## 8. Rational bounds

To check the four threshold rows take $m=s$ for the largest
$R$, since decreasing $m$ can only increase $C$. Enclose
$\sum_{i\ge0}(ai+b)^{-2}$ by summing $0\le i<80$ and bounding
the remaining tail, with $p=80a+b$, by
$$
 \frac1{ap}+\frac1{2p^2}
 \ \le\ \text{tail}\ \le\ \frac1{a(p-a/2)} .
$$
These follow by the trapezoid and midpoint inequalities for
the convex summand. Use $(a,b)=(1,1)$ also for $J$. With
the lower endpoint for each numerator of $Z$ and the upper
for $J$, let $R_+$ be the resulting upper bound on $R$.
Substitution gives $10^5 W>jR_+$ in each row below.
$$
\begin{array}{c|c|c|c}
 s&1000\tau&1000c&j\\ \hline
 2&193&0&173180\\
 2&162&14&173233\\
 3&135&0&143504\\
 3&116&6&143514
\end{array}
$$
For the first row, on $[2\tau,1]$ we have
$F(u)=7u^3/8-5\tau u^2/4+\tau^2u/2$, convex there.
The tangent at $39/40$ is $E-S(1-u)$ with
$$
 E=\frac{20341}{31250},\qquad S=\frac{16348621}{8000000}.
$$
It is negative at $2\tau$ and hence below $F$ also to the
left. The same rational bounds give
$E-(485/306)R_+>0.05385>S/38$.
Since $3^{306}<2^{485}$, for $K=\mathbb Q$, $w=2$ and
$\lambda\le\log_2 3$ there is room for a fixed exponent
strictly below $38$ in the measure.

## 9. Shortcut applications

The inverse branches on $\mathbb Z_2$ are $y\mapsto 2y$
and $y\mapsto(2y-1)/3$. Their images are the even and odd
classes. Applying the inverse branches of a prescribed prefix
in reverse order sends $\mathbb Z_2$ onto one class modulo
$2^k$ for length $k$, since its linear coefficient is
$2^k/3^j$ with $j$ ones. This proves existence and uniqueness
for the nested infinite prescription, and equivalence of
prefix agreement and congruence. Each finite prefix acts by
a fixed invertible rational affine map.

Write $t=2/3$. A run $1^d0^g$ with initial state $x$ and
final state $y$ gives
$$
 x+1=t^d\big(2^g(y+1)-(2^g-1)\big).
$$
Iterate this identity. The terminal remainder tends to zero
since the multiplier per run has valuation $d+g$.
For $d_j=a+Dj$, $g_j=G+Hj$ put
$q=3^D/2^{D+H}$ and $A=2^G t^a$. Here and for the next word
$x$ denotes the state after removing the fixed prefix. We have
$$
 x+1=-A T_q(A)+t^a T_q(A2^{-H}).
$$
Indeed the multiplier from the preceding $j$ runs is
$A^j q^{-\binom j2}$ and the next additive term is
$-A q^{-j}+t^a2^{-Hj}q^{-j}$. The ratio $2^H$ is outside
$q^{\mathbb Z}$ by its ternary valuation, and
$\lambda=\max(1,D\log_2(3)/(D+H))$.

For the alternating runs and gaps put
$q=t^{-2D}$ and $A=2^{G+H}t^{a+b-D}$. The first $j$ pairs
contribute the multiplier
$(2^{G+H}t^{a+b})^j q^{-\binom j2}$, and the two additive terms
in pair $j$ are $-(2^G-1)t^{a+Dj}$ and
$-2^G(2^H-1)t^{a+b+2Dj}$. Thus
$$
 x+1=-(2^G-1)t^a T_q(A)-2^G(2^H-1)t^{a+b}T_q(At^D).
$$
Here $\lambda=\log_2 3$ and $t^D$ is outside $q^{\mathbb Z}$
since its square is $q^{-1}$. With $a,b,D$ and $G+H$ fixed,
the coefficient rows after removing nonzero common column
factors are $(2^G-1,2^{G+H}-2^G)$. They have equal nonzero
sum and are distinct for distinct $G$, hence are independent.

Consequently each list $(1,\xi)$ or $(1,\xi_1,\xi_2)$ in
the parity application is the image of its two-point list
under a rational matrix of full row rank, also with the
prescribed prefixes. Its transpose injects coefficient
vectors. Applying the transpose and a fixed rational left
inverse, both integral outside finitely many places, compares
local maximum norms and projective heights in both directions
by constant factors. Hence independence persists, and the
slack in Section 8 absorbs
these factors at sufficiently large projective height.

For a primitive integer vector the binary norm is one and
projective height is the maximum ordinary magnitude. We can
therefore choose a fixed $1<e<38$ and a constant $c_0>0$
giving a lower bound $c_0 B^{-e}$ for all primitive vectors
of size $B$, using independence for the finitely many small
vectors. Multiplication by a positive integer $g$ loses at
most a factor $g$ at the binary place, so the lower bound
$c_0(gB)^{-e}$ still holds. This proves the strict valuation
bound for all sufficiently large integer vectors. Matching
$k$ parities with an odd-denominator rational $a'/r$ gives
$v_2(r\xi-a')\ge k$. The size must tend to infinity, since
$\xi$ is irrational and only finitely many pairs have bounded
size. The claimed prefix bound follows.
