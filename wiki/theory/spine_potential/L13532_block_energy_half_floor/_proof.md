---
name: theory/spine_potential/L13532_block_energy_half_floor/_proof
desc: |
  Proof of the claim: the energy of a block of letters; the layout at a
  head, with trimmed chunks and the early condition; the words of the
  interval, with a witness for the trims, the separation for three
  chunks and the exact bin of the fourth; failing heads; the two rows;
  the clock and the first failing head; the count; the programs; and
  what the argument uses.
tags: []
sources: []
created: 2026-12-01T20:02:03Z
updated: 2026-12-01T20:02:03Z
---

# theory/spine_potential/L13532_block_energy_half_floor/_proof

[[theory/spine_potential/L13532_block_energy_half_floor/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532]].
It is author-recorded. Section 1 is elementary and proves clause (a).
Sections 2 to 7 prove clause (b); they use the Subspace theorem through
Lemma 4.1 of the proof of L13531, and the size from which they hold is
not effective.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$; $S$ sends an odd
integer to the next odd term of its orbit; $b$ is the bit length; and
$\alpha=\log_2 3$. For an odd $x$, $y_i=S^i(x)$. An odd start of $H$
bits is an odd $x$ with $2^{H-1}\le x<2^H$, and

$$
N(H)=\#\{x\text{ odd of }H\text{ bits}:\ y_i\ge2^{\lfloor H/2\rfloor}
\ \text{for every }0\le i<16H\},
$$

the count of
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]].
Words, the numbers $a_i(w)$ and $a(w)$, the offset $C(w)$ and the
residue $n(w)$ of a word are as on
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_proof|the proof page of L13531]];
its Lemmas 1.1 to 1.3, its clause (a), Corollary 2.1, Lemma 2.2 and
Lemma 4.1 are used below under those names.

**The energy of a block.** For an integer $b\ge1$ and real $z\ge0$,

$$
E_b(z)=\sum_{n_1+n_2\equiv n_3+n_4\ (2^b)}
z^{\,a(n_1)+a(n_2)+a(n_3)+a(n_4)},
$$

the sum over the quadruples of residues modulo $2^b$ in that relation,
with $a(n)$ the number of ones of the word of $n$ of length $b$. It is a
polynomial of degree $4b$ with nonnegative integer coefficients of sum
$2^{3b}$, and $E_1(z)=1+6z^2+z^4$. Put

$$
B(z)=\log_2(1+z),\qquad F(z)=\frac{\log_2E_{16}(z)}{64} .
$$

**The theorem.**

- **(a)** Let $t\ge0$ and $b\ge1$. Give the positions $0,\ldots,t-1$
  real weights $z_0,\ldots,z_{t-1}\ge0$ and each of the positions
  $t,\ldots,t+b-1$ one weight $z\ge0$, and give a residue the product
  of the weights of the ones of its word. Then the weighted number of
  quadruples of residues modulo $2^{t+b}$ with
  $n_1+n_2\equiv n_3+n_4$ is at most $E_b(z)$ times the weighted number
  modulo $2^t$. In particular $E_{b+c}(z)\le E_b(z)E_c(z)$.
- **(b)** $N(H)\le C\,H^{c}\,2^{(96927697/10^8)H}$ for every $H\ge1$,
  with absolute constants $C$ and $c$. The constant $C$ is not
  effective.

## 1. The energy of a block

**Proof of (a).** Write a residue modulo $2^{t+b}$ as $n=m+2^tl$ with
$0\le m<2^t$ and $l$ a residue modulo $2^b$. By Lemma 1.2 of L13531
the first $t$ letters of $n$ are those of $m$, and
$T^t(m+2^tl)=T^t(m)+3^{a_t(m)}l$. So the letters $t,\ldots,t+b-1$ of
$n$ are the word of length $b$ of the residue

$$
\phi_m(l)=T^t(m)+3^{a_t(m)}\,l \pmod{2^b},
$$

