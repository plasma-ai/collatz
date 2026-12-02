---
name: theory/g1_tower/L13539_alternating_ramp_exclusion/_proof
desc: |
  The phase identity of the alternating ramp, a unique least term in the
  tail expansion of a mixed-grid determinant, a common power of the
  variable from column differences, and a height count: the valuation
  exceeds the height by a positive multiple of the cube of the size.
tags: []
sources: []
created: 2026-12-02T10:31:27Z
updated: 2026-12-02T10:54:37Z
---

# theory/g1_tower/L13539_alternating_ramp_exclusion/_proof

[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|..]]

***

All valuations are 2-adic. Write $\eta_j=j\bmod2$, $\alpha=\log_23$,
$q=3/2$ and $t=2/3$. The parameter $\epsilon\in\{0,1\}$ is 1 for the
tape of the claim; $\epsilon=0$ gives the arithmetic ramp $4j+5$ and is
kept as a control. Put

$$
d_j=4j+5+\epsilon\eta_j,\qquad
p_j=\sum_{a=1}^jd_a=2j^2+7j+\epsilon\lceil j/2\rceil .
$$

## 1. The bank and the determinant

**The series.** At the start of run $j$ write $x_j=2^{d_j}M_j-1$. After
$d_j$ odd steps the value is $3^{d_j}M_j-1$, and after the even step it
is $(3^{d_j}M_j-1)/2=2^{d_{j+1}}M_{j+1}-1$. So

$$
2^{d_{j+1}+1}M_{j+1}=3^{d_j}M_j+1 .
$$

Solving backwards from $M_j$, the coefficient of $M_j$ in $M_0$ is
$2^{p_j+j}/3^{5+p_{j-1}}$, whose valuation tends to infinity. So the
2-adic integer $32\rho-1$ with the parity word of the claim has

$$
f:=-243\rho=\sum_{a\ge0}2^at^{p_a}\quad\text{in }\mathbb Q_2. \tag{1}
$$

For $\epsilon=1$, the terms with $a=2k$ and $a=2k+1$ are
$6^kh^{k^2+2k}$ and $(8/9)6^kh^{k^2+3k+1}$ with $h=(2/3)^8=256/6561$,
because $p_{2k}=8k^2+15k$ and $p_{2k+1}=8k^2+23k+10$. So $9f=F(h)$ for
the series $F$ of clause (d).

**The phase identity.** For $s,r\ge0$,

$$
p_{s+r}-p_s-p_r=4sr-\epsilon\eta_s\eta_r, \tag{2}
$$

since $\lceil(s+r)/2\rceil-\lceil s/2\rceil-\lceil r/2\rceil$ is $-1$
when $s$ and $r$ are both odd and 0 otherwise.

**The determinant.** With indeterminates $U,X$ and $s\ge0$,

$$
W_s(U,X)=U^{p_s}X-\sum_{a=0}^s2^aU^{p_s-p_a},\qquad
Z_n(U,X)=\det\bigl[W_{i+2j}(U,X)\bigr]_{0\le i,j<n}.
$$

These are polynomials with integer coefficients. The grid $i+2j$ is
that of
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335]]
with column spacing two in place of three.

## 2. The exact valuation and the minors

Put $Y(X)_{ij}=2^{-(i+2j)}W_{i+2j}(q,X)$. By (1),
$W_s(q,f)=q^{p_s}\sum_{a>s}2^at^{p_a}=\sum_{r\ge1}2^{s+r}t^{p_{s+r}-p_s}$.
With (2) at $s=i+2j$, where $\eta_s=\eta_i$,

$$
Y(f)_{ij}=\sum_{r\ge1}\bigl(2^rt^{p_r}\bigr)\,
t^{4ir-\epsilon\eta_i\eta_r}\,\bigl(t^{8r}\bigr)^j. \tag{3}
$$

