---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits
title: Reports on the rows of a word
desc: |
  Three reports, not derived here, beside Propositions 8 and 12 of
  the page on barriers for certificates. The lattice of affine rows
  of a word gives half the length for nothing when the least
  follower is large, and on a small follower its cheapest rows from
  every cut agree. On one family of block words the row of full
  contact has large coefficients and little precision. A second
  reader judged a bound for denominators chosen term by term to
  stand; its short form is refuted.
tags: []
sources: []
created: 2026-12-04T03:04:27Z
updated: 2026-12-04T03:39:04Z
---

# Reports on the rows of a word

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|..]]

***

**This page holds three reports that are not derived here, on the
rows of a word: what the lattice of affine rows gives for nothing; a
row of full contact whose coefficients are large and whose precision
is small; and a lower bound for the coefficients of denominators
chosen term by term, which a second reader judged to stand in its
full form and whose short form is refuted.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates has the theorems and the propositions that these reports stand beside, Propositions 8 and 12, with the identity (3) and the notation]].
Propositions named by number on this page are those of that page.

**Standing.** The first report restates working notes of the outside
work behind Propositions 7 to 10 of the page on barriers. The other
two restate the outside work behind its Propositions 11 and 12. The
standing paragraph of that page names the model. The author of this
page is the author of that page. The arguments are restated here and
none is derived. Each report says what stands behind it. No program
in the repository checks them. They have no tier, and they add
nothing to the tier of any claim.

## Beside Proposition 8: what the lattice of rows gives

The notation is that of the section "Degree gives nothing beyond
affine forms" of the page on barriers. A word has $T\ge4$ letters,
$N=2^T$, and $m$ is its least positive follower. For a polynomial
$P$ with integer coefficients, $H(P)$ is the sum of their absolute
values, $\nu(P)$ is the largest exponent with $2^{\nu(P)}$ dividing
$P(n)$ at every integer $n$ that follows the word, and the *margin*
is $\nu(P)-\log_2H(P)$. A polynomial is *eligible* if it vanishes at
no positive integer that follows the word, and $C_*$ is the largest
margin of an eligible affine form with coprime coefficients.
Proposition 8 says that every eligible polynomial of degree $e\ge1$
has a margin below $e\,(C_*+2)$.

**Half the length for nothing, and where the cheap rows lie.**

*Report, not derived here.* It restates passages of the working notes
of the outside work behind Propositions 7 to 10. No second reader
judged them as proofs. Two readers of those notes, who were asked
where the work had stopped, restate (a) and (b) below and agree with
them. The counts of words and the least starts are computed; the
programs are not in the repository and the figures were not rerun.

A *row* is a pair of integers $(A,B)$ with $N\mid A+Bm$. Its *cost*
is $|A|+|B|$ and its form is $A+BX$. Write $A+Bm=Nj$. An integer
that follows the word is $m+iN$ with an integer $i$, and the form
takes there the value $N(j+iB)$. The positive followers are those
with $i\ge0$. So the form of a row is eligible exactly when
$j\ne-iB$ for every $i\ge0$. The rows with $j=0$ are the multiples
of $(-m,1)$, and they are not eligible.

*The margin is the cost.* Let an affine form with coprime
coefficients be eligible, with margin $c$. Then the form, or the
form times a power of 2, is a row of cost $2^{T-c}$. In the other
direction, a row of cost $H$ whose form is eligible gives, after
division by the common factor of $A$ and $B$, an eligible form of
margin at least $T-\log_2H$. So

$$
C_*=T-\log_2H_0 ,
$$

with $H_0$ the least cost of a row whose form is eligible.

*(a) Half the length.* If $(m+1)^2>2N$ then $C_*\ge(T-1)/2$. This is
the second case of the proof of Proposition 8, read as a statement.
By Minkowski's theorem some nonzero row costs at most $\sqrt{2N}$. A
row whose form vanishes at a positive follower costs at least $m+1$:
a multiple of $(-m,1)$ costs at least $m+1$, and a root at another
positive follower costs more than $N$. So the row of Minkowski's
theorem is eligible.

The bound cannot be improved in general. Two families of words show
it, the first with one even letter and the second with at most
three. Let $d\ge2$ and $T=2d-1$, and let the word be $d$ odd letters,
one even letter and $d-2$ odd letters. Every follower has
$v_2(m+1)=d$, so a row has $2^d\mid A-B$. If $A\ne B$ its cost is at
least $2^d$. If $A=B$ then $N\mid B(m+1)$ gives $2^{d-1}\mid B$, and
the cost $2|B|$ is at least $2^d$. So $H_0\ge2^d$ and
$C_*\le(T-1)/2$, with equality for the form $1+X$. Let $d\ge3$ and
$T=2d$, and let the word be $d-1$ odd letters, one even letter,
$d-2$ odd letters and then two letters that are free. Put
$l=2^{d-1}$. Then $m+1=lu$ with $u$ odd, and the four choices of the
last two letters give the four classes of $u$ modulo $4l$ over one
class modulo $l$. A row has $A-B=zl$ and $B\equiv cz\pmod{4l}$ with
$c=-u^{-1}$. Choose the last two letters so that the class of $c$
modulo $4l$ has a member in $(l/2,l)$ or in $(2l,5l/2)$; this is
possible because $c$ is odd and $l/2$ is even. A row of cost at most
$2l$ has $|z|\le2$; take $z\ge0$. For $z=0$, $4l$ divides $B$ and the
cost is at least $8l$. For $z=1$ the cost $|B+l|+|B|$ is at most
$2l$ only for $-3l/2\le B\le l/2$, and for $z=2$ the cost
$|B+2l|+|B|$ is at most $2l$ only for $-2l\le B\le0$. Neither
interval holds an integer of the class of $c$, or of $2c$, modulo
$4l$. So $H_0>2^d$ and $C_*<T/2$ on that word.

