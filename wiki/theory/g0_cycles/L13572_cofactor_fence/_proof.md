---
name: theory/g0_cycles/L13572_cofactor_fence/_proof
desc: |
  The proof of L13572. A word of a cell is the word of an integer
  cycle of the map with 3y + e, e the cofactor of the greatest common
  divisor of its carry and the conductor, so c(M) counts cycle points
  of the map with 3y + Delta/M; powers of words keep these
  divisibilities. On the cells (5r, 3r) a cycle of the map with
  3y + 5 has least element at most 28, a finite list gives
  c(Delta/5) = 10 for every r, and the size of the cell gives the
  fence. With what the closing text printed at each repair.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13572_cofactor_fence/_proof

[[theory/g0_cycles/L13572_cofactor_fence/_index|..]]

***

This page proves
[[theory/g0_cycles/L13572_cofactor_fence/_index|L13572]]. It is
author-recorded, self-contained, and uses no claim of the corpus and no
published theorem. The elementary foundations F1, F2 (with carry
injectivity), F5, F7, F8 and the odd-least-element observation (shared
with the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]])
are proved inline in section 0 below; this page does not use the
statement of L13571.

**Where the argument comes from.** Clauses (a) and (b) are item J13
of the closing text of working notes of October 2026, with its item
J12 for section 1 (lines 293 to 310 and 266 to 286 of the snapshot
`evidence/assets/focused_readings/judge_proofs.txt` in the folder of
L13571, cited below as P). A first reader found the proofs correct,
added a hypothesis to clause (b), made the closing text's "Reading"
into clause (c), and proved the count of section 4 for every $r$
(first report, lines 56 to 80). A second reader confirmed this and
gave the finite list of section 4 (second report, section 2). Both
reports are in the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]].
Each departure from the closing text is marked **Repair**.

## 0. Conventions

Those of section 0 of the proof page of L13571: the cell $W(A,K)$
with $N=\binom AK$ words, the carry $S(w)$, $\Delta=2^A-3^K$, and
$c(M)$, the number of $w\in W(A,K)$ with $M\mid S(w)$, for a
positive integer $M$. For an odd integer $e\ge1$, $T_e(y)=y/2$ for
even $y$ and $(3y+e)/2$ for odd $y$; its branches are
$F^{(e)}_0(y)=y/2$ and $F^{(e)}_1(y)=(3y+e)/2$, and $F^{(e)}_w$
applies the letters of $w$ in order. A cycle is a periodic orbit in
the positive integers. Throughout, $(a,k)$ is a **base cell** with
$\Delta_0=2^a-3^k>0$, $r\ge1$, and

$$
A=ra,\qquad K=rk,\qquad\Delta_r=2^A-3^K,\qquad
q_r=\frac{\Delta_r}{\Delta_0}=\sum_{i=0}^{r-1}2^{ia}\,3^{(r-1-i)k}.
$$

Write $F_0(x)=x/2$, $F_1(x)=(3x+1)/2$, $F_w=F^{(1)}_w$, $|w|$ for the
length of a word $w$, $|w|_1$ for its number of letters 1,
$\Delta(w)=2^{|w|}-3^{|w|_1}$, $e(t)=\exp(2\pi i t)$, and
$h(p)=-p\log_2p-(1-p)\log_2(1-p)$ for $0<p<1$ with $h(0)=h(1)=0$. We
collect the five elementary foundations used below.

- **F1 (composition).** For $w\in W(A,K)$,
  $F_w(x)=\bigl(3^Kx+S(w)\bigr)/2^A$. *Proof.* Induction on $A$: appending
  0 divides by 2 and leaves $S$ unchanged; appending 1 maps
  $(3^Kx+S)/2^A$ to $(3^{K+1}x+3S+2^A)/2^{A+1}$, matching
  $S(w1)=3S(w)+2^A$. ∎
