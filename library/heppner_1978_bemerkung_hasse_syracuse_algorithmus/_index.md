---
name: heppner_1978_bemerkung_hasse_syracuse_algorithmus
title: "Heppner (1978): Eine Bemerkung zum Hasse-Syracuse-Algorithmus"
desc: |
  Heppner (1978), Eine Bemerkung zum Hasse-Syracuse-Algorithmus, Arch.
  Math. 31, 317-320, in German, read in print. Satz 1: for Hasse's map
  with gcd(m, d) = 1 and m < d^(d/(d-1)), all n <= x but
  O(x^(1-delta_2)) have T^N(n) < n x^(-delta_1) at N = [log x / log d];
  Satz 2 is the mirror statement for m > d^(d/(d-1)). Satz 1 is the
  source of Garcia-Tal's Proposition 1. The constants are fixed by the
  proof, with no value printed.
tags: []
sources: []
license: reserved
created: 2026-12-05T06:59:00Z
updated: 2026-12-05T08:51:43Z
---

# Heppner (1978): Eine Bemerkung zum Hasse-Syracuse-Algorithmus

[[_index|..]]

[[heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|satz_1]]: Heppner's Satz 1, read in print: for Hasse's map T with d >= 2,
gcd(m, d) = 1, any residue system R and m < d^(d/(d-1)), there are
delta_1, delta_2 > 0 with #{n <= x : T^N(n) >= n x^(-delta_1)} =
O(x^(1-delta_2)) at N = [log x / log d]. It is Garcia-Tal's
Proposition 1, whose delta_2 is one minus Heppner's. The proof fixes
the constants through two free choices and prints no value.

***

## Source and access