*Computed, not rerun.* Over all 95,520,816 words of $T\le60$ letters
with at most $\lfloor T/10\rfloor$ even letters, the least value of
$\lfloor C_*\rfloor$ is $\lfloor(T-1)/2\rfloor$ for every
$17\le T\le60$. At $T=60$ one word of 56,049,058 attains the least
value. Its even letters are at the positions 6, 9, 36, 44 and 48,
counted from 0, its least follower is 674477014229705663 and
$H_0=1518454080$. The hypothesis $(m+1)^2>2N$ holds for the least
start over these words at every $T$ but 1, 34 and 35, where the
count decides. The source also gives the least start over all words
of $T$ letters with at most $s$ even letters, and the value of
$\lfloor C_*\rfloor$ on the word that has it:

| $T$ | $s$ | bits of the least start | $\lfloor C_*\rfloor$ |
|---:|---:|---:|---:|
| 125 | 1 | 117 | 62 |
| 161 | 1 | 154 | 148 |
| 550 | 5 | 508 | 276 |
| 599 | 5 | 560 | 299 |
| 600 | 6 | 556 | 300 |
| 700 | 7 | 647 | 349 |
| 750 | 7 | 699 | 374 |
| 1000 | 6 | 950 | 500 |
| 1000 | 7 | 943 | 500 |

[[research/g2_divergence/growth_ceiling_l984/_index|The page on the growth ceiling computes the least starts of words with exactly $s$ even letters, with a program of its own]];
the bit lengths agree at the five pairs $(T,s)$ that both tables
have.

*(b) A row other than the cheapest one can cost everything.* On the
word of $T$ odd letters, $m=N-1$ and a row has $N\mid A-B$. So a row
that is not a multiple of $(1,1)$ costs at least $N$. The form $1+X$
has margin $T-1$, and every other eligible form with coprime
coefficients has margin at most 0. The source also states that 0 is
the exact least value, for every $T$, of a quantity that it defines
with the rows of the next clause: the best margin of a row that is
required not to be the cheapest row of its kind, over the words with
at most $\lfloor T/10\rfloor$ even letters. Its definitions and its
argument are not restated here.

*(c) On a small follower the cheapest rows from every cut agree.*
Let the word have $s$ even letters, and let $0\le t\le T$. Put
$h=T^t(m)$, where $T^t$ is the $t$-th iterate of the map, let $O_t$
be the number of odd letters among the first $t$, and
$C=2^th-3^{O_t}m$, a nonnegative integer that the first $t$ letters
fix. For $0\le r\le O_t$ put $Q=2^{T-t}3^r$. A *suffix row* at
$(t,r)$ is a pair of integers $(a,b)$ with $Q\mid a+bh$. The
condition is one on the word, since the last $T-t$ letters fix $h$
modulo $2^{T-t}$ and $2^th\equiv C\pmod{3^r}$. With $a+bh=Qj$, the
pair

$$
A=\frac{2^ta+Cb}{3^r},\qquad B=\frac{3^{O_t}b}{3^r}
$$

is a row of the word, and $A+Bm=Nj$. Call a suffix row *guarded* when
its form $a+bX$ has no root at a positive integer.

If $Q>4(h+1)^2$, every guarded suffix row of least cost has
$j=\pm1$. Indeed a guarded row has $j\ne0$, and
$|a+bh|\le(|a|+|b|)\,h$ gives a cost of at least $|j|\,Q/h$. Write
$Q=wh+e$ with $0\le e<h$. The rows $(e,w)$ and $(e-h,w+1)$ have
$j=1$, and they are guarded because $|a|<b$. One of them costs at
most $w+(h+1)/2$, which is below $2Q/h$. So a row of least cost has
$|j|=1$.

So take two such rows, at any two cuts and any two exponents, with
the signs that make $j=1$. Each gives a row of the word with
$A+Bm=N$ exactly. Their difference is a row that vanishes at $m$: a
multiple of $(-m,1)$.

The condition holds on a whole band of cuts when the follower is
small. Suppose $100s\le T$, that $m$ has at most $T/5$ bits and that
$O_t-r\le T/200$. The identity (3) of the page on barriers gives
$h+1=3^{O_t}2^{-t}(m+1+F_t)$ with $0\le F_t<2^s$, so

