---
name: theory/g2_divergence/L14520_degree_one_q_series/_proof
desc: |
  Use a rational approximation identity for consecutive
  orders, divide out powers of z and cyclotomic factors,
  then sort the mixed rows of a translated determinant.
  A tangent to the resulting cubic gives the exponent.
tags: []
sources: []
created: 2026-12-24T02:27:04Z
updated: 2026-12-24T02:27:04Z
---

# theory/g2_divergence/L14520_degree_one_q_series/_proof

[[theory/g2_divergence/L14520_degree_one_q_series/_index|..]]

Use the [card's notation](_index.md). We give the
degree-one determinant argument directly. The construction
and constants follow the paper of
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev on independence of values of series]],
especially the factors in Section 3 and the applications in
Section 6. We need bounds on every coefficient of a translated
determinant. All implicit constants may depend on the fixed
data. Put $R=2/3-\beta-C$ and $A=2/3+\alpha$.

## 1. The determinant and its nonzero orders

Let $B$ shift the sequence index back by one. Write
$$
 D(T)=\prod_j(1-a_jT)^{s_j},\qquad
 u_i=\sum_{j,r}X_{j,r}(i)_r a_j^{i-r},
$$
where $(i)_r=i(i-1)\cdots(i-r+1)$ and $(i)_0=1$.
Use the indicated ranges on the card. Thus $D(B)u=0$,
since $1-a_j B$ takes a polynomial times $a_j^i$ to
$a_j^i$ times a polynomial of lower degree. Put
$$
 v_0=X_0+u_0,\qquad
 v_i=P(z^i)v_{i-1}+u_i\quad(i\ge1),\qquad
 V_n(z,X)=\det(v_{i+j})_{0\le i,j<n}.
$$
In particular $V_n$ is homogeneous of degree $n$ in $X$.
The series $f$ is entire over the completed local algebraic
closure since $|P(q^i)|_w$ is comparable to $Q^i$ for $i\ge1$.

At $z=q$, specialize $X$ to any nonzero vector and let
$G(T)=\sum_{i\ge0}v_i T^i$. Then
$$
 (1-p_0T)G(T)-p_1qT G(qT)
 =X_0+\sum_{j,r}\frac{X_{j,r} r! T^r}{(1-a_j T)^{r+1}}
 =\frac{U(T)}{D(T)},\qquad \deg U\le s.
 \tag{1}
$$
The series $G$ is not rational. If only $X_0$ is nonzero,
its coefficients grow faster than exponentially at $w$,
impossible for a constant coefficient recurrence. Otherwise
the right side has a pole at the reciprocal of a point
with a nonzero coefficient, by its highest derivative order.
A polynomial $G$ would make the left side a polynomial.
Thus a rational $G$ must have a pole in some orbit under
multiplication by $q$. The pole of smallest modulus in that
orbit, divided by $q$, forces a pole on the right. The
largest pole there forces a second pole on the right unless
it equals $1/p_0$ with $p_0\ne0$. Two distinct poles in one
orbit contradict the ratio condition. Cancellation at $1/p_0$
would put the point giving the first pole in
$p_0 q^{\mathbb Z_{>0}}$.

Fix $N\ge1$ and take $b<N$ maximal with $V_b(q,X)\ne0$,
where $V_0=1$. Solve for $F(0)=1$, $\deg F\le b$ and
$\deg E<b$ such that $FG-E$ vanishes through degree
$2b-1$. The $b$ equations in degrees $b$ through $2b-1$
have the Hankel matrix of order $b$ with columns reversed.
For $b=0$ use $F=1,E=0$. Let $h\ge2b$ be the first degree
with nonzero coefficient. Then $V_{h-b+1}(q,X)\ne0$.
Indeed replace each column $j\ge b$ by the combination
$F(B)$ of the original columns ending at $j$. The top
right block vanishes and the bottom right block has zeros
before its constant nonzero antidiagonal. The top left
block has determinant $V_b$.

