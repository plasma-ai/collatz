---
name: yolcu_aaronson_heule_2021_automated_collatz
title: "Yolcu–Aaronson–Heule (2021): an automated approach to Collatz"
desc: |
  Yolcu–Aaronson–Heule (CADE-28 2021; JAR 2023): the Collatz conjecture as
  termination of an 11-rule mixed binary–ternary string rewriting system
  (arXiv v3 Theorem 3.17 = CADE Theorem 3), no natural matrix
  interpretations for Zantema's unary system even with dependency pairs
  (Theorem 3.10, long version only), and SAT-found proofs that a
  nonconvergent Collatz trajectory cannot avoid 2, 3, 4, 6 mod 8 (Theorem
  4.10 = CADE Theorem 6); the publisher files were not inspected.
tags: []
sources: []
license:
  yolcu_aaronson_heule_2021_automated_collatz_arxiv_v3.pdf: CC-BY-4.0
  yolcu_aaronson_heule_2021_automated_collatz_cade.pdf: CC-BY-4.0
created: 2026-09-09T17:59:59Z
updated: 2026-12-04T02:21:21Z
---

# Yolcu–Aaronson–Heule (2021): an automated approach to Collatz

[[_index|..]]

[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10|theorem_3_10]]: For Zantema's unary system Z with the dependency-pair rules
I = {◇#s → ◇#h, ◇#t → ◇#h}, no collection of natural matrix
interpretations of any dimension, weakly monotone, decreases strictly on
a rule of I and weakly on every rule of Z; arXiv v3 page 16, long
version only, with Theorem 3.8 (page 15) as the direct form.

[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17|theorem_3_17]]: The 11-rule string rewriting system T over f, t, 0, 1, 2 and two end
markers, whose two dynamic rules apply the shortcut Collatz map to a
mixed binary–ternary string, is terminating if and only if the Collatz
conjecture holds; arXiv v3 Theorem 3.17 (page 20), CADE Theorem 3.

[[yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10|theorem_4_10]]: If there exists a nonconvergent Collatz trajectory, it cannot avoid the
residue classes of 2, 3, 4, 6 modulo 8; proved by automated termination
proofs of the restricted rewriting systems, with the classes 0, 1, 5, 7
left open; arXiv v3 Theorem 4.10 (page 34), CADE Theorem 6.

[[yolcu_aaronson_heule_2021_automated_collatz/yolcu_aaronson_heule_2021_automated_collatz_arxiv_v3.pdf|yolcu_aaronson_heule_2021_automated_collatz_arxiv_v3.pdf]]: ...

[[yolcu_aaronson_heule_2021_automated_collatz/yolcu_aaronson_heule_2021_automated_collatz_cade.pdf|yolcu_aaronson_heule_2021_automated_collatz_cade.pdf]]: ...

***

## Source and access

Emre Yolcu, Scott Aaronson, and Marijn J. H. Heule, *An Automated Approach
to the Collatz Conjecture*. Two published versions:

