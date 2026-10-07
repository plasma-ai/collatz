---
name: vdp_shparlinski_1996_glasgow/lemma_1
title: "Lemma 1: bounded height forces eventual periodicity"
desc: |
  A sequence of rationals satisfying a linear homogeneous recurrence with
  polynomial coefficients whose heights H_N(A) stay bounded is eventually
  periodic, hence satisfies a constant-coefficient linear recurrence and has
  a rational generating function (Glasgow Math. J. 38 (1996), page 148; the
  proof runs through Carlson–Pólya and the absence of natural boundaries for
  D-finite series).
tags: []
sources: []
created: 2026-09-09T20:35:47Z
updated: 2026-10-07T19:43:39Z
---

# Lemma 1: bounded height forces eventual periodicity

[[vdp_shparlinski_1996_glasgow/_index|Source digest]]

***

## Statement

Standing hypotheses (Section 1, page 147): (A_h) is a sequence over Q
satisfying

    S_0(h) A_{h+n} = S_1(h) A_{h+n-1} + … + S_n(h) A_h,   h = 0, 1, …,   (1)

with polynomial coefficients S_j, taken over Z without loss of generality,
and with S_0 and S_n having no non-negative integer zero. The height of
a = r/s with gcd(r, s) = 1 is H(a) = max(|r|, |s|), and
H_N(A) = max(H(A_0), …, H(A_{N-1})).

Lemma 1 (printed page 148), restated. For a sequence (A_h) of rationals
under the standing hypotheses, if H_N(A) is bounded as N grows, then
(A_h) is eventually periodic; consequently it satisfies a linear
homogeneous recurrence with constant coefficients.

## Proof and use

**Read status: claims checked; proof not verified.** The lemma was read
on the page image of printed page 148 of the Cambridge Core copy
(identified on the source digest). The printed proof (page 148) was read on the
image but is not verified: multiply by the lowest common multiple of the
finitely many denominators to make the A_h integers; by "a theorem of Carlson
and Pólya" (the comments on Problem 165, Part VIII of Pólya–Szegő [9]; Amice [1,
Chapter 5] for more general results) the generating function f(X) = Σ A_h X^h is
either rational or has the unit circle as a natural boundary; f satisfies a
linear differential equation with polynomial coefficients ([5], [17]; Lemma 2 on
the same page), and such functions have no natural boundary, so f is rational;
hence from some h on A_h = Σ_{i=1}^{m} P_i(h) α_i^h (2), and the bounded integer
values force the α_i to be roots of unity and the P_i to be constants. Part (1)
of the paper's THEOREM (pages 147–148) is the quantitative form: (A_h) is then
pure periodic with minimal period τ ≤ exp((6n log n)^{1/2}) and H_N(A) ≤ ||A||
exp(O(τ log L + dτ log τ)).

In the corpus,
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/parity_holonomic_rationality/_index|L172's
parity_holonomic_rationality lead]] applies the lemma to the parity series
π_n(z) = Σ_k (a_k mod 2) z^k, whose coefficients lie in {0, 1}, reading it
as "a power series whose coefficients come from a finite set and which is
holonomic is rational"; that reading agrees with the print once the
standing hypothesis (1) is understood as the source of D-finiteness (the
paper calls the passage from (1) to a linear differential equation "well
known", citing [5] and [17]). The lead's label "Theorem 1.2" is Bell and
Chen's (J. Combin. Theory Ser. A 151 (2017)), not this paper's, and its
mention of Szegő's 1922 theorem comes from Bell–Chen: the Glasgow paper
credits Carlson and Pólya and does not cite Szegő 1922. The
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lane_hardening_pass/_index|lane_hardening_pass
lead]] consumes the same reading. No claim of record consumes the lemma.
