---
name: berg_meinardus_1995_collatz_functional_equations/operator_t
title: "The operator T of the right-hand side of (22) (pp. 15–16)"
desc: |
  Berg–Meinardus (1995), read on the page images: the print writes
  2Th(z) for the right-hand side of its equation (22), so that Th(z)
  is (1/3z) times the sum of lambda^nu h(lambda^nu z^2), and gives
  T on z^(2n-1)/(1-z^(2n-1)) by the residue of n modulo 3. It is
  the odd-branch term of the functional equation (18). The print
  names no space, norm, adjoint or index for it.
tags: []
sources: []
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:05:00Z
---

# The operator T of the right-hand side of (22) (pp. 15–16)

[[berg_meinardus_1995_collatz_functional_equations/_index|Source digest]]

***

## Statement

**Source.** L. Berg and G. Meinardus, *The 3n+1 Collatz Problem and
Functional Equations*, Rostock. Math. Kolloq. 48 (1995), 11–18, Section 3,
from the foot of p. 15 to the first line of p. 16. The operator has no
number or title in the print. The edition read is identified on the
[[berg_meinardus_1995_collatz_functional_equations/_index|source card]].

**Context** (p. 15). With $\lambda=e^{2\pi i/3}$, the print replaces $z$ by
$-z$ in the functional equation (18) and finds it equivalent, for $|z|<1$,
to the system

$$
h(z)+h(-z)=2h(z^2),\qquad
h(z^3)-h(-z^3)=\frac2{3z}\sum_{\nu=0}^{2}\lambda^\nu h(\lambda^\nu z^2)
$$

(displays (21) and (22)). It gives the general solution of (21) as
$h(z)=c_0+\sum_{n\ge1}c_n\frac{z^{2n-1}}{1-z^{2n-1}}$ with arbitrary
constants $c_n$, "so far as the series converges for $|z|<1$".

**The operator** (p. 15). The print writes $2Th(z)$ for the right-hand side
of (22): "It may be useful to know that the right–hand side of (22), if we
denote it by $2Th(z)$, has the property" that follows. So

$$
Th(z)=\frac1{3z}\sum_{\nu=0}^{2}\lambda^\nu h(\lambda^\nu z^2).
$$

**Its values on the terms of the solution of (21)** (pp. 15–16). For
$n\ge1$,

- $T\frac{z^{2n-1}}{1-z^{2n-1}}=\frac{z^{4n-3}}{1-z^{12n-6}}$ when
  $n\equiv0$ modulo 3;
- $T\frac{z^{2n-1}}{1-z^{2n-1}}=\frac{z^{8n-5}}{1-z^{12n-6}}$ when
  $n\equiv1$ modulo 3;
- $T\frac{z^{2n-1}}{1-z^{2n-1}}=0$ when $n\equiv2$ modulo 3.

The print adds: "In any case, it is a holomorphic function of $z^3$ for
$|z|<1$" (p. 16).

**What the print does not give.** $T$ is introduced by that one sentence.
The print names no domain or space for it beyond the functions on the unit
disk it is applied to, and no norm, adjoint, spectrum, kernel or index; it
does not iterate it and does not relate it to the cycles of the map. It is
not used again after p. 16.

**In coefficients** (the corpus's reading, checked here). For
$h(z)=\sum_{n\ge0}h_nz^n$ on the unit disk, the sum over $\nu$ keeps the
terms with $n\equiv2$ modulo 3, and

$$
Th(z)=\sum_{k\ge1}h_{3k-1}z^{3(2k-1)}.
$$

So $T$ reads the coefficients at the images $3k-1=t(2k-1)$ of the odd
integers under the shortcut map $t$ and writes them at the exponents
$3(2k-1)$, which is why its values are functions of $z^3$. With it the
functional equation (18) is $h(z^3)=h(z^6)+Th(z)$: $T$ is the term of the
odd branch, and $h\mapsto h(z^6)$ that of the even branch. The three
printed values follow from this formula: the coefficient of
$z^{2n-1}/(1-z^{2n-1})$ at $z^N$ is 1 when $2n-1$ divides $N$, and
$N=3k-1$ is a multiple $j(2n-1)$ only for $j\equiv1$ modulo 3 when
$n\equiv0$, for $j\equiv2$ when $n\equiv1$, and never when $n\equiv2$,
which gives the exponents $2j(2n-1)-1$, beginning at $4n-3$ or $8n-5$ and
rising by $12n-6$.

**Read depth.** Claims checked: displays (21), (22), the general solution
of (21), the sentence that defines $T$, its three values and the sentence
after them were read clause by clause on the page images of pp. 15–16. The
print gives no proof of the three values; the check above is this page's
own. Nothing here is independently reviewed.

## Bears on

- [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|L269's Neklyudov index-twin audit lead]]
  weighs a co-attribution to Berg–Meinardus (1994/95) of the Hardy-space
  operator and the index bound of
  [[neklyudov_2021_functional_analysis_collatz/_index|Neklyudov (2021)]],
  and records for the 1994 paper that its only operator is the cube-root
  mean $H_3$. The 1995 paper names this $T$ instead. It shares a letter
  with Neklyudov's transfer operator $\mathcal T$ and is a different
  object: Neklyudov's $\mathcal T$ sends $\sum a_nz^n$ to
  $\sum a_nz^{T(n)}$, and his $\mathcal F=\mathcal T^*$ satisfies
  $\mathcal F(g)(z^3)=g(z^6)+(Tg)(z)$ with the present $T$. So the print's
  $T$ is the odd-branch half of $\mathcal F$ after the substitution of
  $z^3$ for $z$, with no Hardy space and no index attached. The lead's
  verdict on the 1994 half carries over to this paper.