- **F2 (product carry and injectivity on a cell).** For words $u,v$ and a
  letter $b$, $S(uv)=3^{|v|_1}S(u)+2^{|u|}S(v)$,
  $\Delta(uv)=3^{|v|_1}\Delta(u)+2^{|u|}\Delta(v)$, and
  $S(bv)=b\,3^{|v|_1}+2S(v)$ (letters 1 of $u$ gain $|v|_1$ later 1s and
  those of $v$ shift by $|u|$). Consequently $S$ is injective on $W(A,K)$:
  for $w=b_0v$, $b_0\equiv S(w)\pmod2$ and
  $S(v)=\bigl(S(w)-b_03^{K-b_0}\bigr)/2$, so induction on $A$ recovers $w$. ∎
- **F5 (powers).** For $v\in W(a,k)$ with $Q=2^a$, $B=3^k$, and $r\ge1$,
  $S(v^r)=S(v)\Phi_r$ and $\Delta(v^r)=\Delta(v)\Phi_r$, where
  $\Phi_r=\sum_{i=0}^{r-1}Q^iB^{r-1-i}=(Q^r-B^r)/(Q-B)$ (induction on $r$
  via F2: $S(v^r)=B\,S(v^{r-1})+Q^{r-1}S(v)$). ∎
- **F7 (cell size).** With $p=K/A$, $2^{A\,h(p)}/(A+1)\le N\le 2^{A\,h(p)}$.
  *Proof.* Trivial for $K\in\{0,A\}$. For $0<K<A$,
  $\beta_j=\binom Ajp^j(1-p)^{A-j}$ ($0\le j\le A$) sum to 1 and peak at
  $j=K$ (since $\beta_{j+1}/\beta_j=(A-j)p/((j+1)(1-p))$ exceeds 1 for
  $j=K-1$ and is below 1 for $j=K$), so $1/(A+1)\le\beta_K=N\,2^{-A\,h(p)}\le1$. ∎
- **F8 (orthogonality).** For any positive integer $q$ dividing $D=|\Delta|$,
  $\sum_{j=0}^{q-1}e(js/q)$ is $q$ when $q\mid s$ and 0 otherwise; summing
  over $w\in W(A,K)$ and dividing by $N$ gives
  $q\,c(q)/N=\sum_{j=0}^{q-1}\widehat\mu\bigl(j(D/q)/D\bigr)$. ∎
- **Odd least element.** The least element $m$ of any cycle of $T_e$ in
  the positive integers is odd: if $m$ were even, $T_e(m)=m/2<m$ would
  lie in the cycle. ∎

## 1. Words as cycles of the maps with 3y + e

**Lemma 1.1 (composition).** For $w\in W(A,K)$,
$F^{(e)}_w(y)=\bigl(3^Ky+e\,S(w)\bigr)/2^A$.

*Proof.* $F^{(e)}_b(y)=e\,F_b(y/e)$ for each letter $b$, so
$F^{(e)}_w(y)=e\,F_w(y/e)$, and F1 gives the formula. ∎

**Lemma 1.2 (a positive integer fixed point is a cycle point).** Let
$e\ge1$ be odd, $w=b_0\cdots b_{A-1}$ and $y$ a positive integer with
$F^{(e)}_w(y)=y$. Then $T_e^A(y)=y$, and $w$ is the word of the
parities of $y,T_e(y),\dots,T_e^{A-1}(y)$.

*Proof (P 279-282).* Write $w=bv$ and $z=F^{(e)}_b(y)=(3^by+be)/2>0$,
which lies in $\mathbb Z[1/2]$. The rest of the composition gives
$F^{(e)}_v(z)=y$, so by Lemma 1.1
$z=\bigl(2^{A-1}y-e\,S(v)\bigr)/3^{|v|_1}$, which lies in
$\mathbb Z[1/3]$. So $z$ is a positive integer. Then $3^by+be$ is even, and
as $e$ is odd, $y\equiv b\pmod 2$: the branch $b$ is the branch that
$T_e$ takes at $y$, and $z=T_e(y)$. Also
$F^{(e)}_{vb}(z)=F^{(e)}_b\bigl(F^{(e)}_v(z)\bigr)=F^{(e)}_b(y)=z$,
so $z$ is an integer fixed point for the rotated word $vb$. Repeat
$A$ times. ∎

