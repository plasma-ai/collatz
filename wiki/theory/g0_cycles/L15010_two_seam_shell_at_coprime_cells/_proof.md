---
name: theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_proof
desc: |
  A unit Y with Y^r = 1/2 and Y^A = 1/3 turns 2N into an integer
  polynomial with at most five terms. Lifting its phases to times
  past a largest gap gives an integer M, a unit times 2N modulo D,
  and L328 bounds |M| below |D| once 3^G > 1046 W r^(133/10). A
  census settles r <= 430, and rotation invariance gives L576's levels.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_proof

***

This is the proof of
[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_index|L15010]].
Clause (i) is an exact census. Clause (ii) uses the effective
irrationality measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].
Clause (iii) uses the census, an exact check that each standard
word $s_j$ with $j\le11$ is a rotation of the lower Christoffel word
of its level, and a short rotation lemma proved here.

Notation is that of the card. Throughout, $r<A<2r$,
$\gcd(r,A)=1$, $D=2^A-3^r$, $E_j=\lfloor jA/r\rfloor$ and
$T_j=3^{r-1-j}2^{E_j}$. $D$ is odd and prime to $3$, and
$D\ne0$ since $2^A\ne3^r$. For a word with seams $s_1\ne s_2$ and
signs $d_1,d_2$,

$$
2N=2\sum_{j<r}T_j+c_1T_{s_1}+c_2T_{s_2},\qquad
c_i=2(2^{d_i}-1)\in\{2,-1\}.
$$

$2N$ is an integer: $T_j$ is an integer, and $E_s\ge1$ for $s\ge1$.

## 1. The unit Y and the polynomial P

Choose integers $u,v$ with $ur+vA=1$ and put
$Y=2^{-u}3^{-v}\bmod|D|$. Since $2^A\equiv3^r\pmod D$,

$$
Y^r=2^{-ur}(3^r)^{-v}\equiv2^{-ur-vA}=2^{-1},\qquad
Y^A=(2^A)^{-u}3^{-vA}\equiv3^{-ur-vA}=3^{-1}.
$$

For every integer $t\ge0$ write $tA=r\lfloor tA/r\rfloor+(tA\bmod r)$.
Then

$$
Y^{tA\bmod r}=(Y^A)^t(Y^r)^{-\lfloor tA/r\rfloor}
\equiv3^{-t}2^{\lfloor tA/r\rfloor}\pmod{|D|}. \tag{1.1}
$$

At $0\le t=j<r$ this reads $T_j\equiv3^{r-1}Y^{q(j)}$ with
$q(j)=Aj\bmod r$. As $j\mapsto Aj\bmod r$ permutes
$\{0,\dots,r-1\}$,

$$
\sum_{j<r}T_j\equiv3^{r-1}\sum_{q<r}Y^q,\qquad
(1-Y)\sum_{q<r}Y^q=1-Y^r\equiv\tfrac12 .
$$

So, with $q_i=As_i\bmod r$,

$$
\frac{2(1-Y)\,2N}{3^{r-1}}\equiv2+\sum_{i=1}^2 2c_i\bigl(Y^{q_i}-Y^{q_i+1}\bigr)
\equiv P(Y)\pmod{|D|}, \tag{1.2}
$$

where the last step replaces $Y^r$ by $\tfrac12$, which is the
definition of $P$. The factor $1-Y$ is a unit modulo $|D|$: if a
prime $p\mid D$ had $Y\equiv1\pmod p$, then
$1\equiv Y^r\equiv\tfrac12\pmod p$, which is false. Since $2$ and
$3$ are units as well, (1.2) gives

$$
D\mid 2N\iff P(Y)\equiv0\pmod{|D|}. \tag{1.3}
$$

## 2. The coefficients of P

Seam $i$ adds $2c_i\in\{4,-2\}$ at phase $q_i$. It adds $-2c_i$ at
phase $q_i+1$ when $q_i\le r-2$, and $-c_i\in\{-2,1\}$ at phase $0$
when $q_i=r-1$. The phases $q_1,q_2$ are distinct because
$s\mapsto As\bmod r$ is a bijection.

- **Support and size.** The support of $P$ lies in
  $\{0,q_1,q_1+1,q_2,q_2+1\}$, so it has at most five phases. The
  coefficient sum is $W\le2+2(4+4)=18$.
