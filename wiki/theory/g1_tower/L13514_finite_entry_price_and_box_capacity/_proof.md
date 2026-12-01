---
name: theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_proof
desc: |
  Proofs of a lower bound of about a^2 bits for every positive integer
  that follows enough blocks of one depth, whatever the word; of the
  ceiling a^2 for the number of bits in a box of digits chosen without
  the word; and of an example in which the continuation step of the
  first proof fails for grouped blocks. The setting, the three proofs,
  and what they do not give.
tags: []
sources: []
created: 2026-11-30T22:00:00Z
updated: 2026-11-30T22:00:00Z
---

# theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_proof

[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|..]]

This page holds the arguments for
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514]].
It is author-recorded and uses no claim of the corpus. Section 1 fixes
the setting, which is that of
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_proof|the proof page of L13513]].
Section 2 proves clause (a), section 3 clause (b) and section 4 clause
(c). Section 5 says what the proofs do not give.

## 1. Setting

All logarithms have base two, and $\alpha=\log 3$. $T$ is the shortcut
map. Fix an integer $d\ge7$ and put

$$
h=\alpha d,\qquad a=\lfloor h\rfloor-2,\qquad D=3^d,\qquad A=2^a,\qquad
s=A/D,\qquad c=D-2^d,\qquad v=c/D .
$$

Thus $2<h-a<3$ and $1/8<s<1/4$, and $v$ is a rational of odd numerator
and odd denominator. A word is $b_0\cdots b_{L-1}$ with letters 0 and 1;
$B_i=\sum_{j<i}b_j$ and $c_i=2^{B_i}$. A follower is a positive integer
$X$ whose parity word under $T$ begins with the blocks
$1^d0^{a-d+b_i}$, $i<L$, and its heads $X_t$ are its values at the
starts of the blocks, with $X_L$ the value after the last. The heads
satisfy

$$
X_t=-v+2^{b_t}s\,X_{t+1},\qquad
X=-v\sum_{i<t}c_is^i+c_ts^tX_t\quad(0\le t\le L). \tag{1.1}
$$

Every head with $t<L$ has $X_t\equiv-v\bmod A$ in the rationals of odd
denominator, and $X_L>2^LX$, because each block multiplies a head by
more than 2.

## 2. The entry price

Put

$$
p=a-\lceil\log(2a+2)\rceil-2,\qquad m=2p,\qquad
k=\left\lfloor\frac{p^2-1}{a}\right\rfloor,\qquad n=m+k+1 .
$$

Since $a\ge9$, $p\ge2$ and $k\ge0$.

**Theorem 2.1.** *Let the word have $L\ge n$ letters, with
$2^L>2^{a+1}D^m$. Every follower $X$ satisfies*

$$
\log(X+1)>ak-(h-a)(m+1)-a-1+B_{n-p}. \tag{2.1}
$$

The condition on $L$ holds from $L=\max(n,\lfloor a+1+mh\rfloor+1)$ on,
which is of order $d^2$. As $d$ grows, $p=a-O(\log a)$ and
$ak=a^2-O(a\log a)$, so the right side of (2.1) is at least
$a^2-O(a\log a)=(\alpha^2-o(1))d^2$, for every word.

*Proof.* *The box.* For $0\le j\le m$ take an integer $z_j$ with
$0\le z_j\le2^{p-|j-p|}$ and put $w_j=2^{(j-p)_+}z_j$. For
$i=m+1,\dots,m+k$ the **record** of the vector $z$ is

$$
r_i(z)=\sum_{j=0}^{m}w_j\,c_{i-j}/c_{i-p} .
$$

For $j\le p$ the ratio $c_{i-j}/c_{i-p}$ is an integer at most
$2^{p-j}$. For $j>p$ it is $2^{-e}$ with $0\le e\le j-p$. So each
summand is an integer between 0 and $2^p$, and each record is an
integer between 0 and $(m+1)2^p$, which is less than $A$ because
$2p+1<2a+2\le2^{\lceil\log(2a+2)\rceil}$. There are
$\prod_j(2^{p-|j-p|}+1)>2^{p^2}$ vectors, since
$\sum_{j=0}^{2p}(p-|j-p|)=p^2$, and at most $A^k=2^{ak}\le2^{p^2-1}$
lists of records. So two distinct vectors have the same records. For
$k=0$ there is no record, and any two distinct vectors serve.