So $Y(f)=G\,D\,K^{\mathsf T}$ with rows of $G$ and $K$ indexed by
$i$ and $j$, columns by the *level* $r\ge1$,
$G_{ir}=t^{e(i,r)}$, $e(i,r)=4ir-\epsilon\eta_i\eta_r$,
$K_{jr}=t^{8jr}$, and $D$ diagonal with the *weights* $2^rt^{p_r}$, of
valuation $r+p_r$. All exponents are nonnegative.

**One least term in each factor.** For $i'>i$ and $r'>r$,

$$
e(i',r')+e(i,r)-e(i',r)-e(i,r')
=4(i'-i)(r'-r)-\epsilon(\eta_{i'}-\eta_i)(\eta_{r'}-\eta_r)\ge3 .
$$

So among the terms $\pm t^{\sum_ae(i_a,r_{\sigma(a)})}$ of a minor of
$G$ with rows $i_1<\cdots<i_m$ and levels $r_1<\cdots<r_m$, the one
that pairs the rows with the levels in reverse order has an exponent
strictly below every other: any other permutation has two rows in
increasing order paired with levels in increasing order, and exchanging
them lowers the exponent by at least 3. Since $v_2(t)=1$, the minor has
valuation exactly $\sum_ae(i_a,r_{m+1-a})$. The same holds for $K$ with
the exponent $8jr$.

**One least set of levels.** By the Cauchy–Binet formula, a minor of
$Y(f)$ of size $m$ is the sum, over the sets $r_1<\cdots<r_m$ of
levels, of the product of the weights and the two minors of $G$ and
$K$. The sum converges, because the weights tend to 0. Both exponents
are nondecreasing in each index: $e(i+1,r)-e(i,r)\ge4r-1$ and
$e(i,r+1)-e(i,r)\ge4i-\eta_i\ge0$. The valuations $r+p_r$ of the weights
increase strictly. So the term of the set $\{1,\ldots,m\}$ has a
valuation strictly below that of every other set, and for rows and
columns $0,\ldots,m-1$ the minor has valuation exactly

$$
R_m=\sum_{r=1}^m\bigl(r+p_r+12(m-r)r-\epsilon\eta_{m-r}\eta_r\bigr)
=\sum_{r=1}^m(r+p_r)+2(m^3-m)-\epsilon u_m, \tag{4}
$$

where $u_m=m/2$ for even $m$ and $u_m=0$ for odd $m$: the level $r$ is
paired with the row $m-r$ and the column $m-r$. Put $R_0=0$. In
particular $\det Y(f)\ne0$, with valuation $R_n$. A minor of size $m$
with other rows and columns has valuation at least $R_m$, because its
row and column indices dominate $0,\ldots,m-1$ in order and the
exponents are nondecreasing.

Restoring the powers of 2 taken from the rows and columns,

$$
v_2\bigl(Z_n(q,f)\bigr)=R_n+H_n,\qquad H_n=3n(n-1)/2 . \tag{5}
$$

## 3. A common power of U

Let $S$ denote the backward shift $s\mapsto s-2$, which takes the
entry of column $j$ to the entry of column $j-1$ in the same row. In
column $j$ put $m=\lfloor j/2\rfloor$ and replace each entry $W_s$,
$s=i+2j$, by

$$
\Phi_m(S)W_s,\qquad \Phi_m(S)=\prod_{r=0}^{m-1}\bigl(1-4U^{8r}S\bigr).
$$

Each new column is the old one plus a combination of earlier original
columns with coefficients in $\mathbb Z[U]$. The determinant is
unchanged.

For $b\ge m$, split off the last $m$ terms of $W_b$:

$$
W_b=U^{p_b-p_{b-m}}W_{b-m}-\sum_{r=0}^{m-1}2^{b-r}U^{p_b-p_{b-r}}. \tag{6}
$$

