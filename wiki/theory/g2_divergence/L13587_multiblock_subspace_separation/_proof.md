---
name: theory/g2_divergence/L13587_multiblock_subspace_separation/_proof
desc: |
  Proof of L13587: inductive auxiliary exclusion P(k) using the finite-place
  rational Subspace Theorem in dimension k + 1 at S = {inf, 2, 3}, and
  deduction of multi-block separation from P(k).
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13587_multiblock_subspace_separation/_proof

[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|..]]

***

We import Schlickewei's finite-place version of Schmidt's Subspace
Theorem, as stated by
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier (2005)]]
(printed p. 741): for a fixed finite set of places $S$ containing
$\infty$, fixed dimension $r\ge2$, fixed linearly independent rational
linear forms $L_{1,v},\dots,L_{r,v}$ ($v\in S$), and fixed $\delta>0$,
all nonzero integer vectors $x\in\mathbb Z^r$ (not required to be
primitive) satisfying

$$
\prod_{v\in S}\prod_{i=1}^r |L_{i,v}(x)|_v\le\|x\|_\infty^{-\delta}
$$

lie in finitely many proper rational subspaces of $\mathbb Q^r$.

## 1. The $\{2,3\}$-free part and inductive hypothesis $\mathcal P(k)$

For any nonzero integer $z$, write $[z]:=|z|\,|z|_2\,|z|_3\in\mathbb Z_{\ge1}$
for the $\{2,3\}$-free part of $|z|$. Note three immediate properties:

- $[z]\ge1$ for every $z\in\mathbb Z\setminus\{0\}$;
- $[yz]\le|y|[z]$ for all $y,z\in\mathbb Z\setminus\{0\}$ (since
  $|y|_2,|y|_3\le1$);
- $[2^a 3^b z]=[z]$ for all integers $a,b\ge0$.

We prove by induction on $k\ge0$ the following auxiliary statement
$\mathcal P(k)$:

> For every fixed $C>0$, $\varepsilon>0$, and $M\ge1$, there exists
> $B_1=B_1(k,C,\varepsilon,M)$ such that for every real $B\ge B_1$,
> there is **no** power of two $Q=2^{e_2}\ge1$ ($e_2\in\mathbb Z_{\ge0}$)
> and tuple $(U,T_1,\dots,T_k)\in(\mathbb Z\setminus\{0\})^{k+1}$
> satisfying:
>
> - **(i)** $Q\mid(U+T_1+\cdots+T_k)$;
> - **(ii)** $\max_{1\le m\le k}|T_m|/|U|\le M\,2^{-\varepsilon B}$
>   (vacuous when $k=0$);
> - **(iii)** $\max(|U|,|T_1|,\dots,|T_k|)\le M\,2^{CB}$;
> - **(iv)** $(|U|\,|U|_3)\,Q^{-1}\prod_{m=1}^k[T_m]\le M\,2^{-\varepsilon B}$.

## 2. Base case $k=0$

When $k=0$, condition (i) says $Q\mid U$ with $U\ne0$, so
$|U|_2\le Q^{-1}$. By definition of $[U]$,

$$
(|U|\,|U|_3)\,Q^{-1}\ge|U|\,|U|_2\,|U|_3=[U]\ge1,
$$

contradicting (iv) whenever $B>\varepsilon^{-1}\log_2 M$. Thus
$\mathcal P(0)$ holds with $B_1(0,C,\varepsilon,M):=\varepsilon^{-1}\log_2 M+1$.

## 3. Inductive step ($k\ge1$, assuming $\mathcal P(0),\dots,\mathcal P(k-1)$)

Suppose $(U,T_1,\dots,T_k)\in(\mathbb Z\setminus\{0\})^{k+1}$ satisfies
(i)–(iv). Put $x=(U,T_1,\dots,T_k)\in\mathbb Z^{k+1}\setminus\{0\}$, so
$\|x\|_\infty\ge1$. When $B>\varepsilon^{-1}\log_2(kM+1)$, condition
(ii) forces $\sum_{m=1}^k|T_m|\le kM\,2^{-\varepsilon B}|U|<|U|$, so
$U+T_1+\cdots+T_k\ne0$.

