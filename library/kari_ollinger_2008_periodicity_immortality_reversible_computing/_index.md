---
name: kari_ollinger_2008_periodicity_immortality_reversible_computing
title: "Kari–Ollinger (2008): periodicity and immortality in reversible computing"
desc: |
  Kari and Ollinger, MFCS 2008, LNCS 5162, 419–430, read as the HAL preprint
  hal-00270815v1 with its appendices (term reserved). For reversible counter
  machines, immortality (Theorem 1) and pointwise periodicity (Theorem 3)
  are undecidable with two counters, uniform mortality and uniform
  periodicity decidable (Theorems 2, 4), a periodic configuration
  undecidable for complete 3-RCM (Theorem 6); Turing machines and cellular
  automata follow (Theorems 7–12). Claims checked; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-07T00:43:40Z
updated: 2026-11-05T19:33:37Z
---

# Kari–Ollinger (2008): periodicity and immortality in reversible computing

[[_index|..]]

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|theorem_3]]: No algorithm decides whether a given reversible two-counter machine is
periodic, every configuration of S × N^2 returning to itself. Proved by
turning a reversible two-counter machine with mortal reverse into a
complete one that runs it forwards and backwards, periodic iff the given
machine is mortal, mortality being undecidable (Theorem 1). Page 5; proof
sketch read, not verified.

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6|theorem_6]]: No algorithm decides whether a given complete reversible three-counter
machine has a periodic configuration, nor whether a given, not necessarily
complete, reversible two-counter machine has one. Proof: a reversible
two-counter machine without periodic configurations runs forwards and
backwards between two marked states, with a third counter counting every
direction switch outside them, so a cycle exists iff one marked state
reaches the other. Pages 5–6; proof sketch read, not verified.

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|theorem_8]]: No algorithm decides whether a given complete reversible Turing machine
(moving-tape model) is periodic; on this compact configuration space
periodic means uniformly periodic (Lemma 1), the form Belk–Bleak restate as
their Theorem 2.4. Proved from Theorem 7, undecidability of immortality for
reversible Turing machines, by a complete machine that runs a given one
forwards and backwards. Page 9, full proof page 19; read, not verified.

***

## Source and access

Jarkko Kari and Nicolas Ollinger, *Periodicity and immortality in reversible
computing*, in Mathematical Foundations of Computer Science 2008 (MFCS 2008),
Lecture Notes in Computer Science 5162, Springer, 2008, 419–430. The copy read
is the authors' preprint deposited in HAL as
[hal-00270815](https://hal.science/hal-00270815v1) (version 1, submitted 7 April
2008, the deposit's file `mfcs.pdf`), retrieved from the record as
kari_ollinger_2008_periodicity_immortality_reversible_computing.pdf.
It has 28 PDF pages: the HAL cover sheet, then the paper's pages 1–27 (paper
page n is PDF page n + 1). Pages 1–12 are the paper as submitted to the
conference (abstract, introduction, three sections, references); page 13 opens
Appendix A, "Full Proofs", written for the referees, with the full proofs of
Theorems 1, 4, 7, 8 and 12 (pages 14–21); page 22 is blank, and Appendix B
(pages 23–27) documents the authors' Gnirut toolkit for programming reversible
Turing machines. The LNCS chapter is the twelve-page version; its numbering was
not checked against the preprint, and every label and page below is the
preprint's. The text layer is good and was used to locate statements, which were
then read on the page images.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

Terms. The cover sheet prints HAL's standard deposit statement and the
"Autorisation HAL" badge captioned "HAL Authorization", and no license line;
the record's licence field, read through HAL's metadata interface on
2026-10-07, names HAL's authorisation
(`https://about.hal.science/hal-authorisation-v1/`). That is the
repository's distribution authorisation and not an open license, so the
term is `reserved`, and no redistribution right is inferred. Belk–Bleak cite
the paper as their reference [21] and restate its Turing-machine periodicity
theorem (Theorem 8 here) as their Theorem 2.4
([[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/_index|carded and claims checked there]]).

## Digest and reading status

Setting (pages 1–4). Each model is a transformation F of its configuration
space, possibly partial; configurations where F is undefined are halting. F
is immortal if some configuration never reaches a halting one, mortal if
every configuration eventually halts, and uniformly mortal if one time bound
serves every configuration. Periodicity is defined for complete systems (no
halting configurations): F is uniformly periodic if F^n is the identity for
some n ≥ 1, and periodic if every configuration x has some n ≥ 1 with
F^n(x) = x. On the compact spaces of Turing machines with moving tape and of
cellular automata, mortality is uniform and periodicity is uniform (Lemma 1,
page 7; Section 3.3, page 11); for counter machines the notions differ
(page 2), and Example 1 (page 4) is a complete reversible two-counter
machine that is periodic but not uniformly periodic.