By (2), $p_b-p_{b-r}=p_r+4(b-r)r-\epsilon\eta_{b-r}\eta_r$, so for
fixed $r$ the summand of (6) at $b$ is $4U^{8r}$ times the summand at
$b-2$, and the factor $1-4U^{8r}S$ of $\Phi_m$ annihilates it. The
indices needed are valid: $s-2m\ge m$, since $s\ge2j\ge3m$.

The coefficient of $S^a$ in $\Phi_m$ is divisible by $U^{8\binom a2}$, and
$p_b-p_{b-m}\ge4mb-2m^2+7m$. So in $\Phi_m(S)W_s$ the term from
$b=s-2a$, $0\le a\le m$, is divisible by $U$ to the exponent

$$
8\binom a2+4m(s-2a)-2m^2+7m
=4ms-6m^2+4(a-m)^2+7m-4a\ \ge\ 8mj-6m^2 .
$$

Hence, coefficient by coefficient in $\mathbb Z[U,X]$,

$$
U^{Q_n}\mid Z_n(U,X),\qquad
Q_n=\sum_{j=0}^{n-1}\Bigl(8j\lfloor j/2\rfloor-6\lfloor j/2\rfloor^2\Bigr). \tag{7}
$$

The $j$-th summand is $(5/2)j^2-\eta_jj-(3/2)\eta_j$.

## 4. The height and the irrationality

**Degrees.** A term of the determinant has $U$-degree
$\sum_ip_{i+2\pi(i)}$, which is largest at $\pi(i)=i$ because the first
differences of $p_s$ increase. So $\deg_UZ_n\le E_n=\sum_{i=0}^{n-1}p_{3i}$.
The degree in $X$ is at most $n$.

**The integer polynomial.** By (7),

$$
P_n(X)=2^{E_n}3^{-Q_n}Z_n(3/2,X)=2^{E_n-Q_n}\bigl(U^{-Q_n}Z_n\bigr)(3/2,X) \tag{8}
$$

has integer coefficients, and by (5)

$$
v_2\bigl(P_n(f)\bigr)=V_n:=E_n+H_n+R_n .
$$

**Its size.** Let $\|\cdot\|_1$ be the sum of the absolute values of
the coefficients in $X$. Since $p_a\ge9a$ and $2t^9<1/2$,

$$
\|W_s(q,X)\|_1=q^{p_s}\Bigl(1+\sum_{a=0}^s2^at^{p_a}\Bigr)<3q^{p_s},
$$

so $\|Z_n(q,X)\|_1\le n!\,3^nq^{E_n}$ and
$\log_2\|P_n\|_1\le\log_2n!+\alpha(n+E_n-Q_n)$. Therefore

$$
V_n-\log_2\|P_n\|_1\ \ge\ R_n+H_n-(\alpha-1)E_n+\alpha Q_n-\log_2n!-n\alpha . \tag{9}
$$

**Three bounds, for every $n\ge1$.**

- $R_n\ge(8/3)n^3$: by (4), $r+p_r\ge2r^2+8r$ and $u_n\le n/2$, so
  $R_n\ge(2/3)n^3+5n^2+(13/3)n+2n^3-2n-n/2$.
- $E_n\le6n^3+3n^2$: $p_{3i}\le18i^2+24i$, whose sum is
  $6n^3+3n^2-9n$.
- $Q_n\ge(5/6)n^3-3n^2$: the summand is at least $(5/2)j^2-j-3/2$,
  whose sum is $(5/6)n^3-(7/4)n^2-(7/12)n$.

With $\log_2n!\le n^2$ and $H_n\ge0$, (9) gives

$$
V_n-\log_2\|P_n\|_1\ \ge\ \delta n^3-10n^2,\qquad
\delta=\frac{52-31\alpha}6=0.4777\ldots>\frac25, \tag{10}
$$

the last because $3^5<2^8$. The terms in $n^2$ and $n$ of (9) sum to at
least $-(6\alpha-2)n^2-\alpha n\ge-10n^2$.

