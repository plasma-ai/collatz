---
name: theory/g0_cycles/L13571_phase_bound_equivalences/_proof
desc: |
  The proof of L13571, with the foundations that L13572, L13573 and
  L13574 also cite: the carry of a word under products, rotations and
  powers, closing words as traversals of integer cycles of both
  signs, the size of a cell and orthogonality. Then the strip of
  every nontrivial cycle, the size of an atom, the five equivalent
  assertions, the condition on a general majorant, and the slice,
  with what the closing text printed at each repair.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13571_phase_bound_equivalences/_proof

[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|..]]

***

This page proves
[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571]]. It
is author-recorded. It uses no claim of the corpus and no published
theorem: sections 1 to 5 are complete on the page, with two integer
comparisons in section 2. The statement of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the open claim that the only cycle of positive integers is 1, 2]],
enters as one side of an equivalence and is neither used nor proved.

**Where the argument comes from.** It is the argument of the closing
text of working notes of October 2026, as a first reader checked and
repaired it and as a second reader confirmed it. The
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]]
holds both reports, and a snapshot of the closing text is kept in the
claim's folder as
`evidence/assets/focused_readings/judge_proofs.txt`. Below, "P 87-105"
means lines 87 to 105 of that snapshot. Section 1 is the closing
text's Part 0 (P 13-68), which the first report audits at its lines 29
to 33; sections 2 to 5 are its items J1 to J4 (P 73-119), which the
first report audits at its lines 35 to 54 and the second report in its
section 1. Each place where this page departs from the closing text is
marked **Repair** and says what was printed and why it fails; section 6
lists them.

**What the other claims cite.** The items F1 to F9 of section 1, and
Lemma 2.1 with its remark, are used by
[[theory/g0_cycles/L13572_cofactor_fence/_index|L13572]],
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573]] and
[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|L13574]],
whose proof pages name the items they use. None of them uses the
statement of L13571.

## 0. Conventions

$A\ge1$ and $0\le K\le A$ are integers. $W(A,K)$ is the set of the
binary words $w=b_0b_1\cdots b_{A-1}$ of length $A$ with $K$ letters 1;
it has $N=\binom AK$ elements, and words that are powers of shorter
words are included. $|w|$ is the length of a word and $|w|_1$ its
number of letters 1. The **carry** of $w$ and its **conductor** are

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}},\qquad
\Delta(w)=2^{|w|}-3^{|w|_1}.
$$

On the cell $(A,K)$ write $\Delta=2^A-3^K$ and $D=|\Delta|$. Since
$A\ge1$, $2^A\ne3^K$, so $D\ge1$. A word $w\in W(A,K)$ **closes** when
$D$ divides $S(w)$, and $H$ is the number of closing words. For a
positive integer $M$, $c(M)$ is the number of $w\in W(A,K)$ with
$M\mid S(w)$; so $H=c(D)$. With $e(t)=\exp(2\pi it)$,

$$
\widehat\mu(t)=\frac1N\sum_{w\in W(A,K)}e\bigl(t\,S(w)\bigr),\qquad
R=\sum_{h=1}^{D-1}\widehat\mu(h/D).
$$

$\kappa=\log_32$, and $h(p)=-p\log_2p-(1-p)\log_2(1-p)$ for $0<p<1$,
with $h(0)=h(1)=0$. A cell is a **strip cell** when $4/7<K/A<\kappa$,
**even** when $A$ is even, and **deep** when $\Delta\ge2^{A-1}$.

For an odd integer $c$, $T_c(y)=y/2$ for even $y$ and $(3y+c)/2$ for
odd $y$; $T=T_1$ is the shortcut map and $T'=T_{-1}$. The branches of
$T$ are $F_0(x)=x/2$ and $F_1(x)=(3x+1)/2$, and
$F_w=F_{b_{A-1}}\circ\cdots\circ F_{b_0}$ applies the letters of $w$ in
order, $b_0$ first. A **cycle** is a periodic orbit in the positive
integers. The cycle $\{1,2\}$ of $T$ is **trivial**, and every other
cycle of $T$ is **nontrivial**; L526 says that there is none.

## 1. Foundations

