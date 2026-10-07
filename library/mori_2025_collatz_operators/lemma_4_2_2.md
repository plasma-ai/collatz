---
name: mori_2025_collatz_operators/lemma_4_2_2
title: "Lemma 4.2.2: the cyclic subspace of e_n is the span of its orbit class"
desc: |
  For the partial isometries T_1 e_n = e_{3n+1} (odd n) and
  T_2 e_n = e_{n/2} (even n), the closure of C*(T_1, T_2) e_n equals the
  closed span of {e_m : m ~ n}, ~ the orbit equivalence by the Collatz map
  (arXiv v2, page 10). The paper does not print that every reducing
  subspace is a sum of such class spans.
tags: []
sources: []
created: 2026-09-09T20:34:51Z
updated: 2026-10-07T22:28:32Z
---

# Lemma 4.2.2: the cyclic subspace of e_n is the span of its orbit class

[[mori_2025_collatz_operators/_index|Source digest]]

***

## Statement

Let H, {e_n}_{n ∈ N} and the Collatz map f be as on the source digest, and
define T_1, T_2 ∈ B(H) by

    T_1 e_n = e_{3n+1} if n is odd,   T_1 e_n = 0 if n is even,
    T_2 e_n = 0 if n is odd,          T_2 e_n = e_{n/2} if n is even

(page 9; Lemma 4.2.1: T_1 and T_2 are partial isometries). Write m ∼ n
when orb(m; f) ∩ orb(n; f) ≠ ∅, the orbit equivalence relation by f
(Definition 2.3.1, page 3).

Lemma 4.2.2. For every n ∈ N,

    closure( C*(T_1, T_2) e_n ) = closure( span{e_m | m ∈ N, m ∼ n} ).

(arXiv v2, page 10; both sides carry closure bars in the print.)

## Proof and use

**Read status: claims checked; proof not verified.** Read on the page
image of page 10 of arXiv v2; the label and wording are the same in the v1 text
layer. The printed proof (pages 10–11) takes ⊆ from Lemma 4.1.1 and, for ⊇,
writes f^k(m) = f^l(n) for m ∼ n, realizes the two orbit segments as words
T_{i_1} ⋯ T_{i_k} and T_{j_1} ⋯ T_{j_l} in T_1 and T_2, and uses the
partial-isometry norm bound to get (T_{i_1} ⋯ T_{i_k})* e_{f^k(m)} = e_m, whence
e_m = (T_{i_1} ⋯ T_{i_k})* (T_{j_1} ⋯ T_{j_l}) e_n. The paper uses the lemma for
Theorem 4.2.3 (some e_n is cyclic iff the conjecture holds) and, with Lemma
4.2.5, for Theorem 4.2.6; Lemma 4.3.5 (page 15) is the same statement for the
Cuntz-type operators on N_1 ∪ N_2, and Lemma 5.1.7 (page 19) the version for any
map satisfying the bounded condition.

What the lemma gives and what it does not. Since C*(T_1, T_2) is closed
under adjoints, each closed class span M_n = closure span{e_m : m ∼ n} is
a reducing subspace, and any reducing subspace containing e_n contains
M_n. The lemma does not say that every reducing subspace is a sum of class
spans, that is, that the commutant consists of the diagonal operators
constant on classes; the paper characterizes the commutant only under the
conjecture (Theorem 4.2.6, with the unconditional Lemma 4.2.5 as its
input). The corpus pages
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/one_object_reduction/_index|one_object_reduction]]
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/d1_d3_orbit_partition_enrichment/_index|d1_d3_orbit_partition_enrichment]]
cite the lemma as "the reducing-subspace lattice of the concrete
representation is the orbit partition"; that identity is their reading and
needs an argument the paper does not print, and each carries a
transcription note saying so, while
[[../wiki/research/wall/foundations/no_affine_linearization_l66/leads/covariance_flip_no_go/_index|covariance_flip_no_go]],
[[../wiki/research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/_index|aadic_duality_orbit_transport]],
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/schreier_spectral_measure/_index|schreier_spectral_measure]]
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/banach_tarski_gating_protocol/_index|banach_tarski_gating_protocol]]
state the lemma at its printed scope and mark the lattice identity as
the corpus's reading. The covariance-flip lead also
applies it to the 3n − 1 map, for which the printed source would be the
general Lemma 5.1.7, not Lemma 4.2.2, which is stated for the Collatz map.
