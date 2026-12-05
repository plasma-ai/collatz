---
name: dynamics_padic
desc: |
  p-adic dynamics, digit restrictions, and finite carry automata: analytic
  coordinates, ergodicity criteria, arithmetic origins, and Cantor intersections.
tags: []
sources: []
created: 2026-07-25T02:26:23Z
updated: 2026-12-05T07:11:38Z
---

# dynamics_padic

***

Read Bernstein's [[bernstein_1994_noniterative_2adic/_index|inverse
parity formula]] and the
[[bernstein_lagarias_1996_conjugacy_map/_index|conjugacy]] alongside the
general criteria below. Then compare
[[monks_yazinski_2004_autoconjugacy/_index|autoconjugacy]],
[[kraft_monks_2010_shift_endomorphisms/_index|endomorphisms]],
[[matthews_watts_1984_generalized_syracuse/_index|generalized Syracuse
maps]], and [[matthews_1992_borel_measures/_index|invariant Borel
measures]]. Exact intertwining and generic measure statements answer different
questions. The arithmetic bridge is to constrain the image or preimage of
positive integers under the proposed transformation.

## Source catalog

Sources in this subject are cataloged individually:

- [[anashin_2006_ergodic_transformations_padic/_index|anashin_2006_ergodic_transformations_padic]]
- [[anashin_2011_van_der_put_automata/_index|anashin_2011_van_der_put_automata]]
- [[matthews_leigh_1987_generalized_syracuse_fqx/_index|Matthews–Leigh (1987): the Matthews–Watts mappings carried over to F_q[x] and its d-adic completion, with two mappings on F_2[x] whose trajectories are provably divergent and whose residues mod x follow a regular pattern with no frequency limit (Examples 1 and 2), the second also with periodic trajectories T^{2^n}(g_n) = g_n for every n ≥ 1 (least period 2^n by its (2.22), a consequence the note does not state); the falsifier L30's matthews_cousin_falsifiers lead pins]] (claims checked; proofs unverified; publisher's PDF read).
- [[canales_chacon_vielhaber_2004_isometries_shift_commutators/_index|Canales Chacón–Vielhaber (2004): isometries of the 2-adic integers as invertible transducers, their tree complexity T(f,h) and their shift commutator; the Collatz parity map c has T(c,h) ≥ h + 1 while its commutator, a for even a and 3a + 2 for odd a, is computed by five states (Definition 30, Theorem 34); the print killer L527's unexplored-leads door names]] (claims checked on pages 1–2 and 15–17; the rest listed by heading).

## Digit restrictions and finite carry models

[[lagarias_2009_ternary_expansions_powers_2/theorem_1_4|Lagarias's
ternary-digit counting bound]] concerns multiplication by powers of two in
$\mathbb Z_3$. Its uniform count of visits to the digits-$\{0,1\}$ set can
guide a search for arithmetic restrictions; a sublinear count still permits
infinitely many visits. Identify the fixed parameter and the exact digit
condition a proposed Collatz orbit would impose.

[[abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6|Abram–Lagarias's
finite presentations]] turn finitely many simultaneous multiplication
constraints into a graph and a dimension calculation. This supplies a concrete
carry-model construction to adapt. The research bridge is to preserve the
integer-origin and forward-orbit conditions in that graph, then control the
growth of the presentation as more constraints are added.

## Foundations

[[robert_2000_padic_analysis/_index|Robert]] supplies p-adic digits,
Mahler and van der Put expansions, and distinct regularity classes.
[[serre_1979_local_fields/_index|Serre's Local Fields]] develops the
valuation and extension language, while
[[serre_1973_arithmetic/_index|A Course in Arithmetic]] adds local-global
arithmetic context. These book cards provide reading locators, not extracted
proofs. Use the function expansions to ask whether a proposed observable is
continuous, locally analytic, or in a more restrictive class before applying an
analytic theorem.