**F1 (composition; P 18-21).** For $w\in W(A,K)$,
$F_w(x)=\bigl(3^Kx+S(w)\bigr)/2^A$.

*Proof.* By induction on the length. Appending a letter 0 divides by
2 and leaves the carry unchanged: no letter 1 gains a later letter 1.
Appending a letter 1 gives $\bigl(3^{K+1}x+3S(w)+2^A\bigr)/2^{A+1}$, and
$S(w1)=3S(w)+2^A$: every earlier letter 1 gains one later letter 1,
and the new one contributes $2^A$. ∎

**F2 (the carry of a product; P 23-25).** For words $u$, $v$ and a
letter $b$,

$$
S(uv)=3^{|v|_1}S(u)+2^{|u|}S(v),\qquad
\Delta(uv)=3^{|v|_1}\Delta(u)+2^{|u|}\Delta(v),\qquad
S(bv)=b\,3^{|v|_1}+2S(v).
$$

*Proof.* In $uv$ the letters 1 of $u$ keep their positions and gain
$|v|_1$ later letters 1, and those of $v$ move by $|u|$ places. For
the conductor,
$3^{|v|_1}(2^{|u|}-3^{|u|_1})+2^{|u|}(2^{|v|}-3^{|v|_1})
=2^{|u|+|v|}-3^{|u|_1+|v|_1}$. The third rule is the first with
$u=b$. ∎

**The carry is injective on a cell.** By the third rule
$S(w)\equiv b_0\pmod 2$, and for $w=b_0v$ the carry of
$v\in W(A-1,K-b_0)$ is $\bigl(S(w)-b_0\,3^{K-b_0}\bigr)/2$. So $S(w)$
and the cell determine $b_0$ and then $S(v)$, and induction on $A$
gives $w$. The closing text cites this at P 47 as a fact recorded
elsewhere, checked by program for $A\le24$; the first report notes
that the rule at P 23 proves it.

**F3 (rotation; P 27-32).** Let $\operatorname{rot}w=b_1\cdots
b_{A-1}b_0$. Then

$$
2\,S(\operatorname{rot}w)=3^{b_0}S(w)+b_0\Delta ,
$$

and, for $w=uv$ with $|u|=i$,

$$
2^{\,i}\,S(vu)=3^{|u|_1}S(w)+S(u)\,\Delta .
$$

*Proof.* By F2, $S(vu)=3^{|u|_1}S(v)+2^{|v|}S(u)$ and
$2^{|u|}S(v)=S(w)-3^{|v|_1}S(u)$. So
$2^{\,i}S(vu)=3^{|u|_1}S(w)+\bigl(2^A-3^K\bigr)S(u)$. The first
identity is the case $i=1$, where $S(b_0)=b_0$. ∎

*Consequences, for $K\ge1$.* $\Delta$ is odd and prime to 3. So
$D\mid S(w)$ if and only if $D\mid S(\operatorname{rot}w)$, and
$\gcd\bigl(S(\operatorname{rot}w),D\bigr)=\gcd\bigl(S(w),D\bigr)$:
closing, and the greatest common divisor of the carry with the
conductor, are the same at every rotation.

**F4 (closing words are the traversals of integer cycles, for both
signs; P 34-49).** Let $K\ge1$.

(a) If $w$ closes, the numbers $x_t=S(\operatorname{rot}^tw)/\Delta$,
$0\le t<A$, are integers with $x_{t+1}=F_{b_t}(x_t)$, indices modulo
$A$, and $x_t\equiv b_t\pmod 2$. If $\Delta>0$ they are positive, so
$x_0$ is a point of a cycle of $T$ with $T^A(x_0)=x_0$, and $w$ is the
word of the parities of $x_0,T(x_0),\dots,T^{A-1}(x_0)$. If
$\Delta<0$, the numbers $y_t=-x_t=S(\operatorname{rot}^tw)/D$ are
positive and $y_0$ is a point of a cycle of $T'$ with the same word.

(b) Conversely, let $x$ be a positive integer with $T^A(x)=x$ whose
word of parities over these $A$ steps is $w$, with $K$ letters 1.
Then $\Delta>0$, $w$ closes and $x=S(w)/\Delta$. For $T'$ in place of
$T$: $\Delta<0$, $w$ closes and $y=S(w)/D$.

