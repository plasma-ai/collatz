---
name: lagarias_2009_ternary_expansions_powers_2
title: "Lagarias (2009): Ternary expansions of powers of 2"
desc: |
  Uniform digit-omission bounds for 3-adic doubling; at-least-k-hit and infinite-hit sets distinguished.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T22:30:32Z
---

# Lagarias (2009): Ternary expansions of powers of 2

[[_index|..]]

[[lagarias_2009_ternary_expansions_powers_2/lagarias_2009_ternary_expansions_powers_2.pdf|lagarias_2009_ternary_expansions_powers_2.pdf]]: ...

[[lagarias_2009_ternary_expansions_powers_2/theorem_1_4|theorem_1_4]]: Theorem 1.4 bounds digit-omitting doubling times uniformly over nonzero 3-adic inputs.

***

## Source and access

Jeffrey C. Lagarias, *Ternary expansions of powers of 2*, Journal of the
London Mathematical Society 79 (2009), 562–588,
[DOI](https://doi.org/10.1112/jlms/jdn080).
Statements inspected in [arXiv:math/0512006v4](https://arxiv.org/abs/math/0512006v4),
11 July 2008, a 28-page preprint.
The inspected version is retained unchanged. Held as
[lagarias_2009_ternary_expansions_powers_2.pdf](lagarias_2009_ternary_expansions_powers_2.pdf):
282,733 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:math/0512006), every other right reserved.

## Digest and reading status

Lagarias studies how often doubling produces a ternary expansion without the
digit 2. He separates the truncated real sequence from multiplication by 2 on
the 3-adic integers. This separation matters: taking an integer part removes
digits, whereas a 3-adic condition constrains every digit in an infinite
expansion. The common starting value 1 recovers the ordinary powers of 2,
but parameterized results need not decide this particular orbit.

For the 3-adic model, Theorem 1.4 gives a uniform sublinear upper bound on
the number of digit-omitting iterates through time X, for every nonzero
starting value. The exponent is log base 3 of 2. Its conclusion bounds visit
frequency; it does not assert that the number of visits is finite. Zero is
excluded because every iterate of zero satisfies the digit restriction.
The paper also distinguishes the set of inputs with at least k qualifying
iterates from the set with infinitely many. In particular, the dimension
statement for the one-hit set is not a dimension computation for the
infinite-hit exceptional set.

For Collatz, the useful interface is a proposed encoding of an arithmetic
constraint as membership in a restricted-digit 3-adic set. If a carry or
integrality argument produces a fixed nonzero parameter whose relevant times
are doubling iterates, the extracted count provides a precise frequency
estimate. Establishing that encoding, and proving that its time variable
is the theorem's doubling index n, remain separate obligations. A sequence
of unrelated parameters indexed by word length does not automatically inherit
a fixed-orbit conclusion. Nor can a zero-density exceptional set exclude a
specified positive integer. The source therefore supports quantitative tests
for a carry model, rather than a Collatz termination theorem.

For the truncated real system x_n(λ) = ⌊λ2^n⌋, Theorem 1.2 (preprint page 3)
constructs an infinite exponent sequence S = {n_k} with n_1 = 2 and
2^{(n_{k−1}+2k−7)/14} ≤ n_k ≤ 2^{27(n_{k−1}+2k+6)} (1.4) such that the set
Σ(S) of λ > 0 for which every x_n(λ), n ∈ S, omits the digit 2 in ternary is
uncountable; the paper notes that S is very thin, with at least log_*(X) − 4
members up to X (1.5). The
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|L527
pair_rigidity_saturation route]] cites this tower-sparse construction as a
caution that thin exponent sequences can be uniformly bad, so that a proof
must use the geometric density of its designed depths; it consumes no
statement beyond that, and the reading matches the print.

**Read status: claims checked.** Section 1.3 definitions and Theorem 1.4,
preprint page 4, read clause by clause; the adjacent at-least-k-hit
definition (1.11) and Theorem 1.5(1) distinguish the sets. Theorem 1.2
with displays (1.4)–(1.5), preprint page 3, read on the page image for the
route's caution. Proofs not verified. Correction of 2026-10-07: the result page states the counted range
as printed, n ≤ X in display (1.9) and 1 ≤ n ≤ X in the proof's (3.2), in
place of a gloss n ≥ 0 taken from equation (1.2).

## Extracted result

- [[lagarias_2009_ternary_expansions_powers_2/theorem_1_4|Theorem 1.4: uniform 3-adic omission count]].
