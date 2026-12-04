---
name: theory/g1_tower/L13568_bounded_bend_block_tape_floor/_proof
desc: |
  The proof of L13568. A printed finiteness theorem for sums of
  S-units bounds from below the parts prime to 6 of a relation of
  gcd 1. In a relation whose first term is a power of 3 times A and
  whose last is a power of 2 times B, the common factor is paid by A
  and B. The distances from an orbit to the fixed points of its
  blocks give such a relation, one term for each change of block; a
  word with few letters 0 gives another. Complete apart from the
  theorem in print.
tags: []
sources: []
created: 2026-12-04T01:50:24Z
updated: 2026-12-04T01:50:24Z
---

# theory/g1_tower/L13568_bounded_bend_block_tape_floor/_proof

[[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|..]]

This page proves
[[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568]].
It is author-recorded. It uses one theorem in print, stated in
section 1, and no claim of the corpus. Every constant that comes from
Lemma 1.1 is not effective: it exists, and the proof gives no way to
compute it.

$T$ is the shortcut map on the positive integers, $\alpha=\log_23$,
and $b(n)=1+\lfloor\log_2n\rfloor$. A **word** is a finite sequence
of letters 1 and 0, and $|w|$ is its length. A positive integer $x$
**follows** a word of length $N$ when $T^t(x)$ is odd at the letter 1
and even at the letter 0 in the position $t$, for $0\le t<N$. For
$0<\epsilon<1$,

$$
\lambda_\epsilon=\frac{1-\alpha\epsilon}{1+\epsilon}<1 .
$$

## 1. The theorem in print

For a nonzero integer $v$ put $[v]=|v|\,2^{-v_2(v)}\,3^{-v_3(v)}$, the
part of $|v|$ prime to 6.

**The theorem.**
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1]],
at the set of primes $\{2,3\}$ and with its constant $c$ equal to 1,
states: for each integer $m\ge2$ and each real $0\le\delta<1$, only
finitely many tuples $(u_1,\dots,u_m)$ of integers satisfy all four
of

$$
\sum_ju_j=0,\qquad
\sum_{j\in I}u_j\ne0\ \ (\varnothing\ne I\subsetneq\{1,\dots,m\}),\qquad
\gcd_ju_j=1,\qquad
\prod_j[u_j]\le\bigl(\max_j|u_j|\bigr)^{\delta}.
$$

The second condition includes the sets of one element, so every
coordinate is nonzero. The statement is used as the library page
gives it. That page records that the statement was read on the
printed page and that the proof of the corollary was not checked.

A tuple of integers with the first two conditions is called here a
**relation without vanishing subsum**.

**Lemma 1.1.** For every integer $R\ge2$ and every real
$0<\epsilon<1$ there is a real $\kappa(R,\epsilon)$ with
$0<\kappa(R,\epsilon)\le1$, nonincreasing in $R$, such that every
relation $(u_1,\dots,u_m)$ without vanishing subsum, with
$2\le m\le R$ and $\gcd_ju_j=1$, has

$$
\prod_j[u_j]\ \ge\ \kappa(R,\epsilon)\,\bigl(\max_j|u_j|\bigr)^{1-\epsilon}.
$$

*Proof.* By the theorem with $\delta=1-\epsilon$, for each $m$ the
relations without vanishing subsum, of gcd 1, with
$\prod_j[u_j]\le(\max_j|u_j|)^{1-\epsilon}$ are finitely many. For
each of them the ratio $\prod_j[u_j]/(\max_j|u_j|)^{1-\epsilon}$ is
positive. Let $\kappa(R,\epsilon)$ be the least of 1 and of these
finitely many ratios for $2\le m\le R$. A relation outside the finite
sets has a ratio above 1. $\square$

## 2. The two ends pay for the common factor

**Lemma 2.1.** Let $2\le m\le R$ and let $(X_1,\dots,X_m)$ be a
relation without vanishing subsum in which

$$
X_1=3^{\omega}A,\qquad X_m=-2^{\ell}B,\qquad
X_i=c_i\,2^{u_i}3^{v_i}\quad(1<i<m),
$$