an affine function of $l$ whose coefficient is odd. Let
$g(i)=z^{a(i)}$ on the residues modulo $2^b$. A quadruple
$(n_1,\ldots,n_4)$ is in the relation modulo $2^{t+b}$ exactly when
$m_1+m_2-m_3-m_4=\kappa2^t$ for an integer $\kappa$ and
$l_1+l_2-l_3-l_4\equiv-\kappa\pmod{2^b}$. For fixed $m_1,\ldots,m_4$
the total weight of the lifts is the weight of the $m_k$ times

$$
\Sigma=\sum_{l_1+l_2-l_3-l_4\equiv-\kappa}\ \prod_{k=1}^4g(\phi_{m_k}(l_k)) .
$$

Put $g_k=g\circ\phi_{m_k}$ and
$\hat g_k(\xi)=\sum_lg_k(l)e^{-2\pi i\xi l/2^b}$. Then

$$
\Sigma=2^{-b}\sum_\xi\hat g_1(\xi)\hat g_2(\xi)
\overline{\hat g_3(\xi)}\,\overline{\hat g_4(\xi)}\,e^{-2\pi i\xi\kappa/2^b}
\le\prod_{k=1}^4\Bigl(2^{-b}\sum_\xi|\hat g_k(\xi)|^4\Bigr)^{1/4}
$$

by Hölder's inequality. Since $\phi_{m_k}(l)=c_k+u_kl$ with $u_k$ odd,
$|\hat g_k(\xi)|=|\hat g(u_k^{-1}\xi)|$, and multiplication by a unit
permutes the frequencies. So each factor is
$2^{-b}\sum_\xi|\hat g(\xi)|^4=\sum_j(g*g)(j)^2=E_b(z)$, and
$\Sigma\le E_b(z)$. Summing over the quadruples $(m_k)$ in the relation
modulo $2^t$ gives the claim. $\blacksquare$

Clause (a) of L13531 is the case $b=1$, proved there by counting two
cosets.

**Corollary 1.1.** Let a word of $r$ letters be cut into at most $k$
stretches, the positions of each stretch having one weight $z_j\ge0$,
and let $r_j$ be the lengths. The weighted number of quadruples of
residues modulo $2^r$ in the relation is at most

$$
\prod_jE_{16}(z_j)^{\lfloor r_j/16\rfloor}(1+z_j)^{4(r_j\bmod16)}
\le2^{\,4\sum_jr_jF(z_j)+60\sum_jB(z_j)} .
$$

*Proof.* Go through the positions from the left: a complete block of
16 positions of one stretch costs $E_{16}(z_j)$ by (a), and each of
the at most 15 other positions of the stretch costs
$1+6z_j^2+z_j^4\le(1+z_j)^4$ by clause (a) of L13531. For the second
form, $E_{16}(z)=2^{64F(z)}$ and $F\ge0$. $\blacksquare$

## 2. The layout at a head

Fix $\eta=10^{-7}$ and put

$$
\rho=\frac1{6+8\eta},\qquad R=\lfloor\rho H\rfloor,\qquad
\gamma_0=(1+\eta)\rho .
$$

A *head* is an odd integer $x$ of $h$ bits with $H/2<h\le H$. For a
head put $q=h+\lceil(1+\eta)R\rceil$ and $M=2^{q-h}$. Its *nominal
pieces* are the four blocks of $R$ positions

$$
[h-3R,h-2R),\quad[h-2R,h-R),\quad[h-R,h),\quad[h,h+R)
$$

of its word of $q$ letters; $h-3R>0$ because $3R\le3\rho H<H/2$, and
$h+R\le q$.

**Drift and trims.** The *drift* of a word with $s$ letters and $a$
ones is $\alpha a-s$. For $i=1,2,3$ let $U_i\ge0$ be the largest drift
of a suffix of the nominal piece $i$, the empty suffix included, and
$g_i=\lceil U_i\rceil$. Then $g_i\le\lceil(\alpha-1)R\rceil<R$. The
*chunk* $i$ is the suffix of length $r_i=R-g_i$ of the nominal piece
$i$; the chunk 4 is the whole fourth nominal piece. A word of $r$
letters is *$g$-trimmed* when every suffix has drift at most $g$.

