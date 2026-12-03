---
name: theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_proof
desc: |
  The argument that no digit reader with values in a discrete group is
  a rank for the even-step floor: the reader of n + 1 as a linear
  representation on all words; the passage from a representation with
  integer values and linear growth to a finite reader with one
  accepting run and nonnegative integer charges; a family of orbit
  segments with a bounded number of even steps; and the comparison of
  the values at the two ends by the two bounds of the proof of L1201.
  An author-recorded argument.
tags: []
sources: []
created: 2026-12-02T20:55:00Z
updated: 2026-12-03T09:44:51Z
---

# theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_proof

[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|..]]

This page holds the argument for
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|L13542]].
It is author-recorded. Sections 0 to 3 are complete on this page apart
from one printed theorem, used in section 2.4. Section 4 states what is
taken from
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|the proof of L1201]],
which is at tier 0, and section 5 supplies its hypotheses and
concludes. The [claim card](_index.md) says which parts were derived
again, which were read without being derived again, and which were
checked by program.

## 0. The setting

$T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. A digit
reader is $G(y)=r\,A_{b_1}\cdots A_{b_k}\,c$ on the binary digits
$b_1\cdots b_k$ of $y\ge2$, with real $D\times D$ matrices $A_0,A_1$,
a real row $r$ and a real column $c$, the digits being listed from the
highest to the lowest, or from the lowest to the highest, in one order
for all $y$. Suppose, for a contradiction, that a digit reader $G$ and
reals $\gamma>0$, $B\ge0$, $K\ge0$ satisfy

- **(i)** $G(y)\in\gamma\mathbb Z$ and $0\le G(y)\le B\log_2y$ for
  every integer $y\ge2$;
- **(ii)** $G(2u)\ge1+G(3u)$ for every integer $u\ge1$;
- **(iii)** $G(u)\le G(2u-1)+K$ for every integer $u\ge2$.

**The two steps in $y=n+1$.** If $n\ge1$ is odd, then $n+1=2u$ with
$u\ge1$ and $T(n)+1=3u$. If $n\ge2$ is even, then $n+1=2u-1$ with
$u=n/2+1\ge2$ and $T(n)+1=u$. Put

$$
H(n)=G(n+1)/\gamma\quad(n\ge1),\qquad\kappa=\lfloor K/\gamma\rfloor .
$$

Then $H$ takes integer values, $0\le H(n)\le(B/\gamma)\log_2(n+1)$,
and

$$
H(T(n))\le H(n)-1\ \ (n\text{ odd}),\qquad
H(T(n))\le H(n)+\kappa\ \ (n\text{ even}).
$$

The first holds because $H(n)-H(T(n))\ge1/\gamma>0$ is an integer, the
second because $H(T(n))-H(n)\le K/\gamma$ is an integer. So if the
first $N$ steps from $n$ have $q$ odd steps,

$$
H(T^N(n))-H(n)\le-q+\kappa(N-q).                           \tag{0.1}
$$

**Words.** For a binary word $w$, $[1w]_2$ is the positive integer
with the binary digits $1w$, and every positive integer is $[1w]_2$
for exactly one word. Put $f(w)=H([1w]_2)$. It is defined on every
word, takes integer values, and

$$
0\le f(w)\le C(1+|w|),\qquad C=2B/\gamma,
$$

since $[1w]_2+1\le2^{|w|+2}$. For a positive integer $n$, $\ell(n)$ is
the number of its digits below the leading one.

## 1. The reader of $n+1$ on the digits of $n$

**Proposition 1.** There are a real row $\lambda$, real matrices
$\mu(0),\mu(1)$ of size $2D$ and a real column $\nu$ with
$f(w)=\lambda\,\mu(w_1)\cdots\mu(w_m)\,\nu$ for every word
$w=w_1\cdots w_m$.

*Proof.* It is enough to treat $\gamma=1$. First let $G$ read from the
lowest digit: $G(y)=r\,A_{y_0}A_{y_1}\cdots c$ on the digits
$y_0,y_1,\dots$ of $y$ from the lowest. If $G$ reads from the highest
digit, $G(y)=c^{\mathsf T}A^{\mathsf T}_{y_0}A^{\mathsf T}_{y_1}\cdots
r^{\mathsf T}$, which is of the first form.

Adding one to $n$ is done from the lowest digit with a carry that is
pending at the start. While the carry is pending, a digit 1 of $n$
becomes 0 and the carry stays, and a digit 0 becomes 1 and the carry
ends. After that the digits are copied. A carry still pending at the
end gives one more digit 1. In blocks, with the pending part first,

$$
\mathsf B_1=\begin{pmatrix}A_0&0\\0&A_1\end{pmatrix},\qquad
\mathsf B_0=\begin{pmatrix}0&A_1\\0&A_0\end{pmatrix},\qquad
G(n+1)=(r\ \ 0)\,\mathsf B_{n_0}\mathsf B_{n_1}\cdots
\begin{pmatrix}A_1c\\c\end{pmatrix}
$$

on the digits $n_0,n_1,\dots$ of $n$ from the lowest. For
$n=[1w]_2$ these digits are $w_m,\dots,w_1,1$. Transposing,

$$
f(w)=\lambda\,\mu(w_1)\cdots\mu(w_m)\,\nu,\qquad
\lambda=\Bigl(\mathsf B_1\begin{pmatrix}A_1c\\c\end{pmatrix}\Bigr)^{\mathsf T},\quad
\mu(b)=\mathsf B_b^{\mathsf T},\quad
\nu=(r\ \ 0)^{\mathsf T}.\qquad\square
$$