with integers $A,B\ge1$, $\omega,\ell,u_i,v_i\ge0$ and $c_i\ne0$. Put
$\Pi=2^{\ell}B$. Then for every real $0<\epsilon<1$

$$
2^{\ell}\ \le\ \kappa(R,\epsilon)^{-1}\,A\,\prod_{1<i<m}|c_i|\ \Pi^{\epsilon}.
$$

*Proof.* Let $G=\gcd_i|X_i|$. The tuple $X/G$ is a relation without
vanishing subsum, of gcd 1, and $\max_i|X_i/G|\ge\Pi/G$. By
Lemma 1.1,

$$
\prod_i[X_i/G]\ \ge\ \kappa(R,\epsilon)\,(\Pi/G)^{1-\epsilon}.
$$

The positive integer $G\prod_i[X_i/G]$ divides
$A\,B\,\prod_{1<i<m}|c_i|$. This is checked prime by prime. Each
$[X_i/G]$ is prime to 6. At 2 the valuation of $G\prod_i[X_i/G]$ is
$v_2(G)\le v_2(X_1)=v_2(A)$. At 3 it is
$v_3(G)\le v_3(X_m)=v_3(B)$. At a prime $p\ge5$ it is
$\sum_iv_p(X_i)-(m-1)\,v_p(G)\le\sum_iv_p(X_i)$, which is
$v_p(A)+v_p(B)+\sum_{1<i<m}v_p(c_i)$. Hence

$$
A\,B\prod_{1<i<m}|c_i|\ \ge\ G\,\kappa(R,\epsilon)\,(\Pi/G)^{1-\epsilon}
\ \ge\ \kappa(R,\epsilon)\,\Pi^{1-\epsilon},
$$

and $B=\Pi/2^{\ell}$ gives the lemma. $\square$

The powers of 2 in the common factor $G$ divide $A$, and its powers
of 3 divide $B$. Section 7.1 shows that $G$ can be almost all of
each term.

## 3. Words as affine maps

For a positive integer $x$, $T(x)+1=\tfrac32(x+1)$ if $x$ is odd and
$T(x)+1=\tfrac12\bigl((x+1)+1\bigr)$ if $x$ is even. So if $x$
follows a word $w$ of length $\ell$ with $k$ letters 1,

$$
T^{\ell}(x)+1=\frac{3^k\,(x+1)+J_w}{2^{\ell}},                       \tag{3.1}
$$

where $J_w$ is built along the word: $J$ of the empty word is 0,
$J_{w1}=3J_w$ and $J_{w0}=J_w+2^{|w|}$. By induction on the length,

$$
0\le J_w\le3^{\ell}-2^{\ell}:                                         \tag{3.2}
$$

$3\,(3^{\ell}-2^{\ell})\le3^{\ell+1}-2^{\ell+1}$ and
$(3^{\ell}-2^{\ell})+2^{\ell}\le3^{\ell+1}-2^{\ell+1}$. If the
letters 0 of $w$ are at the positions $p_1<\dots<p_e$, counted from
0, and $O_i$ is the number of letters 1 before $p_i$, then

$$
J_w=\sum_{i=1}^e2^{p_i}\,3^{k-O_i}.                                   \tag{3.3}
$$

Both cases of the first sentence give $T(x)+1\le\tfrac32(x+1)$, so
for every $t\ge0$

$$
T^t(x)+1\le(3/2)^t\,(x+1).                                            \tag{3.4}
$$

**Expanding words.** A nonempty word $P$ with $k$ letters 1 and
length $\ell$ is **expanding** when $3^k>2^{\ell}$. Then
$v_P=3^k-2^{\ell}$ is an odd positive integer. Put
$\eta_P=-J_P/v_P$; by (3.2), $-3^{\ell}<\eta_P\le0$. The map
$y\mapsto(3^ky+J_P)/2^{\ell}$ fixes $\eta_P$. So if $x$ follows the
power $P^c$, $c\ge1$, and $y=x+1$, $y'=T^{c\ell}(x)+1$, then by (3.1)

