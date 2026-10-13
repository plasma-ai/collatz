---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature
title: Novelty and dependency audit
desc: |
  What the candidate proof imports (Zudilin's finite polynomial algebra,
  its TeX source not held), why the imported paper's own theorem does not
  cover the ramp value, the p-adic Tschakaloff literature located
  (Vaananen survey, AMV Acta Arith. 127 window check), and the standing:
  the 2-adic lemma is a special case of Vaananen-Wallisser 1991 Theorem 1.
tags: []
sources: []
created: 2026-07-30T10:25:06Z
updated: 2026-10-07T21:31:06Z
---

# Novelty and dependency audit

***

This is a tier-0 novelty and dependency audit.  It is not a claim that the
candidate theorem is new.

## Primary construction actually used

Wadim Zudilin, *An elementary proof of the irrationality of Tschakaloff
series*, arXiv:math/0506086:

- landing page: `https://arxiv.org/abs/math/0506086`;
- fetched TeX source: `evidence/assets/literature/zudilin_math0506086.tex`, not
  held, since no license on record permits its redistribution;
- source archive: `https://arxiv.org/e-print/math/0506086` (its only member is
  the TeX source above); the paper's library card is
  [[../library/zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005)]].

Equations (3)--(10) give the polynomial expansion and denominator clearing
transposed in `derivation.md`.  The paper's theorem is Archimedean: for
\(q=q_1/q_2\), it assumes
\[
\gamma=\frac{\log |q_2|}{\log |q_1|}
       <\frac{3-\sqrt5}{2}.
\]
For the present \(q=3^{2a}/2^{2a}\),
\(\gamma=\log 2/\log 3\), which is larger than the displayed threshold.
Thus the paper's stated irrationality theorem does **not** settle the ramp
value.  The candidate proof imports only its finite algebra and reproves
the place-specific estimates.

## P-adic literature located

Keijo Väänänen's survey on arithmetic properties of q-series was fetched
from the Research Institute for Mathematical Sciences:

- carded on its library card,
  [[../library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]];
- source URL:
  `https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1665-08.pdf`.

The survey points to p-adic Tschakaloff work, including Väänänen--Wallisser,
*Journal of Number Theory* **39** (1991), 225--236, and to
Koivula--Sankilampi--Väänänen, *A linear independence measure for the
values of Tschakaloff function and an application*, *JP Journal of Algebra,
Number Theory and Applications* **6** (2006), 85--101.  The latter title
and metadata were independently confirmed on the journal's publisher
index, but its full text was not available.

The 1991 paper is carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen--Wallisser (1991)]],
claims checked there: Theorem 1 was read clause by clause on its page 226
against the ramp lead's D = 1 transcription and the zbMATH review's statement
on its [[../library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1]]
page, which agree with the print; the proof is unread there, and
whether the lead's copy is the file the card read is not checked.
The survey prints the second author's name as "Walliser"; the card
spells it "Wallisser". The ramp lead's main page records the 1991 paper
as primary-read in full, a reading the card does not check beyond
Theorem 1.

The official primary

M. Amou, T. Matala-aho, K. Väänänen,
*On Siegel--Shidlovskii's theory for q-difference equations*,
*Acta Arithmetica* **127** (2007), 309--335,
DOI `10.4064/aa127-4-2`,

was inspected at the publisher URL
`https://www.impan.pl/shop/en/publication/transaction/download/product/83675`;
it is held on its library card,
[[../library/amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|Amou–Matala-aho–Väänänen (2007)]],
whose reading of Theorem 5.1 agrees with the window and values below.
Its Theorem 5.1 treats values at a place \(v\) with \(|q|_v<1\), subject
to an explicit window
\[
-B(\varrho_0)/A(\varrho_0)<\lambda\leq-1.
\]
For the present small parameter
\(q=2^{2a}/3^{2a}\) at \(v=2\),
\(\lambda=-\log_2 3\).  At the paper's illustrative
\(\delta=1/2\), single-function \(s=m=1\) parameters, the lower endpoint
is about \(-1.068\), so that instance does not apply.  No proof that some
other admissible parameter choice does or does not cover
\(-\log_2 3\) was obtained here; this theorem is therefore not imported
into the candidate proof.

## Standing

The search confirms that p-adic Tschakaloff values are an established
literature, and the specialized 2-adic lemma of `derivation.md` is
already in print.  Väänänen--Wallisser (1991), Theorem 1 (page 226,
claims checked on its card), at \(D=1\) takes \(q=s/r\) with
\((s,r)=1\), \(r>0\), \(|s|>1\), \(p\mid s\), the series
\(f(z)=\sum_{n\ge0}q^{n(n-1)/2}z^n\) and any \(\gamma_1\in\mathbb Q^\times\);
at \(s=2^{2a}\), \(r=3^{2a}\), \(p=2\) one has \(f=T_Q\) with
\(Q=(3/2)^{2a}\), and the window value
\(\gamma=1-\log 2/\log 3\) lies below \(\Gamma(1)=(3-\sqrt5)/2\)
(certified by \(3^{89}<2^{144}\) and \(199^2<5\cdot 89^2\)), so the
measure gives \(T_Q(z)\notin\mathbb Q\) for every
\(z\in\mathbb Q^\times\), the lemma included.  The ramp lead's
proof-route section reaches the same conclusion from the
Väänänen--Wallisser (1989) SATZ at \(\ell=1\).  No proof of either
printed theorem was verified here, and the 2006 primary is not held.
No novelty attaches to the lemma; the collapse (3) to that single value
and the DIV\(*\)-and-H1 membership are the lead's own composition, with
no literature novelty asserted for them.
This paragraph read "novelty is unresolved" until 2026-10-07, when it
was corrected from the 1991 Theorem 1 as checked on its card.
