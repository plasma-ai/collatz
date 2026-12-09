---
name: theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_proof
desc: |
  Proof of the claim: the staircase of a start and the identity of a
  segment; two starts of one interval that share a late stretch of
  parities meet; the count of the starts of an interval with few even
  steps; the starts with one clock, one endpoint and a given number of
  even steps, with an elementary bound, an entropy bound and a lower
  bound; the same for an interval of endpoints; three bounds for the
  mixed moment on the first interval; the programs; and what the
  argument uses.
tags: []
sources: []
created: 2026-12-02T02:43:25Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_proof

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|..]]

This page holds the argument for
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536]].
It is author-recorded. Sections 1 to 5 are elementary and use no other
claim but the correspondence between residues and words of parities.
Section 6 uses L13534.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on all integers.
For an integer $n$ and $t\ge0$, $O_t(n)$ and $E_t(n)=t-O_t(n)$ are the
numbers of odd and of even terms among $n,T(n),\ldots,T^{t-1}(n)$. The
*positions* of $n$ are the times $0,1,2,\ldots$; a position $p$ is even
when $T^p(n)$ is even. Put $\alpha=\log_23$ and $\beta=\alpha-1$.
$H_2$ is the binary entropy, with $H_2(0)=H_2(1)=0$, and
$\mathbb Z_{(2)}$ is the ring of the rational numbers with odd
denominator.

**The staircase.** Let $p_0<p_1<\cdots$ be the even positions of $n$.
For $a\ge0$ put

$$
S_a(n)=\sum_{j:\,p_j<a}3^j\Bigl(\frac23\Bigr)^{p_j}
=\sum_{j:\,p_j<a}2^{\,p_j-\alpha O_{p_j}(n)} ,
$$

since $O_{p_j}(n)=p_j-j$.

**Lemma 0.1.** For every integer $n$ and every $a\ge0$, with
$i=E_a(n)$:

- **(i)** $T^a(n)+1=3^{a-i}\,2^{-a}\,\bigl(n+1+S_a(n)\bigr)$;
- **(ii)** $3^aS_a(n)$ is an integer, and $0\le S_a(n)\le2^i-1$;
- **(iii)** $n+1+S_a(n)\in2^a\mathbb Z_{(2)}$.

*Proof.* In the coordinate $z=x+1$ an odd term gives
$z\mapsto\tfrac32z$ and an even term gives $z\mapsto\tfrac12(z+1)$, for
every integer $x$. So $A_a=2^a(T^a(n)+1)$ satisfies $A_{a+1}=3A_a$ at an
odd position and $A_{a+1}=A_a+2^a$ at an even one, and by induction
$A_a=3^{a-i}(n+1)+\sum_{p_j<a}2^{p_j}3^{(a-i)-(p_j-j)}$: the exponent
of 3 is the number of odd positions between $p_j$ and $a$. This is (i),
and (iii) follows. For (ii), $p_j\ge j$ gives
$3^j(2/3)^{p_j}\le2^j$, and $j<i$; the denominator of a term is
$3^{p_j-j}$, which divides $3^a$. $\blacksquare$

**The counts.** $I$ is always a set of $2^h$ consecutive integers,
$h\ge0$. By clause (A) of
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]],
extended to all integers by the same proof, the first $h$ parities of
an integer depend only on its residue modulo $2^h$, and the integers of
$I$ have each word of $h$ parities once. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

- $C_I(N,s)$ is the number of $n\in I$ with $E_N(n)\le s$.
- $M_s$ is the largest number of integers $n$ with $T^t(n)=u$ and
  $E_t(n)=s$, over all $t\ge0$ and all integers $u$.
- $\widehat M_s$ is the largest number of integers $n$ with $E_t(n)=s$
  and $n+S_t(n)\in X$, over all $t\ge0$ and all real intervals $X$ of
  length 1. By Lemma 0.1 (i) the condition says that $T^t(n)$ lies in
  a given real interval of length $3^{t-s}2^{-t}$.

By Lemma 0.1 (i) and (ii), the integers of one fiber $T^t(n)=u$,
$E_t(n)=s$ have one value of $n+S_t(n)$, and $0\le S_t(n)\le2^s-1$. So

$$
1\le M_s\le\widehat M_s\le2^s+1 . \tag{0.1}
$$

**The theorem.**

