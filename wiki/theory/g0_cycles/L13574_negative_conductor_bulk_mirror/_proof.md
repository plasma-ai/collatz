---
name: theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_proof
desc: |
  The proof of L13574. The carry of a word made of a cycle word of
  the map with 3y - 1, a free middle word and the cycle word again
  is, modulo the conductor and after division by a power of 3, a
  small multiple of the distance from the middle word's fixed point
  to the cycle point. Many middle words have a small fixed point, a
  short prefix pins their phases at the peak of the kernel, and
  explicit cells with a count give the bound. The cells and the
  count are the first reader's.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_proof

[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|..]]

***

This page proves
[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_index|L13574]].
It is author-recorded and uses no claim of the corpus and no
published theorem; the two inequalities for the sine that it uses
are stated with their reasons in section 1. It cites four items of
the foundations on the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]]:
F1 (composition), F2 (the carry of a product), F3 (rotation) and F5
(powers). It does not use the statement of L13571. Section 6 uses four enclosures of
real numbers that both readers computed in rational arithmetic.

**Where the argument comes from.** The identity of section 2, the
lemma of section 3 and the kernel of section 1 are items J19, J22 and
part of J20 of the closing text of working notes of October 2026
(lines 378 to 386, 446 to 480, and 395 to 403 with 422 to 425 of the
snapshot `evidence/assets/focused_readings/judge_proofs.txt` in the
folder of L13571, cited below as P). A first reader found the
algebra correct, read the distance of the closing text as a centered
one, supplied the definitions that the closing text leaves out, and
replaced its asymptotic count by the explicit cells of sections 4
and 5 (first report, lines 133 to 181). A second reader confirmed
each step (second report, section 4). Both reports are in the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]].
Each departure from the closing text is marked **Repair**.

## 0. Conventions