**Lemma 2.1.** A $g$-trimmed word $w$ of $r$ letters has
$0\le C(w)\le r\,2^{r+g-1}$. The chunk $i\le3$ is $g_i$-trimmed, so
its offset is at most $R\,2^{R-1}$.

*Proof.* The term of $C(w)$ at a one at the position $i$ is $2^i$
times 3 to the number $a'$ of ones of the suffix of length $r-i-1$,
and $\alpha a'\le r-i-1+g$. A suffix of the chunk is a suffix of the
nominal piece, of drift at most $U_i\le g_i$, and $r_i+g_i=R$.
$\blacksquare$

**Lemma 2.2 (the early condition).** Let $x$ be a head such that
$T^i(x)\ge2^{\lfloor H/2\rfloor}$ for every $0\le i\le h-2R$. Then the
number $a$ of ones among the first $h-2R$ letters of $x$ satisfies
$\alpha a\ge(1+4\eta)R-2$.

*Proof.* Put $t=h-2R$. By Lemma 1.1 of L13531,
$T^t(x)=x\,3^a2^{-t}\prod(1+1/(3x_i))$, the product over the odd
$x_i=T^i(x)$, $i<t$. Each factor is at most
$1+2^{-\lfloor H/2\rfloor}$ and there are at most $H$ of them, so the
product is below 2. With $x<2^h$:
$\lfloor H/2\rfloor\le\log_2T^t(x)<h+\alpha a-t+1$, so
$\alpha a>H/2-2R-2$. And $H/2=(3+4\eta)\rho H\ge(3+4\eta)R$.
$\blacksquare$

## 3. The words of the interval

Fix a head length $h$, real $z\ge1$ and $u\ge1$, and put
$t_u=\log_3u$. Suppose

$$
B(zu)-B(z)\le t_u,\qquad F(zu)-F(z)\le t_u,\qquad
0<x\le\min\bigl(4(B(z)-F(z)),\,4t_u\bigr). \tag{3.1}
$$

**Proposition 3.1.** There is $H_0$, not effective, and an absolute
$c_1$ such that for $H\ge H_0$ and every $H/2<h\le H$: the sum of
$z^{a(W)}$ over the words $W$ of $q$ letters with $n(W)\in[0,2^h)$
whose first $h-2R$ letters hold at least $((1+4\eta)R-2)/\alpha$ ones
is at most $H^{c_1}\,2^{\,qB(z)-xR}$.

*Proof.* **Classes.** Sort the words by: the number of ones of each of
the four chunks and of each of the stretches of the other positions
that the chunks and the nominal pieces bound; the numbers $g_1,g_2,g_3$;
and, for $i\le3$, the length $s_i$ of a suffix of the nominal piece $i$
whose drift is $U_i$. There are at most $H^{c}$ classes, and the
condition on the first $h-2R$ letters is a condition on the class.

**The witness.** In a class, the suffix of length $s_i$ of the nominal
piece $i$ has $a^*_i$ ones with
$\alpha a^*_i-s_i=U_i>g_i-1$, so

$$
1\le u^{a^*_i}\,2^{-t_us_i}\,2^{-t_u(g_i-1)} . \tag{3.2}
$$

Call the positions of these three suffixes *marked*. Give a word the
weight $\omega(W)$: the product, over its ones, of $zu$ at a marked
position and $z$ at another, times $2^{-t_u}$ for every marked
position. By (3.2), in the class

$$
z^{a(W)}\le2^{-t_u(g_1+g_2+g_3-3)}\,\omega(W) .
$$

**A product set.** The right side is nonnegative on every word. Sum it
over the larger set of the words with $n(W)\in[0,2^h)$, the numbers of
ones of the class, the chunk $i\le3$ a $g_i$-trimmed word, and the
other letters free. This set is a product: a set $\mathcal E$ of
fillings of the positions outside the chunks, and sets
$\mathcal W_1,\ldots,\mathcal W_4$ of chunk words, each with its
number of ones. The weight is a product over the positions.

