---
name: library/cassaigne_2002_intermediate_complexity
title: "Cassaigne (2002): infinite words of intermediate complexity"
desc: |
  Cassaigne (2002), DLT 2002, LNCS 2450, pages 173–184: publisher's PDF
  held; unread. The strip_zero_entropy_closure route records its Theorem 3
  with the worked phi(n) = sqrt(n) example as giving a uniformly recurrent
  binary word with log_2 p(n) ~ sqrt(n), in exponent form only; Theorem 3
  (page 178) and the example (page 183) are located on the print, not
  checked against the route's record, and no claim consumes the paper.
tags: []
sources: []
created: 2026-09-09T17:55:27Z
updated: 2026-09-22T19:22:22Z
---

# Cassaigne (2002): infinite words of intermediate complexity

[[library/_index|..]]

[[library/cassaigne_2002_intermediate_complexity/cassaigne_2002_intermediate_complexity.pdf|cassaigne_2002_intermediate_complexity.pdf]]: ...

***

## Source and access

Julien Cassaigne, *Constructing infinite words of intermediate
complexity*, in Masami Ito and Masafumi Toyama (eds.), *Developments in
Language Theory*, 6th International Conference, DLT 2002, Kyoto, Japan,
September 2002, Revised Papers, Lecture Notes in Computer Science
**2450**, Springer, 2003, pp. 173–184. DOI
[10.1007/3-540-45005-X_15](https://doi.org/10.1007/3-540-45005-X_15);
Crossref records the editors, the pages, the 2003 publication year and
the ISBNs 978-3-540-40431-6 and 978-3-540-45005-4 but no volume number;
the print's first-page footer, "M. Ito and M. Toyama (Eds.): DLT 2002,
LNCS 2450, pp. 173–184, 2003. © Springer-Verlag Berlin Heidelberg 2003",
carries the volume number the corpus cites. The first page prints the
title, the author's affiliation (Institut de Mathématiques de Luminy,
CNRS UPR 9016 / FRUMAM, Marseille) and the abstract: two constructions
of infinite words whose complexity function grows faster than any
polynomial and slower than any exponential, the first simple but not
uniformly recurrent, the second uniformly recurrent with the growth of
the complexity function chosen in a large family. The held file is the
publisher's PDF, Springer's per-chapter download, sponsor-purchased
2026-09-22 through `https://doi.org/10.1007/3-540-45005-X_15` (the
chapter is not open access; the file prints no license notice, and this
card claims no redistribution right). It has 12 PDF pages carrying the
printed pages 173–184, the
publisher's typeset file with a reliable text layer; no download stamp
or license notice is printed. Held as
[cassaigne_2002_intermediate_complexity.pdf](cassaigne_2002_intermediate_complexity.pdf):
248,822 bytes, SHA-256
`8c18853ca74e4b2c2041e17ae569db2273b9c0abb5060863c9ee54d2ed960ce7`.

## Digest and reading status

The title announces the construction of infinite words of intermediate
complexity; the corpus records one instance of it.
[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|L527's
strip_zero_entropy_closure route]] names it as the citation that could
discharge one standing obligation of its counterexample class W_F -- the
uniformly recurrent stream of factor complexity 2^{Theta(sqrt m)} whose
bits feed the class's spacered cell corridors: the route records that
Theorem 3, with the worked example phi(n) = sqrt(n), gives a uniformly
recurrent binary word with log_2 p(n) ~ sqrt(n), and seconds it by
Greenfeld–Moreira–Zelmanov's minimal-subshift construction
(arXiv:2408.03403, Proposition 1.2). The route carries its own caveat
that both prints deliver the exponent form log_2 p(n) = Theta(sqrt n),
which is all its collision arithmetic consumes, and not
p(n) asymptotically 2^{sqrt n} with constants outside the exponent, and
that Cassaigne's introduction states the sharp form was not achieved.
The theorem number, the example, the binary alphabet, the uniform
recurrence and the caveat are the route's readings; none of them has
been checked clause by clause against the print, and the theorem's exact
hypotheses -- which functions phi are admissible, and in what sense the
asymptotics hold -- are recorded below only as located, not as read for
the route. The route classes the obligation as dischargeable by
citation, at tier 0, and no claim consumes the paper.

As located in the text layer and on the page image of page 178 when the
file was filed, to identify the paper and find its results, and read at
statement level only: Section 1, "Introduction" (pages 173–174), defines
the complexity function p_u(n) of an infinite word u, says that a typical
intermediate complexity function would grow as 2^{sqrt n}, that the
author was "not able to achieve p_u(n) ~ 2^{sqrt n}" and so requires only
log p_u(n) ~ sqrt n, and fixes log as the logarithm in base 2 and
A_2 = {0, 1} as the alphabet of most words considered (page 174);
Section 2, "First Construction" (pages 174–177), states Theorem 1 (page
174), Proposition 1 and Theorem 2 (page 176); Section 3, "Second
Construction" (pages 177–183), states Theorem 3 (page 178): for a
function phi from the non-negative reals to themselves with (i) phi(t)
growing faster than log t, (ii) phi differentiable except possibly at 0,
(iii) phi'(t) bounded by a multiple of t^{-beta} for some positive beta,
and (iv) phi' decreasing, there is a uniformly recurrent infinite word u
in A_2^N with log p_u(n) ~ phi(n); the sentence after it says phi(n) can
be taken equal to n^alpha for any 0 < alpha < 1, "which includes the case
phi(n) = sqrt n"; Lemmas 1–7 follow (pages 178–182), "Lemmas 1, 4, and 7
conclude the proof of Theorem 3" (page 183), and the Example phi(n) =
sqrt n lists the first values of the substitution psi and the prefixes
x_k (page 183); the references (page 184) are eleven items, Lothaire 2002
and Morse–Hedlund 1938 among them. These statements were located and
read at statement level, not checked clause by clause against the
route's record; no proof was read, and no result page is extracted.

**Read status: unread.** The first page, the introduction, the section
headings and the statements named above were read to identify the file
and locate its results; the statements attributed to Theorem 3 in the
first paragraph are the strip_zero_entropy_closure route's record, and
neither they nor the located statement were checked clause by clause
against each other. No proof is verified and no result page is extracted.
A reader who takes up the chapter should read Theorem 3, its worked
example and the introduction's remark on the sharp form against the
route's record, then upgrade this card and record any discrepancy there.
