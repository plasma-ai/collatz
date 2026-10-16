---
name: borwein_1992_irrationality_certain_series
title: "Borwein (1992): On the irrationality of certain series"
desc: |
  Contour-integral linear forms prove the sum of 1/(q^n + r) and its
  alternating form irrational for every integer q with |q| > 1 and nonzero
  rational r other than the -q^n, extending the 1991 paper to negative q.
  Context beside the library's Tschakaloff and q-series irrationality sources
  and the G1 q-difference lead.
tags: []
sources: []
license: reserved
created: 2026-09-21T00:00:00Z
updated: 2026-10-08T16:16:06Z
---

# Borwein (1992): On the irrationality of certain series

[[_index|..]]

[[borwein_1992_irrationality_certain_series/theorem_1|theorem_1]]: For every integer q with absolute value above one and every nonzero
rational c different from each -q^n, the sum over n of one over q^n plus c
is irrational, extending the author's 1991 theorem from positive q to
negative q.

[[borwein_1992_irrationality_certain_series/theorem_2|theorem_2]]: For every integer q with absolute value above one and every nonzero
rational c different from each -q^n, the alternating sum over n of
(-1)^n over q^n plus c is irrational.

***

The edition read for this card is
the printed Math. Proc. Cambridge Philos. Soc. 112(1) article, 6 pages,
pp. 141--146; page numbers below are the printed ones.
The article prints only "Printed in Great Britain" on p. 141 and no
copyright line; the journal's article page
(https://www.cambridge.org/core/product/identifier/S030500410007081X/type/journal_article,
read 2026-10-02) states "Copyright © Cambridge Philosophical Society 1992" and
does not mark the article Open Access, every other right reserved.

Peter B. Borwein, "On the irrationality of certain series," Mathematical
Proceedings of the Cambridge Philosophical Society, 112(1), 141-146, 1992.
https://doi.org/10.1017/s030500410007081x

## Overview

Borwein studies the two complete geometric-denominator series

$$
U(q,r)=\sum_{n\ge 1}\frac1{q^n+r},\qquad V(q,r)=\sum_{n\ge 1}\frac{(-1)^n}{q^n+r},
$$

where $q\in\mathbb Z$, $|q|>1$, and $r\in\mathbb Q\setminus\{0\}$, with the pole
cases $r=-q^n$ excluded. The theorems name the shift $c$; this card writes $r$,
the abstract's letter, and keeps $c$ for the proof's own parameter below. Theorem 1 (pp. 142–144) proves that $U(q,r)$ is
irrational; it extends the author's earlier positive-$q$ result cited as [2].
Theorem 2 (pp. 145–146) proves the corresponding irrationality of $V(q,r)$. Thus
the results concern complete series indexed by every positive integer, rather
than arbitrary subseries. The scope is fixed rational shifts of geometric
powers, with or without the prescribed alternating signs; arbitrary
perturbations, arbitrary coefficient sequences, and nongeometric denominator
sequences are not treated.

The proof of Theorem 1 is organized around the contour integral $F_n(q)$ in
equation (1) (p. 142). For the auxiliary series

$$
S(c,q)=\sum_{h\ge1}\frac1{1-cq^h},
$$

Lemma 1 (p. 142) evaluates $F_n(q)$ by residues at $q^{-1},\ldots,q^{-n}$ and at
zero, producing a linear expression in $S(c,q)$. Taking $c=-1/r$ gives
$S(c,q)=rU(q,r)$, so $S$ is the normalized form of the target series.
Equation (2) (p. 142),

$$
S(cq^m,q)=S(c,q)-\sum_{h=1}^{m}\frac1{1-cq^h},
$$

shows that multiplying $c$ by a power of $q$ changes the relevant number only by
a rational finite sum; this permits the standing reduction $|c|>2$ on p. 143.

Lemma 2 (p. 143) gives the coefficient $p_n(c,q)$ of the target series
explicitly in terms of two Gaussian $q$-binomial coefficients,

$$
p_n(c,q)=\sum_{k=0}^{n-1}(-c)^kq^{k(k+3)/2}{n-1\brack k}_q{n+k-1\brack n-1}_q,
$$

an identity obtained from the Cauchy binomial theorem. In particular,
$p_n\in\mathbb Z[c,q]$ and has degree $n-1$ in $c$; the paper notes that this
stronger integrality information improves the irrationality estimates but is
not essential for irrationality itself. Lemma 3 (p. 143) clears the
denominators arising in the residue formula: after multiplication by

$$
(n-2)!\prod_{k=1}^{n}(1-cq^k)\prod_{k=\lfloor n/2\rfloor}^{n}(1-q^k),
$$