Substitute $E/F$ in (1) and clear $D(T)F(T)F(qT)$.
The residual polynomial has degree at most $2b+s$ and
order at least $h$. It cannot vanish identically, since
(1) determines its series solution uniquely. Hence
$h\le2b+s$. By maximality of $b$ we obtain an order
$$
 N\le h-b+1\le N+s
 \tag{2}
$$
with nonzero evaluation, uniformly over all specialized vectors.

## 2. The factor at zero

Write $D(T)=\sum_{j=0}^s c_j T^j$ and form
$$
 A_l(B)=\prod_{a=0}^{l-1}(1-p_0 z^a B)D(z^a B).
$$
When $p_0=0$, use the same formula for $u_i$ at negative
integers and set
$$
 v_{i-1}=p_1^{-1}z^{-i}(v_i-u_i)\quad(i\le0).
$$
In particular $v_{-1}=X_0/p_1$. These are polynomials
since $-i\ge0$ and the points are nonzero. The recurrence
holds at every integer index in the Laurent polynomial ring.
For $p_0\ne0$ use only $i\ge(s+1)l$ in the next identity.
Applying $(1-p_0B)D(B)$ first and commuting the remaining
factors through $z^i$ gives
$$
 (A_l v)_i=p_1\sum_{j=0}^s c_j z^{i-j}(A_{l-1}v)_{i-1-j}
 \quad(l\ge1).
$$
At each iteration choosing index $j$ adds the current
index minus $j$ to the exponent and lowers the index by
$1+j$. For $p_0\ne0$ this leaves at least $(s+1)(l-1)$
after one step. In both cases the terminal polynomial has
nonnegative order. Choosing $j=s$ throughout gives a lower
bound for the accumulated exponent, namely
$$
 li-\frac{l(l-1)}2-\frac{s l(l+1)}2.
$$
Here $b$ denotes the degree $s+[p_0\ne0]$ of $A_1$.
On row $i$ take
$$
 l_i=\min\left(\left\lfloor\frac{i}{b}\right\rfloor,
                \left\lfloor\frac{n}{s+1}\right\rfloor\right).
$$
The cap has no effect for $p_0\ne0$. The degree of
$A_{l_i}$ in $B$ is $b l_i\le i$, with constant coefficient
one, so the transformation is unit triangular. Some lower
bounds on orders in the Laurent ring may be negative, but
each transformed row uses only nonnegative row indices.
Its entries therefore lie in $K[X][z]$. Only $\sum_i l_i\sigma(i)$ depends on the
permutation in the summed bounds at $i+\sigma(i)$.
Since $l_i$ is nondecreasing, reverse column order minimizes
this sum. At the resulting index $n-1$ the increment from
$l=h-1$ to $l=h$ is $n-(s+1)h$. The cap retains exactly
the nonnegative increments that fit the row.

For $1\le h\le\lfloor n/(s+1)\rfloor$ there are $n-bh$
rows with $l_i\ge h$. Thus $z^{e_0}$ divides $V_n$, where
$$
 \begin{aligned}
 e_0
 &=\sum_{h=1}^{\lfloor n/(s+1)\rfloor}(n-bh)(n-(s+1)h)\\
 &=n^3\int_0^{1/(s+1)}(1-bx)(1-(s+1)x)\,dx+O(n^2)\\
 &=n^3\left(\frac1{3(s+1)}+
            \frac{s+1-b}{6(s+1)^2}\right)+O(n^2)
 =\beta n^3+O(n^2).
 \end{aligned}
$$

## 3. The cyclotomic factors

Fix a primitive $\ell$th root $\zeta$ and set
$$
 A_*=\prod_{i=1}^{\ell}P(\zeta^i),\qquad
 F_0=1-A_*B^\ell,\qquad F_j=1-a_j^\ell B^\ell .