**Bins.** Fix the filling. As in the proof of Proposition 5.2 of
L13531: for the chunk $l=[s,t)$ put $P=2^{q-s}$ and $D=3^{a_t}$, which
the class fixes, and $x_l(w)=(-D^{-1}C(w)\bmod P)/P$; by (1.1) there,
$n(W)/2^q\equiv x_1+\cdots+x_4+\theta\pmod1$, and $n(W)\in[0,2^h)$ puts
$j_1+\cdots+j_4$, $j_l=\lfloor Mx_l\rfloor$, in at most 6 residues
modulo $M$. With $F_l(j)$ the sum of the weights of the chunk words of
$\mathcal W_l$ with $j_l=j$, Lemma 2.2 of L13531 bounds the weighted
number of $(w_1,\ldots,w_4)$ by $6\prod_l\mathrm{En}(F_l)^{1/4}$.

**The chunks 1 to 3.** Take four words of $\mathcal W_l$ with
$j_1+j_2\equiv j_3+j_4\pmod M$ and
$w'=C(w_1)+C(w_2)-C(w_3)-C(w_4)$. Then
$\|D^{-1}w'/P\|\le2/M$, and $|w'|\le R\,2^R$ by Lemma 2.1. Here
$\log_2M\ge(1+\eta)R$; $P\ge M$, since the chunk starts before $h$;
and $\log_2D\ge(1+4\eta)R-2$, since the chunk ends at or after
$h-2R$. So $|w'|\le2^{-cH}\min(P,D,M)$ with $c=\eta\rho/2$, for large
$H$, and $PD\le6^q\le2^{4H}$. Lemma 4.1 of L13531 with $X=2^H$ gives
$w'=0$, and Corollary 2.1 there turns it into the relation of the
residues modulo $2^{r_l}$.

**The chunk 4.** It starts at $h$, so $P=M$ and $Mx_4(w)$ is the
integer $-D^{-1}C(w)\bmod M$: the bin is exact. A relation of the bins
gives $C(w_1)+C(w_2)\equiv C(w_3)+C(w_4)\pmod M$. Since $2^R$ divides
$M$ and the four words have one number of ones, the residues are in
the relation modulo $2^R$. No bound on the offsets and no use of Lemma
4.1 is needed here.

**The cost.** So $\mathrm{En}(F_l)$ is at most the weighted number of
quadruples of residues modulo $2^{r_l}$ in the relation. The marked
suffix and the chunk are both suffixes of the nominal piece, so the
chunk has at most two stretches of constant weight. By Corollary 1.1,
counting the factor $2^{-t_u}$ of each marked position, the fourth
root of the energy of a chunk is at most 2 to the sum over its
positions of $F(z)$, or $F(zu)-t_u$ at a marked position, plus a
bounded number. The fillings cost $B(z)$ for each position, or
$B(zu)-t_u$ at a marked one. By (3.1) a marked position costs no more
than an unmarked one. So the sum over the product set of $\omega$ is
at most

$$
6\cdot2^{\,B(z)(q-r_1-r_2-r_3-R)+F(z)(r_1+r_2+r_3+R)+c_2} ,
$$

and with the factor $2^{-t_u(g_1+g_2+g_3-3)}$, $r_i=R-g_i$ and (3.1):

$$
qB(z)-\sum_{i\le3}\bigl[(B-F)(R-g_i)+t_ug_i\bigr]-(B-F)R+c_3
\le qB(z)-xR+c_3 .
$$

Summing over the classes gives the proposition. $\blacksquare$

## 4. Failing heads

Fix a row: $z,u,x$ with (3.1), and real $a,b'$ with

$$
a\ge\frac{B(z)-1}{\log_2z},\qquad
b'\ge\frac{\sigma+\gamma_0B(z)-\rho x}{\log_2z},\qquad
\sigma=\frac{3072303}{10^8} . \tag{4.1}
$$

