---
name: corvaja_zannier_2005_ens/theorem_3
title: "Theorem 3: S-unit zeros of a power series lie in finitely many cosets"
desc: |
  For a power series with algebraic coefficients converging near 0 in
  C_ν^n and a sequence of S-units of K tending to 0 in K_ν^n on which it
  vanishes, with ĥ(x_h) = O(−log max_i |x_hi|_ν), the sequence lies in
  finitely many cosets u_iH_i on which the series vanishes, the tori H_i
  depending only on the series (pages 79–80).
tags: []
sources: []
created: 2026-09-09T20:24:11Z
updated: 2026-10-22T05:04:36Z
---

# Theorem 3: S-unit zeros of a power series lie in finitely many cosets

[[corvaja_zannier_2005_ens/_index|Source digest]]

***

## Statement

As printed on pages 79–80, in the notation of page 77 (K a number field;
ν a fixed absolute value of K; C_ν a completion of an algebraic closure
of K_ν; ĥ(z) the sum of the absolute logarithmic Weil heights of the
coordinates of z; "coset" a coset uH of a connected algebraic subgroup H
of G_m^n, page 78):

"THEOREM 3. – Let f(X) = Σ_i a_i X^i be a power series with algebraic
coefficients in C_ν converging in a neighborhood of the origin in C_ν^n.
Let S be a finite set of absolute values of K containing the archimedean
ones. Let x_h = (x_{h1}, …, x_{hn}) (h = 1, 2, …) be a sequence of
S-units in K^{×n}, tending to zero in K_ν^n and such that f(x_h) = 0.
Suppose also that ĥ(x_h) = O(−log(max_i |x_{hi}|_ν)).

Then there exist a finite number of cosets u_1H_1, …, u_rH_r ⊂ G_m^n on
which f vanishes and such that {x_h}_{h∈N} ⊂ ∪_{i=1}^r u_iH_i.

Moreover, the tori H_1, …, H_r depend only on f, not on the sequence
{x_h}."

The print adds (page 80) that this last conclusion is not available in
Theorem 1, where the tori might depend on the sequence, and (Remark,
page 80) that, as in Theorem 1 of the authors' one-variable paper [3],
the Taylor coefficients of f, though algebraic, may generate an
infinite-degree extension of Q. Page 79 introduces the theorem as the
special case f(x_h) = 0 of Theorem 1 for S-unit points, in which
conditions (1), (3) and (4) of Theorem 1 hold automatically, and relates
it to Masser's vanishing theorem.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page images of pages 79–80 (PDF pages 4–5 of Numdam's file,
identified on the source digest). The proof, given later in the paper, was
not read; the introduction (page 79) calls the structure theorem for cosets of
tori passing through 0 (Section 2; see Theorem 6) relevant to the case
f(x_h) = 0, where it gives the variety depending only on f behind the last
conclusion.

The place ν is fixed on page 77 and otherwise arbitrary, so the theorem
covers archimedean and p-adic places alike; the hypotheses are that the
coefficients are algebraic, that the series converges near the origin in
C_ν^n, that the points are S-units of K tending to zero in K_ν^n on which
f vanishes, and the height condition ĥ(x_h) = O(−log max_i |x_{hi}|_ν),
the analog of condition (2) of Theorem 1, which the print calls
"crucial" (page 78). The conclusion is a finiteness statement, not an
effective one. In the corpus the theorem is named by
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|the
perron_orbit_theta_stratum route]], at lead level, as the vanishing
theorem it takes Adamczewski–Faverjon's condition-(C) supply to rest on,
stated at an arbitrary place and so needing no transposition to C_2; the
route's description of the hypotheses matches the print, its "explicit
2-adic instance" on page 78 is the parenthetical remark on
y² = 1 + 2^m + 6^n under the Corollary of Theorem 1 rather than an
instance of this theorem, and what Adamczewski–Faverjon derive from the
theorem is not checked here. No claim consumes it.

Its proof (page 91) applies Proposition 3, whose proof uses Lemma 3
(page 90). The printed near-S-unit generality of both fails, as
[[corvaja_zannier_2005_ens/_index|the source digest]] records, but the
failing points carry a growing common factor outside S, which exact
S-units for one fixed S cannot. For the S-unit points of this theorem
the step Lemma 3 supplies follows from the S-unit theorem in its
projective form, so the failure does not touch this statement; that
repair is not in print, and the proof is not verified.