At $S=\{\infty,2,3\}$, define three linearly independent systems of
$k+1$ rational linear forms in $x$ (each of determinant $1$):

- at $v=\infty$: $U, T_1,\dots,T_k$;
- at $v=3$: $U, T_1,\dots,T_k$;
- at $v=2$: $U+T_1+\cdots+T_k, T_1,\dots,T_k$.

Since $Q=2^{e_2}$ divides $U+T_1+\cdots+T_k$, we have
$|U+T_1+\cdots+T_k|_2\le Q^{-1}$. Multiplying all $3(k+1)$ absolute
values gives

$$
\prod_{v\in\{\infty,2,3\}}\prod_{i=1}^{k+1}|L_{i,v}(x)|_v
\le(|U|\,|U|_3)\,Q^{-1}\prod_{m=1}^k(|T_m|\,|T_m|_2\,|T_m|_3)
=(|U|\,|U|_3)\,Q^{-1}\prod_{m=1}^k[T_m]
\le M\,2^{-\varepsilon B}.
$$

By (iii), $1\le\|x\|_\infty\le M\,2^{CB}$. Set $\delta:=\varepsilon/(2C)>0$.
Whenever $B\ge\frac{2}{\varepsilon}(1+\frac{\varepsilon}{2C})\log_2 M$,
we have $M^{1+\varepsilon/(2C)}\le 2^{(\varepsilon/2)B}$, hence

$$
M\,2^{-\varepsilon B}\le(M\,2^{CB})^{-\varepsilon/(2C)}\le\|x\|_\infty^{-\delta}.
$$

By the finite-place rational Subspace Theorem in dimension $k+1$ (for
these fixed forms and fixed $\delta$), every such $x$ lies in one of
finitely many proper rational subspaces, each cut out by a fixed
nonzero integer linear relation

$$
\lambda_0 U+\lambda_1 T_1+\cdots+\lambda_k T_k=0
\qquad(\lambda_0,\dots,\lambda_k\in\mathbb Z,\text{ not all }0).
$$

Fix one such subspace. If $\lambda_0\ne0$, dividing by $|U|$ and
applying (ii) yields

$$
1\le|\lambda_0|\le\sum_{m=1}^k|\lambda_m|\frac{|T_m|}{|U|}
\le\left(\sum_{m=1}^k|\lambda_m|\right)M\,2^{-\varepsilon B},
$$

which is impossible once
$B>\varepsilon^{-1}\log_2\bigl(M\sum_{m=1}^k|\lambda_m|+1\bigr)$.

Hence $\lambda_0=0$, so $\sum_{m=1}^k\lambda_m T_m=0$ with not all
$\lambda_m$ zero. Pick an index $j\in\{1,\dots,k\}$ with
$\lambda_j\ne0$. Multiplying $Q\mid(U+\sum_{m=1}^k T_m)$ by $\lambda_j$
and substituting $\lambda_j T_j=-\sum_{m\ne j}\lambda_m T_m$ yields

$$
Q\;\Big|\;\lambda_j U+\sum_{m\ne j}(\lambda_j-\lambda_m)T_m.
$$