$$
\frac{(h+1)^2}{Q}=3^{O_t-r}\cdot\frac{3^{O_t}}{2^{T+t}}\cdot(m+1+F_t)^2
\le4\cdot2^{-(2-\alpha-2/5-\alpha/200)\,T},\qquad\alpha=\log_23 .
$$

The exponent $2-\alpha-2/5-\alpha/200$ is above $7/1000$. So
$Q>4(h+1)^2$ for large $T$, at every cut $t$ and every
$r\ge O_t-T/200$; $T\ge600$ is enough.

*What the three clauses say together.* A row with $j\ne0$ costs at
least $N/m$, because $|A+Bm|\le(|A|+|B|)\,m$, so its margin is at
most $\log_2m$. A row with $j=0$ is not eligible. The lattice of rows
alone gives half the length when the least follower is large,
by (a). On a follower of few bits, if there is one, the cheapest
guarded rows from every late cut are equal at $m$, by (c), and
nothing in these notes gives a row of small cost with $j\ne0$ there.

## Beside Proposition 12: rows of full contact

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 (tier 0) turns the linear floor into an estimate on the rows of a word: pairs $(P,Q)$ of integer polynomials with $Q$ of degree at most $k$, $P$ the part of $QF$ of degree at most $k$, and $QF-P$ divisible by $X^M$, where $F$ is the polynomial of the word]].
Proposition 12 is about the changes of sign of the denominators of
such rows. The two reports of this section stood under it. The
first is about rows of full contact on block words, in the
coordinates of the blocks. The second uses the notation of L13540.

**A row of full contact with large coefficients and little
precision.**

*Report, not derived here.* A second reader judged this write-up and
repaired its statement. The reader found each step of the argument
correct, and found the statement true only with two conditions that
a shorter form of it had dropped: the depth $d$ is the one prescribed
below, and the exact valuation holds for large $t$ only. The
statement below is the repaired one, with the reader's constants.
The formal part of the argument is restated in full. For the part on
values the algebra is restated, and the estimates that are only
quoted are marked. The letters of this report are its own.

*The words.* Let $t\ge1$, $k=3t+1$, $m=2k+2$, $M=2m+1=4k+5$ and
$d=\max(12,\lceil2\log_2M\rceil)$. The word has $M$ blocks. Block $i$
is $d$ odd letters and then $1+b_i$ even letters, with the bits

$$
b_0\cdots b_{M-1}=0^{k+1}\,1^k\,0^{k+3}\,1^{k+1}.
$$

Put $s_i=\sum_{j<i}b_j$, $c_i=2^{s_i}$, $H(X)=\sum_{i<M}c_iX^i$,
$u=(2/3)^d$ and $q=2u$. The word has $\tau=(d+1)M+2k+1$ letters. If
$y_i$ is the value of a follower $y$ after $i$ blocks, a block gives
$y_i=2^{b_i}q\,y_{i+1}-(1-u)$, so

$$
y+(1-u)H(q)=2^{s_M}q^M\,y_M ,
$$

and the left side is divisible by $2^\tau$ at every follower. A
*row* here is a pair $(Q,P)$ of polynomials of degree at most $m$,
not both zero, such that $QH-P$ has no term of degree below
$2m+1=M$. This is full contact at the degree $m$. A row gives the
form $Q(q)\,y+(1-u)P(q)$ in the start, whose value is
$Q(q)\bigl(y+(1-u)H(q)\bigr)-(1-u)(QH-P)(q)$.
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|Clause (c) of L13546 (tier 0) has the floor $2^{dM/25}$ for the followers of such blocks when the sums $s_i$ stay within a band of width one about a line]];
here the bits come in four long runs, and the $s_i$ do not.

*Statement.* (i) For every $t\ge1$ the rows are the multiples of one
row $(Q,P)$, in which $Q$ and $P$ have no common factor and $Q$ has
degree $m$. When $Q$ has integer coefficients with no common factor,
its constant coefficient is at least $2^{k(t+1)}$ in absolute value.
(ii) Let $(F,G)$ be the coprime integers proportional to
$\bigl(Q(q),(1-u)P(q)\bigr)$. For all large $t$, and $t\ge40d$ is
enough, and for every follower $y$, integer or 2-adic,

$$
\log_2\max(|F|,|G|)\ge k(t+1)-220\,kd,\qquad
v_2(Fy+G)=k+(d+1)(3k+5)<5kd .
$$

Since $d$ is of the order of $\log k$ and $k(t+1)$ is of the order of
$k^2$, the precision divided by the logarithm of the height tends to
0, after the whole common factor of the two values is removed. The
same holds for the rows of full contact at the degrees $m-1$ and
$m-2$, which are also the multiples of one reduced row each.
(iii) For every $t\ge1$ every positive integer follower has
$\log_2y>(d+1)(k+1)-d\log_23-1$, about a quarter of $\tau$.

