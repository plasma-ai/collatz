---
name: theory/spine_potential/L13533_joint_projection_half_floor/_proof
desc: |
  Proof of the claim: the separation of several pieces at once; two
  groups of pieces and the bound of their pairs by projections; the
  moments of a block and their lifting; regular blocks, the selection
  and the local estimate; the dual form and what the program
  certifies; the clock and the first failing head; the count; the two
  bounds at a fixed tilt; the programs; and what the argument uses.
tags: []
sources: []
created: 2026-12-01T21:51:45Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13533_joint_projection_half_floor/_proof

[[theory/spine_potential/L13533_joint_projection_half_floor/_index|..]]

This page holds the argument for
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]].
It is author-recorded. Section 1 proves clause (a) from the Subspace
theorem, and the size from which it holds is not effective. Section 3
is elementary and proves clause (b). Sections 2, 4 and 5 prove clause
(c). Sections 6 and 7 prove clause (d), and section 8 clause (e); both
rest on a finite computation that the evidence repeats.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on all integers,
and $\alpha=\log_2 3$. For an integer $n$ and $q\ge0$, $a_q(n)$ is the
number of odd terms among $n,T(n),\ldots,T^{q-1}(n)$. For an odd
$x\ge1$, $y_0=x,y_1,\ldots$ are the odd terms of its orbit in order. An
odd start of $H$ bits is an odd $x$ with $2^{H-1}\le x<2^H$, and

$$
N(H)=\#\{x\text{ odd of }H\text{ bits}:\ y_i\ge2^{\lfloor H/2\rfloor}
\ \text{for every }0\le i<16H\},
$$

the count of
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]]
and
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532]].
Words, the numbers $a_i(w)$ and $a(w)$, the offset $C(w)$ and the
residue $n(w)$ of a word are as on
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_proof|the proof page of L13531]];
its Lemmas 1.1 to 1.3 are used below under those names. $H_2$ is the
binary entropy, and $\|\cdot\|$ is the distance to the nearest integer.

**Moments.** For integers $b\ge1$ and $k\ge1$ and real $z\ge0$,

$$
A_{k,b}(z)=\sum_{d}\Bigl(\sum_{x}z^{\,a(x)+a(x+d)}\Bigr)^{k},
\qquad F_{k,b}(z)=\frac{\log_2A_{k,b}(z)}{2kb},
$$

the sums over the residues modulo $2^b$, with $a(x)$ the number of ones
of the word of $x$ of length $b$. $A_{k,b}$ is a polynomial of degree
$2bk$ with nonnegative integer coefficients of sum $2^{b(k+1)}$;
$A_{1,b}(z)=(1+z)^{2b}$, and $A_{2,b}$ is the energy $E_b$ of L13532.
The term $d=0$ is at least $\max(1,z^{2b})^k$, so

$$
F_{k,b}(z)\ge\max(0,\log_2z). \tag{0.1}
$$

**The functions of a density.** Fix a block length $b\ge1$, a finite
set $\mathcal Z$ of positive reals, the *menu*, and a finite set
$\mathcal K$ of *orders*: integers $k\ge2$, with $1$ and $\infty$
always added. For $0\le p\le1$:

$$
c(p)=\max(1,\alpha p),\qquad\omega(p)=\min(1,2\alpha p),
$$

$$
S_1=H_2,\qquad S_\infty=\tfrac12H_2,\qquad
S_k(p)=\min\Bigl(\Bigl\{\frac{k+1}{2k}H_2(p)\Bigr\}\cup
\bigl\{F_{k,b}(z)-p\log_2z:\ z\in\mathcal Z\bigr\}\Bigr),
$$

$$
V_k(p)=(1-\omega(p))H_2(p)+\omega(p)S_k(p),\qquad
W_k(p)=c(p)\,\omega(p)\,(1-1/k),
$$

with $1/\infty=0$. By (0.1), $0\le S_k\le H_2\le1$, so $0\le V_k\le1$;
and $W_1=0$. Note $c(p)\omega(p)\le\min(\alpha,2\alpha p)$. Since
$A_{k,b}(1)=2^{b(k+1)}$ gives $F_{k,b}(1)-p\log_2 1=(k+1)/(2k)\ge\frac{k+1}{2k}H_2(p)$,
adjoining the harmless tilt $1$ to $\mathcal Z$ leaves $S_k(p)$ unchanged
(including when $\mathcal Z$ is empty).

**Profiles.** A *profile* $\pi$ is a finite list of pairs $(m_i,p_i)$
with $m_i>0$, $\sum m_i=1$ and $0\le p_i\le1$; its *mean* is
$\sum m_ip_i$. For a *budget* $g>0$ its *value* is

$$
V_g(\pi)=\min\Bigl\{\sum_{i,k}m_i\lambda_{ik}V_k(p_i):\
\lambda_{ik}\ge0,\ \sum_k\lambda_{ik}=1,\
\sum_{i,k}m_i\lambda_{ik}W_k(p_i)\le g\Bigr\} ,
$$

the minimum over the arrays $\lambda$ indexed by the pairs and the
orders. The array with $\lambda_{i1}=1$ is allowed, so
$0\le V_g\le1$. For real $L>1$ put $g_L=2(1-1/L)$ and

$$
R_L(p_0)=\sup_{\text{mean}(\pi)\ge p_0}V_{g_L}(\pi),\qquad
R_L^z=\sup_{\pi}\bigl[V_{g_L}(\pi)+\text{mean}(\pi)\log_2z\bigr].
$$

**The theorem.**

- **(a)** Let $d\ge1$ be an integer and $C,c>0$ real. There
  is $X_1=X_1(d,C,c)$ such that the following holds for every real
  $X\ge X_1$. Let $q\ge1$ and $0\le s_1<\cdots<s_d<s_{d+1}=q$ be
  integers, let $0=e_0\le e_1\le\cdots\le e_d$ be integers with
  $2^q3^{e_d}\le X^C$, let $M\ge1$ be real, and let $Y_1,\ldots,Y_d\ge1$
  be real with

  $$
  \prod_jY_j\le X^{-c}M,\qquad
  Y_j\le X^{-c}\min\bigl(2^{\,s_{j+1}-s_j},\,3^{\,e_j-e_{j-1}}\bigr)
  \quad(1\le j\le d). \tag{0.2}
  $$

  If integers $w_1,\ldots,w_d$ with $|w_j|\le Y_j$ satisfy
  $\bigl\|\sum_jD_j'w_j/2^{\,q-s_j}\bigr\|\le2/M$, where $D_j'$ is an
  inverse of $3^{e_j}$ modulo $2^{\,q-s_j}$, then every $w_j$ is 0.
  $X_1$ is not effective.

