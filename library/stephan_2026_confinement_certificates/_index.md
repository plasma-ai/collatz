---
name: stephan_2026_confinement_certificates
title: "Stephan (2026): confinement certificates for powers of rational numbers modulo one"
desc: |
  Stephan (2026, unrefereed repository preprint, Palomar-registered Lean
  development): block certificates rechecked by the Lean kernel give
  Z_{3/2}(1/6, 13/24) = ∅, other windows and unions at base 3/2 beyond the
  length-1/p line, and ||ξ(3/2)^n|| ≥ 1/5 infinitely often for ξ ≠ 0
  (Theorems 7.8, 7.14); generalized Z-number windows, not Mahler's [0, 1/2).
tags: []
sources: []
license: CC0-1.0
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T08:37:39Z
---

# Stephan (2026): confinement certificates for powers of rational numbers modulo one

[[_index|..]]

[[stephan_2026_confinement_certificates/theorem_7_14|theorem_7_14]]: No ξ ≠ 0 has {ξ(3/2)^n} ∈ [0, 1/5) ∪ [4/5, 1) for every n ≥ 0, so every
ξ ≠ 0 has ||ξ(3/2)^n|| ≥ 1/5 for infinitely many n; page 16, by a
kernel-checked block certificate. Both clauses follow from the larger
limit-point constant 0.238117... of Dubickas (2006), Corollary 1.

[[stephan_2026_confinement_certificates/theorem_7_8|theorem_7_8]]: Z_{3/2}(1/6, 13/24) = ∅ (window length 3/8) and
Z_{3/2}(961/3600, 2427/3600) = ∅ (length 733/1800), and no ξ ≠ 0 keeps
{ξ(3/2)^n} in [1/6, 13/24) for all large n; page 14, by kernel-checked
block certificates. Generalized Z-number windows, not Mahler's [0, 1/2).

***

## Source and access

