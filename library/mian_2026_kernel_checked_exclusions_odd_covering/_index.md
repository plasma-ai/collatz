---
name: mian_2026_kernel_checked_exclusions_odd_covering
title: "Mian–Siddique (2026): Kernel-Checked Exclusions for the Erdős–Selfridge Odd Covering Problem"
desc: |
  A covering of the integers by classes with distinct odd moduli greater than
  one has least common multiple above 10000, by a density bound, an exhaustive
  enumeration and 23 capacity certificates, with qualified public Lean
  evidence. Context for L568's congruence-cover route and a pattern for the
  corpus's Lean work.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-05T07:31:18Z
updated: 2026-10-15T23:40:39Z
---

# Mian–Siddique (2026): Kernel-Checked Exclusions for the Erdős–Selfridge Odd Covering Problem

[[_index|..]]

[[mian_2026_kernel_checked_exclusions_odd_covering/capacity_prod_relax|capacity_prod_relax]]: Shows that removing coprime covering classes can only increase the uncovered-count bound.

[[mian_2026_kernel_checked_exclusions_odd_covering/enumeration|enumeration]]: Checks every odd period up to ten thousand and excludes all non-deficient candidates.

[[mian_2026_kernel_checked_exclusions_odd_covering/evidence/_index|evidence/]]: Exact integer replay of the odd-covering exclusion: the finite enumeration
below 10000 and its 23 strict capacity inequalities.

[[mian_2026_kernel_checked_exclusions_odd_covering/formal_bridge|formal_bridge]]: Identifies the integer objects behind the source's transport to the formal-conjectures vocabulary.

[[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_1|lemma_4_1]]: Counts residue classes in one period to bound their total reciprocal density.

[[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_2|lemma_4_2]]: Shows that a common multiple supporting distinct nontrivial covering moduli is non-deficient.

[[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_3|lemma_4_3]]: Uses the Chinese remainder theorem to count points avoiding pairwise coprime classes.

[[mian_2026_kernel_checked_exclusions_odd_covering/mian_2026_kernel_checked_exclusions_odd_covering.pdf|mian_2026_kernel_checked_exclusions_odd_covering.pdf]]: ...

[[mian_2026_kernel_checked_exclusions_odd_covering/odd_covering_lcm_gt_10000|odd_covering_lcm_gt_10000]]: Combines density, exhaustive enumeration and capacity certificates to exclude all smaller odd periods.

[[mian_2026_kernel_checked_exclusions_odd_covering/periodicity|periodicity]]: Relates integer coverings and exclusions to their exact finite residue checks.

[[mian_2026_kernel_checked_exclusions_odd_covering/theorem_4_4|theorem_4_4]]: Refutes every distinct covering supported on a period when the remaining divisor budget is too small.

***

