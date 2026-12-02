---
name: theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_proof
desc: |
  A word with few even letters gives one polynomial with nonnegative
  integer coefficients; a pigeonhole gives short rows that approximate
  it at every order of a rectangle; a start of few bits pins all of
  them to one line of negative slope; positivity then forces two
  neighbouring rows to be independent; and the root descent of L772 on
  such a pair must be expensive. Three rectangles, a guard that puts a
  fixed factor in every value, and the index of the pinned lattice.
tags: []
sources: []
created: 2026-12-02T11:55:00Z
updated: 2026-12-02T11:55:00Z
---

# theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_proof

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|..]]

***

$T$ is the shortcut map on the positive integers, $b(n)$ is the bit
length of $n$, and $\alpha=\log_23$; the comparisons use
$1.5849<\alpha<1.585$. Valuations $v_2$ and $v_3$ are 2-adic and
3-adic. "For large $T$" means for every $T$ above a bound that
depends on nothing but the rectangle. Sections 1 to 5 treat rectangle
I. Section 6 gives the changes for rectangles II and III. Sections 7
to 9 are about the common divisor of the values that the criterion
compares.

## 1. The polynomial of a word

A word of length $T$ has its even letters at the positions
$p_0<p_1<\cdots<p_{s-1}$, counted from 0. Put $a_j=p_j-j$, the number
of odd letters before the even letter $j$. Fix an integer $m\ge1$ with
$d=\lfloor T/m\rfloor\ge2$, and put

$$
A=3^d,\quad B=2^d,\quad x=\frac BA,\quad a_j=dl_j+r_j\ (0\le r_j<d),\quad
F(X)=\sum_{j<s}2^{j+r_j}3^{d-r_j}X^{l_j}. \tag{1}
$$

The coefficients of $F$ are nonnegative integers, and

$$
2^{j+r_j}3^{d-r_j}x^{l_j}=3^d\,2^j(2/3)^{a_j}=3^d\,3^j(2/3)^{p_j},
\qquad\text{so}\qquad F(x)=3^d\sum_{j<s}3^j(2/3)^{p_j}\ \ge0 . \tag{2}
$$

Since $(2/3)^{r_j}\le1$,

$$
\|F\|_1\le3^d(2^s-1),\qquad \log_2(1+\|F\|_1)\le d\alpha+s . \tag{3}
$$

Write $C_i$ for the coefficient of $X^i$ in $F$, zero beyond its
degree; the degree is at most $T/d$.

**Followers.** Let a positive integer $n$ follow the word, and put
$Z=3^d(n+1)$. By (2) and clause (f) of
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0)]],
applied to $y=n+1$ and the list of the $p_j$,

$$
v_2\bigl(Z+F(x)\bigr)\ \ge\ T,\qquad 1\le Z\le3^d2^{b(n)} . \tag{4}
$$

**Rows.** For integers $0\le k<M$ and a real $H\ge1$, a *row of order
$M$, degree $k$ and height $H$* is a pair $(P,Q)$ with $Q\in\mathbb Z[X]$
nonzero of degree at most $k$ and coefficients at most $H$ in absolute
value, $P=[QF]_{\le k}$ the part of $QF$ of degree at most $k$, and
$QF-P\in X^M\mathbb Z[X]$. The last condition is that the coefficients
of $QF$ at $X^{k+1},\ldots,X^{M-1}$ vanish. The *contact* of a pair of
polynomials $(P,Q)$ is the order of $QF-P$ at 0.

**Rectangle I.** $m=700000$; the orders are $308000\le M\le m$;
$k_M=\lfloor4M/7\rfloor$; the height is $2^{0.0302T}$ for $M<m$ and
$2^{0.078T}$ for $M=m$; and the words have $s\le T/100$. Its *rows*
are the rows of order $M$, degree $k_M$ and that height, over all its
orders. Two rows are *neighbours* if their orders differ by at most 1.
By (3), for every $T$,

$$
\log_2(1+\|F\|_1)\le\Bigl(\frac{1.585}{700000}+\frac1{100}\Bigr)T<0.010004\,T . \tag{5}
$$

