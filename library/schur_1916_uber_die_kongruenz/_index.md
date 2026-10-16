---
name: schur_1916_uber_die_kongruenz
title: "Schur (1916): Über die Kongruenz x^m + y^m ≡ z^m (mod p)"
desc: |
  Any partition of 1 to N into m classes with N > m!e has a class holding two
  numbers and their difference; hence Dickson's theorem that x^m + y^m = z^m
  (mod p) is solvable prime to p once p > m!e + 1, and p. 117 bounds the
  Schur numbers below by (3^m - 1)/2. Context for additive structure in
  multiplicative subgroups mod p (BGK, L84, L85).
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T14:17:40Z
---

# Schur (1916): Über die Kongruenz x^m + y^m ≡ z^m (mod p)

[[_index|..]]

[[schur_1916_uber_die_kongruenz/dicksonscher_satz_p115|dicksonscher_satz_p115]]: The paper's main application: the Hilfssatz on difference-free partitions
gives Dickson's theorem on the Fermat congruence with the explicit bound
M = m! e + 1, for every m, not only for prime m.

[[schur_1916_uber_die_kongruenz/hilfssatz_p114|hilfssatz_p114]]: Schur's lemma, the finiteness of the Schur numbers with the bound m! e,
proved by iterated differences; the paper says nothing about graphs or
Ramsey numbers.

[[schur_1916_uber_die_kongruenz/lower_bound_p117|lower_bound_p117]]: Schur's tripling construction for difference-free partitions of an initial
interval, giving the exponential lower bound (3^m - 1)/2 on the Schur
numbers; the paper says nothing about graphs or Ramsey numbers.

***

I. Schur, *Über die Kongruenz $x^m+y^m\equiv z^m\pmod p$*, Jahresbericht
der Deutschen Mathematiker-Vereinigung **25** (1916), 114--117.