*The polynomial.* Let $\delta$ be the difference of the two vectors and
put

$$
Q_j=2^{(j-p)_+}\delta_j,\qquad Q(z)=\sum_{j=0}^mQ_jz^j\ne0,\qquad
R_0=\sum_j2^{|j-p|}\,|\delta_j|\le(m+1)2^p<A .
$$

Then $\lVert Q\rVert_1\le R_0$. Put $H(z)=\sum_{i<L}c_iz^i$ and
$P=(QH)_{\le m}$. The coefficient of $z^i$ in $QH$ is
$c_{i-p}(r_i(z)-r_i(z'))=0$ for $m<i\le m+k$, so $QH-P$ has no term
below degree $n$. The first non-zero coefficient $Q_{j_0}$ has
2-adic valuation at most $p<a$, so the term $Q_{j_0}s^{j_0}$ has
strictly smaller valuation than every later term. Hence $Q(s)\ne0$,
and $\lvert Q(s)\rvert\ge D^{-m}$ because $D^mQ(s)$ is a non-zero
integer.

*Continuation.* For $n\le t\le L$, as long as $QH-P$ has no term below
degree $t$, put

$$
P_t(z)=\frac{P(z)-Q(z)\sum_{i<t}c_iz^i}{c_tz^t},\qquad A_t=c_t/c_{t-p}.
$$

$P_t$ is a polynomial of degree below $m$. The coefficient of $z^j$ in
$A_tP_t$ is $-\sum_{\ell=j+1}^{m}Q_\ell\,c_{t+j-\ell}/c_{t-p}$. Each
term is an integer, by the divisibility used for the records and
because $c_{t+j-\ell}$ is a multiple of $c_{t-\ell}$; and the sum has
absolute value at most $2^jR_0$, because
$c_{t+j-\ell}/c_{t-\ell}\le2^j$. By (1.1),

$$
XQ(s)+vP(s)=c_ts^t\bigl(X_tQ(s)+vP_t(s)\bigr). \tag{2.2}
$$

*The cleared integer.* $N_0=D^{m+1}(XQ(s)+vP(s))$ is an integer. At
$t=n$ the bracket of (2.2) times $A_n$ is integral at 2. So $N_0$ is
divisible by $2^{an}c_n/A_n=2^{an}c_{n-p}$.

*It does not vanish.* Suppose $N_0=0$. Then the bracket of (2.2)
vanishes at $t=n$. Let $n\le t<L$ and suppose that $QH-P$ has no term
below degree $t$ and that the bracket vanishes at $t$. Multiply the
bracket by $A_t$ and reduce modulo $A$, using $s\equiv0$ and
$X_t\equiv-v$: since $v$ is a unit at 2,
$A_t(P_t(0)-Q_0)\equiv0\bmod A$. Now

$$
A_t(P_t(0)-Q_0)=-\sum_{\ell=0}^{m}Q_\ell\,c_{t-\ell}/c_{t-p}
$$

is an integer of absolute value at most $R_0<A$, so it is zero. That is
the coefficient of $z^t$ in $QH$, up to the factor $-1/c_{t-p}$: the
contact extends to degree $t$, and (2.2) at $t+1$ shows that the
bracket vanishes there too. By induction the bracket vanishes at
$t=L$: $X_L=-vP_L(s)/Q(s)$. The coefficient bound and $2s<1/2$ give
$\lvert P_L(s)\rvert\le\lvert A_LP_L(s)\rvert<2R_0$, so
$X_L<2R_0D^m<2^{a+1}D^m$. But $X_L>2^LX\ge2^L$. This contradicts the
hypothesis on $L$.

*The bound.* So $\lvert N_0\rvert\ge2^{an}c_{n-p}$. On the other hand
$\lvert P(s)\rvert\le2\lVert Q\rVert_1$, because the coefficients of
$P$ are those of $QH$ and $c_is^i\le(2s)^i$. So
$\lvert N_0\rvert<D^{m+1}(X+2)R_0<D^{m+1}2^a(X+2)$. With
$X+2<2(X+1)$,

$$
\log(X+1)>an+B_{n-p}-h(m+1)-a-1 ,
$$

which is (2.1), because $an-h(m+1)=ak-(h-a)(m+1)$. $\square$

## 3. The capacity of a box chosen without the word

The box of section 2 does not depend on the word, and it holds about
$a^2$ bits. No box of that kind holds more.

**Theorem 3.1.** *Let $a\ge1$ be an integer, $J$ a finite set of
integers, and for each $j$ in $J$ let $v_j$ be an integer and
$Z_j\ge1$ an integer. Suppose there are integers $e_0$ and $e_1$ such
that for every choice of integers $0\le z_j\le Z_j$ both*

$$
\sum_{j\in J}2^{v_j-e_0}z_j\qquad\text{and}\qquad
\sum_{j\in J}2^{v_j-j-e_1}z_j
$$

*are integers in $[0,2^a)$. Then $\sum_{j\in J}\log(Z_j+1)\le a^2$.*

The two sums are the records of the vector $z$, with weights $2^{v_j}$
at the lags $j$, on the all-zero word, where $c_i=1$, and on the
all-one word, where $c_{t-j}=2^{t-j}$; each is divided by a power of 2
that may depend on the word, and $e_1$ absorbs the time $t$. So a box
of digits with fixed lags and fixed dyadic weights, whose records are
integers below $2^a$ on these two words alone, has at most $2^{a^2}$
vectors.

*Proof.* Take $z$ with one coordinate equal to 1 and the others 0:
$x_j=v_j-e_0\ge0$ and $y_j=v_j-j-e_1\ge0$ for every $j$. Take $z$ with
one coordinate equal to $Z_j$: $Z_j2^{E_j}<2^a$ with
$E_j=\max(x_j,y_j)$, so $E_j<a$ and $Z_j+1\le2^{a-E_j}$. Put
$j_*=e_0-e_1$. Then $x_j-y_j=j-j_*$, and both are non-negative, so
$E_j\ge|j-j_*|$. The lags are distinct integers, so

$$
\sum_{j\in J}\log(Z_j+1)\le\sum_{j\in\mathbb Z}\bigl(a-|j-j_*|\bigr)_+
=a+2\sum_{i=1}^{a-1}(a-i)=a^2 . \qquad\square
$$

The theorem counts the vectors of such a box. It says nothing of digits
that are correlated, of columns that depend on the word, or of a
normalisation chosen after the digits are seen. If two columns could
share a lag, $2^a-1$ binary digits at one lag would have records below
$2^a$ and $2^a-1$ bits.

## 4. Grouped blocks: a wrong next coefficient

In section 2 a contact is continued one block at a time: the next
record is divisible by $A$ and smaller than $A$, so it vanishes. One
might group $\ell$ blocks into one step, with $s^\ell$ in place of $s$,
to gain precision. The step then fails, and this section gives a word
on which it fails.

For a word $g$ of $\ell$ letters put
$H_g=\sum_{i<\ell}2^{B_i(g)}s^i$, where $B_i(g)$ is the number of ones
among its first $i$ letters, and let $|g|$ be its number of ones. For
groups $g_0,g_1,\dots$ put $C_i=2^{|g_0|+\cdots+|g_{i-1}|}$. The
**grouped record** of integers $Q_0,\dots,Q_{m+1}$ at time $i\ge m+1$ is

$$
R_i=\sum_{j=0}^{m+1}Q_j\,C_{i-j}\,H_{g_{i-j}}/C_i .
$$

**Theorem 4.1.** *Let $a\ge60$ and $\ell\ge8$, and put
$m=\lfloor a/3\rfloor$ and $S=(m+2)\ell+a$. Let $V=0^{\ell-2}01$,
$U=0^{\ell-2}10$ and $W=1^\ell$, let $g_0,\dots,g_{2m-1}$ be the
groups of the word $V^{m-1}UW^m$, of $2m\ell$ letters, and let*

$$
Q_0=1,\qquad Q_1=-2^\ell,\qquad Q_m=2^S,\qquad Q_{m+1}=-2^{S+1},
$$

*with $Q_j=0$ otherwise. Then $2^{\ell j}$ divides $Q_j$ for every $j$,
$\sum_j|Q_j|<2^{S+2}<2^{a\ell/2}$, the records $R_i$ vanish for the
$m-2$ times $i=m+1,\dots,2m-2$, and*

$$
R_{2m-1}=2^{\,S-1-(m-1)\ell}\,s^{\ell-1}\ne0,
$$

*whose 2-adic valuation is exactly $a\ell+3\ell-1$, at least
$(a+1)\ell$. The word has positive integer followers.*

So the next record is not zero, although it is divisible by the full
power of 2 that one group of $\ell$ blocks can supply, $2^{(a+1)\ell}$
at most, and although the coefficients are small. What fails is the
size test: $H_g$ has the denominator $D^{\ell-1}$, and clearing it
costs $(\ell-1)h$ bits against the $a\ell$ available.

*Proof.* Only $Q_0,Q_1,Q_m,Q_{m+1}$ enter. For $m+1\le i\le2m-1$ the
groups $g_i$ and $g_{i-1}$ are both $W$, and $C_{i-1}/C_i=2^{-\ell}$,
so the terms with $Q_0$ and $Q_1$ cancel: $H_W-2^\ell2^{-\ell}H_W=0$.
For $m+1\le i\le2m-2$ the groups $g_{i-m}$ and $g_{i-m-1}$ are both
$V$, and $C_{i-m}=2C_{i-m-1}$ because $|V|=1$, so the terms with $Q_m$
and $Q_{m+1}$ cancel as well. At $i=2m-1$ those two groups are $U$ and
$V$, in the order of time $V$, $U$, and the terms with $Q_m$ and
$Q_{m+1}$ sum to $2^S(C_{m-1}/C_{2m-1})(H_U-H_V)$. Here
$C_{2m-1}/C_{m-1}=2^{|U|+(m-1)\ell}=2^{1+(m-1)\ell}$, and
$H_U-H_V=s^{\ell-1}$, because the two words differ only in whether the
one precedes the last letter. The valuation is
$S-1-(m-1)\ell+a(\ell-1)=a\ell+3\ell-1$. The divisibility of the $Q_j$
holds because $S\ge m\ell$ and $S+1\ge(m+1)\ell$. The sum of the
$|Q_j|$ is $1+2^\ell+3\cdot2^S<2^{S+2}$, and $S+2<a\ell/2$ because
$(a/6-2)\ell>a+2$ for $a\ge60$ and $\ell\ge8$. Every finite word has
positive integer followers, because a parity word of $n$ steps under
$T$ is that of exactly one residue class modulo $2^n$. $\square$

## 5. What the proofs do not give

- **The entry price is far below the plateau.** A head that enters the
  plateau of depth $d$ in the logarithmic-depth family has already
  about $2^{d-6}$ bits, from the growth before it. The bound (2.1), of
  about $(\alpha d)^2$ bits, cannot exclude it.
- **The ceiling is for one kind of box.** Theorem 3.1 bounds boxes with
  fixed lags and fixed dyadic weights. A polynomial built for the word
  at hand is outside it, and so is any method that is not a count of a
  box.
- **The example refutes a step, not a bound.** Theorem 4.1 shows that
  the contacts and the next divisibility do not force the next
  coefficient for grouped blocks. It gives no follower of small height
  and no polynomial for which the evaluated form (2.2) vanishes.