*Two forms that fail,* by the second reader. The exact valuation is
not for small $t$: at $t=1$, where $\tau=282$, the value $Fy+G$ at
the least follower has the valuation 268, and $k+(d+1)(3k+5)=225$.
And the depth cannot be chosen freely: with $d=k^3$ the precision
divided by the logarithm to base 3 of the height has a lower limit of
at least 2. So "any constant odd run $d$" and "at every $t$" are not
part of the statement.

*Computed by the second reader, not rerun.* The valuations of $Fy+G$
and the bits of $\max(|F|,|G|)$ at the three degrees, on the least
follower:

| $t$ | $d$ | $\tau$ | valuation at $m$, $m-1$, $m-2$ | bits of the height at $m$, $m-1$, $m-2$ |
|---:|---:|---:|---|---|
| 1 | 12 | 282 | 268, 252, 225 | 208, 190, 166 |
| 64 | 20 | 16,704 | 12,457 each | 45,521, 32,972, 20,458 |
| 79 | 20 | 20,574 | 15,337 each | 66,827, 47,778, 28,769 |
| 97 | 21 | 26,391 | 19,674 each | 98,375, 69,749, 41,166 |
| 193 | 23 | 56,961 | 42,460 each | 364,874, 252,342, 139,858 |
| 401 | 25 | 127,755 | 95,246 each | 1,513,843, 1,029,824, 545,855 |

From $t=64$ on the valuation is $k+(d+1)(3k+5)$. The source has the
figures of the row $t=64$ at the degree $m$ as well.

*Argument for (i).* Continue the bits by ones for ever and let
$H_\infty=\sum_{i\ge0}c_iX^i$; it agrees with $H$ below the degree
$M$. Put $K=2^k$ and $D_0=(1-X)(1-2X)$. The coefficient of $X^i$ in
$D_0H_\infty$ is $c_i-3c_{i-1}+2c_{i-2}$. It is 0 where the bits
$b_{i-2}$ and $b_{i-1}$ are equal, $c_{i-2}$ where they are 0 and 1,
and $-c_{i-1}$ where they are 1 and 0. So

$$
D_0H_\infty=1-2X+X^{k+2}-KX^{m}+KX^{3k+5}.
$$

Let $Q=\sum_{j\le m}Q_jX^j$ and let $e_i$ be the coefficient of $X^i$
in $QH_\infty$. The $e_i$ with $m<i\le2m$ vanish exactly when
$e_{m+1}=e_{m+2}=0$ and the coefficients of $D_0QH_\infty$ vanish at
$m+3\le i\le2m$. With $i=m+j$ the latter read
$Q_{j+k}-KQ_j+KQ_{j-k-3}=0$ for $3\le j\le m$, where a $Q$ with an
index outside $[0,m]$ is 0. Put $n=m+1=2k+3$. For $j+k<n$ this is
$Q_{j+k}=KQ_j$, and for $j+k\ge n$ it is $Q_{j+k-n}=Q_j$. So the map
$j\mapsto j+k$ modulo $n$ carries the coefficient at every index
$j\ge3$ to the next index, with a factor $K$ when it does not pass
$n$. The indices form three paths, which begin at $k$, $k+1$ and
$k+2$ and end at 1, 2 and 0. The path from $k+i$ runs through

$$
k+i,\ 2k+i,\ k+i-3,\ 2k+i-3,\ \dots,\ k+i-3n_i ,
$$

with $n_0=n_1=t$ and $n_2=t+1$. If $a_i=Q_{k+i}$, the coefficients
along the path are $a_i,Ka_i,Ka_i,K^2a_i,\dots$, and the last is
$K^{n_i}a_i$. The three paths hold every index once. So $Q$ is fixed
by $(a_0,a_1,a_2)$, and $Q_0=K^{t+1}a_2$ and $Q_m=Ka_2$.

Two equations are left, $e_{m+2}-e_{m+1}=0$ and $e_{m+1}=0$. The
coefficient $c_{m+1-j}$ is $K$ for $j\le2$, $2^{k+2-j}$ for
$3\le j\le k+2$ and 1 for $j\ge k+3$, and $c_{m+2-j}$ is twice
$c_{m+1-j}$ exactly for $3\le j\le k+2$. With
$S_n(z)=1+z+\cdots+z^{n-1}$ the two equations become

$$
\sum_{i\le2}2^{2-i}S_{n_i}(8K)\,a_i=0,\qquad
\sum_{i\le2}S_{n_i+1}(K)\,a_i=0 .
$$

The columns of $a_0$ and $a_1$ are independent. So the solutions are
one line, on which $a_2\ne0$. Hence $Q_0\ne0$ and $Q_m\ne0$, and the
rows are the multiples of one row of degree $m$. A common factor of
$Q$ and $P$ would have a nonzero constant coefficient, and dividing
by it would give a row of lower degree, which is not a multiple. With
integer coefficients $a_2$ is a nonzero integer, and
$|Q_0|=K^{t+1}|a_2|\ge2^{k(t+1)}$.