$$
We use two sufficient tests for vanishing to order $t\ge1$
at $\zeta$ of $(\prod_{j=0}^m F_j^{b_j}v)_h$, where
the $b_j$ are nonnegative integers. Both require
$b_j\ge s_j+t-1$ for $j\ge1$. The first works even when
$A_*=0$. The second uses the vanishing of $A_*$.
$$
 \begin{array}{ll}
 b_0\ge2t-1,\quad h\ge\ell\sum_{j=0}^m b_j
 &\text{for any }A_*,\\
 b_0=0,\quad h\ge\ell(t+\sum_{j=1}^m b_j)
 &\text{for }A_*=0.
 \end{array}
 \tag{3}
$$

To see this, unroll the recurrence $\ell$ times on each
residue class $h=h_0+k\ell$, $0\le h_0<\ell$, $k\ge1$.
The coefficient of $v_{h-\ell}$ is the product of the
last $\ell$ factors $P(z^i)$, equal to $A_*$ at $\zeta$.
The other terms are $u_{h-i}$ times products of the last
$i$ factors for $0\le i<\ell$. Each derivative of order $a$
of one of these products at $\zeta$ is polynomial in $k$
of degree at most $a$, by expanding the product into powers
of $z$ with affine exponents.

First suppose $A_*\ne0$. The derivative of order $r$
of $v_h$ as a sequence in $k\ge0$ is annihilated by
$F_0^{2r+1}\prod_{j\ge1}F_j^{s_j+r}$ starting at the
order of this recurrence. Indeed, applying $F_0$ leaves
the differentiated forcing and lower derivatives of order
$r-a$ at $k-1$ multiplied by polynomials of degree at most
$a$, $1\le a\le r$. The forcing is a sum of $(a_j^\ell)^k$
times polynomials of degree at most $s_j-1+r$. By induction
the lower derivatives are sums of exponential polynomials
with multiplicities given by the annihilator at order $r-a$.
For clarity, a recurrence with factors $(1-cB^\ell)^e$
on a residue class and nonzero bases $c$ has this description
from $k=0$ by partial fractions of the generating series.
Equal bases add multiplicities. Polynomial multiplication
requires at most $a$ more copies of each distinct factor.
There are enough copies left since
$2(r-a)+1+a\le2r$ and $s_j+r-a+a=s_j+r$.
This proves the induction including $r=0$. Additional
factors shift the first guaranteed zero by at most their
total order.

If $A_*=0$ the undifferentiated delayed term disappears.
The same induction gives, for $k\ge r+1$, a sum of
$(a_j^\ell)^k$ times polynomials of degrees at most
$s_j-1+r$. Indeed each delayed derivative is evaluated at
$k-1\ge r-a+1$. This proves the second test. It also proves
the first since $2t-1\ge t$. Taking $0\le r<t$ gives (3).

Write $I=\lfloor i/\ell\rfloor$ and
$J=\lfloor j/\ell\rfloor$ for row and column indices.
Assign factors to rows and columns separately, using at most
$I$ and $J$ factors respectively. Both transformations are
unit triangular. At entry $(i,j)$ add the exponents and
use (3) at $h=i+j$. Thus if the guaranteed order at each
entry is at least a row weight plus a column weight, their
sum over all rows and columns gives a determinant bound.
Negative weights are allowed since the entry order is
always nonnegative. Write $x_+=\max(x,0)$.

**Ordinary allocations.** If $P(1)\ne0$, let the row
weight $a$ be the greatest positive integer with
$(m+2)(a-1)+s+1\le I$, or zero if none. For $a>0$
use $2a-1$ copies of $F_0$ and $s_j+a-1$ of each $F_j$,
$j\ge1$. In a column use the same rule with $J$ instead
of $I$, $s+2$ instead of $s+1$, and $2a$ copies of $F_0$
at positive weight $a$. At weight zero use no factors.
The first test applies to every positive combined weight.
If $P(1)=0$, then $A_*=0$ at every $\ell$. Use the same
rule on both sides with $(m+1)(a-1)+s+1$ as the required
budget and omit $F_0$. This leaves $a$ spare units on
each side of positive weight, enough for the second test.