(c) So $w\mapsto S(w)/D$ is a bijection from the closing words of the
cell onto the positive integers $x$ with $T^A(x)=x$ (with
$T'^A(x)=x$ when $\Delta<0$) whose $A$ steps have $K$ odd values. A
cycle of least period $p$ contributes its $p$ points when $p$ divides
$A$ and its $A$ steps have $K$ odd values, and nothing otherwise: $H$
is the sum of the least periods of the cycles that are met.

*Proof.* (a) By F3 every $S(\operatorname{rot}^tw)$ is divisible by
$D$. Dividing the first identity of F3, applied to
$\operatorname{rot}^tw$, by $2\Delta$ gives
$x_{t+1}=(3^{b_t}x_t+b_t)/2$. As $x_{t+1}$ is an integer,
$3^{b_t}x_t+b_t$ is even, so $x_t\equiv b_t\pmod 2$: the branch
applied is the branch that $T$ takes at $x_t$. The carry is positive
because $K\ge1$, which gives the sign. For $\Delta<0$ put $y=-x$:
$F_b(-y)=-F'_b(y)$ with $F'_0(y)=y/2$ and $F'_1(y)=(3y-1)/2$, the
branches of $T'$, and $y_t\equiv b_t\pmod 2$. (b) By F1, $F_w(x)=x$
reads $2^Ax=3^Kx+S(w)$, that is $S(w)=x\Delta$. If $K$ were 0 the
carry would be 0 and $x\Delta=0$; so $K\ge1$, $S(w)>0$ and
$\Delta>0$. For $T'$ the composition is $(3^Ky-S(w))/2^A$, so
$S(w)=-y\Delta=yD$. (c) The map is well defined by (a) and onto by
(b). It is injective because $w$ is the word of the parities of the
orbit of $S(w)/D$; the injectivity of the carry gives the same. The
points of one cycle with $T^A(x)=x$ are all its points, and their
number is the least period. ∎

**F5 (powers; P 51-53).** Let $w\in W(a,k)$, $Q=2^a$, $B=3^k$ and
$r\ge1$. Then

$$
S(w^r)=S(w)\,\Phi_r,\qquad\Delta(w^r)=\Delta(w)\,\Phi_r,\qquad
\Phi_r=\sum_{i=0}^{r-1}Q^{\,i}B^{\,r-1-i}=\frac{Q^r-B^r}{Q-B}>0 .
$$

So $S(w^r)/\Delta(w^r)=S(w)/\Delta(w)$, and $w^r$ closes at the cell
$(ra,rk)$ if and only if $w$ closes at $(a,k)$.

*Proof.* By F2, $S(w^r)=B\,S(w^{r-1})+Q^{\,r-1}S(w)$, and
$\Phi_r=B\,\Phi_{r-1}+Q^{\,r-1}$; induction on $r$. The conductor is
$Q^r-B^r$. ∎

**Repair.** P 52 adds that $\Phi_r$ is odd and prime to 3. It is odd.
It is prime to 3 when $k\ge1$, since then
$\Phi_r\equiv Q^{\,r-1}\pmod 3$; for the word $w=0$ and $r=2$,
$\Phi_2=3$. The first report notes this at its line 33. No proof on
this page or on the pages of L13572, L13573 and L13574 uses the
assertion.

**F6 (the depth of a power; P 55-56).** If
$t=\Delta_0/2^{A_0}$ lies in $(0,1)$ and $r\ge1/t$, then
$2^{rA_0}-3^{rK_0}\ge2^{rA_0-1}$.

*Proof.* $(1-t)^{-r}=\bigl(1+t/(1-t)\bigr)^r\ge1+rt/(1-t)\ge1+rt\ge2$,
so $\bigl(3^{K_0}/2^{A_0}\bigr)^r=(1-t)^r\le1/2$. ∎

**F7 (the size of a cell; P 58-60).** With $p=K/A$,

$$
\frac{2^{A\,h(p)}}{A+1}\le N\le2^{A\,h(p)},
$$

and $h$ is strictly decreasing on $[1/2,1]$.

*Proof.* For $K=0$ and $K=A$ all three numbers are at most 1 and
$N=1$. Let $0<K<A$. The numbers
$\beta_j=\binom Ajp^{\,j}(1-p)^{A-j}$, $0\le j\le A$, have sum 1, and
$\beta_K=N\,2^{-A\,h(p)}$. The ratio
$\beta_{j+1}/\beta_j=(A-j)p/\bigl((j+1)(1-p)\bigr)$ decreases in $j$;
it is $(A-K+1)/(A-K)>1$ at $j=K-1$ and $K/(K+1)<1$ at $j=K$. So
$\beta_K$ is the largest of $A+1$ numbers of sum 1, and
$1/(A+1)\le\beta_K\le1$. Last, $h'(p)=\log_2\bigl((1-p)/p\bigr)<0$ for
$p>1/2$. ∎

**F8 (orthogonality; P 62-66).** For an integer $s$,
$\sum_{h=0}^{D-1}e(hs/D)$ is $D$ when $D\mid s$ and 0 otherwise. So

$$
1+R=\sum_{h=0}^{D-1}\widehat\mu(h/D)=\frac{D\,H}{N},
$$

and for every divisor $q$ of $D$,

$$
\frac{q\,c(q)}N=\sum_{j=0}^{q-1}\widehat\mu\Bigl(\frac{j\,(D/q)}{D}\Bigr),
\qquad
\sum_{h=0}^{D-1}\bigl|\widehat\mu(h/D)\bigr|^2
=\frac D{N^2}\sum_{z=0}^{D-1}\#\{w:\ S(w)\equiv z\!\!\pmod D\}^2 .
$$

*Proof.* The first sum is a finite geometric series. The second
identity is the first with $q$ in place of $D$, since $j/q=j(D/q)/D$.
For the third, expand the square as a sum over pairs of words and
apply the first to the differences of their carries. All three hold
for $D=1$. ∎

**F9 (the values of $1+R$; P 68).** $H$ is a nonnegative integer. So
$1+R=DH/N$ is 0 or at least $D/N$.

## 2. The strip, and the size of an atom

**Lemma 2.1 (the strip; P 73-79, the closing text's J1).** Let a
nontrivial cycle of $T$ have least period $A_0$ and $K_0$ odd
elements. Then

$$
1<\frac{2^{A_0}}{3^{K_0}}\le\Bigl(\frac{10}9\Bigr)^{K_0},
$$

so $\Delta_0=2^{A_0}-3^{K_0}>0$ and $(A_0,K_0)$ is a strip cell.

*Proof.* Multiply the ratios $x_{t+1}/x_t$ round the cycle. An odd
element contributes $(3/2)\bigl(1+1/(3x_t)\bigr)$ and an even one
$1/2$, and the product is 1:

$$
\prod_{x_t\ \mathrm{odd}}\Bigl(1+\frac1{3x_t}\Bigr)
=\frac{2^{A_0}}{3^{K_0}} .                                    \tag{2.1}
$$

The cycle has an odd element, since halving alone never returns. So
every factor exceeds 1 and $2^{A_0}>3^{K_0}$, which is
$K_0/A_0<\kappa$. The odd elements are not 1, because 1 lies on the
trivial cycle only; so they are at least 3 and each factor is at most
$10/9$. Hence $2^{A_0}\le(10/3)^{K_0}$, and $(10/3)^4<2^7$ because
$10^4<2^7\cdot3^4$. So $A_0/K_0<7/4$. ∎

*Remark.* The least element of a cycle of $T$, of $T'$ or of any
$T_c$ is odd: an even least element $m$ would be followed by $m/2$.
The trivial cycle has the words $(10)^{A/2}$ and $(01)^{A/2}$, with
$K/A=1/2$, which is no strip cell.

**Lemma 2.2 (the size of an atom; P 81-85, the closing text's J2).**
Put $\gamma=1-h(4/7)$. Then $\gamma>1/68$. On a strip cell
$N<2^{A\,h(4/7)}$, and on a deep strip cell

$$
\frac DN>2^{\gamma A-1}.
$$

*Proof.* A strip cell has $1/2<4/7<K/A$, so by F7
$N\le2^{A\,h(K/A)}<2^{A\,h(4/7)}$, and $D=\Delta\ge2^{A-1}$ on a deep
one. Since $h(4/7)=\log_27-8/7-(3/7)\log_23$, the comparison of
integers $7^{476}<2^{1013}\cdot3^{204}$ says that $h(4/7)<469/476$,
which is $67/68$. ∎

The second comparison of the closing text,
$7^{700}<2^{1493}\cdot3^{300}$, says that $h(4/7)<693/700$, so that
$\gamma>1/100$. Both readers made the two comparisons in integers.
By the first reader's enclosure, $\gamma=0.0147718639\ldots$.

## 3. The five assertions

Fix reals $C\ge0$ and $d\ge0$, an integer $A_s\ge1$ and a real
$\eta$ with $0\le\eta\le\gamma$. The assertions are:

- (i) every positive integer $x$ with $T^p(x)=x$ for some $p\ge1$ is
  1 or 2, which is the statement of L526;
- (ii) $H=0$ in every strip cell;
- (iii) $1+R\le C\,(A+K)^d\,2^{\eta A}$ in every strip cell with
  $A\ge A_s$;
- (iv) the same bound in every even deep strip cell with $A\ge A_s$;
- (v) there are an integer $A_1\ge1$ and a real polynomial $P(A,K)$,
  nonnegative on the strip cells with $A\ge A_1$, with
  $1+R\le P(A,K)$ in every strip cell with $A\ge A_1$.

**Theorem 3.1 (P 87-103, the closing text's J3, with the first
reader's range).** The five assertions are equivalent.

*Proof.* (i) implies (ii). A strip cell has $\Delta>0$ and $K\ge1$.
By F4(a) a closing word of it is the word of a cycle of $T$ over $A$
steps, with $K$ odd values. By the remark of section 2 the trivial
cycle gives $K/A=1/2$. So the cycle is nontrivial, against (i).

(ii) implies (iii), (iv) and (v). By F8, $1+R=DH/N=0$, and the right
sides are nonnegative; for (v) take $P=1$ and $A_1=1$.

(iii) implies (iv), which asks for less.

(iv) implies (i). Suppose a nontrivial cycle exists, with least
period $a$, with $k$ odd elements and with the word $w_0$ over one
period from one of its points. By Lemma 2.1, $\Delta_0=2^a-3^k>0$ and
$(a,k)$ is a strip cell. Put $\rho=k/a$ and $\theta=1-h(\rho)$. As
$\rho>4/7$ and $h$ decreases strictly, $\theta>\gamma\ge\eta$. Let
$r$ be any even integer with $r\ge2^a/\Delta_0$ and $ra\ge A_s$, and
take the cell $(A,K)=(ra,rk)$. It is even, it is a strip cell
because $K/A=\rho$, and it is deep by F6. The word $w_0^r$ closes
there by F4(b), so $H\ge1$, and by F9 and F7

$$
1+R\ \ge\ \frac DN\ \ge\ 2^{A-1}\,2^{-A\,h(\rho)}=2^{\theta A-1}.
                                                              \tag{3.1}
$$

By (iv) and $A+K\le2A$ this is at most $C\,2^d\,A^d\,2^{\eta A}$, so
that

$$
2^{(\theta-\eta)A}\le2^{d+1}\,C\,A^d .
$$

For $C=0$ this is false at once. For $C>0$ it is false as soon as
$r$ is large, because $\theta-\eta>0$. So no nontrivial cycle exists.

(v) implies (i). A real polynomial satisfies $|P(A,K)|\le c\,A^n$
for $0\le K\le A$ and $A\ge1$, with $n$ its degree and $c$ the sum of
the absolute values of its coefficients. So it satisfies the
condition of Theorem 4.1 below, which gives (i). ∎

**Repair: the constant and the range of the exponent.** The closing
text fixes $C>0$ and $0\le\eta<1-h(4/7)$ (P 88), and its note at
P 104-105 says that with $C\le0$ the bounds (iii) and (v) "are false
outright", so that the equivalence needs $C>0$. That is wrong at
$C=0$. With $C=0$ the bound says that $H=0$ on the cells it names.
This holds under L526, and the step "(iv) implies (i)" needs one
closing word only. For $C<0$ the note is right: $1+R\ge0$, so the
bound fails on every cell it names, whatever L526 is. The upper end
of the range may be included, because the proof uses
$\theta>\eta$ and has $\theta>\gamma$ strictly. The first report
makes both points at its lines 37 to 39, and the second report
confirms them in its section 1, where it adds that the closing text's
open range is valid, and narrower.

**Remarks of the readers, outside the statement.** The same proof
gives the equivalence for every real $\eta<0$ as well. No range of
exponents is shown to be best possible.

## 4. A general majorant

**Theorem 4.1 (the first reader's form of the second half of P
94-95).** Let $A_1\ge1$ be an integer and $P$ a real function,
defined and nonnegative on the strip cells with $A\ge A_1$. Suppose
that for each strip cell $(a,k)$

$$
\lim_{r\to\infty}\frac{\log_2\max\bigl(1,P(ra,rk)\bigr)}{ra}=0,
                                                              \tag{4.1}
$$

the limit over the integers $r$. Then the assertion

$$
1+R\le P(A,K)\quad\text{in every strip cell with }A\ge A_1  \tag{4.2}
$$

is equivalent to (i).

*Proof.* If (i) holds, then $H=0$ in every strip cell, as in the
first step of Theorem 3.1, and $1+R=0\le P$. Conversely suppose (4.2)
and a nontrivial cycle, with $a$, $k$, $w_0$, $\Delta_0$ and $\theta$
as in the proof of Theorem 3.1. By (4.1) there is an $r_1$ with
$\max\bigl(1,P(ra,rk)\bigr)\le2^{\theta ra/2}$ for $r\ge r_1$. Take
an even $r\ge r_1$ with $r\ge2^a/\Delta_0$, $ra\ge A_1$ and
$\theta ra>2$. By (3.1), on the cell $(ra,rk)$,

$$
1+R\ \ge\ 2^{\theta ra-1}\ >\ 2^{\theta ra/2}\ \ge\ P(ra,rk),
$$

against (4.2). ∎

Only the values of $P$ at the cells $(ra,rk)$ with $ra\ge A_1$ enter
(4.1), the function $\max(1,P)$ allows $P$ to vanish, and the limit
need not be uniform in $(a,k)$. The cutoff $A_1$ of (4.2) is one
number for all cells.

**Existence.** The assertion "there are an integer $A_1\ge1$ and a
function $P$ as in Theorem 4.1 for which (4.2) holds" is equivalent
to (i): one direction is Theorem 4.1, and for the other take $P=1$.
In the same way, each of (iii), (iv) and the bound of section 5 is
equivalent to (i) when it is asked for some $C$, $d$, $A_s$ and
$\eta$ of the stated ranges instead of fixed ones.

**The condition (4.1) is sufficient and not necessary.** This is the
second reader's example. Let $P=0$ on the strip cells of even length
and $P=2^A$ on those of odd length. Then (4.2) is equivalent to (i):
it holds when every $H$ is 0, and a nontrivial cycle gives a closing
word on cells of even length $ra$, where (4.2) asks for $H=0$. But on
the multiples of the strip cell $(5,3)$ the quotient in (4.1) is 1
for odd $r$ and 0 for even $r$, so the limit does not exist.

**Repair: the last clause.** The closing text prints, as its clause
(e): "$1+R\le P(A,K)$ on all strip cells with $A\ge A_1$, for one
fixed polynomial $P\ge0$ (resp. any function $P$ with
$\log_2P(A,K)/A\to0$ along every ray)". As printed the second half
has no domain for $P$, takes the logarithm of a function that may
vanish, as the natural majorant under L526 does, and does not say
which rays are meant or in what sense the limit is taken. Assertion
(v) and Theorem 4.1 are the first reader's replacement (first report,
lines 21 to 27), in the wording of the second report's section 1.

## 5. The slice

Let $(A,K)$ be an even strip cell with $A=2m$, and put
$j=\lfloor K/2\rfloor-1$. The **slice** is the set of the words
$0\,u\,1\,v$ of $W(A,K)$ with $|u|=m-2$, $|u|_1=j$, $|v|=m$ and
$|v|_1=\lceil K/2\rceil$. It has
$N_a=\binom{m-2}{j}\binom m{\lceil K/2\rceil}$ words. $J$ is the
number of closing words of the slice, and $Q=DJ/N_a$.

**Theorem 5.1 (P 107-119, the closing text's J4).** (a) Every word of
$W(A,K)$ has a rotation in the slice; in particular $N_a>0$. (b)
$J\le H\le AJ$, and $H>0$ implies $Q\ge D/N$. (c) For $C$, $d$, $A_s$
and $\eta$ as in section 3, assertion (i) is equivalent to

$$
Q\le C\,(A+K)^d\,2^{\eta A}\quad
\text{in every even deep strip cell with }A\ge A_s .          \tag{5.1}
$$

*Proof.* (a) Read the indices of $w$ modulo $A$, put $a=m-1$ and
$h_i=b_i+b_{i+1}+\cdots+b_{i+a-1}$. Then
$h_{i+1}-h_i=b_{i+a}-b_i$ is $-1$, 0 or 1, and the mean of the $h_i$
is $aK/A=K/2-K/A$. A strip cell has $1/2<K/A<1$, so the mean lies in
the open interval from $K/2-1$ to $K/2-1/2$. For $K=2b$ this is the
interval from $b-1$ to $b-1/2$, and for $K=2b+1$ the interval from
$b-1/2$ to $b$. Neither holds an integer, and in both the integer
part of the mean is $b-1=j$. So some $h_i$ is at most $j$ and some is
at least $j+1$. A cyclic sequence of integers that changes by at most
1 at each step and takes a value at most $j$ and a value at least
$j+1$ has a step from $j$ to $j+1$: there is an $i$ with $h_i=j$ and
$h_{i+1}=j+1$, so that $b_i=0$ and $b_{i+a}=1$. Then
$\operatorname{rot}^iw=0\,u\,1\,v$, where $u$ is the next
$a-1=m-2$ letters, of weight $h_i-b_i=j$, the letter 1 stands at
offset $a$, and $v$ is the remaining $A-a-1=m$ letters, of weight
$K-j-1=\lceil K/2\rceil$. The cell is not empty, so the slice is not.

(b) The slice is a part of $W(A,K)$, so $J\le H$ and $N_a\le N$. By
F3 the rotations of a closing word close, and by (a) one of them is
in the slice; the rotations of one word number at most $A$. So
$H\le AJ$. If $H>0$ then $J\ge1$, and $Q=DJ/N_a\ge D/N$.

(c) If (i) holds, then $H=0$ in every strip cell, so $J=0$ and
$Q=0$. Conversely, by (b) and F8,

$$
1+R=\frac{D\,H}N\le\frac{D\,A\,J}{N}=A\,\frac{N_a}N\,Q\le A\,Q ,
$$

so (5.1) gives assertion (iv) with $d+1$ in place of $d$, and Theorem
3.1 gives (i). ∎

The first even strip cell is $(8,5)$. The proof of (a) covers the
words that are powers of shorter words, whose rotations are fewer
than $A$.

## 6. Where this page departs from the closing text

- **The constant $C=0$** is allowed, and the closing text's note at
  P 104-105 is wrong about it: section 3.
- **The exponent $\eta=1-h(4/7)$** is allowed, where the closing text
  has the range open at its upper end: section 3.
- **The last clause** on a general majorant is replaced by assertion
  (v) and Theorem 4.1, with its condition (4.1), which is sufficient
  and not necessary: section 4.
- **$\Phi_r$ is prime to 3** needs $k\ge1$, and nothing uses it: F5.
- **The injectivity of the carry** is proved from the rule of F2,
  where the closing text cites a recorded fact and a program: F2.
- **The slice.** The closing text states $H\le AJ$ and says that the
  bound, which it does not write out, is equivalent to L526 "under
  the hypotheses of J3". Theorem 5.1 writes the bound (5.1), adds
  $J\le H$ and $N_a>0$ and takes the range of section 3. The first
  report found no error here.

## 7. What the proof does not give

It proves nothing about L526, and it gives no bound for $1+R$ on a
strip cell: under (i) the quantity is 0, and without (i) the proof
shows only that it is large on some cells. No step can be tested on a
nontrivial cycle, since none is known. The equivalences use the
whole cell: the count $H$ includes the words that are powers of
shorter words, and a bound for primitive words alone does not enter
the step "(iv) implies (i)", which uses the word $w_0^r$.