**Irrationality.** Suppose $f=a/b$ in lowest terms. Then $b$ is odd,
because $f$ is a 2-adic integer by (1). The number $b^nP_n(a/b)$ is an
ordinary integer, of valuation $V_n$, hence not zero. So

$$
2^{V_n}\le|b^nP_n(a/b)|\le\max(|a|,|b|)^n\,\|P_n\|_1 . \tag{11}
$$

By (10), $n\log_2\max(|a|,|b|)\ge\delta n^3-10n^2$ for every $n$, which
is false for large $n$. So $f$ and $\rho$ are irrational. The sign of
$a$ is not used. This is clause (a), and with $9f=F(h)$ it gives clause
(d): if $P(h)$ and $Q(h)$ are rational and not both zero, then
$P(h)-Q(h)F(h)\ne0$.

## 5. A finite prefix

**Stability of the valuation.** Fix $X\in\mathbb Q_2$, write
$\Delta=X-f$ and $u=3(n-1)$, the largest index of the grid. An entry of
$Y(X)-Y(f)$ is $2^{-s}q^{p_s}\Delta$ with $s\le u$, of valuation at
least $v_2(\Delta)-u-p_u$. An entry of $Y(f)^{-1}$ is a minor of size
$n-1$ over the determinant, of valuation at least $R_{n-1}-R_n$ by
section 2. So

$$
v_2(\Delta)>u+p_u+R_n-R_{n-1}\quad\Longrightarrow\quad
v_2\bigl(P_n(X)\bigr)=V_n . \tag{12}
$$

Indeed $Y(f)^{-1}(Y(X)-Y(f))$ then has every entry in $2\mathbb Z_2$,
so $Y(f)^{-1}Y(X)$ has an odd determinant.

For $n\ge1$: $u+p_u\le2u^2+9u\le18n^2$, and by (4)

$$
R_n-R_{n-1}\le n+p_n+6n(n-1)+(n-1)/2\le12n^2 .
$$

**The prefix.** Let $x=32M-1>0$ have a parity word that begins with the
first $k\ge2$ runs, each followed by its even step. These are
$N=5+p_{k-1}+k$ prescribed steps, and they fix $x$ modulo $2^N$. The
2-adic integer $32\rho-1$ has the same first $N$ letters. So
$v_2(M-\rho)\ge N-5$, and $X=-243M$ has

$$
v_2(X-f)\ge p_{k-1}+k\ge2k^2 . \tag{13}
$$

If $k\ge4n$ this exceeds $30n^2$, and (12) applies:
$P_n(-243M)$ is an ordinary integer of valuation $V_n$. As in (11),
$2^{V_n}\le(243M)^n\|P_n\|_1$, and by (10)

$$
\log_2(243M)\ \ge\ \delta n^2-10n . \tag{14}
$$

**The constants.** Take $n=\lfloor k/4\rfloor$. For $n\ge64$,
$\delta n^2-10n>n^2/5$, so $\log_2M>n^2/5-8\ge n^2/6$; and $k<5n$, so
$x$ has more than $k^2/150$ bits. For $k<256$ the bound
$k^2/65536<1$ is trivial. This is the first part of clause (b). Since
$n/k\to1/4$, (14) gives
$\liminf b(x_k)/k^2\ge\delta/16=(52-31\alpha)/96$. An integer with the
whole word would violate the bound for large $k$.

## 6. Controls

- **The 2-adic integer with the word.** Sections 1 to 3 and display (10)
  hold at its bank. Displays (11) and (14) need an ordinary integer,
  with a real absolute value.
- **Rational numbers with odd denominator, of either sign.** Excluded
  by (11), for this word.
- **Constant run lengths.** With $p_j=dj$ the cross difference in (2)
  is 0, the matrix of (3) has rank one, and $Y(f)$ is singular for
  $n>1$. So the argument says nothing about periodic words, whose
  banks are rational.
