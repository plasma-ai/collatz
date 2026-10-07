---
name: belk_bleak_2017_undecidability_torsion_brin_thompson_2v
title: "Belk–Bleak (2017): undecidability for asynchronous transducers and the Brin–Thompson group 2V"
desc: |
  Belk–Bleak, Trans. Amer. Math. Soc. 369 (2017), held as arXiv:1405.0982v1:
  the torsion problem in the Brin–Thompson group nV (n ≥ 2) is unsolvable
  (Theorem 1.1): a complete reversible Turing machine is conjugated to an
  element of 2V of finite order iff it is uniformly periodic, with
  Kari–Ollinger's theorem restated as Theorem 2.4; transducer periodicity and
  automata-group finiteness undecidable (Theorems 1.2, 1.3); Section 6
  completes incomplete machines for reachability. Claims checked; proofs
  unverified.
tags: []
sources: []
license: reserved
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T19:21:22Z
---

# Belk–Bleak (2017): undecidability for asynchronous transducers and the Brin–Thompson group 2V

[[_index|..]]

[[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/belk_bleak_2017_undecidability_torsion_brin_thompson_2v.pdf|belk_bleak_2017_undecidability_torsion_brin_thompson_2v.pdf]]: ...

[[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|theorem_1_1]]: For n ≥ 2 the Brin–Thompson group nV has unsolvable torsion problem: no
algorithm decides whether a word in its generators has finite order. Proved
for 2V by conjugating a complete reversible Turing machine to an element
whose order is finite iff the machine is uniformly periodic, and citing
Kari–Ollinger's undecidability of uniform periodicity. Claims checked;
proof not verified.

***

## Source and access