the integral becomes a polynomial-coefficient linear form in $S(c,q)$, with the
remaining term $s_n(c,q)\in\mathbb Z[c,q]$ of degree at most $2n$ in $c$. Lemma
4 (pp. 143–144), obtained by moving the contour through the poles $t=cq^m$,
supplies, for $|q|\ge2$ and $|c|\ge2$, the quadratic-exponential estimate

$$
|F_n(q)|\le 2^{n+1}/q^{3n^2/2}
$$

(as printed, with $q$ rather than $|q|$ in the bound).

Lemma 5 (p. 144) proves eventual nonvanishing by expressing $F_n$ as
$\sum_{m\ge n}I_m$ and using signs or alternation together with
$|I_{m+1}|<|I_m|$. In the proof of Theorem 1 (p. 144), these facts yield
nonzero integer linear forms tending to zero after the rational parameter
$c=\alpha/\beta$ is cleared by $\beta^{2n}$, contradicting rationality.

For Theorem 2, Borwein introduces an alternating analogue $F_n^*(q)$ (p. 145).
Clearing its denominators uses the multiplier
$(n-2)!\prod_{k=1}^{n}(1-q^k)\prod_{k=1}^{n}(1-cq^k)\prod_{k=[n/3]}^{n}(1+q^k)$,
whose last product arises from the terms at the pole at zero. This gives an integral polynomial-coefficient form

$$
G_n(q)=\alpha_n(c,q)\sum_{h\ge1}\frac{(-1)^h}{1-cq^h}+\beta_n(c,q)
$$

with the estimate $0<|G_n(q)|\le n!D^n/q^{n^2/18}$ (as printed) for a constant
$D=D_{q,c}$ (pp. 145–146); nonvanishing is said to follow essentially as in Lemma 5.

Finally, the unnumbered concluding paragraph on p. 146 asserts that both
families are not Liouville. The paper says that an asymptotic refinement of
Lemma 4 and standard irrationality-measure arguments give an inequality
$|\alpha-p/q|>q^{-N}$ for some fixed $N$; this stronger assertion is sketched
rather than stated as a numbered theorem or proved in full detail. The
introduction's Lambert-series identity
$\sum_{n\ge1}(2^n-1)^{-1}=\sum_{n\ge1}d(n)2^{-n}$ and attribution of its
irrationality to Erdős are cited background, not new results of the paper (p.
141).

## Reach of the method

The decisive limitation is equation (2). For the complete series, shifting $c$
to $cq^m$ removes exactly a finite initial segment. For a subseries

$$
S_A(c,q)=\sum_{n\in A}\frac1{1-cq^n},
$$

one instead has

$$
S_A(cq^m,q)=\sum_{j\in A+m}\frac1{1-cq^j},
$$

which generally differs from $S_A(c,q)$ in infinitely many terms. Thus the
residue reduction and its consecutive-product arithmetic do not survive an
arbitrary indicator set $A$. Theorem 2 only treats the fixed sign pattern
$(-1)^n$, not arbitrary zero-one selection. Accordingly, the paper supplies a
possible linear-form template, but it neither states nor proves irrationality
for the sum over a general infinite set $A$.

**Results.**

- [[borwein_1992_irrationality_certain_series/theorem_1|Theorem 1]]
  (p. 142): $\sum_{n\ge1}1/(q^n+c)$ is irrational for integer $|q|>1$ and
  nonzero rational $c\ne-q^n$.
- [[borwein_1992_irrationality_certain_series/theorem_2|Theorem 2]]
  (p. 145): $\sum_{n\ge1}(-1)^n/(q^n+c)$ is irrational under the same
  hypotheses.

**Read status.** Claims checked: the statements of Theorems 1 and 2 were read
clause by clause on the printed pages; the proofs were read for structure only.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context beside the library's Tschakaloff and $q$-series
irrationality sources,
[[tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919)]],
[[zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005)]] and
[[vaananen_2009_arithmetic_properties_qseries/_index|Väänänen's survey (2009)]],
and beside the author's
[[borwein_1991_irrationality_1_qn_r/_index|1991 paper]] on the same series,
which Theorem 1 extends from positive to negative $q$. In the
[[../wiki/research/g1_tower/tape_infinitude_form_l601/_index|G1 tower's tape-infinitude studies]],
the
[[../wiki/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|$q$-difference Tschakaloff transposition lead]]
surveys the published irrationality windows for $q$-series values and records,
for the generalized $q$-logarithm, integer bases only. Theorems 1 and 2 likewise
take an integer base $q$, one rational shift for every term and the complete
series, and every estimate is archimedean, so the paper gives no rational-base
window and no 2-adic statement. It is context, not a consumed result, and no
lead or claim consumes it.
