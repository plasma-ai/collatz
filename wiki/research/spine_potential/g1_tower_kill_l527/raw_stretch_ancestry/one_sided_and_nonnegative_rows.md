---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_and_nonnegative_rows
title: Reports on rows with a one-sided ratio and rows with nonnegative coefficients
desc: |
  Two reports, not derived here, beside the page on barriers for
  certificates. Determinants of prefix sums of a word give affine
  rows; in one symmetric family the ratio lies between 0 and a prefix
  sum, and on a sparse periodic word no such row excludes one fixed
  integer. Rows from a truncated product: an index bound, a short
  signed row that vanishes at small followers, a cutoff for
  nonnegative rows, two divisions. A second reader judged both and
  repaired the second.
tags: []
sources: []
created: 2026-12-04T03:42:05Z
updated: 2026-12-04T03:42:05Z
---

# Reports on rows with a one-sided ratio and rows with nonnegative coefficients

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|..]]

***

**This page holds two reports that are not derived here, on two ways
of making affine rows from a word: determinants of its prefix sums,
and truncated products with its series. On a periodic word that is as
sparse as one likes, the rows of one symmetric family of
determinants, and the rows that come from multipliers with
nonnegative coefficients, exclude no integer from a fixed one on,
while one signed row does.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates has the propositions that these reports stand beside, the identity (3), and the row that pays on the periodic word]].
Propositions named by number on this page are those of that page.
The page excludes no word and proves nothing about an orbit.

**Standing.** Each statement is given in the form in which a second
reader stated it, and each argument is restated here in one notation.
The two working texts were written with the outside model
`gpt-6.2-astra`. The second reader was another session of that model,
charged to assume each text wrong and to find where. It checked each
proof step by step, tested it with programs of its own, and judged
that the first text stands as written and that the second stands
after two repairs, which the report on it names. That reader is
independent of this page's author by model family and not of the
writers. This page's author, Claude Fable 5.2, followed each argument
as it is written here; one constant came out differently, and the
place says so. No program in the repository checks these reports.
They have no tier, and they add nothing to the tier of any claim.

## The setting

The letters of this page are its own. $T$ is the shortcut map,
$T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd $x$. A word has $N\ge1$
letters, numbered from 0, with its even letters at the places
$0\le t_0<\cdots<t_{E-1}<N$; put $t_E=N$. As on the page on barriers,
a number with odd denominator *follows* the word when its parity word
begins with it. On this page a follower is a positive integer $n$
unless a line says otherwise, $y$ stands for $n+1$, and $y$ is said
to follow the word when $n$ does. Write $R$ for the ring of the
rational numbers with odd denominator, and put

$$
S_j=\sum_{k<j}2^{t_k}3^{k-t_k}\quad(0\le j\le E),\qquad
H_M=\sum_{k:\ t_k<M}2^{t_k}3^{k-t_k}\quad(0\le M\le N).
$$

$S_j$ is the sum over the even letters before the even letter number
$j$, and $H_M$ is the sum over the even letters before the place $M$.
So $S_j=H_{t_j}$ and $S_E=H_N$. The $S_j$ are the partial sums
$F_{<j}$ of the section "Heights estimated block by block" of the
page on barriers.

**The class of a word.** For a follower and a cut $0\le M\le N$, with
$e$ even letters before $M$,

$$
y+H_M=2^M3^{-(M-e)}\bigl(T^M(n)+1\bigr).
$$

This is the identity (3) of the page on barriers at the length $M$,
and
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|Lemma 1.1 of the proof of L13534 (tier 0) is the same identity]].
So $y+H_M\in2^MR$, and $y+S_j\in2^{t_j}R$ for every $j\le E$.
Conversely, let an integer $y$ have $y+H_M\in2^MR$ with $M\ge1$.
Modulo 2 the term of an even letter at the place 0 is 1, and every
other term of $H_M$ is even. So $n=y-1$ has the parity of the first
letter. Let $y'=T(n)+1$, and let $H'$ be the sum, at the cut $M-1$, of
the word without its first letter. If the first letter is even, then
$y'=(y+1)/2$ and $H'=(H_M-1)/2$. If it is odd, then $y'=3y/2$ and
$H'=3H_M/2$. In both cases $y'+H'\in2^{M-1}R$, and induction on $M$
shows that $n$ follows the first $M$ letters. So the integers $y$
that follow the first $M$ letters are one class modulo $2^M$, which
holds positive integers as large as one likes.
[[theory/g0_cycles/L118_joint_local_blindness/_index|Part (A) of L118 (tier 0) has the class]],
and
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|clause (f) of L13535 (tier 0) has the converse in another form]].
Neither report uses more than this about an orbit.