- **(a)** Let $0\le a\le b$ and $s\ge0$ with $2^b\ge3^a(2^h+2^s)$. If
  $n,n'\in I$ have the same number $i\le s$ of even positions below
  $a$ and the same parities at the positions of $[a,b)$, then
  $T^a(n)=T^a(n')$ and $|n-n'|\le2^s-1$.
- **(b)** Put $a_0=0$ and $a_{j+1}=\lceil\alpha a_j\rceil+h+2$. If
  $k\ge1$, $a_k\le N$ and $s\le h$, then

  $$
  C_I(N,s)\le2^s\,k\,(s+1)\,(N+1)^{\lfloor s/k\rfloor}. \tag{0.2}
  $$

  For every $\eta>0$ there is $K_\eta$ with
  $C_I(\lceil h^{1+\eta}\rceil,s)\le K_\eta^{\,s+1}$ for every $h\ge1$,
  every $s\ge0$ and every $I$.

- **(c)** Let $z_0=1.72654\ldots$ be the root of $z=1+z^{-\beta}$, and

  $$
  \gamma=\max_{0\le p\le1/\alpha}H_2(p)\,\frac{1-\alpha p}{1-p}
  =0.661187\ldots<\frac23,\qquad2^\gamma=1.581383\ldots
  $$

  Then $M_s\le1+v^{s+1}/(1-(1+v^{-\beta})/v)$ for every $v>z_0$ and
  $s\ge0$; for every $v>2^\gamma$ there is $C_v$ with $M_s\le C_vv^s$
  for every $s\ge0$; and $M_{2m}\ge(3/2)^{2m}/(3m+1)$ for every
  $m\ge1$. So $\tfrac1s\log_2M_s$ has its upper limit in
  $[\log_2\tfrac32,\gamma]$.

- **(d)** For every $v>2^\gamma$ there is $\widehat C_v$ with
  $\widehat M_s\le\widehat C_vv^s$ for every $s\ge0$.
- **(e)** There are $c>0$ and $h_0$ such that, for every $h\ge h_0$:

  $$
  \sum_{0\le n<2^h}h^{-E_{7h}(n)/2}\le e^{-c\ln^2h}; \tag{e1}
  $$

  for every set $J$ of at most $2^{17h/10}$ consecutive integers,

  $$
  \sum_{\substack{0\le n<2^h\\ T^{7h}(n)\in J}}\Bigl(\frac85\Bigr)^{-E_{7h}(n)}\le h^{-c}; \tag{e2}
  $$

  and for every $q\ge h^{64}$,

  $$
  \sum_{0\le n<2^h}\Bigl(\frac85\Bigr)^{-E_q(n)}\le e^{-c\ln^2h}. \tag{e3}
  $$

  For every $\eta>0$ there are $z_\eta>1$ and $c_\eta>0$ with
  $\sum_{0\le n<2^h}z_\eta^{-E_N(n)}\le e^{-c_\eta\ln^2h}$ at
  $N=\lceil h^{1+\eta}\rceil$, for large $h$. On the interval
  $[-2^h,-1]$ each of these sums is at least 1, with $J\ni-1$ in (e2).

Clause (e) uses L13534. The other clauses use no hypothesis.

## 1. Two starts that share a late stretch meet

**Proof of (a).** By Lemma 0.1 (iii), $n+1+S_b(n)$ and
$n'+1+S_b(n')$ lie in $2^b\mathbb Z_{(2)}$. The terms of $S_b$ at the
even positions of $[a,b)$ are the same for $n$ and $n'$: the positions
are the same, and their indices $j$ start at the common value $i$. So

$$
X=3^a\bigl(n-n'+S_a(n)-S_a(n')\bigr)\in2^b\mathbb Z_{(2)},
$$

and $X$ is an integer by Lemma 0.1 (ii). So $2^b$ divides $X$, and
$|X|<3^a(2^h+2^s)\le2^b$. Hence $X=0$:
$n+S_a(n)=n'+S_a(n')$. Lemma 0.1 (i), with the common $i$, gives
$T^a(n)=T^a(n')$, and (ii) gives
$|n-n'|=|S_a(n')-S_a(n)|\le2^s-1$. $\blacksquare$

**Corollary 1.1.** In the situation of (a), the integers $n\in I$ with
a given number $i\le s$ of even positions below $a$ and given parities
on $[a,b)$ have one state $T^a(n)$. So they number at most $M_i$, and
at most $2^s$.

## 2. The starts of an interval with few even steps

