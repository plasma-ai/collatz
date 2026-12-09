---
name: theory/spine_potential/L13531_two_parity_windows_half_floor/_proof
desc: |
  Proof of the claim: words, offsets and pieces; the energy of a
  cylinder; the elementary bound with one window and a threshold in two
  heights; the separation lemma for a modulus that is a power of 2; the
  letters beyond the bit length; the words inside the free window; one
  stage with two windows and its two schedules; the visits of one orbit;
  the programs; and what the argument uses.
tags: []
sources: []
created: 2026-12-01T18:02:07Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L13531_two_parity_windows_half_floor/_proof

[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]].
It is author-recorded. Sections 1 to 3 are elementary and prove clauses
(a) and (b). Sections 4 to 8 prove clause (c), and section 9 clause (d);
they use the Subspace theorem through section 4, and the sizes from
which they hold are not effective.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$; $S$ sends an odd
integer to the next odd term of its orbit; $b$ is the bit length; and
$\alpha=\log_2 3$. For an odd $x$, $y_i=S^i(x)$. An odd start of $H$
bits is an odd $x$ with $2^{H-1}\le x<2^H$, and

$$
N(H)=\#\{x\text{ odd of }H\text{ bits}:\ y_i\ge2^{\lfloor H/2\rfloor}
\ \text{for every }0\le i<16H\},
$$

the count of clause (d) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
at the half floor.

**Words.** The *word* of $n$ of length $r$ is the list
$w_0,\ldots,w_{r-1}$ of the parities of $T^0(n),\ldots,T^{r-1}(n)$,
with 1 for odd. For a word $w$, $a_i(w)$ is the number of ones among
its first $i$ letters, $a(w)=a_r(w)$, and

$$
C(w)=\sum_{i<r,\ w_i=1}2^i\,3^{\,a-a_{i+1}} .
$$

Put $D_z=1+6z^2+z^4=\tfrac12\bigl((1+z)^4+(1-z)^4\bigr)$, and for
$z>0$, $p=z/(1+z)$ and

$$
\xi_z=1-\log_2\bigl(1+(2p-1)^4\bigr),\qquad\text{so that}\qquad
D_z=(1+z)^4\,2^{-\xi_z} .
$$

$H_2$ is the binary entropy.

**The theorem.**

- **(a)** Let $z_0,\ldots,z_{r-1}\ge0$ be real, and give each residue
  $n$ modulo $2^r$ the weight $\omega(n)=\prod_{i:\,w_i=1}z_i$, the
  product over the ones of its word. Then
  $\sum\omega(n_1)\omega(n_2)\omega(n_3)\omega(n_4)\le\prod_{i<r}D_{z_i}$,
  the sum being over the quadruples of residues with
  $n_1+n_2\equiv n_3+n_4\pmod{2^r}$.
- **(b)** $N(H)\le C_1H^3\,2^{(48759/50000)H}$ for every $H\ge1$, with
  an absolute constant $C_1$ that the proof makes explicit.
- **(c)** $N(H)\le C_2H^{c}\,2^{(9739/10000)H}$ for every $H\ge1$, with
  absolute constants $C_2$ and $c$. The constant $C_2$ is not
  effective.
- **(d)** There is an absolute constant $C_3$ such that every finite
  list $x_0,\ldots,x_L$ of pairwise distinct positive integers with
  $x_{i+1}=T(x_i)$ has at most $C_3X^{0.94932}$ terms below $X$, for
  every real $X\ge2$. The constant $C_3$ is not effective.

## 1. Words, offsets and pieces

**Lemma 1.1.** If $w$ is the word of $n$ of length $r$, then
$2^rT^r(n)=3^{a(w)}n+C(w)$.

*Proof.* Write $2^iT^i(n)=3^{a_i}n+C_i$, with $C_0=0$. On an even
letter both sides are unchanged at the next $i$. On an odd letter
$2^{i+1}T^{i+1}(n)=3\cdot2^iT^i(n)+2^i$, so $C_{i+1}=3C_i+2^i$. Each
one at a position $i$ therefore contributes $2^i$ times a power of 3
whose exponent is the number of later ones. $\blacksquare$

**Lemma 1.2.** For $t\ge0$, the first $t$ letters of $n+2^t$ are those
of $n$, and $T^t(n+2^t)=T^t(n)+3^{a_t}$. So the letter at position $t$
changes, the word of length $r$ depends only on $n$ modulo $2^r$, and
the map from residues to words is a bijection. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

*Proof.* By induction on $t$ the words agree before $t$, and then
Lemma 1.1 gives $2^tT^t(n+2^t)=3^{a_t}(n+2^t)+C_t$. This is clause (A)
of [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]].
$\blacksquare$

By Lemma 1.1 the residue of a word is
$n(w)\equiv-3^{-a(w)}C(w)\pmod{2^r}$.

**Lemma 1.3 (pieces).** Cut a word $W$ of $q$ letters at
$0=s_0<s_1<\cdots<s_J=q$ into the pieces $w_j=W[s_{j-1},s_j)$. Then
$C(W)=\sum_j2^{s_{j-1}}3^{\,a(W)-a_{s_j}(W)}C(w_j)$, and so