- **A series without the phase identity.** Display (3) uses (2) for the
  exponents of the tape's own coefficients $2^at^{p_a}$. For a series
  with the same order of contact and other coefficients there is no
  factorization $G\,D\,K^{\mathsf T}$ and no formula (4). The control
  series of
  [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444]],
  whose value at $h$ is the integer $-2187$, is such a series.
- **The arithmetic ramp.** With $\epsilon=0$ every step holds, and the
  argument recovers the exclusion of the ramp $4j+5$.

## 7. Every slope

Let $c\ge1$ and $d\ge1$ be integers and take the run lengths
$d_j=cj+d+\eta_j$. This section proves clause (e). Sections 1 to 5 are
the case $c=4$, $d=5$, with constants of their own. Now

$$
p_j=c\,\frac{j(j+1)}2+dj+\lceil j/2\rceil,\qquad
f:=-3^d\rho=\sum_{a\ge0}2^at^{p_a},\qquad
p_{s+r}-p_s-p_r=csr-\eta_s\eta_r ,
$$

and $W_s$, $Z_n$ and $Y$ are defined as before. Write (2'), (3'), and so
on for the displays of the earlier sections with these phases.

**The factorization.** As in (3),
$Y(f)_{ij}=\sum_{r\ge1}(2^rt^{p_r})\,t^{e(i,r)}\,(t^{2cr})^j$ with
$e(i,r)=cir-\eta_i\eta_r$. The exponents are nondecreasing in each
index, and the exponent $2cjr$ of the columns has exchange differences
at least $2c$. For the rows, with $i'>i$ and $r'>r$,

$$
e(i',r')+e(i,r)-e(i',r)-e(i,r')=c(i'-i)(r'-r)-(\eta_{i'}-\eta_i)(\eta_{r'}-\eta_r)\ \ge\ c-1 .
$$

**The least term, for $c\ge2$.** The difference is positive, and
section 2 applies word for word: for every $n$,

$$
v_2\bigl(\det Y(f)\bigr)=R_n:=\sum_{r=1}^n(r+p_r)+\frac c2(n^3-n)-u_n, \tag{15}
$$

every minor of size $m$ has valuation at least $R_m$, and
$v_2(Z_n(q,f))=R_n+H_n$.

**The least term, for $c=1$ and $n$ even.** The difference can be 0,
so a minor can have several least terms. Two facts remain.

- *Lower bounds.* The difference is never negative, so the reverse
  assignment is a least term of every minor of $G$, and every minor of
  $Y(f)$ of size $m$ has valuation at least $R_m$.
- *One least term in the determinant when $n$ is even.* Take the rows
  $0,\ldots,n-1$ and the levels $1,\ldots,n$, and a bijection $\sigma$
  from rows to levels. For $1\le a\le n-1$ and $2\le b\le n$ put
  $N_\sigma(a,b)=\#\{i\ge a:\sigma(i)\ge b\}$ and
  $\Delta(a,b)=e(a,b)-e(a,b-1)-e(a-1,b)+e(a-1,b-1)$. Summing
  differences,

  $$
  \sum_ie(i,\sigma(i))=\text{a constant}+\sum_{a=1}^{n-1}\sum_{b=2}^n\Delta(a,b)\,N_\sigma(a,b),
  $$

  where the constant does not depend on $\sigma$. Here
  $\Delta(a,b)=1-(\eta_a-\eta_{a-1})(\eta_b-\eta_{b-1})$ is 0 when
  $a\equiv b\pmod2$ and 2 otherwise. The reverse assignment
  $\sigma_0(i)=n-i$ has $N_{\sigma_0}(a,b)=\max(0,n-a-b+1)$, the
  least possible value at every cell. Let $\sigma\ne\sigma_0$, and
  suppose $N_\sigma=N_{\sigma_0}$ at every cell with
  $a\not\equiv b$. Some cell has $N_\sigma>N_{\sigma_0}$; it has
  $a\equiv b$, and its neighbours $(a\pm1,b)$ are cells of the other
  parity or lie on the border, where the two counts agree. Since
  $N_\sigma(a,b)-N_\sigma(a+1,b)$ is 1 or 0 as $\sigma(a)\ge b$ or
  not, the neighbour $(a+1,b)$ gives $n-a<b$ and the neighbour
  $(a-1,b)$ gives $b\le n-a+1$. So $a+b=n+1$, and $a\equiv b$ makes
  $n$ odd. Hence for
  even $n$ the reverse assignment is the only least term, by a margin
  of 2, and (15) holds with $c=1$.