**Two points of multiplicity two, $P(1)\ne0$.**
Use row weight $a=\lfloor(I+1)/4\rfloor$ with
$(2a-1)_+$ copies of $F_0$ and $a$ of each point factor.
Use column weight $b=\lfloor(J-2)/4\rfloor$ with
$(2b)_+$ copies of $F_0$ and $b+1$ of each point factor.
These cost at most $I,J$, including $b=-1$. For
$t=a+b>0$ there are at least $2t-1$ copies of $F_0$
and exactly $t+1$ of each point factor. The first test
applies. Summing the weights gives
$$
 -n+\sum_{k\ge0}
 \big((n-(4k+2)\ell)_+ +(n-(4k+3)\ell)_+\big).
$$
For $n\ge5\ell$ the first two positive parts together with
$-n$ give $n-5\ell$. For $n<5\ell$ use zero. Thus the
guaranteed power is
$$
 (n-5\ell)_++\sum_{k\ge1}
 \big((n-(4k+2)\ell)_+ +(n-(4k+3)\ell)_+\big).
 \tag{4}
$$

**One point of multiplicity two, $P(1)=0$.**
Use $a=\lfloor I/2\rfloor$ and $b=\lfloor(J-1)/2\rfloor$,
taking $a$ and $b+1$ copies of $F_1$. For $a+b>0$
the second test holds since $I+J\ge2(a+b)+1$.
The weights sum to $-n+\sum_{k\ge1}(n-k\ell)_+$.
For $n\ge3\ell$ combine the first two summands with $-n$.
Using zero below that cutoff gives the power
$$
 (n-3\ell)_++\sum_{k\ge3}(n-k\ell)_+ .
 \tag{5}
$$

**Degree.** Each power $e_\ell$ obtained this way works
for all primitive roots, so $\Phi_\ell(z)^{e_\ell}$ divides
the determinant. To sum the degrees use
$$
 \sum_{\ell\ge1}\varphi(\ell)(n-b\ell)_+
 =\frac{n^3}{\pi^2 b^2}+o(n^3)\qquad(b\ge1\text{ fixed}).
$$
Indeed $\varphi(\ell)=\ell\sum_{c\mid\ell}\mu_{\rm Mob}(c)/c$
by inclusion and exclusion. Summing gives
$\sum_{\ell\le X}\varphi(\ell)=3X^2/\pi^2+O(X\log(2X))$
by the Euler product at two. Integration gives the formula,
and $\varphi(\ell)\le\ell$ gives an absolute bound
$O(n^3/b^2)$ for summing over $b$.

For the ordinary allocations the thresholds $b$ in the
weights are exactly the two progressions in $C$, counting
multiplicity. In (4) the degree constant is
$1/(25\pi^2)+Z(4,6)+Z(4,7)$. Residue two modulo four
contributes $1/32$ and the odd residues together $1/8$
before removing initial terms, giving the stated constant.
In (5) it is $1/(9\pi^2)+Z(1,3)$, also as stated.
In particular $0\le C\le1/3$ by comparison with two
full sums and $\beta\le5/24$, so $R>0$.

## 4. Evaluation and height

Let $\Delta_n$ be the product of the indicated power at
zero and all these cyclotomic powers. It is a monic integer
polynomial of degree $(\beta+C+o(1))n^3$.
At a finite place $w$ with $Q>1$ its absolute value at $q$
is $Q^{\deg\Delta_n}$. At infinity use
$$
 \Phi_\ell(q)=q^{\varphi(\ell)}
 \prod_{b\mid\ell}(1-q^{-b})^{\mu_{\rm Mob}(\ell/b)} .
$$
The sum of $|\log|1-q^{-b}|_w|$ over all $b\ge1$
converges. Since $e_\ell=O(n^2/\ell)$ and $e_\ell=0$
for $\ell>n$, we get in either case
$$
 \log_Q|\Delta_n(q)|_w=(\beta+C+o(1))n^3.
 \tag{6}
$$