$$
\frac{n(W)}{2^q}\equiv-\sum_j
\frac{3^{-a_{s_j}(W)}C(w_j)\bmod 2^{\,q-s_{j-1}}}{2^{\,q-s_{j-1}}}
\pmod 1 . \tag{1.1}
$$

*Proof.* In $C(W)$ a one at position $i$ of the piece $j$ has the
factor $2^i=2^{s_{j-1}}2^{i-s_{j-1}}$, and the ones after it are those
after it in the piece and the $a(W)-a_{s_j}(W)$ ones of the later
pieces. Multiply by $-3^{-a(W)}$ and divide by $2^q$. $\blacksquare$

## 2. The energy of a cylinder

**Proof of (a).** Let $E_t$ be the sum of the statement for the first
$t$ positions and the modulus $2^t$; $E_0=1$. Take a quadruple of
residues modulo $2^t$ with $n_1+n_2-n_3-n_4=\kappa\,2^t$, and lift each
$n_l$ to $n_l+\epsilon_l2^t$ with $\epsilon_l\in\{0,1\}$. The lifted
quadruple satisfies the congruence modulo $2^{t+1}$ exactly when
$\epsilon_1+\epsilon_2+\epsilon_3+\epsilon_4\equiv\kappa\pmod 2$: the
admissible $\epsilon$ form one of the two cosets of the vectors of even
sum in $\{0,1\}^4$. By Lemma 1.2 the letter at position $t$ of the lift
is $\beta_l+\epsilon_l$ modulo 2, where $\beta_l$ is the letter of
$n_l$ itself. So the four new letters also run over one of the two
cosets. The total weight $z_t^{\text{(number of ones)}}$ of the even
coset is $1+6z_t^2+z_t^4$ and that of the odd coset is $4z_t+4z_t^3$;
their difference is $(1-z_t)^4\ge0$. Hence $E_{t+1}\le D_{z_t}E_t$.
$\blacksquare$

At $z_i=1$ the bound is the exact number $8^r$ of the quadruples.

**Corollary 2.1.** For a set $\mathcal W$ of words of $r$ letters with
one common number of ones, the number of quadruples in $\mathcal W^4$
with $C(w_1)+C(w_2)=C(w_3)+C(w_4)$ is at most the number with
$n(w_1)+n(w_2)\equiv n(w_3)+n(w_4)\pmod{2^r}$; and, weighted as in (a)
with weights $z_i\ge0$, the latter is at most $\prod D_{z_i}$.

*Proof.* With one common $a$, the residues are $-3^{-a}C(w)$.
$\blacksquare$

**Lemma 2.2 (four functions).** For nonnegative functions
$F_1,\ldots,F_4$ on the residues modulo $M$ and every residue $j$,
$(F_1*F_2*F_3*F_4)(j)\le\prod_l\mathrm{En}(F_l)^{1/4}$, where
$\mathrm{En}(F)$ is the sum of $F(j_1)F(j_2)F(j_3)F(j_4)$ over
$j_1+j_2\equiv j_3+j_4$.

*Proof.* The convolution at $j$ is $M^{-1}\sum_x\prod_l\hat F_l(x)
e^{2\pi ixj/M}$. Hölder's inequality with four exponents 4 bounds it by
$\prod_l(M^{-1}\sum_x|\hat F_l(x)|^4)^{1/4}$, and
$M^{-1}\sum_x|\hat F(x)|^4=\mathrm{En}(F)$. This is Lemma 8.4 of the
proof of
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]].
$\blacksquare$

## 3. One window: the elementary bound

Throughout, $M_0=2^{\lfloor H/2\rfloor}$ is the floor.

**Lemma 3.1 (a window that does not rise).** Let $v$ be an odd integer
of $h$ bits, $\ell\ge h$, and let $a$ be the number of ones of the word
of $v$ of length $\ell$. Suppose the odd terms
$S^0(v),\ldots,S^{a-1}(v)$, which are those among
$T^0(v),\ldots,T^{\ell-1}(v)$, are at least $M_0$, and $a\le M_0$. Then
$b(S^a(v))\le h+\alpha a-\ell+2$.

*Proof.* $S^a(v)$ is $T^\ell(v)$ divided by a power of 2, and
$T^\ell(v)=v\,3^a2^{-\ell}\prod(1+1/(3u))$ over those odd terms $u$,
the product of
[[theory/spine_potential/L13528_starts_above_floor_counts/_proof|L13528, section 1]].
The product is at most $e^{a/(3M_0)}<2$. $\blacksquare$

**Lemma 3.2 (few high words).** Let $z>1$, $\sigma>0$ and

$$
A_z=\frac{\log_2(1+z)-1}{\log_2z},\qquad B_z=\frac{\sigma}{\log_2z}.
$$

The integers $n\in[0,2^h)$ whose word of length $h$ has more than
$A_zh+B_zH$ ones number at most $2^{h-\sigma H}$.