**Proof of (b).** Let $s\le h$. For $a=a_j$ and $b=a_{j+1}$,
$3^a(2^h+2^s)\le2^{\lceil\alpha a\rceil+h+1}\le2^b$, so clause (a)
applies to each of the stretches $[a_j,a_{j+1})$, $j<k$. They are
disjoint and lie below $N$. A start counted by $C_I(N,s)$ has at most
$\lfloor s/k\rfloor$ even positions in one of them. For that $j$ there
are at most $s+1$ values of the number $i$ of even positions below
$a_j$, and at most $(N+1)^{\lfloor s/k\rfloor}$ sets of at most
$\lfloor s/k\rfloor$ even positions in the stretch: write such a set as
a sorted list of $\lfloor s/k\rfloor$ entries of $\{0,\ldots,N\}$,
padded with the entry $N$. By Corollary 1.1 each choice accounts for at
most $2^s$ starts. This is (0.2).

*The polynomial clock.* By induction
$a_k\le(h+3)(\alpha^k-1)/(\alpha-1)$. Fix $\eta>0$, let
$N=\lceil h^{1+\eta}\rceil$ and
$k_0=\lfloor\eta\ln h/(2\ln\alpha)\rfloor$. For $h\ge h_\eta$,
$k_0\ge1$ and $a_{k_0}\le(h+3)h^{\eta/2}/(\alpha-1)\le N$. Take
$k=\min(k_0,s+1)$ in (0.2). If $s<k_0$ the last factor is 1 and
$C_I\le2^s(s+1)^2$. Otherwise $k=k_0$ and
$(N+1)^{s/k_0}=e^{s\ln(N+1)/k_0}$, where $\ln(N+1)/k_0$ is bounded in
terms of $\eta$. So $C_I(N,s)\le K^{s+1}$ for $s\le h$ and
$h\ge h_\eta$. For $s>h$, $C_I\le2^h\le2^s$. For $h<h_\eta$,
$C_I\le2^{h_\eta}$. $\blacksquare$

## 3. Fibers: the elementary bounds

Fix $t$, $u$ and $s$, and let $F$ be the set of the integers $n$ with
$T^t(n)=u$ and $E_t(n)=s$. On $F$, $n+S_t(n)$ has one value $g$.

**Lemma 3.1 (shells).** For an integer $H\ge0$, the $n\in F$ with
$2^H\le S_t(n)<2^{H+1}$ lie in a set of $2^H$ consecutive integers, and
each of them has

$$
s\ \ge\ H-1+\beta\,O_H(n). \tag{3.1}
$$

The $n\in F$ with $S_t(n)<1$ number at most 1.

*Proof.* $n=g-S_t(n)$ lies in $(g-2^{H+1},\,g-2^H]$, and in
$(g-1,g]$ when $S_t(n)<1$. Let $o=O_H(n)$. The even positions below
$H$ number $H-o$ and contribute at most $2^{H-o}-1$ to $S_t(n)$. The
other $s-(H-o)$ even positions are at least $H$; the term of index $j$
at a position $p\ge H$ is $2^{p-\alpha O_p(n)}$, and
$p-\alpha O_p(n)\le H-\alpha o+(j-(H-o))$, because between $H$ and $p$
the quantity $p-\alpha O_p$ grows by at most the number of even
positions there. So these terms sum to less than
$2^{H-\alpha o}2^{s-(H-o)}=2^{s-\beta o}$, and

$$
2^H\le S_t(n)<2^{H-o}+2^{s-\beta o}.
$$

If $o\ge1$ this gives $2^{H-1}<2^{s-\beta o}$. If $o=0$ the first $H$
positions are even and $s\ge H$. $\blacksquare$

**The bound for $v>z_0$.** By Lemma 3.1 and the correspondence
between the integers of a set of $2^H$ consecutive integers and the
words of $H$ parities, the shell of $H$ holds at most
$\sum_o\binom Ho$ starts, the sum over the $o$ with
$s\ge H-1+\beta o$. For $v>1$ each such $o$ has
$v^{-s}\le v\,v^{-H}v^{-\beta o}$, so

$$
v^{-s}\,\#\{\text{shell }H\}\le v\Bigl(\frac{1+v^{-\beta}}v\Bigr)^H .
$$

For $v>z_0$ the ratio is below 1. Summing over $H\ge0$ and adding the
start with $S_t<1$:
$|F|\le1+v^{s+1}/(1-(1+v^{-\beta})/v)$.

