---
name: duverney_1993_proprietes_arithmetiques_serie_fonctions_theta
title: "Duverney (1993): Propriétés arithmétiques d'une série liée aux fonctions thêta"
desc: |
  Proves that the theta-type series of q to the minus n squared is not
  quadratic for integer q of absolute value at least 2, using an
  irrationality criterion by partial sums that Duverney 1995 reuses. Context
  for the corpus's Tschakaloff leads: the series is a Tschakaloff value, but
  the criterion needs an integer base at the archimedean place.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-17T07:45:00Z
updated: 2026-10-15T23:40:39Z
---

# Duverney (1993): Propriétés arithmétiques d'une série liée aux fonctions thêta

[[_index|..]]

[[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/duverney_1993_proprietes_arithmetiques_serie_fonctions_theta.pdf|duverney_1993_proprietes_arithmetiques_serie_fonctions_theta.pdf]]: ...

[[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/theoreme_2|theoreme_2]]: States that a q-adic series with integer coefficients bounded by r(n), where
limsup r(n+1)/r(n) < |q|, and vanishing on a run of k places after n_k,
with r(n_k+k+1)/|q|^k -> 0, has, if it is rational, its partial sum up to
n_k exactly equal to the value for all large k.

***

D. Duverney, *Propriétés arithmétiques d'une série liée aux fonctions
thêta*, Acta Arith. **64** (1993), no. 2, 175--188; Zbl 0779.11028
(reviewer P. Bundschuh).

The retained
[folder-name PDF](duverney_1993_proprietes_arithmetiques_serie_fonctions_theta.pdf)
is the author's scan of the fourteen printed pages (head "ACTA ARITHMETICA
LXIV.2 (1993)"; physical PDF p. $n$ is printed p. $174+n$). It has no text
layer; the statements below were read on the page images. Provenance:
fetched from
<https://danielduverney.fr/documents/theorie-des-nombres/acta1.pdf>. The journal
version was not compared. The scan is image-only and its
rendered first and last pages show no copyright or license line; the journal's
record offers the PDF under the download link "Pobierz zgodnie z CC-BY",
rendered "Free download under CC-BY license" on the English site, and names no
version or URL for it (https://www.impan.pl/get/doi/10.4064/aa-64-2-175-188,
read 2026-10-02): the Creative Commons Attribution license, with no version
stated.

## Contents

- Théorème 1 (p. 176; proof in section 5): for $q\in\mathbb Z$, $|q|\ge2$,
  $x_q=\sum_{n\ge0}q^{-n^2}$ is not quadratic. Section 1 recalls that $x_q$
  is irrational (its $q$-adic expansion is a nonperiodic sequence of $0$s
  and $1$s), Liouville's proof by partial sums, Bundschuh's result that
  $x_q$ is not a Liouville number, Borwein's theorem that
  $\sum_{n\ge1}(-1)^n/(q^n+r)\notin\mathbb Q$ for rational $r\ne-q^n$, and
  the relation $2x_q=1+\theta_3(0,\log q/(i\pi))$ (3). Page 176 also records
  Erdős's conjecture (the paper's [7]) that $\sum_k q^{-n_k}$ is not
  quadratic whenever $n_k>ck^2$. The transcendence of $\theta_3(q)$ for
  algebraic $q$ later followed from Nesterenko's 1996 theorem (Corollaire 4 of
  [[waldschmidt_1997_nature_arithmetique_valeurs_fonctions_modulaires/_index|Waldschmidt's exposé]]).
- [[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/theoreme_2|Théorème 2]]
  (p. 176; proof in section 2, p. 178): the irrationality criterion by
  partial sums for series $\sum_{n\ge0}a(n)q^{-n}$ with integer
  coefficients that vanish on runs of length $k$ after $n_k$. This is the
  tool of the Lemme of
  [[duverney_1995_irrationalite_q_analogue_zeta_2/_index|Duverney 1995]].
- Théorèmes 3 and 4 (p. 176) are quoted from the literature (the paper's
  [10] and [6]): for $a(n)\in\mathbb N$ nonzero infinitely often with
  $\sum_{k\le n}a(k)=o(n)$, $\sum_{n\ge1}a(n)q^{-n}$ is irrational for every
  integer $q\ge2$; and for integers $a(1)<a(2)<\cdots$ with
  $a(n+1)-a(n)\to\infty$, $\sum_{n\ge1}a(n)q^{-a(n)}$ is irrational for
  every integer $q\ge2$.
- Plan (p. 178): section 2 proves Théorème 2; section 3 gives a pedagogical
  application; section 4 states and proves the technical lemma on the zeros
  of $\varrho(n)$; section 5 proves Théorème 1.

## Compiled scope

Only Théorème 2 is extracted, with its claims checked on the page image
and its half-page proof read and summarized. Théorème 1 and sections 3--5
were not read beyond the statements above. Nothing here is independently
reviewed.

## Bears on

**Bears on.** Context for the corpus's Tschakaloff leads, not a consumed
result. In the corpus's notation $T_q(z)=\sum_{n\ge0}z^nq^{-n(n-1)/2}$ (the
series of
[[tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919)]]),
the series of Théorème 1 is a Tschakaloff value, $x_q=T_{q^2}(1/q)$, since
$q^{-n^2}=q^{-n}(q^2)^{-n(n-1)/2}$. Tschakaloff values at rational moduli
with a power of $2$ in the denominator, read $2$-adically, are the objects of
[[../wiki/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|the qdiff_tschakaloff_transposition lead]]
on [[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]] and of
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the tschakaloff_ramp_seed_irrationality lead]]
on [[../wiki/theory/spine_potential/L527_g1_tower_kill/_index|L527]].
[[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/theoreme_2|Théorème 2]]
needs an integer base $q$ with $|q|\ge2$ and works at the archimedean place,
and the ramp-seed lead's S-unit wall lists every integer-base print among the
instruments unusable on any theta ray inside L601's divergence condition
DIV\* on parity words. So the criterion cannot decide those values; what the
paper could supply is the partial-sum method on a theta-type series, and
Théorème 1's proof was not read here.
