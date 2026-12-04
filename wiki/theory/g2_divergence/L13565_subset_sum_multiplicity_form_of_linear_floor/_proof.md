---
name: theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_proof
desc: |
  The proof of L13565. The values y_i = T^i(n) + 1 are a product
  gamma_i (y_0 + S_i) with gamma_i = 3^(i - E_i) / 2^i. The first m
  of them, m about log2(n + 1) - E log2 3, have distinct subset sums.
  Past them, a block of h values with no even step that starts where
  the earlier values are small is a multiple of 1, 3/2, ..., and a
  theorem of Shmerkin bounds the binary sums of those powers in an
  interval by q^h for any q > 4/3. At most 5E blocks are not of that
  kind. The lower bound is a count of integers. Complete on the page
  apart from the theorem in print.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_proof

[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|..]]

This page proves
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]].
It is author-recorded. Sections 3 to 6 use one theorem in print,
stated in section 3; nothing else is used.

$T$ is the shortcut map, $n\ge1$, $N\ge0$, $y_i=T^i(n)+1$,
$E_i=E_i(n)$ is the number of even terms among
$n,\dots,T^{i-1}(n)$, $E=E_N$, $b(n)$ is the bit length of $n$, and
$\beta=3/2$. A **mask** is an $\epsilon\in\{0,1\}^N$; its **sum** is
$\sum_{i<N}\epsilon_iy_i$; and $M_N(n)$ is the largest number of masks
with one sum. The step at $i$ is **free** if $T^i(n)$ is odd, and a
**payment** if it is even:

$$
y_{i+1}=\beta\,y_i\ \text{ at a free step},\qquad
y_{i+1}=\frac{y_i+1}2\ \text{ at a payment}.   \tag{0.1}
$$

## 1. The values as a product

Put $\gamma_i=3^{\,i-E_i}/2^i$, and let $t_0<t_1<\dots$ be the
positions of the payments, so that $E_{t_k}=k$. Put
$S_i=\sum_{t_k<i}1/\gamma_{t_k}$. Then

$$
y_i=\gamma_i\,(y_0+S_i)\qquad(i\ge0).   \tag{1.1}
$$

*Proof.* Put $z_i=y_i/\gamma_i$. At a free step
$\gamma_{i+1}=\beta\gamma_i$ and $z_{i+1}=z_i$. At a payment
$\gamma_{i+1}=\gamma_i/2$ and $z_{i+1}=(y_i+1)/\gamma_i=z_i+1/\gamma_i$.
$\square$

Two consequences. First, $S_i$ does not decrease, so for $j<i$

$$
\frac{y_j}{y_i}\le\frac{\gamma_j}{\gamma_i}=\Bigl(\frac23\Bigr)^{i-j}3^{\,E_i-E_j}.   \tag{1.2}
$$

Second, $y_{i+1}\le\beta y_i$ always, so $y_i\le\beta^i y_0$.

## 2. Clause (a)

The sum of a mask is an integer between 0 and
$\sum_{i<N}y_i\le y_0\sum_{i<N}\beta^i<2y_0\beta^N$. So the $2^N$
masks have at most $1+2y_0\beta^N\le3y_0\beta^N$ sums, and one sum
has at least $2^N/(3y_0\beta^N)=(4/3)^N/(3(n+1))$ masks. $\square$

## 3. Binary sums of powers of 3/2 in an interval

**The theorem in print.** Let $\nu$ be the distribution of
$\sum_{j\ge0}\pm(2/3)^j$ with independent signs of probability $1/2$.
For every $\eta>0$ there is $C_\eta$ with

$$
\nu\bigl([x-\rho,x+\rho]\bigr)\le C_\eta\,\rho^{\,1-\eta}\qquad
\text{for all real }x\text{ and }0<\rho\le1 .   \tag{3.1}
$$

This is Theorem 1.5 of
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin's paper on the $L^q$ norms of convolutions]]
at the ratio $2/3$. The theorem excludes a set of ratios, and the
paper says after its Definition 1.4 that no rational number of
$(1/2,1)$ is in that set. For $2/3$ this is also direct. The set is
that of the ratios $\lambda$ at which
$\tfrac1d\log\min_P|P(\lambda)|\to-\infty$, the minimum being over
the nonzero polynomials of degree at most $d$ with coefficients in
$\{-1,0,1\}$. If such a $P$ has the exact degree $j$, then
$3^jP(2/3)$ is an integer congruent to $\pm2^j$ modulo 3, so it is
not zero, and $|P(2/3)|\ge3^{-j}\ge3^{-d}$.