**Rows and the strict size test.** A *row* is a pair of integers
$(a,b)$, read as the form $a+bY$. It has *precision* $m$ at the cut
$M$, where $0\le m\le M\le N$, when $a-bH_M\in2^mR$. Then $2^m$
divides $a+by$ at every $y$ that follows the first $M$ letters. So an
integer $y$ with $0<|a+by|<2^m$ does not follow them: the row
*excludes* $y$, by the *strict size test*. In the start $X=n$ the form
is $(a+b)+bX$, a form of degree one of the page on barriers. Rows
that between them exclude every integer $2\le y\le Y_0$ certify that
every follower has $y>Y_0$.

## Determinants of prefix sums

Each entry of the matrices of this section is $Y+S_j$ for a label
$j$, and $2^{t_j}$ divides its value at a follower.

*Report: the rows of a symmetric family have a one-sided ratio, and on
a periodic word no row with such a ratio excludes one fixed integer.*
Four statements.

1. *The row of an array.* Let $r\ge1$, let $L_{hk}\in\{0,\dots,E\}$
   be labels for $1\le h,k\le r$, and let $D$ be a positive odd
   integer such that every $DS_j$ is an integer. Then
   $F(Y)=\det[D(Y+S_{L_{hk}})]$ is $A+BY$ with integers $A$ and $B$.
   Let $m_0$ be the least value of $\sum_ht_{L_{h,\pi(h)}}$ over the
   permutations $\pi$. If $F\ne0$, put $g=\gcd(A,B)$,
   $(a,b)=(A,B)/g$ and $K=m_0-v_2(g)$. If $K\ge0$, then
   $a-bS_E\in2^KR$, and the row $(a,b)$ has the precision $M$ at
   every cut $M\le\min(N,K)$.
2. *A symmetric family.* Let $1\le r\le E+1$, choose labels
   $0\le i_1<\cdots<i_r\le E$ and $0\le\ell_j\le i_j$, and take the
   array with $\ell_j$ at the diagonal place $j$ and $i_{\max(h,k)}$
   at the place $(h,k)$, $h\ne k$. Then $F$ has exactly one root,
   and with the sign that makes $b>0$ the ratio of its row lies
   between 0 and the last prefix sum used: $0\le a/b\le S_{i_r}$.
3. *A periodic word.* Let $d\ge3$, let the even letters be at the
   multiples of $d$, and put $P=3^{d-1}$ and $Q=P-2^d$. Let $(a,b)$
   be a row with $b>0$ and $0\le a/b\le S_h$ for some $h\ge0$, of
   precision $m$ at some cut $M$. Then $0<bP-aQ\le bP$, $2^m$ divides
   $bP-aQ$, and $a+bP\ge2^m$. So no such row excludes $y=P$, at any
   cut and with any precision.
4. *Outside the family.* On the same word, with $E\ge2$ even letters
   among its $N$ letters, the array with the rows of labels
   $(E-2,E-1)$ and $(E-1,E)$ has the row $(P,Q)$, of precision $N$.
   Its ratio $P/Q$ is above every prefix sum, and it excludes $y=P$
   as soon as $P(1+Q)<2^N$.

**What the statements say.** On the word of statement 3 one letter in
$d$ is even, at the lengths that are multiples of $d$, so for a given
$c>0$ a $d$ with $1/d\le c$ gives a word with at most that share of
even letters. A certificate that every follower of the first $N$
letters has $y>2^{\delta N}$ has to exclude every integer
$2\le y\le2^{\delta N}$, and for $N\ge(\log_2P)/\delta$ the integer
$P$ is one of them. By statements 2 and 3 the rows of the symmetric
family do not give such a certificate on this word, even with a
different row and a different cut for each $y$. The integer $P$ is a
test value and not a follower: $P-1$ follows exactly the first
$v_2(Q+1)$ letters of the word, and that number is 1 for odd $d$ and 2
for even $d$. Statement 4 says that the barrier is about the family
and not about determinants of prefix sums. The row $(P,Q)$ is on
file: under Proposition 10, the page on barriers has it at $d=100$ as
the form $DX+D+3^{99}$ with $D=3^{99}-2^{100}$.