- **(b)** Let $t\ge0$, $b\ge1$ and $k\ge1$. Give the positions
  $0,\ldots,t-1$ real weights $z_0,\ldots,z_{t-1}\ge0$ and each of the
  positions $t,\ldots,t+b-1$ one weight $z\ge0$, and give a residue
  the product $G$ of the weights of the ones of its word. Then
  $\sum_d(\sum_xG(x)G(x+d))^k$ over the residues modulo $2^{t+b}$ is at
  most $A_{k,b}(z)$ times the same sum modulo $2^t$ for the first $t$
  positions. In particular $A_{k,b+c}(z)\le A_{k,b}(z)A_{k,c}(z)$.
- **(c)** For every $b$, $\mathcal Z$, $\mathcal K$, real $L>1$ and
  $e>0$ there is $h_0$, not effective, such that for every $h\ge h_0$,
  with $q=\lfloor Lh\rfloor$, and every set $I$ of $2^h$ consecutive
  integers: for every $0\le p_0\le1$ at most $2^{q(R_L(p_0)+e)}$
  integers $n\in I$ have $a_q(n)\ge p_0q$; and for every real $z>0$,
  $\sum_{n\in I}z^{a_q(n)}\le2^{q(R_L^z+e)}$.
- **(d)** $N(H)\le C\,H^{c}\,2^{(9654/10^4)H}$ for every $H\ge1$, with
  absolute constants $C$ and $c$. The constant $C$ is not effective.
- **(e)** For $(L,\epsilon)=(133/100,\,9701/10^6)$ and
  $(181/100,\,69494/10^6)$ there is a constant $C$, not effective,
  such that for every $h\ge1$, with $q=\lfloor Lh\rfloor$, and every
  set $I$ of $2^h$ consecutive integers,
  $\sum_{n\in I}(8/5)^{a_q(n)}\le C\,2^{\epsilon h}\,2^h(13/10)^q$.

Clauses (d) and (e) use (c) with $b=8$, the orders
$2,3,4,5,6,8,10,12,16,24$, and the menu of the 329 tilts $t/128$ for
$64\le t\le384$ and $1/8,1/4,3/8,4,6,8,12,16$. These are *the
parameters of the certificate*.

## 1. The separation of several pieces

**The published theorem.**
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem, as the library holds it from Corvaja and Zannier's paper of 2005]],
is stated in section 4 of the proof page of L13531. It is used here
with $r=d+1$ variables and the places $\infty$, 2 and 3.

**Proof of (a).** By induction on $d$; for $d=0$ there is nothing to
prove, and $X_1(d,\cdot)$ is taken at least $X_1(d-1,\cdot)$. Put
$P=2^{q-s_1}$, $D=3^{e_d}$, $R_j=2^{s_j-s_1}$ and
$K_j=3^{e_d-e_j}$, so that $R_1=1$, $K_d=1$ and
$2^{q-s_j}=P/R_j$. Then $\sum_jD_j'w_j/2^{q-s_j}=P^{-1}\sum_jR_jD_j'w_j$.
Let $u$ be the integer with $u\equiv\sum_jR_jD_j'w_j\pmod P$ and
$|u|\le P/2$; the hypothesis is $|u|\le2P/M$. Since
$D\,D_j'\equiv K_j\pmod{P/R_j}$,

$$
Du=Pv+\sum_{j\le d}K_jR_jw_j \tag{1.1}
$$

for an integer $v$. Consider the integer vector

$$
\mathbf x=(x_0,x_1,x_2,\ldots,x_d)=
\bigl(Du,\ Pv,\ K_1R_1w_1,\ \ldots,\ K_{d-1}R_{d-1}w_{d-1}\bigr),
$$

and the form $y=x_0-x_1-\cdots-x_d$, whose value is $R_dw_d$ by (1.1).
Take the forms $x_0,x_2,\ldots,x_d,y$ at infinity, the forms
$x_1,x_2,\ldots,x_d,y$ at 2, and the coordinates $x_0,\ldots,x_d$ at 3.
Each list has $d+1$ independent forms. At infinity the product of the
values is $D|u|\prod_{j\le d}K_jR_j|w_j|$. At 2 it is at most
$1/(P\prod_jR_j)$, since $P\mid x_1$ and $R_j$ divides $K_jR_jw_j$. At
3 it is at most $1/(D\prod_jK_j)$, since $D\mid x_0$ and $K_j$ divides
$K_jR_jw_j$. So the product over the three places is at most

$$
\frac{|u|}{P}\prod_j|w_j|\le\frac2M\prod_jY_j\le2X^{-c}.
$$

By (0.2), $R_jY_j\le2^{s_{j+1}-s_1}\le P$ and $K_j\le D$, so every
coordinate is at most $(d+1)DP\le(d+1)X^C$ in absolute value. For
large $X$ the vector therefore satisfies the inequality of the theorem
with $\delta=c/(2C)$. So $\mathbf x$ is 0 or lies in one of finitely
many proper rational subspaces, which depend only on $d$ and $\delta$:
the forms do not depend on $q$, the $s_j$ or the $e_j$. Each subspace
lies in a hyperplane $\sum_{i\le d}\beta_ix_i=0$ with integers $\beta_i$
not all 0; let $\beta^*$ bound their absolute values over the finite
list, and let $X^c>\beta^*$. In each case some $w_j$ vanishes:

- **$\mathbf x=0$.** Then $w_j=0$ for $j<d$, and $y=0$ gives $w_d=0$.
- **$\beta_1\ne0$.** Replace $x_1$ by $Du-\sum_jK_jR_jw_j$ and reduce
  modulo $3^{e_d-e_{d-1}}$, which divides $D$ and $K_j$ for $j<d$:
  $\beta_1R_dw_d\equiv0$. As $R_d$ is a power of 2 and
  $|\beta_1w_d|\le\beta^*X^{-c}3^{e_d-e_{d-1}}$ is smaller than the
  modulus, $w_d=0$.
- **$\beta_1=0$ and $\beta_{j+1}\ne0$ for some $1\le j<d$.** Take the
  largest such $j$. The relation is
  $\beta_0Du+\sum_{i\le j}\beta_{i+1}K_iR_iw_i=0$. Divide by $K_j$ and
  reduce modulo $3^{e_j-e_{j-1}}$, which divides $D/K_j=3^{e_j}$ and
  $K_i/K_j$ for $i<j$: $\beta_{j+1}R_jw_j\equiv0$, and $w_j=0$ as
  before.
- **Only $\beta_0\ne0$.** Then $u=0$, and (1.1) reduced modulo
  $2^{s_2-s_1}$, which divides $P$ and $R_j$ for $j\ge2$, gives
  $K_1w_1\equiv0$. As $K_1$ is odd and
  $|w_1|\le X^{-c}2^{s_2-s_1}$, $w_1=0$.