**Lemma 1.3 (the cofactor of a word; P 269-272, the closing text's
J12(a)).** Let $K\ge1$ and $\Delta>0$. For $w\in W(A,K)$ put
$g=\gcd\bigl(S(w),\Delta\bigr)$, $e=\Delta/g$ and $y=S(w)/g$. Then
$e$ is odd and prime to 3, $y$ is a positive integer prime to $e$,
$T_e^A(y)=y$, and $w$ is the word of the parities of the orbit of
$y$ over these $A$ steps. Conversely, let $e\ge1$ be odd and $y$ a
positive integer with $T_e^A(y)=y$ whose word over these $A$ steps
is $w$, with $K$ letters 1. Then $K\ge1$, $\Delta>0$ and
$\Delta\,y=e\,S(w)$. If moreover $\gcd(y,e)=1$, then $e$ divides
$\Delta$, $S(w)=(\Delta/e)\,y$ and
$\gcd\bigl(S(w),\Delta\bigr)=\Delta/e$.

*Proof.* $\Delta$ is odd and prime to 3 because $K\ge1$, and so is
its divisor $e$. The carry is positive, so $y>0$, and
$\gcd(y,e)=\gcd(S/g,\Delta/g)=1$. By Lemma 1.1,
$F^{(e)}_w(y)=\bigl(3^KS/g+\Delta S/g\bigr)/2^A=S/g=y$, and Lemma 1.2
applies. Conversely the word $w$ follows the branches of $T_e$ at
$y$, so $F^{(e)}_w(y)=y$, which is $2^Ay=3^Ky+e\,S(w)$. If $K$ were
0 the carry would be 0 and $\Delta y=0$ with $\Delta=2^A-1$; so
$K\ge1$, $S(w)>0$ and $\Delta>0$. If $\gcd(y,e)=1$ then $e$ divides
$\Delta$, and
$\gcd\bigl((\Delta/e)\,y,(\Delta/e)\,e\bigr)=\Delta/e$. ∎

**Lemma 1.4 (what $c(M)$ counts; the closing text's J12(b), as the
first report states it at its line 70).** Let $K\ge1$, $\Delta>0$,
$M$ a positive divisor of $\Delta$ and $e=\Delta/M$. Then
$w\mapsto S(w)/M$ is a bijection from the words $w\in W(A,K)$ with
$M\mid S(w)$ onto the positive integers $y$ with $T_e^A(y)=y$ whose
$A$ steps have $K$ odd values. So $c(M)$ is the sum of the least
periods $p$ of the cycles of $T_e$ for which $p$ divides $A$ and the
$A$ steps have $K$ odd values. No condition $\gcd(y,e)=1$ is asked.

*Proof.* If $M\mid S(w)$, the integer $y=S(w)/M$ is positive and
$F^{(e)}_w(y)=\bigl(3^KS/M+\Delta S/M\bigr)/2^A=y$, so by Lemma 1.2
it is a point as described, with the word $w$. The map is injective
because the carry is injective on a cell (F2). It is onto by the
converse of Lemma 1.3, which gives $\Delta y=e\,S(w)$, that is
$S(w)=My$, for the word $w$ of $y$. ∎

For $M=\Delta$ this is F4 of the proof page of L13571: $e=1$,
$T_1=T$ and $c(\Delta)=H$.

## 2. Clause (a)

Let $v\in W(a,k)$. By F5, $S(v^r)=S(v)\,q_r$, so $q_r$ divides
$S(v^r)$. The words $v^r$ are distinct for distinct $v$, so at the
cell $(A,K)$, $c(q_r)\ge\binom ak$. And $q_r$ divides $\Delta_r$ with
$\Delta_r/q_r=\Delta_0$, so F8 gives