**Odd sizes at slope 1.** The same count finds every least term when
$n$ is odd. The proof of clause (e) does not use it. Let $\sigma$ have
the least cost and put $D=N_\sigma-N_{\sigma_0}\ge0$. By the argument
above, $D$ vanishes outside the cells $(a,n-a+1)$ with $1\le a\le n-1$,
and it is 0 or 1 there; write $\chi_a$ for that value, and
$\chi_0=\chi_n=0$. Since $N_\sigma(i,b)-N_\sigma(i+1,b)$ is 1 or 0 as
$\sigma(i)\ge b$ or not, row $i$ has $\sigma(i)\ge b$ for
$b\le n-i-1$, then exactly when $\chi_{i+1}=0$ at $b=n-i$, then
exactly when $\chi_i=1$ at $b=n-i+1$, and not beyond. So $\chi_i$ and
$\chi_{i+1}$ are not both 1, and

$$
\sigma(i)=n-i+\chi_i-\chi_{i+1}.
$$

The set $A=\{a:\chi_a=1\}$ has no two consecutive members, and
$\sigma$ is $\sigma_0$ with the values of the rows $a-1$ and $a$
exchanged for each $a\in A$: a set of disjoint adjacent transpositions.
Conversely, for each such set the difference $D$ is 1 on the cells
$(a,n-a+1)$, $a\in A$, and 0 elsewhere; these cells have $a\equiv b$
because $n$ is odd, so the cost is the least one. Every term of the
determinant of $G$ on these rows and levels is a sign times a power of
$t$, so the least terms add up to $\pm s_n$ times one power of $t$,
where $s_n=\sum_A(-1)^{|A|}$. Leaving the last row alone or exchanging
it with the row before gives $s_n=s_{n-1}-s_{n-2}$ with $s_0=s_1=1$:
the values $1,0,-1,-1,0,1$ for $n=1,\ldots,6$, with period 6. So for
odd $n\equiv1,3\pmod6$ the coefficient is $\pm1$ and (15) holds, and
for $n\equiv5\pmod6$ the least terms cancel and the valuation is
greater than the value in (15). The evidence lists the least
assignments for $n\le7$, and finds that (15) fails at $n=5$ and
$n=11$ and holds at $n=3,7,9$.