**The argument.** *Statement 1.* The matrix is $DY$ times the matrix
of ones plus the matrix of the integers $DS_{L_{hk}}$. The
determinant is linear in each column, and a term in which two columns
are taken from the matrix of ones vanishes. So $F$ has degree at most
one, with integer coefficients. At a follower the entry with the
label $j$ lies in $2^{t_j}R$, so every product of the expansion lies
in $2^{m_0}R$, and $F(y)$ is an integer multiple of $2^{m_0}$. At
$Y=-S_E$ the entry with the label $j$ is $-D(S_E-S_j)$, a sum over
the even letters from the place $t_j$ on, or 0 when $j=E$. It also
lies in $2^{t_j}R$, so $F(-S_E)\in2^{m_0}R$, and division by $g$
gives $a-bS_E\in2^KR$. For $M\le\min(N,K)$ the sum $S_E-H_M$ runs
over the even letters from the place $M$ on and lies in $2^MR$. So
$a-bH_M=(a-bS_E)+b(S_E-H_M)\in2^MR$. When $K\ge1$ the coefficient
$b$ is odd, because $a$ and $b$ have no common factor; and the values
of the row at two followers that differ by $2^N$ differ by $2^Nb$, so
no row has a precision above $N$ at every follower.

The division by $g$ cannot be left out of the precision. On the
periodic word with $d=3$ and $N=9$ the array with the rows of labels
$(1,2)$ and $(2,3)$ has $m_0=12$, $v_2(g)=3$ and $(a,b)=(9,1)$, and
$y=503$ follows the word with $9+503=2^9$. A precision of 12 would
exclude that follower.

*Statement 2.* Put $\sigma=S_{i_r}$, let $u$ be the vector of $r$
ones, and let $v_j$ have ones at its first $j$ places and zeros after
them. Without the factor $D$ the matrix is $(Y+\sigma)uu^T-K_0$ with

$$
K_0=\sum_{j=1}^{r-1}\bigl(S_{i_{j+1}}-S_{i_j}\bigr)v_jv_j^T
+\operatorname{diag}\bigl(S_{i_j}-S_{\ell_j}\bigr).
$$

Indeed the place $(h,k)$ of the sum holds the differences with
$j\ge\max(h,k)$, which add up to $\sigma-S_{i_{\max(h,k)}}$, and the
diagonal term turns $S_{i_j}$ into $S_{\ell_j}$. The quadratic form
of $K_0$ at a vector $x$ is

$$
\sum_{j=1}^{r-1}\bigl(S_{i_{j+1}}-S_{i_j}\bigr)(x_1+\cdots+x_j)^2
+\sum_{j=1}^{r}\bigl(S_{i_j}-S_{\ell_j}\bigr)x_j^2 .
$$

The coefficients of the first sum are positive and those of the
second are not negative. If the form vanishes at an $x$ with
$x_1+\cdots+x_r=0$, then every sum $x_1+\cdots+x_j$ is 0 and $x=0$.
So $-K_0$ is negative semidefinite, and negative definite on the
hyperplane orthogonal to $u$.

Take an orthonormal basis whose last vector is $u/\sqrt r$. In it
the matrix has a block on that hyperplane which does not depend on
$Y$ and is negative definite, cross terms which do not depend on $Y$,
and the last diagonal entry $r(Y+\sigma)-u^TK_0u/r$. So the
determinant is the determinant of the block times a number $c(Y)$,
the Schur complement of the block, which is an affine function of
$Y$ with the slope $r$. Hence $F$ has one root, the root of $c$. At
$Y=-\sigma$ the matrix is $-K_0$, which is negative semidefinite, so
$c(-\sigma)\le0$. At $Y=0$ the diagonal entry $j$ of the matrix is
$S_{\ell_j}\ge0$, so the matrix is not negative definite. With a
negative definite block, a negative $c(0)$ would make it negative
definite. So $c(0)\ge0$. The root therefore lies in $[-\sigma,0]$,
and it is $-a/b$. For $r=1$ the root is $-S_{\ell_1}$.

*Statement 3.* Put $\rho=2^d/P$. Then $0<\rho<1$, because $2^3<3^2$
and each further step multiplies the two sides by 2 and by 3. Also
$v_2(\rho)=d$, and $P$ and $Q$ are positive odd integers with no
common factor. The even letter number $k$ is at the place $kd$ and
has the term $2^{kd}3^{k-kd}=\rho^k$. A cut $M$ has
$j=\lceil M/d\rceil$ even letters before it, so with $R_*=P/Q$, the
sum of the series $\sum_k\rho^k$ both in the real numbers and in the
2-adic numbers,