## 2. Short rows exist at every order

**Lemma 1.** Let $0\le k<M$, $u=k+1$, $v=M-k-1$ and an integer
$H\ge1$. The rows of order $M$, degree $k$ and height $H$ span a
rational space of dimension

$$
r\ \ge\ u-v-v\,\frac{\log_2(1+\|F\|_1)}{\log_2(H+1)} . \tag{6}
$$

*Proof.* Send a polynomial $Q$ of degree at most $k$ with coefficients
in $[0,H]$ to the $v$ integers $[X^i]QF$, $k<i<M$. Each lies in
$[0,H\|F\|_1]$, so there are at most $((H+1)(1+\|F\|_1))^v$ images of
$(H+1)^u$ polynomials. Two polynomials with the same image differ by
the $Q$ of a row of height $H$, or are equal. If such rows span
dimension $r$, a fibre lies in a translate of a space of dimension $r$,
which projects injectively to some $r$ coordinates, so it has at most
$(H+1)^r$ points. Hence $(H+1)^u\le(H+1)^r((H+1)(1+\|F\|_1))^v$. ∎

In rectangle I, $u>4M/7$ and $v<3M/7$. With (5), for $M<m$,

$$
r>M\Bigl(\frac47-\frac37\Bigl(1+\frac{0.010004}{0.0302}\Bigr)\Bigr)>0.00088\,M>0,
$$

and for $M=m$, $r>m\bigl(\tfrac47-\tfrac37(1+\tfrac{0.010004}{0.078})\bigr)>0.087\,m$.
So every order has a row, and the rows of the last order span
dimension above $0.087m$.

## 3. A follower pins every row

**Lemma 2.** Let $n$ follow the word, $Z=3^d(n+1)$, and let $(P,Q)$ be
integer polynomials of degree at most $k$ and contact at least $M$,
with $dM\le T$ and coefficients at most $C$ in absolute value. Then

$$
I=3^{dk}(P+ZQ)(x)\in2^{dM}\mathbb Z,\qquad|I|\le\frac{3^{dk}(1+Z)C}{1-x} . \tag{7}
$$

So $P(x)=-ZQ(x)$ whenever $3^{dk}(1+Z)C/(1-x)<2^{dM}$.

*Proof.* $P+ZQ=Q\cdot(Z+F)-(QF-P)$. At $x$ the first product has
valuation at least $T$ by (4), and the second is $x^M$ times a 2-adic
integer, of valuation at least $dM$. The number $I$ is an integer
because the degrees are at most $k$. The bound is the sum of a
geometric series. ∎

Say that $(P,Q)$ is *pinned* when $P(x)=-ZQ(x)$.

**In rectangle I,** let $b(n)\le T/10000$. By (4),
$\log_2Z\le(1.585/700000+1/10000)T<0.000103\,T$. A row has
$\|P\|_\infty\le\|Q\|_\infty\|F\|_1$, so by (5) its coefficients are at
most $2^{0.040204T}$, or $2^{0.088004T}$ at the last order. For two
neighbouring rows let $M$ be the smaller order and $L\le4(M+1)/7$ the
larger degree bound. Then

$$
\frac{d(M-\alpha L)}T\ \ge\ \frac{md}T\Bigl[\Bigl(1-\frac{4\alpha}7\Bigr)\frac Mm-\frac{4\alpha}{7m}\Bigr],
$$

which for large $T$ exceeds $0.04147$, and exceeds $0.094$ when
$M\ge m-1$. These exceed $0.040204+0.000103+0.0005$ and
$0.088004+0.000103+0.0005$. So for large $T$:

- every row is pinned (clause (a));
- more is true: every pair of polynomials of contact at least $M$ and
  degree at most $L$ whose coefficients are at most $2^{T/2000}$ times
  the bound for the rows is pinned. Section 5 uses this reserve.

## 4. Two neighbouring rows are independent

This section uses no follower. Its hypothesis is that for some real
$Z\ge1$ every row of the rectangle has $P(x)=-ZQ(x)$.

**Lemma 3.** Dividing a row whose two polynomials vanish at $x$ by
$AX-B$ gives a row of the same order, degree and height.

