---
name: theory/g1_tower/L13560_word_follower_elementary_floors/_proof
desc: |
  The proof of L13560. The followers of a word are one class, given
  by a sum over its letters 0. A positive pair of the class and the
  negative rational that ends a prefix at -1 give a positive integer
  divisible by a power of 2, which is the floor; a recursion on the
  positions of the letters 0 turns it into a floor in their number
  alone. Two followers differ by a multiple of the power of 2, which
  gives the statements on two followers and on the integer follower.
  The word with one letter 0 is worked out by hand. Complete on the
  page.
tags: []
sources: []
created: 2026-12-03T09:43:54Z
updated: 2026-12-03T09:43:54Z
---

# theory/g1_tower/L13560_word_follower_elementary_floors/_proof

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|..]]

This page proves
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560]].
It is author-recorded and complete on the page: it uses no other
claim and no printed theorem.

$T$ is the shortcut map on $\mathbb Z_{(2)}$, the rationals with odd
denominator, with the parity of the numerator. $v_2$ is the 2-adic
valuation on $\mathbb Z_{(2)}$, and a congruence modulo $2^t$ between
elements of $\mathbb Z_{(2)}$ means that $v_2$ of the difference is
at least $t$. A **word** is a finite sequence of letters 1 and 0,
with positions counted from 0; $x\in\mathbb Z_{(2)}$ **follows** a
word of length $L$ when $T^t(x)$ is odd at the letters 1 and even at
the letters 0, for $0\le t<L$. $\alpha=\log_23$.

Throughout, $w$ is a word of length $L\ge1$ with $N\ge0$ letters 0, at
the positions $z_1<\dots<z_N$; $o_j=z_j-(j-1)$ is the number of
letters 1 before $z_j$; and $o_0=0$, $z_{N+1}=L$.

## 1. The class of a word

For $0\le t\le L$ put

$$
S^{(t)}=\sum_{j:\ z_j<t}2^{z_j}\,3^{-o_j}\in\mathbb Z_{(2)},\qquad S_w=S^{(L)} .
$$

**Lemma 1.1.** Let $x\in\mathbb Z_{(2)}$ and $0\le t\le L$. Then $x$
follows the first $t$ letters of $w$ if and only if
$v_2(x+1+S^{(t)})\ge t$; and then, with $k_t$ the number of letters 1
among them,

$$
T^t(x)+1=\frac{3^{k_t}}{2^t}\,\bigl(x+1+S^{(t)}\bigr).                 \tag{1.1}
$$

*Proof.* By induction on $t$; for $t=0$ both statements are empty.
Let $t<L$, suppose both for $t$, and let $x$ follow the first $t$
letters. Put $y_t=T^t(x)+1$. In the coordinate $y=x+1$ an odd step is
$y\mapsto3y/2$ and an even step is $y\mapsto(y+1)/2$.

If the letter at $t$ is 1, then $S^{(t+1)}=S^{(t)}$, and $x$ follows
it exactly when $T^t(x)$ is odd, that is when $y_t$ is even, that is
by (1.1) when $v_2(x+1+S^{(t)})\ge t+1$. Then
$y_{t+1}=3y_t/2$, which is (1.1) for $t+1$.

If the letter at $t$ is 0, then $t=z_j$ for some $j$, $k_t=o_j$ and
$S^{(t+1)}=S^{(t)}+2^t3^{-k_t}$. By (1.1),

$$
y_t+1=\frac{3^{k_t}}{2^t}\,\bigl(x+1+S^{(t+1)}\bigr),
$$

and $x$ follows the letter exactly when $T^t(x)$ is even, that is
when $y_t+1$ is even, that is when $v_2(x+1+S^{(t+1)})\ge t+1$. Then
$y_{t+1}=(y_t+1)/2$, which is (1.1) for $t+1$.

In both cases $v_2(x+1+S^{(t+1)})\ge t+1$ implies
$v_2(x+1+S^{(t)})\ge t$, because $S^{(t+1)}-S^{(t)}$ is 0 or has
valuation $t$. So the condition for $t+1$ includes the condition for
$t$, and the induction goes through. ∎

So the followers of $w$ in $\mathbb Z_{(2)}$ are one class modulo
$2^L$, the class of $-1-S_w$. Let $r_w$ be an integer of that class.
A **pair** of $w$ is $(p,s)\in\mathbb Z^2$ with
$p\equiv r_ws\pmod{2^L}$, that is with

$$
p+s+s\,S_w\equiv0\pmod{2^L}.                                           \tag{1.2}
$$