Ibrahim Mian and Shayaan Siddique, *Kernel-Checked Exclusions for the
Erdős–Selfridge Odd Covering Problem: Any Odd Covering of Z Has lcm Exceeding
10000*, [arXiv:2607.25628v1](https://arxiv.org/abs/2607.25628v1), 28 July 2026,
11 pages. The
[canonical PDF](mian_2026_kernel_checked_exclusions_odd_covering.pdf) is this
version. The arXiv record, consulted on 2026-09-05, listed only v1. No journal
publication or later-paper equivalence is asserted here. The arXiv record
(https://arxiv.org/abs/2607.25628, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

## Mathematical contribution and complete proof chain

Every finite covering of the integers by distinct odd moduli greater than one
must have least common multiple above 10000. The authors describe this
mathematical bound as known; their contribution is its Lean formalization.
This necessary condition leaves
the unrestricted odd-covering question open.

The following pages supply the full elementary argument, with the finite
Chinese remainder theorem stated as an external input:

- [[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_1|Lemma 4.1]]
  counts one residue class in a period and derives the density obstruction.
- [[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_2|Lemma 4.2]]
  reduces possible periods to non-deficient integers. Its non-strict inequality
  includes perfect numbers; it does not assume that odd perfect numbers do not
  exist.
- [[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_3|Lemma 4.3]]
  counts the residues left uncovered by pairwise coprime moduli.
- [[mian_2026_kernel_checked_exclusions_odd_covering/capacity_prod_relax|Product relaxation]]
  handles certificate moduli absent from a proposed covering.
- [[mian_2026_kernel_checked_exclusions_odd_covering/theorem_4_4|Theorem 4.4]]
  bounds the remaining classes' total capacity and yields a contradiction.
- [[mian_2026_kernel_checked_exclusions_odd_covering/enumeration|The complete enumeration]]
  checks all 5000 odd positive integers at most 10000 and gives the 23 positive
  capacity margins. A linked standard-library Python checker makes these
  arithmetic statements reproducible.
- [[mian_2026_kernel_checked_exclusions_odd_covering/periodicity|Periodicity]]
  justifies passing between every integer, one finite period and its quotient.
- [[mian_2026_kernel_checked_exclusions_odd_covering/odd_covering_lcm_gt_10000|The main theorem]]
  composes these deductions.
- [[mian_2026_kernel_checked_exclusions_odd_covering/formal_bridge|The ideal-language bridge]]
  proves the mathematical equivalence with strict ideal covering systems over
  the integers and identifies the scope of the source's formal translation.

These proofs also explain why finite searches must quantify over all residue
assignments and why a failed capacity certificate is not a covering. The
prime-factor certificates displayed for 10395, 12285 and 17325 fail; this record
does not claim to have ruled out every alternative certificate for them.

## Formalization and verification evidence

The public development is
[centurion at commit b513de2f7b9526e85ea6d760d4415a977f9a2c6b](https://github.com/ibrahimmian36/centurion/tree/b513de2f7b9526e85ea6d760d4415a977f9a2c6b).
The recorded toolchain is Lean 4.30.0, with mathlib commit
`c5ea00351c28e24afc9f0f84379aa41082b1188f`.
[Lean Action CI run 33831024928](https://github.com/ibrahimmian36/centurion/actions/runs/33831024928)
reports success at that source commit. The public job metadata records success
for the Lean action and the axiom gate. The workflow, gate, audit code and
relevant statements were inspected on 2026-09-05; authenticated job logs were
unavailable. This is reported public CI evidence, not a locally reproduced Lean
build or a line-by-line review of the entire formal development.

The axiom gate restricts reported dependencies to a **subset** of
`propext`, `Classical.choice` and `Quot.sound`. The abstract's wording that all
63 published theorems use *exactly* those three axioms is stronger than this
guarantee: individual theorems may require fewer. The namespace mirror of the
upstream covering-system structures is separately qualified on the bridge page;
no checked upstream port is claimed.

The local finite arithmetic replay passes. Its mathematical reduction to an
assertion about all integer coverings is given on the linked result pages. A
successful finite replay and a public Lean build establish different kinds of
evidence; neither resolves the unrestricted problem or establishes a new
mathematical record.

## Bibliographic and background corrections

The canonical preprint has several errors in its background references. These
do not enter the elementary finite exclusion proof.

- Reference [7] misattributes *Covering systems with restricted divisibility*.
  It is by Robert D. Hough and Pace P. Nielsen, *Duke Mathematical Journal*
  **168** (2019), 3261–3295,
  [DOI 10.1215/00127094-2019-0058](https://doi.org/10.1215/00127094-2019-0058).
  See the [[hough_2019_covering_systems_restricted_divisibility/_index|canonical source entry]].
  The squarefree-modulus obstruction is proved by Balister, Bollobás, Morris,
  Sahasrabudhe and Tiba in *The Erdős–Selfridge problem with square-free moduli*,
  *Algebra & Number Theory* **15** (2021), 609–626,
  [DOI 10.2140/ant.2021.15.609](https://doi.org/10.2140/ant.2021.15.609).
  That is a separate source from [6], their paper on the density of the
  uncovered set; the latter's 2018 preprint announces the squarefree result
  and defers its proof to the separate paper.
- Reference [8]'s Setty is **Jai Setty**, coauthor with Nathan McNew of
  [*On the densities of covering numbers and abundant numbers*, v2](https://arxiv.org/abs/2507.23041v2),
  10 February 2026. The Mian–Siddique preprint's claim of a complete
  classification through one million overstates that source. Its Table 1
  (p. 22) gives 94 or 95 primitive covering numbers below that endpoint, and
  Table 2 (p. 23) explicitly leaves 773500 with unknown status. Those pages were
  checked; the entire McNew–Setty proof and computation have not been replayed
  here. The pinned centurion README uses a more restrained description.
- A comment beside `capacity_prod_relax` reverses the product's direction of
  change when factors are dropped. The formal inequality has the correct
  direction; the result page proves and explains it.

## Bears on

**Bears on.** Context and a formalization pattern, not a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|L568's non-lift congruence-cover route]],
on the selection layer of
[[../wiki/theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
conditional-inventory clause, licenses anchors by residue classes modulo a
certified divisor $m$ of the period, chosen to cover $\mathbb Z/m$, records
partitions of the full period at multiplicity one, and poses a rung-uniform
cover theorem. The
[[mian_2026_kernel_checked_exclusions_odd_covering/periodicity|periodicity bridge]]
(classes whose moduli divide $N$ cover $\mathbb Z$ exactly when they cover
$\mathbb Z/N$, and an exclusion must range over every normalized residue
assignment) and the exact count of
[[mian_2026_kernel_checked_exclusions_odd_covering/lemma_4_3|Lemma 4.3]]
(the points of a period that avoid one class for each of several pairwise
coprime moduli, by the Chinese remainder theorem) are the kind of finite
reduction and exact count such a theorem could use. For the corpus's Lean
work the development is a pattern for kernel-checked finite exclusions: an
elementary bridge from $\mathbb Z$ to one period, a closed computation
preceded by a proof that its scanner is sound, and an axiom gate restricting
dependencies to a subset of `propext`, `Classical.choice` and `Quot.sound`,
the three axioms the corpus's own Lean audit admits besides the compiler
axioms it admits under its own rule (`lean/README.md`). The source proves
exclusions, not covers: its moduli are distinct and odd, while the route's
recorded designs use the classes of one small modulus, where covering is a
check of $m$ classes; it says nothing about the route's demand layer, and its
Lean evidence is reported public CI, not a build run here. No claim or lead
cites the source.