*Proof.* By Lemma 1.2 these $n$ correspond to the words of $h$ letters,
and $\sum_wz^{a(w)}=(1+z)^h$. So the number is at most
$z^{-A_zh-B_zH}(1+z)^h=2^{h-\sigma H}$. $\blacksquare$

**The run.** Fix a finite list of tilts $z_1,\ldots,z_K$ and $\sigma$.
For an odd start $x$ of $H$ bits put $v_0=x$. At the stage $k$ the
*head* $v_{k-1}$ is an odd term of the orbit of $x$, of $h$ bits. The
stage *succeeds* when the word of $v_{k-1}$ of length $h$ has
$a\le A_{z_k}h+B_{z_k}H$ ones; then $v_k$ is the least of
$S^0(v_{k-1}),\ldots,S^a(v_{k-1})$. Each head is the least odd term of
the orbit of $x$ up to itself.

**The schedule.** Put $x_0=1$, $c_0=0$, and

$$
u_k=A_{z_k}x_{k-1}+B_{z_k},\qquad x_k=\alpha u_k,\qquad c_k=c_{k-1}+u_k .
$$

If the stages $1,\ldots,k$ succeed and the odd terms they read are at
least $M_0$, then by Lemma 3.1 with $\ell=h$, and induction,
$b(v_k)\le x_kH+O(1)$, and $v_k=y_i$ with $i\le c_kH+O(1)$; the
constants depend on $K$ only, since $\alpha A_z<1$ at the tilts used.

**Proof of (b).** Take $\sigma=1241/50000$ and the 43 tilts

$$
\tfrac32\ (5\text{ times}),\quad\tfrac{31}{20}\ (3),\quad\tfrac85\ (5),
\quad\tfrac{33}{20}\ (9),\quad\tfrac{17}{10}\ (21).
$$

The evidence computes, with every rounding upward, that $x_k$
decreases, $x_{43}<0.49989$ and $c_{43}<15.935$. Let $x$ be counted in
$N(H)$, with $H$ large. A stage that succeeds reads only odd terms of
index at most $c_{43}H+O(1)<16H$, which are at least $M_0$. If all 43
stages succeeded, $v_{43}$ would be such a term with fewer than
$\lfloor H/2\rfloor+1$ bits. So some stage $k$ fails, at a head $v$ of
$h$ bits with $h>\lfloor H/2\rfloor$. By Lemma 3.2 there are at most
$2^{h-\sigma H}$ such $v$ for each $k$ and $h$. And $v=y_i$ with
$i\le16H$ and $y_j\ge v\ge2^{h-1}$ for $j<i$, so by clause (a) of
L13528, with the floor $2^{h-1}$, at most
$\sum_{i\le16H}(2+2^{H-h}i)\le34H+136H^2\,2^{H-h}$ starts of $H$ bits
lead to one $v$. Summing over $k\le43$ and $h\le H$ gives
$N(H)=O(H^3\,2^{(1-\sigma)H})$. The size from which this holds is
explicit, and smaller $H$ are covered by the constant. $\blacksquare$

## 4. Separation, for a modulus that is a power of 2

**The published theorem.**
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem, as the library holds it from Corvaja and Zannier's paper of 2005]],
states: let $S$ be a finite set of places of the rationals that
contains the infinite one, and for each $v\in S$ let
$L_{1,v},\ldots,L_{r,v}$ be linearly independent linear forms in $r$
variables with rational coefficients. For every $\delta>0$ the nonzero
integer vectors $\mathbf x$ with
$\prod_{v\in S}\prod_i|L_{i,v}(\mathbf x)|_v\le\|\mathbf x\|^{-\delta}$
lie in finitely many proper rational subspaces. It is used with $r=2$
and $S=\{\infty,2,3\}$.

**Lemma 4.1 (separation).** Let $C,c>0$. There is $X_1=X_1(C,c)$ such
that the following holds for every real $X\ge X_1$. Let $P>1$ be a
power of 2 and $D>1$ a power of 3 with $PD\le X^C$; let $M\ge1$ be
real; and let $w$ be an integer with

$$
|w|\le X^{-c}\min(P,D,M),\qquad\|D'w/P\|\le4/M , \tag{4.1}
$$

where $D'$ is an inverse of $D$ modulo $P$ and $\|\cdot\|$ is the
distance to the nearest integer. Then $w=0$.

*Proof.* Suppose $w\ne0$. Let $u\equiv D'w\pmod P$ with $|u|\le P/2$;
then $|u|\le4P/M$, and $Du-Pv=w$ for an integer $v$. Here $u\ne0$,
since $0<|w|<P$, and $v\ne0$, since $0<|w|<D$. Put $x=Du$, $y=Pv$.
Take the forms $x$ and $x-y$ at infinity, and $x$ and $y$ at 2 and at
3. Since $D\mid x$ and $P\mid y$, $|x|_3\le1/D$ and $|y|_2\le1/P$, and
the product of the six values is at most
$|Du|\,|w|/(DP)\le4|w|/M\le4X^{-c}$. The norm of $(x,y)$ is at most
$DP\le X^C$. So for large $X$ the vector satisfies the inequality of
the theorem with $\delta=c/(2C)$. It lies on one of finitely many lines
$y=\lambda x$, on which $|1-\lambda|=|w|/|x|\le X^{-c}$. The line
$\lambda=1$ gives $w=0$, and the others are excluded once $X$ is
large. $\blacksquare$