**Lemma 3.1.** Let $A_h$ be the largest number of
$\epsilon\in\{0,1\}^h$ with $\sum_{j<h}\epsilon_j\beta^j$ in one
closed interval of length 8. For every real $q>4/3$ there is $h\ge1$
with $A_h\le q^h$.

*Proof.* Let $I$ be an interval of length 8 and $\mathcal A$ the set
of the $\epsilon$ with sum in $I$. Reverse the digits:
$\sum_{j<h}\epsilon_j\beta^j=\beta^{h-1}\sum_{j<h}\epsilon_{h-1-j}(2/3)^j$.
So the words $\delta_j=\epsilon_{h-1-j}$ have
$\sum_{j<h}\delta_j(2/3)^j$ in an interval of length
$8\beta^{1-h}$. Let $X=\sum_{j\ge0}\delta_j(2/3)^j$ with independent
digits $\delta_j\in\{0,1\}$ of probability $1/2$. The digits after
the first $h$ add between 0 and $3\beta^{-h}$. So on the event that
the first $h$ digits are a word of $\mathcal A$, which has
probability $|\mathcal A|/2^h$, $X$ lies in an interval of length
$\ell=(8\beta+3)\beta^{-h}=15\beta^{-h}$. With $\delta_j=(1+s_j)/2$,
$X=\tfrac32+\tfrac12\sum_js_j(2/3)^j$, so that event puts
$\sum_js_j(2/3)^j$ in an interval of length $2\ell$. By (3.1) with
$\rho=\ell\le1$, which holds for $h\ge7$,

$$
\frac{|\mathcal A|}{2^h}\le C_\eta\,(15\beta^{-h})^{1-\eta},\qquad
|\mathcal A|\le15\,C_\eta\,\Bigl(\frac43\,\beta^{\eta}\Bigr)^h .
$$

Take $\eta$ with $\tfrac43\beta^\eta<q$ and then $h$ large. $\square$

## 4. The first values have distinct sums

Let $1\le m\le N$ with $2^m\le y_0\,3^{-E}$. Then two masks that
agree from the position $m$ on and differ before it have different
sums.

*Proof.* By (1.1), for a mask restricted to the positions below $m$,

$$
\sum_{i<m}\epsilon_iy_i=(y_0+S_m)\sum_{i<m}\epsilon_i\gamma_i-R_\epsilon,\qquad
R_\epsilon=\sum_{i<m}\epsilon_i\gamma_i\,(S_m-S_i)\ge0 .
$$

*The size of $R_\epsilon$.* The payment $t_k<m$ enters
$S_m-S_i$ for the $i\le t_k$, and
$\gamma_i/\gamma_{t_k}=(2/3)^{t_k-i}3^{\,k-E_i}\le3^k(2/3)^{t_k-i}$.
So its share of $R_\epsilon$ is at most
$3^k\sum_{u\ge0}(2/3)^u=3^{k+1}$, and

$$
0\le R_\epsilon\le\sum_{k<E_m}3^{k+1}=\tfrac32\,(3^{E_m}-1).
$$

*The first sums are apart.* For two masks let $d<m$ be the last
position where they differ. Then $2^d$ times the difference of their
sums $\sum_{i<m}\epsilon_i\gamma_i$ is $\pm3^{\,d-E_d}$ plus even
integers, an odd integer. So the difference is at least $2^{-d}\ge
2^{1-m}$ in absolute value.

So the two sums differ by at least

$$
y_0\,2^{1-m}-\tfrac32\,(3^{E}-1)>0,
$$

because $2^{m-1}\cdot\tfrac32(3^E-1)\le\tfrac34\,y_0\,(1-3^{-E})<y_0$.
$\square$

## 5. Good boundaries

Call $0\le i\le N$ **bad** if $E_i-E_j>(i-j)/4$ for some
$0\le j<i$, and **good** otherwise.

**Lemma 5.1.** At most $4E$ boundaries are bad.

*Proof.* Let $i_1$ be the largest bad boundary and $j_1$ one of its
witnesses; let $i_2$ be the largest bad boundary that is at most
$j_1$, with a witness $j_2$; and so on. The intervals $[j_k,i_k)$
are disjoint, every bad boundary lies in some $(j_k,i_k]$, and
$i_k-j_k<4(E_{i_k}-E_{j_k})$. Adding, the bad boundaries number less
than 4 times the payments in the disjoint intervals. $\square$

**Lemma 5.2.** At a good boundary $i$, $\sum_{j<i}y_j<8\,y_i$.

*Proof.* By (1.2) and goodness,
$y_j/y_i\le(2/3)^{i-j}3^{(i-j)/4}=r^{\,i-j}$ with
$r=\tfrac23\,3^{1/4}$. As $r^4=16/27<(8/9)^4$, $r<8/9$ and
$\sum_{u\ge1}r^u<8$. $\square$