- Conference version: *Automated Deduction – CADE 28*, Lecture Notes in
  Computer Science **12699**, Springer (2021), 468–484, DOI
  [10.1007/978-3-030-79876-5_27](https://doi.org/10.1007/978-3-030-79876-5_27)
  (Crossref: published online 5 July 2021; a CC BY 4.0 license is recorded
  there, and the publisher's chapter page states "Open Access This chapter is
  licensed under the terms of the Creative Commons Attribution 4.0 International
  License", https://link.springer.com/chapter/10.1007/978-3-030-79876-5_27, read
  2026-10-02).
- Journal version: *Journal of Automated Reasoning* **67** (2023), no. 2,
  article 15, DOI
  [10.1007/s10817-022-09658-8](https://doi.org/10.1007/s10817-022-09658-8)
  (Crossref: published online 25 April 2023; a CC BY 4.0 license is
  recorded there).
- Preprint: [arXiv:2105.14697](https://arxiv.org/abs/2105.14697) [cs.LO];
  v1 31 May 2021, v2 20 August 2022, v3 31 December 2022.

Two copies were inspected and both are held here; neither prints a usage
notice.

- The CADE author copy on Marijn Heule's publication page
  (`https://www.cs.cmu.edu/~mheule/publications/collatz.pdf`): 17 pages in
  LNCS layout with running heads, pdfTeX dated 4 May 2021. Held as
  [yolcu_aaronson_heule_2021_automated_collatz_cade.pdf](yolcu_aaronson_heule_2021_automated_collatz_cade.pdf).
  Its title footnote names a full version at
  `cs.cmu.edu/~eyolcu/research/rewriting-collatz.pdf`. The page count
  equals the printed range 468–484; the printed page numbers were not
  verified, so locators read "CADE copy page n".
- The arXiv v3 file (`https://arxiv.org/pdf/2105.14697`, served as v3): 49
  pages, stamp "arXiv:2105.14697v3 [cs.LO] 31 Dec 2022", title page subtitled
  "(Explorations with Rewriting Systems, Matrix Interpretations, and SAT)".
  Held as
  [yolcu_aaronson_heule_2021_automated_collatz_arxiv_v3.pdf](yolcu_aaronson_heule_2021_automated_collatz_arxiv_v3.pdf).
  The arXiv record for v3 states the Creative Commons Attribution
  4.0 license (https://creativecommons.org/licenses/by/4.0/). This is the long
  version of which the JAR article is the journal form; the JAR file was not
  inspected, so its pagination and statement numbering are not verified.
  Locators read "arXiv page n" and use the arXiv v3 numbering.

The versions number their statements differently (CADE Theorems 1–7;
arXiv v3 Theorems 2.6–4.10 and C.2), and the long version contains results the
conference version does not (the nonexistence theorems of its §3.1.1).
Every statement below names the version it was read in.

## Digest and reading status

The paper works with the Collatz function C(n) = n/2 for even n and
3n + 1 for odd n on the positive integers, its shortcut T with odd case
(3n + 1)/2, and generalized Collatz functions (arXiv Definition 2.18,
CADE Definition 7: partial maps affine on residue classes mod d); a
function is convergent when every trajectory contains the designated
element 1 (arXiv Definition 1.2, CADE Definition 1). Termination of a
string rewriting system (SRS), written SN, is attacked by natural and
arctic (max–plus) matrix interpretations searched with a SAT solver
(arXiv §2.3; CADE §2). Section 3.1 recalls Zantema's unary system Z, 7
rules over {1, ◇, h, s, t} (arXiv Example 3.1, page 13), with Theorem
3.2 ([Zan05, Theorem 16]; CADE Theorem 2, CADE copy page 5): Z is
terminating if and only if the Collatz conjecture holds. Section 3.1.1
(long version only) proves that natural matrix interpretations cannot
remove a rule of Z: Definition 3.4 (N-rational sequences), Theorem 3.5
(a consequence of Berstel's theorem), Corollary 3.6 (no N-rational
sequence has x_{8n+1} > x_{9n+2} for all n), Theorem 3.7 ([EWZ08,
Theorem 6], affine to linear), Theorem 3.8 (page 15, extended monotone
algebras, rules of Z), and, after the dependency-pair transformation,
Lemma 3.9 and
[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10|Theorem 3.10]]
(page 16, weakly monotone algebras, the two rules of
I = {◇#s → ◇#h, ◇#t → ◇#h}); page 17 explains why the argument does not
carry to non-unary encodings (no single matrix M with x_n = vᵀMⁿw).
Section 3.2 builds the mixed binary–ternary representation (Definition
3.11, value (6)) and the 11-rule SRS T over {f, t, 0, 1, 2, ◁, ▷} with
dynamic rules D_T = {f▷ → ▷, t▷ → 2▷} and auxiliary rules X = A ∪ B
(arXiv page 19; CADE copy page 7);
[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17|Theorem 3.17]]
(arXiv page 20; CADE Theorem 3, CADE copy page 8): T is terminating if
and only if T is convergent, that is, the Collatz conjecture holds.
Theorem 3.19 does the same for a second system L. Section 4 reports the
automated proofs: Theorem 4.1, SN(W′) (CADE Theorem 4); Theorem 4.2
(arXiv page 26; CADE Theorem 5, CADE copy page 10): every trajectory of
F, the paper's form of Farkas' variant, reaches 1, proved by induction
and again by SAT-found arctic matrix interpretations; subsystems of T
and of the system S simulating the function S on odd integers of §4.4,
an acceleration of the Collatz function that the print distinguishes
from the Syracuse function Syr (two 11-rule subsystems of S unresolved
after thousands of CPU hours, arXiv page 31, CADE copy page 13); and
the residue-class results Theorem 4.9 (every class mod 4) and
[[yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10|Theorem 4.10]]
(arXiv page 34; CADE Theorem 6, CADE copy page 13): a nonconvergent
Collatz trajectory cannot avoid the residue classes 2, 3, 4, 6 modulo 8,
with the classes 0, 1, 5, 7 left open; the arXiv text poses Conjectures
4.11–4.14 (classes 1, 5, 7, and 5 or 7; case 0 is omitted as following
from case 5 by Figure 1, footnote 12) with a reward offered. Appendix C of
the long version (arXiv pages 47–49; CADE §5, CADE copy pages 13–14) lists
further problems (Mahler's 3/2 problem; arXiv Theorem C.2 = CADE Theorem
7 on Z-numbers), the related-work section (arXiv §5; CADE §6) credits
Zantema, Scollo, [[de_mol_2008_tag_systems_collatz/_index|De Mol's 2-tag system]],
Kari and Kauffman, and the future-work section (CADE copy page 15)
records as open whether matrix or arctic interpretations can exist at
all for the Collatz system T.

The paper supplies the encoding conventions and target statements for
[[../wiki/theory/models_computation/guarded_mod8/L1200_guarded_mod8_rewriting_equivalence/_index|L1200's
direct mod-8 equivalence proof]]. The
[[../wiki/research/models_computation/guarded_mod8_termination/_index|guarded
termination sketch]] retains exact interpretation witnesses for the four
mod-4 calibration systems, the class-3 mod-8 system and the natural
{1,5} and {1,7} variants, together with the remaining proof gap. These
replays concern the specified variants; they do not establish Conjecture 4.13.
Conjecture 4.12 (page 34 of the arXiv copy: every nonconvergent C-trajectory
contains some n ≡ 5 modulo 8) would imply two open claims of the corpus,
[[../wiki/theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960, that no positive integer has a parity word in the blocks 110 and 101]],
and
[[../wiki/theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400, the same for the blocks 1101110 and 1110110]]:
an odd n is 5 modulo 8 exactly when its next two steps of T are even, these
words have no two even steps in a row, and such an orbit diverges; Theorem
4.10, on the classes 2, 3, 4 and 6, does not give either claim.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|L568's yah_termination_certificates route]]
docks its windowed-minimum door bar onto SAT-searched exact-string
rewriting termination certificates of this genre; its "Theorem 6" is the
CADE number of the mod-8 statement (arXiv Theorem 4.10), and its
"unary-negative theorem" is the long version's Theorems 3.8 and 3.10.
[[../wiki/research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary/_index|L41's yah_encoding_boundary lead]]
records the program from print: the termination equivalence, the
interpretation classes searched (natural and arctic matrix
interpretations, of which dimension one is the additive-weight case),
success on weakened variants (Theorem 4.2) and failure on the full
conjecture, and the mismatch between the mixed-base encoding and the
tag encoding that
[[../wiki/theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]'s
kills quantify over, and points to this card for the transcribed
statements.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/termination_certificate_reading/_index|L527's termination_certificate_reading lead]]
cites the paper by its printed title, reads the equivalence as stronger
than L527, and reads the exclusion of natural matrix interpretations for
Zantema's unary system Z (Theorems 3.8 and 3.10, for Z and its reversal
only, with nonexistence for the authors' own system T left open) as a
foreign echo of its (ii)-failure ledger.
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/certificate_class_strictness|L566's certificate_class_strictness note]]
places its obstruction record against the program through the L41 lead
and keeps the transport to the mixed-base encoding open.

**Read status: claims checked.** Theorem 3.17 with the rule set of T
(arXiv pages 19–20), Theorem 3.10 with Lemma 3.9 (arXiv page 16),
Corollary 3.6 (arXiv page 14), Zantema's system and Theorem 3.2 (arXiv
page 13) and Theorem 4.10 (arXiv page 34) were read clause by clause on
the page images of the arXiv v3 copy; Theorem 3.8 (arXiv page 15) and
Theorem 4.2 (arXiv page 26) in its text layer; CADE Theorems 3 and 6 on
the page images of CADE copy pages 8 and 13, and CADE Theorems 2 and 5 in
its text layer. No proof, SAT-found interpretation or automated
certificate is verified here, and the JAR file was not opened.

The guarded termination construction also reads Lemmas 3.15 and 3.18,
Proposition 4.8 and Section 4.5, including Theorems 4.9--4.10 and
Conjectures 4.11--4.14, from the arXiv v3 transcription. Its
[[../wiki/research/models_computation/guarded_mod8_termination/evidence/_index|local
evidence]] checks newly retained calibration witnesses directly; this is
separate from verification of an original source-supplied SAT certificate.

## Extracted results

- [[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_17|Theorem 3.17: termination of the mixed-base system T is Collatz]].
- [[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10|Theorem 3.10: no natural matrix interpretations for the unary system]].
- [[yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10|Theorem 4.10: nonconvergent trajectories cannot avoid 2, 3, 4, 6 mod 8]].
