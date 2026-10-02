---
name: library/brox_2000_cycles_few_descents
title: "Brox (2000): cycles with few descents"
desc: |
  Finiteness for odd-map cycles whose descending-element count grows slowly with period.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# Brox (2000): cycles with few descents

[[library/_index|..]]

[[library/brox_2000_cycles_few_descents/brox_2000_cycles_few_descents.pdf|brox_2000_cycles_few_descents.pdf]]: ...

[[library/brox_2000_cycles_few_descents/theorem_1_1|theorem_1_1]]: Only finitely many odd-integer cycles satisfy delta(Gamma) < 2 log |Gamma|.

***

T. Brox, *Collatz cycles with few descents*, Acta Arithmetica **92**(2) (2000), 181–188. DOI: [10.4064/aa-92-2-181-188](https://doi.org/10.4064/aa-92-2-181-188). Received February 12, 1999; the source gives publication year 2000, without an inspected day of publication or later revision.

**Read status: claims checked** for Section 1's map and cycle conventions, Theorem 1.1, and Corollary 1.2. The proof is not independently verified. The first theorem was checked in the journal page image as well as the extracted text.

Brox compresses the shortcut map to its odd terms and records the power of two removed after each odd step. A descending element means that this exponent is at least two. [[library/brox_2000_cycles_few_descents/theorem_1_1|Theorem 1.1]] makes the collection of cycles finite when this count is less than twice the logarithm of the number of odd members. The domain includes negative integers, and the counted period is not the number of shortcut steps. Corollary 1.2 also gives finiteness for any fixed upper bound on the number of descending elements.

This is useful for organizing cycle searches by structural complexity instead of solely by length. It leaves cycles outside the stated descent regime untouched, does not enumerate the finite exceptional collection, and does not prove the absence of nontrivial positive cycles. Importing it into a positive-cycle argument therefore requires retaining its precise parameter convention.

The unchanged [journal PDF](brox_2000_cycles_few_descents.pdf) comes from [the primary digitization](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf). The [publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/en/publishing-house/journals-and-series/acta-arithmetica/all/92/2/111840/collatz-cycles-with-few-descents) expressly offers CC-BY reuse; it does not specify a license version in the inspected label (read 2026-10-02).

The copy's retrieval date was not recorded. Held as [brox_2000_cycles_few_descents.pdf](brox_2000_cycles_few_descents.pdf): 213,119 bytes, SHA-256 `87af604f8633382219843027dc46b70e300b5027cceab58e5515374632f5feed`.