Let $S':=\{m\in\{1,\dots,k\}\setminus\{j\}:\lambda_m\ne\lambda_j\}$,
put $k':=|S'|\le k-1$, $U':=\lambda_j U\ne0$, and
$T'_m:=(\lambda_j-\lambda_m)T_m\ne0$ for $m\in S'$. Set
$A:=|\lambda_j|+\sum_{m\ne j}|\lambda_j-\lambda_m|\ge1$ and
$M':=M|\lambda_j|\prod_{m\in S'}|\lambda_j-\lambda_m|+MA$ (taking the
empty product to be $1$). Then $(U',(T'_m)_{m\in S'})$ satisfies:

- **(i$'$)** $Q\mid(U'+\sum_{m\in S'}T'_m)$;
- **(ii$'$)** for every $m\in S'$, since $|\lambda_j|\ge1$ and
  $|\lambda_j-\lambda_m|\le A$,
  $|T'_m|/|U'|=\frac{|\lambda_j-\lambda_m|}{|\lambda_j|}\frac{|T_m|}{|U|}\le M A\,2^{-\varepsilon B}\le M' 2^{-\varepsilon B}$;
- **(iii$'$)** $\max(|U'|,|T'_m|)\le A M\,2^{CB}\le M' 2^{CB}$;
- **(iv$'$)** using $|\lambda_j|_3\le1$ (so
  $|U'|\,|U'|_3\le|\lambda_j|\,|U|\,|U|_3$),
  $[T'_m]\le|\lambda_j-\lambda_m|[T_m]$, and $[T_m]\ge1$ for every
  dropped index $m\notin S'$ (including $m=j$),

  $$
  (|U'|\,|U'|_3)\,Q^{-1}\prod_{m\in S'}[T'_m]
  \le\left(|\lambda_j|\prod_{m\in S'}|\lambda_j-\lambda_m|\right)
  (|U|\,|U|_3)\,Q^{-1}\prod_{m=1}^k[T_m]
  \le M'\,2^{-\varepsilon B}.
  $$

By the induction hypothesis $\mathcal P(k')$, no such tuple exists once
$B\ge B_1(k',C,\varepsilon,M')$. Taking $B_1(k,C,\varepsilon,M)$ to be
the maximum over the finitely many subspaces of these thresholds and
the preliminary thresholds completes the induction.

## 4. Deduction of the theorem

Suppose $d=\sum_{m=1}^k c_m d_m\ne0$ and $\|\theta d\|\le 1/H_0$. Let
$r_0\in\mathbb Z$ satisfy $r_0\equiv Q' d\pmod Q$ and $|r_0|\le Q/2$;
then $|r_0|/Q=\|\theta d\|\le 1/H_0$, so $|r_0|\le Q/H_0$. Since
$P_3 r_0\equiv P_3 Q' d\equiv d\pmod Q$, we have $P_3 r_0-d=Q a'$ for
some integer $a'$.

If $r_0=0$, then $Q\mid d$, so $|d|\ge Q$ because $d\ne0$. Yet
hypothesis (2) gives
$|d|\le\sum_{m=1}^k c_m D_m\le K\,2^{-\varepsilon B}Q<Q$ once
$B>\varepsilon^{-1}\log_2 K$, a contradiction. Hence $r_0\ne0$.

Set $U:=P_3 r_0\ne0$ and $T_m:=-c_m d_m\ne0$ for $1\le m\le k$. We
verify (i)–(iv) with $M=1$:

- **(i)** $U+T_1+\cdots+T_k=P_3 r_0-d=Q a'$ is divisible by $Q$.
- **(ii)** Since $|r_0|\ge1$, $|U|\ge P_3$, so
  $|T_m|/|U|\le c_m D_m/P_3\le 2^{-\varepsilon B}$ by hypothesis (2).
- **(iii)** Since $Q>1$, $P_3>1$, and $B>0$, $|U|=P_3|r_0|<P_3 Q\le 2^{CB}$
  and $|T_m|\le c_m D_m<P_3<P_3 Q\le 2^{CB}$.
- **(iv)** Because $P_3=3^{e_3}$,
  $|U|\,|U|_3=(P_3|r_0|)(P_3^{-1}|r_0|_3)=|r_0|\,|r_0|_3\le|r_0|\le Q/H_0$.
  Because $c_m=2^{a_m}3^{b_m}$, $[T_m]=[d_m]\le|d_m|\le D_m$. Therefore,
  by hypothesis (1),

  $$
  (|U|\,|U|_3)\,Q^{-1}\prod_{m=1}^k[T_m]
  \le\frac{1}{H_0}\prod_{m=1}^k D_m\le 2^{-\varepsilon B}.
  $$

Setting
$B_0(K,C,\varepsilon):=\max\bigl(\varepsilon^{-1}\log_2 K+1,\,\max_{1\le k\le K}B_1(k,C,\varepsilon,1)\bigr)$
contradicts $\mathcal P(k)$ for all $B\ge B_0$. Hence $d=0$. $\square$