For odd $s$, the rational $p/s$ follows $w$ exactly when $(p,s)$ is a
pair. The pairs are a subgroup of $\mathbb Z^2$. $h_+(w)$ is the least
$\max(p,s)$ over the pairs with $p,s\ge1$, and $h_-(w)$ the least
$a+b$ over $a,b\ge1$ with $(-b,a)$ a pair. A positive rational $p/s$
with odd $s$ that follows $w$, in lowest terms or not, has
$\max(p,s)\ge h_+(w)$.

## 2. Two followers: clause (c)

Let $x=P/S$ and $x'=P'/S'$ be distinct, with $S,S'$ odd, and let
$t\ge0$. Let $u$ be the word of the first $t$ letters of $x$. By
Lemma 1.1, $v_2(x+1+S_u)\ge t$, and $x'$ follows $u$ exactly when
$v_2(x'+1+S_u)\ge t$, that is when $v_2(x'-x)\ge t$. So the number of
common first letters of $x$ and $x'$ is

$$
v_2(x-x')=v_2(PS'-P'S),
$$

because $SS'$ is odd. It is finite, and
$0<|PS'-P'S|\le2HH'$ with $H=\max(|P|,|S|)$ and
$H'=\max(|P'|,|S'|)$. So it is at most $\log_2(2HH')$. If $x$ and $x'$
are both positive, take $P,S,P',S'\ge1$: then $|PS'-P'S|<HH'$, and
the number is less than $\log_2(HH')$. ∎

## 3. The floor: clauses (a) and (b)

**Clause (a).** Let $0\le j\le N$ and put

$$
c_j=3^{o_j}\,S^{(z_{j+1})}=\sum_{i=1}^{j}2^{z_i}\,3^{o_j-o_i},
$$

a nonnegative integer, since $o_i\le o_j$ for $i\le j$. As
$2^{z_i}3^{-o_i}=2^{i-1}(2/3)^{o_i}\le2^{i-1}$,

$$
c_j\le3^{o_j}\,(2^j-1).                                                \tag{3.1}
$$

The letters 0 of $w$ before the position $z_{j+1}$ are the first $j$.
So by Lemma 1.1 the rational

$$
-1-S^{(z_{j+1})}=-\frac{3^{o_j}+c_j}{3^{o_j}}
$$

follows the first $z_{j+1}$ letters of $w$: for it the left side of
the condition is 0. It is negative, and its odd denominator is
$3^{o_j}$. By (1.1) it is at $-1$ after the letter $z_j$, or from the
start if $j=0$, and the letters 1 that come next keep it there.

Let $(p,s)$ be a pair with $p,s\ge1$. The terms of $S_w$ with $i>j$
are divisible by $2^{z_{j+1}}$, so (1.2) gives
$p+s+s\,S^{(z_{j+1})}\equiv0\pmod{2^{z_{j+1}}}$, and after
multiplication by $3^{o_j}$

$$
3^{o_j}\,(p+s)+s\,c_j\equiv0\pmod{2^{z_{j+1}}}.                        \tag{3.2}
$$

The left side is a positive integer, so it is at least
$2^{z_{j+1}}$. With $h=\max(p,s)$ and (3.1) it is at most
$3^{o_j}h\,(2+2^j-1)$. So

$$
\max(p,s)\ \ge\ \frac{2^{z_{j+1}}}{3^{o_j}\,(2^j+1)} .                 \tag{3.3}
$$

∎

(3.2) is clause (c) for the pair and the negative rational above:
their difference has numerator $3^{o_j}(p+s)+s\,c_j$ when $s$ is odd.

**Clause (b).** Put $z_0=0$. Then $o_j\le z_j$ for $0\le j\le N$, and
$\log_2(2^j+1)\le j+1\le N+1$. So by (3.3), for every $j$,

$$
\log_2h_+(w)\ \ge\ z_{j+1}-\alpha z_j-N-1 .                            \tag{3.4}
$$

Let $g=\max_{0\le j\le N}(z_{j+1}-\alpha z_j)$. Then $z_1\le g$ and
$z_{j+1}\le g+\alpha z_j$, so by induction

$$
z_{j+1}\le g\,(1+\alpha+\dots+\alpha^j)=g\,\frac{\alpha^{j+1}-1}{\alpha-1},
$$

and at $j=N$ this is $L\le g/\delta_N$. So $g\ge\delta_NL$, and (3.4)
at a $j$ that gives the maximum is clause (b):
$\log_2h_+(w)\ge\delta_NL-N-1$.

For a positive $x=p/s\in\mathbb Z_{(2)}$ with $H=\max(p,s)$ and $N$
even terms among its first $L$, the word of those terms has
$h_+\le H$. So $\delta_NL\le\log_2H+N+1$, which is the second
statement of (b). ∎

## 4. An integer follower and a second pair: clause (d)

Let $n$ be an integer that follows $w$ and $(p,s)$ a pair. Then
$n\equiv r_w$ and $p\equiv r_ws\equiv ns\pmod{2^L}$. So $2^L$ divides
$ns-p$. If $p\ne ns$, then

$$
2^L\le|ns-p|\le|n|\,|s|+|p|\le(|n|+1)\,\max(|p|,|s|).
$$

Let $n_w$ be the least positive integer that follows $w$; $(n_w,1)$
is a pair, so $h_+(w)\le n_w$. Suppose $h_+(w)<n_w$, and let $(p,s)$
be a pair with $p,s\ge1$ and $\max(p,s)=h_+(w)$. Then
$n_ws-p\ge n_w-p>0$, so $n_ws-p\ge2^L$ and

$$
n_w\,h_+(w)\ \ge\ n_ws\ \ge\ 2^L+p\ >\ 2^L .
$$

∎

## 5. One letter 0: clause (e)

**The three inequalities.** Let $a,b\ge1$ with $(-b,a)$ a pair of
$w$: $ar_w+b\equiv0\pmod{2^L}$, and let $l$ be a letter.

- The followers of $wl$ follow $w$, so $r_{wl}\equiv r_w\pmod{2^L}$
  and $2a\,r_{wl}+2b\equiv0\pmod{2^{L+1}}$. So $(-2b,2a)$ is a pair of
  $wl$, and $h_-(wl)\le2h_-(w)$.
- $x$ follows $0w$ exactly when $x$ is even and $x/2$ follows $w$. So
  $r_{0w}\equiv2r_w\pmod{2^{L+1}}$ and
  $a\,r_{0w}+2b\equiv2(ar_w+b)\equiv0$. So $(-2b,a)$ is a pair of
  $0w$, and $h_-(0w)\le a+2b\le2h_-(w)$.
- $x$ follows $1w$ exactly when $x$ is odd and $(3x+1)/2$ follows
  $w$. So $3r_{1w}\equiv2r_w-1\pmod{2^{L+1}}$ and
  $3a\,r_{1w}+2b+a\equiv2(ar_w+b)\equiv0$. So $(-2b-a,3a)$ is a pair
  of $1w$, and $h_-(1w)\le4a+2b\le4h_-(w)$.

**The word of letters 1.** For $w=1^L$, $S_w=0$ and the pairs are the
$(p,s)$ with $p+s\equiv0\pmod{2^L}$. With $p,s\ge1$ this gives
$p+s\ge2^L$, so $\max(p,s)\ge2^{L-1}$, and $(2^{L-1},2^{L-1})$ is a
pair: $h_+(1^L)=2^{L-1}$. And $(-1,1)$ is a pair, so $h_-(1^L)=2$.

**One letter 0.** Let $m\ge1$, $0\le q<m$ and $w=1^m0\,1^q$, of length
$L=m+1+q$. Here $S_w=2^m3^{-m}$, and by (1.2) the pairs are the
$(p,s)$ with

$$
3^m\,(p+s)+2^m\,s\equiv0\pmod{2^{m+1+q}}.                              \tag{5.1}
$$

*$h_+\ge2^{m-1}$.* This is (3.3) at $j=0$, where $z_1=m$.

*$h_+<2^m$.* Let $s$ be the integer with $1\le s<2^{q+1}$ and
$s\equiv-3^m\pmod{2^{q+1}}$, and $p=2^m-s$. As $q+1\le m$, both lie in
$[1,2^m-1]$. The left side of (5.1) is $2^m(3^m+s)$, which is
divisible by $2^{m+q+1}$. So $(p,s)$ is a pair with
$\max(p,s)<2^m$.

*$h_->2^{q+1}$.* Let $a,b\ge1$ with $(-b,a)$ a pair. By (5.1),
$3^m(a-b)+2^ma\equiv0\pmod{2^{m+1+q}}$, so $2^m$ divides $a-b$. If
$a=b$, then $2^{q+1}$ divides $a$, and $a+b=2a\ge2^{q+2}$. If
$a\ne b$, then $a+b>|a-b|\ge2^m\ge2^{q+1}$. ∎

At $q=m-1$ the word has length $2m$:
$h_+(1^m0\,1^{m-1})<2^m$ and $h_-(1^m0\,1^{m-1})>2^m$, against
$h_+(1^{2m})=2^{2m-1}$ and $h_-(1^{2m})=2$. The first of the three
inequalities, applied $m$ times from $h_-(1^m)=2$, gives
$h_-(1^m0\,1^{m-1})\le2^{m+1}$.