$$
H_M=S_j=R_*(1-\rho^j)<R_*,\qquad v_2(R_*-H_M)=dj\ge M .
$$

Now let $(a,b)$ be as in the statement. From $a/b\le S_h<P/Q$,
$bP-aQ>0$, and from $a\ge0$, $bP-aQ\le bP$. From $a-bH_M\in2^mR$ and
$R_*-H_M\in2^MR$, $a-bP/Q\in2^mR$, so $2^m$ divides the integer
$bP-aQ$. Hence $bP\ge2^m$ and $a+bP\ge2^m$. The followers of the
first $N$ letters are the $y$ with $Qy+P\equiv0$ modulo $2^N$. For
$y=P$ this number is $P(Q+1)$, with $Q+1=3^{d-1}+1-2^d$, and
$3^{d-1}+1$ is 2 modulo 8 for odd $d$ and 4 modulo 8 for even $d$.

*Statement 4.* Let $j=E-1$. The determinant of the array, without
the factor $D^2$, is $(Y+S_{j-1})(Y+S_{j+1})-(Y+S_j)^2$. With
$S_{j-1}=S_j-\rho^{j-1}$ and $S_{j+1}=S_j+\rho^j$ it is

$$
(\rho^j-\rho^{j-1})(Y+S_j)-\rho^{2j-1}
=-\rho^{j-1}(1-\rho)\Bigl(Y+S_j+\frac{\rho^j}{1-\rho}\Bigr)
=-\frac{\rho^{j-1}}{P}\,(P+QY),
$$

because $S_j+\rho^j/(1-\rho)=1/(1-\rho)=P/Q$. So the row is $(P,Q)$
and $v_2(g)=(j-1)d$. The two assignments cost $t_{j-1}+t_{j+1}$ and
$2t_j$, that is $(E-2)d+N$ and $2(E-1)d$, and the first is the
smaller because $N\le Ed$. So $K=m_0-v_2(g)=N$. The label rule of
statement 2 does not hold for this array, whose off-diagonal label is
below a diagonal one, and the integer $bP-aQ$ of statement 3 is 0
for it.

**Figures.** They are the second reader's, and no program for them is
in the repository.

- *One array.* For $N=64$, even letters at the places 5, 12, 23 and
  40, and the array with the rows of labels $(0,1,2,3)$, $(1,2,3,3)$,
  $(2,3,3,4)$ and $(3,3,4,4)$: $m_0=125$, with one assignment of that
  cost, $v_2(g)=64$, and the row is
  $(a,b)=(487121390688,\,3130325207417)$ with the precision 61. The
  least $y$ that follows the word is 11631496613371431072, and the
  row takes there the value $2^{61}$ times the odd integer
  15790479622131. This array is symmetric and has $a/b>S_E$, so
  statement 2 does not extend to every symmetric array of labels.
- *Tests.* The second reader evaluated 126 arrays with no condition
  and 245 arrays of the family of statement 2, of orders up to 7 on
  words of up to 321 letters, and 4,061 cuts of periodic words of up
  to 2079 letters.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand as
written. It recomputed the array at $N=64$ and added the example at
$d=3$ and $N=9$, the remark that the array at $N=64$ has
$a/b>S_E$, and the precision of the row of statement 4. This page's
author followed the argument as it is written above; with a program
of its own that is not in the repository it repeated the array at
$N=64$ and its least follower, the example at $d=3$, and the place
where $P-1$ leaves the word for $d=3,4,5,6,10$. What the report does
not give: no bound for the rows of arrays outside the family of
statement 2, and no sparse word that a small integer follows; $P$ is
a value at which the test fails, not a follower.

## Rows from the truncated product with the series of the word

Put $\phi(X)=\sum_{k<E}3^{k-t_k}X^{t_k}$, so that $\phi(2)=S_E$.
Identify an integer polynomial $q$ of degree below $N$ with its
vector of coefficients in $\mathbb Z^N$. Write $[f]_{<N}$ for the
part of $f$ of degree below $N$, and put

$$
p=[\phi q]_{<N},\qquad
L=\{q\in\mathbb Z^N:\ p\in\mathbb Z[X]\},\qquad
W_q=\sum_{i<N}2^i|q_i| .
$$

A $q\in L$ gives the row $(p(2),q(2))$. The terms of $\phi q$ that the
truncation drops have degree at least $N$ and coefficients in $R$, so
$p(2)-\phi(2)q(2)\in2^NR$: the row has the precision $N$ at the cut
$N$. For a cut $M$ write $\phi_M$ and $L_M$ for the same objects made
from the first $M$ letters.

