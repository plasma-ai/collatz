---
name: nashida_2026_arctic_interpretation_barriers
title: "Nashida (2026): Natural-number and arctic matrix interpretations alone make no progress on the Collatz rewriting system"
desc: |
  Revision r5 claims: on collatz-T, natural-number matrix interpretations of
  the Endrullis–Waldmann–Zantema form with top-left entries at least 1, and
  arctic interpretations with finite top-left entries, that weakly orient all
  11 rules strictly orient none, in any dimension, so rule removal with them
  alone removes no rule. Unrefereed, AI-assisted preprint; selected source
  statements checked, without a full proof audit. Guarded mechanisms are
  re-derived at author level, including the natural polynomial comparison.
tags: []
sources: []
license:
  collatz_arctic_interpretation_barriers.tar.gz: Apache-2.0
  nashida_2026_arctic_interpretation_barriers.pdf: CC-BY-4.0
created: 2026-10-24T00:01:50Z
updated: 2026-11-25T14:39:13Z
---

# Nashida (2026): Natural-number and arctic matrix interpretations alone make no progress on the Collatz rewriting system

[[_index|..]]

[[nashida_2026_arctic_interpretation_barriers/collatz_arctic_interpretation_barriers.tar.gz|collatz_arctic_interpretation_barriers.tar.gz]]: ...

[[nashida_2026_arctic_interpretation_barriers/guarded_mod8_reading|guarded_mod8_reading]]: Exact source coverage and the independent mathematical scope of the guarded mod-8 reconstructions.

[[nashida_2026_arctic_interpretation_barriers/nashida_2026_arctic_interpretation_barriers.pdf|nashida_2026_arctic_interpretation_barriers.pdf]]: ...

***

## Source and access

Hiroyuki Nashida, *Natural-number and arctic matrix interpretations alone
make no progress, in any dimension, on the Collatz rewriting system*,
preprint, revision r5 dated October 14, 2026, 145 pages. Zenodo record
https://doi.org/10.5281/zenodo.23397105, published 2026-10-15, the newer of
the two versions under concept DOI 10.5281/zenodo.23147025. The earlier
version, revision r3 (https://doi.org/10.5281/zenodo.23147026, published
2026-10-08), is the one the [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|L568 route on Yolcu–Aaronson–Heule termination certificates]] cites by theorem number; this card holds
r5. In r5, Theorem 3.1 is the rule-removal barrier and Theorem 9.2 concerns
natural-number matrix interpretations, while Proposition 4.5(ii) states only
that the two commutation rules f0 → 0f and t2 → 2t of $\mathcal{T}$ are
strictly oriented by no arctic interpretation over the natural numbers with
finite top-left entries; the card has not compared r5 with r3.

The held PDF is the file the record serves,
`collatz-arctic-interpretation-barriers-r5.pdf`, fetched from
https://zenodo.org/api/records/23397105/files/collatz-arctic-interpretation-barriers-r5.pdf/content
and held as `nashida_2026_arctic_interpretation_barriers.pdf`. The Zenodo
record, read 2026-10-23, names the Creative Commons Attribution 4.0 license
(`cc-by-4.0`); the PDF prints no terms.

The Lean 4 development the record points to is held as
[collatz_arctic_interpretation_barriers.tar.gz](collatz_arctic_interpretation_barriers.tar.gz): GitHub's archive of the repository
https://github.com/harappa/collatz-arctic-interpretation-barriers at commit
de961be6671b2084ae0189a3572b674c60788456, fetched from
https://codeload.github.com/harappa/collatz-arctic-interpretation-barriers/tar.gz/de961be6671b2084ae0189a3572b674c60788456.
The repository's LICENSE file at that commit is the Apache License, Version
2.0. Holding the archive is not a build, a kernel replay or a proof check.
The record says the repository also holds the computations and verification
logs.

Standing: an unrefereed preprint. Its first page discloses that generative AI
contributed substantially to the mathematics, the proofs, the Lean code and the
text, and the record says it has not been reviewed by human experts. The corpus
reads it as a lead to audit and re-derive, never as a premise.

## Digest and reading status

[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule]] encoded the Collatz map as an 11-rule rewriting system, collatz-T of
the Termination Problem Database, and suggested proving that no matrix or
arctic interpretation establishes its termination. The paper claims that a
natural-number matrix interpretation of collatz-T in the form of
Endrullis, Waldmann and Zantema with every top-left entry at least 1 that weakly orients all 11 rules
strictly orients none of them, in any dimension, and likewise an arctic
interpretation over the natural numbers with finite top-left entries, for
collatz-T and for the system of the modulo-8 conjecture; so rule removal with
these interpretations alone removes no rule at any stage. The same is claimed
for the reversed systems and, for collatz-T, for the corner-comparing matrix
interpretations of Hofbauer and Waldmann. The paper also claims that, without
the top-left condition, interpretations of that form remove no rule in the
top forms of Yolcu, Aaronson and Heule, and natural-number and arctic
reduction pairs remove no pair of the essential component of the dependency
pair problem. By the
author's account the main theorems are kernel-checked in Lean 4 with only the
three standard axioms, and the results on transformations are
computer-assisted. The paper names what it does not cover: the general core
form of matrix interpretations, lexicographic comparisons, other semirings,
and pipelines in which other techniques act first; none of its results
settles the Collatz conjecture.

Read status: claims checked for the named natural-automaton statements;
proofs not verified. The natural
value-automaton conclusions of Theorems 10.8 and 10.10 were compared with
the printed pages 70--71. In particular Theorem 10.8 includes both the
relevant diagonal bound and the assertion that every component is 0/1.
The statements of Proposition D.5 and Lemma D.6 were compared with page
142. Page 102 identifies the use of monotonicity in Section 12 as Lemma
12.29(iii). Theorem 11.8, Proposition 11.12 and the Section 12.9 assembly
were inspected in the transcription to locate their hypotheses, without
a complete proof check or a replay of the claimed Lean verification.
The other claims in the digest remain unchecked against their proofs.

The natural growth assertions concern the full numerical monotonicity
hypothesis stated in Section 10, not arbitrary residual rewriting systems.
[[../wiki/theory/g2_divergence/L1310_exit_deletion_automaton_mask/_index|L1310 gives an explicit residual-system growth counterexample and a finite-state masking repair]].
That claim is proved directly and does not consume this preprint's
growth or small-value theorems. Applying those arguments to a guarded
map or to further rule removals requires a separate transfer with its
hypotheses stated; the source's own kernel-check reports do not supply
that transfer.
For the separate guarded reconstruction, selected arguments were read. The
[[nashida_2026_arctic_interpretation_barriers/guarded_mod8_reading|guarded
mod-8 reading record]] states the text coverage, selected print checks and
unverified portions. The global claims summarized above remain source claims.
The corpus's
[[../wiki/theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|sparse
arctic obstruction]] and
[[../wiki/theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|guarded
natural-growth theorem]] give their own arguments at author-recorded standing.
Neither consumes the source's reported Lean verification as a premise. The
[[../wiki/theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|natural
polynomial comparison]] also has an author-recorded reconstruction for
the guarded target families. Its nonnegative detour decomposition includes
killed components, and a conditional packet argument supplies the required
tail bound. This does not verify the source's full transformation claims.