*Proof.* $AX-B$ is primitive with the root $x$, so by Gauss's lemma it
divides both polynomials in $\mathbb Z[X]$. Let $Q=(AX-B)Q'$ and let
$i$ be an index at which the coefficient of $Q'$ is largest in
absolute value. The coefficient of $Q$ at $X^{i+1}$ is $A$ times that
coefficient minus $B$ times the next one, so
$\|Q\|_\infty\ge(A-B)\|Q'\|_\infty$. Division by $AX-B$ does not
change the order at 0 of $QF-P$, and the numerator is again the part
of $Q'F$ of degree at most $k$ because the coefficients between $k$
and $M$ vanish. ∎

**Proposition 4 (clause (b) for rectangle I).** For large $T$, under
the hypothesis, some two neighbouring rows $(P,Q)$, $(U,V)$ have
$PV-UQ\ne0$.

*Proof.* Suppose not. Every order has a row, and all rows of two
consecutive orders are then multiples of one another over
$\mathbb Q(X)$. So all rows lie on one line $\mathbb Q(X)(P_0,Q_0)$,
with $P_0,Q_0\in\mathbb Z[X]$ coprime and with no common factor in
their coefficients, and $Q_0\ne0$. By Gauss's lemma every row is
$R\cdot(P_0,Q_0)$ with $R\in\mathbb Z[X]$. Let
$D_0=\max(\deg P_0,\deg Q_0)$. A row of the first order gives

$$
D_0\le k_{308000}=176000<0.25143\,m . \tag{8}
$$

*The generator is on the line.* Take a row of the first order and
apply Lemma 3 until its value at $x$ is not $(0,0)$. Its multiplier
$R$ then has $R(x)\ne0$, so $P_0(x)=-ZQ_0(x)$, and $Q_0(x)\ne0$ because
$P_0$ and $Q_0$ have no common root.

*Its contact.* Let $v_0$ be the order of $Q_0F-P_0$ at 0. If
$Q_0F=P_0$, then $F(x)=-Z<0$, against (2). Otherwise the multiplier of
a row of the last order has degree at most $k_m-D_0$ and is divisible
by $X^{\max(0,m-v_0)}$. These multipliers span dimension $r>0.087m$,
so there are at least $r$ monomials available:

$$
v_0-D_0\ \ge\ m-k_m+r-1>0.5155\,m . \tag{9}
$$

*Its size.* A factor $G$ of an integer polynomial $N\ne0$ of degree
at most $m$ has $\|G\|_\infty\le2^m(m+1)\|N\|_\infty$: the Mahler
measure is multiplicative and at least 1 on nonzero integer
polynomials, it is at most $(m+1)\|N\|_\infty$ for $N$, and the
coefficients of $G$ are at most $2^{\deg G}$ times its measure.
Applied to $Q_0\mid Q$ and $P_0\mid P$ for a row of the first order,
with (5), this gives for large $T$

$$
\frac{\|Q_0F-P_0\|_\infty}{1-x}\le2^{0.0404T}.
$$

*The contradiction.* $3^{dD_0}Q_0(x)$ is a nonzero integer and
$Z+F(x)\ge1$, so

$$
3^{-dD_0}\le|Q_0(x)|\,(Z+F(x))=|(Q_0F-P_0)(x)|\le2^{0.0404T}x^{v_0}.
$$

Taking logarithms, $dD_0\ge(\alpha-1)d(v_0-D_0)-0.0404T$. By (9) and
$md/T\to1$, for large $T$

$$
\frac{dD_0}T>0.5849\cdot0.5155-0.0404>0.261,
$$

against (8). ∎

Positivity enters twice: $F(x)\ge0$ excludes infinite contact, and
$Z+F(x)\ge1$ gives the lower bound. Both fail for a line of positive
slope.

## 5. The descent on such a pair is expensive

Let $n$ follow the word with $b(n)\le T/10000$, so that every row is
pinned with $Z=3^d(n+1)$, and let $v=(P,Q)$, $w=(U,V)$ be neighbouring
rows with $PV-UQ\ne0$. Let $M$ be the smaller of their orders, $L$ the
larger of their degree bounds, and $C$ the bound for their
coefficients from section 3.