With the two primes exchanged this is Lemma 7.1 of the proof of L13503;
the proof is the same with the places 2 and 3 exchanged. The lemma also
follows from the statement of
[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770]],
applied to $X=Du$ and $Y=-w$: there $v_2(X+Y)\ge\log_2P$,
$\kappa(X)\le|u|/2^{v_2(u)}$ and $\kappa(Y)\le|w|$, so
$P\le|u|\,|w|\,X^{C\epsilon}2^{C_\epsilon}\le4P\,X^{-c+C\epsilon}2^{C_\epsilon}$,
which fails for large $X$ at $\epsilon=c/(2C)$. The list of lines is
not computable from the theorem, so $X_1$ is not effective. The
evidence shows a case with $h=90$ where the conclusion fails.

## 5. The letters beyond the bit length

**The layout.** Fix integers $m\ge9$ and $\pi\in\{1,2\}$, a real
$0<d\le7/100$ and $z\ge1$. For an integer $h$ put $r=\lfloor h/m\rfloor$,

$$
q=h+\lceil(1+d+\tfrac1{5000})\,r\rceil,\qquad M=2^{q-h},\qquad
\gamma=\frac{1+d+1/5000}{m} .
$$

The *prefix* is the first $\pi r$ letters, and the *chunks* are the
$m-\pi$ next blocks of $r$ letters; all lie among the first $h$
letters. A word of $r$ letters is *regular at $d$* when
$3^a\le2^{\,t+dr}$ for each of its suffixes, of length $t$ with $a$
ones.

**Lemma 5.1.** A word regular at $d$ has $0\le C(w)\le r\,2^{(1+d)r}$.

*Proof.* In the term $2^i3^{a-a_{i+1}}$ the exponent of 3 is the
number of ones of the suffix of length $r-i-1$. $\blacksquare$

**Proposition 5.2.** There is $h_0$, not effective, such that for
$h\ge h_0$ the following holds. Choose four chunks; a number of ones
for each of them and for each of the stretches of the $q$ letters
outside them, such that at least $7r/10$ ones precede the end of each
chosen chunk; for each chosen chunk a set $\mathcal W_l$ of words
regular at $d$ with its number of ones; and a set $\mathcal E$ of
fillings of the $q-4r$ other positions with their numbers of ones. Then
the sum of $z^{a(W)}$ over the words $W$ of $q$ letters with
$n(W)\in[0,2^h)$, chunks in $\mathcal W_1\times\cdots\times\mathcal W_4$
and other letters in $\mathcal E$ is at most

$$
6\,\Bigl(\sum_{E\in\mathcal E}z^{a(E)}\Bigr)\,
\prod_{l=1}^4\mathfrak E(\mathcal W_l)^{1/4}, \tag{5.1}
$$

where $\mathfrak E(\mathcal W)$ is $z^{4a}$ times the number of
quadruples in $\mathcal W^4$ with
$n(w_1)+n(w_2)\equiv n(w_3)+n(w_4)\pmod{2^r}$.

*Proof.* Fix $E\in\mathcal E$. For the chunk $l=[s,t)$ put $P=2^{q-s}$
and $D=3^{a_t}$, with $a_t$ the number of ones before $t$, which the
data fix; and $x_l(w)=(-D^{-1}C(w)\bmod P)/P$. By (1.1),
$n(W)/2^q\equiv x_1+x_2+x_3+x_4+\theta\pmod1$ with $\theta$ fixed by
$E$. The condition $n(W)\in[0,2^h)$ says that this lies in $[0,1/M)$.
Put $j_l=\lfloor Mx_l\rfloor$. Then $j_1+j_2+j_3+j_4$ lies, modulo
$M$, in a set of at most 6 residues fixed by $E$. With
$F_l(j)=z^{a_l}\#\{w\in\mathcal W_l:\lfloor Mx_l(w)\rfloor=j\}$, Lemma
2.2 bounds the weighted number of $(w_1,\ldots,w_4)$ by
$6\prod_l\mathrm{En}(F_l)^{1/4}$.

It remains to see $\mathrm{En}(F_l)\le\mathfrak E(\mathcal W_l)$. Take
$w_1,\ldots,w_4\in\mathcal W_l$ with
$j_1+j_2\equiv j_3+j_4\pmod M$ and put
$w'=C(w_1)+C(w_2)-C(w_3)-C(w_4)$. Each $Mx-j$ is in $[0,1)$, so
$\|D^{-1}w'/P\|\le2/M$. By Lemma 5.1, $|w'|\le4r\,2^{(1+d)r}$. Also
$\log_2M\ge(1+d+\frac1{5000})r$; $P\ge2^rM$, since $t\le h$; and
$\log_2D\ge\frac7{10}\alpha r>(1+d+\frac1{5000}+\frac1{30})r$. So
$|w'|\le2^{-c_0h}\min(P,D,M)$ with $c_0=1/(10^5m)$, for large $h$, and
$PD\le6^q\le2^{4h}$. Lemma 4.1 with $X=2^h$ gives $w'=0$, and
Corollary 2.1 turns the equality into the congruence of the residues.
$\blacksquare$