$$
\frac{q_r\,c(q_r)}N
=\sum_{j=0}^{q_r-1}\widehat\mu\Bigl(\frac{j\,\Delta_0}{\Delta_r}\Bigr).
\qquad\blacksquare
$$

This holds for $k=0$ as well, where every carry is 0.

## 3. Clause (b)

Let $e\ge1$ be odd, prime to 3 and a divisor of $\Delta_0$, and let
$w_1,\dots,w_{H_0}$ be distinct words of $W(a,k)$, each the word over
$a$ steps of a positive integer $y_i$ prime to $e$ with
$T_e^a(y_i)=y_i$. By the converse of Lemma 1.3,
$\Delta_0\,y_i=e\,S(w_i)$, so $S(w_i)=(\Delta_0/e)\,y_i$, and by F5

$$
S(w_i^r)=q_r\,\frac{\Delta_0}e\,y_i=M_r\,y_i,\qquad
M_r=\frac{\Delta_r}e .
$$

So $M_r$ divides $S(w_i^r)$. The words $w_i^r$ are distinct, since
their first $a$ letters are, so $c(M_r)\ge H_0$ at the cell $(A,K)$.
If $\Delta_r\ge2^{A-1}$ then $M_r\ge2^{A-1}/e$, and
$N\le2^{A\,h(k/a)}$ by F7, as $K/A=k/a$. Hence

$$
\frac{M_r\,c(M_r)}N\ \ge\ \frac{H_0}{2e}\,2^{(1-h(k/a))A}.
\qquad\blacksquare
$$

**Repair: the hypothesis that $e$ divides $\Delta_0$.** The closing
text has, at P 297-298: "If W0 is a set of H0 words of positive
T_e-cycles prime to e at (A0,K0), then with M_r = Delta_r/e:
c(M_r) >= H0", with no condition that $e$ divides $\Delta_0$. For a
set that is not empty the condition follows, by Lemma 1.3. For the
empty set it does not, and then $M_r$ need not be an integer, so
that $c(M_r)$ is not defined: at $(a,k)=(5,3)$, $e=7$, $r=1$ the
number $M_r$ is $5/7$. The first report adds the hypothesis at its
line 66, and the second report confirms it.

## 4. The cells (5r, 3r)

The base cell is $(5,3)$, with $\Delta_0=32-27=5$, and
$\Delta_r=32^r-27^r$.

**Lemma 4.1 (the least element of a cycle of $T_e$).** Let $e\ge1$
be odd and let a cycle of $T_e$ be traversed over $A$ steps with $K$
odd values. Its least element $m$ is odd and
$2^A\,m^K\le(3m+e)^K$.

*Proof.* The ratio of successive values is
$(3/2)\bigl(1+e/(3y)\bigr)$ at an odd $y$ and $1/2$ at an even one,
and the product of the $A$ ratios is 1. So the product of
$1+e/(3y)$ over the $K$ odd values is $2^A/3^K$, and each factor is
at most $1+e/(3m)$. The least element is odd by the odd-least-element
foundation in section 0. ∎

At a cell $(5r,3r)$ the inequality reads $32\,m^3\le(3m+e)^3$, by
taking $r$-th roots.

**Lemma 4.2 (the cycles of $T_5$ of ratio 3/5; first report, line
78, and second report, section 2).** The cycles of $T_5$ whose least
element $m$ satisfies $32m^3\le(3m+5)^3$ are four: through 1, of
period 3 with 1 odd element; through 5, of period 2 with 1 odd
element; and the two cycles

$$
19,\ 31,\ 49,\ 76,\ 38\qquad\text{and}\qquad 23,\ 37,\ 58,\ 29,\ 46,
$$

each of period 5 with 3 odd elements.