Ralf Stephan, *Confinement certificates for powers of rational numbers modulo
one*, a preprint whose date line reads August 24, 2026, 20 pages, unrefereed;
the author's affiliation is the Institute for Globally Distributed Open
Research and Education (IGDORE). The copy read is the file `paper.pdf` of the
GitHub repository
[rwst/Confinement-Certificates](https://github.com/rwst/Confinement-Certificates/tree/eb810d8f86e49b2b8e058d02a9edac9e5fedafc8),
cited at its commit `eb810d8f86e49b2b8e058d02a9edac9e5fedafc8` of 2026-08-24,
the commit the paper's Palomar record names. The repository's history, read
through the GitHub API on 2026-11-25, shows one commit of that file, of the
same day, and the file is byte-identical at the repository's head of
2026-09-12. The repository's README cites the paper by its ResearchGate page
(publication 411967777); the Palomar record identifies it by the ResearchGate
DOI [10.13140/RG.2.2.36190.19520](https://doi.org/10.13140/RG.2.2.36190.19520),
which DataCite records as a preprint registered 2026-08-09, with publisher
"Unpublished".
ResearchGate refused the page (HTTP 403 on 2026-11-25), so that copy was not
read, and whether it differs from the repository file is not known. The
companion paper
[[stephan_2026_confinement_schemas/_index|Stephan (2026), confinement
schemas]] cites this paper's Theorem 7.14 for the constant 0.238 (its §7.1
and Remark 5.12), which the repository copy does not print: there Theorem 7.14
has the constant 1/5.

The repository's `LICENSE` file is the CC0 1.0 Universal public domain
dedication, the term the GitHub API and the Palomar record both report for it,
read on 2026-11-25; the PDF prints no notice. No file of this source is held.

## Digest and reading status

For coprime integers p > q > 1 and an interval [s, s + t), the paper writes
Z_{p/q}(s, s + t) for the set of ξ > 0 whose fractional parts {ξ(p/q)^n} lie in
[s, s + t) for every n ≥ 0, the generalized Z-numbers of Flatto, Lagarias and
Pollington; Mahler's question is whether Z_{3/2}(0, 1/2) is empty (p. 1). The
engine is the aperiodicity lemma of Dubickas and Novikas (Lemma 2.4, p. 5): for
every ξ ≠ 0 and every shift, the carry word s_n = q x_{n+1} − p x_n of the
integer parts is not eventually periodic. Section 4 regenerates Corollary 1.4a
of Flatto–Lagarias–Pollington, Z_{3/2}(s, s + 1/3) = ∅ for s = 0, 1/6, 1/3,
1/2 and 2/3 (Theorem 4.2, p. 6). Section 5 derives that for every ξ > 0 and
every m ≥ 3 the residues ⌊ξ(3/2)^n⌋ mod m are not eventually constant (Theorem
5.3, p. 7); Remark 5.5 (p. 8) excludes m = 2 because its two cells are
Mahler's problem and its parity twin, both open. Section 6 formalizes
Dubickas's theorem that for coprime 1 < q < p < q² no orbit {ξ(p/q)^n}, ξ ≠ 0,
stays in a closed interval of length 1/p modulo one (Theorems 6.8 and 6.9,
pp. 9–10).

Section 7 introduces block certificates (Definition 7.1, pp. 10–11): a common
denominator, a funnel of interval lists ending in a list of blocks, and a
partition of the blocks into ranks, valid when three integer conditions hold
that the Lean kernel evaluates. The soundness theorem (Theorem 7.2, p. 11): a
valid certificate for a finite union U of intervals forbids every ξ ≠ 0 from
keeping {ξ(p/q)^n} in U for all n, and for all large n. The certified entries
are
[[stephan_2026_confinement_certificates/theorem_7_8|Z_{3/2}(1/6, 13/24) = ∅ and
Z_{3/2}(961/3600, 2427/3600) = ∅ (Theorem 7.8)]]; Dubickas's closed union
[8/39, 18/39] ∪ [21/39, 31/39] as printed (Theorem 7.9); explicit unions of
total lengths 7/12, 2/3 and 25/36 (Theorem 7.11) and an eleven-interval union
of total length 17/24 (Theorem 7.12); the two-cell union
[[stephan_2026_confinement_certificates/theorem_7_14|[0, 1/5) ∪ [4/5, 1)
(Theorem 7.14)]]; Z_{4/3}(1/3, 5/8) = ∅ (Theorem 7.15); Z_{5/2}(1/5, 2/5) = ∅
(Theorem 7.16); and thirty windows of length 1/p at the six positions s = 0,
1/6, 1/3, 1/2, 2/3, 5/6 for each of the bases 5/2, 7/2, 9/2, 10/3 and 11/3
(Theorem 7.17). Remark 7.18
(pp. 17–18) says that a table of rational windows is not an approach to the
open all-positions question for p > q².

Every set certified is a window or a union other than [0, 1/2) at the base
3/2, so the paper answers questions on generalized Z-numbers and settles no
instance of Mahler's question, as its Remark 5.5 says. At the base 5/2 the
position s = 5/6 of Theorem 7.17 gives the window [5/6, 31/30), which the
definition cuts to [5/6, 1), of length 1/6 < 1/5, since fractional parts lie
in [0, 1); the first review of the Palomar record raised this point against
the count of thirty full windows.

**Formal record.** Appendix A (pp. 18–19) names a Lean 4 declaration for every
statement and reports no `sorry`, no axiom beyond `propext`, `Classical.choice`
and `Quot.sound`, and no natively compiled arithmetic, each certificate being
checked by kernel reduction (`decide`). The Palomar entry
[PALOMAR-2026-08-24-000002](https://palomar-registry.org/entry?id=PALOMAR-2026-08-24-000002&version=2),
read on 2026-11-25, records the repository at the commit above, a comparator
run over the 24 statements of the repository's `Challenge.lean`, trust "high"
and review outcome "neutral"; its version 2, registered 2026-09-06, corrects
only the author list of version 1 (2026-08-24). At that commit the repository
pins the Lean toolchain `leanprover/lean4:v4.33.0-rc2` (its `lean-toolchain`
file); its head pins `v4.34.0-rc2`. The Lean kernel soundness defect disclosed
on 2026-08-02 in an
[oss-security advisory](https://openwall.com/lists/oss-security/2026/08/02/1)
affects, as the advisory states the range, all Lean 4 versions up to and
including v4.31.0 and the nightlies through 2026-07-27, fixed in
nightly-2026-07-29; both pinned versions lie outside that range, and
v4.33.0-rc2 predates v4.33.1, which fixes further kernel soundness issues
(lean4 pull requests 14806 and 14807). v4.33.0-rc2 was released on
2026-08-03, after the advisory's fix was merged into Lean on 2026-07-28
(lean4 pull request 14577), and its changes since v4.33.0-rc1 include that
fix. The check is the registry's, reported and not counted: nothing was built
or replayed here.

**Read status: claims checked.** Theorems 7.8 and 7.14 were read clause by
clause on the page images of pp. 14 and 16. The definition of Z_{p/q} (p. 1),
Lemma 2.4, Theorems 4.2, 5.3, 6.8, 6.9, 7.2, 7.9, 7.11, 7.12, 7.15, 7.16 and
7.17, Definition 7.1, Remarks 5.5, 7.10 and 7.18 and Appendix A were read in
the text layer of the PDF. No proof is verified here and no Lean was run.

## Extracted results

- [[stephan_2026_confinement_certificates/theorem_7_8|Theorem 7.8: two windows at base 3/2 longer than 1/3 are empty]].
- [[stephan_2026_confinement_certificates/theorem_7_14|Theorem 7.14: no orbit stays within 1/5 of the integers]].

## Corpus hook

[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem records the paper among its known results without a claim page]], as
answering the generalized-window variant and settling no instance of the
question. Theorem 4.2 regenerates the corollary that the
[[flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington
card]] records, and Theorems 6.8 and 6.9 formalize the theorem the
[[dubickas_2009_powers_small_interval/_index|Dubickas (2009) card]] reads; the
union records are measured against Problem 6.1 of
[[kari_kopra_2017_cellular_automata_powers_pq/_index|Kari and Kopra (2017)]].
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|L527's
mahler_sparse_decoupling lead]] quarries the generalized Z-number counting of
Flatto, Lagarias and Pollington; the certificates here prove emptiness and
count nothing, and no corpus page consumes them.