**Corollary 5.3.** For $h\ge h_0$, the sum of $z^{a(W)}$ over the words
$W$ of $q$ letters with $n(W)\in[0,2^h)$ that have four chunks regular
at $d$, each ending after at least $7r/10$ ones, is at most
$C\,h^{c}\,(1+z)^q\,2^{-\xi_zr}$.

*Proof.* Sum (5.1) over the choices of the chunks and of the numbers of
ones, with $\mathcal W_l$ and $\mathcal E$ as large as the data allow:
$\sum_Ez^{a(E)}\le(1+z)^{q-4r}$, and by Corollary 2.1 and clause (a),
$\prod_l\mathfrak E(\mathcal W_l)^{1/4}\le D_z^r=(1+z)^{4r}2^{-\xi_zr}$.
$\blacksquare$

Each $n\in[0,2^h)$ has exactly one word of $q$ letters, so this is a
bound for a sum over integers $n<2^h$ of $z$ to the number of ones
among their first $q$ letters, with $q>h$. Without the condition
$n(W)\in[0,2^h)$ the sum would be $(1+z)^q$, and an interval of
relative length $1/M$ would ideally save $(1+d)r$ bits; the proposition
saves $\xi_zr$.

## 6. The words inside the free window

The integers $n\in[0,2^h)$ correspond to the words of $h$ letters, so
the sum of $z^{a_h(n)}$ over a set of them is $(1+z)^h$ times the
probability of the set when the letters are independent with
$\Pr(1)=p=z/(1+z)$.

**Lemma 6.1 (tails).** Let $A_t$ be the number of ones among $t$ such
letters and $u>0$. Then $\Pr(A_t\le pt-u)\le e^{-2u^2/t}$ and
$\Pr(A_t\ge pt+u)\le e^{-2u^2/t}$. If $p\ge1/2$, also
$\Pr(A_t\ge pt+u)\le e^{-u^2/(2p(1-p)t)}$.

*Proof.* The logarithm of the moment generating function of one
centred letter has second derivative equal to the variance of a
tilted letter, which is at most $1/4$, and for a tilt towards 1 from
$p\ge1/2$ at most $p(1-p)$. Integrate twice and apply Markov's
inequality. $\blacksquare$

**Lemma 6.2 (the worst suffix).** For real $e$ and $k>0$, the least
value of $\max(0,et+kr)^2/t$ over $0<t\le r$ is $4ekr$ if $e\ge k$,
and $\max(0,e+k)^2r$ if $e<k$.

*Proof.* For $e>0$ the function $(et+kr)^2/t$ decreases up to
$t=kr/e$ and increases after it. For $e\le0$ it decreases on the range
where $et+kr>0$. $\blacksquare$

A chunk fails to be regular at $d$ when some suffix of length $t$ has
more than $t/\alpha+dr/\alpha$ ones, an excess over $pt$ of more than
$et+kr$ with $e=1/\alpha-p$ and $k=d/\alpha$. For constants
$\mathrm b\le1/\alpha$, $\mathrm a\ge\alpha$, $\mathrm L\ge\ln2$ and a
variance bound $v$, put

$$
R(e,k,v)=\frac{1}{2v\,\mathrm L}
\begin{cases}4ke,&e\ge k,\\ \max(0,k+e)^2,&e<k,\end{cases}
\qquad e=\mathrm b-p,\quad k=d/\mathrm a . \tag{6.1}
$$

By Lemmas 6.1 and 6.2 and a union over $t$, a chunk fails to be regular
at $d$ with probability at most $r\,2^{-R(e,k,1/4)\,r}$, and for
$p\ge1/2$ at most $r\,2^{-R(e,k,p(1-p))\,r}$. $R$ does not decrease
when $e$ or $k$ grows, which justifies the rounded constants.

## 7. One stage with two windows

Fix a layout, with $\sigma>0$, a real $x\le1$, and reals $A,B'$; put
$Q=Ah+B'H$ for a head of $h$ bits, where
$\lfloor H/2\rfloor<h\le xH+O(1)$. Let $\Delta$ be a finite set of
cutoffs. The head is *exceptional* when its word of length $h$ has
more than $Q$ ones and, for every $d\in\Delta$, its word of length
$q_d$ has more than $(q_d/h)Q$ ones. Otherwise a *qualifying length*
$\ell\in\{h\}\cup\{q_d\}$ has at most $(\ell/h)Q$ ones.

**Lemma 7.1 (a qualifying window).** Write $v=h/H$ and $K(v)=Av+B'$.
If the odd terms read are at least $M_0$, the least odd term $v'$ of
the window has