*Proof.* At $m=28$ the two sides are 702464 and $89^3=704969$; at
$m=29$ they are 780448 and $92^3=778688$. Since $(3+5/m)^3$
decreases in $m$, the inequality holds exactly for $m\le28$, so a
least element is one of the odd numbers $1,3,\dots,27$. For each of
these starts, in order, the next odd value at most 28 on its orbit,
and the number of steps of $T_5$ to it, are

$$
(1,3),(7,1),(5,2),(13,1),(1,5),(19,1),(11,2),
(25,1),(7,3),(19,5),(17,2),(23,5),(5,4),(13,14).
$$

A cycle whose least element is at most 28 returns to that element,
so its least element is a periodic point of this finite map. The
periodic points are 1, 5, 19 and 23, each mapped to itself: 3, 7, 13
and 11 lead to 19; 9 leads to 1; 15, 25 lead to 5; 17, 21 lead to 7;
and 27 leads to 13. The orbits of 1, 5, 19 and 23 are the four
cycles. ∎

**Lemma 4.3 (the ten words).** The cell $W(5,3)$ has ten words, and
they are the words of the parities from the ten points of the two
cycles of period 5:

$$
11100,\ 11001,\ 10011,\ 00111,\ 01110
\qquad\text{and}\qquad
11010,\ 10101,\ 01011,\ 10110,\ 01101,
$$

from 19, 31, 49, 76, 38 and from 23, 37, 58, 29, 46. The carry of
each word is its starting point, and the ten points are prime to 5.

*Proof.* By Lemma 1.4 with $M=1$ and $e=5$, the words of the cell
correspond to the points $y$ with $T_5^5(y)=y$ and 3 odd values in 5
steps, by $S(w)=y$. By Lemma 4.1 at $r=1$ such a point lies on one
of the four cycles of Lemma 4.2, and only the two of period 5 have 3
odd values in 5 steps. The words listed are read off the two
cycles. ∎

**Proposition 4.4 (the exact counts; first report, line 78).** For
every $r\ge1$, at the cell $(5r,3r)$:
$c(\Delta_r/5)=10$ and $c(\Delta_r)=0$.

*Proof.* By Lemma 1.4 with $M=\Delta_r/5$ and $e=5$, $c(\Delta_r/5)$
is the sum of the least periods of the cycles of $T_5$ whose least
period divides $5r$ and whose $5r$ steps have $3r$ odd values. By
Lemma 4.1 such a cycle is one of the four of Lemma 4.2, and the
ratio $3/5$ leaves the two of period 5, which divides $5r$. So the
count is $5+5$. For $c(\Delta_r)$ take $M=\Delta_r$ and $e=1$:
the least element satisfies $32m^3\le(3m+1)^3$, which holds at
$m=5$ (4000 and 4096) and fails at $m=6$ (6912 and 6859), so it is
1, 3 or 5. The orbit of 3 under $T$ is 3, 5, 8, 4, 2, 1, so neither
3 nor 5 is periodic, and the cycle through 1 has ratio $1/2$. So no
word closes. ∎

**Repair: the count for every $r$.** The closing text reports
$c(\Delta/5)=10$ and $H=0$ on the cells $(5r,3r)$ for
$r=1,\dots,10$, from a program (P 301-302), and uses the bound
$c(\Delta/5)\ge10$ of clause (b). The exact count for every $r$, by
the cap 28 and the list of cycles, is the first reader's; the table
of fourteen starts is the second reader's.

## 5. Clause (c)

The cell $(5r,3r)$ is a strip cell for every $r$: $4/7<3/5$, and
$3/5<\log_32$ because $3^3<2^5$. It is deep exactly for $r\ge5$:
$2\cdot27^4>32^4$ and $2\cdot27^5<32^5$, and $(32/27)^r$ increases.
Let $r\ge6$ be even. By Lemma 4.3 the ten words are words of cycles
of $T_5$ through points prime to 5, and $5$ divides $\Delta_0$, so
clause (b) with $e=5$ and $H_0=10$ gives, for
$M=\Delta_r/5=(32^r-27^r)/5$,

$$
\frac{M\,c(M)}N\ \ge\ 2^{(1-h(3/5))\,5r}.
$$

