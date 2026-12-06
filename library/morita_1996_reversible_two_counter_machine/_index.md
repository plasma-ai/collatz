---
name: morita_1996_reversible_two_counter_machine
title: "Morita (1996): Universality of a reversible two-counter machine"
desc: |
  A deterministic k-counter machine is simulated by a reversible one with two
  more counters (Theorem 3.1), without garbage with k + 2 more (Theorem 3.2),
  and a reversible one by a reversible two-counter machine through prime-power
  coding (Theorem 4.1), so reversible two-counter machines are universal
  (Theorem 4.2). Kari–Ollinger, behind L19's fence lead, cite it for
  mortality- and period-preserving conversions the print does not state.
  Publisher's scan read; claims checked, proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:03:36Z
updated: 2026-11-17T01:10:34Z
---

# Morita (1996): Universality of a reversible two-counter machine

[[_index|..]]

***

## Source and access

Kenichi Morita, *Universality of a reversible two-counter machine*,
Theoretical Computer Science **168** (1996), no. 2, 303–320. DOI
[10.1016/S0304-3975(96)00081-3](https://doi.org/10.1016/S0304-3975(96)00081-3).
The first page prints the journal line "Theoretical Computer Science 168
(1996) 303–320", the author's affiliation (Department of Industrial and
Systems Engineering, Faculty of Engineering, Hiroshima University) and the
footer "0304-3975/96/$15.00 © 1996—Elsevier Science B.V. All rights reserved"
with "PII S0304-3975(96)00081-3"; the issue number comes from the Crossref
record.

The file read is the publisher's PDF from ScienceDirect, fetched from
`https://www.sciencedirect.com/science/article/pii/S0304397596000813`. It has
18 PDF pages, the printed pages 303–320 as 300 dpi bilevel scans with an OCR
text layer, with no cover sheet and no download stamp.

The term was read from the notice the file prints, "© 1996—Elsevier Science
B.V. All rights reserved" (page 303). The DOI's Crossref record
(`https://api.crossref.org/works/10.1016/S0304-3975(96)00081-3`, read
2026-10-18) names, for the version of record from 2013-07-17, Elsevier's open
access user license (https://www.elsevier.com/open-access/userlicense/1.0/,
read 2026-10-18), under which users may "access, download, copy, translate,
text and data mine" the articles for non-commercial purposes but "may not
redistribute, display or adapt" them; it is not an open license.
ScienceDirect's article page refused automated reads (HTTP 403) on
2026-10-18. The term is `reserved`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Printed pages 303–320 are file pages 1–18 (file page n is printed page
302 + n); every page number below is a printed page. The paper shows that
reversible counter machines, in which every configuration has at most one
predecessor, are computation-universal with two counters: it converts an
arbitrary deterministic counter machine into a reversible one and then
reduces the number of counters.