E. Heppner, *Eine Bemerkung zum Hasse-Syracuse-Algorithmus*, Archiv der
Mathematik **31** (1978), 317–320 (received 7 July 1978). DOI
[10.1007/BF01226454](https://doi.org/10.1007/BF01226454). The paper is in
German.

The copy read for this card is the publisher's PDF of the journal print: four
physical pages, printed pp. 317–320 (PDF p. $n$ is printed p. $316+n$), a
scan of the print in black and white at 300 dpi with an OCR text layer that
garbles the formulas; 130,057 bytes. The address it was fetched from was not
recorded. Its first page prints "Vol. 31, 1978" and "317", the title and
"Von E. HEPPNER"; the even pages carry the running head "ARCH. MATH."; the
last page prints "Eingegangen am 7. 7. 1978" and the author's address at the
Fachbereich Mathematik of the Johann Wolfgang Goethe Universität, Frankfurt
a.M. Every page was read on its page image, and the page numbers on this
card are the printed ones. The file prints no copyright line and names no
license; the publisher's article page
(https://link.springer.com/article/10.1007/BF01226454, read 2026-12-05
through its cookie hop) gives "Published: December 1978" and "Received: 07
July 1978", offers the PDF behind a paywall with "Reprints and permissions",
and has no Open Access or Creative Commons statement and no article-year
copyright line, only the site footer "© 2026 Springer Nature", every other
right reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

No transcription of the work is made: its terms are reserved, and what the
corpus uses of it is restated on this card's result pages and checked
against the print.

The paper prints no abstract, no section headings and no display numbers:
its numbered statements are Satz 1, Satz 2 and Lemmas 1–4. Of its five
references, [1] and [5] are carded
([[everett_1977_iteration/_index|Everett (1977)]] and
[[terras_1976_stopping_time_problem/_index|Terras (1976)]]); the two papers
of Möller ([2], [3]) and Rényi's textbook ([4]) are not carded and were not
read.

## Digest and reading status

- **Introduction** (p. 317). The paper opens with the shortcut 3x+1 map,
  $T_0(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$, and says that at
  least for $n<2^{50}$ the sequence of iterates always becomes periodic,
  with the period $1,2,1,2,\ldots$ It reports two results on $T_0$:
  Everett's, that
  $\#\{n\le x: T_0^k(n)\ge n \text{ for all } k\}=o(x)$, and Terras's, that
  with $\chi(n)$ the least $k$ with $T_0^k(n)<n$ (or $\infty$) the density
  $F(k)$ of $\{n:\chi(n)\ge k\}$ exists and tends to 0. It then gives
  Hasse's generalization: for natural numbers $m$ and $d$ with $d\ge2$ and
  $\gcd(m,d)=1$, and a complete system $R$ of residues modulo $d$ without
  the class of 0, $T(n)=n/d$ when $d$ divides $n$ and $T(n)=(mn+r)/d$
  otherwise, with the $r\in R$ for which $mn+r\equiv0 \bmod d$. It reports
  that computations suggest a bound $D(d)$, depending on $d$ alone, such
  that the iterates of every $n$ are periodic exactly when $m<D(d)$, and
  that Möller showed at the 1977 Oberwolfach number theory meeting that
  $\#\{n\le x: T^k(n)\ge n \text{ for all } k\}=o(x)$ when
  $m<d^{d/(d-1)}$, by his theory of F-Normalreihen. (The print cites that
  theory as "[3]", which is Möller's paper on Hasse's generalization; the
  paper titled *F-Normalreihen* is its [2].)
- **The two theorems** (p. 318). The paper gives what it calls a quite
  simple proof of a sharper result, by Bernstein's sharpening of Chebyshev's
  inequality. Satz 1, on the
  [[heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|result page]]:
  if $m<d^{d/(d-1)}$ there are $\delta_1,\delta_2>0$ with
  $\#\{n\le x: T^N(n)\ge n\,x^{-\delta_1}\}=O(x^{1-\delta_2})$ for
  $N=[\log x/\log d]$. Satz 2: if $m>d^{d/(d-1)}$ there are
  $\delta_3,\delta_4>0$ with
  $\#\{n\le x: T^N(n)\le n\,x^{\delta_3}\}=O(x^{1-\delta_4})$ for the same
  $N$; the print says that it follows by the same method and gives no
  proof. A remark says that the constants are given in the proof in terms
  of $m$ and $d$, and that $m=d^{d/(d-1)}$ cannot occur.
- **Proof of Satz 1** (pp. 318–320). Lemma 1: adding $l\,d^N$ to $n$ adds
  $m^{\alpha}l\,d^{N-1}$ to $T(n)$, $\alpha\in\{0,1\}$. Lemma 2: the
  residues modulo $d$ of the first $N$ iterates $n,T(n),\ldots,T^{N-1}(n)$
  determine $n$ modulo $d^N$, and conversely. Lemma 3, quoted from Rényi's
  textbook: Bernstein's inequality for the relative frequency of an event
  in $N$ independent trials. Lemma 4: the number $A(n)$ of division steps
  among the first $N$ differs from $N/d$ by $\varepsilon N$ or more for at
  most $O(x^{1-\eta})$ of the $n\le x$. The last step bounds $T^N(n)$ by
  $nK^N$ with $K<1$ for the remaining $n>x^{7/8}$.
- **References** (p. 320). Everett; Möller, twice; Rényi; Terras.

**Results.**

- [[heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|Satz 1]]
  (p. 318; proof pp. 318–320): the count of the $n\le x$ that have not
  dropped below $n\,x^{-\delta_1}$ after $[\log x/\log d]$ steps, for
  $m<d^{d/(d-1)}$; with the comparison against Garcia–Tal's Proposition 1.

Without a result page: Satz 2 (p. 318); Lemmas 1 and 2 (p. 318), the
correspondence between residues modulo $d^N$ and residue vectors of length
$N$; Lemma 4 (p. 319), the count of $n\le x$ with an untypical number of
division steps.

How the corpus states it. The theorem reaches the corpus through
[[garcia_tal_1999_dossier/_index|Garcia–Tal (1999)]], who state it as their
Proposition 1 and refer to this paper for the proof. Against the print,
their proposition is Satz 1 restricted to $m>d$, with the residue system
negated and with their $\delta_2$ equal to one minus Heppner's; the result
page gives the comparison clause by clause.
[[../wiki/theory/g2_divergence/L926_actual_bridge_core_escape/_proof|L926's proof]]
uses Garcia–Tal's window bound at $m=3$, $d=2$ with constants that are only
said to exist, and names this paper as the source behind Proposition 1; the
print supports that use, at the read status below.
[[../wiki/theory/spine_potential/L683_garcia_tal_floor/_index|L683]] and
[[../wiki/theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
do not consume the theorem: each puts its own count for the 3x+1 map in its
place. Where pages of the corpus speak of "Heppner's Proposition 1" they
mean Garcia–Tal's Proposition 1, which is Satz 1 in the print. Where they
speak of "Heppner's constants" at $(\frac1{20},\frac{199}{200})$, the
numbers are the corpus's own for the 3x+1 map, in Garcia–Tal's
normalization: the print gives no value, and in its normalization the pair
is $(\frac1{20},\frac1{200})$. Where they say that the constants are only
shown to exist, that is the form of both statements; the print's proof
fixes them through two free choices, as the result page records.
[[../wiki/theory/g2_divergence/pole_excursions/L4603_finite_bank_reset_rigidity/_proof|L4603's proof]]
names "Heppner's census" for method credit: in the print that census is
Lemma 4, a count of the $n$ whose number of division steps is far from the
mean, in either direction.
[[lagarias_1985_generalizations/_index|Lagarias (1985)]] restates the two
theorems as his Theorem Q, with strict inequalities where the print has weak
ones.

**Read status: claims checked** for Satz 1: the setting (p. 317), Satz 1,
Satz 2 and the remark (p. 318) were read clause by clause on the page
images. The proof of Satz 1 (pp. 318–320) was read line by line once; the
steps it leaves to the reader were filled in for the 3x+1 case only, on the
result page. Lemma 3 is used as the print quotes it, and Rényi's book was
not read. Satz 2 was read as a statement; the print has no proof of it. The
whole paper, pp. 317–320, was read on the page images for the digest above.
No proof is verified, and nothing here is independently reviewed.

## Extracted result

- [[heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|Satz 1, p. 318]].