*Report: an index bound, a short signed row that vanishes at small
followers, a cutoff for multipliers with nonnegative coefficients, and
two divisions.* Five statements.

1. *The index.* $[\mathbb Z^N:L]\le3^{\lfloor N^2/4\rfloor}$ for
   every word, with equality for the word whose one even letter is at
   the place $\lfloor N/2\rfloor$.
2. *A short signed row.* Let $N\ge1024$ and
   $E\le\lfloor N/64\rfloor$. Then there is a nonzero $q\in L$, with
   coefficients of either sign, such that
   $(2^{N/16}+\phi(2))\,W_q<2^N$. For every such $q$ and every
   follower with $2\le y\le2^{N/16}$, $p(2)+y\,q(2)=0$.
3. *Nonnegative coefficients.* Take the periodic word of the last
   section, with $d\ge3$, $P=3^{d-1}$ and $Q=P-2^d$, and a cut
   $M\ge1$. Let $q\in L_M$ be nonzero with no negative coefficient,
   and let $(a,b)$ be $(p(2),q(2))$ divided by any positive common
   divisor. Then $b>0$ and $0\le a/b\le H_M<P/Q$. If $(a,b)$ has the
   precision $m$ at the cut $M$, then $0<Pb-Qa\le Pb$, $2^m$ divides
   $Pb-Qa$, and $b\ge2^m/P$; so $0<a+by<2^m$ at a positive $y$ needs
   $y<P$. More exactly $a\ge b$, and the test needs $y+1<2^d$. For
   $M\ge d$ the multiplier $q=X^{M-d}$ gives the row $(1,1)$ of
   precision $d$, which excludes every $2\le y\le2^d-2$. For $M>d$
   the multiplier $q=P-X^d$, which has a negative coefficient, gives
   $p=P$ and the row $(P,Q)$.
4. *One division.* For an integer $y$ let $V$ be the truncated
   quotient $[(\phi+y)/(2-X)]_{<N}$, let $L_V$ be the set of the
   $q\in\mathbb Z^N$ with $[Vq]_{<N}\in\mathbb Z[X]$, and put
   $\kappa=N-\min(N,v_2(y+\phi(2)))$. Then $L_V$ is the set of the
   $q\in L$ with $2^\kappa\mid q(2)$, and its index in $\mathbb Z^N$
   is $2^\kappa[\mathbb Z^N:L]$. At a follower $\kappa=0$, the
   coefficient of $X^j$ in $V$ is the positive number
   $(y+H_{j+1})/2^{j+1}$, and for $q\in L$ the coefficient of $X^j$
   in $Vq$ is an integer whose absolute value is at most
   $(y+\phi(2))\,2^{-j-1}W_q$, for every $j<N$.