**The lower bound.** Let $m\ge1$ and $H=3m$. The integers of
$[0,2^H)$ whose first $H$ parities have $m$ odd letters number
$\binom{3m}m$. Each has $0\le T^H(n)<3^m$. The left inequality is
clear. For the right one, $n-2^H$ has the same first $H$ parities as
$n$, so the same staircase $S_H$, and Lemma 0.1 (i) gives
$T^H(n-2^H)=T^H(n)-3^m$; this is negative because $T$ sends negative
integers to negative integers. So some $u$ is $T^H(n)$ for at
least $\binom{3m}m3^{-m}$ of them. The term $\binom{3m}m(1/3)^m(2/3)^{2m}$
is the largest of the $3m+1$ terms of a binomial law with sum 1, so
$\binom{3m}m3^{-m}\ge(3/2)^{2m}/(3m+1)$. These starts have
$E_H=2m$. $\blacksquare$

## 4. The entropy bound

**Theorem 4.1.** $\limsup_{s\to\infty}\tfrac1s\log_2\widehat M_s\le\gamma$.

Since $M_s\le\widehat M_s$, this gives the second bound of (c) and
clause (d): for $v>2^\gamma$ the inequality $\widehat M_s\le v^s$ holds
for every large $s$, and the constant covers the others.

**Lemma 4.2.** $\gamma<\tfrac23$.

*Proof.* $H_2$ is concave, and its tangent at $p=\tfrac27$ is
$\log_2\tfrac75+p\log_2\tfrac52$. With
$\log_2\tfrac75<\tfrac{243}{500}$, $\log_2\tfrac52<\tfrac{661}{500}$
and $\alpha>\tfrac{19}{12}$, for $0\le p\le1/\alpha$:

$$
H_2(p)(1-\alpha p)\le\Bigl(\frac{243}{500}+\frac{661}{500}p\Bigr)\Bigl(1-\frac{19}{12}p\Bigr)<\frac23(1-p),
$$

the last because the difference of the two sides is a quadratic in $p$
with negative leading coefficient and negative discriminant.
$\blacksquare$

*Proof of Theorem 4.1.* Let $\mu$ be the upper limit; by (0.1),
$\mu\le1$. Suppose $\mu>\gamma$. For every $\epsilon>0$ there is
$B_\epsilon$ with

$$
\widehat M_e\le B_\epsilon2^{(\mu+\epsilon)e}\qquad\text{for every }e\ge0. \tag{4.1}
$$

Let $\pi_0<\pi_1$ be the two solutions of $H_2(\pi)=\mu/2$ in $(0,1)$,
and put

$$
\delta=\frac{(1-\pi_1)(1-\gamma/\mu)}{4\alpha}>0,\qquad
J=\Bigl\lceil\frac2{\mu\delta}\Bigr\rceil+1,\qquad
\kappa_j=\frac\mu2(\alpha\pi_0)^j .
$$

Below, $s$ runs through a sequence tending to infinity along which
$\widehat M_s\ge2^{\mu s-o(s)}$; $\epsilon>0$ is small in terms of
$\mu$ and $J$; the terms $O(\cdot)$ and $o(\cdot)$ are for $s\to\infty$
with constants that depend on $\mu$, $J$ and $\epsilon$ only; and
$L=\log_2s$.

*A shell.* Take $t$ and an interval $X$ of length 1 with
$\widehat M_s$ integers $n$ such that $E_t(n)=s$ and $n+S_t(n)\in X$.
Those with $S_t(n)<1$ number at most 3. For $0\le H<s$, those with
$2^H\le S_t(n)<2^{H+1}$ lie in a real interval of length $2^H+1$, so in
a set $I_0$ of $2^{H+2}$ consecutive integers. Fix an $H$ for which
they are the most numerous, and call their set $F_0$. Then
$|F_0|\ge2^{\mu s-o(s)}$, and so $H\ge\mu s-o(s)$. Put $h_0=H+2$.

*A large term.* For an integer $n$ write
$\varphi(\tau)=\tau-\alpha O_\tau(n)$. For $\tau\le\tau'$,

$$
\varphi(\tau')-\varphi(\tau)\le E_{\tau'}(n)-E_\tau(n), \tag{4.2}
$$

because an odd position lowers $\varphi$ and an even one raises it by
1. For $n\in F_0$, $S_t(n)\ge2^H$ is a sum of $s$ terms
$2^{\varphi(p)}$ over the even positions $p<t$. So $n$ has an even
position $\tau<t$ with $\varphi(\tau)\ge H-L$. Call such a position
*large*.

*Stages.* For $j=0,1,\ldots$ we define times $t_j$, widths $h_j$,
families $F_j$ and integers $o_j$, as long as $t_j+h_j\le t$. Start
with $t_0=0$. At stage $j$:

- the states $T^{t_j}(n)$, $n\in F_j$, lie in a set $I_j$ of
  $2^{h_j}$ consecutive integers;
