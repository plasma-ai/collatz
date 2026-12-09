---
name: theory/g1_tower/L13558_balanced_plateau_floor_every_length/_proof
desc: |
  The proof of L13558. A word that begins like X Y Y Y ..., with a
  period Y that has more odd weight than length, is followed by one
  negative rational of small height, and a positive rational that
  follows the same letters is then large. A balanced word of length M
  has two equal factors of half its length that start early. Applied
  to the blocks of a plateau, the two give the floor at every length.
  Complete on the page.
tags: []
sources: []
created: 2026-12-03T09:10:55Z
updated: 2026-12-09T08:21:53Z
---

# theory/g1_tower/L13558_balanced_plateau_floor_every_length/_proof

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|..]]

This page proves
[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem.

$T$ is the shortcut map on the rationals with odd denominator, with
the parity of the numerator. A **word** is a finite or infinite
sequence of letters 1 and 0. A rational $x$ with odd denominator, or
a 2-adic integer, **follows** a word when its terms
$x,T(x),T^2(x),\dots$ are odd at the letters 1 and even at the
letters 0. $\alpha=\log_23$.

## 1. Words as affine maps

In the coordinate $z=x+1$ an odd step is $z\mapsto3z/2$ and an even
step is $z\mapsto(z+1)/2$. So if $x$ follows a finite word $A$ of
length $\lambda$ with $k$ letters 1, then

$$
T^\lambda(x)+1=\frac{3^k\,(x+1)+J_A}{2^\lambda},                         \tag{1.1}
$$

where $J_A$ is built along the word: it starts at 0, is multiplied by
3 at a letter 1, and increases by $2^i$ at a letter 0 in the position
$i$. If the letters 0 of $A$ are at $p_1<\dots<p_N$, with $o_j$
letters 1 before $p_j$, then $p_j=o_j+j-1$ and

$$
J_A=3^k\sum_{j=1}^N2^{p_j}3^{-o_j}=3^k\sum_{j=1}^N2^{j-1}\Bigl(\frac23\Bigr)^{o_j}
\le3^k\,(2^N-1).                                                        \tag{1.2}
$$

**Lemma 1.1 (the followers of a word).** The 2-adic integers that
follow a finite word of length $\lambda$ are one class modulo
$2^\lambda$, and an infinite word has exactly one 2-adic follower.

*Proof.* By induction on $\lambda$. Suppose the followers of the
first $\lambda$ letters are one class modulo $2^\lambda$, and let $x$
and $x'$ be two of them. By (1.1),
$T^\lambda(x')-T^\lambda(x)=3^k(x'-x)/2^\lambda$, which is odd
exactly when $x'\not\equiv x$ modulo $2^{\lambda+1}$. So the two
classes modulo $2^{\lambda+1}$ inside that class have the two
parities at the next term, and one of them follows the next letter.
The classes of the prefixes of an infinite word are nested, and one
2-adic integer lies in all of them. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) $\square$

## 2. The follower of an eventually periodic word

Let $X$ and $Y$ be finite words, $Y$ not empty. Let $k_X$ and $K$ be
their numbers of letters 1 and $N_X$ and $N_Y$ their numbers of
letters 0, and suppose

$$
K\ge1,\qquad3^K>2^{|Y|}.
$$

Put $\Delta=3^K-2^{|Y|}$, a positive odd integer, and

$$
a=3^{k_X}\Delta,\qquad b=a+2^{|X|}J_Y+\Delta J_X .
$$

**Lemma 2.1.** The 2-adic follower of the infinite word
$XYYY\cdots$ is the rational $-b/a$. It is negative, and

$$
a+b\le3^{k_X+K}\,(2^{N_X+N_Y}+1).                                       \tag{2.1}
$$

