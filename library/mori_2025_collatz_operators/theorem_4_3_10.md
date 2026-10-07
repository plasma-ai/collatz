---
name: mori_2025_collatz_operators/theorem_4_3_10
title: "Theorem 4.3.10: irreducibility of C*(S_1, S_2) iff the conjecture"
desc: |
  On the Hilbert space with basis indexed by N_1 ∪ N_2 (n ≡ 1, 5 mod 6 and
  n ≡ 4, 16 mod 18), with T_1, T_2 built from the first-return map P of the
  Collatz map and S_1 = T_1* T_2*, S_2 = T_2* generating a copy of the Cuntz
  algebra O_2: C*(S_1, S_2) has no non-trivial reducing subspaces iff the
  Collatz conjecture holds (arXiv v2, page 16).
tags: []
sources: []
created: 2026-09-09T20:34:51Z
updated: 2026-10-07T07:21:33Z
---

# Theorem 4.3.10: irreducibility of C*(S_1, S_2) iff the conjecture

[[mori_2025_collatz_operators/_index|Source digest]]

***

## Statement

Setting (Section 4.3, pages 13–14). Let f be the Collatz map and

    N_1 = {n ∈ N | n ≡ 1, 5 (mod 6)},
    N_2 = f(N_1) = {n ∈ N | n ≡ 4, 16 (mod 18)},

and let P be the first-return map of f on N_1 ∪ N_2 (Definition 2.1.2:
P(x) = f^{τ(x)}(x) with τ(x) the least positive integer returning x to the
set); P(n) = 3n + 1 for n ∈ N_1, and for n ∈ N_2 the return is along
halvings. Proposition 4.3.2: P restricted to N_1 and to N_2 is injective,
P(N_1) = N_2 and P(N_2) = N_1 ∪ N_2. Proposition 4.3.3: the Collatz
conjecture holds iff 1 ∈ orb(n; P) for every n ∈ N_1 ∪ N_2. Let H be the
Hilbert space with complete orthonormal system {e_n}_{n ∈ N_1 ∪ N_2} and
define T_1, T_2 ∈ B(H) by

    T_1 e_n = e_{P(n)} if n ∈ N_1,   T_1 e_n = 0 if n ∈ N_2,
    T_2 e_n = 0 if n ∈ N_1,          T_2 e_n = e_{P(n)} if n ∈ N_2,

and S_1 = T_1* T_2*, S_2 = T_2*. Proposition 4.3.4: C*(S_1, S_2) =
C*(T_1, T_2), and C*(S_1, S_2) is isomorphic to the Cuntz algebra O_2 (S_1
and S_2 are isometries with S_1 S_1* + S_2 S_2* = I and S_1* S_2 = 0).

Theorem 4.3.10 (Necessary and sufficient condition): C*(S_1, S_2) has no
non-trivial reducing subspace if and only if the Collatz conjecture
holds; the print states this as the equivalence of (i), the
irreducibility, with (ii), the conjecture (arXiv v2, page 16).

## Proof and use

**Read status: claims checked; proof not verified.** The theorem was read
on the page image of page 16 of arXiv v2, the setting on the text layer of pages
13–14; same labels and wording in the v1 text layer. The print derives it "from
Theorem 4.3.9 and Corollary 4.3.7": Corollary 4.3.7 (page 15) is the
sufficiency, via Theorem 4.3.6 and Lemma 4.3.5 (the analog of
[[mori_2025_collatz_operators/lemma_4_2_2|Lemma 4.2.2]] for the orbit
equivalence by P); Theorem 4.3.9 (page 16) is the necessity, whose proof "is the
same as Theorem 4.2.6" given Lemma 4.3.8 (page 16), which assumes the conjecture
to show Q e_1 ∈ {0, e_1} for a projection Q in the commutant. Nothing here
verifies these proofs.

In the corpus,
[[../wiki/research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces/_index|L66's
mori_reducing_subspaces lead]] records the theorem as the Cuntz-algebra
equivalence ("Thm 4.3.10"), which matches the print. The lead does not
say that this formulation lives on the basis indexed by N_1 ∪ N_2 and uses
the first-return map P rather than the operators of Section 4.2; the
"(2,3) Cuntz–Li form" V_± on l^2(Z) written on
[[../wiki/research/wall/foundations/no_affine_linearization_l66/leads/covariance_flip_no_go/_index|covariance_flip_no_go]]
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/schreier_spectral_measure/_index|schreier_spectral_measure]]
is the corpus's own construction, not printed in this paper.