[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|L772 (tier 0)]]
applies with its $x,D,q$ equal to $B,A,x$ here and its series equal to
$F$: the rows are integer polynomial rows of degree at most $L$ and
height $C$, of contact at least $M$, with nonzero determinant. Its
descent divides by $AX-B$ once for each root of the determinant at
$x$, at most $2L-M\le2m$ times. Every row it produces has integer
coefficients, contact at least $M$ and degree at most $L$, and
coefficients at most $C$ times the product of the charges of the
steps so far. Its last two rows have linearly independent values at
$x$.

**Proposition 5 (clause (c) for rectangle I).** For large $T$, every
descent of L772 on $v,w$ has a product of charges above $2^{T/2000}$.
In a descent whose relation steps are centred, some relation step has

$$
\kappa=\frac{|a|+|b|/A^u}{\gcd(|a|,|b|)}>A,
$$

where at that step the rows have degrees $h\le k$, $u=k-h$, $f$ is
the chosen coordinate of the first row and $g$ the same coordinate of
the second, $a=A^hf(x)$ and $b=A^kg(x)$.

*Proof.* If the product of the charges were at most $2^{T/2000}$, the
last two rows would have contact at least $M$, degree at most $L$ and
coefficients at most $2^{T/2000}C$. By the reserve of section 3 both
are pinned. Two pinned rows have proportional values at $x$, against
L772.

By L772 a centred relation step has charge at most
$\max(1,(\kappa+(A/2)(u+\sum_{i=1}^ux^i))/(A-B))$, and a step that
divides a row with both values zero has charge 1. If $\kappa\le A$ at
every relation step, each charge is at most
$\frac1{1-x}\cdot\frac{u+3}2<2(m+2)$, and the product is at most
$[2(m+2)]^{2m}$, which is below $2^{T/2000}$ for large $T$. ∎

**Clause (d) for rectangle I.** Suppose that for every large $T$ and
every word with $s\le T/100$ whose rows all satisfy $P(x)=-ZQ(x)$ for
one integer $Z\ge1$, some pair of neighbouring rows with nonzero
determinant has a centred descent with $\kappa\le A$ at every relation
step. Then for large $T$ no positive integer with $b(n)\le T/10000$
follows a word with $s\le T/100$: by section 3 such a follower would
give the hypothesis with $Z=3^d(n+1)$, and Proposition 5 forbids the
conclusion. Taking $T=10000h$, no $1\le n<2^h$ has
$E_{10000h}(n)\le h/100$ for large $h$. This is (EC) of L13535 with
$D=10000$, which by its clauses (e) and (f) is equivalent to (LF) and
to (SV).

## 6. Two smaller rectangles