*Proof.* Let $\xi$ be the follower and $\xi'=T^{|X|}(\xi)$. Then
$\xi'$ follows $YYY\cdots$, and so does $T^{|Y|}(\xi')$; by Lemma 1.1
they are equal. By (1.1) for $Y$,
$(\xi'+1)\,2^{|Y|}=3^K(\xi'+1)+J_Y$, so $\xi'+1=-J_Y/\Delta$. By
(1.1) for $X$, $2^{|X|}(\xi'+1)=3^{k_X}(\xi+1)+J_X$, so

$$
\xi+1=-\frac{2^{|X|}J_Y+\Delta J_X}{3^{k_X}\Delta},\qquad\xi=-\frac ba .
$$

For (2.1), use (1.2) for $X$ and for $Y$, $\Delta\le3^K$ and
$2^{|X|}=2^{k_X+N_X}\le3^{k_X}2^{N_X}$:

$$
a+b=2a+\Delta J_X+2^{|X|}J_Y
\le3^{k_X+K}\bigl(2+(2^{N_X}-1)+2^{N_X}(2^{N_Y}-1)\bigr)
=3^{k_X+K}\,(2^{N_X+N_Y}+1). \qquad\square
$$

**Clause (a).** Let $w'$ be a prefix of $XYYY\cdots$ of length $L$,
and let $p,s\ge1$ be integers with $s$ odd such that $p/s$ follows
$w'$. Then

$$
\max(p,s)\ge\frac{2^L}{a+b}\ge\frac{2^L}{3^{k_X+K}\,(2^{N_X+N_Y}+1)} .
$$

*Proof.* $p/s$ and $-b/a$ both follow $w'$, so by Lemma 1.1 they are
congruent modulo $2^L$ in the 2-adic integers. As $a$ and $s$ are
odd, $2^L$ divides the integer $ap+bs$. It is positive, so
$2^L\le ap+bs\le(a+b)\max(p,s)$. $\square$

**This is where the two signs are used:** the follower of the
periodic word is negative because $3^K>2^{|Y|}$, the other follower
is positive, and a positive integer that is a multiple of $2^L$ is at
least $2^L$.

## 3. Balanced words repeat early

A finite binary word $b_0\cdots b_{M-1}$ is **balanced** when any two
of its factors of the same length differ by at most 1 in their number
of ones.

**Lemma 3.1.** A balanced word has at most $n+1$ distinct factors of
length $n$, for every $n\ge0$.

*Proof.* Call a factor $v$ branching when $v0$ and $v1$ are both
factors. A factor of length $n+1$ is $v$ followed by a letter, with
$v$ a factor of length $n$, so the number of factors of length $n+1$
is at most the number of those of length $n$ plus the number of
branching ones. It is enough that at most one factor of each length
branches. Suppose two of the same length do. Let $u$ be their longest
common suffix; it is shorter than they are, and the letters before it
in the two factors differ. A suffix of a branching factor branches. So
$0u$ and $1u$ both branch, and $0u0$ and $1u1$ are factors of the
same length whose numbers of ones differ by 2. $\square$

**Clause (b).** Let $b_0\cdots b_{M-1}$ be balanced, $M\ge1$, and
$n=\lfloor(M-1)/2\rfloor$. There are integers $0\le i<j\le n+1$ with
$b_{i+r}=b_{j+r}$ for $0\le r<n$.

*Proof.* The $n+2$ factors of length $n$ that start at
$0,1,\dots,n+1$ fit in the word, because $2n+1\le M$. By Lemma 3.1
two of them are equal. $\square$

## 4. The plateau

**Clause (c).** Let $d\ge4$ and $M\ge1$ be integers, and
$b_0\cdots b_{M-1}$ a balanced binary word. Let $p,s\ge1$ be integers
with $s$ odd such that $p/s$ follows

$$
1^d0^{1+b_0}\;1^d0^{1+b_1}\cdots1^d0^{1+b_{M-1}} .
$$

Then $\log_2\max(p,s)\ge(1-\tfrac\alpha2)\,dM-d-2$.

*Proof.* Take $i<j\le n+1$ from clause (b), and call
$1^d0^{1+b_r}$ the block $r$. Let $X$ be the blocks $0,\dots,i-1$ and
$Y$ the blocks $i,\dots,j-1$. The blocks $i,\dots,j+n-1$ repeat with
the period $j-i$, so the first $j+n$ blocks are a prefix $w'$ of
$XYYY\cdots$, of length $L\ge(d+1)(j+n)$. Here $k_X=di$,
$K=d(j-i)\ge1$, $N_X+N_Y\le2j$, and $3^K>2^{|Y|}$ because
$|Y|\le(d+2)(j-i)$ and $3^d>2^{d+2}$ for $d\ge4$. By clause (a),

$$
\log_2\max(p,s)\ge L-\alpha dj-2j-1\ge(d+1)\,n-\bigl((\alpha-1)d+1\bigr)j-1 .
$$

With $j\le n+1$ this is at least $(2-\alpha)\,dn-(\alpha-1)d-2$, and
with $n\ge(M-2)/2$ at least
$(1-\tfrac\alpha2)\,dM-(2-\alpha)d-(\alpha-1)d-2=(1-\tfrac\alpha2)\,dM-d-2$.
$\square$

## 5. Where the hypotheses enter

- **The gap lengths 1 and 2 and $d\ge4$** make every period of
  blocks sparse: $3^d>2^{d+2}$ holds from $d=4$ on and fails at
  $d=3$. With a period that is not sparse the periodic follower is
  positive, and clause (a) has nothing to say.
- **Balance** is used only through Lemma 3.1. A word with at most
  $cn+c'$ factors of each length $n$ repeats early in the same way,
  with other constants; nothing of that kind is derived here.
- **The follower is rational with odd denominator.** For an integer
  take $s=1$. A 2-adic integer that is not rational has no height.