A word $w=b_0\cdots b_{A-1}$ has length $|w|$, $|w|_1$ letters 1,
the carry $S(w)=\sum_{i:\,b_i=1}2^{\,i}3^{\,\#\{j>i:\ b_j=1\}}$ and
$\Delta(w)=2^{|w|}-3^{|w|_1}$; $W(A,K)$ is the set of the
$N=\binom AK$ words of length $A$ with $K$ letters 1. In this page a
cell $(A,K)$ has $1\le K\le A$ and $3^K>2^A$, and $D=3^K-2^A$, which
is odd and prime to 3.

For an integer $m\ge1$ put $q=3^m$ and $n=\lfloor q/4\rfloor$. For
$w\in W(A,K)$, $\theta_q(w)$ is the class modulo 1 of
$\bigl(S(w)\,q'\bmod D\bigr)/D$, with $q'$ an inverse of $q$ modulo
$D$. With $e(t)=\exp(2\pi it)$,

$$
F_n(t)=\frac{\sin^2\bigl(\pi(n+1)t\bigr)}{(n+1)\,\sin^2(\pi t)},
\qquad
J_q(t)=\frac{F_n(t)^4}{(n+1)^3},
\qquad
G'_q(A,K)=\frac1N\sum_{w\in W(A,K)}J_q\bigl(\theta_q(w)\bigr),
$$

with $F_n(t)=n+1$ at the integers $t$. Both functions have period 1.
For $q=3$, $n=0$ and $J_3=1$. $\|t\|$ is the distance from a real
$t$ to the nearest integer.

$T'(y)=y/2$ for even $y$ and $(3y-1)/2$ for odd $y$. It has the
three cycles

$$
1;\qquad 5,\ 7,\ 10;\qquad
17,\ 25,\ 37,\ 55,\ 82,\ 41,\ 61,\ 91,\ 136,\ 68,\ 34 .
$$

For $y=1$, 5, 17 let $v$ be the word of the parities of the cycle
from $y$, of length $a$ with $b$ letters 1:

$$
(y,a,b,v)=(1,1,1,\ 1),\quad(5,3,2,\ 110),\quad(17,11,7,\ 11110111000),
$$

and put $\rho=3^b/2^a$, which is $3/2$, $9/8$ and $2187/2048$; so
$\rho>1$. As $-y$ is a periodic point of the shortcut map $T$ with
the same word, F1 of the proof page of L13571 gives
$S(v)=-y\,\Delta(v)=y\,(3^b-2^a)$, and by F5

$$
S(v^s)=-y\,\bigl(2^{sa}-3^{sb}\bigr)\qquad(s\ge0).            \tag{0.1}
$$

Last, $\kappa=\log_32$,
$h(p)=-p\log_2p-(1-p)\log_2(1-p)$, and for each $y$

$$
B_0=\kappa^b(1-\kappa)^{a-b},\qquad E_y=1+\frac{\log_3B_0}{b},\qquad
\beta=-\frac{\ln B_0}{\ln\rho},\qquad B=4\,(1+y).
$$

Here $0<B_0<1$, so $\beta>0$.

## 1. The kernel

**Lemma 1.1 (P 396-399).** $F_n(t)=(n+1)^{-1}\bigl|\sum_{l=0}^ne(lt)
\bigr|^2=\sum_{|g|\le n}\bigl(1-|g|/(n+1)\bigr)\,e(gt)$. So
$J_q\ge0$, $J_q(t)=\sum_{|g|\le4n}c_g\,e(gt)$ with coefficients
$c_g\ge0$, and

$$
G'_q(A,K)=\sum_{|g|\le4n}c_g\,\widehat\mu\bigl(g\,q'/D\bigr),\qquad
\widehat\mu(s)=\frac1N\sum_{w\in W(A,K)}e\bigl(s\,S(w)\bigr).
$$

*Proof.* The sum of the geometric series has absolute value
$|\sin(\pi(n+1)t)/\sin(\pi t)|$, and expanding the square gives the
coefficients. A product of four such sums has nonnegative
coefficients, supported on $|g|\le4n$. The last formula is the
average of $e\bigl(g\,\theta_q(w)\bigr)=e\bigl(g\,q'S(w)/D\bigr)$
over the cell. ∎

So $G'_q$ is a combination, with nonnegative coefficients, of the
values of $\widehat\mu$ at the fractions with denominator $D$ whose
numerators are small multiples of $q'$: it is the quantity of the
estimate named in section 7, on a cell of the other sign. Only
$J_q\ge0$ and the next lemma are used below.

**Lemma 1.2 (the peak; P 422-425).** If $\|t\|\le1/(4q)$, then
$J_q(t)\ge64\,q/\pi^8$.

*Proof.* Put $z=\pi(n+1)\|t\|$. As $n+1\le q/4+1\le2q$,
$0\le z\le\pi/2$, and on that interval $\sin z\ge2z/\pi$, by
concavity. Also $\sin(\pi\|t\|)\le\pi\|t\|$. For $t$ not an integer,

$$
F_n(t)=\frac{\sin^2z}{(n+1)\sin^2(\pi\|t\|)}
\ \ge\ \frac{4\,(n+1)^2\|t\|^2}{(n+1)\,\pi^2\|t\|^2}
=\frac{4\,(n+1)}{\pi^2},
$$

and at an integer $F_n=n+1$, which is larger. So
$J_q(t)\ge256\,(n+1)/\pi^8$, and $n+1>q/4$. ∎

**Repair.** The closing text defines the kernel "for $q\ge4$" (P
396), which leaves out $m=1$. With $n=\lfloor q/4\rfloor$ the
definition makes sense for $q=3$ and gives $J_3=1$; the first report
says so at its line 135.

## 2. The identity

Let $u\in W(L,k)$, let $i\ge0$ and $j\ge1$ be integers, and

$$
w=v^{\,i}\,u\,v^{\,j},\qquad A=L+(i+j)\,a,\qquad K=k+(i+j)\,b,\qquad
q=3^{\,jb}.
$$

**Lemma 2.1 (P 378-386, the closing text's J19, as an equality of
integers).**

$$
S(w)=-y\,\bigl(2^A-3^K\bigr)
+q\,2^{\,ia}\Bigl(S(u)+y\,\bigl(2^L-3^k\bigr)\Bigr).           \tag{2.1}
$$

*Proof.* By F2, applied twice,
$S(w)=3^{\,k+jb}S(v^i)+2^{\,ia}\bigl(3^{\,jb}S(u)+2^LS(v^j)\bigr)$.
Insert (0.1). The terms with $y$ are

$$
-y\Bigl(3^{k+jb}2^{ia}-3^{K}+2^{A}-2^{ia+L}3^{jb}\Bigr)
=-y\,\bigl(2^A-3^K\bigr)+y\,3^{jb}\,2^{ia}\bigl(2^L-3^k\bigr),
$$

which gives (2.1). ∎

**Lemma 2.2 (the pinned form; P 446-449 and 457-459).** Suppose
$3^k\ge2^{L+1}$, and put $d_u=3^k-2^L$ and $\xi'(u)=S(u)/d_u$. Then
$3^K\ge2^{A+1}$, $D=3^K-2^A\ge3^{(i+j)b}\,d_u$, and

$$
\theta_q(w)\equiv\tau\pmod 1,\qquad
\tau=\frac{2^{\,ia}\,d_u\,\bigl(\xi'(u)-y\bigr)}{D},\qquad
q\,|\tau|\le\rho^{-i}\,\bigl|\xi'(u)-y\bigr| .
$$

In particular $\|\theta_q(w)\|\le\rho^{-i}\,|\xi'(u)-y|/q$.

*Proof.* $3^K/2^A=(3^k/2^L)\,\rho^{\,i+j}\ge2$. Since
$2^a<3^b$,

$$
D=3^{(i+j)b}3^k-2^{(i+j)a}2^L\ \ge\ 3^{(i+j)b}\bigl(3^k-2^L\bigr).
$$

In (2.1) the bracket is $S(u)-y\,d_u=d_u\,(\xi'(u)-y)$ and the first
term is $y\,D$. So $S(w)\equiv q\,2^{ia}d_u(\xi'(u)-y)\pmod D$, and
multiplying by $q'$ gives $S(w)\,q'\equiv2^{ia}d_u(\xi'(u)-y)$,
which is $\tau D$. Last,
$q\,|\tau|\le3^{jb}\,2^{ia}\,|\xi'(u)-y|/3^{(i+j)b}$. ∎

**Repair: the distance is a centered one.** The closing text prints
(P 449) "$|q\,\theta_q(w)\bmod q|\le\rho_0^{-r_1}|\xi'(u)-y|$". Read
with the residue between 0 and $q$, this is false. The first
reader's example is $y=5$, $v=110$, $u=11$, $i=j=1$: there $D=473$,
$q=9$, $\xi'(u)=1$ and the right side is $32/9$, while the residue
of $q\,\theta_q$ between 0 and 9 is $2817/473$, which is larger. The
representative of smallest absolute value is $-1440/473$, and it
satisfies the bound. Lemma 2.2 states the bound for the number
$\tau$, that is for the distance from $q\,\theta_q$ to the nearest
multiple of $q$. The closing text's own script takes the
representative between $-q/2$ and $q/2$.

## 3. Middle words with a small fixed point

**Lemma 3.1 (P 450 and 460-462).** Let $3^k\ge2^{L+1}$. Every word
of $W(L,k)$ has a rotation $u$ with $\xi'(u)\le2k/3$. So at least
$\binom Lk/L$ words $u\in W(L,k)$ have $\xi'(u)\le2k/3$.

*Proof.* Here $k\ge2$. Put
$\xi'_t=S(\operatorname{rot}^tu)/d_u$, which is positive. By F3,
with $\Delta(u)=-d_u$, $\xi'_{t+1}=(3^{b_t}\xi'_t-b_t)/2$. So the
ratio $\xi'_{t+1}/\xi'_t$ is $1/2$ at a letter 0 and
$(3/2)\bigl(1-1/(3\xi'_t)\bigr)$ at a letter 1, and the product of
the $L$ ratios is 1:

$$
\prod_{t:\ b_t=1}\Bigl(1-\frac1{3\xi'_t}\Bigr)=\frac{2^L}{3^k}
\le\frac12 .
$$

Each factor is positive, being $2/3$ of a ratio of positive numbers.
If every $\xi'_t$ with $b_t=1$ exceeded $2k/3$, each factor would
exceed $1-1/(2k)$ and the product would exceed
$\bigl(1-1/(2k)\bigr)^k\ge1-k/(2k)=1/2$. So some rotation has
$\xi'\le2k/3$. The rotations of one word are at most $L$, so
$W(L,k)$ has at least $\binom Lk/L$ classes of rotations, and each
holds such a word. ∎

## 4. The cells

Fix one of the three $y$. For an integer $t\ge1$ put

$$
j=t,\qquad k=(bt)^2,\qquad L=\lfloor k\log_23\rfloor-1,\qquad
i=\Bigl\lceil\frac{\ln(Bk)}{\ln\rho}\Bigr\rceil,
$$

$$
x=a\,(i+t),\qquad A=L+x,\qquad K=k+b\,(i+t),\qquad m=bt,\qquad
q=3^m=3^{\,jb}.
$$

Suppose that $t$ is so large that

$$
t\ge2\Bigl(1+\frac{\ln(Bb^2)}{\ln\rho}\Bigr),\qquad
t\ge\Bigl(\frac4{\ln\rho}\Bigr)^2,\qquad
t\ge\frac{4a}{b^2},\qquad
k\,\Bigl(\log_23-\frac ab\Bigr)\ge2.                          \tag{4.1}
$$

Each condition holds for all large $t$; the last because $3^b>2^a$.

**Lemma 4.1 (first report, line 161; second report, section 4).**
Under (4.1):

- (1) $i\le t$, and $\rho^{\,i}\ge Bk\ge4\,(2k/3+y)$;
- (2) $k\le ka/b\le L<k\log_23-1$, so that $3^k\ge2^{L+1}$,
  $\kappa<k/L\le b/a$ and $L\le2k$;
- (3) $x\le2at\le k/2$, so that $x/A\le1/2$ and
  $x^2/A\le4\,(a/b)^2$;
- (4) $1\le K\le A$, $3^K\ge2^{A+1}$, and
  $\kappa<k/L\le K/A\le k/L+x/A$;
- (5) $(bt)^2\le K<\bigl(b\,(t+1)\bigr)^2$, so that $m\le\sqrt K$.

*Proof.* (1) $i\le1+\ln(Bb^2)/\ln\rho+2\ln t/\ln\rho$, and
$\ln t\le\sqrt t$. By the first condition the first two terms are at
most $t/2$; by the second, $\sqrt t\ge4/\ln\rho$, so
$2\sqrt t/\ln\rho\le t/2$. And $\rho^{\,i}\ge Bk$ by the choice of
$i$, with $Bk=4k+4yk\ge4\,(2k/3)+4y$. (2) By the fourth condition,
$L>k\log_23-2\ge ka/b\ge k$. By its definition
$L+1\le k\log_23$, which is $2^{L+1}\le3^k$ and gives $k/L>\kappa$;
and $\log_23<2$. (3) $x=a(i+t)\le2at$ by (1), and the third
condition gives $k=b^2t^2\ge4at$. Then $A\ge L\ge k\ge2x$, and
$x^2/A\le4a^2t^2/k$. (4) $K\le A$ because $k\le L$ and $b\le a$. The
depth is that of Lemma 2.2. $K/A$ is the mean of $k/L$ and $b/a$
with the weights $L/A$ and $x/A$, and $k/L\le b/a\le1$. (5)
$K=b^2t^2+b(i+t)\le b^2t^2+2bt$. ∎

**Lemma 4.2 (the count; first report, line 163).** Under (4.1),

$$
\frac{\binom Lk}{\binom AK}\ \ge\ e^{-8(a/b)^2}\,B_0^{\,i+t}.
$$

*Proof.* Put $U=b\,(i+t)=K-k$ and $V=(a-b)(i+t)=(A-K)-(L-k)$, so
$U+V=x=A-L$. Then

$$
\frac{\binom Lk}{\binom AK}
=\frac{K(K-1)\cdots(k+1)\ \cdot\ (A-K)(A-K-1)\cdots(L-k+1)}
       {A(A-1)\cdots(L+1)},
$$

with $U$, $V$ and $x$ factors in the three products; an empty
product is 1. The factors of the first are more than $k$, those of
the second more than $L-k$, and those of the denominator at most
$A$. So the quotient is at least

$$
\frac{k^U\,(L-k)^V}{A^x}
=\Bigl(\frac LA\Bigr)^x\Bigl[p^{\,b}(1-p)^{a-b}\Bigr]^{i+t},
\qquad p=\frac kL .
$$

Since $\ln(1-s)\ge-2s$ for $0\le s\le1/2$, by (3)
$(L/A)^x=(1-x/A)^x\ge e^{-2x^2/A}\ge e^{-8(a/b)^2}$. The function
$p^{\,b}(1-p)^{a-b}$ increases for $p\le b/a$, its logarithmic
derivative being $b/p-(a-b)/(1-p)$; so by (2) the bracket is at
least its value $B_0$ at $\kappa$. ∎

**Proposition 4.3 (the lower bound; first report, lines 165-166).**
Under (4.1),

$$
G'_q(A,K)\ \ge\ \frac{32}{\pi^8}\,e^{-8(a/b)^2}\,B_0\,B^{-\beta}\,
\frac{q^{\,E_y}}{K^{\,1+\beta}} .                              \tag{4.2}
$$

*Proof.* By (2) and Lemma 3.1 at least $\binom Lk/L$ words
$u\in W(L,k)$ have $0<\xi'(u)\le2k/3$. For each, the word
$w=v^iuv^j$ lies in $W(A,K)$, and distinct $u$ give distinct $w$. By
Lemma 2.2 and (1),

$$
\|\theta_q(w)\|\le\frac{\rho^{-i}\,|\xi'(u)-y|}{q}
\le\frac{\rho^{-i}\,(2k/3+y)}{q}\le\frac1{4q},
$$

so $J_q(\theta_q(w))\ge64q/\pi^8$ by Lemma 1.2. As $J_q\ge0$ on the
other words,

$$
G'_q(A,K)\ \ge\ \frac{64\,q}{\pi^8\,L}\cdot\frac{\binom Lk}{\binom AK}
\ \ge\ \frac{64\,q}{\pi^8\,L}\,e^{-8(a/b)^2}\,B_0^{\,i}\,B_0^{\,t}.
$$

Since $i\le1+\ln(Bk)/\ln\rho$ and $0<B_0<1$,
$B_0^{\,i}\ge B_0\,(Bk)^{-\beta}$. And $q\,B_0^{\,t}=q^{\,E_y}$,
because $3^{\,bE_y}=3^b\,B_0$. With $L\le2k$ and $k\le K$ this is
(4.2). ∎

## 5. The first assertion of the claim

Let $\delta>0$, $\varepsilon<E_y$, $C\ge1$, $d\ge0$ and an integer
$A_*\ge1$ be given. As $t$ grows: (4.1) holds; $A\ge L\ge k=(bt)^2$
exceeds $A_*$; $k/L$ tends to $\kappa$, because
$k\log_23-2<L<k\log_23$; and $x/A\le2at/k$ tends to 0. So by (4) of
Lemma 4.1, $\kappa<K/A<\kappa+\delta$ for all large $t$, with
$1\le K\le A$, $3^K\ge2^{A+1}$ and $1\le m\le\sqrt K$. By (4.2),

$$
\frac{G'_{3^m}(A,K)}{C\,A^d\,3^{\varepsilon m}}
\ \ge\ c\ \frac{3^{\,bt\,(E_y-\varepsilon)}}{K^{\,1+\beta}\,A^d},
$$

with a constant $c>0$ that depends on $y$ and $C$ only. Here
$K<b^2(t+1)^2$ and $A\le2k+2at$ are bounded by polynomials in $t$,
and $E_y-\varepsilon>0$, so the right side tends to infinity. Hence
for every large $t$ the cell $(A,K)$ and the level $m=bt$ satisfy
all that the claim asks. ∎

For $y=17$ and $t=10^6$ the cell is
$(A,K)=(77663173541341,\ 49000007003822)$, with $i=546$ and
$m=7000000$; both readers computed it.

**Repair: the definitions and the count.** The closing text states
the consequence as (P 450-456): "at cells built this way with u
ranging over a deep twin cell of slope tending to log_3 2 from
above, r2 K0 <= sqrt K, r1 = O(log K): G'^J_q >= c q^{e'} / poly(K)",
and in its proof takes "$r_1=O(\log K)$", "$x^2/A=O(1)$" and "the
$r_1$ factor is $K^{-O(1)}$" (P 464-471). It does not define
$G'^J_q$ or the mirrored window. The first report notes that an
upper bound for the order of the prefix length does not give the
pinning, which needs the lower bound $\rho^{\,i}\ge4(2k/3+y)$, and
that $m\le\sqrt K$ alone does not give the last step, which needs
$m$ to grow like $\sqrt K$. Sections 0, 4 and 5 are the first
reader's replacement: the definition of $G'_q$, the cells, the four
conditions (4.1) and the constants of (4.2). The exponent $E_y$ is
the closing text's $e'$.

## 6. The mirrored estimate

Put $\kappa_1=\ln2/(\ln3+1/600000)$, so $\kappa_1<\kappa$, and
$\alpha_*=1-h(\kappa_1)/(\kappa_1\log_23)$.

**Certificate (computed by both readers in rational arithmetic).**

$$
\begin{array}{c|cc}
 & \text{more than} & \text{less than}\\ \hline
\alpha_* & 0.0500422912 & 0.0500422913\\
E_1 & 0.5807795407 & 0.5807795408\\
E_5 & 0.1271307450 & 0.1271307451\\
E_{17} & 0.0623237742 & 0.0623237743
\end{array}
$$

So $\alpha_*<E_{17}<E_5<E_1$ and $E_1>0.58$. The first reader sums
40 terms of the series of $\ln z$ in powers of $(z-1)/(z+1)$ with a
bound for the tail and rounds outward; the second reduces each
logarithm to an argument between 1 and 2 and sums 100 terms of
another series.

**Theorem 6.1.** Let $C\ge1$ and $d\ge0$. The assertion

$$
G'_{3^m}(A,K)\le C\,A^d\,3^{\varepsilon m}\quad
\text{for every cell with }3^K\ge2^{A+1},\
\kappa<K/A<2\kappa-\kappa_1,\ \text{and every integer }1\le m\le\sqrt K
$$

is false for every $\varepsilon<E_1$, so for every
$\varepsilon<0.58$; and for every $\varepsilon<\alpha_*$ each of the
three $y$ gives cells on which it fails. The same holds with
$K/A\le2\kappa-\kappa_1$ in place of $K/A<2\kappa-\kappa_1$.

*Proof.* Section 5 with $\delta=\kappa-\kappa_1$ and $A_*=1$, for
$y=1$ in the first case and for any of the three $y$ in the second,
since $\varepsilon<\alpha_*<E_y$. The cells found lie in the open
window, which is a part of the closed one. ∎

## 7. What the estimate mirrors, and what is not proved

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|The research page on the coarse bulk]]
states an estimate on cells of positive conductor: with
$D=2^A-3^K$ and the same $\theta_q$, $J_q$ and average, written
$G_q$, it asks for $G_{3^m}(A,K)\le C\,A^d\,3^{\varepsilon m}$ on
every cell with $2^A\ge2\cdot3^K$ and $K/A\ge\kappa_1$ and for every
$1\le m\le\sqrt K$, with some $\varepsilon<\alpha_*$, and proves that
this would give L526, given that every start up to 200000 reaches 1.
Theorem 6.1 is about the statement that results when the condition
$2^A\ge2\cdot3^K$ is replaced by $3^K\ge2\cdot2^A$ and the window
$\kappa_1\le K/A<\kappa$ by its reflection in $\kappa$.

**Not proved here.** Nothing about the estimate on cells of positive
conductor: it is neither proved nor refuted, and no converse from
L526 to it is known. The construction uses that $\rho>1$, which
holds for the cycles of $T'$ and for no cycle of $T$.

**A reading of the closing text that goes too far.** After its proof
the closing text adds (P 474-480) that on cells of positive
conductor "only positive T-cycles can create shadows". The first
report notes that this overreaches if it is meant to include
reductions modulo $q$: the research page named above has a word of a
cell of positive conductor, built from the cycle through 5 of $T'$,
whose phase is within $1/36$ of an integer at the level $q=9$. Both
readers checked that example. It is one word at one level and does
not refute the estimate on cells of positive conductor either.
