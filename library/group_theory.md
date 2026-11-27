---
name: group_theory
desc: |
  Group theory inputs beyond the Collatz specifics: the Kourovka Notebook's
  open problems, amenability and non-amenability results for Thompson-type
  and finitely presented groups, and the recognition of polycyclic groups up
  to quasi-isometry, carded for the routes that read residue-class-wise affine
  maps and their groups.
tags: []
sources: []
created: 2026-10-07T14:06:45Z
updated: 2026-11-25T05:30:46Z
---

# group_theory

***

Group theory carded for the approaches that read the 3x+1 map through the
groups its residue-class-wise affine pieces generate: the Kourovka Notebook
for the problems those groups raise, amenability and non-amenability results
for Thompson's groups and for finitely presented simple groups, and the
quasi-isometric recognition of polycyclic groups for the geometric readings.
The [[collatz_computation|collatz_computation guide]] holds the undecidability
results for the same groups' word, torsion and periodicity problems.

## Source catalog

Sources in this subject are cataloged individually:

- [[kourovka_2026_notebook_unsolved_problems_group_theory/_index|Kourovka Notebook (2026): Unsolved Problems in Group Theory, 21st issue, read as arXiv v47 and at the same entries in v48 to v50; the ten entries of S. Kohl read on class transpositions and residue-class-wise affine permutations: 17.57 and 17.59 for the definitions of CT(Z) and rcwa permutations, 18.47 on the three-class-transposition group whose transitivity on N ∖ 0(6) is the 3n+1 conjecture, tracked on its problem page and open in v50, 18.48 and 21.75 marked solved citing Iskra's two arXiv preprints, and 21.74, open, asking whether it is decidable that an element of CT(Z) permutes a nontrivial partition of Z into residue classes, has only finite cycles, or has none; the problem the ct_cycle_finiteness_fence lead targets with the definitions of 17.57 and 17.59]] (claims checked for those entries on the page images and in the TeX source of arXiv v47, and for 18.47, 18.48, 21.74 and 21.75 on the page images and in the TeX source of v50; a problem collection, so no proof grade applies; v48 to v50 not held).
- [[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Iskra (2026): a product of two class transpositions of finite order has order dividing 840 (Theorem 7.1), the bound attained by τ_{0(40),18(28)}·τ_{4(42),5(15)} (Example 7.2), and infinite order holds exactly when some word of length 7 is exactly interpretable by the pair (Theorem 6.4); the answer the Kourovka Notebook cites for 18.48, with Lemma 6.1 the routing bound of the two-generator finite-orbit argument]] (unrefereed preprint, arXiv v1; claims checked for Lemma 6.1, Theorems 6.4 and 7.1 and Example 7.2 in the TeX source and on the page images; proofs not verified; no file held).
- [[iskra_2026_groups_class_transpositions_prescribed_prime_divisors_moduli/_index|Iskra (2026): for any sets P1, P2 of odd primes, CT_{P1}(Z) and CT_{P2}(Z) generate CT_{P1 ∪ P2}(Z) (Theorem 5.2), the negative answer the Kourovka Notebook cites for 21.75; so CT_{2,3,7}(Z) = ⟨CT_{2,3}(Z), CT_{2,7}(Z)⟩, a prospective hook for the ct_cycle_finiteness_fence lead's planned construction for 21.74 (c)]] (unrefereed preprint, arXiv v1; claims checked for Theorem 5.2 in the TeX source and on the page image; proof not verified; no file held).
- [[openai_2026_thompsons_group_f_nonamenable/_index|OpenAI (2026): Thompson's group F is not amenable (Theorem 1.1), by a uniform positive lower bound on the relative S-boundary of every nonempty finite subset for one fixed finite S (Proposition 2.3), built from affine transport of separated dyadic interval pairs and a Benyamini–Sternfeld displacement map, using no free subgroup; context for L526's gt_tarski_side and ambient_class_transposition_sandwich leads, which record that, if the theorem holds, an embedding of F into Kohl's group G_T would certify nonamenability and the paradoxical pole CT_{2,3}(Z) holds, inside CT_2(Z) = V, a nonamenable subgroup with no nonabelian free subgroup; no claim consumes it]] (unrefereed release preprint; claims checked for Theorem 1.1, Lemmas 1.2 and 2.2, Proposition 2.3, Corollaries 3.1 and 3.2 and Proposition A.1 on the page images of pages 1–8; proofs not verified).
- [[openai_2026_infinite_finitely_presented_simple_amenable_group/_index|OpenAI (2026): an infinite finitely presented simple amenable group exists (Theorem 1.1), the alternating subgroup A_m of a piecewise-translation group of a polygon Stone space over the ring of integers of Q(√5), amenable through correlated random polygonal partitions (Theorem 4.1) and finitely presented through its Schur multiplier and a central cover (Theorems 5.1 and 8.8); context for L526's gt_tarski_side and odometer_full_group_boundary leads, which record that the method carries Juschenko–Monod's toolkit past Z-actions to a two-dimensional piecewise-translation setting but stays piecewise translation, so it does not reach the x2/x3 scaling of G_T's generators; no claim consumes it]] (unrefereed release preprint; claims checked for Theorem 1.1, Lemma 2.1, the definitions of Section 2, Lemmas 3.1 and 3.2, Theorems 3.3, 4.1, 5.1 and 8.8 and Lemma 9.1 on the page images; Theorem 1.1 formally verified by a Lean build, the paper's proofs not checked).
- [[openai_2026_quasi_isometric_recognition_virtually_polycyclic_groups/_index|OpenAI (2026): a finitely generated group quasi-isometric to a finitely generated virtually polycyclic group is virtually polycyclic (Theorem 1.1), presented as resolving the Eskin–Fisher–Whyte lattice-recognition conjecture, with Corollary 1.2 for lattices in simply connected solvable Lie groups, the ambient group allowed to change, and Theorem 1.4's uniform bounded-height estimate behind it; a possible complementary clause for L566's efw_archimedean_seat_fence and the exclusion row of its complexity_transfer_ledger, since the affine shadow that L526's class-transposition sandwich names as its amenable pole is finitely generated but not virtually polycyclic, so under Theorem 1.1 no group-like machine built on a lattice in a solvable Lie group models it; no Collatz content, and no claim consumes it]] (unrefereed release preprint; claims checked for Theorem 1.1, Corollary 1.2, Definition 1.3, Theorem 1.4, Lemma 11.1 and Proposition 11.3 in the reading copy against the page images; Theorems 1.1 and 1.4 and Corollary 1.2 formally verified by a Lean build, the paper's proofs not checked).