## 2. A representation with integer values and linear growth

**Proposition 2.** Let $f$ be an integer-valued function on all words
of a finite alphabet $\Sigma$. Suppose $f$ has a real linear
representation and $0\le f(w)\le C(1+|w|)$ for every word. Then there
are a finite set $X$ of states, for each letter $a$ a matrix
$\mathsf N_a$ indexed by $X$, a row $\iota$ and a column $o$, all with
entries in $\mathbb N\cup\{-\infty\}$, such that in the arithmetic of
maximum and sum

$$
f(w)=\iota\otimes\mathsf N_{w_1}\otimes\cdots\otimes\mathsf N_{w_m}\otimes o
$$

for every word, and every word has exactly one path of finite weight.

### 2.1 Integer matrices

For a word $x$ let $f_x$ be the function $w\mapsto f(xw)$, and let
$\mathcal V$ be the real span of all the $f_x$. The given
representation writes $f_x(w)$ as a row depending on $x$ times a
column depending on $w$, so $n_0=\dim\mathcal V$ is at most its size.
If $n_0=0$ then $f=0$ and there is nothing to prove. Otherwise choose
words $z_1,\dots,z_{n_0}$ such that
$g\mapsto(g(z_1),\dots,g(z_{n_0}))$ is injective on $\mathcal V$; they
exist because the evaluations at words separate the functions of
$\mathcal V$. The images of the $f_x$ lie in $\mathbb Z^{n_0}$ and
span $\mathbb R^{n_0}$, so the group they generate is free of rank
$n_0$. Fix a basis $g_1,\dots,g_{n_0}$ of this group of functions;
each $g_i$ is a fixed integer combination of functions $f_x$.

For a letter $a$ the map $g\mapsto(w\mapsto g(aw))$ sends $f_x$ to
$f_{xa}$, so it maps the group into itself: in the basis it has an
integer matrix $M_a$, acting on rows from the right. Let $l$ be the
integer row of $f=f_\varnothing$ in the basis, and $v$ the integer
column of the values $g_i(\varnothing)$. Then, with
$M(w)=M_{w_1}\cdots M_{w_m}$,

$$
f(w)=l\,M(w)\,v .
$$

### 2.2 Linear growth

Row $i$ of $M(w)$ holds the coordinates of the function
$u\mapsto g_i(wu)$. Its values at $z_1,\dots,z_{n_0}$ are fixed integer
combinations of numbers $f(xwz_j)$ with $x$ in a fixed finite list,
and the coordinates are obtained from these values by a fixed matrix.
So there is $C_1$ with

$$
\|M(w)\|\le C_1(1+|w|)\qquad\text{for every word }w.         \tag{1}
$$

### 2.3 Powers

Let $S=\{M(w)\}$, a monoid of integer matrices, and $P=M(w)\in S$. By
(1) on the words $w^k$, $\|P^k\|=O(k)$. So every eigenvalue of $P$ has
absolute value at most 1, and the characteristic polynomial of $P^k$
is a monic integer polynomial of degree $n_0$ whose coefficient of
index $j$ is at most $\binom{n_0}{j}$ in absolute value. There are
finitely many such polynomials; let $\Xi$ be the finite set of their
roots. If $\zeta\ne0$ is an eigenvalue of $P$, then all its powers lie
in $\Xi$, so two of the first $|\Xi|+1$ powers agree and $\zeta$ is a
root of unity of order at most $|\Xi|$. A Jordan block of $P$ at such
$\zeta$ has size at most 2, since a block of size 3 makes $\|P^k\|$
grow like $k^2$. Fix

$$
p=n_0\cdot|\Xi|!\,,\qquad D_P=P^{2p}-P^p .
$$

On the generalized eigenspace of a nonzero eigenvalue, $P^p$ is the
identity plus a matrix of square zero, and on that of the eigenvalue
0, $P^p=0$ because $p\ge n_0$. So $P^p=\Pi+D$ with $\Pi$ a projection,
$D^2=0$ and $\Pi D=D\Pi=D$; then $P^{kp}=\Pi+kD$, $D=D_P$, and

$$
P^{kp}=P^p+(k-1)D_P\qquad(k\ge1).                          \tag{2}
$$

### 2.4 An ideal of square zero and a finite quotient

Let $P,Y,Q\in S$. By (2),

$$
P^{kp}\,Y\,Q^{kp}=P^pYQ^p+(k-1)\bigl(D_PYQ^p+P^pYD_Q\bigr)+(k-1)^2D_PYD_Q .
$$

The left side is the matrix of a word of length $O(k)$, so by (1) it
is $O(k)$, and

$$
D_P\,Y\,D_Q=0\qquad\text{for all }P,Y,Q\in S .
$$