- **P is not zero.** Evaluate at $Y=1$. Before the replacement the
  value is $2$. Replacing $-2c_iY^r$ by $-c_i$ adds $c_i$ at $Y=1$,
  and at most one seam has $q_i=r-1$. So
  $P(1)\in\{2,2+2,2-1\}=\{2,4,1\}$, and $P\ne0$.
- **Coefficients divisible by 3.** At a phase $p\ne0$ at most one
  seam has $q_i=p$ and at most one has $q_i=p-1$. The coefficient
  is $0$, one of $\pm4,\pm2$, or $2c_i-2c_k$ with $q_i=p$,
  $q_k=p-1$. The last is $0$ for equal signs and $\pm6$ for
  opposite signs. So a nonzero coefficient at $p\ne0$ is divisible
  by 3 exactly in class (a): $|q_1-q_2|=1$ and $d_1\ne d_2$. The
  constant is $2$, plus $2c_i$ if $q_i=0$, plus $-c_k$ if
  $q_k=r-1$. Its possible values are $2$; $6$ or $0$ (a seam at
  phase $0$ alone, $d=1$ or $d=-1$); $0$ or $3$ (a seam at phase
  $r-1$ alone, $d=1$ or $d=-1$); and $4,7,-2,1$ (both, for the
  sign pairs $(1,1),(1,-1),(-1,1),(-1,-1)$ of the seams at phases
  $0$ and $r-1$). The nonzero multiples of 3 are $6$, which is
  class (c), and $3$, which is class (b). Phase $0$ is seam $0$,
  since $As\equiv0$ forces $s=0$.
- **Count.** For $r\ge3$, class (a) has $2(r-1)$ words, and classes
  (b) and (c) have $2(r-2)$ each. The only common words are
  $\{(0,1),(1,-1)\}$ in phases, in (a) and (c), and
  $\{(r-2,1),(r-1,-1)\}$ in phases, in (a) and (b); (b) and (c)
  are disjoint by their conditions on the other seam. The union
  has $6r-12$ words.

## 3. The lifted integer M

Place each support phase $q$ at the time $t(q)=A^{-1}q\bmod r$.
Distinct phases give distinct times. Take a cyclic gap of length
$G\ge1$ from the support time $\tau$ to the next support time
$\tau+G$ (with $G=r$ when the support has one element). Put
$l=r-G$ and let $s\in[0,r)$ be the residue of $\tau+G$. Every
support time lies on the cyclic arc of length $l$ starting at $s$,
so it has exactly one lift $t'\in[s,s+l]$, and $\tau$ lifts to
$s+l$. Put $k=t'-s\in[0,l]$, $f(k)=\lfloor t'A/r\rfloor-\lfloor sA/r\rfloor$
and

$$
M=\sum_q b_q\,3^{\,l-k}\,2^{f(k)}.
$$

All exponents are nonnegative, so $M$ is an integer.

**Congruence.** By (1.1), with $t'A\bmod r=q$,

$$
M=3^{l+s}2^{-\lfloor sA/r\rfloor}\sum_q b_q3^{-t'}2^{\lfloor t'A/r\rfloor}
\equiv3^{l+s}2^{-\lfloor sA/r\rfloor}P(Y)\pmod{|D|}.
$$

With (1.3): $D\mid2N$ if and only if $D\mid M$. $\quad$(3.1)

**Residue modulo 3.** Every term with $k<l$ is divisible by 3. The
term with $k=l$ is $b_{A\tau\bmod r}2^{f(l)}$. So
$M\not\equiv0\pmod3$, and in particular $M\ne0$, when
$3\nmid b_{A\tau\bmod r}$. $\quad$(3.2)

**Size.** Put $\delta=A-r\log_2 3$, so $2^{A/r}/3=2^{\delta/r}$. As
$\lfloor x+y\rfloor-\lfloor x\rfloor<y+1$, $f(k)<kA/r+1$, and

$$
3^{l-k}2^{f(k)}<2\cdot3^l\,2^{\delta k/r}\le2\cdot3^l\max(1,2^\delta),
$$

since $0\le k<r$. Summing over the support,

$$
|M|<2W\,3^{\,r-G}\max(1,2^\delta)=2W\,3^{-G}\max(3^r,2^A). \tag{3.3}
$$

## 4. The lower bound for |D|