$$
\frac{b(v')}{H}\le\max\bigl(\alpha K(v),\ (1+\gamma_d)\alpha K(v)-\gamma_dv\bigr)
+O(1/H),
$$

according to the length used, and the window uses at most
$(1+\gamma_d)K(v)H+O(1)$ odd steps, with $\gamma_d=0$ for the length
$h$.

*Proof.* Lemma 3.1 with $\ell=h$ or $\ell=q_d=(1+\gamma_d)h+O(1)$ and
$a\le(\ell/h)Q$. $\blacksquare$

Both bounds are affine in $v$, so on $1/2\le v\le x$ they are largest
at an end.

**Lemma 7.2 (few exceptional heads).** Suppose the integers
$n\in[0,2^h)$ are split into classes: a class $\mathcal F$, defined by
their first $h$ letters, with
$\sum_{n\in\mathcal F}z^{a_h(n)}\le Ch^c(1+z)^h2^{-fh}$; and for each
$d\in\Delta$ a class $\mathcal R_d$ with
$\sum_{n\in\mathcal R_d}z^{a_{q_d}(n)}\le Ch^c(1+z)^{q_d}2^{-s_dh}$.
If, for $v=h/H$,

$$
v\log_2(1+z)-K(v)\log_2z-fv\le v-\sigma,\qquad
(1+\gamma_d)\bigl[v\log_2(1+z)-K(v)\log_2z\bigr]-s_dv\le v-\sigma
\tag{7.1}
$$

for every $d\in\Delta$, then at most $C'h^c2^{h-\sigma H}$ integers
$n\in[0,2^h)$ are exceptional.

*Proof.* An exceptional $n\in\mathcal F$ has $a_h(n)>Q$, and there are
at most $z^{-Q}\sum_{\mathcal F}z^{a_h}$ of them. An exceptional
$n\in\mathcal R_d$ has $a_{q_d}(n)>(q_d/h)Q$, and there are at most
$z^{-(q_d/h)Q}\sum_{\mathcal R_d}z^{a_{q_d}}$ of them. The logarithms
are at most $h-\sigma H+O(\log h)$ by (7.1). $\blacksquare$

The inequalities (7.1) are affine in $v$ too.

**The first schedule.** Take $m=14$, $\pi=2$ and one cutoff $d$ at each
stage. $\mathcal R$ is the class of the $n$ whose prefix has at least
$3r/4$ ones and which have four chunks regular at $d$; by Corollary
5.3 it has $s=\xi_z/14$. $\mathcal F$ is its complement: the prefix
has fewer than $3r/4$ ones, or at least 9 of the 12 chunks are not
regular. By section 6, with $\mathrm b=0.6309$, $\mathrm a=1.585$,
$\mathrm L=0.694$, and independence of the chunks,
$f=\min\bigl(9R(e,k,\tfrac14),\ (2p-\tfrac34)^2/\mathrm L\bigr)/14$.
With $g$ slightly below $\min(f,\ (\xi_z/14-\gamma(1-\sigma/x))/(1+\gamma))$
and

$$
A\ge\frac{\log_2(1+z)-1-g}{\log_2z},\qquad B'\ge\frac{\sigma}{\log_2z},
$$

both inequalities (7.1) hold for $1/2\le v\le x$. At
$\sigma=101/4000$, with the tilts and cutoffs
$(\tfrac32,\tfrac{11}{1000})$ for 10 stages,
$(\tfrac85,\tfrac{19}{1000})$ for 13 and
$(\tfrac{33}{20},\tfrac{28}{1000})$ for 16, the evidence finds the
final height $0.49946\ldots$ and the clock $15.616\ldots$ This gives
$N(H)=O(H^c2^{(3899/4000)H})$ by the argument of section 8. It is not a
clause of the claim.

## 8. Cutoffs, and the chunks that failed at the previous one

Take $\pi=1$, so $m-1$ chunks, and the cutoffs $d=i/1000$ for
$1\le i\le D_*$, with $D_*\le70$. The prefix *passes* when it has at
least $0.35r$ ones. A chunk *passes at $d$* when it has at least
$0.35r$ ones and is regular at $d$. Passing at $d$ implies passing at
every larger cutoff. When the prefix and a chunk pass, at least
$7r/10$ ones precede the end of the chunk, as Proposition 5.2 asks.

**The classes.** $\mathcal F$: the prefix fails, or fewer than four
chunks pass at the last cutoff. $\mathcal R_d$: the prefix passes and
$d$ is the first cutoff at which four chunks pass.

**The rates.** With $\mathrm L=0.693148$, $\mathrm a=1.584963$,
$\mathrm b=0.6309297$ in (6.1), and $p\ge1/2$:

$$
\mathsf P=\frac{2(p-0.35)^2}{\mathrm L},\qquad
\mathsf B_d=\min\bigl(\mathsf P,\ R(\mathrm b-p,\,d/\mathrm a,\,p(1-p))\bigr),\qquad
\mathsf E_d=R\bigl(\mathrm b-p_E,\,d/\mathrm a,\,\tfrac9{32}\bigr),
$$

where $p_E=(3z^2+z^4)/D_z$. By section 6 the prefix fails with
probability at most $2^{-\mathsf Pr}$, and a chunk fails at $d$ with
probability at most $(r+1)2^{-\mathsf B_dr}$. So

$$
f=\frac1m\min\bigl(\mathsf P,\ (m-4)\,\mathsf B_{D_*/1000}\bigr) .
$$

**Lemma 8.1 (the energy of a chunk with a high suffix).** Let
$\mathcal W$ be a set of words of $r$ letters with one number of ones,
each with more than $t/\alpha+d'r/\alpha$ ones among its last $t$
letters, for one fixed $t$. Then
$\mathfrak E(\mathcal W)^{1/4}\le D_z^{r/4}\,2^{-\mathsf E_{d'}r}$.

*Proof.* Let $\beta=t/\alpha+d'r/\alpha$ and $\lambda\ge0$. Each word
of $\mathcal W$ has $e^{\lambda(a'-\beta)}\ge1$, with $a'$ its number
of ones among the last $t$ letters. So $\mathfrak E(\mathcal W)$ is at
most $e^{-4\lambda\beta}$ times the sum of clause (a) with the weight
$ze^\lambda$ on the last $t$ positions and $z$ on the others, that is,
$e^{-4\lambda\beta}D_z^{r-t}D_{ze^\lambda}^{\,t}$. Put
$F(\lambda)=\frac14\ln(D_{ze^\lambda}/D_z)$. Then $F(0)=0$,
$F'(0)=p_E$, and with $w=(ze^\lambda)^2+(ze^\lambda)^{-2}$,
$F''=(6w+4)/(w+6)^2\le\frac9{32}$, because
$9(w+6)^2-32(6w+4)=(3w-14)^2$. So the fourth root is at most
$D_z^{r/4}\exp(-\lambda(\beta-p_Et)+\frac9{64}t\lambda^2)$. Minimise
over $\lambda$, then over $t$ by Lemma 6.2. $\blacksquare$

**Lemma 8.2 (the class of the cutoff $d$).** For $h\ge h_0$,
$\sum_{n\in\mathcal R_d}z^{a_{q_d}(n)}\le Ch^c(1+z)^{q_d}2^{-s_dh}$ with

$$
s_d=\frac{\xi_z+(m-8)\,\mathsf B_{d'}+4\min(\mathsf B_{d'},\mathsf E_{d'})}{m},
\qquad d'=d-\tfrac1{1000},
$$

and $\mathsf B_0=\mathsf E_0=0$ at the first cutoff.

*Proof.* Let $n\in\mathcal R_d$ with $d$ not the first cutoff. Four
chunks pass at $d$; fix them. At $d'$ at most three chunks pass, so at
least $m-4$ fail; fix $m-4$ of them, and let $k'\le4$ be the number of
these among the four chosen. A chosen chunk that fails at $d'$ has at
least $0.35r$ ones, so it fails by a suffix; fix the length of its
least such suffix. These choices cost a factor polynomial in $h$.
Apply (5.1), with $\mathcal W_l$ the words that pass at $d$ and, for
the $k'$ marked ones, have the fixed suffix; and with $\mathcal E$ the
fillings in which the other $m-4-k'$ marked chunks fail at $d'$. The
marked chunks outside the selection are disjoint blocks of the filling,
so $\sum_Ez^{a(E)}\le(1+z)^{q-4r}\bigl((r+1)2^{-\mathsf B_{d'}r}\bigr)^{m-4-k'}$.
By Lemma 8.1 and clause (a),
$\prod_l\mathfrak E(\mathcal W_l)^{1/4}\le D_z^r\,2^{-k'\mathsf E_{d'}r}$.
The exponent saved is at least
$\xi_zr+(m-4-k')\mathsf B_{d'}r+k'\mathsf E_{d'}r$, which is least at
$k'=0$ or $k'=4$. $\blacksquare$

**The second schedule.** Each of 39 stages has its own $m$, $z$ and
$D_*$, listed in the evidence. With the current bound $x$ on $h/H$, the
certificate takes at $v=1/2$ and at $v=x$ the least $K(v)$ that
satisfies every inequality (7.1), with $f$ and $s_d$ as above and
$\sigma=261/10000$, rounded up; $A$ and $B'$ are the affine
interpolation, so (7.1) holds on the whole range. By Lemma 7.1 the new
bound on the height is the largest of $\alpha K(v)$ and
$(1+\gamma_d)\alpha K(v)-\gamma_dv$ at the two ends, and the clock
grows by the largest $(1+\gamma_d)K(v)$. There are 1,238 inequalities
for the long windows and 39 for the short one, each at two ends. The
final height is $499780954249/10^{12}<\frac12$ and the clock is
$15872135842069/10^{12}<16$.

**Proof of (c).** Let $H$ be large and $x$ counted in $N(H)$. Run the
39 stages from $v_0=x$ as in section 3, a stage succeeding when its
head is not exceptional, with $v_k$ the least odd term of a qualifying
window. A successful stage reads odd terms of index below $16H$, so
they are at least $M_0$ and Lemma 7.1 applies. If all stages succeeded,
the last head would have fewer than $\lfloor H/2\rfloor+1$ bits. So
some stage has an exceptional head $v$, of $h>\lfloor H/2\rfloor$
bits. For $H\ge2h_0$, Lemma 7.2 with Lemma 8.2 bounds the exceptional
heads of $h$ bits at one stage by $C'h^c2^{h-\sigma H}$. Each is
reached, as a least odd term so far, within $16H$ odd steps, from at
most $34H+136H^2\,2^{H-h}$ starts, as in section 3. Summing over the
stages and over $h$ gives $N(H)=O(H^{c+3}\,2^{(1-\sigma)H})$ with
$1-\sigma=9739/10000$. Smaller $H$ are covered by the constant, which
is therefore not effective. $\blacksquare$

## 9. The visits of one orbit

Take the layout of the first schedule with $z=17/10$, $d=28/1000$, and
$t=6309/10000$. Put $V=\log_2(1+z)-t\log_2z$.

**Lemma 9.1.** For $h\ge h_0$ the integers $n\in[0,2^h)$ whose word of
length $h$ has more than $th$ ones and whose word of length $q$ has
more than $tq$ ones number at most $Ch^c\,2^{\nu h}$, with
$\nu=0.9493193$.

*Proof.* In the class $\mathcal F$ of section 7 use the first
condition: at most
$z^{-th}(1+z)^h\Pr(\mathcal F)\le Ch^c2^{(V-f)h}$. In the class
$\mathcal R$ use the second and Corollary 5.3: at most
$Ch^c2^{((1+\gamma)V-\xi_z/14)h}$. The evidence computes
$V-f<0.9493193$ and $(1+\gamma)V-\xi_z/14<0.948789$. $\blacksquare$

**Proof of (d).** Let $\mathcal N(h)$ be the number of terms of the
list below $2^h$. Take an index $i\le L-q$ with $n=x_i<2^h$. If $n$ is
one of the integers of Lemma 9.1, count it: the terms are distinct, so
there are at most $Ch^c2^{\nu h}$ such indices. Otherwise some
$\ell\in\{h,q\}$ has at most $t\ell$ ones. If an odd term among
$T^0(n),\ldots,T^{\ell-1}(n)$ is below $2^{0.9h}$, select its index.
If not, by the product of Lemma 3.1 with the floor $2^{0.9h}$,
$T^\ell(n)<2^{\,h-(1-\alpha t)\ell+1}\le2^{\,\alpha th+1}$; select
the index $i+\ell$. Since $\alpha t<0.99996$, the selected index $j$
has $i\le j\le i+q$ and $x_j<2^{h'}$ with
$h'=\lceil0.99996\,h\rceil+1$. An index is selected at most $q+1$
times. So

$$
\mathcal N(h)\le(q+1)\,\mathcal N(h')+q+Ch^c\,2^{\nu h} .
$$

Let $\theta=0.94932>\nu$. For large $h$, $h'<h$,
$(q+1)2^{\theta(h'-h)}\le\frac14$ and $q+Ch^c2^{\nu h}\le\frac14C_32^{\theta h}$.
With $C_3$ large enough for the smaller $h$, where
$\mathcal N(h)\le2^h$, strong induction gives
$\mathcal N(h)\le C_32^{\theta h}$. For real $X\ge2$ take
$h=\lceil\log_2X\rceil$. $\blacksquare$

This is the recurrence of the proof of
[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]]
with a second window. With one window the exponent of the count of
high words is at least $H_2(1/\alpha)=0.94995\ldots$; the second
window brings it to $\nu$.

## 10. What was checked by program

The [[theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/_index|evidence]]
checks Lemmas 1.1 to 1.3 on every residue modulo $2^{10}$ and on words
cut into pieces; clause (a) exactly on cylinders of 12 and 15 letters,
with one tilt and with two; Lemma 5.1 on every word of 12 letters; the
margins of the proof of Proposition 5.2, and one case with $h=90$ in
which four regular words have bins in relation and offsets not in
relation; the identity and the derivative of Lemma 8.1 and the minimum
of Lemma 6.2; the three schedules, in fractions with every rounding
against the claim; and the exponents of section 9. The schedules are
computed from their description, and the figures of the two schedules
with two windows agree to the last digit with those of the reading
named on the card.

## 11. What the argument uses, and what it does not give

**Uses.** Clause (A) of L118, for the bijection between residues and
words. Clause (a) of L13528, for the starts behind a least odd term,
and the product of its proof. The Subspace theorem, as the library
holds it, through Lemma 4.1, for clauses (c) and (d) only. Two lemmas
of the proof of L13503 are restated and proved here: its Lemma 8.4,
unchanged, and its Lemma 7.1 with the two primes exchanged.

**Does not give.**

- **Nothing at any explicit size in (c) and (d).** $h_0$ comes from
  Lemma 4.1 and is not effective. Clause (b) is effective.
- **No start is excluded.** The clauses bound numbers of starts, and of
  terms of one orbit. An exceptional head can be exceptional at every
  stage.
- **Nothing about the score of a core.** The count $N(H)$ ignores the
  suffix tests. Imposing them can only lower the count, and the
  argument does not use them.
- **No other floor.** The schedules are computed for the half floor.
- **The saving of the second window is small.** It lowers the exponent
  of clause (b) by about $0.0013$, and that of the visits by about
  $0.0006$ below $H_2(1/\alpha)$.
