---
name: brox_2000_cycles_few_descents
title: "Brox (2000): cycles with few descents"
desc: |
  Finiteness for odd-map cycles whose descending-element count grows slowly with period.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-05T00:00:00Z
updated: 2026-11-25T05:13:14Z
---

# Brox (2000): cycles with few descents

[[_index|..]]

[[brox_2000_cycles_few_descents/brox_2000_cycles_few_descents.pdf|brox_2000_cycles_few_descents.pdf]]: ...

[[brox_2000_cycles_few_descents/theorem_1_1|theorem_1_1]]: Only finitely many odd-integer cycles satisfy delta(Gamma) < 2 log |Gamma|.

***

T. Brox, *Collatz cycles with few descents*, Acta Arithmetica **92**(2) (2000), 181–188. DOI: [10.4064/aa-92-2-181-188](https://doi.org/10.4064/aa-92-2-181-188). Received February 12, 1999 and in revised form September 15, 1999 (page 188); the source gives publication year 2000 without a day of publication.

**Read status: claims checked** for Section 1's map and cycle conventions, Theorem 1.1, and Corollary 1.2. The proof is not independently verified. The first theorem was checked in the journal page image as well as the extracted text.

Brox compresses the shortcut map to its odd terms and records the power of two removed after each odd step. A descending element means that this exponent is at least two. [[brox_2000_cycles_few_descents/theorem_1_1|Theorem 1.1]] makes the collection of cycles finite when this count is less than twice the logarithm of the number of odd members. The domain includes negative integers, and the counted period is not the number of shortcut steps. Corollary 1.2 also gives finiteness for any fixed upper bound on the number of descending elements.

This is useful for organizing cycle searches by structural complexity instead of solely by length. It leaves cycles outside the stated descent regime untouched, does not enumerate the finite exceptional collection, and does not prove the absence of nontrivial positive cycles. Importing it into a positive-cycle argument therefore requires retaining its precise parameter convention.

**Outside formalization.** Eric Merle's Lean development of this paper, the `brox2000/` folder of the repository [one-obstruction-three-faces-lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean), first appears in release v1.9, archived on Zenodo ([10.5281/zenodo.24052983](https://doi.org/10.5281/zenodo.24052983), November 8, 2026, CC BY 4.0). Its README and the Zenodo record, read 2026-11-25, state ten frozen statements, all proved with no hypothesis, no `sorry`, no `native_decide` and only the axioms `propext`, `Classical.choice` and `Quot.sound`: Lemma 2.2, Theorem 1.1 and Corollary 1.2 for every cycle of T on the integers (with Γ the odd elements of a cycle, δ(Γ) its descending elements and the natural logarithm), the same three for the positive cycles, and an explicit form of Theorem 1.1, δ(Γ) < 2 log |Γ| implying |Γ| < 2^1500. The README and the record say that the proof differs from Brox's at its core, running through the chain of local minima of a cycle and the author's own crude lower bound for |b₁ log 2 − b₂ log 3| where Brox uses a Baker–Fel'dman constant, and that Remark 4.1 is not formalized; the record states that the Lean text was written by an AI system under the author's direction. The folder's `lean-toolchain` pins `leanprover/lean4:v4.34.0` (read at tag v1.9). The advisory of 2026-08-02 on a Lean 4 kernel soundness defect (https://openwall.com/lists/oss-security/2026/08/02/1) states the affected range as all Lean 4 versions up to and including v4.31.0, with nightlies through 2026-07-27, and the fix as nightly-2026-07-29; v4.34.0 lies outside that range. The development has not been built, replayed or audited here: these are the author's checks, reported and not counted, and the read status above is unchanged.

The unchanged [journal PDF](brox_2000_cycles_few_descents.pdf) comes from [the primary digitization](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf). The [publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/92/2/111840/collatz-cycles-with-few-descents) expressly offers CC-BY reuse; it does not specify a license version in the inspected label (read 2026-10-02).

Held as [brox_2000_cycles_few_descents.pdf](brox_2000_cycles_few_descents.pdf).