## 6. Clause (b)

Let $4/3<q<2$ and let $h$ be given by Lemma 3.1. Put

$$
m=\max\bigl(0,\min(N,\lfloor\log_2y_0-E\log_23\rfloor)\bigr),
$$

so that $2^m\le y_0\,3^{-E}$ if $m\ge1$. Cut the positions
$m\le i<N$ into blocks $[m+uh,\,m+(u+1)h)$, $0\le u<U$, and a rest
of fewer than $h$ positions at the top. A block $[i,i+h)$ is
**plain** if $i$ is a good boundary and none of its positions is a
payment. A block that is not plain holds a payment or starts at a
bad boundary; so by Lemma 5.1 at most $E+4E$ blocks are not plain.

Fix an integer $s$ and count the masks with sum $s$, choosing the
digits from the top.

- The rest: at most $2^{h-1}$ choices.
- A block that is not plain: at most $2^h$ choices.
- A plain block $[i,i+h)$, the digits above it being chosen. By
  (0.1), $y_{i+j}=\beta^jy_i$ for $j<h$. If $s'$ is $s$ less the sum
  of the digits above the block, then

  $$
  \sum_{j<h}\epsilon_{i+j}\,\beta^j=\frac{s'}{y_i}-\frac1{y_i}\sum_{j<i}\epsilon_jy_j
  \in\Bigl[\frac{s'}{y_i}-8,\ \frac{s'}{y_i}\Bigr]
  $$

  by Lemma 5.2. So there are at most $A_h\le q^h$ choices.

- The positions below $m$, all other digits being chosen: at most
  one choice, by section 4.

With $X\le5E$ blocks that are not plain and a rest of $\rho<h$
positions, the count is at most

$$
2^{\rho}\,2^{hX}\,q^{h(U-X)}=q^{\,N-m}\Bigl(\frac2q\Bigr)^{\rho+hX}
\le q^{\,N-m}\Bigl(\frac2q\Bigr)^{h(5E+1)} .
$$

So $M_N(n)\le(2/q)^{h(5E+1)}q^{N-m}$. $\square$

## 7. Clause (c)

**From the bound to (LF).** Let $M_N(n)\le\lambda^NC^{E}$ with
$1\le\lambda<4/3$ and $C>1$. By clause (a),
$(4/3)^N\le3(n+1)\lambda^NC^E$. With $\theta=\log_2(4/(3\lambda))>0$,
$\log_23<2$ and $\log_2(n+1)\le b(n)$,

$$
E_N(n)\ \ge\ \frac{\theta}{\log_2C}\,N-\frac2{\log_2C}\,(1+b(n)) .
$$

**From (LF) to the bound.** Let $E_N(n)\ge cN-B(1+b(n))$ for all
$n,N$; we may take $0<c<1$ and $B\ge1$. Put

$$
\tau=\min\Bigl(\frac c2,\frac c{8B\log_23}\Bigr),\qquad
\kappa=\frac c{4B},\qquad
q=\Bigl(\frac43\Bigr)^{\frac{1-\kappa/2}{1-\kappa}},\qquad
\lambda=q^{\,1-\kappa}=\Bigl(\frac43\Bigr)^{1-\kappa/2} .
$$

Then $4/3<q<2$, because $\kappa\le1/4$ gives an exponent at most
$7/6$, and $1\le\lambda<4/3$. Let $h$ be given by Lemma 3.1 for this
$q$.

*If $E=0$.* Then $y_i=\beta^iy_0$ for $i<N$, and the sums
$y_0\sum\epsilon_i\beta^i$ of different masks differ, by the parity
argument of section 4. So $M_N(n)=1$.

*If $E\ge\tau N$.* Then
$M_N(n)\le2^N=\lambda^N(2/\lambda)^N\le\lambda^N(2/\lambda)^{E/\tau}$.

*If $1\le E<\tau N$.* By (LF), $B(1+b(n))\ge cN-E>cN/2$, so
$\log_2y_0\ge b(n)-1>cN/(2B)-2$. And
$E\log_23<\tau N\log_23\le cN/(8B)$. So
$\log_2y_0-E\log_23>3cN/(8B)-2$, and
$m\ge\min(N,\kappa N-3)=\kappa N-3$. By clause (b),

$$
M_N(n)\le\Bigl(\frac2q\Bigr)^{h(5E+1)}q^{(1-\kappa)N+3}
\le\Bigl(\Bigl(\frac2q\Bigr)^{6h}q^3\Bigr)^{E}\lambda^N .
$$

So the bound holds with
$C=\max\bigl((2/\lambda)^{1/\tau},\,(2/q)^{6h}q^3\bigr)$. $\square$
