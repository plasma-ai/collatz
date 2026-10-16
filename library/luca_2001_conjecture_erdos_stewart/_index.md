---
name: luca_2001_conjecture_erdos_stewart
title: "Luca (2001): On a conjecture of Erdős and Stewart"
desc: |
  Proves the Erdős–Stewart conjecture that n factorial plus one is a product
  of powers of the two primes following n only for n at most 5, by a 2-adic
  lower bound for linear forms in two logarithms, the Erdős–Obláth theorem
  and a computer search. A worked use of the p-adic two-logarithm caps that
  the cycle front names.
tags: []
sources: []
license: reserved
created: 2026-09-17T10:33:45Z
updated: 2026-10-08T14:54:07Z
---

# Luca (2001): On a conjecture of Erdős and Stewart

[[_index|..]]

[[luca_2001_conjecture_erdos_stewart/lemma|lemma]]: The elementary lemma of Luca's paper: for n at least 12 in [p_(k-1), p_k),
n factorial plus one is never a power of p_k alone or of p_(k+1) alone.

[[luca_2001_conjecture_erdos_stewart/theorem|theorem]]: Luca's proof of the Erdős–Stewart conjecture: when n lies in
[p_(k-1), p_k), n factorial plus one is a product of nonnegative powers of
p_k and p_(k+1) for no n at least 6.

***

F. Luca, *On a conjecture of Erdős and Stewart*, Math. Comp. **70** (2001),
no. 234, 893--896; S 0025-5718(00)01178-9, DOI
10.1090/S0025-5718-00-01178-9. Received by the editor 4 January 1999;
published electronically 8 March 2000. 2000 MSC primary 11D61.

The copy read for this card is the American Mathematical Society's publisher
PDF of the four printed pages 893--896, with a text layer, identified by the
DOI 10.1090/S0025-5718-00-01178-9
(<https://doi.org/10.1090/S0025-5718-00-01178-9>). The copy prints "©2000
American Mathematical Society" on printed p. 893, every other right reserved.

Read status: claims checked for the Theorem and the Lemma, whose
statements were read clause by clause on the printed pages; their proofs
were read but not verified. The statements are on the result pages linked
below.

## Contents

- The conjecture (p. 893): with $p_k$ the $k$th prime, Erdős and Stewart
  conjectured, as reported in Guy's *Unsolved problems in number theory*,
  Problem A2 (the paper's [3]), that every solution of
  $$
  n!+1=p_k^{a}p_{k+1}^{b},\qquad a\ge0,\ b\ge0,\ p_{k-1}\le n<p_k \tag{1}
  $$
  has $n\le5$.
- [[luca_2001_conjecture_erdos_stewart/theorem|Theorem]]
  (p. 893): no solution of (1) has $n\ge6$. The paper notes that a direct
  check disposes of $5<n\le11$ and from then on assumes $n\ge12$.
- [[luca_2001_conjecture_erdos_stewart/lemma|Lemma]]
  (p. 893; proof pp. 893--894): $ab\ne0$ in any solution of (1) with
  $n\ge12$, the paper's standing assumption from there on (each solution
  with $n\le5$ has $ab=0$, e.g. $4!+1=5^2$); the proof compares
  $\operatorname{ord}_2(n!)\ge n-\log_2(n+1)$ with the
  $2$-adic valuation of $p^a-1$.
- Section 3 (pp. 894--895): the Bugeaud–Laurent lower bound for $p$-adic
  linear forms in two logarithms (their Théorème 4, with $p=2$), applied to
  $\operatorname{ord}_2(n!)=\operatorname{ord}_2(p_k^ap_{k+1}^b-1)$ and
  combined with $p_k<p_{k+1}<2n$, gives $n<7\,242\,116$ and hence
  $n<p_k<p_{k+1}<7.5\cdot10^6$.
- Section 4 (p. 895): for $193<n$, a computer search over
  $A\in\{p_k,\ p_kp_{k+1},\ p_k^2p_{k+1}\}$ with $193<p_k<p_{k+1}<7.5\cdot10^6$
  found no $A$ that is a cubic residue modulo every prime $q\le193$ with
  $q\equiv1\pmod3$, forcing $a\equiv b\equiv0\pmod3$ in any solution and
  contradicting the Erdős–Obláth theorem (Theorem EO), by which $n!$ is never
  $x^p\pm y^p$ with coprime $x,y$ and an odd prime $p$ (the print omits
  trivial solutions such as $2!=1^p+1^p$, which do not arise for $n>193$); for
  $n\le193$ a second computation checked $n!+1\not\equiv0\pmod{p_kp_{k+1}}$.
  Both computations are reported, not reproduced, in the paper.

## Compiled scope

The whole four-page paper was read in the text layer and on the page
images. The statements of the Theorem and the Lemma were checked clause by
clause; the proofs were read but not verified (the Bugeaud–Laurent
constants, the two reported computations and the Erdős–Obláth theorem were
not checked). Nothing here is independently
reviewed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a worked example of a technique the cycle front
names, not a consumed result. Section 3 caps
$\operatorname{ord}_2(p_k^ap_{k+1}^b-1)$ by an explicit quantity of order
$(\log n)^4$, through a $2$-adic lower bound for a linear form in two
logarithms (Théorème 4 of
[[bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent (1996)]]
at $p=2$), and sets the cap against the linear lower bound
$\operatorname{ord}_2(n!)\ge n-\log_2(n+1)$ to bound $n$.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/_index|L526's mixed_exponent_prime_frontier route]]
poses a composition of the same shape for the cycle denominator: two-variable
$p$-adic caps on $v_p(2^A-3^K)$, from Bugeaud–Laurent and the
[[chim_2025_jnt/_index|Chim (2025)]] line, played against L328's floor on
$\log|2^A-3^K|$, which is linear in $A$; and the smoothness exit of
[[../wiki/research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|L75's walled bhv-primitive-ladder door]]
names the same caps for $v_p(2^n3^{-k}-1)$. Luca applies the bound at the
prime $2$ to powers of two odd primes, while the cycle front needs primes
$p\ge5$ and the bases $2$ and $3$; and he uses Théorème 4, while the corpus
imports Theorem 3 and Corollary 1 through
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]]. So the
paper supplies no constant at the pair $(2,3)$; it shows the argument closing
a concrete exponential Diophantine equation. No lead or claim consumes it,
and no verdict changes.