5. *Two divisions.* At a follower put $z=(y+\phi(2))/2^N$, which lies
   in $R$. For an integer polynomial $q$ of degree below $N$, the
   coefficients of $[(\phi+y)q/(2-X)^2]_{<N}$ lie in $R$ exactly when
   $(\phi'(2)-N2^{N-1}z)\,q(2)\in2^NR$. They are integers exactly when
   $q\in L$ as well.

**What the statements say.** By statement 1 the index of $L$ is
small enough for the box principle to give a short $q$ on a sparse
word, and statement 2 gives one. But the row of that $q$ vanishes at every
small follower, and nothing shows that it is not zero at a small
integer that does not follow; so it excludes nothing by itself. By
statement 3 the multipliers with no negative coefficient give rows
whose ratio is at most a prefix sum, as in the last section, and on
the periodic word such rows exclude nothing from $2^d-1$ on, at every
cut and after any division by a common factor; one multiplier with a
negative coefficient gives the row that pays. Statements 4 and 5 say
exactly what dividing by $2-X$ once and twice asks of $q$; at a
follower the first division asks nothing beyond $q\in L$.

**The argument.** *Statement 1.* Let
$\theta=\max(\{t_k-k:k<E\}\cup\{0\})$. Then
$3^\theta\mathbb Z^N\subseteq L$, so the index is a power of 3 and
can be computed over the ring of the rationals with denominator prime
to 3. The map $q\mapsto p$ has a matrix with rows and columns
$0,\dots,N-1$, whose entry at the place $(i,j)$ is $3^{k-t_k}$ when
$i-j=t_k$ and 0 otherwise. A nonzero entry has the 3-adic valuation
$k-t_k\ge-t_k=j-i$. Multiply the matrix by a power of 3 that makes it
integral, bring it to a diagonal form over that ring by taking an
entry of least valuation as a pivot and clearing its row and column,
again and again, and divide by the power of 3. Let
$\lambda_1\le\cdots\le\lambda_r$ be the valuations of the nonzero
diagonal entries. Each diagonal coordinate asks for its own
divisibility, so the index is $3^e$ with
$e=\sum_i\max(0,-\lambda_i)$. The operations are invertible, so they
keep the fractional ideal of the minors of each order, and
$\lambda_1+\cdots+\lambda_k$ is the least valuation of a minor of
order $k$. A minor with the rows $I$ and the columns $J$, of $k$
elements each, is a sum of products of valuation at least
$\sum J-\sum I$, and

$$
\sum J-\sum I\ \ge\ \frac{k(k-1)}2-\frac{k(2N-k-1)}2=-k(N-k).
$$

So with $k$ the number of negative $\lambda_i$,
$e=-(\lambda_1+\cdots+\lambda_k)\le k(N-k)\le\lfloor N^2/4\rfloor$.
For the word with one even letter, at $t=\lfloor N/2\rfloor$,
$\phi=3^{-t}X^t$, and $q\in L$ exactly when $3^t$ divides $q_j$ for
every $j<N-t$. That index is $3^{t(N-t)}$.

*Statement 2.* First, $\phi(2)=\sum_{k<E}2^k(2/3)^{t_k-k}<2^E$,
because $t_k\ge k$. Put $s=\lfloor15N/16\rfloor-3$, and take the
vectors $q$ with $0\le q_i\le\lfloor2^{s-i}/N\rfloor$ for $i<s$ and
$q_i=0$ for $i\ge s$. The logarithm to base 2 of their number is at
least $\sum_{i<s}(s-i)-s\log_2N=s(s+1)/2-s\log_2N$. For $N\ge1024$,
$s\ge59N/64$ and $\log_2N\le N/64$, so this is at least
$(59N/64)(59N/128-N/64)=3363N^2/8192$. The second reader's report
prints $3353N^2/8192$ here; this page's author gets 3363 from the same
two inequalities. Either number is above $2N^2/5$, which is above
$\lfloor N^2/4\rfloor\log_23$ because $3^5<2^8$. So by statement 1
two of the vectors lie in one class of $L$, and their difference is a
nonzero $q\in L$ with $W_q\le s2^s/N<2^s$. With $E\le N/64$,
$\phi(2)<2^{N/16}$, and

$$
(2^{N/16}+\phi(2))\,W_q<2^{1+N/16+s}\le2^{N-2}.
$$

The same computation allows $E\le\lfloor N/16\rfloor$. For the second
part, $\phi$ has no negative coefficient, so
$|p(2)|\le\phi(2)W_q$, and $|q(2)|\le W_q$. At a follower,
$p(2)+yq(2)=(p(2)-\phi(2)q(2))+q(2)(y+\phi(2))$ is an integer in
$2^NR$, and for $y\le2^{N/16}$ its absolute value is at most
$(y+\phi(2))W_q<2^N$. So it is 0.

*Statement 3.* A product of two polynomials with no negative
coefficient loses terms that are not negative when it is truncated,
so $0\le p(2)\le\phi_M(2)q(2)=H_Mq(2)$, and $q(2)>0$. Division by a
common divisor keeps the ratio. The rest of the first part is the
argument for statement 3 of the last section, with $h$ the number of
even letters before $M$; it gives $Pb\ge Pb-Qa\ge2^m$. Before the
division the precision is $M$, and after a division by $c$ it is
$M-v_2(c)$ when that is not negative. For the sharper form, the
constant coefficient of $\phi_M$ is 1 and $q$ has degree below $M$,
so $p-q$ has no negative coefficient and $a\ge b$. Then
$Pb-Qa\le(P-Q)b=2^db$, and $0<a+by<2^m$ gives
$b(1+y)<2^m\le2^db$. For $q=X^{M-d}$ every term of $\phi_Mq$ but the
first has degree at least $M$, so $p=q$, and the row is
$(2^{M-d},2^{M-d})$: division by $2^{M-d}$ leaves $(1,1)$ with the
precision $d$. For $q=P-X^d$, note that
$\phi_M=\sum_k(X^d/P)^k$ over the $k$ with $kd<M$, so
$\phi_Mq=P-X^{dJ}/P^{J-1}$ with $J=\lceil M/d\rceil$, and $dJ\ge M$.

*Statement 4.* Work prime by prime. Only 2 and 3 are in denominators.
Over the rationals with denominator prime to 3, $2-X$ is invertible
modulo $X^N$ and $yq$ is integral, so $[Vq]_{<N}$ is integral at 3
exactly when $[\phi q]_{<N}$ is. Over $R$ the coefficients of
$(\phi+y)q$ lie in $R$, and $[(\phi+y)q/(2-X)]_{<N}$ has coefficients
in $R$ exactly when $(\phi+y)q$ lies in the ideal generated by $X^N$
and $2-X$. Setting $X=2$ identifies the quotient by that ideal with
$R/2^NR$. So the condition is $(\phi(2)+y)\,q(2)\in2^NR$, which is
$2^\kappa\mid q(2)$. For the index, $L$ holds the constants
$3^\theta c$ for every integer $c$, and these have every residue
modulo $2^\kappa$ at $X=2$. At a follower $y+\phi(2)\in2^NR$, so
$\kappa=0$. Since $1/(2-X)=\sum_iX^i/2^{i+1}$, the coefficient of
$X^j$ in $V$ is the sum of the coefficients of $\phi+y$ at the
degrees $i\le j$, each times $2^{i-j-1}$, which is
$(y+H_{j+1})/2^{j+1}$. So the coefficient of $X^j$ in $Vq$ is
$2^{-j-1}\sum_{i\le j}2^iq_i\,(y+H_{j+1-i})$, and
$0\le H_{j+1-i}\le\phi(2)$ gives the bound.

*Statement 5.* Put $G=(\phi+y)q$. The coefficients of
$[G/(2-X)^2]_{<N}$ lie in $R$ exactly when $G-X^NC$ is divisible by
$(X-2)^2$ for some polynomial $C$ over $R$, and $C$ may be taken of
the form $h_0+h_1(X-2)$ with $h_0,h_1\in R$. Comparing values and
derivatives at 2, this says $G(2)=2^Nh_0$ and
$G'(2)=N2^{N-1}h_0+2^Nh_1$. The first fixes $h_0=z\,q(2)$. Since
$G'(2)=\phi'(2)q(2)+2^Nz\,q'(2)$, the second has a solution
$h_1\in R$ exactly when $(\phi'(2)-N2^{N-1}z)\,q(2)\in2^NR$. At 3 the
condition is that of statement 4.

**Figures.** They are the second reader's, and no program for them is
in the repository.

*The index.* Computed directly, the exponent of 3 is 3660 at
$N=121$ and 4096 at $N=128$ for the word with one even letter at
$\lfloor N/2\rfloor$, and 4484 at $N=137$ for the word with even
letters at 0, 9, 61 and 103.

*Rows that vanish.* On the word of $N=1024$ letters whose one even
letter is at the place 0, $q=2-X$ has $p=q$ and $p(2)=q(2)=0$; the
least $y$ that follows it is $2^{1024}-1$. On the first 128 letters
of the orbit of $n=1$, where $y=2$, the multiplier $q=3-X^2$ has
$p=X$, the inequality of statement 2 holds, and
$p(2)+y\,q(2)=2-2=0$ with neither value zero. That word has 64 even
letters and is outside the hypothesis of statement 2.

*A search over eight bases.* The working text reports a search, and
the second reader rebuilt it. It takes triangular bases of $L$ in
both orders of the coefficients, with nonnegative or with centred
residues at each pivot, for $\phi$ and, when $t_0=0$, for the inverse
of $\phi$ modulo $X^N$, in which $p$ and $q$ change places. Each
basis vector gives a row, divided by the common factor of its two
values, with the precision that is left. The *score* of a word is the
largest $Y_0$ such that the rows exclude every integer
$2\le y\le Y_0$.

| $N$, $E$ | words that begin with an even letter | least score | even letters of a word with that score | least $y$ that follows it |
| --- | --- | --- | --- | --- |
| 14, 4 | $\binom{13}{3}=286$ | 54 | 0, 3, 9, 11 | 55 |
| 22, 3 | $\binom{21}{2}=210$ | 223 | 0, 7, 17 | 740223 |

On each of the two words every earlier cut gives the same score. At
$N=22$ the row $(22115,18659)$ of precision 22 excludes 223 and does
not exclude 224. The condition on the first letter matters: the first
14 letters of the orbit of 27 have their even letters at 2, 8, 10 and
13, and $y=28$ follows them. On the periodic word with $d=10$ at
$M=60$, the two bases for $\phi$ with nonnegative residues have the
score $1022=2^{10}-2$, the bases with centred residues give the row
$(19683,18659)=(P,Q)$, whose value at $y=P$ is $367284780<2^{60}$,
and the least $y$ that follows the word is 586810414773097471, with
$v_2(1+y)=10$: the row $(1,1)$ has no more precision than $d$ there.

*The divisions.* For $N=80$ and even letters at 0 and 39, the least
$y$ that follows is 1147289826046746034175999,
$\phi'(2)=39\cdot2^{38}/3^{38}$, and $80\cdot2^{79}z$ has valuation at
least 83. So statement 5 asks exactly for $2^{42}\mid q(2)$: the
division fails for $q=3^{38}2^{41}$ and succeeds for
$q=3^{38}2^{42}$. The term $N2^{N-1}z$ is needed: for $N=99$ and
$n=2^{99}-1$ every letter is odd, $\phi=0$ and $z=1$, and for $q=1$
the last coefficient after two divisions is $99/2$. Other checks: the
index $3^{2785}\cdot2^\kappa$ of statement 4 at $N=107$ with
$\kappa=0$, 107 and 59 at a follower and at two other integers; a
score of 4008424694213 on the word of 91 letters with even letters at
0, 7, 39 and 71; and the number of vectors of statement 2 against the
bound of statement 1 at $N=1024$, 1153, 2048 and 4097.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand after
two repairs. First, the working text gave the short signed row "at
$c=1/64$" without saying what that number bounds. Read for every
word, the statement is false: the first $N$ letters of the orbit of
$2^N$ are even, $\phi(2)=2^N-1$, and $W_q\ge1$ for every nonzero $q$.
The repaired statement asks for $E\le\lfloor N/64\rfloor$. Second,
the working text wrote the coefficient of $X^j$ in $V$ with the
prefix sum $S_{j+1}$, whose index counts even letters, where the sum
$H_{j+1}$ up to the place $j+1$ is meant. With $S_{j+1}$ the formula
is false: for $n=1$ and $N=2$ the one even letter is at the place 1,
the coefficient of $X^0$ is 1, and $(y+S_1)/2=4/3$. The reader also
added the word that attains the index, the two rows that vanish, the
exact cutoff $2^d-2$ of statement 3 with the row $(1,1)$, and the
examples at $N=80$ and $N=99$. It rebuilt the search and found the
same two least scores, the score 1022 and the pair $(19683,18659)$.
It could not tell from the working text which words stand behind that
text's tables for products at 41 and 64 letters, for one division at
16, 22 and 80 letters and for two divisions at 18, 22 and 80 letters,
and it did not check those tables. This page's author followed the
argument as it is written above, with the one constant noted under
statement 2. With a program of its own that is not in the repository
it repeated the least followers of the four words named in the
figures, the two rows that vanish, the row at $N=22$, and the two
examples of the divisions; it did not repeat the search or the
indices.

## What these reports do not give

- **No bound for rows in general.** The two barriers are about the
  strict size test for the rows named: a ratio between 0 and a prefix
  sum, or a multiplier with no negative coefficient. An array of
  labels outside the family, and a multiplier with a negative
  coefficient, give the row $(P,Q)$ on the periodic word, and it
  pays. The reports give no bound for the height of rows with no
  condition.
- **No statement that a signed row is not zero.** The short row of
  the second report vanishes at every small follower. Whether its
  value is zero at a small integer that does not follow is not
  treated, and without that the row excludes nothing.
- **No sparse word with a small follower.** On the periodic word the
  integer $P$ is the value at which the test fails. $P-1$ leaves the
  word after one or two letters, and at every follower of $N$ letters
  the number $Qy+P$ is at least $2^N$.
- **Beside the claims on positive forms.**
  [[theory/g1_tower/L12071_coherent_positive_affine_prices/_index|L12071 (tier 0) says that forms with positive coefficients have bounded margins on nested classes exactly when the common source of the classes is a positive rational]].
  On the periodic word the classes of $y$ have the source $-P/Q$,
  which is negative, and the form $P+QY$ with positive coefficients
  pays. The reports say that two families of rows with $a\ge0$ and
  $b>0$ do not hold it.
  [[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0) bounds polynomials with nonnegative coefficients by the best positive affine form on the same class]];
  here the condition is on the multiplier $q$ and not on the form.
- **No floor for the even steps, and no review.** Each statement was
  judged by one second reader, of the model family of the writers.