**Definitions (pages 304–306).** Definition 2.1: a k-counter machine CM(k)
M = (k, Q, δ, q_0, q_f) has a finite state set Q, an initial state q_0, a
final (halting) state q_f and k counters, drawn as one-way tapes that read Z
on the leftmost square and P elsewhere; δ consists of quadruples [q, i, s, q'],
which test whether counter i is zero (s = Z) or positive (s = P), and
[q, i, d, q'], which decrement, keep or increment counter i (d ∈ {−, 0, +}).
Definition 2.2: a configuration (instantaneous description) is
(q, n_1, …, n_k) ∈ Q × N^k with N = {0, 1, …}, and the one-step relation is
given by five cases. Definition 2.3 says when two quadruples overlap in domain
or in range; a quadruple is deterministic (reversible) when no other quadruple
overlaps it in domain (range), and M is deterministic (reversible) when every
quadruple is, so that every configuration of a deterministic (reversible)
machine has at most one successor (predecessor) (page 306). Only deterministic
machines are considered.

**Results.** Lemma 3.1 (page 306): a deterministic CM(k) can be replaced by
one in which at most two quadruples enter any state (state-degeneration degree
at most 2) with the same relation between starts in q_0 and halts in q_f.
Theorem 3.1 (page 308): for every deterministic CM(k) M there is a
deterministic reversible CM(k + 2) M' such that, for all m, n ∈ N^k,
(q_0, m) reaches (q_f, n) under M if and only if (q_0, m, 0, 0) reaches
(q_f, n, h, 0) under M' for some h ∈ N. Counter k + 1 keeps, as a binary
number, the history of which of the two quadruples entering a state was used,
and counter k + 2 is working space (pages 308–309); Example 3.1 (pages
309–311) converts an adding machine. Theorem 3.2 (page 311): there is
moreover a deterministic reversible CM(2k + 2) M'' such that
(q_0, m, 0, …, 0) reaches (p_0, m, 0, 0, n) under M'' if and only if (q_0, m)
reaches (q_f, n) under M, built from a forward stage, a copy stage and a
backward stage that erases the history, after Bennett (pages 311–313).
Propositions 4.1–4.2 (page 313), cited to Minsky: a CM(5) simulates any Turing
machine, and a CM(2) any CM(k). Theorem 4.1 (page 313): for every
deterministic reversible CM(k) M there is a deterministic reversible CM(2) M'
such that, for all m, n ∈ N^k, (q_0, m) reaches (q_f, n) under M if and only
if (q_0, p_1^{m_1} ⋯ p_k^{m_k}, 0) reaches (q_f, p_1^{n_1} ⋯ p_k^{n_k}, 0)
under M', p_i being the i-th prime; the statement names
M' = (2, Q', δ', q_0', q_f') and then writes q_0 and q_f in the equivalence.
The proof (pages 313–316) gives the quadruple families (7.1)–(11.p_i.2), which
multiply, divide and test divisibility by p_i with counter 2 as working
space, and Example 4.1 (pages 316–319) lists the 93 quadruples for a
three-counter machine. Theorem 4.2 (page 319): for every deterministic Turing
machine T there is a deterministic reversible CM(2) that simulates T, from
Proposition 4.1 and Theorems 3.1, 3.2 and 4.1; "simulates" is not defined
formally. The concluding remarks (page 320) say the conversions were tested
by computer simulation.

**What the print does not state.** Each simulation theorem relates halting
computations from designated starting configurations, the initial state with
the added counters zero (Theorems 3.1–3.2) or counter 1 holding the
prime-power code of the input and counter 2 zero (Theorem 4.1), to halting
computations of the given machine. None says anything about configurations
outside that form (an arbitrary history value, a nonzero working counter, a
first counter that is not a code, an intermediate state of a gadget), about
infinite runs, or about completeness, and the words mortal, immortal,
periodic, complete and decidable do not occur in the paper; "completed"
occurs once, on page 315, in "When division is completed".

**Prospective consumers.**
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/_index|The
Kari–Ollinger (2008) card]] holds the paper that cites this one as its
reference [5].
Theorem 1's sketch there (its page 4) takes from it "an effective
immortality/mortality preserving conversion of an arbitrary k-CM into a
2-RCM", the remark after Theorem 1 gives the constructed machine a mortal
reverse, and the appendix proof (its page 14) uses "the techniques of [5]" to
make a four-counter machine reversible and two-counter "without changing the
mortality status of the machine". Theorem 6's sketch (its pages 5–6) takes
from the construction the undecidability of reachability between two states
of a 2-RCM without periodic configurations, and a conversion of three-counter
into two-counter reversible machines that "preserves periodic orbits" but not
completeness; Theorem 7's sketch takes from it the undecidability of halting
for 2-RCM. Against the print: composing Theorems 3.1 and 4.1 does give an
effective conversion of a deterministic k-counter machine into a reversible
two-counter machine that preserves reachability between designated
configurations, but the preservation of mortality and of periodic orbits is
not a statement of the print, which is silent on the configurations outside
the designated ones, and neither is the undecidability that Theorems 6 and 7
take from it. If those properties hold, they are
properties of the constructions of Theorem 3.1 (quadruples (1.1)–(2.21),
pages 308–309) and Theorem 4.1 (quadruples (7.1)–(11.p_i.2), pages 313–316),
which this card has not checked. The undecidability of halting for 2-RCM
follows from Theorem 4.2 and the halting problem once "simulates" is made
precise, but the paper does not state it either. Kari–Ollinger also use an
instruction format of their own, which they say follows this paper (their
page 3); the translation between the two formats is not in the print. So
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|the
Kari–Ollinger Theorem 3]], through their Theorem 1, and
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6|the
Kari–Ollinger Theorem 6]] rest on properties of Morita's constructions that
the print does not record.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|L19's
ct_cycle_finiteness_fence lead]], whose first failure point is Theorem 3's
reliance on this conversion, is therefore not discharged by holding the paper:
the mortality-preservation step still needs a check against the constructions
or a proof of its own.
[[../wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977
does not rest on this conversion: its fragment landing proves Kari–Ollinger's
Theorems 3 and 6 in the kernel from Mathlib's halting problem, by
constructions of its own, over a promise class that holds every complete
reversible machine and is the class its reductions consume]].

**Read status: claims checked.** Definitions 2.1–2.3 (pages 304–306), Lemma
3.1 (page 306), Theorems 3.1 (page 308), 3.2 (page 311), 4.1 (page 313) and
4.2 (page 319) and Propositions 4.1–4.2 (page 313) were read clause by clause
on the page images, which were read for all eighteen pages; the absence of
any statement on mortality, periodicity, completeness or decidability was
checked on those images and by a search of the text layer. The proofs and
their quadruple tables were read as exposition and are not verified, and
Examples 3.1 and 4.1 were not checked. This card extracts no result page.