$$
y'-\eta_P=\frac{3^{ck}}{2^{c\ell}}\,(y-\eta_P),
\qquad\text{that is}\qquad
2^{c\ell}\,(v_Py'+J_P)=3^{ck}\,(v_Py+J_P).                            \tag{3.5}
$$

Both $v_Py+J_P$ and $v_Py'+J_P$ are positive integers. So
$2^{c\ell}$ divides $v_Py+J_P$, and

$$
v_Py+J_P\ \ge\ 2^{c\ell}.                                             \tag{3.6}
$$

This is where the proof uses that $x$ is a positive integer.

## 4. Clause (a): few powers

Fix an integer $r\ge1$ and a real $0<\epsilon\le1/1000$, write
$\lambda=\lambda_\epsilon$ and $\kappa=\kappa(r+1,\epsilon)$, and put

$$
A(r,\epsilon)=2r\,\bigl(\log_2(r+1)+3\bigr)+\log_2(1/\kappa).
$$

It is at least 0, it depends on $r$ and $\epsilon$ only, and it does
not decrease with $r$, by Lemma 1.1.

Let $\mathcal A$ be a set of $q\ge1$ expanding words, each of length
at most $a$. Let $W=P_1^{c_1}\cdots P_j^{c_j}$ with $1\le j\le r$,
$c_i\ge1$ and $P_i\in\mathcal A$, let $N=|W|$, and let the positive
integer $x$ follow $W$. The powers $P_i^{c_i}$ are the **segments**.
Put $U=3^a$ and $D=\prod_{P\in\mathcal A}v_P$. For every
$P\in\mathcal A$,

$$
1\le v_P<U,\qquad 0\le J_P<U,\qquad -U<\eta_P\le0,\qquad
D\,\eta_P\in\mathbb Z,\qquad 1\le D<U^q.                               \tag{4.1}
$$

**Step 1: a long segment.** Put
$H=\lceil\log_2(4(r+1)U^2)\rceil$. As $2\alpha<4$,

$$
H<4a+\log_2(r+1)+3.                                                   \tag{4.2}
$$

If no segment has length at least $H$, then
$N<rH<4ar+r\log_2(r+1)+3r\le12qar+A(r,\epsilon)$, and clause (a)
holds because its right side is negative. Otherwise let $s_0$ be the
total length of the segments before the first one of length at least
$H$; so $s_0<rH$. Put $x_0=T^{s_0}(x)$ and $y=x_0+1$. By (3.6) for
that segment, a power of some $P\in\mathcal A$,
$v_Py+J_P\ge2^H\ge4(r+1)U^2$, and by (4.1) $v_Py+J_P<U(y+1)$. So

$$
y>4(r+1)U-1\ge2(r+1)U.                                                \tag{4.3}
$$

**Step 2: the relation.** Number the segments from that one on as
$1,\dots,j'$, with $j'\le r$; segment $i$ is a power of a word with
the fixed point $\eta_i$. Let $\sigma_i$ be the total length of the
segments $1,\dots,i$ and $O_i$ their number of letters 1, with
$\sigma_0=O_0=0$; put $L=\sigma_{j'}=N-s_0$, $O=O_{j'}$,
$t_i=2^{\sigma_i}/3^{O_i}$ and $y_i=T^{\sigma_i}(x_0)+1$, so that
$y_0=y$. Every word of $\mathcal A$ is expanding, so $0<t_i\le1$. By
(3.5) for the segment $i$,

$$
t_i\,(y_i-\eta_i)=t_{i-1}\,(y_{i-1}-\eta_i)
=t_{i-1}\,(y_{i-1}-\eta_{i-1})+t_{i-1}\,(\eta_{i-1}-\eta_i),
$$

the second equality for $i\ge2$. Adding these over $i$ gives

$$
y-\eta_1+\sum_{i=1}^{j'-1}t_i\,(\eta_i-\eta_{i+1})=t_{j'}\,(y_{j'}-\eta_{j'}).   \tag{4.4}
$$

Multiplied by $D\,3^O$ this is

$$
3^{O}A+\sum_{i=1}^{j'-1}c_i\,2^{\sigma_i}3^{O-O_i}-2^{L}B=0,
\qquad A=D(y-\eta_1),\quad c_i=D(\eta_i-\eta_{i+1}),\quad
B=D(y_{j'}-\eta_{j'}).                                                \tag{4.5}
$$

By (4.1), $A$ and $B$ are positive integers and the $c_i$ are
integers with $|c_i|<DU$. A $c_i$ can be 0.

**Step 3: no vanishing subsum.** In (4.4) the sum has at most $r-1$
terms, each less than $U$ in absolute value by (4.1), and
$y-\eta_1\ge y>2(r+1)U$ by (4.3). So a set of terms of (4.5) that
contains the first term and not the last has a positive sum. Among
the sets of terms of (4.5) that contain the first term and have the
sum 0, of which the set of all terms is one, let $\mathcal S$ be one
with the fewest terms. It contains the last term. It has no
vanishing proper nonempty subsum: if a nonempty
$\mathcal S'\subsetneq\mathcal S$ had the sum 0, then $\mathcal S'$
or $\mathcal S\setminus\mathcal S'$ would be a smaller set with the
sum 0 that contains the first term. In particular no term of
$\mathcal S$ is 0.

**Step 4: the bound.** The terms of $\mathcal S$ are a relation as in
Lemma 2.1, with at most $r+1$ terms, of which at most $r-1$ are
middle terms, and with $\omega=O$ and $\ell=L$. By (4.1), (4.3) and
(4.4),

$$
A<D(y+U)<2Dy,\qquad
\Pi=2^LB=D\,3^O\,t_{j'}(y_{j'}-\eta_{j'})<D\,3^O\,(y+rU)<2D\,3^O\,y.
$$

Lemma 2.1 with $R=r+1$ gives

$$
2^L\ \le\ \kappa^{-1}\cdot2Dy\cdot(DU)^{r-1}\cdot(2D\,3^O\,y)^{\epsilon}.
$$

Take $\log_2$ and use $2D\le DU$ and $O\le L$:

$$
(1+\epsilon)\log_2y\ \ge\ (1-\alpha\epsilon)\,L-(r+\epsilon)\log_2(DU)-\log_2(1/\kappa).
$$

By (4.1), $\log_2(DU)<(q+1)\,\alpha a\le2\alpha qa<4qa$, and
$(r+\epsilon)/(1+\epsilon)\le r$. So

$$
\log_2y\ \ge\ \lambda L-4qar-\log_2(1/\kappa).                         \tag{4.6}
$$

**Step 5: back to $x$.** By (3.4),
$\log_2(x+1)\ge\log_2y-(\alpha-1)\,s_0$. With $L=N-s_0$ and (4.6),

$$
\log_2(x+1)\ \ge\ \lambda N-(\lambda+\alpha-1)\,s_0-4qar-\log_2(1/\kappa).
$$

Here $\lambda+\alpha-1<2$ and $s_0<rH$, so by (4.2)
$(\lambda+\alpha-1)\,s_0<8ar+2r(\log_2(r+1)+3)$. As $q\ge1$,

$$
\log_2(x+1)\ \ge\ \lambda N-12qar-A(r,\epsilon).
$$

This is clause (a). $\square$

## 5. Few letters 0

**Lemma 5.1.** Let $e\ge0$ be an integer and $0<\epsilon<1$. If a
positive integer $n$ follows a word of length $N$ with at most $e$
letters 0, then

$$
\log_2(n+1)\ \ge\ \lambda_\epsilon N-\log_2\bigl(1/\kappa(e+2,\epsilon)\bigr).
$$

*Proof.* Let the word have $e'\le e$ letters 0, at the positions
$p_1<\dots<p_{e'}$, and $k=N-e'$ letters 1. Put $y=n+1$ and
$y'=T^N(n)+1$. By (3.1) and (3.3),

$$
3^k\,y+\sum_{i=1}^{e'}2^{p_i}\,3^{k-O_i}-2^N\,y'=0.                    \tag{5.1}
$$

Every term but the last is positive. So a set of terms without the
last has a positive sum, and a proper set of terms with the last has
a negative sum. Hence (5.1) is a relation as in Lemma 2.1, with
$e'+2$ terms, $\omega=k$, $A=y$, every $c_i=1$, $\ell=N$ and $B=y'$.
By (3.4), $\Pi=2^Ny'\le3^Ny$. Lemma 2.1 with $R=e+2$ gives
$2^N\le\kappa(e+2,\epsilon)^{-1}\,y\,(3^Ny)^{\epsilon}$, that is

$$
(1+\epsilon)\log_2y\ \ge\ (1-\alpha\epsilon)\,N-\log_2\bigl(1/\kappa(e+2,\epsilon)\bigr),
$$

and the lemma follows on division by $1+\epsilon$. $\square$

## 6. Clause (b): few bends

Fix an integer $h\ge0$. Put $\epsilon=1/1000$,
$\lambda=\lambda_\epsilon$, $r=h+1$, $\tau=47/68000$,
$e_h=\lfloor408\,r/\tau\rfloor+2$ and

$$
N_0(h)=\max\Bigl(\frac{2\,(A(r,\epsilon)+3)}{\tau},\
\frac{1000}{397}\,\log_2\bigl(1/\kappa(e_h+2,\epsilon)\bigr)\Bigr).
$$

It depends on $h$ alone.

**The constants.** $3^{17}=129140163<134217728=2^{27}$, so
$\alpha<27/17$. Then
$\lambda>(1-\tfrac{27}{17000})\cdot\tfrac{1000}{1001}=\tfrac{16973}{17017}>\tfrac{997}{1000}$,
and

$$
3\lambda-(\alpha-1)\ >\ \frac{2991}{1000}-\frac{10}{17}=\frac{12}5+4\tau.   \tag{6.1}
$$

**The blocks.** Let $d\ge4$. A block of depth $d$ is $1^k0^g$ with
$k\in\{d,d+1\}$ and $g\in\{1,2\}$. It is expanding:
$(3/2)^k\ge81/16>4\ge2^g$. Its length is at least $d+1$ and at most
$a=d+3$, and it has at most two letters 0. There are four blocks.

Let a block tape of depth $d$ and an integer $N\ge N_0(h)$ be as in
the clause, let the positive integer $n$ follow the first $N$ letters
of the tape, and put $s=\lfloor N/4\rfloor$. As $N_0(h)\ge6/\tau$,
$s\ge1$. The **cuts** of the tape are the positions at which a block
ends or begins: 0, the length of the first block, the length of the
first two, and so on. Two cuts in a row differ by at most $a$, and
the tape has at least $N\ge4s$ letters.

**The window.** Let $g_1$ be the least cut that is at least $s$, and
$g_2$ the largest cut that is at most $4s$. Then $g_1\le s+a$ and
$g_2\ge4s-a$. Suppose first that $g_1<g_2$. The letters of the tape
at the positions of $[g_1,g_2)$ are a product of blocks. Group equal
blocks in a row into powers. The number of powers is 1 plus the
number of bends strictly between $g_1$ and $g_2$, which is at most
$1+h=r$ by the hypothesis for this $s$. The integer $T^{g_1}(n)$
follows that product. By clause (a) with $q=4$ and $a=d+3$, and then
by (3.4),

$$
\log_2(n+1)\ \ge\ \lambda\,(g_2-g_1)-48ar-A(r,\epsilon)-(\alpha-1)\,g_1 .
$$

The right side is at least
$\lambda(4s-a)-(\lambda+\alpha-1)(s+a)-48ar-A(r,\epsilon)$. As
$2\lambda+\alpha-1<3$ and $r\ge1$,

$$
\log_2(n+1)\ \ge\ \bigl(3\lambda-(\alpha-1)\bigr)\,s-51ar-A(r,\epsilon).   \tag{6.2}
$$

If $g_1\ge g_2$, then $3s\le2a$, the right side of (6.2) is negative,
and (6.2) holds again.

By (6.1) and $s>N/4-1$,
$(3\lambda-(\alpha-1))\,s>(\tfrac{12}5+4\tau)(\tfrac N4-1)>(\tfrac35+\tau)N-3$.
As $2^{b(n)}\ge n+1$,

$$
b(n)\ \ge\ \log_2(n+1)\ >\ \bigl(\tfrac35+\tau\bigr)N-51ar-A(r,\epsilon)-3.   \tag{6.3}
$$

**First case: $51ar\le\tau N/2$.** By (6.3),
$b(n)>\tfrac35N+\tfrac\tau2N-A(r,\epsilon)-3\ge\tfrac35N$, since
$N\ge2(A(r,\epsilon)+3)/\tau$.

**Second case: $51ar>\tau N/2$.** Then $N<102\,ar/\tau$. The first
$N$ letters of the tape meet at most $N/(d+1)+1$ blocks, so the
number of letters 0 among them is at most

$$
\frac{2N}{d+1}+2\ <\ \frac{204\,r}{\tau}\cdot\frac{d+3}{d+1}+2\ \le\ \frac{408\,r}{\tau}+2 ,
$$

hence at most $e_h$. By Lemma 5.1,

$$
b(n)\ \ge\ \log_2(n+1)\ \ge\ \lambda N-\log_2\bigl(1/\kappa(e_h+2,\epsilon)\bigr)
\ >\ \frac{997}{1000}\,N-\frac{397}{1000}\,N_0(h)\ \ge\ \frac35\,N .
$$

So $b(n)\ge3N/5$ in both cases. This is clause (b). $\square$

The second case does not use the hypothesis on the bends. The first
uses it for the one window with $s=\lfloor N/4\rfloor$.

## 7. Remarks

### 7.1 The common factor cannot be ignored

Lemma 1.1 is for tuples of gcd 1, and the relations (4.5) of an orbit
can have a common factor that is almost all of each term. For
$k=5+21i$, $i\ge0$, put $n_k=(2^{5k}-65)/49$. It is a positive
integer, since $2^{21}\equiv1$ and $65\equiv2^4$ modulo 49. A
positive integer $x$ with $32\mid49x+65$ is 15 modulo 32, so it
follows the word $11110$, and
$49\,T^5(x)+65=\tfrac{81}{32}(49x+65)$. By induction $n_k$ follows
$(11110)^k$. For $P=11110$, $v_P=49$ and $J_P=16$, and with
$y=n_k+1$ and $y'=T^{5k}(n_k)+1$,

$$
49y+16=2^{5k},\qquad49y'+16=3^{4k}.
$$

So (4.5) for this one segment has the two terms
$\pm2^{5k}3^{4k}$. Their parts prime to 6 are 1, and after division
by the common factor the tuple is $(1,-1)$, whatever $k$. A bound of
the kind of Lemma 1.1 for the terms as they stand is false. Lemma 2.1
gives $2^{5k}\le\kappa^{-1}A\,\Pi^\epsilon$ with $A=2^{5k}$, which
holds.

### 7.2 The threshold at five bends is at least 60

Let $A=1^40$, $B=1^400$, $C=1^50$ and $D=1^500$ be the four blocks of
depth 4. The tape $ABCADBDDDD$ has 63 letters and its bends are at
the positions 5, 11, 17, 22, 29 and 35. A window $[s,4s)$ with
$4s\le59$ has $s\le14$ and holds at most five of them; it holds five
for $s=9$, 10 and 11. The integer $n=2289184495$ follows the first 59
letters of this tape, as 59 steps of $T$ show, and $b(n)=32<177/5$.
So clause (b) fails at $h=5$, $d=4$ and $N=59$, and every admissible
$N_0(5)$ is at least 60. The integer was found by a second reader of
the source of this proof.

### 7.3 Tapes that meet the hypothesis

A tape that repeats one block has no bend. For a growing number of
bends, let $Q_0\ne Q_1$ be two blocks of depth $d$, put
$K_i=\lceil2^{i/2}\rceil$ and let the tape be
$Q_0^{K_0}Q_1^{K_1}Q_0^{K_2}Q_1^{K_3}\cdots$. Its bends are the ends
$E_j$ of its powers. As $\lceil u\rceil\le2u$ for $u\ge1$,
$K_{i+6}\ge8\cdot2^{i/2}\ge4K_i$, and the power $i+6$ is of the same
block as the power $i$. So $E_{j+6}>4E_j$, and no window $[s,4s)$
holds seven bends. Clause (b) applies with $h=6$, at each $d\ge4$.