*Argument for (ii).* *A parameter.* Put $v_*=K^{t+1}=2(8K)^t$. With
$A=(v-1)/(K-1)$ and $C=(v/2-1)/(8K-1)$, which at $v=v_*$ are
$S_{t+1}(K)$ and $S_t(8K)$, the two equations are solved by

$$
a_0=2C(A+v)-(C+\tfrac v2)A,\qquad a_1=(C+\tfrac v2)A-4C(A+v),\qquad a_2=2CA .
$$

Along a path the coefficients are a geometric progression in steps
of 3, so $(1-X^3/K)\,Q$ has few terms. It is the value at $v=v_*$ of

$$
\mathcal Q_v=(1+X^{k+3})\bigl[v\,a_2+\tfrac vK(a_0X+a_1X^2)\bigr]
-\tfrac{X^{k+3}}K(1+KX^k)(a_0+a_1X+a_2X^2),
$$

a polynomial of degree at most 3 in $v$. Let $\mathcal P_v$ be the
part of $\mathcal Q_vH_\infty$ of degree at most $m+3$. At $v_*$ it is
$(1-X^3/K)P$, by the contact. At $v=0$ the $a_i$ are $CA$ times
$1,-3,2$, so $\mathcal Q_0=-(CA/K)X^{k+3}(1+KX^k)D_0$ and

$$
R_0:=\frac{\mathcal P_0}{\mathcal Q_0}=\frac1{1-X}+\frac{X^{k+2}}{(1+KX^k)\,D_0}.
$$

*The values at $v_*$ and at 0 are not proportional.* Here
$0<q\le1/16$. The display for $D_0H_\infty$ gives

$$
H_\infty-R_0=\frac{KX^{3k+2}}{D_0}\Bigl(X^3-\frac K{1+KX^k}\Bigr),
$$

so $|H_\infty(q)-R_0(q)|>K^2q^{3k+2}/4$. On the other side the source
bounds the coefficients of the row by $|Q_j|\le7|Q_0|$, from
$|a_0|,|a_1|\le7K|a_2|$. Then $|Q(q)|>|Q_0|/2$, the coefficient of
$QH_\infty$ in the degree $j$ is below $14|Q_0|2^j$, and the contact
gives $|H_\infty(q)-P(q)/Q(q)|\le32(2q)^{4k+5}$. The second bound is
smaller than the first, since their quotient is at most
$4096(4q)^kq^3$. So $P(q)/Q(q)\ne R_0(q)$. Also $\mathcal Q_0(q)\ne0$
and $R_0(q)>0$.

*Height.* Multiply $\mathcal Q_v(q)$ and $(1-u)\mathcal P_v(q)$ by
the integer $4K(K-1)(8K-1)3^{d(m+4)}$. The results $f(v)$ and $g(v)$
are integer polynomials of degree at most 3 whose coefficients have
$O(kd)$ bits, and $(F,G)$ is $(f(v_*),g(v_*))$ divided by its
greatest common divisor. By the last paragraph $g/f$ takes different
values at $v_*$ and at 0, so $f$ and $g$ are not proportional. The
source then uses a general estimate, which is quoted here and not
derived. Let two integer polynomials of degree at most 3, not
proportional, have coefficients of at most $\mathcal H$ in absolute
value. Once their common polynomial factor is removed, the greatest
common divisor of their values at an integer $v$ is at most
$\mathcal H^{O(1)}$, by the resultant, and for large $v$ one of the
two values is at least $v/\mathcal H^{O(1)}$. With
$\log_2v_*=k(t+1)$ this is the bound for $\max(|F|,|G|)$. The second
reader makes the constants explicit: the coefficients of $f$ and $g$
are below $2^{9kd}$, and the loss is at most $220\,kd$ bits.

*Precision.* $v_*$ is a power of 2, so
$f(v_*)y+g(v_*)\equiv f(0)y+g(0)$ modulo $2^{k(t+1)}$. The integer
$f(0)y+g(0)$ is a nonzero multiple of $y+(1-u)R_0(q)$, which is
positive at the least follower $y\le2^\tau$, and it has $O(kd)$
bits. So for large $t$ its valuation, which is $O(kd)$, is the
valuation of $f(v_*)y+g(v_*)$, and division by the common divisor can
only lower it. For the exact value the source notes that
$(1-u)R_0(q)$ is a 2-adic unit, so that $F$ and $G$ are odd and
$v_2\bigl(G/F-(1-u)R_0(q)\bigr)\ge k(t+1)-O(kd)$. In the display for
$H_\infty-R_0$ the two terms in the bracket have the valuations
$3(d+1)$ and $k$ at $q$, which differ because $k\equiv1\pmod3$. For
$3(d+1)<k$ this gives

$$
v_2\bigl((1-u)(H_\infty-R_0)(q)\bigr)=k+(d+1)(3k+5),
$$

which is below $\tau$. Also $H_\infty(q)-H(q)=2^{s_M}q^M/(1-2q)$ has
the valuation $\tau$. So $G/F-(1-u)H(q)$ has the valuation
$k+(d+1)(3k+5)$. Since $y+(1-u)H(q)$ is divisible by $2^\tau$ at
every follower, $Fy+G$ has that valuation too. This needs
$k>3(d+1)$ and $k(t+1)$ large against $kd$; that is where "large $t$"
enters, and the first row of the table shows that it is needed.

