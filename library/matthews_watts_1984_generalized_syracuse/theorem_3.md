---
name: matthews_watts_1984_generalized_syracuse/theorem_3
title: 'Theorem 3: Haar-typical residue frequencies'
desc: |
  Uniform frequencies for generalized Syracuse orbits on Z_d, with the integer-orbit limitation explicit.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T07:36:37Z
---

# Theorem 3: Haar-typical residue frequencies

***

[[matthews_watts_1984_generalized_syracuse/_index|Source digest]].

## Hypotheses and statement

Let `d>=2` and `m_1,...,m_d` be positive integers, each satisfying
`gcd(m_i,d)=1`. Let `R_d={a_1,...,a_d}` (the print's `x_1,...,x_d`) be a
complete set of integer representatives modulo `d`. For each `i`, choose
`r_i` to be the unique member of `R_d` with `r_i = m_i a_i (mod d)`. On the
`d`-adic completion `Z_d`, set

    T(x) = (m_i x-r_i)/d   when x = a_i (mod d).

Let `mu` be normalized Haar measure on `Z_d`; a congruence class modulo
`d^a` has measure `d^(-a)`. For each integer `a>=1` (the theorem's print
leaves the range of `a` implicit; conjecture (iv), p. 168, has `a>=1`) and
`j in {0,...,d^a-1}`, Theorem 3 states

    lim_{N->infty} (1/N) #{0<=K<=N : T^K(n)=j (mod d^a)} = 1/d^a

for `mu`-almost all `n in Z_d`.

## Primary text and proof pointer

**Read status: claims checked; proof not verified.** The statement is
Theorem 3, equation (3.11), printed p. 174 of the
[publisher scan](https://www.impan.pl/shop/en/publication/transaction/download/product/104150).
Equation (1.3), p. 167, gives the branch assumptions. Section 3, p. 172,
specifies the completion and normalized measure. The proof on p. 174 invokes
Corollary 1 (strong mixing) and the ergodic theorem applied to the indicator
of a residue class. Lemmas 3–5, pp. 172–174, contain the supporting
measure and cylinder calculations.

## Applicability boundary

The “almost all” quantifier belongs to Haar measure on the completion.
It does not assert this frequency law for any particular positive integer,
for every unbounded integer orbit, or for density-one positive integers.
The source's Conjecture (iv), p. 168, is a separate proposed assertion about
unbounded integer orbits. Keeping that distinction is essential when using
this theorem to motivate probabilistic Collatz models.
