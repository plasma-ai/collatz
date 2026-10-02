---
name: library/elsenhans_2025_billion_digit_verification
title: "Elsenhans (2025): billion-digit sampled verification"
desc: |
  Fast affine block composition for huge random starting integers; no exhaustive interval claim.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# Elsenhans (2025): billion-digit sampled verification

[[library/_index|..]]

[[library/elsenhans_2025_billion_digit_verification/elsenhans_2025_billion_digit_verification.pdf|elsenhans_2025_billion_digit_verification.pdf]]: ...

***

Andreas-Stephan Elsenhans, *Numerical verification of the Collatz conjecture for billion digit random numbers*, [arXiv:2502.16743v1](https://arxiv.org/abs/2502.16743v1), February 23, 2025, 4 pages. This is the first deposited preprint edition; no journal publication or subsequent revision is asserted here.

**Read status: claims checked** for the Section 2 affine-block definitions and the Section 3 reported sample table and complexity qualification. Code was read for its representation and purpose, not independently verified or executed. No computational result is newly certified here.

The shortcut map's fixed-length iterate is an affine polynomial on each residue class modulo a power of two. The note composes these polynomials recursively, representing them by integer numerator coefficients and a power-of-two denominator. Fast large-integer arithmetic makes this approach useful when individually stepping through an enormous input would be expensive. The provided implementation uses Magma.

The reported experiment includes 400 examples at one billion decimal places and one example at ten billion decimal places; the latter took approximately fourteen hours on the described single CPU core. All tested examples reached one. These are sampled starting integers. Their digit length must not be confused with exhaustive coverage of every integer below a bound, such as [[library/barina_2025_improved_verification_limit/_index|Barina's published interval computation]]. The particular random starts and run outputs are not supplied as corpus evidence.

The near-linear complexity discussion is conditional on a linear bound for total stopping time in input bit length. The observed stopping-time distribution does not prove that assumption or universal convergence.

The [exact PDF](https://arxiv.org/pdf/2502.16743v1) carries arXiv's nonexclusive distribution license; no broader redistribution grant was verified. Held as [elsenhans_2025_billion_digit_verification.pdf](elsenhans_2025_billion_digit_verification.pdf): 106,498 bytes, SHA-256 `3b829427203ff32f08095758cacc33f4c3ab62fe141a0a619582d7a7f679f262`.
