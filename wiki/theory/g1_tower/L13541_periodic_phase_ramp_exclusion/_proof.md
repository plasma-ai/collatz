---
name: theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_proof
desc: |
  A column factor from the period, a unique least term in the tail
  expansion of the determinant on the grid i + hj, a common power of
  the variable from a product of column operators, a height count with
  explicit lower-order terms, the transport of a finite prefix through
  arbitrary initial bits, and the same determinant on a window in the
  middle of a word.
tags: []
sources: []
created: 2026-12-02T13:20:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_proof

[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|..]]

***

All valuations are 2-adic. Write $\alpha=\log_23$, $q=3/2$ and
$t=2/3$. Throughout, $b_0=0$, $b_a\in\{0,1\}$,

$$
d_j=4j+5+b_j,\qquad B(s)=\sum_{a=1}^sb_a,\qquad
p_s=\sum_{a=1}^sd_a=2s^2+7s+B(s).
$$

Sections 1 to 5 assume that the bits have period $h\in\{1,2,3\}$ on
the indices $a\ge1$: $b_{a+h}=b_a$ for $a\ge1$. Where a step needs
only that the bits are binary, it says so.

## 1. The bank and the determinant

**The series.** At the start of run $j$ write $x_j=2^{d_j}M_j-1$. After
$d_j$ odd steps the value is $3^{d_j}M_j-1$, and after the even step it
is $(3^{d_j}M_j-1)/2=2^{d_{j+1}}M_{j+1}-1$. So
$2^{d_{j+1}+1}M_{j+1}=3^{d_j}M_j+1$. Solving backwards from $M_j$, the
coefficient of $M_j$ in $M_0$ is $2^{p_j+j}/3^{5+p_{j-1}}$, whose
valuation tends to infinity. So the 2-adic integer $x$ with the parity
word of the claim is $x=32M_0-1$ with

$$
f:=-243M_0=\sum_{a\ge0}2^at^{p_a}\quad\text{in }\mathbb Q_2. \tag{1}
$$

For any 2-adic integer $x$ write $X=-243(x+1)/32$. A parity word of
length $N$ fixes its 2-adic integer modulo $2^N$, and the first $k$
runs with their even steps are $5+p_{k-1}+k$ letters. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) So if $x$ has
the first $k$ runs of the word, each with its even step, then

$$
v_2(X-f)\ge p_{k-1}+k\ge2k^2+4k-5. \tag{2}
$$

**The phase.** Put

$$
e(s,r)=p_{s+r}-p_s-p_r=4sr+c(s,r),\qquad c(s,r)=B(s+r)-B(s)-B(r).
$$

For binary bits, with no period assumed:

- $e(s,0)=e(0,r)=0$;
- for $i<i'$ and $r<r'$,
  $$e(i',r')-e(i',r)-e(i,r')+e(i,r)
    =\sum_{a=r+1}^{r'}(d_{i'+a}-d_{i+a})\ge3(i'-i)(r'-r)>0, \tag{3}$$
  because $d_{i'+a}-d_{i+a}=4(i'-i)+b_{i'+a}-b_{i+a}\ge3$;
- $e$ is nondecreasing in each argument:
  $e(i,r+1)-e(i,r)=d_{i+r+1}-d_{r+1}\ge4i-1$ for $i\ge1$ and is 0 for
  $i=0$, and $e$ is symmetric.

With the period, for $i\ge0$ and $r\ge1$,

$$
c(i+h,r)-c(i,r)=\sum_{a=i+h+1}^{i+h+r}b_a-\sum_{a=i+1}^{i+r}b_a=0,
\qquad\text{so}\qquad e(i+hj,r)=e(i,r)+4hrj. \tag{4}
$$

Conversely (4) at $r=j=1$ is $b_{i+h+1}=b_{i+1}$: the identity holds
exactly for the bits of period $h$.

**The determinant.** With indeterminates $U,X$ and $s\ge0$,

$$
W_s(U,X)=U^{p_s}X-\sum_{a=0}^s2^aU^{p_s-p_a},\qquad
Z_n(U,X)=\det\bigl[W_{i+hj}(U,X)\bigr]_{0\le i,j<n}.
$$

These are polynomials with integer coefficients. At $h=2$ and
$b_a=a\bmod2$ this is the determinant of
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539]].