A head $x$ of $h$ bits *fails* at this row when more than
$(a\,h/H+b')H$ of its first $q$ letters are ones.

**Corollary 4.1.** For $H\ge H_0$ the heads of $h$ bits that fail at a
row and satisfy the hypothesis of Lemma 2.2 number at most
$H^{c_1}2^{\,h-\sigma H+3}$.

*Proof.* Each integer of $[0,2^h)$ is $n(W)$ for exactly one word of
$q$ letters. By Lemma 2.2 the word of such a head is counted in
Proposition 3.1, and it has more than $(av+b')H$ ones, $v=h/H$. Since
$z\ge1$ their number is at most
$z^{-(av+b')H}H^{c_1}2^{qB(z)-xR}$. With $q\le h+\gamma_0H+1$,
$R\ge\rho H-1$ and (4.1) the exponent is at most
$[(v+\gamma_0)B-\rho x-(B-1)v-\sigma-\gamma_0B+\rho x]H+B+x
=h-\sigma H+B+x$. $\blacksquare$

## 5. The two rows

| Stages | $z$ | $u$ | $x$ | $a$ | $b'$ |
|---|---:|---:|---:|---:|---:|
| 1 | $1.468$ | $1.315973033$ | $0.9997206236$ | $0.547695795835$ | $0.146838285551$ |
| 2 to 33 | $1.480$ | $1.315963991$ | $0.9996956067$ | $0.548694607861$ | $0.145858455647$ |

Both rows satisfy (3.1) and (4.1). The polynomial $E_{16}$ is computed
exactly, and the evidence checks the inequalities in ball arithmetic:
$4(B-F)=0.99972062368\ldots$ and $0.99969560672\ldots$; the four
differences $B(zu)-B(z)-t_u$ and $F(zu)-F(z)-t_u$ are negative, the
nearest to 0 being $-0.0000857\ldots$.

## 6. The clock and the first failing head

Let $x$ be counted by $N(H)$. Define heads $x_1,x_2,\ldots$: $x_1=x$;
if $x_k$ does not fail at the row of the stage $k$, then $x_{k+1}$ is
the least odd term of the orbit of $x$ up to the first odd term at or
after the time $q$ of $x_k$. Each head is the least odd term so far.
Define rationals $V_1=1$, $C_1=0$ and, with the row of the stage $k$
and the upper bounds $\alpha<1.584962500722$,
$\gamma_0>0.166666661111$,

$$
A_k=aV_k+b',\qquad C_{k+1}=C_k+A_k,\qquad
V_{k+1}=1.584962500722\,A_k-0.166666661111 .
$$

In exact rationals, $V_{34}<0.499997826$, $C_{34}<15.880346082$, and
$C_k+V_k-0.333333288888<16$ for every $k\le33$, where
$0.333333288888<2\rho$.

**Lemma 6.1.** For $H$ large and every stage $k\le34$ that is reached:
$b(x_k)\le V_kH+32$, and $x_k$ is the odd term $y_p$ of $x$ with
$p\le C_kH+19k$.

*Proof.* By induction; at $k=1$ both hold. Let the stage $k$ be
reached and $x_k$ not fail, with $h=b(x_k)\le V_kH+32$. Its first $q$
letters hold at most $ah+b'H\le A_kH+32a$ ones, as $a>0$. So the first
odd term at or after the time $q$ is $y_{p'}$ with
$p'\le p+A_kH+32a+1\le C_{k+1}H+19(k+1)$, because $32a<18$. Since
$C_{34}<15.89$, the odd terms up to $y_{p'}$ are among the first $16H$
of $x$, so they are at least $2^{\lfloor H/2\rfloor}$, and an even
term is larger than the next odd one. As in Lemma 2.2,
$\log_2T^q(x_k)<h+\alpha a_q-q+1$; and $q\ge h+\gamma_0H-2$. So
$y_{p'}\le T^q(x_k)$ has at most
$(\alpha A_k-\gamma_0)H+32\alpha a+4$ bits, and $x_{k+1}$ no more.
Here $\alpha a<0.87$, so $32\alpha a+4<32$; and the rational recursion
rounds $\alpha$ up and $\gamma_0$ down. $\blacksquare$

**Lemma 6.2.** For $H$ large, some head $x_k$, $k\le33$, has more
than $H/2$ bits, satisfies the hypothesis of Lemma 2.2, and fails at
the row of its stage.

*Proof.* A head with at most $H/2$ bits is below
$2^{\lfloor H/2\rfloor}$, and it is one of the first $16H$ odd terms
by Lemma 6.1: impossible. So every head reached has more than $H/2$
bits. If the stage $k$ is reached, the first $h-2R$ steps of $x_k$
read at most $h-2R\le(V_k-2\rho)H+34$ odd terms, and
$C_k+V_k-2\rho<15.63$; so these terms, and the odd term after them,
are among the first $16H$, every term up to the time $h-2R$ is at
least $2^{\lfloor H/2\rfloor}$, and the hypothesis of Lemma 2.2 holds.
If no head failed, the stage 34 would be reached with
$b(x_{34})\le V_{34}H+32<H/2$. $\blacksquare$

## 7. The count

**Proof of (b).** Let $H$ be large and $x$ counted by $N(H)$. By
Lemma 6.2 it has a first failing head $w=x_k$, of $h>H/2$ bits, which
is the odd term $y_p$ of $x$ with $p<16H$, and $y_i\ge w\ge2^{h-1}$
for $i<p$. By clause (a) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
with $M=2^{h-1}$, where $16H\le M$ for large $H$, at most
$2+2^{H-h}p$ odd starts of $H$ bits reach $w$ at the clock $p$ above
$M$. By Corollary 4.1 there are at most $H^{c_1}2^{h-\sigma H+3}$
values of $w$ for each $k$ and $h$. Summing over $p<16H$, $h\le H$
and $k\le33$:

$$
N(H)\le33\cdot H\cdot H^{c_1}2^{h-\sigma H+3}\cdot
\bigl(32H+128H^2\,2^{H-h}\bigr)\le C\,H^{c_1+3}\,2^{(1-\sigma)H} ,
$$

and $1-\sigma=96927697/10^8$. The finitely many $H$ below the
threshold are covered by enlarging $C$; the threshold comes from Lemma
4.1 of L13531 and is not effective. $\blacksquare$

## 8. What was checked by program

The [[theory/spine_potential/L13532_block_energy_half_floor/evidence/_index|evidence]]
computes the polynomial $E_{16}$ exactly by two methods that agree,
one in integers by counting pairs and one by transforms of indicator
functions rounded to integers; checks clause (a) in exact rationals at
small sizes, with one weight and with a prefix of other weights; Lemma
2.1 on every word of at most 12 letters; the exact bin of the fourth
chunk in a small case; the inequalities (3.1) and (4.1) for the two
rows in ball arithmetic; and the clock of section 6 in fractions, with
the constants of Lemma 6.1. The rows and the figures of the clock
agree to the last digit with those of the reading named on the card.

## 9. What the argument uses, and what it does not give

**Uses.** From the proof of L13531: Lemmas 1.1 to 1.3, clause (a),
Corollary 2.1, Lemma 2.2, Lemma 4.1 and the bins of the proof of
Proposition 5.2. Clause (A) of L118, through Lemma 1.2 there. Clause
(a) of L13528, once. The Subspace theorem, through Lemma 4.1, for the
chunks 1 to 3.

**Does not give.**

- **Nothing at any explicit size.** $H_0$ comes from Lemma 4.1 and is
  not effective; and the margin $\eta R$ of the separation, with
  $\eta=10^{-7}$, is positive only from about $10^9$ bits.
- **No start is excluded.** The clause bounds a number of starts.
- **Nothing below the ceiling of the calculation.** Bounding the words
  of the interval by separate fourth moments of disjoint chunks cannot
  give an exponent below $(1+2E)/3=0.966637\ldots$, with
  $E=H_2(1/\alpha)$; the card gives the outline. The two rows reach
  $0.96927697$.
- **No other floor.** The layout is for the half floor: the early
  condition uses $H/2=(3+4\eta)\rho H$.