Let $C>0$, $d\ge0$, $\eta<1-h(3/5)$ and $A_s\ge1$. Here $A+K=8r$,
and $2^{(1-h(3/5)-\eta)\,5r}$ exceeds $C\,(8r)^d$ for every large
$r$, because the exponent is positive. So there is an $r_0$ with
$5r_0\ge A_s$ such that $M\,c(M)/N>C\,(8r)^d\,2^{5r\eta}$ for every
even $r\ge r_0$. The counts are Proposition 4.4.

For the last sentence: a bound
$M\,c(M)/N\le C\,(A+K)^d\,2^{\eta A}$ asked on every even deep strip
cell with $A\ge A_s$ and for every divisor $M\ge\Delta/5$ of
$\Delta$ would hold at the cells $(5r,3r)$ for $M=\Delta_r/5$, which
it does not. On these cells $\Delta_r$ is odd, prime to 3 and
divisible by 5, so its divisors $M\ge\Delta_r/5$ are $\Delta_r$ and
$\Delta_r/5$; at $M=\Delta_r$ the count is 0, and the bound fails at
the cofactor 5. ∎

The exponent: $2^{5(1-h(3/5))}=2^5\cdot3^3\cdot2^2/5^5=3456/3125$,
and $(3456/3125)^7>2$, so $1-h(3/5)>1/35$. The first reader's
enclosure is $1-h(3/5)=0.0290494055\ldots$.

**Repair: the fence as a theorem.** The closing text states the fence
as a "Reading" (P 308-310): "Any argument that would bound
M c(M)/N by C(A+K)^d 2^{eta A} with eta < 1/100 for every divisor
M >= Delta/5 of Delta (equivalently, for the sibling map 3x+5) is
false on even deep (5r,3r) cells". It names no cells beyond "even
deep", no quantifier on $C$ and $d$, and the exponent $1/100$. The
first reader states it as clause (c): for all $C$, $d$, $A_s$, all
large even $r$, and every $\eta<1-h(3/5)$, a range that contains
$\eta<1/100$. The second report confirms it, and notes that the
closing text's obstruction for the smaller range was valid.

## 6. Remarks of the readers, outside the statement

- **At the exponent $1-h(3/5)$ itself** the same cells give an upper
  bound with a polynomial factor: by the exact count and the lower
  bound of F7,
  $M\,c(M)/N=2\,\Delta_r/N\le2\,(5r+1)\,2^{(1-h(3/5))\,5r}$. The
  second report says that this may be filed for these cells, and
  that it gives no upper bound on the strip and no failure of every
  polynomial bound at that exponent.
- **Negative conductor.** For $\Delta_0<0$ the quotient $q_r$ is
  still positive, and clauses (a) and (b) hold with $|\Delta_0|$,
  $|\Delta_r|$, cycles of the map with $3y-e$ and
  $|\Delta_r|\ge2^{A-1}$. On the cells $(3r,2r)$ and $(11r,7r)$ the
  least elements of the cycles of the map with $3y-1$ are bounded by
  5 and 35, and the full counts are 3 and 11 for every $r$. This
  fences nothing: there the words close at the conductor itself.
- **Other cofactor counts** that both readers recomputed:
  $c(\Delta/5)=54$ at $(27,17)$, $c(\Delta/13)=80$ at $(24,15)$,
  $c(\Delta/17)=31$ at $(31,18)$, $c(\Delta/49)=38$ at $(38,22)$ and
  $c(\Delta/23)=43$ at $(43,26)$. The cap 28 belongs to the ratio
  $3/5$: at $(27,17)$ the map with $3y+5$ has cycles of period 27
  with least elements 187 and 347.

## 7. What the proof does not give

It gives no bound for $c(\Delta)$, the closing count, on any cell
other than $(5r,3r)$, and nothing about L526. It shows that one way
of arguing fails; it does not show that every argument for the
phase bound must be of a given kind.