Remove the piece $j$ with $w_j=0$. The remaining $d-1$ pieces satisfy
(0.2) with the same $X$, $c$ and $M$: the differences
$s_{j+1}-s_j$ and $e_j-e_{j-1}$ between neighbours do not decrease, the
product of the $Y_j$ does not increase because each is at least 1, and
the sum of the hypothesis is unchanged. By induction every $w_j$ is 0.
The list of subspaces is not computable from the theorem, so $X_1$ is
not effective. $\blacksquare$

For $d=1$ this is Lemma 4.1 of the proof of L13531, with the constant
2 in place of 4 and the same proof.

## 2. Two groups of pieces and their projections

Fix $q\ge h\ge1$, $M=2^{q-h}$ and a set $I$ of $2^h$ consecutive
integers. By Lemma 1.2 of L13531 each $n\in I$ is $n(W)$ modulo $2^q$
for one word $W$ of $q$ letters, distinct $n$ have distinct words, and
the numbers $n(W)/2^q$ modulo 1 of these words lie in an arc of length
$1/M$ of the circle.

**The data.** Cut $[0,q)$ into intervals, and call some of them
*pieces*, each in one of two *groups*; the other intervals are the
*exterior*. Prescribe the number of ones of each interval, and for each
piece $j=[s_j,t_j)$ a set $\mathcal W_j$ of words of $t_j-s_j$ letters
with the prescribed number of ones and with
$0\le C(w)\le Y_j^\circ$ for a real $Y_j^\circ\ge1$. Let $e_j$ be the
prescribed number of ones before $t_j$, and
$\phi_j(c)=-3^{-e_j}c/2^{q-s_j}$ modulo 1 for an integer $c$. Fix the
letters of the exterior. By (1.1) of L13531, for the words $W$ with
these letters and a word $w_j\in\mathcal W_j$ on each piece,

$$
\frac{n(W)}{2^q}\equiv\theta+\Phi_1+\Phi_2\pmod1,\qquad
\Phi_i=\sum_{j\text{ in the group }i}\phi_j(C(w_j)), \tag{2.1}
$$

where $\theta$ depends only on the exterior.

**Pairs.** For a piece $j$ and an integer $x$ let $c_j(x)$ be the
number of pairs $(w,w')\in\mathcal W_j^2$ with $C(w)-C(w')=x$, and for a
group $G$ let

$$
\mathcal R_G=\Bigl\{(x_j)_{j\in G}:\ |x_j|\le Y_j^\circ,\
\bigl\|\textstyle\sum_{j\in G}\phi_j(x_j)\bigr\|<1/M\Bigr\}.
$$

Fix also reals $X$, $C$ and $c>0$ with $2^q3^q\le X^C$. Call a set
$B\subset G$ *admissible* when the pieces of $G\setminus B$, in the
order of time and $d$ in number, satisfy (0.2) with the bounds
$Y_j=2Y_j^\circ$ and this $M$, and $X\ge X_1(d,C,c)$; here
$s_{d+1}=q$ and $e_0=0$ as in clause (a).

**Lemma 2.1 (projections).** Let $\nu$ be a probability measure on
admissible subsets of $G$ and $f_j=\nu\{B:j\in B\}$. Then

$$
\sum_{x\in\mathcal R_G}\ \prod_{j\in G}c_j(x_j)\le
\prod_{j\in G}\|c_j\|_{1/f_j},
$$

where $\|c\|_\kappa=(\sum_xc(x)^\kappa)^{1/\kappa}$ and
$\|c\|_\infty=\max c$, used when $f_j=0$.

*Proof.* For an admissible $B$ the map $x\mapsto(x_j)_{j\in B}$ is
injective on $\mathcal R_G$: if $x,x'\in\mathcal R_G$ agree on $B$, the
integers $w_j=x_j-x_j'$, $j\in G\setminus B$, have
$|w_j|\le2Y_j^\circ$ and $\|\sum\phi_j(w_j)\|<2/M$, so they vanish by
clause (a). For $x\in\mathcal R_G$, since
$\sum_{B\ni j}\nu(B)=f_j$,

$$
\prod_{j\in G}c_j(x_j)\le\prod_{f_j=0}\|c_j\|_\infty\cdot
\prod_B\Bigl[\prod_{j\in B}c_j(x_j)^{1/f_j}\Bigr]^{\nu(B)} .
$$

Sum over $\mathcal R_G$ and apply Hölder's inequality with the
exponents $1/\nu(B)$, whose inverses add up to 1. By the injectivity,
$\sum_{x\in\mathcal R_G}\prod_{j\in B}c_j(x_j)^{1/f_j}\le
\prod_{j\in B}\sum_xc_j(x)^{1/f_j}$. The exponent of
$\sum_xc_j(x)^{1/f_j}$ in the result is $\sum_{B\ni j}\nu(B)=f_j$.
$\blacksquare$

**Lemma 2.2 (two groups).** If each group has a measure as in Lemma
2.1, with frequencies $f_j$, then for each filling of the exterior the
number of choices of the $w_j\in\mathcal W_j$ with $n(W)\in I$ is at
most $4\prod_j\|c_j\|_{1/f_j}^{1/2}$, the product over all pieces.