The copy read for this card is assembled from the Göttingen digitization
(GDZ) of the volume, five PDF pages: PDF p. 1 is the GDZ terms-of-use cover of the article download
(structure `LOG_0014`), PDF pp. 2--4 are printed pp. 114--116 from that
download, and PDF p. 5 is printed p. 117, the volume's page image
`00000124` (structure `PHYS_0125`), which the article download omits
because GDZ's structure map assigns that page to the following article
(Mehmke's, which begins on it); printed p. $n$ is PDF p. $n-112$. The
article pages carry no text layer; everything below was read on the page
images. The text of p. 116 ends "Genügt nun das Schema ..." and p. 117
begins "dieser Bedingung, so liefern ...", so the article is complete.
Source: <https://gdz.sub.uni-goettingen.de/id/PPN37721857X_0025>.
Provenance: PDF pp. 1--4 are the GDZ article download obtained on
2026-09-04; PDF p. 5 was retrieved 2026-09-19T01:40:00Z from
<https://gdz.sub.uni-goettingen.de/content/PPN37721857X_0025/1000/0/00000124.jpg>
(HTTP 200, one request; the page's identity and printed number from the
volume's METS file, one request) and wrapped as a PDF page without
recompression; the assembled copy is 643,292 bytes. Its first page is the
digitizing library's terms sheet, which states that "The Goettingen State and
University Library provides access to digitized documents strictly for
noncommercial educational, research and private purposes" and that "Publication
and/or broadcast in any form (including electronic) requires prior written
permission from the Goettingen State- and University Library"; the article pages
are image-only and print no notice, every other right reserved.

Read status: claims checked for the Hilfssatz, the conclusion $M=m!\,e+1$
and the lower bound $N_m\ge(3^m-1)/2$ of p. 117 (read clause by clause on
the page images); the proof of the Hilfssatz (pp. 115--116) and the p. 117
construction were read in full on the page images and are not
independently reviewed.

## Contents

- Introduction (p. 114): Dickson's theorem, that the congruence (1)
  $x^m+y^m\equiv z^m\pmod p$ has a solution in integers coprime to $p$ once
  the prime $p$ exceeds a bound $M$ depending only on $m$; Dickson's two
  proofs rest on rather involved computations, and Schur shows the theorem
  follows almost at once from a very simple lemma that he places closer to
  combinatorics than to number theory.
- [[schur_1916_uber_die_kongruenz/hilfssatz_p114|Hilfssatz]]
  (p. 114): if the numbers $1,2,\ldots,N$ are distributed in any way into
  $m$ rows and $N>m!\,e$, then some row contains two numbers whose
  difference lies in the same row ($e$ the base of the natural logarithms,
  footnote 3). This is Schur's theorem: the Schur number $S(m)$ is below
  $m!\,e$.
- [[schur_1916_uber_die_kongruenz/dicksonscher_satz_p115|Deduction of Dickson's theorem]]
  (pp. 114--115): with $g$ a primitive root
  modulo $p$ and $p-1=mq$, the residues of $g^\nu$ are distributed into $m$
  rows by $\nu\bmod m$; for $p-1>m!\,e$ the Hilfssatz gives indices with
  $r_{\mu+\gamma m}-r_{\mu+\beta m}=r_{\mu+\alpha m}$, so $x=g^\alpha$,
  $y=g^\beta$, $z=g^\gamma$ solve (1); when $m\nmid p-1$ the same holds with
  $d=\gcd(m,p-1)$. Conclusion, p. 115: "Der Dicksonsche Satz ist also
  richtig, wenn $M$ gleich $m!\,e+1$ gesetzt wird."
- Proof of the Hilfssatz (pp. 115--116): pick the fullest row, pass to its
  differences from the least element, iterate; the counts satisfy
  $n_\mu-1\le n_{\mu+1}(m-\mu)$ (display (5)), which sums to
  $n_1/(m-1)!<e$ and $N\le mn_1<m!\,e$.
- Remark (p. 116): Dickson had shown by cyclotomy, for prime $m$ only, that
  $M=m^4-6m^3+13m^2-6m+1$ suffices; such a bound cannot be reached by the
  present method alone, and getting the smallest $M$ this way amounts to
  determining, for given $m$, the largest $N_m$ such that $1,\ldots,N_m$ can
  be distributed into $m$ rows with no row containing the difference of two
  of its numbers.
- [[schur_1916_uber_die_kongruenz/lower_bound_p117|The lower bound]]
  (pp. 116--117): if the scheme $x_1,x_2,\ldots;\ \ldots;\
  u_1,u_2,\ldots$ of $m$ rows for the numbers $1,\ldots,N_m$ satisfies the
  condition, then the $m+1$ rows $3x_1,3x_1-1,3x_2,3x_2-1,\ldots$; $\ldots$;
  $3u_1,3u_1-1,3u_2,3u_2-1,\ldots$; $1,4,7,\ldots,3N_m+1$ form a scheme for
  $3N_m+1$ ("wie man leicht erkennt"), illustrated for $m=2$ by the rows
  $1,4$ / $2,3$ passing to $3,2,12,11$ / $6,5,9,8$ / $1,4,7,10,13$. Hence
  $N_{m+1}\ge3N_m+1$, and with $N_1=1$ the number $N_m$, shown earlier to be
  below $m!\,e$, is at least $1+3+3^2+\cdots+3^{m-1}=(3^m-1)/2$; this is of
  higher order than Dickson's bound and exceeds it already for $m\ge7$.
  Footnote 1: $N_m$ equals $(3^m-1)/2$ exactly only for $m\le3$. The
  article ends here; Mehmke's paper begins on the same page.

## Compiled scope

Printed pp. 114--117 were read on the page images. No statement here is
independently reviewed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, for the corpus's line on additive relations
inside multiplicative subgroups of $\mathbb F_p^*$; no lead or claim consumes
the paper. Schur's deduction of
[[schur_1916_uber_die_kongruenz/dicksonscher_satz_p115|Dickson's theorem]]
distributes $1,\ldots,p-1$ into the $m$ cosets of the subgroup of $m$-th
power residues, of index $m$ when $m\mid p-1$, and the
[[schur_1916_uber_die_kongruenz/hilfssatz_p114|Hilfssatz]] finds, once
$p-1>m!\,e$, two elements of one coset whose difference lies in the same
coset; dividing by the coset representative solves
$x^m+y^m\equiv z^m\pmod p$ prime to $p$. The
[[kowalski_2024_exponential_sums_small_subgroups/_index|Kowalski card]]
names the exponential-sum bounds of
[[bourgain_glibichuk_konyagin_2006_exponential_sums_prime_fields/_index|Bourgain–Glibichuk–Konyagin (2006)]]
over subgroups of order at least $p^\delta$ as the nearest cancellation
technology for the analytic wall of
[[../wiki/theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84]]
and
[[../wiki/theory/g0_cycles/L85_two_shift_normal_form/_index|L85]], where the
cycle equation's staircase coefficients modulo $p$ factor through the cyclic
group $\langle2,3\rangle\le\mathbb F_p^*$ and the index
$[\langle2,3\rangle:\langle2\rangle]$ enters the $k=2$ avoider criterion.
Schur's lemma is the elementary, bounded-index end of that question: it gives
one solution and no count, and it says nothing about subgroups whose index
grows with $p$, the regime of those bounds, or about exponential sums. No
verdict changes.
