---
name: slater_1967_pcps
title: "Slater (1967): gaps and steps for the sequence nθ mod 1"
desc: |
  Slater (1967), Gaps and steps for the sequence n theta mod 1, Proc.
  Cambridge Philos. Soc. 63, 1115-1123, read in print. It proves the
  three gap (return-time) theorem the corpus's cf_lock leads name, for
  the interval [0, phi): gaps a, b and a + b, with densities and
  continued-fraction formulas. It also proves the three step theorem
  for {1 theta}, ..., {N theta} and a gap-step duality for rational
  theta. The interval at any position is only reported, as Florek's.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:49:41Z
updated: 2026-12-05T03:03:59Z
---

# Slater (1967): gaps and steps for the sequence nθ mod 1

[[_index|..]]

[[slater_1967_pcps/three_gap_theorem|three_gap_theorem]]: Slater's three gap (return-time) theorem, read in print: the gaps
between successive r >= 0 with {r theta} < phi are a, b or a + b,
where a and b are the least positive integers with {a theta} < phi
and {b theta} > 1 - phi (display (17)); for irrational theta the
densities (18) and the continued-fraction values and frequencies
(35)-(37). Stated for the interval [0, phi) only, any phi in (0, 1);
the interval at any position is reported as Florek's statement.

***

## Source and access