*Proof.* Let $N_i(\beta)$ be the number of choices of the words of the
group $i$ with $\lfloor M\Phi_i\rfloor=\beta$, for
$0\le\beta<M$, with $\Phi_i$ taken in $[0,1)$. If
$\Phi_i\in[\beta_i/M,(\beta_i+1)/M)$ and (2.1) lies in the arc, then
$(\beta_1+\beta_2)/M$ lies modulo 1 in an interval of length $3/M$, so
$\beta_1+\beta_2$ is one of at most 4 residues modulo $M$. By the
Cauchy-Schwarz inequality the number of choices is at most
$4(E_1E_2)^{1/2}$ with $E_i=\sum_\beta N_i(\beta)^2$. Two choices of
the group $i$ with the same $\beta$ give $x_j=C(w_j)-C(w_j')$ with
$(x_j)\in\mathcal R_{G_i}$. So
$E_i\le\sum_{x\in\mathcal R_{G_i}}\prod_jc_j(x_j)$, and Lemma 2.1
applies. $\blacksquare$

## 3. The moments of a block

**Proof of (b).** Write $A_k[G]=\sum_d(\sum_xG(x)G(x+d))^k$ for a
nonnegative function on the residues modulo a power of 2. Let $g_t$ be
the weight of the first $t$ positions, on the residues modulo $2^t$,
and $g(u)=z^{a(u)}$ on the residues modulo $2^b$. Write a residue
modulo $2^{t+b}$ as $x=m+2^tu$ with $0\le m<2^t$. By Lemma 1.2 of
L13531 the first $t$ letters of $x$ are those of $m$, and the next $b$
are the word of the residue $T^t(m)+3^{a_t(m)}u$ modulo $2^b$: so
$G(x)=g_t(m)\,g(\lambda_mu+\mu_m)$ with $\lambda_m$ odd.

Expand the $k$-th power: $A_k[G]$ is the sum over $d$ and
$x_1,\ldots,x_k$ of $\prod_iG(x_i)G(x_i+d)$. Write $d=e+2^tv$ and
$x_i=m_i+2^tu_i$ with $0\le e,m_i<2^t$, and
$m_i+e=m_i'+2^t\epsilon_i$ with $0\le m_i'<2^t$ and
$\epsilon_i\in\{0,1\}$. Then $x_i+d=m_i'+2^t(u_i+v+\epsilon_i)$, and
for fixed $e$ and $m_1,\ldots,m_k$ the sum over $v$ and the $u_i$ is
$\prod_ig_t(m_i)g_t(m_i')$ times

$$
\Sigma=\sum_v\prod_{i=1}^k\Gamma_i(v),\qquad
\Gamma_i(v)=\sum_u\gamma_i(u)\gamma_i'(u+v),
$$

with $\gamma_i(u)=g(\lambda_{m_i}u+\mu_{m_i})$ and
$\gamma_i'(u)=g(\lambda_{m_i'}(u+\epsilon_i)+\mu_{m_i'})$. By Hölder's
inequality $\Sigma\le\prod_i(\sum_v\Gamma_i(v)^k)^{1/k}$.

*For nonnegative $\gamma,\gamma'$ on the residues modulo $2^b$,
$\sum_v(\sum_u\gamma(u)\gamma'(u+v))^k\le(A_k[\gamma]A_k[\gamma'])^{1/2}$.*
Indeed the left side is the sum over $v$ and $u_1,\ldots,u_k$ of
$\prod_l\gamma(u_l)\gamma'(u_l+v)$. Put $u_l=y+o_l$ with $o_1=0$ and
$y'=y+v$: it is $\sum_os(o)s'(o)$ over
$o=(o_2,\ldots,o_k)$, with $s(o)=\sum_y\prod_l\gamma(y+o_l)$ and $s'$
the same for $\gamma'$. By the Cauchy-Schwarz inequality it is at most
$(\sum_os(o)^2)^{1/2}(\sum_os'(o)^2)^{1/2}$, and the same change of
variables read backwards gives $\sum_os(o)^2=A_k[\gamma]$.

A change of variable $u\mapsto\lambda u+\mu$ with $\lambda$ odd
permutes the residues and multiplies the differences by $\lambda$, so
$A_k[\gamma_i]=A_k[\gamma_i']=A_k[g]=A_{k,b}(z)$. Hence
$\Sigma\le A_{k,b}(z)$, and the sum over $e$ and the $m_i$ of
$\prod_ig_t(m_i)g_t(m_i')$ is $A_k[g_t]$. $\blacksquare$

For $k=2$ this is clause (a) of L13532.

**Corollary 3.1 (the pairs of a piece).** Let $\mathcal W$ be a set of
words of $u$ letters with $a$ ones each, and $c(x)$ the number of
pairs in $\mathcal W^2$ with $C(w)-C(w')=x$. For every order $k$ and
every $z>0$,

$$
\|c\|_k^{1/2}\le(1+z)^{b}\,2^{\,uF_{k,b}(z)-a\log_2z}
\quad(2\le k<\infty),\qquad
\|c\|_k^{1/2}\le|\mathcal W|^{(k+1)/(2k)}\le2^{\,u\frac{k+1}{2k}H_2(a/u)}
\quad(1\le k\le\infty).
$$

So $\|c\|_k^{1/2}\le(1+z^*)^b\,2^{\,uS_k(a/u)}$ for every order of
$\mathcal K$, with $z^*=\max(\{1\}\cup\mathcal Z)$.

*Proof.* With one number of ones, $n(w)\equiv-3^{-a}C(w)$ modulo $2^u$
is injective on the words. So $c(x)\le|\mathcal W|$, and
$\sum_xc(x)^k\le|\mathcal W|^{k-1}\sum_xc(x)=|\mathcal W|^{k+1}$;
$|\mathcal W|\le2^{uH_2(a/u)}$. For the first bound, group the $x$ by
the residue $\delta\equiv3^{-a}x$ modulo $2^u$: since $k\ge1$,
$\sum_xc(x)^k\le\sum_\delta(\sum_{x\mapsto\delta}c(x))^k$, and the inner
sum is the number of pairs of $\mathcal W$ with
$n(w')-n(w)\equiv\delta$, at most
$z^{-2a}\sum_nz^{a(n)+a(n+\delta)}$ over the residues modulo $2^u$. So
$\sum_xc(x)^k\le z^{-2ak}A_{k,u}(z)$. By (b), with $u=bm+u'$ and
$u'<b$: $A_{k,u}\le A_{k,b}^{\,m}A_{k,1}^{\,u'}$ and
$A_{k,1}(z)=(1+z^2)^k+(2z)^k\le(1+z)^{2k}$; and $F_{k,b}\ge0$.
$\blacksquare$

## 4. Regular blocks and the local estimate

Fix $b$, $\mathcal Z$, $\mathcal K$, real $L>1$ and $0<e<1$; write
$g=g_L$. Let $\Lambda=1+\max_{z\in\mathcal Z\cup\{1\}}|\log_2z|$ and
$K_\Sigma=1+\sum_{k\in\mathcal K,\,k<\infty}k$, and let
$\eta(x)=H_2(\min(x,\tfrac12))$, so that
$|H_2(p)-H_2(p')|\le\eta(|p-p'|)$. Every $S_k$ is a minimum of
functions with $|f(p)-f(p')|\le\Lambda|p-p'|+\eta(|p-p'|)$, and so has
that property.

**The constants.** Choose, in this order and depending only on the
data just fixed: $t$ with $0<t\le1/4$; $\delta$ with
$0<\delta\le\min(t^2,t/18)$; an even integer $P_0\ge10$; an integer
$D\ge4P_0/\delta$; and $N=\lceil8/(e\kappa_0)\rceil$ with
$\kappa_0=(\delta/(4P_0))^2$. They are taken so small, and $P_0$ so
large, that $6\delta+t<g$ and

$$
\frac{6\delta+t}{g-6\delta-t}+4t+\frac{10+2K_\Sigma}{P_0}
+2\eta(2\sqrt\delta)+(2\Lambda+1)\sqrt\delta\le\frac e4 . \tag{4.1}
$$

Below, $h$ is large in terms of all of these, $q=\lfloor Lh\rfloor$
and $M=2^{q-h}$.

**Blocks and cells.** For $0\le l\le N+1$ the *blocks of the level
$l$* are the $D^l$ intervals
$[\lfloor iq/D^l\rfloor,\lfloor(i+1)q/D^l\rfloor)$; each level refines
the one before. Put $r_l=\lfloor\lfloor q/D^l\rfloor/P_0\rfloor$. A
block of the level $l$ has $n$ letters with
$r_lP_0\le n\le r_lP_0+P_0+1\le2r_lP_0$. Its *cells* are the first
$P_0$ intervals of $r_l$ letters in it. For large $h$,
$r_l\ge\rho h$ for every $l\le N$, with $\rho=L/(2D^NP_0)$.

For a word $W$ of $q$ letters, a block with $n$ letters and $a$ ones
has the *density* $p=a/n$, and it is *regular* when
$|a_x-px|\le\delta r_l$ for every $0\le x\le n$, where $a_x$ is the
number of ones among its first $x$ letters. In a regular block every
interval of $x$ letters holds between $px-2\delta r_l$ and
$px+2\delta r_l$ ones.

**Lemma 4.1 (a level with few irregular blocks).** For large $h$,
every word of $q$ letters has a level $l\le N$ whose irregular blocks
hold at most $eq/8$ letters.

*Proof.* Let $Q_l=\sum_B(n_B/q)p_B^2$ over the blocks of the level $l$;
$0\le Q_l\le1$. A block $B$ is the union of its $D$ sub-blocks $B'$ of
the next level, and $p_B$ is their mean with the weights $n_{B'}/n_B$,
so

$$
Q_{l+1}-Q_l=\sum_B\frac{n_B}q\sum_{B'\subset B}
\frac{n_{B'}}{n_B}(p_{B'}-p_B)^2\ge0 .
$$

Let $B$ be irregular at a level $l\le N$, with $|a_x-px|>\delta r_l$.
A sub-block has at most $(n+1)/D+1\le\delta r_l$ letters, because
$n+1\le2r_lP_0$, $D\ge4P_0/\delta$ and $r_l\ge2/\delta$. So some end
$y$ of a sub-block has $|x-y|\le\delta r_l/2$, and
$|a_y-py|>\delta r_l/2$, since $a_x-px$ changes by at most 1 at each
step. Now $a_y-py=\sum n_{B'}(p_{B'}-p)$ over the sub-blocks before
$y$, so $\sum_{B'}n_{B'}|p_{B'}-p|>\delta r_l/2$, and by the
Cauchy-Schwarz inequality
$\sum_{B'}(n_{B'}/n)(p_{B'}-p)^2>(\delta r_l/(2n))^2\ge\kappa_0$. If
the irregular blocks of every level $l\le N$ held more than $eq/8$
letters, $Q_{N+1}$ would exceed $(N+1)e\kappa_0/8>1$. $\blacksquare$

**Classes.** The *level* of $W$ is the least level of Lemma 4.1; write
$r=r_l$ for it. In a regular block of density $p$ put
$u=\max(0,\lfloor(\omega(p)-t)r\rfloor)$. The block is *selected* when
$u\ge tr$. In a selected block the cells $4,\ldots,P_0-5$ are *usable*,
the *piece* of a usable cell is its suffix of $u$ letters, and the
pieces of the usable cells of even index form the group 1, those of odd
index the group 2. The *class* of $W$ records its level, which blocks
are regular, the number of ones of every block, and in every selected
block the number of ones of every cell and of every piece. There are at
most $q^{c_0}$ classes, with $c_0$ depending on the constants only, and
every word of a class has the same number of ones.

**Lemma 4.2 (the pieces).** For large $h$, in a selected block of
density $p$:

- a piece has between $pu-2\delta r$ and $pu+2\delta r$ ones, so its
  density $p'$ has $|p'-p|\le2\delta/t\le2\sqrt\delta$;
- its word $w$ has $0\le C(w)\le Y^\circ$, with
  $Y^\circ=u\,2^{\,c(p)u+4\delta r}$;
- the pieces of one group, over all selected blocks and in the order
  of time, satisfy
  $2Y_j^\circ\le2^{-tr/2}\min(2^{\,s_{j+1}-s_j},3^{\,e_j-e_{j-1}})$,
  with $s_{d+1}=q$ and $e_0=0$.

*Proof.* The first item is the regularity. For the second, the term of
$C(w)$ at a one at the position $i$ of the piece is $2^i$ times 3 to
the number of later ones of the piece, which is at most
$p(u-i)+2\delta r$; and $i+\alpha p(u-i)\le c(p)u$. For the third,
$\log_2(2Y_j^\circ)\le c(p)(\omega(p)-t)r+5\delta r$ for large $h$.
*The power of 2.* The next piece of the group starts $2r$ letters
later when it is in the same block; otherwise it starts, or the word
ends, after the four last cells of the block. So
$s_{j+1}-s_j\ge2r$, and
$c(p)\omega(p)r+5\delta r\le(\alpha+5\delta)r\le2r-tr/2$.
*The power of 3.* The interval of $2r$ letters that ends where the
piece ends lies in the block, because the cell has index at least 4,
and it starts at or after the end of the previous piece of the group.
It holds at least $2pr-2\delta r$ ones, so
$\alpha(e_j-e_{j-1})\ge2\alpha pr-4\delta r$, and
$c(p)(\omega(p)-t)r+5\delta r\le2\alpha pr-tr+5\delta r$ because
$c\omega\le2\alpha p$ and $c\ge1$. The margin is
$(t-9\delta)r\ge tr/2$. $\blacksquare$

**The profile and an allocation.** The *profile* of a class is the
list of the pairs $(n_B/q,p_B)$ over all the blocks of its level,
regular or not. Its mean is $a(W)/q$. Let $\lambda$ attain the value
$V_{g'}$ of the profile at the budget $g'=g-6\delta-t$. In a selected
block $B$ each group has $P_1=(P_0-8)/2$ usable cells. Give
$\lfloor\lambda_{B\infty}P_1\rfloor$ of them the order $\infty$; for
each finite $k\ge2$ of $\mathcal K$ form
$\lfloor\lambda_{Bk}P_1/k\rfloor$ *batches* of $k$ cells of the order
$k$; and give the other cells, at most
$\lambda_{B1}P_1+K_\Sigma$ of them, the order 1. Let $\nu$ choose one
cell in each batch, uniformly and independently, and let $B^\nu$ be the
set of the pieces of the chosen cells and of the cells of order 1. A
piece of a cell of order $k$ is in $B^\nu$ with frequency $1/k$.

**Lemma 4.3 (every choice is admissible).** For large $h$, every set
$B^\nu$ is admissible in the sense of section 2, with $X=2^h$,
$C=3L$ and $c=t\rho/2$.

*Proof.* The pieces outside $B^\nu$ are, in each batch of order $k$,
$k-1$ of its $k$ pieces, and the pieces of order $\infty$. By Lemma
4.2 their widths satisfy the second part of (0.2), which passes to a
subset of the pieces, with $X^{-c}=2^{-t\rho h/2}\ge2^{-tr/2}$. Their
number is at most $D^NP_0$, so the threshold of clause (a) is met for
large $h$. For the product, the logarithms of the widths add up to at
most

$$
\sum_B\sum_kP_1\lambda_{Bk}\Bigl(1-\frac1k\Bigr)
\bigl(c(p_B)\omega(p_B)r+5\delta r\bigr)\le
\frac q2\sum_{B,k}\frac{n_B}q\lambda_{Bk}W_k(p_B)+3\delta q
\le\frac q2\,g'+3\delta q ,
$$

because $2P_1r\le n_B$. This is $q-q/L-tq/2\le q-h+1-tq/2$, at most
$\log_2M-tr/2$. $\blacksquare$

**Proposition 4.4.** For large $h$, every set $I$ of $2^h$ consecutive
integers and every class, with $\pi$ its profile, at most
$2^{\,q(V_g(\pi)+e/2)}$ words of the class have $n(W)\in I$.

*Proof.* Count the words with the numbers of ones that the class
records, the words of the pieces in the sets $\mathcal W_j$ of the
words that satisfy the first two items of Lemma 4.2, and the other
letters free. Every word of the class is one of them. Fix the letters
outside the pieces. By Lemmas 2.2 and 4.3 and Corollary 3.1 the number
of choices of the pieces with $n(W)\in I$ is at most
$4\prod_j(1+z^*)^b2^{\,u_jS_{k_j}(p_j')}$, with $k_j$ the order of the
cell and $p_j'$ the density of the piece. It remains to add the
logarithms.

- *A usable cell of order $k$ in a selected block of density $p$.* Its
  $r-u$ letters before the piece have a recorded number of ones,
  within $2\delta r$ of $p(r-u)$. If $r-u\ge\sqrt\delta\,r$ they cost
  at most $(r-u)(H_2(p)+\eta(2\sqrt\delta))$ bits, and otherwise at
  most $\sqrt\delta\,r$. The piece costs at most
  $u(S_k(p)+2\Lambda\sqrt\delta+\eta(2\sqrt\delta))$. Since
  $u\ge(\omega(p)-t)r-1$ and $0\le H_2-S_k\le1$,
  $(r-u)H_2(p)+uS_k(p)\le rV_k(p)+tr+1$.
- *The other letters of a selected block*: the 8 cells that are not
  usable and at most $P_0+1$ letters outside the cells, at most
  $9r$ letters in all.
- *The cells moved to the order 1 by the rounding*: at most
  $2K_\Sigma$ in a block, at $r$ bits each at most.
- *A regular block that is not selected*: its letters have a recorded
  number of ones and cost at most $n_BH_2(p_B)$. Here
  $\omega(p_B)<2t+1/r$, so
  $H_2(p_B)\le V_k(p_B)+3t$ for every $k$.
- *An irregular block* costs at most $n_BH_2(p_B)\le n_B$, and
  $V_k\ge0$; these blocks hold at most $eq/8$ letters.

The bounded factors $4$ and $(1+z^*)^b$, one for each of at most
$D^NP_0$ pieces, add a constant. With $r\le n_B/P_0$ the total is at
most

$$
q\sum_{B,k}\frac{n_B}q\lambda_{Bk}V_k(p_B)+\frac{eq}8
+q\Bigl[4t+\frac{10+2K_\Sigma}{P_0}+2\eta(2\sqrt\delta)
+(2\Lambda+1)\sqrt\delta\Bigr]
$$

for large $h$, and the first term is $qV_{g'}(\pi)$. By Lemma 5.1
below, $V_{g'}(\pi)\le V_g(\pi)+(g-g')/g'$. With (4.1) the total is at
most $q(V_g(\pi)+3e/8)$ plus a constant. $\blacksquare$

**Proof of (c).** A word with $a(W)\ge p_0q$ lies in a class whose
profile has mean at least $p_0$, so $V_g(\pi)\le R_L(p_0)$. Sum
Proposition 4.4 over the at most $q^{c_0}$ classes. For the weighted
sum, every word of a class has $a(W)=q\cdot\text{mean}(\pi)$, so the
class contributes at most
$2^{\,q(V_g(\pi)+\text{mean}(\pi)\log_2z+e/2)}\le2^{\,q(R_L^z+e/2)}$,
whatever the sign of $\log_2z$. The threshold $h_0$ comes from clause
(a) and is not effective. $\blacksquare$

## 5. The dual form, and what the program certifies

For a price $l\ge0$ put
$\psi_l(p)=\min_k\bigl[V_k(p)+l\,W_k(p)\bigr]$, the minimum over the
orders. It is nondecreasing in $l$, and $0\le\psi_l\le H_2\le1$,
because $W_1=0$.

**Lemma 5.1 (duality).** For a profile $\pi$ and a budget $g>0$,

$$
V_g(\pi)=\max_{l\ge0}\Bigl[\sum_im_i\psi_l(p_i)-l\,g\Bigr],
$$

and the maximum is attained with $l\le1/g$. In particular
$V_{g'}(\pi)\le V_g(\pi)+(g-g')/g'$ for $0<g'<g$.

*Proof.* Let $\varphi(l)$ be the bracket. For an allowed $\lambda$ and
$l\ge0$,
$\sum m_i\lambda_{ik}V_k\ge\sum m_i\lambda_{ik}(V_k+lW_k)-lg\ge\varphi(l)$.
Conversely $\varphi$ is concave and piecewise linear with
$\varphi(0)\ge0$ and $\varphi(l)\le1-lg$, so it has a maximum at some
$l^*\le1/g$. For each $i$ let $\mathcal K_i$ be the set of the orders
that attain $\psi_{l^*}(p_i)$. The right derivative of $\varphi$ at
$l^*$ is $\sum m_i\min_{\mathcal K_i}W_k(p_i)-g\le0$; and if $l^*>0$
the left derivative, $\sum m_i\max_{\mathcal K_i}W_k(p_i)-g$, is at
least 0. So there is $\lambda$ supported on the sets $\mathcal K_i$
with $\sum m_i\lambda_{ik}W_k(p_i)$ equal to $g$ when $l^*>0$, and at
most $g$ when $l^*=0$. It is allowed, and
$\sum m_i\lambda_{ik}V_k(p_i)=\varphi(l^*)$. For the last statement,
the maximum for $g'$ is attained with $l\le1/g'$, where
$-lg'\le-lg+(g-g')/g'$. $\blacksquare$

**Corollary 5.2.** With
$\Psi_l(p_0)=\sup\{\sum m_i\psi_l(p_i):\ \text{mean}(\pi)\ge p_0\}$,

$$
R_L(p_0)=\sup_{l\ge0}\bigl[\Psi_l(p_0)-l\,g_L\bigr],\qquad
R_L^z=\sup_{l\ge0}\Bigl[\max_{0\le p\le1}
\bigl(\psi_l(p)+p\log_2z\bigr)-l\,g_L\Bigr].
$$

The prices $l>1/g_L$ may be left out: in the first they give less than
0, and in the second less than $\max(0,\log_2z)$, which the price 0
already gives.

*Proof.* Exchange the two suprema. For the second, the functional
$\sum m_i(\psi_l(p_i)+p_i\log_2z)$ is linear in the profile, so its
supremum is the maximum of the function. $\blacksquare$

**The certificate.** Take the parameters of the certificate. The
program works in integers, in units of $10^{-12}$. It rounds each real
input once, in ball arithmetic and in the direction that makes the
result larger: the values $F_{k,8}(z)$ on the menu, from the exact
polynomials $A_{k,8}$; $\log_2z$ on the menu; $\alpha$; and $H_2$ at
the points $i/2000$. The rest is exact.

- **Cells.** On each cell $[i/2000,(i+1)/2000]$ it forms upper bounds
  $\bar V_k,\bar W_k$ of $V_k$ and $W_k$: $H_2$ at the end nearer to
  $1/2$; each $F_{k,8}(z)-p\log_2z$ at the end where it is larger;
  $\omega$ at the lower end in $\bar V_k=\bar H-\omega(\bar H-\bar S_k)$,
  which is valid because $\bar S_k\le\bar H$; and $c$ and $\omega$ at
  the upper end in $\bar W_k$.
- **Prices.** For $j\ge1$ and the prices
  $(j-1)/4000\le l\le j/4000$ it uses
  $\bar\psi_j=\min_k[\bar V_k+(j/4000)\bar W_k]$ on each cell, which
  is at least $\psi_l$ there, and subtracts $(j-1)g_L/4000$, which is
  at most $l\,g_L$. It takes $j$ up to $\lceil4000/g_L\rceil$.
- **The envelope.** A function that is at most $\bar\psi_j$ on each
  cell lies below the least concave function through the values
  $\max(\bar\psi_j(\text{cell }i-1),\bar\psi_j(\text{cell }i))$ at the
  points $i/2000$. The program computes that function at the points
  $i/2000$, rounded up, and its largest value at or to the right of
  each point. This bounds $\Psi_l(i/2000)$: the mean of a concave
  function over a profile is at most its value at the mean, and the
  largest value to the right allows for a larger mean.
- **The weighted sum.** For $R_L^z$ no envelope is needed. On the
  cells where $\omega=1$ the program bounds
  $S_k(p)+p\log_2z$ by adding $p\log_2z$ to each
  $F_{k,8}(z')-p\log_2z'$ before it takes the larger end; on the other
  cells it adds $p\log_2z$ at the upper end to $\bar V_k$.

**Lemma 5.3 (the output).** With the parameters of the certificate:

- for $L=5/3$ there are integers $\bar R_0\ge\bar R_1\ge\cdots\ge
  \bar R_{2000}$ with $R_{5/3}(i/2000)\le\bar R_i/10^{12}$, held in the
  evidence, with the properties (6.1) to (6.3) below;
- $\tfrac{133}{100}\bigl(R_{133/100}^{8/5}+\tfrac{15}{10^6}
  -\log_2\tfrac{13}{10}\bigr)-1<0.009440$, and
  $\tfrac{181}{100}\bigl(R_{181/100}^{8/5}+\tfrac{15}{10^6}
  -\log_2\tfrac{13}{10}\bigr)-1<0.069283$.

*Proof.* By Corollary 5.2 and the four items above; the evidence runs
the program. $\blacksquare$

## 6. The clock and the first failing head

Here $L=5/3$, $\sigma=346/10^4$ and $\bar\alpha=1.584962500722>\alpha$.
A *head* is an odd integer $x$ of $h$ bits with $H/2<h\le H$; put
$q=\lfloor5h/3\rfloor$. Its *cell* is the integer $0\le c<5000$ with
$v_c<h/H\le v_c+10^{-4}$, where $v_c=1/2+c/10^4$.

**The table.** The program gives each cell a threshold
$p_c=i_c/2000$, the least for which (6.1) holds, and checks:

$$
v_c\Bigl(1-\frac53\Bigl(\frac{\bar R_{i_c}}{10^{12}}
+\frac{15}{10^6}\Bigr)\Bigr)>\sigma, \tag{6.1}
$$

$$
0<f_c<1,\qquad f_c=1-\tfrac53\bigl(1-\bar\alpha\,p_c\bigr). \tag{6.2}
$$

Put $v_c'=(v_c+10^{-4})f_c+10^{-9}$ and
$\tau_c^\circ=\tfrac53p_c(v_c+10^{-4})$. A cell is *last* when
$v_c'\le1/2$. For the other cells $v_c'$ lies in a cell $c'<c$. Define
$n_c=1$ and $\tau_c=\tau_c^\circ$ for a last cell, and otherwise
$n_c=1+\max_{d\le c'}n_d$ and
$\tau_c=\tau_c^\circ+\max_{d\le c'}\tau_d$. In exact rationals,

$$
\max_cn_c=18,\qquad\max_c\tau_c<11.2394 . \tag{6.3}
$$

The thresholds run from $1261/2000$ at $v=1/2$ down to $1173/2000$ at
$v=1$. Call a list of cells $c_1,\ldots,c_k$ a *descent* when no $c_j$
with $j<k$ is last and $c_{j+1}\le c_j'$. By the definition, a descent
has $k\le n_{c_1}\le18$ and
$\sum_j\tau^\circ_{c_j}\le\tau_{c_1}<11.2394$.

A head *fails* when $a_q(x)\ge p_cq$ for the threshold of its cell.

**The heads of a start.** Let $x$ be counted by $N(H)$. Define heads
$x_1,x_2,\ldots$: $x_1=x$; if $x_k$ does not fail, then $x_{k+1}$ is
the least odd term of the orbit of $x$ up to the first odd term at or
after the time $q$ of $x_k$. Each head is an odd term $y_p$ of $x$
with $y_i\ge y_p$ for $i<p$.

**Lemma 6.1.** For $H\ge3\cdot10^9$: the cells of the heads
$x_1,\ldots,x_k$ that are reached form a descent; $x_k$ is the odd term
$y_p$ with $p\le\sum_{j<k}\tau^\circ_{c_j}H$; every head has more than
$H/2$ bits; and a head in a last cell fails.

*Proof.* By induction on $k$. The head $x_1=x$ has $H$ bits and $p=0$.
Let $x_k=y_p$ be reached, with $h$ bits and the cell $c$, and suppose
that it does not fail: $a_q(x_k)<p_cq$. The odd terms among the first
$q$ terms of $x_k$ and the first odd term after them are $y_i$ with
$i\le p+a_q(x_k)\le(\sum_{j\le k}\tau^\circ_{c_j})H<16H$, because
$p_cq\le\tfrac53p_c(v_c+10^{-4})H$ and the cells so far form a
descent. So these terms are at least $2^{\lfloor H/2\rfloor}$, and an
even term is larger than the next odd one. By Lemma 1.1 of L13531,
$T^q(x_k)=x_k3^{a_q}2^{-q}\prod(1+1/(3x_i))$ over the odd terms
$x_i$ before the time $q$, and the product is below 2. So
$\log_2T^q(x_k)<h+\alpha a_q-q+1$. The next head is at most
$T^q(x_k)$, so its number of bits $h'$ satisfies

$$
h'<h+(\bar\alpha p_c-1)q+2\le h\,f_c+3\le v_c'H ,
$$

using $q>5h/3-1$, $\bar\alpha p_c<1$ and $H\ge3\cdot10^9$. It is an
odd term $y_{p'}$ with $p'\le p+a_q(x_k)<16H$, so it is at least
$2^{\lfloor H/2\rfloor}$ and $h'>H/2$. Hence $v_c'>1/2$: the cell $c$
is not last, and the cell of $x_{k+1}$ is at most $c'$.
$\blacksquare$

**Lemma 6.2.** For $H\ge3\cdot10^9$, some head $x_k$ with $k\le18$
fails. It has $h>H/2$ bits and is the odd term $y_p$ of $x$ with
$p<12H$.

*Proof.* If $x_1,\ldots,x_{18}$ were reached and none failed, $x_{19}$
would be reached, and by Lemma 6.1 the cells of the 19 heads would
form a descent; a descent has at most 18 cells. The bound on $p$ is
that of Lemma 6.1, with $\sum_j\tau^\circ_{c_j}<11.2394$.
$\blacksquare$

## 7. The count

**Proof of (d).** Let $H$ be large and $x$ counted by $N(H)$. By Lemma
6.2 it has a first failing head $w$, of $h>H/2$ bits and in a cell
$c$, which is the odd term $y_p$ of $x$ with $p<12H$, and
$y_i\ge w\ge2^{h-1}$ for $i<p$. By clause (a) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
with $M=2^{h-1}$, where $16H\le M$ for large $H$, at most
$2+2^{H-h}p$ odd starts of $H$ bits reach $w$ at the clock $p$ above
$M$.

The failing heads of $h$ bits lie in $[0,2^h)$ and have
$a_q(n)\ge p_cq$. By clause (c) with $L=5/3$ and $e=15/10^6$, and by
Lemma 5.3, for large $H$ their number is at most
$2^{\,q(\bar R_{i_c}/10^{12}+15/10^6)}$. By (6.1) and $h>v_cH$,
$\tfrac53h(\bar R_{i_c}/10^{12}+15/10^6)\le h-\sigma H$. So there are
at most $2^{h-\sigma H}$ values of $w$ for each $h$. Summing over
$p<12H$ and $h\le H$:

$$
N(H)\le H\cdot12H\cdot2^{h-\sigma H}\bigl(2+12H\,2^{H-h}\bigr)
\le C\,H^{3}\,2^{(1-\sigma)H} ,
$$

and $1-\sigma=9654/10^4$. The finitely many $H$ below the threshold are
covered by enlarging $C$; the threshold comes from clause (a) and is
not effective. $\blacksquare$

## 8. The two bounds at the tilt 8/5

**Proof of (e).** Let $z=8/5$, so that $(1+z)/2=13/10$, and let
$(L,\epsilon)$ be one of the two pairs. By clause (c) with
$e=15/10^6$, for large $h$ the sum is at most $2^{q(R_L^z+e)}$. If
$R_L^z+e\le\log_2\tfrac{13}{10}$ this is at most $(13/10)^q$.
Otherwise, with $q\le Lh$,

$$
q\bigl(R_L^z+e-\log_2\tfrac{13}{10}\bigr)\le
L\bigl(R_L^z+e-\log_2\tfrac{13}{10}\bigr)h<(1+\epsilon)h
$$

by Lemma 5.3, since $0.009440<9701/10^6$ and
$0.069283<69494/10^6$. For the finitely many smaller $h$ the sum over
any $I$ is at most $2^hz^q$, and $C$ covers them. $\blacksquare$

## 9. What was checked by program

The [[theory/spine_potential/L13533_joint_projection_half_floor/evidence/_index|evidence]]
computes the polynomials $A_{k,8}$ exactly for the ten finite orders
and checks $A_{2,8}=E_8$ by a second method; checks clause (b) and the
inequality inside its proof in exact rationals at small sizes; checks
Lemma 2.1 on small random instances, Corollary 3.1 on all words of a
few lengths, the identity (1.1) and the product of the three places on
random data, the step of Lemma 4.1 on random words, and Lemma 5.1 by
enumeration on small profiles; and runs the certificate: the table
$\bar R$ against its retained copy, (6.1) to (6.3), and the two numbers
of Lemma 5.3. The clock agrees to six decimals with that of the reading
named on the card, which used its own mesh.

## 10. What the argument uses, and what it does not give

**Uses.** From the proof of L13531: Lemmas 1.1 to 1.3. Clause (A) of
L118, through Lemma 1.2 there. Clause (a) of L13528, once. The
Subspace theorem in $d+1$ variables, for clause (a).

**Does not give.**

- **Nothing at any explicit size.** The thresholds come from clause
  (a) and are not effective.
- **No start is excluded.** Clause (d) bounds a number of starts.
- **Nothing that tells $[0,2^h)$ from another interval.** Clause (c)
  holds on every set of $2^h$ consecutive integers. So at a fixed tilt
  it cannot pass the horizons at which the start $-1$ and the merging
  starts stop every such bound; the
  [[research/g1_tower/mixed_mass_past_bit_length/_index|page on the mixed mass]]
  gives them.
- **No best exponent.** The parameters of the certificate are one
  choice. Longer blocks, more orders or a finer mesh may lower
  $0.9654$; no limit of the method is derived here.