*Argument for (iii).* The first $k+1$ blocks are $d$ odd letters and
one even letter. With $S=2^{d+1}$ and $c=3^d-2^d$ such a block gives
$S\,[(3^d-S)\,y_{i+1}+c]=3^d\,[(3^d-S)\,y_i+c]$. So the positive
integer $(3^d-S)\,y+c$ is divisible by $S^{k+1}$, and it is below
$2\cdot3^dy$. Hence $2\cdot3^dy>2^{(d+1)(k+1)}$, which is (iii).

*What it does not give.* The statement is about the rows of full
contact at the three degrees $m$, $m-1$ and $m-2$. The reduced row
before those has the degree $k+2$ and the quotient $R_0$. Its two
polynomials have the constant coefficient 1 and values below 3 at
$q$, and its contact is $3k+2$. The source derives from it that, for
every $t\ge1$, every positive integer follower has

$$
\log_2(y+1)>k+(d+1)(3k+2)+\min(3(d+1),k)-(k+3)\,d\log_23-\log_23 ,
$$

which is more than a third of $\tau$ in the limit. So on these words
a row of an earlier order is cheap and gives a floor. The report
closes one way of bounding the row at a chosen order: dividing its
coefficients, or its two values, by their common factor. It says
nothing about a linear floor for the even steps, and nothing about
other ways of using rows. The second reader checked the statements
of this paragraph and those on the degrees $m-1$ and $m-2$; their
arguments are not restated here.

**Denominators chosen term by term, with one value: a short form
that is refuted, and a full form that a second reader judged to
stand.**

*Report, not derived here.* The statement was read twice. A second
reader was given it in a short form, without the write-up, and
refuted that form. Another reader then read the write-up in full,
with the first reader's report beside it, and judged the statement of
the write-up to stand. That statement has three conditions that the
short form lacks. It is given below in the wording of the reader who
judged it, which fixes the order of the choices and writes out the
terms that the write-up leaves as $o(T)$. The short form comes first,
with its refutation, so that it is not taken up again. The paragraphs
after the argument say what the reader of the write-up checked and
did not check.

*The short form, which is false.* "There are words of $T=1000m$
letters with at most $T/100$ even letters such that, if integer
polynomials $Q_j$, one for each term of the polynomial $F$ of L13540,
share one value $z$ with $|z|\le2^{T/101}$, then some $Q_j$ has a
coefficient above $2^{0.623\,T}$."

*The counterexample,* by the first of the two readers. On every word
take $Q_j=1$ for every term. These polynomials share the value 1 at
every point, and their largest coefficient is 1. Asking for
polynomials that are not constant does not repair the short form.
With $x=B/A$ the point of L13540, the polynomials $Q_j=1+(AX-B)$
share the value 1 at $x$, and their coefficients are at most $A=3^d$,
which is below $2^{0.623\,T}$ whenever $d\le T/3$. The reader adds
that the short form names no contact for the family, no normalization
and no condition of leaving the line of a follower, so that no lower
bound for coefficients follows from it. The reader of the write-up
went through both examples again and agrees.

*The three conditions of the full form.* The common value is the
integer $z=A^hQ_j(x)$, and the bound $2^{T/101}$ is on that integer.
The polynomial $P$ below has degree at most $h$. And the family
leaves the line of the least positive follower. The counterexample
does not meet them. For $Q_j=1$ and for $Q_j=1+(AX-B)$ the common
value is $z=A^h$, which is above $2^{T/101}$ when $h\ge7M/20$. For
$Q_j=1$ the polynomial $P$ is $F$ itself, whose degree on the words
of the statement is above $h$ once $M$ is large. So the refutation of
the short form leaves the full form untouched.

*The setting.* Take a word of $T$ letters, a divisor $d$ of $T$,
$M=T/d$, $A=3^d$, $B=2^d$ and $x=B/A$. As in L13540 write
$p_j-j=dl_j+r_j$ with $0\le r_j<d$ for the even positions
$p_0<\cdots<p_{s-1}$, and $F=\sum_{j<s}a_jX^{l_j}$ with
$a_j=2^{j+r_j}3^{d-r_j}$. Then $F(x)=A\sum_j3^j(2/3)^{p_j}$. Put
$Z=A(n+1)$ for a follower $n$. By the identity (3) of the page on
barriers, $Z+F(x)$ is $A\,2^T/3^{T-s}$ times the integer $y+1$, where
$y$ is the term of the orbit of $n$ after the $T$ letters. So it is
$2^T$ times a rational with odd denominator. A row of L13540
multiplies every term of $F$ by one polynomial $Q$. Here each term
has its own, and two terms with the same exponent $l_j$ may have
different ones: integer polynomials $Q_j$ of degree at most $h$, all
with the same value $z=A^hQ_j(x)$, which is an integer. Put