Counter machines (pages 3–4). A k-counter machine is a triple (S, k, T) with
a finite state set S and a transition table T ⊆ S × {0, +}^k × Z_k ×
{−, 0, +} × S; the instruction (s, u, i, φ, t) applies to a configuration
(s, v), v ∈ N^k, exactly when the zero pattern of v is u, and it moves to
state t after changing counter i by φ; a decrement is not allowed where u
reads the counter as zero. The machine is deterministic (a k-DCM) when at
most one instruction applies to any configuration, so that T defines a
partial transition function on S × N^k; the reverse machine M^{-1} has the
reversed instructions, and M is reversible (a k-RCM) when both M and M^{-1}
are deterministic. Example 1 (page 4): the complete 2-DCM with states l, l',
r, r' that moves the tokens of the first counter to the second in states l,
l' and back in states r, r' is reversible (its reverse swaps l with r and l'
with r'); the introduction (page 2) cites it as periodic without being
uniformly periodic, while the example's own sentence calls it "locally
periodic but not periodic", the same two notions under other words. Checked
here against its table (author-recorded): every configuration lies on a
finite cycle, the cycle through (l, 0, N) has length 4N + 2, and no period
bounds them all.

Section 1, reversible counter machines (pages 3–6).
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Theorem
3 (page 5): it is undecidable whether a given 2-RCM is periodic]], with
Theorem 1 (page 4): it is undecidable whether a given 2-RCM is immortal,
proved by Hooper's undecidability of 2-CM immortality and a conversion of a
k-CM into a 2-RCM that the sketch attributes to Morita as
immortality-preserving, a property
[[morita_1996_reversible_two_counter_machine/_index|Morita's paper]] does not
state, or directly (Appendix A, page 14) by a four-counter machine that is
mortal iff a given 2-CM halts from its initial configuration (s_0, 0, 0); the
remark after Theorem 1 forces the constructed 2-RCM to have a mortal reverse.
Theorem 2 (page 4) and Theorem 4 (page 5, full proof page 15): uniform
mortality and uniform periodicity are decidable for k-CM, by induction on k.
Theorem 5 (page 5, cited to Blondel–Cassaigne–Nichitiu): it is undecidable
whether a given complete 2-DCM admits a periodic configuration.
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6|Theorem
6 (pages 5–6): it is undecidable whether a given complete 3-RCM admits a
periodic configuration, and whether a given, not necessarily complete, 2-RCM
does]]. Conjecture 1 (page 6): the same for complete 2-RCM.

Section 2, reversible Turing machines (pages 6–10), moving-tape model after
Kůrka: Lemma 1 (page 7), a DTM all of whose configurations are periodic or
mortal has a uniform bound, so periodic means uniformly periodic and mortal
means uniformly mortal; Lemma 2, periodicity is the same under the
moving-head mode; Lemma 3, reversibility is a syntactic check; Lemmas 4–5,
the reverse of a mortal RTM is mortal and the reverse of a complete RTM is
complete, so a complete RTM is surjective (pages 7–8). Theorem 7 (page 8;
full proof pages 16–18), the paper's main result: it is undecidable whether
a given RTM is immortal, a reversible form of Hooper's construction in which
the unbounded searches become recursive calls of the simulated counter
machine from empty counters.
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|Theorem
8 (page 9; full proof page 19): it is undecidable whether a given complete
RTM is periodic]]. Theorem 9 (page 10): a periodic configuration is
undecidable for a given, not necessarily complete, RTM; Theorem 10 (page
10): and for a given complete DTM; Conjecture 2 (page 10): a complete RTM
without periodic points exists, and the question is undecidable for complete
RTM.

Section 3, reversible cellular automata (pages 10–12). Theorem 11 (page 11,
cited to Kari–Lukkarila): immortality (and local immortality) of a given
reversible one-dimensional CA is undecidable. Theorem 12 (page 11; full proof
pages 20–21): it is undecidable whether a given one-dimensional CA is periodic,
by a reversible CA that simulates a complete RTM and is periodic iff the machine
is; Corollary 1 (page 12): equicontinuity of a reversible one-dimensional CA is
undecidable.