## 2. The exact valuation and the minors

By (1), $W_s(q,f)=q^{p_s}\sum_{a>s}2^at^{p_a}
=2^s\sum_{r\ge1}2^rt^{p_r}t^{e(s,r)}$. With (4),

$$
N_{ij}:=2^{-i-hj}W_{i+hj}(q,f)
=\sum_{r\ge1}t^{e(i,r)}\cdot2^rt^{p_r}\cdot y_r^{\,j},
\qquad y_r=t^{4hr}. \tag{5}
$$

The series converges in $\mathbb Q_2$, since the valuation of its
$r$-th term is at least $r+p_r$. Expanding the determinant row by row
and collecting the terms by the set $S=\{r_1<\dots<r_n\}$ of levels
used,

$$
\det N=\sum_S\det\bigl[t^{e(i,r_a)}\bigr]\cdot
\prod_a2^{r_a}t^{p_{r_a}}\cdot\det\bigl[y_{r_a}^{\,j}\bigr]. \tag{6}
$$

**The three factors.**

- $\det[y_{r_a}^{\,j}]=\prod_{a<a'}(y_{r_{a'}}-y_{r_a})$, and
  $v_2(y_{r_{a'}}-y_{r_a})=4hr_a$ for $a<a'$. So its valuation is
  $4h\sum_ar_a(n-a)$.
- $\det[t^{e(i,r_a)}]$ is a signed sum of the numbers
  $t^{\sum_ie(i,r_{\sigma(i)})}$, whose valuations are the exponents.
  By (3) an assignment that gives a smaller level to a smaller row can
  be improved by exchanging the two. So the least exponent is taken by
  the reversal alone, and the valuation is $\sum_ae(n-a,r_a)$.
- The middle factor has valuation $\sum_a(r_a+p_{r_a})$.

So the term of $S$ has valuation exactly $\sum_ag_a(r_a)$ with
$g_a(r)=r+p_r+4h(n-a)r+e(n-a,r)$. Each $g_a$ is strictly increasing in
$r$, and $r_a\ge a$. So the term of $S=\{1,\dots,n\}$ has the least
valuation and no other term has it:

$$
v_2(\det N)=R_n:=\sum_{r=1}^n\bigl[r+p_r+4(h+1)(n-r)r+c(n-r,r)\bigr],
\qquad
v_2\bigl(Z_n(q,f)\bigr)=\frac{(h+1)n(n-1)}2+R_n. \tag{7}
$$

**Minors.** For rows $i_1<\dots<i_m$ and columns $j_1<\dots<j_m$ of
$N$ the same expansion holds, with $\det[y_{r_a}^{\,j_b}]$ in place of
the Vandermonde determinant; its terms have the distinct valuations
$4h\sum_ar_aj_{\sigma(a)}$, least when the smallest level takes the
largest column. Since $i_{m+1-a}\ge m-a$, $j_{m+1-a}\ge m-a$ and $e$ is
nondecreasing in its first argument, every term has valuation at least
that of the corresponding term for the rows and columns $0,\dots,m-1$.
So every minor of size $m$ of $N$ has valuation at least $R_m$.

**Two bounds.** Since $p_r+c(n-r,r)=2r^2+7r+B(n)-B(n-r)\ge2r^2+7r$ and
$\sum_{r\le n}(n-r)r=(n^3-n)/6$,

$$
R_n\ge\tfrac23(h+2)n^3+5n^2. \tag{8}
$$

And $c(n-r,r)-c(n-1-r,r)=b_n-b_{n-r}\le1$, $c(0,n)=0$ and
$p_n\le2n^2+8n$ give

$$
R_n-R_{n-1}=n+p_n+\sum_{r=1}^{n-1}\bigl[4(h+1)r+b_n-b_{n-r}\bigr]
\le2(h+2)n^2+6n. \tag{9}
$$

## 3. A common power of U

Fix a column $j$ and put $m=m_j=\lfloor hj/(h+1)\rfloor$, so
$(h+1)m\le hj$. Let $D$ act on functions of $s$ by $s\mapsto s-h$; on
the column $j$ of the matrix $[W_{i+hj}]$ it gives the column $j-1$.
Apply to column $j$

$$
\Theta_j=\prod_{r=0}^{m-1}\bigl(1-2^hU^{4hr}D\bigr).
$$

This replaces the column by itself plus a combination of the columns
$j-1,\dots,j-m$ with coefficients in $\mathbb Z[U]$, for every $j$ at
once, so it does not change the determinant.

**The last deposits die.** For $b\ge m$,

$$
W_b=U^{p_b-p_{b-m}}W_{b-m}-\sum_{r=0}^{m-1}2^{b-r}U^{p_b-p_{b-r}}.
$$

The term of lag $r$ at $b$ is $2^hU^{4hr}$ times the term of lag $r$ at
$b-h$, because
$(p_b-p_{b-r})-(p_{b-h}-p_{b-h-r})=\sum_{a=b-r+1}^{b}(d_a-d_{a-h})=4hr$
by the period, when $b-h\ge r$. The factor $1-2^hU^{4hr}D$ kills it.
The operator is applied at $b=s-ha$ with $s=i+hj$ and $0\le a\le m$,
and $s-hm\ge m>r$ because $(h+1)m\le hj\le s$. So

$$
\Theta_jW_s=\sum_{a=0}^m\gamma_a\,U^{p_{s-ha}-p_{s-ha-m}}\,W_{s-ha-m},
$$

where $\gamma_a$ is $(-2^h)^a$ times the elementary symmetric
polynomial of degree $a$ in $1,U^{4h},\dots,U^{4h(m-1)}$, divisible by
$U^{4h\binom a2}$.

**The order.** For $b\ge m$,
$p_b-p_{b-m}\ge\sum_{c=b-m+1}^b(4c+5)=4mb-2m^2+7m$. With $b=s-ha$ the
order in $U$ of the $a$-th term is at least

$$
2ha(a-1)+4m(s-ha)-2m^2+7m
=4ms-2(h+1)m^2+(7-2h)m+2h(a-m)^2+2h(m-a).
$$

The last two terms are not negative. So after the operations the entry
in row $i$ and column $j$ is divisible by $U^{o(i,j)}$ with

$$
o(i,j)=4m_j(i+hj)-2(h+1)m_j^2+(7-2h)m_j\ge0 .
$$

In a product over a permutation the exponents add, and
$\sum_jm_ji_{\sigma(j)}$ is least when the rows are in reverse order,
because $m_j$ is nondecreasing. So $U^{Q_n}$ divides $Z_n$ in
$\mathbb Z[U,X]$, with

$$
Q_n=\sum_{j=0}^{n-1}\Bigl[4m_j\bigl(n-1+(h-1)j\bigr)-2(h+1)m_j^2
+(7-2h)m_j\Bigr]. \tag{10}
$$

**A lower bound.** Put $\mu=h/(h+1)$ and $m_j=\mu j-\theta$ with
$0\le\theta\le\mu$. The summand of (10) at $\mu j-\theta$ is its value
at $\mu j$ minus $\theta[4(n-1-j)+7-2h]+2(h+1)\theta^2$, which is at
most $\mu[4(n-1-j)+7]$. The value at $\mu j$ is
$\mu j(4n+3-2h)+\mu(2h-4)j^2$. Summing over $j<n$,

$$
Q_n\ge\tfrac23hn^3-\mu\tfrac{2h+23}3n^2\ge\tfrac23hn^3-8n^2. \tag{11}
$$

## 4. The height and the irrationality

**The integer form.** Every term of $Z_n$ has degree in $U$ at most
$\sum_ip_{i+h\sigma(i)}$, which is largest at the identity because $p$
is convex. Put

$$
E_n=\sum_{i=0}^{n-1}p_{(h+1)i}
\le\tfrac23(h+1)^2n^3+(h+1)(3-h)n^2. \tag{12}
$$

The bound uses $p_s\le2s^2+8s$ and $h\le3$. By section 3,

$$
P_n(X)=2^{E_n}3^{-Q_n}Z_n(q,X)
$$

has integer coefficients and degree at most $n$, and by (7)

$$
V_n:=v_2\bigl(P_n(f)\bigr)=E_n+\frac{(h+1)n(n-1)}2+R_n. \tag{13}
$$

**Its norm.** Write $\|\cdot\|_1$ for the sum of the absolute values of
the coefficients in $X$. Since $p_a\ge9a$,
$\|W_s(q,\cdot)\|_1=q^{p_s}\bigl(1+\sum_{a\le s}2^at^{p_a}\bigr)
<3q^{p_s}$. So $\|Z_n(q,\cdot)\|_1\le n!\,3^nq^{E_n}$ and

$$
\|P_n\|_1\le n!\,3^n\,3^{E_n-Q_n}. \tag{14}
$$

**The margin.** By (8), (11), (12), (13), (14) and
$\log_2(n!\,3^n)\le2n^2$,

$$
V_n-\log_2\|P_n\|_1\ge R_n-(\alpha-1)E_n+\alpha Q_n-2n^2
\ge\delta_hn^3-13n^2, \tag{15}
$$

$$
\delta_h=\tfrac23\bigl[h^2+3h+3-\alpha(h^2+h+1)\bigr].
$$

The coefficient of $n^2$ is $5-(\alpha-1)(h+1)(3-h)-8\alpha-2$, which
is above $-12.2$ because $\alpha<8/5$. And

$$
\delta_1=\tfrac23(7-3\alpha)=1.4967\ldots,\qquad
\delta_2=\tfrac23(13-7\alpha)=1.2701\ldots,\qquad
\delta_3=\tfrac23(21-13\alpha)=0.2636\ldots,
$$

the last positive because $3^{13}<2^{21}$.

**Irrationality.** Suppose $f=A/B$ with $B$ odd. Then $B^nP_n(A/B)$ is
an integer of valuation $V_n$, so it is not zero and
$2^{V_n}\le H^n\|P_n\|_1$ with $H=\max(|A|,|B|)$. By (15),
$n\log_2H\ge\delta_hn^3-13n^2$ for every $n$, which is false for large
$n$. So $f$ is irrational. This is clause (a).

## 5. A finite prefix

Let $x$ be a rational number with odd denominator whose parity word
begins with the first $k\ge6$ runs, each with its even step. Let $n$ be
the largest integer with $(h^2+3h+3)n^2\le k^2$; then $n\ge1$.

**The valuation persists.** $W_s(q,X)-W_s(q,f)=q^{p_s}(X-f)$. So the
matrix $N(X)=[2^{-i-hj}W_{i+hj}(q,X)]$ is $N+\Delta$, where every entry
of $\Delta$ has valuation at least $v_2(X-f)-u-p_u$, $u=(h+1)(n-1)$.
The entries of $N^{-1}$ are minors of size $n-1$ divided by $\det N$,
of valuation at least $R_{n-1}-R_n$ by section 2. So if

$$
v_2(X-f)>u+p_u+R_n-R_{n-1} \tag{16}
$$

then $N(X)=N(1+N^{-1}\Delta)$ with $N^{-1}\Delta$ divisible by 2, and
$v_2(\det N(X))=R_n$: that is, $v_2(P_n(X))=V_n$.

**The condition holds.** $u+p_u\le2u^2+9u\le2(h+1)^2n^2+2n$ for
$h\le3$. With (9), the right side of (16) is at most
$2(h^2+3h+3)n^2+8n\le2k^2+8k/\sqrt7$. By (2) the left side is at least
$2k^2+4k-5$, which is larger for $k\ge6$.

**The height.** Write $X=A/B$ in lowest terms; $B$ is odd because
$v_2(x+1)\ge5$. As in section 4, $2^{V_n}\le H(X)^n\|P_n\|_1$, so

$$
\log_2H(X)\ge\delta_hn^2-13n. \tag{17}
$$

For a positive integer $x$, $X$ is an integer and
$H(X)=243(x+1)/32<2^{b(x)+3}$. So $b(x)>\delta_hn^2-13n-3$. Since
$n\ge k/\sqrt{h^2+3h+3}-1$, this gives

$$
\liminf_{k\to\infty}\frac{b(x_k)}{k^2}\ge\frac{\delta_h}{h^2+3h+3}
$$

for the least start $x_k$, and for every start. The bound (17) is for
every rational start, of either sign. This is clause (b).

## 6. The family with free choices

Divide the indices into the triples $\{3i,3i+1,3i+2\}$, $i\ge0$. A
word of the family has the bits $001$ or $011$ on each triple, and
$001$ on every triple inside $[s_j,T_j)$, $s_j=3\cdot128^j$,
$T_j=64s_j$, $j\ge0$. So $b_0=0$. The reference is $001$ on every
triple; it has period 3.

**The pull-back.** Let $x=A/B$ be a rational number in lowest terms,
of either sign, with $B>0$ odd, whose word begins with the first $T$
runs of a word of the family; put $H(x)=\max(|A|,B)$. Let $s\le T$ be
such that the bits agree with the reference on $[s,T)$. Let $x_s$ be the
state at the start of run $s$, and $S$, $S'$ the numbers of odd steps
in the first $s$ runs of the word and of the reference. The first $s$
runs of the reference, with their even steps, act by
$z\mapsto(3^{S'}z+C')/2^{S'+s}$. Put

$$
z=\frac{2^{S'+s}x_s-C'}{3^{S'}} .
$$

The inverse branches $y\mapsto2y$ and $y\mapsto(2y-1)/3$ give an even
and an odd 2-adic integer. So $z$ has the first $s$ runs of the
reference, arrives at $x_s$, and from there has the runs $s$ to $T-1$
of the reference. It is a rational number with odd denominator that
follows the reference through $T$ runs.

**Its height.** The states of $x$ keep the denominator $B$: write
$x_s=a_s/B$. An odd step has $|(3y+1)/2|+1\le\tfrac32(|y|+1)$ and an
even step has $|y/2|+1\le|y|+1$. So
$|a_s|+B\le(3/2)^S(|A|+B)\le2\,(3/2)^SH(x)$. Applying the reference
branches to 0 gives $0\le C'\le2^s3^{S'}$. Both $S$ and $S'$ are at
most $2s^2+4s$, and $S'+(\alpha-1)S\le\alpha\max(S,S')$. The bank of
$z$ is

$$
X'=-\frac{243(z+1)}{32}
=-\frac{243\,\bigl(2^{S'+s}a_s-C'B+3^{S'}B\bigr)}{32\,B\,3^{S'}},
$$

with numerator at most $243\cdot4\cdot2^s\,2^{\alpha(2s^2+4s)}H(x)$ and
denominator at most $32\cdot3^{S'}H(x)$ in absolute value. So

$$
\log_2H(X')\le\log_2H(x)+\alpha(2s^2+4s)+s+10. \tag{18}
$$

**The bound.** By (17) at $h=3$, for $T\ge6$ and $n$ the largest
integer with $21n^2\le T^2$,

$$
\log_2H(x)\ge\delta_3n^2-13n-\alpha(2s^2+4s)-s-10. \tag{19}
$$

Take $s=s_j$ and $T=T_j=64s$ with $j\ge1$, so $s\ge384$. Then
$n\ge64s/\sqrt{21}-1\ge13.9s$, $\delta_3n^2\ge50.9s^2$,
$13n\le s^2/2$ and $\alpha(2s^2+4s)+s+10\le3.3s^2$. So
$\log_2H(x)\ge47s^2>T^2/88$.

Now let $x$ have the first $k\ge T_1=24576$ runs of a word of the
family, and take $j\ge1$ with $T_j\le k<128T_j$. The word agrees with
the reference on $[s_j,T_j)$, so

$$
\log_2H(x)>\frac{T_j^2}{88}>\frac{k^2}{88\cdot128^2}>\frac{k^2}{2^{21}} .
$$

For a positive integer $x$ this is $b(x)>k^2/2^{21}$. And no rational
number has an infinite word of the family: its height would be
unbounded. So the 2-adic integer of every word of the family is
irrational.

**The size of the family.** For $128^j\cdot3\le k<128^{j+1}\cdot3$ with
$j\ge1$, the interval $[s_j/2,s_j)=[T_{j-1},s_j)$ is free and holds
$s_j/6>k/768$ triples. Every choice extends to a word of the family.
So the family has at least $2^{k/768}$ different prefixes of $k$ runs.
Both triples begin with 0 and end with 1, so no three consecutive bits
are equal. This is clause (d).

## 7. A window anywhere, and a class with phase switches

In this section the bits are binary with $b_0=0$ and no period is
assumed for the whole sequence.

**A window in the middle of a word.** Let $s\ge0$ and $K\ge s+2$, and
let the bits alternate on the indices $s\le j<s+K$, in either phase.
Put $D_l=4(s+l)+5+b_{s+l}$ for $0\le l<K$, continue the alternation to
all $l\ge K$, and put

$$
p_l=\sum_{a=1}^lD_a=4sl+2l^2+7l+B_l,\qquad B_l=\sum_{a=1}^lb_{s+a},
\qquad f=\sum_{a\ge0}2^at^{p_a}.
$$

For the state $y$ at the start of run $s$ of an orbit put
$X=-q^{D_0}(y+1)$. After the run and its even step the state is
$(q^{D_0}(y+1)-1)/2$, so the coordinate $X_1$ of the next run
satisfies $X=1+2t^{D_1}X_1$. Iterating,

$$
X=\sum_{a=0}^{K-2}2^at^{p_a}+2^{K-1}t^{p_{K-1}}X_{K-1},
$$

and $f$ has the same expansion with an odd 2-adic integer in place of
$X_{K-1}$. If the orbit has the $K$ runs of the window, each with its
even step, then $X_{K-1}$ is an odd 2-adic integer too. So

$$
v_2(X-f)\ge p_{K-1}+K\ge2K^2+4sK. \tag{20}
$$

**The determinant with an intercept.** The term $4sl$ of $p_l$ is
linear in $l$, so $e(i,r)=p_{i+r}-p_i-p_r=4ir+c(i,r)$ as in section 1,
and sections 2 to 4 hold with $h=2$ and this $p$: the formulas (7),
(10), (13) and (14), with $4sm_j$ added to the summand of (10) because
$p_b-p_{b-m}\ge4sm+4mb-2m^2+7m$. With $m_j=\lfloor2j/3\rfloor$,

$$
Q_n=\sum_{j<n}\bigl[4sm_j+4m_j(n-1+j)-6m_j^2+3m_j\bigr]
\ge\tfrac43n^3+\tfrac43sn^2-9n^2-6sn,
$$

from $m_j\ge2j/3-1$ and $m_j^2\le4j^2/9$; and

$$
R_n\ge\tfrac83n^3+2sn^2,\qquad E_n\le6n^3+6sn^2+3n^2 .
$$

With $\log_2(n!\,3^n)\le n^2+2n$ and $\alpha<2$ these give

$$
V_n-\log_2\|P_n\|_1\ge\delta_2n^3+wsn^2-24n^2-12sn,\qquad
w=8-\tfrac{14}3\alpha=0.6035\ldots \tag{21}
$$

The condition (16) reads $v_2(X-f)>u+p_u+R_n-R_{n-1}$ with $u=3(n-1)$.
Here $u+p_u\le18n^2+12sn$ and $R_n-R_{n-1}\le8n^2+4sn+4n$, so its right
side is at most $26n^2+16sn+4n$.

**The price at the start.** Take $s\ge128$, $K=\lceil29s/10\rceil$ and
$n=\lfloor7s/9\rfloor$. Then

$$
2K^2+4sK-26n^2-16sn\ge\Bigl(\tfrac{2842}{100}-\tfrac{2282}{81}\Bigr)s^2
=\tfrac{1001}{4050}s^2>4n,
$$

so by (20) the condition holds, and as in section 5,
$n\log_2H(X)\ge V_n-\log_2\|P_n\|_1$ for a rational $X$.

Let $x=A/B$ be a rational start of the orbit, in lowest terms with
$B>0$ odd, and $S\le2s^2+4s$ the number of odd steps before run $s$.
As in section 6, $B|y+1|\le q^S(|A|+B)$, and $2^{D_0}$ divides the
integer $B(y+1)$. So $H(X)\le2q^{S+D_0}H(x)$ and
$\log_2H(X)\le\log_2H(x)+(\alpha-1)(2s^2+8s+6)+1$. With (21),
$n\ge7s/9-1$, $\delta_2<2$ and $w<1$,

$$
\log_2H(x)\ge\bigl[\delta_2(\tfrac79)^2+\tfrac79w-2(\alpha-1)\bigr]s^2
-49s-7 .
$$

Since $3^{17}<2^{27}$, $\alpha<27/17$, so $\delta_2>64/51$, $w>10/17$
and $2(\alpha-1)<20/17$, and the bracket exceeds
$\tfrac{3136+1890-4860}{4131}=\tfrac{166}{4131}$. So

$$
\log_2H(x)\ge\tfrac{166}{4131}s^2-49s-7\ge\frac{s^2}{50}
\qquad(s\ge4096). \tag{22}
$$

This is the last sentence of clause (e): a start that follows a word
through an alternating window $[s,s+K)$ has height at least
$2^{s^2/50}$, whatever the bits before the window.

**The class.** Let $e_m\in\{0,1\}$ for $m\ge3$,
$s_m=4^m+e_m4^{m-3}$, $b_i=i\bmod2$ for $i<s_3$ and
$b_i=(i\bmod2)\oplus(m\bmod2)$ for $s_m\le i<s_{m+1}$. Then
$256/65\le s_{m+1}/s_m\le65/16$. The bits alternate on
$[s_m,s_{m+1})$, which holds the window of $\lceil29s_m/10\rceil$ runs
at $s=s_m$. If $s_{m+1}\le k<s_{m+2}$ then $k<17s_m$. So for
$k\ge16640\ge s_7$, where $s_m\ge s_6\ge4096$, (22) gives

$$
\log_2H(x)\ge\frac{s_m^2}{50}>\frac{k^2}{14450}
$$

for every rational $x$ with odd denominator that has the first $k$
runs. For a positive integer this is $b(x)>k^2/14450$; and for
$k<16640$, $k^2<2^{29}$. No rational number has the whole word, so
its 2-adic integer is irrational.

**The bits.** Two neighbouring bits are equal exactly across each
$s_m$: there the parities of the index and of $m$ both change. The
gaps between these places tend to infinity, so the sequence is not
eventually periodic. For a length $L$ let $s_j$ be the first of the
$s_m$ that is at least $L$; then $s_j\le65+\tfrac{65}{16}L$. A factor
of length $L$ that starts at or after $s_j$ meets at most one of the
$s_m$, and is fixed by its first bit and the place of its pair of
equal bits, if any: at most $2(L+1)$ factors. With the starts before
$s_j$ that is at most $7L+67$ factors.

## 8. Controls

- **Period four.** Sections 1 to 3 and the formulas (7), (10), (13),
  (14) hold for every period $h\ge1$. The bound (15) has the cubic
  coefficient $\delta_h$, which is negative for $h\ge4$:
  $\delta_4=\tfrac23(31-21\alpha)$ and $2^{31}<3^{21}$, and
  $(2h+2)/(h^2+h+1)$ decreases. So the argument gives nothing there.
  A negative lower bound does not say that the margin of $P_n$ after
  division by its full content is negative.
- **Where the period enters.** In (4), for the column factor
  $y_r^{\,j}$ of section 2, and in section 3, for the column operator.
  The strict exchange (3) needs only binary bits.
- **Where the integer enters.** Sections 4 and 5 use an ordinary
  rational number in the inequality $2^{V_n}\le H^n\|P_n\|_1$. The
  2-adic number $f$ itself satisfies every valuation above.
- **What is excluded.** One word for each periodic phase, and the
  words of sections 6 and 7. Each has long windows on which its bits
  are periodic. Nothing here bears on a word with no such windows; the
  Thue–Morse bits have no alternating factor of length five.