$$
P=\Bigl[\sum_{j<s}a_jX^{l_j}Q_j\Bigr]_{<M},\qquad p=A^hP(x),
$$

where the bracket keeps the terms of degree below $M$, and suppose
that $P$ has degree at most $h$, so that $p$ is an integer. The
family *leaves the line of $n$* when $p+Zz\ne0$. Clause (a) of L13540
puts every row on that line when $n$ has few bits.

*Statement, in the wording of the reader who judged it.* For every
$m\ge1$ put $T=1000m$, and let $W_m$ be the word of $T$ letters that
is built below, with $n$ its least positive follower. (i) $W_m$ has
$s$ even letters with $2\le s\le T/100$. Every positive integer that
follows it has at least $0.33\,T$ bits, and $n$ has at most
$0.99\,T+2$ bits. (ii) Take any values of $m$ that tend to infinity,
and for each of them a divisor $d$ of $T$, such that $d/T$ tends
to 0. Then for all late terms of this sequence two things hold, for
every integer $h$ with $7M/20\le h\le3M/5$ at once. For every degree
$c$ from $h$ to $M-1$ there is a term of $F$ with $l_j\le c<l_j+h$.
And every family $Q_j$ as in the setting, with $|z|\le2^{T/101}$ and
with $P$ of degree at most $h$, that leaves the line of $n$ has a
coefficient above $2^{0.623\,T}$ in absolute value. The case $z=0$ is
included. The word is the same for every $d$ and every $h$. How late
a term must be can depend on the sequence of the $d$.

*The word.* Put $b=330m$. Take the word of $3b+2=990m+2$ letters
whose only even letters are at the positions $b$ and $2b$, counted
from 0. Let $n$ be its least positive follower, and let $W_m$ be that
word with the next $10m-2$ letters of the orbit of $n$ added. It has
at least 2 and at most $2+(10m-2)=T/100$ even letters. The followers
of the first word are one class modulo $2^{990m+2}$, and its first
letter is odd, so $n<2^{990m+2}$. Adding letters of the orbit of $n$
keeps $n$ the least positive follower. Over the first $b$ odd letters
a follower $n'$ has $2^b\,(y'+1)=3^b\,(n'+1)$, where $y'$ is its term
after them. That term is even, so $2^b$ is the exact power of 2 in
$n'+1$. Hence $n'\ge2^b-1$, which has $b=0.33\,T$ bits.

*Argument.* Put $S=\sum_ja_j$ and $D=\sum_ja_jX^{l_j}Q_j$, and let
$H$ be the largest absolute value of a coefficient of the $Q_j$.
There are four facts.

- *The degrees.* The first two exponents are
  $l_0=\lfloor0.33\,M\rfloor$ and $l_1=\lceil0.66\,M\rceil-1$. For
  $M\ge100$ and $h\ge7M/20$ this gives $l_0\le h$,
  $l_1-l_0<0.33\,M+1\le h$ and $l_1+h\ge1.01\,M-1\ge M$. So the
  degrees from $l_j$ to $l_j+h-1$, for the first two terms, hold
  every degree from $h$ to $M-1$. This says that a term may have a
  coefficient at that degree; a chosen $Q_j$ can have the coefficient
  0 there.
- *Sizes.* $S\le A\,(2^s-1)$, $0<F(x)\le S$ and $Z\le A\,2^{0.99T+2}$.
- *The tail.* $A^hD(x)=zF(x)$, and $D-P$ has only terms of degree at
  least $M$. The term of degree $k\ge M$ of $a_jX^{l_j}Q_j$ is at
  most $a_jHx^k$ in absolute value at $x$. So
  $|p-zF(x)|\le A^hHS\,x^M/(1-x)$. Each such term, times $A^h$, is
  $B^M=2^T$ times a rational with odd denominator, because $A$ is
  odd. So $p-zF(x)$ is too.
- *The multiple.* $p+Zz=(p-zF(x))+z\,(Z+F(x))$ is an integer, and it
  is $2^T$ times a rational with odd denominator. So it is a multiple
  of $2^T$. It is not 0, so $|p+Zz|\ge2^T$.

Since $0.99+1/101=1-1/10100$,

$$
(Z+F(x))\,|z|\le2^{T/101}A\,(2^{0.99T+2}+2^{T/100})
\le2^{(1-1/10100)\,T+d\log_23+3},
$$

which is below $2^{T-1}$ as soon as $d\log_23+4<T/10100$. That holds
for all late terms, because $d/T$ tends to 0. Then
$|p-zF(x)|>2^{T-1}$. With $x^M=2^T/A^M$, $1-x\ge1/3$, $M-h\ge2M/5$
and $S<A\,2^{T/100}$, the bound on the tail gives

$$
H>\frac{(1-x)\,A^{M-h}}{2S},\qquad
\log_2H>\bigl(\tfrac25\log_23-\tfrac1{100}\bigr)T-(d+1)\log_23-1 .
$$

The coefficient of $T$ is $0.62398500028...$, and
$2^{1584}<3^{1000}$ already puts it above $0.6236$. What is taken off
is of smaller order than $T$, so the right side is above $0.623\,T$
for all late terms. The argument does not give the best exponent.

*What the reader of the write-up checked, and did not.* The reader
read the argument of the write-up in full and found each step
correct: the word and the bits of its followers; the terms of $F$,
the identity for $Z+F(x)$ and the degrees; the tail and the multiple
of $2^T$; and the two displays above. The reader looked up the three
claims that the write-up cites, each at its tier:
[[theory/g0_cycles/L118_joint_local_blindness/_index|part (A) of L118 (tier 0), by which the 2-adic integers that follow a word of $N$ letters are one class modulo $2^N$]],
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|clause (f) of L13535 (tier 0), by which the power of 2 in $y$ plus the series of a word is the first position at which the orbit of $y-1$ leaves the word]],
and L13540 for the terms of $F$. L13540 takes $d\ge2$, and the
reader's identities cover $d=1$ as well. The reader did not go
through the proofs of those three claims again, did not use the
programs of the source, and ran no proof assistant.