**Read status: claims checked; proofs not verified.** The statements of Theorems
1–12, Lemmas 1–5, Corollary 1, Conjectures 1–2 and Example 1 were read clause by
clause on the page images; the proof sketches of Theorems 1, 3, 6, 7, 8 and 12
and the appendix proofs of Theorems 1, 4 and 8 were read as exposition and are
not verified; Morita's conversion of counter machines and
Hooper's theorem are cited by the main-text sketches of Theorems 1, 3 and 6, and
Morita's paper also by that of Theorem 7 (the appendix proof of Theorem 1 rests
on Minsky's halting result and Morita's conversion instead). Hooper's theorem is
not held. Morita's paper is carded, but
[[morita_1996_reversible_two_counter_machine/_index|its card]] finds that its
theorems relate only halting runs from designated start configurations. They
preserve reachability between those configurations, but state no preservation
of mortality or of periodic orbits, which the sketches of Theorems 1, 3 and 6
take from them, and not the undecidability of reachability or of halting, which
the sketches of Theorems 6 and 7 take from them. Appendix B was not read beyond
its purpose.
The converter's reading copy misread several glyphs: a calligraphic T for the
test-value set Υ of page 3, a fraktur Q for the delimiter @ of page 9, ← for ⊢
in the instruction listings of page 18, where it also ran the endtest2 and
test2 blocks together, silently corrected page 15's "if finite" and "unform",
and spelled Kůrka as Kürka (pages 6 and 12); the PDF governed the symbols.

Answers to four questions on the body, read from the definitions and the
proof sketches (the paper states only undecidability; the hardness reading is
the corpus's own, author-recorded): (i)–(iii) are the ct_cycle_finiteness_fence
lead's gap G1, and (iv) is the immortality census question of the
immortality_tradition_citations lead. (i) Periodicity is the pointwise
property over the whole configuration space S × N^k, with N including 0:
every configuration returns to itself. It is defined for complete
machines, and uniform periodicity is a separate notion, decidable by
Theorem 4 and separated from periodicity by Example 1. Nothing restricts
it to reachable or well-formed configurations. (ii) Two counters;
an instruction reads the zero pattern of all counters and changes one
counter by at most one; the machines of Theorem 3 are deterministic with
deterministic reverse, and the instances its proof constructs are complete.
Completeness and determinism of a table and of its reverse are finite checks
over S × {0, +}^k, since an instruction's applicability depends only on the
state and the zero pattern (the paper states the Turing-machine form as
Lemma 3). A 2-RCM is injective, its reverse being deterministic; a complete
reverse does not make it surjective, since the reverse of an increment
(s, u, i, +, t) is the decrement (t, u′, i, −, s) with u′(i) = + (page 4),
which applies at every positive value of counter i, while the increment from
pattern 0 lands only on the value 1. Surjectivity is a finite check over
S × {0, 1, ≥2}^k: whether a configuration has a predecessor depends only on
its state and on whether each counter is 0, 1 or at least 2, since an
increment from pattern 0 lands on 1, an increment from + lands on at least 2,
a decrement from + lands on every value and a zero change keeps the pattern;
equivalently, a complete 2-RCM is a bijection of S × N^2 iff its reverse is
complete and every increment (s, u, i, +, t) has its partner (s, u′, i, +, t),
u′ differing from u only at i (the corpus's own check, author-recorded).
(iii) The proof gives no Π^0_2-hardness. As the sketches and Appendix A read,
the chain is: a 2-CM halts from (s_0, 0, 0) iff the four-counter machine of page
14 is mortal; Morita's conversion preserves mortality (as the appendix says;
Morita's print does not state it), two counters suffice, and the reverse can
be made mortal; the complete 2-RCM of Theorem 3's proof is
periodic iff that machine is mortal. So the periodic instances are exactly the
halting ones, and periodicity of complete 2-RCM is Σ^0_1-hard by this proof,
while the property itself is Π^0_2. (iv) The immortality theorems are Theorem 1
(2-RCM), Theorem 7 (RTM) and Theorem 11 (reversible one-dimensional CA, cited),
with uniform mortality decidable for counter machines (Theorem 2). Theorem 6
also bears on the lead's second gap: the complete 3-RCM of its proof simulates a
2-RCM without periodic configurations forwards and backwards, switching
direction at halting configurations and counting the switches on the third
counter except at two marked states, so that a periodic configuration exists iff
the second marked state is reachable from the first, a reachability condition;
as the sketch reads, the constructed machine is complete and reversible but not
surjective (a configuration entered only by a direction switch that incremented
the third counter has no predecessor when that counter is zero), so it is not a
bijection of its configuration space.

**Bears on.**
[[../wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977
consumes Theorem 3 for Kourovka 21.74 (b), whether an element of Kohl's
class-transposition group has only finite cycles, and Theorem 6 for 21.74
(c), whether it has none, both answered no by compiling the machines into
class transpositions]].
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
closed ct_cycle_finiteness_fence lead pinned Theorem 3 here against its gap
G1, and Theorem 6 was the source its gap G2 lacked, up to the bijectivity
its encoding needed]].
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/immortality_tradition_citations/_index|The
immortality_tradition_citations lead cites this paper as the modern edge of
the mortality tradition, undecidability of immortality pushed into
reversible machines and one-dimensional cellular automata, and names it as
the technique inventory a census extension would consult first]]; its
acquisition row for this paper is discharged by this card.