Set $W_n(X)=V_n(q,X)/\Delta_n(q)$. Before evaluation the
quotient has $z$-degree at most $(R+o(1))n^3$, since
$\deg_z v_i\le i(i+1)/2$ and the maximum of
$\sum_i(i+\sigma(i))^2$ occurs on the diagonal.
At any finite place the coefficients of $v_i$ have norm
at most $C_v^{i+1}$, with $C_v\ge1$ equal to one except
at finitely many places. This follows from the recurrence
and integrality of the falling factorials. The determinant
cost is $C_v^{O(n^2)}$, unchanged on division by a monic
integral polynomial by long division.

At an infinite place the sum of absolute coefficients
of $V_n$ is $\exp(O(n^2+n\log n))$ or less by expanding
the recurrence and determinant. On $|z|=1+1/n$ this still
bounds the coefficients in $X$ up to $\exp(O(n^2))$.
On that circle
$$
 \log|\Phi_\ell(z)|\ge
 \varphi(\ell)\log|z|-O(\tau(\ell)\log(2n)),
$$
where $\tau$ counts divisors. Indeed
$1/(n+1)\le |1-z^{-b}|\le2$. The total error is
$O(n^2\log^3(2n))$ since
$\sum_{\ell\le n}\tau(\ell)/\ell=O(\log^2(2n))$.
Cauchy's coefficient bound for the quotient therefore
costs $\exp(o(n^3))$. Its polynomially many coefficients
do not change that order.

For each $v$ take the coefficient sum at infinity and the
coefficient maximum otherwise, denoted by $|W_n|_v$.
Evaluation at $q$ and multiplication of the bounds give
$$
 \prod_{v\ne w}|W_n|_v^{d_v}
 \le (H(q)/Q^{1/d})^{R n^3}\exp(o(n^3)).
$$
For $W_n(\eta)\ne0$ apply the product formula to this
value and use homogeneity. This gives
$$
 \frac{|W_n(\eta)|_w}{\|\eta\|_w^n}
 \ge H(\eta)^{-dn} Q^{-((\lambda-1)R+o(1))n^3}.
 \tag{7}
$$

## 5. Translation and the measure

Put $\omega_{j,r}=\eta_{j,r}$,
$\omega_0=-\sum_{j,r}\eta_{j,r} f^{(r)}(a_j)$ and
$\delta=\eta_0-\omega_0$. At $z=q$ write
$y_i=v_i(q,\omega)$ and $\Pi_i=\prod_{b=1}^i P(q^b)$.
The rows of $V_n(q,\eta)$ have entries
$y_{i+j}+\delta\Pi_{i+j}$. In a term with $k$ rows of
the second kind we take out $\delta^k$ and write $u=1-k/n$.

Use on column $j$ the unit triangular transformation
$$
 D_l(B)=\prod_{a=1}^l D(q^{-a}B),\qquad l=\lfloor j/s\rfloor.
$$
The coefficients cost at most $\exp(O(n))$, so the transformed
$\Pi_h$ at $h=i+j$ is bounded by $Q^{h^2/2+O(n)}$.
For the other rows, cancellation of the full series gives
$$
 y_h=-\sum_{b\ge1}
 \frac{u_{h+b}(\omega)}{\prod_{a=1}^b P(q^{h+a})}.
$$
Thus $|y_h|_w\le\|\eta\|_w Q^{O(h+1)}$, by quadratic
decay in $b$. To retain the gain from filtering, solve
the recurrence one step forward for $p_1 q^{h+1}y_h$
and commute $q^{-h}$ through $D_l$. For $l\ge1$ this
replaces $D_l(B)$ by $D_l(qB)=D(B)D_{l-1}(B)$. The
forcing vanishes under $D(B)$, giving for $l\ge1$, $h\ge sl$
$$
 (D_l y)_h=p_1^{-1}q^{-h-1}\sum_{b=0}^s c_b
 \big((D_{l-1}y)_{h+1-b}-p_0(D_{l-1}y)_{h-b}\big).