$|D|=3^r|2^\delta-1|$. For $\delta>0$ this is
$3^r2^\delta(1-2^{-\delta})$, and for $\delta<0$ it is
$3^r(1-2^{\delta})$. In both cases

$$
|D|=\max(3^r,2^A)\,\bigl(1-2^{-|\delta|}\bigr). \tag{4.1}
$$

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
states, for all integers $p$ and all integers $q\ge1$,
$|\log_2 3-p/q|>1/(360\,q^{143/10})$. Its hypotheses hold for
$p=A$ and $q=r\ge1$. Multiplying by $r$,

$$
|\delta|>\frac{1}{360\,r^{133/10}}.
$$

For $x\ge0$, $e^x\ge1+x$ gives $1-e^{-x}\ge x/(1+x)$, which
increases with $x$. With $x=|\delta|\ln2$ and
$x_0=\ln2/(360\,r^{133/10})$,

$$
1-2^{-|\delta|}>\frac{x_0}{1+x_0}=\frac{1}{1+360\,r^{133/10}/\ln2}.
$$

Since $\ln2=\sum_{n\ge1}1/(n2^n)>\sum_{n\le6}1/(n2^n)=1327/1920>69/100$,
$360/\ln2<36000/69$. And
$1+\tfrac{36000}{69}r^{133/10}\le523\,r^{133/10}$, because this is
$69\le87\,r^{133/10}$, as $523\cdot69-36000=87$. So

$$
|D|>\frac{\max(3^r,2^A)}{523\,r^{133/10}}. \tag{4.2}
$$

## 5. Proof of clause (ii)

Suppose $3^G>1046\,W\,r^{133/10}$. By (3.3) and (4.2),

$$
\frac{|M|}{|D|}<\frac{2W\cdot523\,r^{133/10}}{3^G}
=\frac{1046\,W\,r^{133/10}}{3^G}<1 .
$$

So $D\mid M$ if and only if $M=0$, and by (3.1) $D\mid2N$ if and
only if $M=0$. By (3.2), $M\ne0$ when $3\nmid b_{A\tau\bmod r}$.

**Every largest gap qualifies for r at least 406.** The support has
at most five times, and its cyclic gaps add up to $r$, so a largest
gap has $G\ge\lceil r/5\rceil$. With $W\le18$ it suffices that

$$
3^{10\lceil r/5\rceil}>18828^{10}\,r^{133}, \tag{5.1}
$$

since $1046\cdot18=18828$ and both sides of
$3^{\lceil r/5\rceil}>18828\,r^{133/10}$ are positive. Exact integer
arithmetic gives (5.1) at $r=406,407,408$ (and shows that it fails
at $r=405$). For $r\ge409$, $3^{10\lceil r/5\rceil}\ge3^{2r}$, and
$g(r)=3^{2r}/r^{133}$ satisfies $g(409)>18828^{10}$ by exact
arithmetic. Moreover $g(r+1)/g(r)=9\,(r/(r+1))^{133}$, and
$(1+1/r)^{133}\le(1+1/409)^{133}<9$ for $r\ge409$, the last by the
exact comparison $410^{133}<9\cdot409^{133}$. So $g$ increases on
$r\ge409$ and (5.1) holds for every $r\ge406$.

Hence for $r\ge406$ a word whose coefficient at the start of some
largest gap is prime to 3 does not close. A word outside classes
(a), (b), (c) has no nonzero coefficient divisible by 3 (Section
2), so it does not close. $\qquad\blacksquare$

## 6. Proof of clause (i)

For each coprime cell with $2\le r\le430$, the
[evidence](evidence/_index.md) computes $T_j\bmod|D|$ exactly and
tests all $2r(r-1)$ words of the cell. A word closes exactly when

$$
h(s_1,d_1)+h(s_2,d_2)\equiv-2\sum_jT_j\pmod{|D|},\qquad
h(s,1)=2T_s,\ h(s,-1)=-T_s ,
$$

which is the definition of $D\mid2N$; no identity of Sections 1 to
5 is used. The program joins the $2r$ values of $h$ by a hash on
their low bits and confirms each candidate exactly. The closing
words are four at $(2,3)$, where $|D|=1$, two at $(3,5)$ and the
four at $(5,8)$ listed in the statement. There are none at any
other cell with $r\le430$. For $4\le r\le430$ this is $56206$
cells and $10362289704$ words. A direct evaluation of $2N$ for
every word with $r\le30$ gives the same hits. $\qquad\blacksquare$