**The common power of $U$.** The summand of (6') at $b$ is
$4U^{2cr}$ times the summand at $b-2$, so the operator is
$\Phi_m(S)=\prod_{r<m}(1-4U^{2cr}S)$, and the coefficient of $S^a$ is
divisible by $U^{2c\binom a2}$. Also
$p_b-p_{b-m}\ge cmb-cm(m-1)/2+dm$. With $x=m-a$, the exponent of $U$
in the term from $b=s-2a$ is at least

$$
2c\binom a2+cm(s-2a)-\frac{cm(m-1)}2+dm
=cms-\frac{cm(3m+1)}2+dm+c(x^2+x)\ \ge\ 2cmj-\frac{cm(3m+1)}2+dm .
$$

So $U^{Q_n}$ divides $Z_n$ with

$$
Q_n=\sum_{j=0}^{n-1}q_j,\qquad
q_j=2cmj-\frac{cm(3m+1)}2+dm,\quad m=\lfloor j/2\rfloor . \tag{16}
$$

For even $j$, $q_j=(5c/8)j^2+(d/2-c/4)j$; for odd $j$,
$q_j=c(5j^2-4j-1)/8+d(j-1)/2$, and the second expression is a lower
bound for every $j$. Summing it,

$$
Q_n\ \ge\ \frac{5c}{24}n^3-\frac{9c}{16}n^2-\frac{3d}4n .
$$

**The height.** The first differences $d_s$ of $p_s$ do not decrease,
so $\deg_UZ_n\le E_n=\sum_{i<n}p_{3i}$, and
$P_n=2^{E_n}3^{-Q_n}Z_n(3/2,X)$ has integer coefficients. From
$p_{3i}\le(9c/2)i^2+(3c/2+3d+3/2)i+1/2$,

$$
E_n\ \le\ \frac{3c}2n^3+\Bigl(\frac{3d}2+\frac34\Bigr)n^2 .
$$

Since $p_a\ge2a$, $\|W_s(q,X)\|_1<10\,q^{p_s}$, so
$\log_2\|P_n\|_1\le\log_2n!+n\log_210+\alpha(E_n-Q_n)$. And by (15),
with $p_r\ge(c/2)r^2$,

$$
R_n\ \ge\ \frac{2c}3n^3-\frac{c+1}2n .
$$

Together, with $\log_2n!\le n^2$, $\log_210<4$ and $H_n\ge0$,

$$
V_n-\log_2\|P_n\|_1\ \ge\ \delta_cn^3-C_2n^2-C_1n,\qquad
\delta_c=\frac c{24}(52-31\alpha), \tag{17}
$$

with $C_2=(\alpha-1)(3d/2+3/4)+(9c/16)\alpha+1$ and
$C_1=(c+1)/2+(3d/4)\alpha+4$. Here $V_n=E_n+H_n+R_n$ is the exact
valuation of $P_n(f)$, for every $n$ when $c\ge2$ and for even $n$
when $c=1$.

**Irrationality.** As in (11): if $f=a/b$, then
$n\log_2\max(|a|,|b|)\ge\delta_cn^3-C_2n^2-C_1n$ for every admissible
$n$, which is false for large $n$.

**A finite prefix.** The stability (12) holds with the same proof,
because it uses only the lower bound for the minors of size $n-1$.
With $u=3(n-1)$,

$$
u+p_u+R_n-R_{n-1}\ \le\ \frac{13c}2n^2+(2c+4d+9)n ,
$$

from $u+p_u\le(9c/2)n^2+3(c/2+d+2)n$ and
$R_n-R_{n-1}\le n+p_n+(3c/2)n^2+n/2\le2cn^2+(c/2+d+5/2)n$. A positive
integer $x=2^dM-1$ whose word begins with the first $k$ runs, each
with its even step, has $v_2(-3^dM-f)\ge p_{k-1}+k\ge(c/2)(k-1)k$. For
$k\ge4n$ this is at least $8cn^2-2cn$, which exceeds the bound above
once $n\ge3d+9$. Then $P_n(-3^dM)$ is an ordinary integer of valuation
$V_n$, and by (17)

$$
\log_2(3^dM)\ \ge\ \delta_cn^2-C_2n-C_1 \qquad(n\ge3d+9,\ k\ge4n,\ n\text{ even if }c=1).
$$

Taking for $n$ the largest admissible integer at most $k/4$ gives
$\liminf b(x_k)/k^2\ge\delta_c/16=(c/384)(52-31\alpha)$, because
$b(x)\ge\log_2(x+1)=\log_2(3^dM)-d(\alpha-1)$. The first $k$ runs with
their even steps, the one after run $k-1$ included, are

$$
N_k=\sum_{j<k}(d_j+1)=\frac c2k(k-1)+(d+1)k+\lfloor k/2\rfloor
$$

letters. So $N_k/k^2\to c/2$ and
$\liminf b(x_k)/N_k\ge(52-31\alpha)/192=0.0149\ldots$ bits for each
step, at every slope.