$$
Each iteration lowers the index by at most
$s'=s-[p_0=0]$ and raises it by at most one. In particular
$h-s'\ge s(l-1)$. After $l$ iterations there are at most
$(2s+2)^l$ terms. The fixed coefficients, including
$p_1^{-l}$, cost $Q^{O(n)}$ and the accumulated powers of
$q$ have exponent at most $-l(h+1)+s'l(l-1)/2$. Thus
$$
 |(D_l y)_h|_w\le\|\eta\|_w Q^{-lh+s'l^2/2+O(n)} .
$$

At $x=i/n$, $y=j/n$ the costs in negative powers of
$Q^{n^2}$ up to $O(1/n)$ are bounded below by
$$
 f_0(x,y)=\frac{y(x+y)}s-\frac{s'y^2}{2s^2},
 \qquad f_1(x,y)=-\frac{(x+y)^2}2
$$
for unchanged and changed rows respectively, after removing
$\|\eta\|_w$ from each unchanged row. Minimize over choices
of the rows and the permutation. Since $f_0$ increases and
$f_1$ decreases weakly in each variable, swapping row indices
between two assigned pairs can put all unchanged rows first.
Swapping column indices then gives them the first columns.
The mixed product coefficients are $1/s$ and $-1$, so
reverse order minimizes the unchanged square and the diagonal
minimizes the changed square. Dividing the summed cost by
$n$ gives, up to $O(1/n)$ uniformly in $k$,
$$
 \int_0^u\left(\frac{uy}s-\frac{s'y^2}{2s^2}\right)dy
 -\int_u^1 2y^2\,dy=-\frac23+A u^3.
$$
Together with (6), the normalized contribution to the left
side of (7) is bounded above by
$$
 \left(\frac{|\delta|_w}{\|\eta\|_w}\right)^k
 Q^{(R-Au^3+o(1))n^3}.
 \tag{8}
$$
All sums over rows and permutations cost $\exp(O(n\log n))$
or less. The errors are independent of $\eta$.

Take $v=(\lambda R/A)^{1/3}\in(0,1)$, $S=3Av^2$ and
$E=Av^2(3-2v)$. Convexity gives
$Au^3\ge E-S(1-u)$ and $E-\lambda R=S(1-v)>0$.
Fix $0<\xi<E-\lambda R$. For $H=H(\eta)$ large choose
$$
 N=\left\lceil\sqrt{\frac{d\log_Q H}{E-\lambda R-\xi}}
 \right\rceil
$$
and use (2) to obtain $N\le n\le N+s$. If
$|\delta|_w/\|\eta\|_w\le Q^{-Sn^2}$,
then (8) summed over $k$ is at most
$Q^{(R-E+o(1))n^3}$, whereas (7) gives at least
$Q^{(R-E+\xi+o(1))n^3}$. This is impossible for large $H$.
Letting $\xi$ be sufficiently small gives the claimed
exponent since $dS/(E-\lambda R)=d/(1-v)$.
For an exact relation keep its vector fixed and send
$N$ to infinity. Only the term $k=0$ survives and
$A>\lambda R$ contradicts (7).

## 6. The exponential and logarithm

For $P(Y)=Y-1$ one has
$E_q(qz)=(1+z)E_q(z)$ by comparing coefficients. Therefore
$E_q(z)=\prod_{i\ge1}(1+z/q^i)$, with zeros precisely
$-q^i$, $i\ge1$. For $m=s=1$ we have $\alpha=1/3$,
$\beta=1/6$, $C=1/12$, giving $L=12/5$.
Use the vector $(-\theta,1)$. For $m=1,s=2$ we have
$\alpha=1/6$, $\beta=1/9$ and (5) gives $L=L_0$.
At the point $-a$ take $(0,-\theta,a)$.
The form is $E_q(-a)(J_q(a)-\theta)$, the local norm
is at least $|a|_w$ and the height is $H(\theta/a)$,
comparable to $H(\theta)$ for fixed $a$. Absorb fixed
factors by first using a smaller $\varepsilon$.

Now take rational $q,a$ at infinity with $\lambda<6/5$
as on the card and write $\nu=(1-(5\lambda/6)^{1/3})^{-1}$.
For each algebraic $\theta$ of degree $j\le2$ apply the
estimate over $\mathbb Q(\theta)$ at the given embedding.
The new local degree ratio $d$ is at most $j$, the new
height parameter is $d\lambda$ and the field exponent
is at most $j\nu$. The estimate is uniform in this field.
Indeed the polynomials in Sections 1 to 5 have rational
coefficients before specialization. The bounds on these
coefficients at places above a given rational place are
identical, with local weights adding to one. The distinguished
absolute value on rational coefficients is fixed. There are
only two possibilities for $d$, so the order choice and
error bounds work uniformly. Thus for every $\epsilon>0$
$$
 |E_q(a)-\theta|\gg_\epsilon H(\theta)^{-j(\nu+\epsilon)} .
$$
Here independence handles the bounded heights, a finite
set because the primitive minimal polynomial $g$ satisfies
$\mathcal L(g)\le 2^j M(g)$ and $M(g)=H(\theta)^j$.
Indeed $M(g)$ is its absolute leading coefficient times
the product of $\max(1,|\theta_i|)$ over its roots. The
height identity follows by multiplying the local norms of
its linear factors, using multiplicativity of the coefficient
maximum at finite places and primitivity. The coefficient
inequality follows by expansion.

For a primitive irreducible quadratic $g$ the larger of
the two distances is at least half the root separation,
hence at least $1/(2|\operatorname{lc}(g)|)$ by its nonzero
integer discriminant. Therefore
$|g(E_q(a))|\gg_\epsilon M(g)^{-\nu-\epsilon}$.
For linear factors this follows directly. Multiply over
the at most two factors, including repetitions. Integer
content only increases the absolute value. Mahler measure
is multiplicative and bounded above by length, since its
logarithm is the circle average of the log modulus
by the elementary linear factor integral
$\int_0^1\log|e^{2\pi i t}-z|\,dt=\log\max(1,|z|)$.
This proves the polynomial bound with an arbitrarily
small increase in the exponent, also for constants.
At $\lambda=1$ we have $\nu<17$ since $5\cdot17^3<6\cdot16^3$.

## 7. Recurrence sums

For the roots on the card, $u_n=u_1(U^n-V^n)/(U-V)$.
Logarithmic differentiation of the product in Section 6
gives, for $|z|<|q|$ at infinity,
$$
 J_q(z)=\sum_{i\ge1}\frac{z}{q^i-z}
 =\sum_{n\ge1}\frac{z^n}{q^n-1}.
$$
Thus
$$
 \sum_{n\ge1}\frac{b^n}{u_{kn}}
 =\frac{U-V}{u_1}J_{q^k}(b/V^k).
$$
The series converges absolutely, its argument is nonzero
of modulus less than $|q|^k$ and $\lambda(q^k)=\lambda(q)$.
A fixed nonzero field factor changes approximation heights
by at most a constant factor. The claimed bound follows.

For comparison with the recurrence criterion in Rochev's
Corollary 1.3 put $g=\gcd(r^2,t)$ for nonsquare $D$,
and $g=\gcd(U^2,t)$ otherwise. Set $r'=|r|/\sqrt g$,
$t'=t/g$. Then $\lambda=1+\log|t'|/\log|q|$.
In the nonsquare case the primitive polynomial of $q$
comes from $tX^2+(r^2+2t)X+t$ by removing its content.
Its Mahler measure is $|t'q|$. In the square case
$g=|U|\gcd(U,V)$, so $H(q)=|t'q|$ directly.
Writing $a=L_0/(2(L_0-1))$, the condition $\lambda<L_0$
is equivalent to $|U|/\sqrt g>|t'|^a$ because
$U^2/g=|t'q|$. The increasing function $x-t'/x$
on $x\ge\sqrt{|t'|}$ takes $|U|/\sqrt g$ to $r'$.
This gives exactly $r'>|t'|^a-t'/|t'|^a$.