**Rectangle II.** $m=2500$; orders $1120\le M\le m$;
$k_M=\lfloor9M/16\rfloor$ for $M<m$ and $k_m=1465$; heights $2^{qT}$
with $q=0.0373$ for $M<m$ and $2^{q'T}$ with $q'=0.06$ for $M=m$;
words with $s\le T/100$. Put $f=0.010635$. Then
$\log_2(1+\|F\|_1)\le(0.01+1.585/2500)T<fT$ and, for
$b(n)\le T/10000$, $\log_2Z<fT$.

- *Rows.* For $M<m$, (6) gives $r>0$ because $q>\tfrac72f$. For
  $M=m$, $u=1466$ and $v=1034$ give $r\ge1466-1034(1+f/q')>248$.
- *Pinning.* Bound $\|P\|_\infty+Z\|Q\|_\infty$, which is what (7)
  needs: its logarithm is at most $(q+f)T+1$, or $(q'+f)T+1$ with a
  row of the last order. The two inequalities of L772's proof, for a
  quotient by $AX-B$ and for a combination $bw-Gv$, hold for the
  numerators and for the denominators separately. So along a descent
  the numerators are at most the larger initial numerator bound times
  the product of the charges, and likewise the denominators. For
  neighbouring rows with $M<m-1$,
  $d(M-\alpha L)/T$ exceeds
  $[1120(1-9\alpha/16)-9\alpha/16]/2500>q+f+0.000288$. For the orders
  $m-1,m$ it is $(2499-1465\alpha)/2500>q'+f+0.000155$. Both leave a
  reserve of $T/10000$.
- *Independence.* As in section 4, with $D_0\le k_{1120}=630$,
  $v_0-D_0\ge m-k_m+r-1$, and residual at most $2^{(q+f)T+O(1)}$:
  $dD_0/T>0.5849(2500-1465+248.7-1)/2500-q-f>0.25217$, against
  $630/2500=0.252$. If two rows of the last order are independent, one
  of them is independent of any given row of the order before. So the
  pair can be taken with at most one row of the last order.
- *Roots.* For such a pair the determinant has coefficients at most
  $2(L+1)2^{(q+q'+f)T}$, and $A^\mu$ divides its leading coefficient
  when $(AX-B)^\mu$ divides it. So $\mu\le(q+q'+f)\,2500/1.5849<171$.
- *Clause (c).* If every relation step of a centred descent had
  $\kappa\le A\,2^{T/2000000}$, each charge would be at most
  $2^{T/2000000+O(1)}$ and the product at most $2^{170T/2000000+O(1)}$,
  below the reserve.

**Rectangle III.** $m=108000$; orders $27000\le M\le m$;
$k_M=\lfloor17M/27\rfloor$; height $\lfloor A^{29/20}\rfloor$ at every
order; words with $s\le T/5000000$. Now $s/d\le0.0216+o(1)$, so for
large $T$: $1+\|F\|_1\le A^{1.014}$, a row has
$\|P\|_\infty\le A^{2.464}$, and $\log_2Z<0.000115\,T$ for
$b(n)\le T/10000$.

- *Rows.* $r>\frac M{27}\bigl(17-10(1+\tfrac{1.014}{1.45})\bigr)=\frac M{27}\cdot\frac1{145}>0$.
- *Pinning.* $d(M-\alpha L)/T$ exceeds
  $\frac14(1-\tfrac{17\alpha}{27})-o(1)>0.0005$, against
  $0.000037+0.000115+0.00025$: a reserve of $T/4000$.
- *Independence.* $D_0\le17m/108$, $v_0-D_0\ge m-k_m\ge10m/27$ from
  one row of the last order, residual at most $2^{0.00004T}$:
  $dD_0/T>0.5849\cdot\tfrac{10}{27}-0.00004>0.216>17/108$.
- *Roots.* The determinant of any two rows has coefficients at most
  $2(L+1)A^{3.914}$, so $1\le\mu\le3$.
- *Clause (c).* Three relation steps with $\kappa\le2^{T/16000}$ have
  charges with product at most $2^{3T/16000+O(1)}$, below the reserve,
  because $\log_2A<T/16000$.

**Clause (d).** For rectangle II the conclusion is that of rectangle
I. For rectangle III the conclusion is that for large $T$ every $n$
has $E_T(n)>T/5000000$ or $b(n)>T/10000$; then
$E_T(n)\ge T/5000000-b(n)/500-O(1)$ for all $T$ and $n$, which is (LF)
of L13535.

## 7. A guard puts a fixed factor in every value

Put $J=(1-X)^{700}$. A *guarded row* of rectangle I is a row with
$Q=JU$, where the bound on the coefficients is put on $U$: at most
$2^{0.0306T}$ for $M<m$ and $2^{0.078T}$ for $M=m$. Guarded rows are
not claimed to be rows of rectangle I.

**Proposition 6 (clause (e)).** For large $T$ the conclusions of
sections 2 to 5 hold for the guarded rows of rectangle I. Every row
$(P,Q)$ of a descent of L772 that starts from two guarded rows has
$J\mid Q$, and if it has degree at most $e$,

$$
(3^d)^eQ(x)\ \in\ (3^d-2^d)^{700}\,\mathbb Z .
$$

*Proof.* In Lemma 1 the unknowns are the $k-699$ coefficients of $U$
and the outputs $[X^i]UJF$ range over intervals of length at most
$H\|JF\|_1\le H2^{700}\|F\|_1$. For large $T$,
$\log_2(1+2^{700}\|F\|_1)<0.010004T$ still. So $r>0.002745M-700\ge145$
for $M<m$ and $r>0.086m$ for $M=m$. The coefficients of a guarded row
are at most $2^{0.04061T}$, or $2^{0.08801T}$, and
$0.04061+0.000103+0.0005<0.04147$, so section 3 applies. In section 4,
Lemma 3 holds with $U$ in place of $Q$ because $AX-B$ is prime to $J$;
(9) becomes $v_0-D_0>0.5145m$, the residual is at most $2^{0.0408T}$,
and $dD_0/T>0.5849\cdot0.5145-0.0408>0.260$.

A combination $bw-Gv$ of rows with $J\mid Q$ has it, and so does a
quotient by $AX-B$, by Gauss's lemma. For $Q=JU$ of degree at most
$e$, $(3^d)^{700}J(x)=(3^d-2^d)^{700}$ and $(3^d)^{e-700}U(x)$ is an
integer. ∎

So at a relation step that uses the coordinate $Q$, the gcd in
$\kappa$ is divisible by $(3^d-2^d)^{700}$, a number of about
$0.001585\,T$ bits. By pinning, $|a|$ can be as large as
$3^{dh}x^MC(1+\|F\|_1)/((1-x)(Z+F(x)))$, which allows between
$0.18T$ and $0.41T$ bits over the rectangle. The factor does not
bound $\kappa$.

## 8. The index of the pinned lattice

Fix integers $0\le h<M$ with $dM\le T$ and an integer $Z$ with
$v_2(Z+F(x))\ge dM$. Let $\Lambda$ be the lattice of all pairs
$(P,Q)$ with $Q\in\mathbb Z[X]$ of degree at most $h$,
$P=[QF]_{\le h}$, contact at least $M$ and $P(x)=-ZQ(x)$, with no
bound on the coefficients. The values $A^hQ(x)$ on $\Lambda$ form a
group $H_{M,h}\mathbb Z$ with $H_{M,h}\ge0$.

**The carries.** Put $Z_0=Z$ and $Z_{i+1}=A(Z_i+C_i)/B$. Then
$Z_i+\sum_{j\ge0}C_{i+j}x^j=(Z+F(x))/x^i$, so $Z_i$ is an integer for
$0\le i\le M$.

**Proposition 7 (clause (f)).** Let $S$ be the integer matrix with
entries $S_{u,j}=C_{u+j}$, $0\le u<M-h$, $1\le j\le h$, and let
$\mathcal C=\mathbb Z^{M-h}/S\mathbb Z^h$. Put $L_u=Z_u+C_u$ and
$R_u=Z_{u+h+1}$. If the class of $L$ or of $R$ has infinite order in
$\mathcal C$, then $H_{M,h}=0$. Otherwise

$$
H_{M,h}=\operatorname{lcm}\bigl(\operatorname{ord}_{\mathcal C}[L],\ \operatorname{ord}_{\mathcal C}[R]\bigr).
$$

Moreover $H_{M,h+1}$ divides $H_{M,h}$ for $h+1<M$.

*Proof.* Write $Q=\sum q_iX^i$, $w_i=\sum_{j\le i}q_jB^jA^{i-j}$,
$F_u=\sum_jC_{u+j}X^j$ and $P_u=[QF_u]_{\le h}$. Expanding,

$$
A^h(P_u+Z_uQ)(x)=L_uw_h+\sum_{j=1}^hB^jC_{u+j}w_{h-j}, \tag{10}
$$

and, from $F_u=C_u+XF_{u+1}$ and $Z_u=xZ_{u+1}-C_u$,

$$
(P_u+Z_uQ)(x)=x\,(P_{u+1}+Z_{u+1}Q)(x)-x^{h+1}[X^{h+u+1}]QF .
$$

So the left sides of (10) vanish for all $0\le u<M-h$ exactly when
$(P,Q)$ is pinned and has contact at least $M$. The map from $(q_i)$
to $(w_i)$ is triangular with diagonal $B^i$, so over $\mathbb Z[1/2]$
the values $w_h=A^hQ(x)$ on $\Lambda$ are the $t$ with $tL$ in the
column lattice of $S$: the odd part of $H_{M,h}$ is the odd part of
the order of $[L]$, and $H_{M,h}=0$ exactly when that order is
infinite.

Put $t_j=\sum_{i\ge j}q_iB^{i-j}A^{h-i}$, so $t_0=w_h$ and
$A^jw_{h-j}=t_0-B^{h+1-j}t_{h+1-j}$. Substituting in (10) and using
$Z_u+\sum_{j=0}^hC_{u+j}x^j=x^{h+1}Z_{u+h+1}$ gives

$$
t_0Z_{u+h+1}=\sum_{j=1}^hA^jC_{u+h+1-j}\,t_j .
$$

The map from $(q_i)$ to $(t_j)$ is triangular with diagonal $A^{h-j}$,
so the part of $H_{M,h}$ prime to 3 is that of the order of $[R]$.
The same identity multiplied by $A^{h+1}$ is
$A^{h+1}[L]=B^{h+1}[R]$ in $\mathcal C$. So the two orders agree at
the primes other than 2 and 3, the order of $[R]$ has the larger
power of 2 and the order of $[L]$ the larger power of 3.

For the last statement, a member of $\Lambda$ at $h$ with value $a$
and its product by $X$ are members at $h+1$ with values $Aa$ and
$Ba$, and $\gcd(A,B)=1$. ∎

**What it gives.** $H_{M,L}$ divides the value $A^hQ(x)$ of every
pinned pair of contact at least $M$ and degree $h\le L$. So if
$H_{M,L}>0$ and

$$
H_{M,L}\ \ge\ \frac{2A^{L-1}x^M\,C\,[2(m+2)]^{2m}\,(1+\|F\|_1)}{(1-x)(Z+F(x))}, \tag{11}
$$

then every relation step of a centred descent from rows of height $C$
has $\kappa\le A$: both values are at most $AH_{M,L}/2$ in absolute
value by pinning, and their gcd is at least $H_{M,L}$. Inequality (11)
is not proved for any word.

**With the guard.** Write $JF=G_{<700}+X^{700}G$ with
$\deg G_{<700}<700$ and $Z'=(ZJ(x)+G_{<700}(x))/x^{700}$, an integer.
The map $(P,JU)\mapsto((P-UG_{<700})/X^{700},U)$ is a bijection from
the pinned pairs for $(F,Z)$ of degree at most $h$ and contact at
least $M$ with $J\mid Q$ onto the pinned pairs for $(G,Z')$ of degree
at most $h-700$ and contact at least $M-700$. So the values
$A^hQ(x)$ on the former form $(3^d-2^d)^{700}H'\mathbb Z$, with $H'$
the index of Proposition 7 for $(G,Z')$, whose coefficients are the
700th differences of the $C_i$.

## 9. A ternary factor when the even letters are few

Let $T\to\infty$ along clocks with $s\log(s+2)=o(T)$, and let $n$
follow the word with $b=b(n)\le T/(1000m)$, in rectangle I.

**Proposition 8 (clause (g)).** There are a suffix of the word, of
length $t\ge T-3b$, started by an integer $n'$ of at most $2b$ bits,
and an integer $d$ with $0.999t/m\le d\le t/m$, such that the
construction of sections 1 to 5 and 7 holds for the suffix with this
$d$, the ordinals $a_j$ shifted by a constant, and
$\deg F\le\lceil1000m/999\rceil+1$; and such that every pinned row of
a descent as in Proposition 6, of degree at most $e$, has

$$
(3^d)^eQ(x)\ \in\ (3^d-2^d)^{700}\,3^{g-K}\,\mathbb Z,\qquad
g=\Bigl\lfloor\frac t{10000m^2(s+1)}\Bigr\rfloor,\quad K=1+\lfloor\log_3\max(1,s)\rfloor .
$$

*Proof.* *The suffix.* From a start of $b'$ bits, the first odd run
and the even run after it take at most $3b'$ letters and end at an odd
number of at most $2b'$ bits. Let $z_1,z_2$ be the numbers after the
first and the second even run of $n$, and $a_2,e_2$ the lengths of the
runs between them. Then
$2^{e_2}(z_2+1)=3^{a_2}(z_1+1)/2^{a_2}+2^{e_2}-1$ and
$v_3(2^{e_2}-1)\le K$ since $e_2\le s$. So $v_3(z_1+1)\le K$ or
$v_3(z_2+1)\le K$. Take for $n'$ the start $n$ or $z_1$, so that the
first even run of $n'$ ends at a $z$ with $v_3(z+1)\le K$. Let $a$ and
$e$ be the lengths of its first odd and even runs.

*The cell length.* Exclude an integer $d$ of the interval if some
multiple $\lambda d$, $\lambda\ge1$, lies in $[a_j-a,\,a_j-a+g-1]$ for
an even letter with $a_j>a$. There are at most $2m$ values of
$\lambda$, at most $s$ values of $a_j$, and at most $g+1$ values of
$d$ for each, so at most $2ms(g+1)\le4t/(10000m)$ are excluded, fewer
than the $t/(1000m)-1$ available. Put $\sigma=d-1-a$ and write
$a_j+\sigma=dl_j+r_j$. The first $e$ even letters have $l_j=0$ and
$r_j=d-1$; every later one has $l_j\ge1$ and $r_j\le d-1-g$. With
$Z=3^d(2/3)^\sigma(n'+1)=2^\sigma3^{a+1}(n'+1)$, (4) holds with $t$ in
place of $T$.

*The factor.* Now $C_0=3\cdot2^{d-1}(2^e-1)$,
$F-C_0\in3^{g+1}\mathbb Z[X]$ and
$Z+C_0=3\cdot2^{d-1+e}(z+1)$. A row has
$P-C_0Q=[Q(F-C_0)]_{\le k}\in3^{g+1}\mathbb Z[X]$, and combinations
and quotients by $AX-B$ keep this. For a pinned pair of degree at
most $e$, $(P-C_0Q)(x)=-(Z+C_0)Q(x)$, so
$3^{g+1}\mid(Z+C_0)(3^d)^eQ(x)$ and $v_3(Z+C_0)\le1+K$.

*The constants.* The estimates of sections 2 to 5 and 7 use the mass
(3) of $F$, the bound on $Z$ and the ratio $md/t\ge0.999$. With these
the two bounds of section 3 are above $0.0414$ and $0.094$, against
$0.041213$ and $0.088607$, and the bound of section 4 is above
$0.259$, against $0.2515$. ∎

The factor $3^{g-K}$ has about $t/(4.9\cdot10^{15}(s+1))$ ternary
digits. It is prime to the factor of section 7.

## 10. Controls

- **Without the line, the bound on $\kappa$ is false.** For the word
  with one even letter at the position $\ell d$, $F=AX^\ell$. With
  $h=k_M$, $\ell=M-h+1$ and $j=h-\ell$ at the first order of rectangle
  II or III, the pairs $X^j(F,1)$ and $(F,1)+(AX-B)(0,X^{M-\ell})$ are
  rows, their determinant has one root at $x$, and the step has
  $\kappa=B^j+A^j$. Their common slope is $F(x)>0$, so the hypothesis
  of clause (b) fails for this word.
- **A general series.** For series that are not polynomials of words,
  rows with a simple root can have a quotient forced to be large:
  [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|the page on image indexes and root descent gives rows of height $D+x+2$ in which every admissible $b$ is divisible by $D^p-x^p$]].
  That series has a negative coefficient and its rows lie on a line of
  slope $+1$.
- **2-adic and rational followers.** A 2-adic integer with the word
  satisfies (4) and gives no bound on $Z$, so Lemma 2 gives nothing.
  For a rational follower a denominator must be cleared in (7).
- **The start $-1$** has $Z=F=0$ on the word of odd letters, and the
  negative cycles through $-5$ and $-17$ have even densities $1/3$
  and $4/11$: none meets the hypotheses.