Noel B. Slater, *Gaps and steps for the sequence nθ mod 1*, Proceedings
of the Cambridge Philosophical Society **63** (1967), no. 4, 1115–1123
(received 25 November 1966). DOI
[10.1017/S0305004100042195](https://doi.org/10.1017/S0305004100042195)
(Crossref: Cambridge University Press, in print October 1967, online 24
October 2008); zbMATH Zbl 0178.04703 (a bibliographic record without
review text; ISSN 0008-1981).

The copy read for this card is the publisher's PDF from Cambridge University
Press (each page carries the footer "https://doi.org/10.1017/S0305004100042195
Published online by Cambridge University Press"): nine physical pages,
printed pp. 1115–1123 (PDF p. $n$ is printed p. $1114+n$), a scanned journal
print with an OCR text layer (ABBYY FineReader) that garbles the formulas;
503,789 bytes. The address it was fetched from was not recorded. Its first
page prints "Proc. Camb. Phil. Soc. (1967), 63, 1115", "PCPS 63–130" and
"Printed in Great Britain", the title, the author's name with "Department of
Applied Mathematics, University of Hull", and "(Received 25 November 1966)".
Every page was read on its page image, and the page and display numbers on
this card are the printed ones. The file prints no copyright line and names
no license; the journal's article page
(https://www.cambridge.org/core/product/identifier/S0305004100042195/type/journal_article,
read 2026-12-05) states "Copyright © Cambridge Philosophical Society 1967"
and does not mark the article Open Access, every other right reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

The paper prints no abstract. The abstract on the publisher's record is its
opening paragraph (p. 1115) without the two displays, which are
$\{r\theta\}<\phi$, numbered (1), and
$\{1\theta\},\{2\theta\},\ldots,\{N\theta\}$, numbered (2).

The survey
[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé (1998)]]
quotes the three gap theorem in its Section 4 and says that the formulation is
Slater's (its reference [51] is this paper; [49] is Slater's 1950 paper in the
same journal, volume 46, 525–534, and [50] Slater's 1964 Compositio paper).
The
[[slater_1967_pcps/three_gap_theorem|result page]] says where the survey's form
differs from the print. Slater's other two papers are not carded.

## Digest and reading status

The paper has no numbered theorems; its results are numbered displays. With
$\{x\}$ the fractional part and $[x]$ the integral part, it treats two
problems for a real $\theta$ in $(0,1)$ (p. 1115): the gap problem, the
differences between successive $r\ge0$ with $\{r\theta\}<\phi$, and the step
problem, the lengths of the intervals into which
$\{1\theta\},\ldots,\{N\theta\}$ cut $[0,1]$. The introduction says that
Slater's 1950 paper found the gap lengths and numbers by continued fractions,
that Florek then remarked that the three-gap result for irrational $\theta$
follows from an elementary argument, and that Świerczkowski, Surányi, Sós and
Halton later treated the step problem without reference to the gap results.

- **Section 2, simple results for steps** (pp. 1115–1117). Let $\{a\theta\}$
  and $\{b\theta\}$ be the least and greatest of the distinct, non-zero
  numbers $\{1\theta\},\ldots,\{N\theta\}$, and $\alpha=\{a\theta\}$,
  $\beta=1-\{b\theta\}$, $A=[a\theta]$, $B=1+[b\theta]$ (display (3)). Then
  $\max(a,b)\le N\le a+b-1$ (displays (4), (5)), and the $N+1$ steps are
  $N+1-a$ of length $\alpha$, $a+b-N-1$ of length $\alpha+\beta$ and
  $N+1-b$ of length $\beta$, each with its rule for the next point in order
  (display (7), the three step theorem, which the paper says is contained in
  Świerczkowski and Sós). Adding the lengths gives the "basic formula"
  $b\alpha+a\beta=1$, that is $aB-bA=1$, with $A/a<\theta<B/b$ (displays
  (8)–(10)). Notes (I)–(IV) follow, among them the step numbers for
  $\{1\theta\},\ldots,\{(N-1)\theta\}$ (display (7′)).
- **Section 3, simple results for gaps** (pp. 1117–1119). The three gap
  theorem, displays (12)–(18), on the
  [[slater_1967_pcps/three_gap_theorem|result page]]; for rational
  $\theta=p/q$ and $\phi=(f+1)/q$ the numbers of gaps $a$, $a+b$, $b$ over
  $0\le r\le q$ are $f+1-\alpha q$, $(\alpha+\beta)q-(f+1)$, $f+1-\beta q$
  (displays (19)–(21)); and $\min(a,b)<1/\phi<a+b$ (display (22)).
- **Section 4, continued fraction results** (pp. 1119–1121). With
  $\theta=[0,x_1,x_2,\ldots]$ irrational, convergents $p_m/q_m$ and
  $\eta_m=(-1)^m(q_m\theta-p_m)$ (displays (23)–(26)), every positive $N$ is
  uniquely $(n+1)q_m+q_{m-1}+k$ with $m\ge0$, $0\le n\le x_{m+1}-1$ and
  $0\le k\le q_m-1$, and the steps for that $N$ have lengths $\eta_m$,
  $\eta_{m-1}-n\eta_m$, $\eta_{m-1}-(n+1)\eta_m$ and numbers
  $nq_m+q_{m-1}+k+1$, $q_m-(k+1)$, $k+1$ (displays (30)–(33)); display (34)
  gives the changes for rational $\theta$ and corrects a formula of Halton.
  The gap results are displays (35)–(37) for irrational $\theta$, on the
  result page, and (38)–(41) for rational $\theta$.
- **Section 5, gaps and steps for related rationals** (pp. 1121–1122). For
  $\theta=p/q$ and $\theta'=p'/q$ with $pp'\equiv1\bmod q$, the gaps for
  $\{r'\theta'\}\le N/q$ are $q$ times the steps of
  $\{1\theta\},\ldots,\{N\theta\}$, and the gap numbers over $0\le r'\le q$
  equal the step numbers (display (44)); the continued fraction of $\theta'$
  is that of $\theta$ with its partial quotients reversed (display (49)).

**Results.**

- [[slater_1967_pcps/three_gap_theorem|Three gap theorem]] (displays (17),
  (18) and (35)–(37), pp. 1118–1121): the gaps $a$, $b$, $a+b$ for
  $\{r\theta\}<\phi$, their densities, and their continued fraction form.

Without a result page: the three step theorem (displays (7) and (33)); the
basic formula (displays (8)–(10)); the exact gap numbers for rational
$\theta$ (displays (21) and (41)); the bound (22); the duality (44) with the
reversal (49). The paper has no result of its own for a shifted sequence
$\{r\theta+\gamma\}$ or for an interval away from 0: p. 1118 reports the form
$\mu\le\{r\theta\}<\mu+\phi$ as a statement of Florek for irrational $\theta$
(its reference (1), Colloq. Math. 2 (1951), 323–324, not carded and not
read), and the result page quotes the sentence.

How the corpus states it. The lead
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/slater_return_times/_index|slater_return_times]]
names Slater's return-time theorem, with the full citation of this paper, as
the classical instrument whose quantifier matches the (R-b) absolute-F0
clause of
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_b_uniform_intercept_timing/_index|L441's uniform-intercept-timing door]]:
return times of $\{n\theta+\gamma\}$ to any interval take at most three
values, one the sum of the other two, set by the continued fraction of
$\theta$ and the interval's length, uniformly in the interval's position and
hence in the intercept. It is tier-0 literature context there, consumed by
nothing.
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/leads/stratum_closure_chain/_index|stratum_closure_chain]]
composes the same theorem with L381's SEP as the third link of its
chain, and the leads index of
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/_index|L441]]
repeats the desc. Against the print: the three values and their continued
fraction form are this paper's, for the interval $[0,\phi)$; the interval at
any position, which is what carries the intercept, is not, and the print
reports it as Florek's statement. The print has no hypothesis on the length:
the survey's $\beta<\frac12$ is in the print only as the convention that
$\phi\le\frac12$ "will usually be assumed" (p. 1117).
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
names Slater's three-gap return-time theorem as giving "<= 3 values for any
interval; the special length eta_m degenerates it to 2", classical context
for its self-contained Lemma GS, and
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof|L346's proof]]
lists a "Slater-degenerate return structure" among two classical
imports, while the lemma package calls Lemma GS self-contained; in the print
the two-value case is equality in display (15), $\phi=\alpha+\beta$.
[[../wiki/research/g1_tower/shared_break_ledger_l428/leads/quantized_record_improvement/_index|quantized_record_improvement]]
files "Slater/three-distance" among spacing instruments and names
"Florek–Slater's exact three-letter renewal law"; the print credits Florek
with the elementary argument for the three gaps and with the moved interval,
and Florek's note itself is unread. The l526 pages
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/merge_renorm_gap_functional/_index|merge_renorm_gap_functional]]
(a "Slater-form structure theorem" sought for the carry spectrum),
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/three_gap_rotation_port/_index|three_gap_rotation_port]]
(no finite-alphabet three-gap or Slater theorem meets the S-adic
hypotheses; dead),
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_corner_displacement/_index|unexplored_leads_corner_displacement]]
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/carry_spectrum_order_gaps/_index|carry_spectrum_order_gaps]]
use the name as a genre label only.

**Read status: claims checked** for the three gap theorem: displays (1), (3),
(12)–(18), (22)–(26) and (35)–(37) and the sentences around them were read
clause by clause on the page images of pp. 1115 and 1117–1121. The rest of
the paper, pp. 1115–1123, was read once on the page images for the digest
above. The arguments were read for structure and no proof is verified; no
statement of Florek's note or of Slater's 1950 paper was read. Nothing here
is independently reviewed.

## Extracted result

- [[slater_1967_pcps/three_gap_theorem|Three gap theorem, displays (17), (18) and (35)–(37)]].