*Computed by that reader, not rerun.* With a program of the reader's
own, in exact arithmetic, the reader rebuilt the least follower at
four lengths, ran the word again on $n$ and on $n+2^T$, and checked
the identity for $Z+F(x)$ as an equality of integers. For each $d$ in
the table the reader tested every degree at the least $h$, and the
bound for $H$ at the largest $h$. The last column is the least
value, over those $d$, of the integer part of
$\log_2\bigl((1-x)A^{M-h}/(2S)\bigr)$.

| $T$ | even letters | bits of $n$ | $d$ | least integer part |
|---:|---:|---:|---|---:|
| 512,000 | 2,618 | 506,881 | 2, 4, 8, 10, 20, 25 | 321,942 |
| 1,010,000 | 5,023 | 999,902 | 1, 4, 16, 25, 40, 50 | 635,236 |
| 1,600,000 | 8,015 | 1,584,000 | 2, 10, 32, 64, 80 | 1,006,269 |
| 2,176,000 | 10,785 | 2,154,242 | 125 | 1,368,777 |

Each entry of the last column is above $0.623\,T$. The inequality for
$(Z+F(x))\,|z|$ fails at the length 1,000 with $d=2$ and at the
length 512,000 with $d=64$, so the statement is for late terms only.
The reader also built families that leave the line, at the least and
at the largest $h$, for $d=50$ and $d=80$ at the two middle lengths,
and checked each step of the argument on them. At the length
1,010,000 with $d=50$ and $h=12{,}120$ the largest coefficient had
640,403 bits for $z=0$ and 1,001,994 bits for $z=6^{50}$. At the
length 1,600,000 with $d=80$ and $h=12{,}000$ it had 1,014,502 bits
for $z=0$ and 1,587,332 bits for $z=6^{80}$. So the conditions of the
statement can be met.

*Each condition is needed,* by the same reader, on the word of length
1,010,000 with $d=50$, $M=20{,}200$ and $h=12{,}120$. Without the
bound on $z$: put $r=h-l_0=5454$ and $q=M-l_1=6869$, and take
$Q_0=B^{q-r}X^r$ and $Q_j=A^{q-r}X^q$ for every other term. They
share the value $z=A^{h-r}B^q$, which is above $2^{T/101}$. Only the
first term stays below the degree $M$, at the degree $h$, and
$p+Zz>0$. The largest coefficient has 112,137 bits, and $0.623\,T$ is
629,230. Without the bound on the degree of $P$: take
$Q_1=(AX-B)X^{M-l_1-1}$ and every other $Q_j=0$. Then $z=0$, the
largest coefficient is $A$, and $P=-a_1BX^{M-1}$, so that $p$ is not
0 and is not an integer. Without leaving the line: take $Q_0=AX-B$
and every other $Q_j=0$. Then the largest coefficient is $A$, $z=0$,
$P$ has the degree $l_0+1\le h$, and $p=0$.

*What it does not give.* The bound is on the coefficients of the
$Q_j$ before they are evaluated, at the full length, where $dM=T$,
and with the line of the least positive follower. By the first
example of the last paragraph it does not extend to common values
above $2^{T/101}$. A contact at an earlier length, and the size of
the values after a common factor is divided out, need arguments of
their own. The same reader checked where the argument stops for other
followers of the word. At the follower $n+2^T$ the bound on $Z$ is
lost. At a rational follower with an odd denominator, $p+Zz$ need not
be an integer. A 2-adic follower has no size. These words have
positive followers, so the statement excludes no orbit, and no linear
floor for the even steps follows from it. The working notes of the
source add a converse: when every degree from $h$ to $M-1$ is reached
as in the statement, the pairs $(p,z)$ of the families with $P$ of
degree at most $h$ contain $L$ times every pair of integers for which
$p-zF(x)$ is $2^T$ times a rational with odd denominator, where $L$
is the least common multiple of the $a_j$. The reader of the write-up
did not read that derivation, and it is not restated here.
