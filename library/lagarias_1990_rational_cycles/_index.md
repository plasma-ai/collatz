---
name: lagarias_1990_rational_cycles
title: "Lagarias (1990): rational cycles"
desc: |
  Periodic parity words determine rational cycles; integrality remains a separate divisibility constraint.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-05T00:00:00Z
updated: 2026-12-22T22:40:38Z
---

# Lagarias (1990): rational cycles

[[_index|..]]

[[lagarias_1990_rational_cycles/lagarias_1990_rational_cycles.pdf|lagarias_1990_rational_cycles.pdf]]: ...

[[lagarias_1990_rational_cycles/theorem_2_1|theorem_2_1]]: Every binary word gives a unique odd-denominator rational point fixed by the corresponding iterate.

***

Jeffrey C. Lagarias, *The set of rational cycles for the 3x+1 problem*, Acta Arithmetica **56**(1) (1990), 33–53. DOI: [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53). The edition is the original journal digitization; no separate deposit date or later revision is established here.

**Read status: claims checked** for the odd-denominator rational domain and Theorem 2.1, with introductory context on pages 34–35, for the page-37 dichotomy and Corollary 2.1b (page 38), and for the definition of $F(n,M)$ and the Equidistribution Conjecture (4.2a–b) on page 47. Journal pages 34–38 and 47 were inspected visually; the proof of Corollary 2.1b was read but not verified. The scan places two journal pages on each PDF page and has no useful text layer. The full paper and its proofs are not independently verified.

The paper extends the shortcut map to rationals with odd denominator and identifies the periodic point attached to every finite parity word. [[lagarias_1990_rational_cycles/theorem_2_1|Theorem 2.1]] gives an explicit numerator divided by a difference of powers of two and three. The period named in that theorem permits a smaller least period when the parity word repeats. This convention matters when counting primitive cycles.

The introduction explains how clearing a cycle's common denominator connects rational cycles to primitive cycles of generalized 3x+k maps. The associated counting questions provide context for divisibility and cancellation in cycle equations. The later quantitative counting results are not imported here.

For integer-cycle research, the useful boundary is between constructing a rational periodic point and proving it integral and positive. The first is guaranteed by the parity-word theorem; the latter conditions still require arithmetic restrictions. Rational cycles alone do not refute or settle the positive-integer conjecture.

Page 37 calls a trajectory of T on the odd-denominator rationals divergent if lim_{k→∞} |T^(k)(x)| = ∞ and states that "any trajectory is either eventually periodic or divergent", described as easily checked. Corollary 2.1b (page 38): "Any divergent trajectory must have an aperiodic parity sequence." Its proof uses the injectivity of the parity-sequence map on the odd-denominator rationals, proved in the paper's reference [10], with Theorem 2.1: a divergent trajectory with an eventually periodic parity sequence would share it with a periodic point x(v), contradicting injectivity. [[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|L172's prior_art_positioning door]] cites the two statements together as a citable prior statement of the Steps-4-6 half of L172, on the odd-denominator rationals and so on the integers; that reading matches the print.

**Erratum.** [[merle_2026_errata_halbeisen_hungerbuhler_lagarias/_index|Merle's unrefereed erratum note]] (version 2, November 7, 2026) lists twenty-one slips in this paper, fifteen backed by a Lean theorem and six by a script, and states that none invalidates a theorem it formalized. None concerns Theorem 2.1, the page-37 dichotomy or Corollary 2.1b. Two fall on the pages this card reads: in the proof of Corollary 2.1a (page 37) the denominator printed as 2^n − 3^k should be 2^n − 3^(k+1), since the vector has k + 1 ones, which the page image confirms as printed; and on page 34 the residues k ≡ 1 (mod 6) should read k ≡ ±1 (mod 6). The rest concern Sections 3 and 4: signs and edge cases on pages 39–44, two rows of Table 3.1 (k = 35 and k = 73, already corrected in the OEIS), a count in the proof of Theorem 3.3 that is about twice too large, steps in the proofs of Theorems 3.4, 4.1 and 4.2, the identity (4.4), the constants H(φ), α_c and β_c, and the second inequality of (4.13) for β ≤ 1. The corrections were read, not checked.

**Outside formalization.** Eric Merle's Lean development of this paper, the `lagarias1990/` folder of the repository [one-obstruction-three-faces-lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean), is archived with the rest of his Lean stack as release v1.9 on Zenodo ([10.5281/zenodo.24052983](https://doi.org/10.5281/zenodo.24052983), November 8, 2026, CC BY 4.0). Its README and the Zenodo record, read 2026-11-25, state 60 frozen statements, all proved with no `sorry` in the proofs, no `native_decide` and only the axioms `propext`, `Classical.choice` and `Quot.sound`; among them are Theorem 2.1 (`thm2_1`), the page-37 dichotomy (`dichotomy`), the injectivity of the parity map that the paper cites from its reference [10] (`bseq_inj`) and Corollary 2.1b (`cor2_1b`); one unused `sorry` marker sits in a copied dependency, on which, by the recorded axiom logs, no theorem of the folder depends. Theorem 3.1 with its printed constant and Theorem 3.2 are proved under the prime number theorem and the Baker–Fel'dman bound as named hypotheses, and Theorems 3.3 and 4.3 are not formalized. The record states that the Lean text was written by an AI system under the author's direction. The folder's `lean-toolchain` pins `leanprover/lean4:v4.34.0` (read at tag v1.9). The advisory of 2026-08-02 on a Lean 4 kernel soundness defect (https://openwall.com/lists/oss-security/2026/08/02/1) states the affected range as all Lean 4 versions up to and including v4.31.0, with nightlies through 2026-07-27, and the fix as nightly-2026-07-29; v4.34.0 lies outside that range. The development has not been built, replayed or audited here: these are the author's checks, reported and not counted, and the read status above is unchanged.

The exact [primary PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf) is
the journal scan, 11 PDF pages. Held as
[lagarias_1990_rational_cycles.pdf](lagarias_1990_rational_cycles.pdf).
IMPAN's article page, read on 2026-10-02, offers the PDF "Free
download under CC-BY license", no version named
(https://doi.org/10.4064/aa-56-1-33-53), and that page grant decides the term.