James Belk and Collin Bleak, *Some undecidability results for asynchronous
transducers and the Brin–Thompson group 2V*, Trans. Amer. Math. Soc. 369
(2017). The journal version is not held; its pagination and theorem numbering
were not compared with the held file. Held is the arXiv preprint
[arXiv:1405.0982v1](https://arxiv.org/abs/1405.0982v1) [math.GR], deposited
5 May 2014, 16 pages, fetched 2026-10-06 from
https://arxiv.org/pdf/1405.0982v1 with its arXiv record, TeX source and
rendered HTML in the `.arxiv/`, `.tex/` and `.html/` sidecars, and the
converter's canonical reading copy beside it. Held as
[belk_bleak_2017_undecidability_torsion_brin_thompson_2v.pdf](belk_bleak_2017_undecidability_torsion_brin_thompson_2v.pdf):
428,400 bytes; its printed page numbers equal its file pages. Result
numbering here is pinned to arXiv v1 and read on the page images; the
canonical reading copy numbers results consecutively (Theorem 1, 2, ...,
Theorem 7 for the print's Theorem 2.4), and those numbers are not used. The
arXiv record (https://arxiv.org/abs/1405.0982v1, read 2026-10-06) names
arXiv's non-exclusive distribution license, every other right reserved, so
the term is `reserved`.

## Digest and reading status

**Setting (Section 2, pages 3–4).** A Turing machine is a triple (S, A, T) of
a finite state set, a finite tape alphabet and a transition table of move
instructions (s, L or R, s′) and write instructions (s, a, s′, a′); a
configuration is a state with a two-sided tape in A^Z, and the instructions
define a transition relation on the configuration space S × A^Z (Definition
2.1). The machine is deterministic when every configuration has at most one
successor, reversible when deterministic with at most one predecessor for
every configuration, and complete when every configuration has a successor,
that is, there is no halting configuration (Definition 2.2); the authors
remark that all three conditions can be checked from the table, citing
Kari–Ollinger. Proposition 2.3: for a complete reversible machine the
transition relation is a bijection F of the configuration space. Uniformly
periodic means F^n is the identity for some n. Theorem 2.4, attributed to
Kari–Ollinger (MFCS 2008, their reference [21]) and stated without proof: it
is undecidable whether a given complete reversible Turing machine is
uniformly periodic.

**The torsion theorem (Theorem 1.1, page 1; Section 4, pages 6–9).**
[[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|Theorem
1.1]]: for n ≥ 2 the Brin–Thompson group nV has unsolvable torsion problem.
Since mV embeds in nV for m ≤ n, the case n = 2 suffices. The states and the
tape symbols are matched to dyadic subdivisions of the Cantor set, a
configuration encoding Φ sends (s_i, τ) to the pair (σ_i followed by the
encoded left half-tape, the encoded right half-tape) in C², and Theorem 4.2
shows that f_T = Φ ∘ F ∘ Φ^{-1} lies in 2V, acting by prefix replacement on a
dyadic subdivision with one rectangle per state and tape symbol. Proposition
4.3 makes the choice of f_T and a word for it effective; Proposition 4.4 gives
that f_T has finite order iff the machine is uniformly periodic, since
(f_T)^p = Φ ∘ F^p ∘ Φ^{-1}. With Theorem 2.4 the torsion problem in 2V is
undecidable. Theorem 4.5: the maximum order Ω(n) of a torsion element of 2V
with at most n rectangles in its numbered pattern pair is not bounded above by
any computable function. The introduction (page 1) records, citing
Belk–Matucci, that Thompson's F, T and V themselves have solvable word,
conjugacy and torsion problems, and notes (page 3) that the conjugacy problem
in 2V remains open.

**Transducers (Theorems 1.2 and 1.3, page 2; Section 5, pages 9–11).**
Theorem 1.2: no algorithm decides whether a given asynchronous transducer is
periodic, that is, whether some iterate of its rational function is the
identity. Theorem 1.3: the finiteness problem for groups generated by
asynchronous automata is unsolvable. Both follow from Theorem 5.2, that the
rational group R has a subgroup isomorphic to 2V, by a monomorphism that
conjugates each element of 2V to a rational function over the four-letter
alphabet {00, 01, 10, 11}. Read as statements only.

**Allowing halting (Section 6, pages 11–14).** For a reversible machine that
is not complete, a halting configuration has no successor and an inverse
halting configuration has no predecessor (Definition 6.1); the partial
transition function restricts to a bijection from the non-halting onto the
non-inverse-halting configurations. The construction subdivides C² into three
dyadic rectangles, one for the machine's configurations, one sink R_η and one
source R_ζ, and takes any element f_T of 2V that agrees with Φ ∘ F ∘ Φ^{-1} on
the encoded non-halting configurations, maps R_ζ bijectively onto R_ζ together
with the encoded inverse halting configurations, and maps the encoded halting
configurations together with R_η bijectively onto R_η; such an element can be
built effectively because the encoded halting and inverse halting sets are
finite unions of dyadic rectangles. Theorem 6.3 (any Turing machine is
effectively simulated by a reversible one, cited to Bennett 1973 and to
Morita–Shirasaki–Gono 1989 for a one-tape two-symbol machine) and Corollary
6.4 (halting from a finite starting configuration is undecidable for
reversible machines) then give Theorems 6.6–6.8: it is undecidable whether the
orbit of a given dyadic point under a given element of 2V meets a given dyadic
rectangle, or converges to a given dyadic point, and there is an element with
an attracting dyadic fixed point whose basin meets the dyadic points in a
non-computable set. The completion serves reachability and convergence
questions: in the construction for Theorem 6.7 every point of the sink
converges to one fixed point, so halting orbits become infinite, and the
construction is not a reduction for periodicity.

**Read status: claims checked** for Definitions 2.1 and 2.2, Proposition
2.3, Theorem 2.4 as the authors restate it (pages 3–4), Theorem 1.1 (page 1),
Theorems 1.2 and 1.3 (page 2), Theorem 4.2, Propositions 4.3 and 4.4 and
Theorem 4.5 (pages 7–8), Definition 6.1, the three conditions of the Section
6 construction (pages 11–12), Theorem 6.3, Corollary 6.4, Definition 6.5
(page 13) and Theorems 6.6–6.8 (page 14), each read clause by clause on the
page images of the held copy and in the canonical reading copy. The proofs of
Theorems 4.2 and 4.5, Propositions 4.4 and 2.3 and Theorems 6.6–6.8 were read
as exposition and are not verified. Not read: Section 3 on 2V, numbered
pattern pairs and the word problem (pages 5–6) beyond the statements it
supplies to Proposition 4.3; the proofs of Section 5 (pages 9–11); Examples
4.6 and 6.2 and the figures. Kari–Ollinger's theorem is consumed here in the
authors' restatement; the paper itself is held, and the theorem restated is
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|its
Theorem 8, periodicity of complete reversible Turing machines, which is
uniform periodicity on that compact space by its Lemma 1; claims checked]].

**Bears on.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead takes Theorem 1.1 as the compact model of its
route to Kourovka 21.74 (b): on the compact configuration space pointwise
periodicity is uniform (Kari–Ollinger's Lemma 1, page 7, with the corpus's
own proof note sketched on the theorem page) and torsion is the right target,
while on Z the lead's target is the pointwise notion, and it records the
Section 6 completion as the construction its route does not use]]; that
lead's own source theorem is Kari–Ollinger's counter-machine Theorem 3, held
and pinned on its card, not anything here.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/immortality_tradition_citations/_index|The
immortality_tradition_citations lead names Kari–Ollinger 2008 as the modern
edge of the mortality tradition; this card is the held consumer of that
paper's Turing-machine periodicity theorem]]. A prospective hook, consumed by
no page yet: Thompson's V, which
[[kohl_2017_collatz_groups/remark_1_4|Kohl 2017 identifies with CT_{2}(Z)]], has
solvable torsion problem by the authors' introduction, while 2V, which
contains V, does not; nothing here places 21.74 (b), which is not a torsion
problem.