Clauses (i) and (ii) overlap on $406\le r\le430$. They leave no gap
in $r$; what is left is the residual classes at $r\ge431$, outside
the four cells censused in Section 7.

## 7. Proof of clause (iii)

**Rotation lemma.** Let $x=(x_0,\dots,x_{r-1})$ be integers with
sum $A$, prefix sums $X_0=0$, $X_m=x_0+\dots+x_{m-1}$, and
$\rho(x)=\sum_{m<r}3^{r-1-m}2^{X_m}\in\mathbb{Z}[1/2]$. The rotation
$x^\circ=(x_1,\dots,x_{r-1},x_0)$ has prefix sums $X_{m+1}-x_0$, so

$$
\rho(x^\circ)=2^{-x_0}\Bigl(3\sum_{m=1}^{r-1}3^{r-1-m}2^{X_m}+2^{A}\Bigr)
=2^{-x_0}\bigl(3\rho(x)+D\bigr).
$$

As $\gcd(D,6)=1$, $D\mid\rho(x^\circ)$ in $\mathbb{Z}[1/2]$ if and
only if $D\mid\rho(x)$. By induction this holds for every rotation.

**Levels.** In the notation of clause (iii), the partial quotients
$1,1,1,2,2,3,1,5,2,23,2,2$ give
$(q_j,p_j)=(12,19),(41,65),(53,84),(306,485)$ for $j=4,\dots,7$,
and $(665,1054),(15601,24727),(31867,50508),(79335,125743)$ for
$j=8,\dots,11$. The evidence certifies that the expansion of
$\log_23$ begins with these partial quotients: $\log_23$ lies
strictly between $p_{11}/q_{11}$ and
$(p_{11}+p_{10})/(q_{11}+q_{10})$, which it checks with exact
powers of 2 and 3, and which holds exactly when the expansion
begins with them.

**Reduction.** Fix a level $4\le j\le11$ and put
$(r,A)=(q_j,p_j)$, a coprime cell with $r<A<2r$. Let
$c=(e_0,\dots,e_{r-1})$ with
$e_i=\lfloor(i+1)A/r\rfloor-\lfloor iA/r\rfloor$, the lower
Christoffel word of the cell; its prefix sums are the $E_m$. The
evidence builds $s_j$ from its recursion and checks that it is a
factor of length $r$ of the doubled word $cc$, that is, a rotation
of $c$, for every $2\le j\le11$. (Clause (1) of
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576]]
proves this at every level $j\ge2$; the finite check is all that is
used here.) So every rotation $u$ of $s_j$ is a rotation of $c$. A
seam move commutes with rotation when seams are rotated with the
word, so a word $w'$ built on $u$ by moves at distinct seams is a
rotation of the word $c'$ built on $c$ by two moves at distinct
seams $\sigma_1,\sigma_2$. By the rotation lemma, $D\mid\rho(w')$ if
and only if $D\mid\rho(c')$.

A move $(\sigma,d)$ with $\sigma\ge1$ adds $d$ to the prefix sum
$E_\sigma$ and changes no other. A move at $\sigma=0$ changes
$(e_{r-1},e_0)$ to $(e_{r-1}+d,e_0-d)$ and so subtracts $d$ from
every $E_m$ with $m\ge1$. Hence, with $N$ the numerator of the
two-seam word $\{(\sigma_1,d_1),(\sigma_2,d_2)\}$ at $(r,A)$,
$\rho(c')=N$ when neither seam is $0$, and
$\rho(c')=2^{-d}N$ when $\sigma_i=0$ carries the sign $d$. In all
cases $D\mid\rho(w')$ in $\mathbb{Z}[1/2]$ if and only if $D\mid2N$.

**Conclusion.** For $j\le7$ clause (i) applies, since
$4\le q_j\le430$ and $(q_j,p_j)\ne(5,8)$. For $8\le j\le11$ the
evidence runs the census of Section 6 on the single cell
$(q_j,p_j)$ and finds no closing word. $\qquad\blacksquare$

The evidence also tests L576's definitions directly, rotation by
rotation, at $j=3,\dots,6$. At $j=3$, the cell $(5,8)$, it finds 20
closing (rotation, word) pairs, the four words of clause (i) in
each of the five rotations, all with a nonpositive letter, as L576
states. At $j=4,5,6$ it finds none.