Let $\mathcal A$ be the rational span of $S$, a finite-dimensional
algebra with unit, and $\mathcal I$ the rational span of the matrices
$UD_PU'$ with $U,P,U'\in S$. Then $\mathcal I$ is a two-sided ideal of
$\mathcal A$ and $\mathcal I^2=0$, because
$(UD_PU')(U''D_QU''')=U\,(D_P\,U'U''\,D_Q)\,U'''=0$. Let
$\pi:\mathcal A\to\mathcal A/\mathcal I$ be the projection and
$\Phi=\pi(S)$. For $\sigma=\pi(P)$, $\sigma^{2p}-\sigma^p=\pi(D_P)=0$.
So every element of $\Phi$ is torsion. $\Phi$ is generated by the unit
and the $\pi(M_a)$, and left multiplication embeds
$\mathcal A/\mathcal I$, and so $\Phi$, in the square rational matrices
of size $\dim\mathcal A/\mathcal I$.

*The printed theorem.* Every finitely generated torsion semigroup of
square matrices over $\mathbb Q$ is finite: McNaughton and Zalcstein
(1975), as
[[../library/berstel_reutenauer_2010_noncommutative_rational_series/_index|Corollary 1.5 of chapter 9 of the monograph of Berstel and Reutenauer]].
Hence **$\Phi$ is finite**.

### 2.5 The telescoped identity

For each $\sigma\in\Phi$ choose $\widehat\sigma\in S$ with
$\pi(\widehat\sigma)=\sigma$, the identity matrix for $\sigma=1$. For a
word $w=a_1\cdots a_m$ put

$$
\sigma_i=\pi M(a_1\cdots a_i),\qquad\tau_i=\pi M(a_{i+1}\cdots a_m),
\qquad0\le i\le m .
$$

Then

$$
M(w)=\widehat{\sigma_m}+\sum_{i=1}^m
\bigl(\widehat{\sigma_{i-1}}\,M_{a_i}-\widehat{\sigma_i}\bigr)\,\widehat{\tau_i}.   \tag{3}
$$

Indeed, with $M_{>i}=M(a_{i+1}\cdots a_m)$, the sum of
$\widehat{\sigma_{i-1}}M_{>i-1}-\widehat{\sigma_i}M_{>i}$ over $i$
telescopes to $M(w)-\widehat{\sigma_m}$, and each term is
$(\widehat{\sigma_{i-1}}M_{a_i}-\widehat{\sigma_i})M_{>i}$. The first
factor lies in $\mathcal I$, because its image under $\pi$ is
$\sigma_{i-1}\pi(M_{a_i})-\sigma_i=0$. So does
$M_{>i}-\widehat{\tau_i}$. Since $\mathcal I^2=0$, the factor $M_{>i}$
may be replaced by $\widehat{\tau_i}$.

### 2.6 The reader

By (3),

$$
f(w)=l\,\widehat{\sigma_m}\,v+\sum_{i=1}^m
l\,\bigl(\widehat{\sigma_{i-1}}M_{a_i}-\widehat{\sigma_i}\bigr)\widehat{\tau_i}\,v ,
$$

and summand $i$ depends only on $\sigma_{i-1}$, $a_i$ and $\tau_i$.
Take the automaton with states $\Phi\times\Phi$; an edge with the
letter $a$ from $(\sigma,\tau)$ to $(\sigma',\tau')$ when
$\sigma'=\sigma\,\pi(M_a)$ and $\tau=\pi(M_a)\,\tau'$, with the charge
$l(\widehat\sigma M_a-\widehat{\sigma'})\widehat{\tau'}v$; the initial
states $(1,\tau)$; the final states $(\sigma,1)$, with the final
charge $l\widehat\sigma v$. All charges are integers. On a word $w$
the accepting runs are the sequences $(\sigma_i,\tau_i)$ with
$\sigma_0=1$, $\tau_m=1$ and the two rules; the first rule fixes the
$\sigma_i$ from the left and the second fixes the $\tau_i$ from the
right. So there is **exactly one accepting run**, and its charges sum
to $f(w)$.

Keep the states that lie on an accepting run, and add an entrance,
joined to the initial states at charge 0, and an exit, joined from the
final states at the final charges. No cycle has negative total charge:
a walk from the entrance to the exit through such a cycle, with the
cycle repeated, is the one accepting run of its word, and the values
of $f$ would be unbounded below. So the least charge $\delta(x)$ of a
walk from the entrance to $x$ exists for every state and for the exit.
Replacing the charge $\omega$ of each edge from $x$ to $x'$ by
$\omega+\delta(x)-\delta(x')\ge0$ lowers the total of every walk from
the entrance to the exit by $\delta(\text{exit})=\min f\ge0$; add this
integer to the charges of the edges into the exit. All charges are now
nonnegative integers and every word keeps its value. With $\iota$ the
charges from the entrance, $\mathsf N_a$ the charges of the edges with
the letter $a$, $o$ the charges into the exit, and $-\infty$ where
there is no edge, this is Proposition 2. $\square$

## 3. A family of orbit segments

Parity words are written with 1 for an odd step and 0 for an even
step. In the coordinate $Y=x+1$ an odd step is $Y\mapsto3Y/2$ and an
even step is $Y\mapsto(Y+1)/2$.

### 3.1 The residue

Fix $s\ge1$ and a **marker** $0\le r_0<2^s$. Let $a$ be the number of
odd terms among $r_0,T(r_0),\dots,T^{s-1}(r_0)$ and $c_0=T^s(r_0)$.
For every integer $z'\ge0$ the first $s$ parities of $2^sz'+r_0$ are
those of $r_0$, and $T^s(2^sz'+r_0)=3^az'+c_0$: after $i<s$ steps, of
which $a_i$ are odd, the term is $3^{a_i}2^{s-i}z'+T^i(r_0)$, with the
parity of $T^i(r_0)$.

For integers $d\ge1$ and $m\ge1$ put

$$
L=d+m+1,\qquad Q_1=3^{a+d},\qquad \eta=3^d(c_0+1)+2^d,
$$

let $z$ be the integer of $[0,2^L)$ with

$$
Q_1z+\eta\equiv0\pmod{2^L},                                 \tag{3.1}
$$

and put

$$
R=2^sz+r_0,\qquad N=s+L,\qquad q=a+d+m,\qquad Q=3^q .
$$

**Lemma 3.1.** Every integer $x\ge0$ with $x\equiv R\pmod{2^N}$ has
the first $N$ parities: those of the marker, then $1^d\,0\,1^m$.

*Proof.* $x=2^sz'+r_0$ with $z'\equiv z\pmod{2^L}$, so after the
marker's $s$ steps the term is $3^az'+c_0$. Put $Y=3^az'+c_0+1$. By
(3.1), $3^dY+2^d\equiv0\pmod{2^{d+m+1}}$. So $2^d$ divides $Y$, the
numbers $(3/2)^iY$ are even for $i<d$, and the next $d$ steps are odd.
Then $Y_d=3^dY/2^d\equiv-1\pmod{2^{m+1}}$ is odd, so the next step is
even and leads to $Y_{d+1}=(Y_d+1)/2\equiv0\pmod{2^m}$; the numbers
$(3/2)^iY_{d+1}$ are even for $i<m$, and the last $m$ steps are odd.
$\square$

**Lemma 3.2.** For every integer $t\ge0$,

$$
T^N(2^Nt+R)=Qt+C,\qquad C=T^N(R),\qquad0\le C<Q .
$$

The segment has $q$ odd steps and $e_0=s-a+1$ even steps. Also
$c_0+1\le3^a$.

*Proof.* The first statement is the remark at the start of this
section with $N$ and $R$ in place of $s$ and $r_0$; the number of odd
steps is $q$ by Lemma 3.1. For the bound, let $Y_i=T^i(R)+1$ and let $o_i$
be the number of odd steps among the first $i$. Then
$Y_i\le3^{o_i}2^{N-i}$: this holds at $i=0$; an odd step multiplies
both sides by $3/2$; and at an even step $Y_i$ is odd while the bound
$3^{o_i}2^{N-i}$ is even, so $Y_i+1\le3^{o_i}2^{N-i}$ and
$Y_{i+1}\le3^{o_i}2^{N-i-1}$. At $i=N$, $C+1\le Q$. The same for the
$s$ steps from $r_0$ gives $c_0+1\le3^a$. $\square$

### 3.2 The digits of $z$

Let $b_j$ be the digit of $z$ at the position $j$, for $0\le j<L$, and
let $P=2\cdot3^{a+d-1}$.

**Lemma 3.3.** (a) For $0\le j\le L$ the number
$h_j=(Q_1(z\bmod2^j)+\eta)/2^j$ is a positive integer, $h_0=\eta$,
and

$$
h_j+b_jQ_1=2h_{j+1},\qquad b_j\equiv h_j\pmod2\qquad(j<L).
$$

(b) For $d+1\le j\le L$: $1\le h_j<Q_1$ and 3 does not divide $h_j$.

(c) For $J\ge1$ and $d+1\le j\le L-J$ the window
$b_j+2b_{j+1}+\cdots+2^{J-1}b_{j+J-1}$ equals
$\lfloor2^Jh_{j+J}/Q_1\rfloor$.

(d) The order of 2 modulo $3^k$ is $2\cdot3^{k-1}$. So on $P$
consecutive positions $j\ge d+1$ the residues of $h_j$ modulo $Q_1$
are all the units, each once, and each of the $2^J$ windows of length
$J$ occurs at a number of these positions within 2 of $P/2^J$.

(e) On $\Lambda$ consecutive positions in $[d+1,L-J]$ the frequency of
each window of length $J$ differs from $2^{-J}$ by at most
$2/P+P/\Lambda$.

*Proof.* (a) By (3.1), $Q_1(z\bmod2^j)+\eta\equiv0\pmod{2^j}$; the
relation follows from $z\bmod2^{j+1}=(z\bmod2^j)+2^jb_j$, and $Q_1$ is
odd.

(b) By (a), $h_{j+1}-Q_1\le(h_j-Q_1)/2$, and
$h_0-Q_1=3^d(c_0+1)+2^d-3^{a+d}\le2^d$ by Lemma 3.2. So
$h_j-Q_1\le2^{d-j}<1$ for $j\ge d+1$, that is $h_j\le Q_1$. Modulo 3,
$h_0\equiv2^d$ and $h_j\equiv2h_{j+1}$, so 3 divides no $h_j$, and
$h_j\ne Q_1$.

(c) Adding the relations of (a) with the weights $2^i$ gives
$h_j+Q_1(b_j+\cdots+2^{J-1}b_{j+J-1})=2^Jh_{j+J}$. Since
$0<h_j<Q_1$, the window is $\lfloor2^Jh_{j+J}/Q_1\rfloor$.

(d) 2 has order 2 modulo 3. If $3\nmid x$ and $k\ge1$, then
$(1+3^kx)^3=1+3^{k+1}x'$ with $3\nmid x'$; so 4 has order $3^{k-1}$
modulo $3^k$, and 2 has order $2\cdot3^{k-1}$, since an odd power of 2
is $-1$ modulo 3. By (a), $h_{j+1}\equiv h_j/2\pmod{Q_1}$, and $P$ is
the order of 2 modulo $Q_1$ and the number of units. By (c) a window
has the value $\omega$ exactly when $h_{j+J}$ lies in
$[\omega Q_1/2^J,(\omega+1)Q_1/2^J)$. An interval of length $x$ holds
between $x-1$ and $x+1$ integers and between $x/3-1$ and $x/3+1$
multiples of 3, so this one holds $P/2^J$ units up to an error of 2.

(e) The $\Lambda$ positions are $\lfloor\Lambda/P\rfloor$ full periods
and fewer than $P$ further positions. $\square$

In the word read from the highest digit the digits of $z$ appear in
the opposite order. The windows are then reversed, and all windows of
one length have frequencies within a tolerance of uniform in one order
exactly when they do in the other.

## 4. What is taken from the proof of L1201

Sections C and E of
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|the proof of L1201]]
are stated there for "any finite nonnegative max-plus value": a row,
two digit matrices and a column with entries in
$\mathbb N\cup\{-\infty\}$, read on the digits of a positive integer
below its leading one, from the highest, with a finite value $V(n)$ on
every positive integer. The reader of Proposition 2 for the function
$f$ of section 0 is one, with $V([1w]_2)=f(w)$. The claim of L1201 is
about guarded steps of a rewriting system. Those enter sections A, B,
D and G of its proof and the family of blocks of its section F, none
of which is used here.

**The support structure (its section C).** The support of a matrix is
the relation of its finite entries. The supports of the products of
digit matrices form a finite monoid. Section C fixes an idempotent $E$
of its minimal ideal and a nonempty word $e$ with support $E$. On the
states $x$ with $x\,E\,x$ the relation $E$ is a preorder; its classes
have rows $\beta_i$, and after any word followed by $e$ the set of
reached states is a union of rows $\beta_i$. The classes with
$\beta_i$ in that union are the classes **occupied** at this
occurrence of $e$. Between two occurrences of $e$ the occupied classes
are carried by a permutation that keeps each class in its strongly
connected component of the graph of the two digit matrices; they
neither merge nor disappear. For a component $\mathcal C$, the rate
$\Lambda_{\mathcal C}$ is the infimum over $t\ge1$ of the mean, over
the words of length $t$, of the largest finite entry of the product
restricted to $\mathcal C$, divided by $t$.

**Lemma C1 of that proof (minimum rate).** If no word kills
$\mathcal C$, then for every $\varepsilon>0$ all but a proportion
$\varepsilon$ of the words of each sufficiently large length $t$ make
every finite entry of the product restricted to $\mathcal C$ at least
$(\Lambda_{\mathcal C}-\varepsilon)t$.

**The rate of a set of states.** For a set $Y$ of states let
$\alpha(Y)$ be the largest $\Lambda_{\mathcal C(i)}$ over the classes
$i$ that are occupied when $e$ is read from $Y$ and whose row
$\beta_i$ meets the support of the column; it is 0 if there is none.
This is the number $\alpha_z(I)$ of section E of that proof for the
empty word $z$.

**The two bounds (its section E).** Let a word end with $e$, let $Y$
be the set of states reached before this last $e$, and let $n$ be the
integer of the word.

- **(U)** There is a constant $C_V$ of the reader, and for every
  $\varepsilon>0$ a window length $J$, a tolerance and a constant
  $C_\varepsilon$, with the following property. Suppose the digits
  before the last $e$ are cut into boundedly many intervals, each of
  length at most $\varepsilon\ell(n)$, apart from exceptional intervals
  of total length at most $\varepsilon\ell(n)$, and in each ordinary
  interval every window of length $J$ has its frequency within the
  tolerance of $2^{-J}$. Then

  $$
  V(n)\le(\alpha(Y)+C_V\varepsilon)\,\ell(n)+C_\varepsilon .
  $$

- **(L)** Suppose the word has two long pieces, separated by words of
  bounded length and with words of bounded length before the first and
  after the second, the last of these ending with $e$. If each piece,
  as a random word, is within a small total variation distance of
  uniform, then outside an event of small probability

  $$
  V(n)\ge(\alpha(Y)-\varepsilon)\,\ell(n)-C_0 .
  $$

  The probability of the event is at most the two total variation
  distances plus a quantity that tends to 0 as the pieces grow, for
  each $\varepsilon$. No independence of the two pieces is needed.

Both are statements about the two digit matrices and one word. (U)
rests on the subadditivity of the largest entry and the transport of
occupied classes; (L) on Lemma C1 on each piece and the same
transport.

## 5. The comparison

### 5.1 The fixed data

Let $V$ be the reader of Proposition 2 for $f$, with the idempotent
word $e$ of section 4. The **support automaton** has the sets of
states as its states, starts at the support of the row $\iota$, and
moves from $Y$ to the set $Y\cdot b$ reached from $Y$ by the digit
$b$. A state of it is *recurrent* if it lies in a strongly connected
component that no word leaves; such a component is the union of its
cyclic classes $\mathcal K_0,\dots,\mathcal K_{p_0-1}$, with
$\mathcal K_i\cdot b\subseteq\mathcal K_{i+1}$, indices modulo the
period $p_0$. Three finite facts, each proved in section F of the proof
of L1201 and derived again here:

- **(F1) An absorbing word.** Some word takes every state into a
  recurrent state: lead one state there, append a word that does the
  same for the image of the next, and continue; recurrent states stay
  recurrent.
- **(F2) An aligning word.** Some word $g$ has
  $\mathcal K_i\cdot(xg)=\mathcal K_{i+|x|}\cdot g$ for every cyclic
  class of every such component and every word $x$. Take $g$ with the
  least sum of the sizes of the sets $\mathcal K_i\cdot g$ over all
  cyclic classes. Since
  $\mathcal K_i\cdot(xg)\subseteq\mathcal K_{i+|x|}\cdot g$, the word
  $xg$ has a sum that is no larger, so it is equal, and every inclusion
  is an equality.
- **(F3) A count of words.** There is $\theta_0>0$ such that for every
  recurrent $Y$, every $Y'$ in the cyclic class $F$ steps after that of
  $Y$, and every large $F$, at least $\theta_0\,2^F$ words of length
  $F$ lead from $Y$ to $Y'$. On each cyclic class the transition
  matrix of $p_0$ uniform digits has a positive power, and its least
  entry is a lower bound for all later powers.

Fix an aligning word $g$. **The marker** is the word $ge$: $s=|ge|$
and $r_0$ is its value. With $a$ and $c_0$ as in section 3.1, the
marker has $s-a$ even steps. Let

$$
\alpha=\min\{\alpha(Y\cdot g):Y\text{ recurrent and reachable from the start}\}\ \ge0 ,
$$

attained at $Y_0$, in the class $\mathcal K_0$ of its component, of
period $p_0$. Fix a word $\theta$ that leads the start to $Y_0$, and
let $k_0=|\theta|+1$ and $t_\theta=[1\theta]_2$.

### 5.2 The sizes and the two ends

Fix $\varepsilon=1/(16(1+C_V))$, with $J$, the tolerance and
$C_\varepsilon$ of (U). Fix $\Delta$ with $3\cdot2^{-\Delta}<\theta_0/8$.
Fix $d\ge1$ so large that $2/P$ is less than half the tolerance, where
$P=2\cdot3^{a+d-1}$. Now let $m\to\infty$, with $L$, $z$, $R$, $N$,
$q$, $Q$, $C$ as in section 3. Put

$$
n_t=2N+s+\Delta+j,\qquad F=n_t-k_0-s,
$$

with $0\le j<p_0$ such that $F+N\equiv0\pmod{p_0}$. Let

$$
\rho=(r_0-C)\,Q^{-1}\bmod2^s,\qquad
t=t_\theta\,2^{F+s}+2^s\xi+\rho,\qquad0\le\xi<2^F ,
$$

and

$$
x_0=2^Nt+R,\qquad x_1=T^N(x_0)=Qt+C .
$$

By Lemmas 3.1 and 3.2 these are the two ends of a segment of $N$ steps
of a positive orbit, with $q$ odd steps and $e_0=s-a+1$ even steps.
Both ends are $r_0$ modulo $2^s$, by the choice of $\rho$: both words
end with the marker $ge$. The integer $t$ has $n_t$ digits, and $\xi$
is taken uniformly in $[0,2^F)$.

### 5.3 The start

Below its leading one, $x_0$ has the digits: $\theta$; the $F$ digits
of $\xi$; the $s$ digits of $\rho$; the $L$ digits of $z$; the marker.
Let $\psi$ be the word of the $s$ digits of $\rho$ followed by the
$L$ digits of $z$; its length is $N$.

*The rate.* After $\theta$ the support automaton is at $Y_0$. By (F2)
and $F+N\equiv0\pmod{p_0}$,
$\mathcal K_F\cdot(\psi g)=\mathcal K_0\cdot g\ni Y_0\cdot g$, so some
$Y'\in\mathcal K_F$ has $Y'\cdot(\psi g)=Y_0\cdot g$. By (F3) at least
$\theta_0\,2^F$ values of $\xi$ lead from $Y_0$ to $Y'$. For these the
set reached before the last $e$ is $Y_0\cdot g$, of rate $\alpha$.

*The windows.* Cut the digits of $\xi$ and the digits of $z$ above its
lowest $d+1+J$ into intervals of length between
$\varepsilon\ell(x_0)/2$ and $\varepsilon\ell(x_0)$; the exceptional
intervals are $\theta$, the digits of $\rho$, the lowest $d+1+J$
digits of $z$ and $g$, of bounded total length. On an interval of
$\Lambda$ digits of $z$ every window of length $J$ has frequency
within $2/P+P/\Lambda$ of $2^{-J}$ by Lemma 3.3 (e), which is within
the tolerance once $m$ is large. On an interval of $\Lambda$ digits of
$\xi$ the number of occurrences of a word of length $J$ has mean
$(\Lambda-J+1)2^{-J}$ and variance $O(J\Lambda)$, since occurrences at
distance at least $J$ are independent; so all the intervals of $\xi$
are within the tolerance outside a proportion of $\xi$ that tends to
0. By (U), for $m$ large,

$$
V(x_0)\le(\alpha+C_V\varepsilon)\,\ell(x_0)+C_\varepsilon     \tag{5.1}
$$

for at least $\tfrac78\theta_0\,2^F$ values of $\xi$.

### 5.4 The end

Write $x_1=\chi\,2^{n_t}+\varpi$ with $0\le\varpi<2^{n_t}$.

*The low part.* Modulo $2^{s+F}$,
$x_1\equiv2^sQ\xi+(Q\rho+C)$ and $Q\rho+C\equiv r_0\pmod{2^s}$. Since
$Q$ is odd, the digits of $x_1$ at the positions $[s,s+F)$ are a
bijective affine image of $\xi$ modulo $2^F$: they are exactly
uniform. The digits at $[0,s)$ are the marker, and $k_0$ digits remain
at $[s+F,n_t)$.

*The high part.* $\chi=\lfloor A_0+\vartheta\xi\rfloor$ with
$\vartheta=Q/2^{F+k_0}$ and a number $A_0$ that does not depend on
$\xi$. Since $Q<4^N$ and $F+k_0\ge2N+\Delta$, $\vartheta<2^{-\Delta}$.
Let $U$ be uniform in $[0,1)$ and $\xi=\lfloor2^FU\rfloor$, and put
$\chi'=\lfloor A_0+(Q/2^{k_0})U\rfloor$. Then $\chi\ne\chi'$ only if
the fractional part of $A_0+(Q/2^{k_0})U$ is less than $\vartheta$,
which has probability at most $2\vartheta$. Let

$$
j_1=\lfloor\log_2Q\rfloor-k_0-\Delta .
$$

The reals whose integer part is in a given class modulo $2^{j_1}$ meet
an interval of length $Q/2^{k_0}$ in a set of measure within 1 of
$Q/2^{k_0+j_1}$. So the class of $\chi'$ modulo $2^{j_1}$ is within
total variation $2^{j_1-1}2^{k_0}/Q\le2^{-\Delta-1}$ of uniform, and
the low $j_1$ digits of $\chi$ are within

$$
2\vartheta+2^{-\Delta-1}<3\cdot2^{-\Delta}<\theta_0/8
$$

of uniform. Since $Q/2-1\le\chi<Q+1$, at most $k_0+\Delta+2$ digits of
$\chi$ lie above these.

*The bound.* So the word of $x_1$ has two long pieces, the low $j_1$
digits of $\chi$ and the $F$ digits at $[s,s+F)$, with at most
$k_0+\Delta+2$ digits before the first, $k_0$ digits between them, and
the marker $ge$ after the second. With probability tending to 1 the
absorbing word of (F1) occurs in the second piece; then the set $Y$
reached before the marker is recurrent and reachable, so the set
$Y\cdot g$ reached before the last $e$ has rate at least $\alpha$. By
(L), for $m$ large,

$$
V(x_1)\ge(\alpha-\varepsilon)\,\ell(x_1)-C_0                 \tag{5.2}
$$

outside a proportion of $\xi$ less than $\tfrac34\theta_0$.

### 5.5 The contradiction

For $m$ large some $\xi$ has (5.1) and (5.2). For the lengths,
$\ell(x_0)=N+n_t-1$, and $Qt\le x_1<Q(t+1)$ gives
$q\log_23+n_t-2\le\ell(x_1)\le q\log_23+n_t$. With $q=N-e_0$,

$$
\ell(x_1)-\ell(x_0)\ge(\log_23-1)N-e_0\log_23-1>0,\qquad
\ell(x_0),\ \ell(x_1)\le4N
$$

for $N$ large. Since $\alpha\ge0$,

$$
V(x_1)-V(x_0)\ge\alpha(\ell(x_1)-\ell(x_0))
-\varepsilon(\ell(x_1)+C_V\ell(x_0))-C_0-C_\varepsilon
\ge-\frac N4-C_0-C_\varepsilon .
$$

But $V=H$ on the positive integers, and by (0.1)

$$
H(x_1)-H(x_0)\le-q+\kappa e_0=-N+(\kappa+1)e_0 .
$$

The constants $e_0$, $\kappa$, $C_0$ and $C_\varepsilon$ do not depend
on $m$, and $N\to\infty$ with $m$. The two displays contradict each
other for $m$ large. This proves the claim. $\blacksquare$

## 6. Where the hypotheses enter

- **Values in $\gamma\mathbb Z$** give the lattice of section 2.1 and
  the unit drop of section 0. A reader whose values have unbounded
  denominators has neither.
- **The ceiling $G(y)\le B\log_2y$** gives the linear growth (1), and
  with it the powers (2) and the ideal of square zero.
- **The lower bound $G\ge0$** gives the nonnegative charges of section
  2.6; the two bounds of section 4 are for nonnegative weights.
- **The drop (ii) and the rise (iii)** give (0.1). The segment has $q$
  odd steps and a bounded number $e_0$ of even steps.
- **The growth of the segment.** $\ell(x_1)>\ell(x_0)$ is where
  $3/2>1$ enters: with $\alpha\ge0$ it gives the sign of the main
  term. The start is steered to the least rate $\alpha$, and the end
  has rate at least $\alpha$ whatever its digits.

Three readers show that the lower bound of (i), (ii) and (iii) are
each needed.

- $G(y)=v_2(y)$, read from the lowest digit with three states, has (i)
  with $\gamma=B=1$ and (ii) with equality, since
  $v_2(2u)=1+v_2(u)=1+v_2(3u)$. It fails (iii):
  $G(2^r)-G(2^{r+1}-1)=r$.
- $G=0$ has (i) and (iii) and fails (ii).
- $G(y)=-(2b(y)+s(y))$, with $b(y)$ the bit length and $s(y)$ the
  second highest digit of $y$, read from the highest digit with four
  states, has (ii), and (iii) with $K=3$, and $|G(y)|\le2\log_2y+3$;
  it fails $G\ge0$. For (ii): if $3u<2^{b(u)+1}$ then $2u$ and $3u$
  have the same length, $s(2u)=0$ and $s(3u)=1$; otherwise $3u$ is
  longer than $2u$ by one digit. For (iii): $2u-1$ has at most one
  digit more than $u$.

The third reader pays for each odd step with the growth of the number.
The lower bound $G\ge0$ forbids that.

## 7. The least rank

This section is beside the claim and is not used by its proof. It
shows that functions with (ii), (iii) and a ceiling of the kind (i)
exist exactly when the linear floor for even steps holds, and names
the least of them.

$E_t(n)$ is the number of even terms among $n,T(n),\dots,T^{t-1}(n)$,
and $b(n)$ is the bit length of $n\ge1$. **(LF)** with the constants
$c>0$ and $B\ge0$ is: $E_t(n)\ge ct-B\,(1+b(n))$ for every $n\ge1$ and
$t\ge0$. For a real $K\ge0$ put

$$
\Sigma_t(n)=t-(K+1)\,E_t(n),\qquad
Q_K(n)=\sup_{t\ge0}\Sigma_t(n)\in[0,\infty].
$$

$\Sigma_t(n)$ is the number of odd steps among the first $t$, less $K$
times the number of even ones, and $\Sigma_0(n)=0$.

**Proposition 7.1.** Let $K\ge0$ be real, and $\sigma(n)=1$ for odd
$n$, $\sigma(n)=-K$ for even $n$.

- **(a)** $Q_K(n)=\max\bigl(0,\ \sigma(n)+Q_K(T(n))\bigr)$ for every
  $n\ge1$. So $G_K(y)=Q_K(y-1)$, on the integers $y\ge2$, is at least
  0 and has (ii) and (iii), with values in $[0,\infty]$.
- **(b)** Every function $G\ge0$ on the integers $y\ge2$ with (ii) and
  (iii) has $G(y)\ge Q_K(y-1)$ for every $y$.
- **(c)** For a real $A\ge0$: $Q_K(n)\le A\,(1+b(n))$ for every
  $n\ge1$ if and only if $E_t(n)\ge t/(K+1)-A\,(1+b(n))/(K+1)$ for
  every $n\ge1$ and $t\ge0$.
- **(d)** Suppose (LF) with the constants $c$ and $B$. If
  $K+1\ge1/c$, then $Q_K(n)\le(K+1)B\,(1+b(n))$ for every $n$. If
  $K+1\ge2/c$, then moreover $\Sigma_t(n)<0$ for every
  $t>(K+1)B\,(1+b(n))$.

*Proof.* (a) The first step counts $\sigma(n)$, so
$\Sigma_{t+1}(n)=\sigma(n)+\Sigma_t(T(n))$ for $t\ge0$. Take the
supremum over $t\ge0$ and add the term $\Sigma_0(n)=0$. For odd
$n=2u-1$ this reads $G_K(2u)\ge1+G_K(3u)$, and for even $n=2u-2\ge2$
it reads $G_K(2u-1)\ge G_K(u)-K$, by the two steps in $y=n+1$ of
section 0.

(b) Put $y_i=T^i(n)+1\ge2$. By (ii) at an odd step and (iii) at an
even step, $G(y_i)\ge\sigma(T^i(n))+G(y_{i+1})$. Summed over $i<t$:
$G(n+1)\ge\Sigma_t(n)+G(y_t)\ge\Sigma_t(n)$, for every $t\ge0$.

(c) Both sides say that $t-(K+1)E_t(n)\le A\,(1+b(n))$ for every $n$
and $t$.

(d) By (LF),
$\Sigma_t(n)\le\bigl(1-(K+1)c\bigr)\,t+(K+1)B\,(1+b(n))$. The first
term is at most 0 when $(K+1)c\ge1$, and at most $-t$ when
$(K+1)c\ge2$. ∎

**What follows.**

- *Ranks exist exactly when (LF) holds.* If $G\ge0$ has (ii), (iii)
  and $G(y)\le B\log_2y$, then by (b)
  $Q_K(n)\le B\log_2(n+1)\le B\,b(n)$, and by (c) (LF) holds with
  $c=1/(K+1)$. Conversely, if (LF) holds with
  $c$ and $B$ and $K+1\ge1/c$, then by (a) and (d) $G_K$ has (ii),
  (iii) and $0\le G_K(y)\le3(K+1)B\log_2y$, because
  $1+b(y-1)\le2+\log_2y\le3\log_2y$ for $y\ge2$. By (b) it is the
  least such function.
- *The lattice costs nothing.* For an integer $K$ the values of
  $G_K$ are integers. So under (LF), $G_K$ has all of (i), (ii) and
  (iii) for every integer $K\ge1/c-1$, and the claim says that it is
  not a digit reader, of any size and in either order of the digits.
  What the claim excludes is the form of the reader, not the rank.
- *The least rank is a beginning of the orbit.* By (d), under (LF)
  and for $K+1\ge2/c$, the supremum that defines $Q_K(n)$ is reached
  at some $t\le(K+1)B\,(1+b(n))$: the least rank of $n+1$ is read
  from a number of steps of $n$ that is linear in its number of
  digits.
