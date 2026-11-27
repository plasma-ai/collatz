---
name: elsenhans_2025_billion_digit_verification
title: "Elsenhans (2025): billion-digit sampled verification"
desc: |
  Fast affine block composition for huge random starting integers; no exhaustive interval claim.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-11-25T05:13:14Z
---

# Elsenhans (2025): billion-digit sampled verification

[[_index|..]]

***

Andreas-Stephan Elsenhans, *Numerical verification of the Collatz conjecture for billion digit random numbers*, [arXiv:2502.16743v1](https://arxiv.org/abs/2502.16743v1), February 23, 2025, 4 pages. This deposited preprint edition is the one this card reads; arXiv lists no later version (record read 2026-11-25).

The refereed version appeared as *Numerical verification of the Collatz conjecture for billion digit random numbers*, Research in Number Theory **12** (2026), no. 4, article 116, DOI [10.1007/s40993-026-00811-5](https://doi.org/10.1007/s40993-026-00811-5), published online November 24, 2026 under the Creative Commons Attribution 4.0 license, as its Crossref record and the article's page state (both read 2026-11-25). It is a rewritten, longer paper, not the arXiv text: after an introduction and a section on related work, it treats standard polynomials (the affine-iterate fact is its Fact 3.2), an algorithm for large numbers with its results, a comparison with other implementations, the macro step size and memory use, and complexity. It reports random starts of up to several billion decimal digits, all reaching one, on one core of an Intel i7-12700; a largest start of 2·10^10 decimal digits, run in about 28 hours in Magma with about 70 GB of memory; and total-stopping-time statistics whose test against a normal distribution found no significant difference. Its complexity result, Theorem 5.8, bounds the bit operations only for the starts that reach one within c times their bit length (the class G_c of Definition 5.2, c > 1 fixed), so it is conditional in the same way as the arXiv note's discussion below. Its conclusion speaks of ten billion digits, while its Section 4.6 reports 2·10^10. The journal version was read on the publisher's article page at the level of its sections, its labeled statements named here and its reported results; its proofs were not read, and its tables, which the page gives as images, were not read. No statement of it is consumed here, and the read status below concerns arXiv v1.

**Read status: claims checked** for the arXiv v1 Section 2 affine-block definitions and the Section 3 reported sample table and complexity qualification. Code was read for its representation and purpose, not independently verified or executed. No computational result is newly certified here.

The k-th iterate of the shortcut map T is an affine polynomial on each residue class modulo 2^k (the first Fact of Section 2, page 2). The note composes these polynomials recursively, representing them by integer numerator coefficients and a power-of-two denominator. Fast large-integer arithmetic makes this approach useful when individually stepping through an enormous input would be expensive. The provided implementation uses Magma.

The reported experiment includes 400 examples at one billion decimal places and one example at ten billion decimal places; the latter took approximately fourteen hours on the described single CPU core. All tested examples reached one. These are sampled starting integers. Their digit length must not be confused with exhaustive coverage of every integer below a bound, such as [[barina_2025_improved_verification_limit/_index|Barina's published interval computation]]. The particular random starts and run outputs are not supplied as corpus evidence.

The near-linear complexity discussion is conditional on a linear bound for total stopping time in input bit length. The observed stopping-time distribution does not prove that assumption or universal convergence.

The [exact PDF](https://arxiv.org/pdf/2502.16743v1) carries arXiv's nonexclusive
distribution license; no broader redistribution grant was verified. The copy
read was `elsenhans_2025_billion_digit_verification.pdf` (106,498 bytes).


No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