- every $n\in F_j$ has the same number $A_j=o_0+\cdots+o_{j-1}$ of
  odd positions below $t_j$, so the same number $e_j=t_j-A_j$ of even
  ones. Put $s_j=s-e_j$.

If $t_j+h_j\le t$, let $o_j$ be a most frequent value, over
$n\in F_j$, of the number of odd positions in $[t_j,t_j+h_j)$, let
$F_{j+1}$ be the set of the $n\in F_j$ with that value, and put

$$
t_{j+1}=t_j+h_j,\qquad h_{j+1}=\lceil\alpha o_j\rceil+2 .
$$

Then $|F_{j+1}|\ge|F_j|/(h_j+1)$. The states at $t_{j+1}$ lie in a set
of $2^{h_{j+1}}$ consecutive integers: by Lemma 0.1 (i) and (ii), two
integers $y,y'$ of $I_j$ with $o_j$ odd letters among their first
$h_j$ have

$$
|T^{h_j}(y)-T^{h_j}(y')|<3^{o_j}2^{-h_j}\bigl(2^{h_j}+2^{h_j-o_j}\bigr)\le2\cdot3^{o_j}.
$$

Since $h_{j+1}=\alpha o_j+\theta_j$ with $2\le\theta_j<3$, the number
$h_j+t_j-\alpha A_j$ grows by $\theta_j$ at each stage. It is $H+2$ at
$j=0$, so

$$
H-h_j+2\ \le\ \varphi(t_j)=t_j-\alpha A_j\ \le\ H-h_j+3j+2\qquad(n\in F_j). \tag{4.3}
$$

Also $h_0\le s+1$ and $h_{j+1}\le\alpha h_j+3$, so $h_j=O(s)$ for
$j\le J$.

*A count.* Let $F\subseteq F_j$ be a family, and $Y$ the set of the
states at $t_j$ of its members. The members of $F$ with a given state
$y$ have
$E_{t_j}=e_j$ and $T^{t_j}=y$, so they number at most
$M_{e_j}\le\widehat M_{e_j}$. By (4.1),

$$
|F|\le|Y|\,B_\epsilon\,2^{(\mu+\epsilon)e_j}. \tag{4.4}
$$

If $|F|\ge2^{\mu s-o(s)}$, this gives
$\mu s_j\le\log_2|Y|+\epsilon s+o(s)$.

*Induction.* We prove for $j=0,1,\ldots,J$, for large $s$:

- **(A$_j$)** stage $j$ is reached, and $h_j\ge\kappa_js$;
- **(B$_j$)** every $n\in F_j$ has a large position $\tau\ge t_j$.

For $j=0$: $h_0\ge\mu s-o(s)\ge\kappa_0s$, and (B$_0$) was shown.
Assume (A$_j$) and (B$_j$) with $j<J$.

*The remaining even positions.* For $n\in F_j$ and its large position
$\tau\ge t_j$, (4.2) and (4.3) give
$H-L\le\varphi(\tau)\le H-h_j+3j+2+s_j$. So

$$
s_j\ \ge\ h_j-L-3j-2 . \tag{4.5}
$$

*The clock does not end in the block.* Suppose $l=t-t_j<h_j$. Let
$n\in F_j$, and let $\tau=t_j+m$ be a large position, with $v$ odd
positions in $[t_j,\tau)$. Then
$H-L\le\varphi(\tau)=\varphi(t_j)+m-\alpha v$, and (4.3) gives

$$
\alpha v+(h_j-m)\le L+3j+2=:V. \tag{4.6}
$$

Since $m<l$, the positions of $[t_j,t)$ hold at most $V$ odd ones, and
$h_j-l<V$. An integer of $I_j$ is one of at most $2^{h_j-l}$ with its
residue modulo $2^l$, and its first $l$ parities are fixed by that
residue. So the states at $t_j$ of the members of $F_j$ number at most
$2^V\sum_{v\le V}\binom lv\le2^V(l+1)^V=2^{O(L^2)}$. By (4.4),
$\mu s_j\le\epsilon s+o(s)$. With (4.5) and (A$_j$) this gives
$\mu\kappa_js\le\epsilon s+o(s)$, which is false for
$\epsilon<\mu\kappa_J$ and large $s$. So $t_j+h_j\le t$, and stage
$j+1$ is reached.

*The entropy of the block.* The states at $t_j$ of the members of
$F_{j+1}$ are integers of $I_j$ whose first $h_j$ parities have $o_j$
odd letters, so they number at most
$\binom{h_j}{o_j}\le2^{h_jH_2(p_j)}$, $p_j=o_j/h_j$. Since
$|F_{j+1}|\ge|F_0|/\prod_{i\le j}(h_i+1)=2^{\mu s-o(s)}$, (4.4) gives

$$
\mu s_j\le h_jH_2(p_j)+\epsilon s+o(s). \tag{4.7}
$$

With (4.5) and (A$_j$): $H_2(p_j)\ge\mu-\epsilon/\kappa_j-o(1)\ge\mu/2$
for $\epsilon\le\mu\kappa_J/4$ and large $s$. So
$\pi_0\le p_j\le\pi_1$, and $h_{j+1}\ge\alpha p_jh_j\ge\kappa_{j+1}s$:
this is (A$_{j+1}$).

*The large position moves on.* Suppose some $n\in F_{j+1}$ has no large
position at or after $t_{j+1}$. By (B$_j$) it has one in
$[t_j,t_{j+1})$, at $\tau=t_j+m$ with $m<h_j$, and (4.6) holds. The
block $[t_j,t_{j+1})$ has $v$ odd positions before $\tau$ and at most
$h_j-m$ after it, so $o_j\le V$ and $p_j\le V/(\kappa_js)$, below
$\pi_0$ for large $s$. This contradicts the last paragraph. So
(B$_{j+1}$) holds.

*The ratio decreases.* Put $r_j=s_j/h_j$ for $j\le J$. The inequality
(4.5) uses only (B$_j$), so it holds for every $j\le J$; with (A$_j$)
it gives $r_j\ge1-o(1)$ for every $j\le J$. For $j<J$, (4.7) gives
$\mu r_j\le H_2(p_j)+\epsilon'$ with
$\epsilon'=\epsilon/\kappa_J+o(1)$; in particular $r_j\le2/\mu$. The
block $j$ holds $h_j-o_j$ even positions, so

$$
r_{j+1}=\frac{s_j-h_j+o_j}{\alpha o_j+\theta_j}
=\frac{r_j-1+p_j}{\alpha p_j}+o(1),
\qquad
r_j-r_{j+1}=\frac{1-p_j-(1-\alpha p_j)\,r_j}{\alpha p_j}+o(1).
$$

If $p_j\le1/\alpha$, then
$(1-\alpha p_j)r_j\le(1-\alpha p_j)(H_2(p_j)+\epsilon')/\mu\le(\gamma(1-p_j)+\epsilon')/\mu$,
by the definition of $\gamma$. If $p_j>1/\alpha$, then
$(1-\alpha p_j)r_j\le0$. In both cases the numerator is at least
$(1-p_j)(1-\gamma/\mu)-\epsilon'/\mu\ge(1-\pi_1)(1-\gamma/\mu)/2$ for
small $\epsilon$ and large $s$. With $\alpha p_j\le\alpha$:

$$
r_j-r_{j+1}\ \ge\ 2\delta-o(1)\ \ge\ \delta .
$$

So $r_J\le r_0-J\delta\le2/\mu-J\delta<0$, against $r_J\ge1-o(1)$. This
contradiction proves $\mu\le\gamma$. $\blacksquare$

The order of the choices is: $\mu$; then $\pi_0$, $\pi_1$, $\delta$,
$J$ and the $\kappa_j$; then $\epsilon$; then $s$.

## 5. Three bounds for the mixed moment on the first interval

Here $I=[0,2^h)$. The start 0 has $E_q(0)=q$. For a positive
$n<2^h$, $b(n)\le h$, and
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives, for large $h$:

- by its clause (b), $E_{7h}(n)>(\log_2h)/100$, since
  $7h\ge5(1+h)$ and $7h\ge2^{1000}$;
- by its clause (c), with $\log_2U\le\log_2h+7$:
  $E_N(n)\ge c_\eta(\log_2h)^2$ at $N=\lceil h^{1+\eta}\rceil$, with
  $c_\eta=((1+\eta)^2-1)/800$, and $E_{h^{64}}(n)\ge(\log_2h)^2$.

In each sum below, the starts with a given number $s$ of even
positions are counted by sections 2 to 4, and the sum over $s$ starts
at these floors. That is the only use of L13534.

**The polynomial clock.** Fix $\eta$, let $K=K_\eta\ge1$ be the
constant of (b), $N=\lceil h^{1+\eta}\rceil$ and $z_\eta=2K$. At most
$K^{s+1}$ starts have $E_N=s$, so

$$
\sum_{0\le n<2^h}z_\eta^{-E_N(n)}\le(2K)^{-N}+\sum_{s\ge c_\eta(\log_2h)^2}K\,2^{-s}
\le e^{-c\ln^2h}.
$$

**Proof of (e1).** For $k=3$,
$a_3\le(h+3)(\alpha^2+\alpha+1)<5.1(h+3)\le7h$ for $h\ge9$. By (0.2),
at most $3(s+1)\,2^s(7h+1)^{s/3}\le3(s+1)(4h^{1/3})^s$ starts have
$E_{7h}=s\le h$. So the starts with $1\le E_{7h}\le h$ contribute at
most

$$
\sum_{s>(\log_2h)/100}3(s+1)\bigl(4h^{-1/6}\bigr)^s .
$$

For $h\ge2^{24}$ the ratio is at most $h^{-1/12}\le\tfrac14$, and the
sum is at most $h^{-(\log_2h)/1300}$ for large $h$. The starts with
$E_{7h}>h$ contribute at most $2^hh^{-h/2}$, and the start 0
contributes $h^{-7h/2}$. $\blacksquare$

**Proof of (e2).** Fix $v$ with $2^\gamma<v<\tfrac85$, and let
$s\le3h/2$. By Lemma 0.1 (i), for a start with $E_{7h}(n)=s$,

$$
n+S_{7h}(n)=2^{7h}3^{-(7h-s)}\bigl(T^{7h}(n)+1\bigr)-1 .
$$

As $T^{7h}(n)$ runs through $J$, the right side runs through an
interval of length at most
$2^{7h-\alpha(7h-s)+17h/10}\le2^{-(11\alpha/2-87/10)h}\le1$, because
$\alpha>\tfrac{19}{12}$ gives $\tfrac{11}2\alpha>\tfrac{87}{10}$. So
these starts number at most $\widehat M_s\le\widehat C_vv^s$, by (d).
The positive starts with $E_{7h}\le3h/2$ contribute at most

$$
\sum_{s>(\log_2h)/100}\widehat C_v\Bigl(\frac{5v}8\Bigr)^s
\le\frac{\widehat C_v}{1-5v/8}\,h^{-\log_2(8/(5v))/100},
$$

which is at most $h^{-\log_2(8/(5v))/200}$ for large $h$. The starts
with $E_{7h}>3h/2$ contribute at most
$2^h(8/5)^{-3h/2}$, which is exponentially small because
$(8/5)^3>4$; the start 0 contributes $(8/5)^{-7h}$. $\blacksquare$

**Proof of (e3).** $E_q(n)$ does not decrease with $q$, so let
$q=N=h^{64}$. Put $v=\tfrac{127}{80}$ and $w=\tfrac{15999}{10000}$;
then $2^\gamma<2^{2/3}<v<w<\tfrac85$, and by (c) there is $C_v$ with
$M_i\le C_vv^i$.

*Wider stretches.* Put $a'_0=0$ and
$a'_{j+1}=\lceil\alpha a'_j\rceil+3h+2$. For every $s\le3h$,
$3^{a'_j}(2^h+2^s)\le2^{a'_{j+1}}$, so Corollary 1.1 applies to each
stretch $[a'_{j-1},a'_j)$ with $3h$ in the place of $s$. Let $k$ be the
largest index with $a'_k\le N$, and

$$
W_h=\sum_{j=1}^k\frac1{\ln(a'_j+1)} .
$$

Since $3h(\alpha^j-1)\le(\alpha-1)a'_j\le(3h+3)(\alpha^j-1)$, we have
$\ln(a'_j+1)\le\ln h+j\ln\alpha+c_0$ and
$(k+1)\ln\alpha\ge63\ln h-c_0$ for an absolute $c_0$. Comparing the sum
with an integral,

$$
W_h\ \ge\ \frac1{\ln\alpha}\,\ln\frac{64\ln h-c_0}{\ln h+c_0+\ln\alpha}\ \longrightarrow\ \frac{\ln64}{\ln\alpha}=9.03\ldots
$$

So $W_h>9$ for large $h$.

*A cheap stretch.* Let a start have $s$ even positions below $N$,
$1\le s\le3h$; let $i_j$ be the number of those below $a'_j$, and
$s_j=i_j-i_{j-1}$. Then for some $1\le j\le k$,

$$
v^{\,i_{j-1}}\,(a'_j+1)^{s_j}\le w^s . \tag{5.1}
$$

Suppose not. Put $d_j=s\ln w-i_j\ln v$; then $d_0=s\ln w$ and
$d_j\ge s\ln(w/v)>0$. The failure of (5.1) at $j$ says
$s_j\ln(a'_j+1)>d_{j-1}$, so

$$
d_j=d_{j-1}-s_j\ln v<d_{j-1}\Bigl(1-\frac{\ln v}{\ln(a'_j+1)}\Bigr),
\qquad\text{and}\qquad
s\ln\frac wv\le d_k<s\ln w\cdot e^{-W_h\ln v}.
$$

But $v^9>64$, so $e^{-W_h\ln v}<\tfrac1{64}$; $\ln w<\tfrac{12}{25}$;
and $\ln\tfrac wv\ge\tfrac{w-v}w=\tfrac{124}{15999}>\tfrac{12}{25\cdot64}$.
This is a contradiction.

*The count.* Fix $j\le k$ and $i\le s$. A set of at most $r$ positions
of the stretch $j$ is a sorted list of $r$ entries among at most
$a'_j+1$ values, with padding. So the words on the stretch that satisfy
(5.1) with $i_{j-1}=i$ number at most $w^s/v^i$, and by Corollary 1.1
each of them, with $i$, accounts for at most $M_i\le C_vv^i$ starts.
Summing over $j$ and $i$: at most $C_vk(s+1)w^s$ starts of $[0,2^h)$
have exactly $s$ even positions below $N$, for $1\le s\le3h$.

*The sum.* With $k=O(\ln h)$ and $w/(8/5)=1-\tfrac1{16000}$, the
positive starts with $E_N\le3h$ contribute at most

$$
\sum_{s\ge(\log_2h)^2}C_vk(s+1)\Bigl(1-\frac1{16000}\Bigr)^s\le e^{-\ln^2h/10^4}
$$

for large $h$. The starts with $E_N>3h$ contribute at most
$2^h(8/5)^{-3h}$, and the start 0 contributes $(8/5)^{-N}$.
$\blacksquare$

**The mirror interval.** The start $-1$ is fixed by $T$ and has no
even position. So on $[-2^h,-1]$ each of the sums of (e) is at least
1, with $J\ni-1$ in (e2).

**In terms of the mixed mass.** With $a_q(n)=q-E_q(n)$ the number of
odd terms, $\sum_nz^{a_q(n)}=z^q\sum_nz^{-E_q(n)}$. So (e) says that on
the first interval the mixed mass is below $z^q$, the contribution of
the single start $-1$ on the mirror interval, by a factor
$e^{-c\ln^2h}$ or $h^{-c}$. The free value
$2^h\bigl(\tfrac{1+z}2\bigr)^q$ is smaller than $z^q$ by a factor
exponential in $h$ at these clocks, so (e) is far from the estimate
$M(z,L,\epsilon)$ of
[[research/g1_tower/mixed_mass_past_bit_length/_index|the page on the mixed mass]].

## 6. What was checked by program

The [[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/evidence/_index|evidence]]
checks Lemma 0.1 on integers of both signs in exact rationals; clause
(a) and the bound (0.2) by enumeration on small intervals of both
signs; the fibers at small sizes, by enumeration, against $2^s$, the
shell inequality (3.1) and the lower bound of (c); an enclosure of
$\gamma$ and of $z_0$ in ball arithmetic, and the quadratic of Lemma
4.2; the step of the stages that bounds the spread of the images; and
the numbers of section 5. It lists the largest fibers found as data.
Theorem 4.1 and clause (e) concern large sizes and are not tested.

## 7. What the argument uses, and what it does not give

**Uses.** Clause (A) of L118, for the words of a set of consecutive
integers, in sections 3 and 4. L13534, clauses (b) and (c), in section
5 only, for the least number of even positions of a positive start.

**Does not give.**

- **No bound for the mixed mass at a fixed tilt and a clock
  proportional to $h$.** (e1) has the tilt $\sqrt h$; (e2) bounds the
  mass that reaches one interval of endpoints; (e3) has the clock
  $h^{64}$. The whole sum at the tilt $\tfrac85$ and the clock $7h$ is
  not bounded here.
- **Not the estimate $M(z,L,\epsilon)$, and not the critical moment of
  L13535.** The bounds of (e) are below the weight of the single start
  $-1$, not below the free value.
- **No count of the endpoints.** Clauses (c) and (d) bound the starts
  that reach one endpoint, or one short interval of endpoints. They do
  not bound the number of endpoints, or of such intervals, that the
  starts with few even positions reach.
- **No value for the growth rate of the fibers.** It lies in
  $[\log_2\tfrac32,\gamma]=[0.5849\ldots,0.6611\ldots]$.
- **Nothing effective in (c), (d) and (e).** The constants $C_v$,
  $\widehat C_v$, $c$ and $h_0$ are not computed: Theorem 4.1 is proved
  by contradiction.
