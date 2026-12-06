---
name: research/kills_and_linear_floor/number_of_terms_in_formalized_statements
title: The number of terms in formalized theorems on unit equations and subspaces
desc: |
  A table of 29 rows, reported and not derived: the statements on the
  unit equation and on the Subspace theorem in an outside Lean library,
  with the theorems in print beside them, each with what it bounds, how
  its constant depends on the number of terms, its hypothesis on subsums
  and its standing. Every row bounds a number of solutions or of
  subspaces, or gives finiteness only; none bounds a height or the
  length of a window. Nothing was built.
tags: []
sources: []
created: 2026-12-06T04:25:41Z
updated: 2026-12-06T04:25:41Z
---

# The number of terms in formalized theorems on unit equations and subspaces

[[research/kills_and_linear_floor/_index|..]]

***

**This page is a table and a report. It answers, on Lean statements and
not on the print, the question of step 6 of the page of next steps: how
the constants of the theorems on sums of units depend on the number of
terms, and whether any of them bounds a height or a length. On the
statements read the answer is no. Nothing here is derived, nothing was
built, and no claim's standing moves.**

## What was asked

[[research/kills_and_linear_floor/next_steps|Step 6 of the page of next steps proposes to read, in print, what three theorems give at a growing number of terms]]:
the count that
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports from Evertse, Schlickewei and Schmidt]],
[[../library/evertse_1984_sums_of_s_units/_index|the paper of Evertse (1984) on sums of S-units]],
and Theorem 3.1 of Evertse and Ferretti (2013), which
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0) uses]].
A scan made on 2026-12-06 read the Lean statements of the first of these,
of the theorems under it and of the Subspace theorems beside it, in the
Lean library `PaperLib` at its commit `642cfe6`.
[[../library/paperlib_2026_formalized_papers_lean_library/_index|The library's card says what the scan read, and how it read standing: by a walk over names, with nothing built]].
The print was not read for this table.

## How to read the table

- **Files.** Every Lean file named is in
  `PaperLib/NumberTheory/DiophantineApproximation/` of that library, at
  that commit. A declaration is given by its full name, its file and the
  line where it begins; a line without a file is in the file last named
  in its row.
- **Constant.** "Not given" means that the statement gives no value and
  no formula in the number n of terms.
- **Standing.** "Nothing found below (N walked)" means a Lean statement
  with nothing assumed found under it by a walk over the names in its
  proof terms' text, N declarations walked; no instance, simp set or
  tactic search is seen, and nothing was built. "Not walked" means that
  the row records no walk: the statement was read and its proof was not
  followed. A theorem in print is "published", with the claim that has it
  on file.
- **Two readings.** Rows 1 to 18 are from one reading of the files and
  rows 19 to 29 from another, so some statements have two rows, and the
  two can differ in what they unfold. Both are kept.
- **Letters.** n is the number of terms, r the rank of the group, `rho`
  the number of gaps of a window, `E_n = (6n)^(3n) (r + 1)`.

## The table

| row | statement | what it bounds | constant in the number of terms | hypothesis on subsums | standing |
| ---: | --- | --- | --- | --- | --- |
| 1 | `TauCeti.evertseSchlickeweiSchmidt_unitEquation_bound` (`SUnitEquation.lean`, line 651), the count that L611 imports | the number of nondegenerate solutions of `a_1 x_1 + ... + a_n x_n = 1` in a group of tuples of rank at most r, in characteristic 0 | `exp((6n)^(3n) (r + 1))`, free of the coefficients and of the size of the primes; tuples of rational S-units have rank at most `n #S` (`Subgroup.HasMulRankLe.pi`, line 163, and `Subgroup.HasMulRankLe.ratSUnits`, line 261), so `2n` at `{2, 3}`; the tuples of a window with fixed ends have rank at most `2 rho + 1`, and the logarithm of the bound is `4 * 18^9` at one gap | every nonempty subsum of the left side is nonzero | a declared theorem; its proof was not followed past the files read; the published theorem is on file as L611 |
| 2 | `TauCeti.ncard_ratSUnitSolutionSet_le` (line 742) and `TauCeti.ncard_ratSUnitAbcTripleSet_le` (line 764) of the same file | the number of pairs of rational S-units with `x + y = 1` | `exp(12^6 (2 #S + 1))`, which is `exp(14,929,920)` at `S = {2, 3}` | automatic with two terms | not walked; an equation `x + y = 1`, which the equation of a window only resembles |
| 3 | `TauCeti.mann_theorem_rootsOfUnity` (line 714) | a count in a torsion group of tuples | `exp((6n)^(3n))`, at rank 0 | every nonempty subsum of the left side is nonzero | not walked; follows from the statement of row 1 |
| 4 | `TauCeti.hasFiniteNondegenerateSolutions_of_hasMulRankLe` (line 666), `TauCeti.hasFiniteNondegenerateSolutions_of_fg` (line 684), and for homogeneous ratios `TauCeti.hasFiniteNondegenerateHomogeneousRatios_of_hasMulRankLe` (line 692) and `TauCeti.hasFiniteNondegenerateHomogeneousRatios_of_fg` (line 703) | finiteness of the solutions, or of the ratios `x_i/x_j` | not given | affine form: nonzero coefficients; homogeneous form: every nonempty proper subsum is nonzero | not walked; follow from the statement of row 1 |
| 5 | `TauCeti.evertseSchlickeweiSchmidt_sharpness_degenerate` (line 567) | a count from below: infinitely many solutions of `x_0 + x_1 - x_2 = 1` | `n = 3`, `r <= 3`; no bound holds once the hypothesis on subsums is dropped | dropped: the last two terms of `(1, 2^k, 2^k)` cancel | nothing found below |
| 6 | `NumberField.evertseSchlickewei_quantitative_subspace` (`QuantitativeSubspace.lean`, line 1157), with `NumberField.quantitative_subspace_of_finiteDimensional` (line 1354) and `NumberField.quantitative_subspace_abs_ineq` (line 1390) | the number of proper hyperplanes that cover the points of height at least `B_0 M` which satisfy the inequality | not given: `t_0` and `B_0` are said to exist once n, the number s of places, a degree D and `eps` are fixed, with no formula | none | a declared theorem, under a heading comment that calls it a megatheorem; not walked |
| 7 | `NumberField.quantitative_subspace_exists_small_height` (line 1441) | a height, of one member of a set that no `t_0` hyperplanes cover: `H(p) < B_0 M` | not given (the same `t_0` and `B_0`) | none; the added hypothesis is that no cover exists, which one vector of a window never meets | not walked; the contrapositive of row 6 |
| 8 | `Rat.not_quantitative_subspace_uniform_in_card_places` (line 975) | a count from below: `t_0 + 1` finite places at `n = 3` defeat `t_0` hyperplanes | the number of hyperplanes must grow with the number s of places | none | not walked |
| 9 | `NumberField.schmidt_subspace_theorem` (`SchmidtSubspace.lean`, line 718), with the integer forms `Int.schmidt_subspace_theorem` (line 745) and `Int.schmidt_subspace_theorem_real` (line 783) | a finite family of proper subspaces | not given: no cardinality and no height | none | not walked; its proof reaches lemmas outside the files read |
| 10 | `NumberField.finite_nondegenerateSolution_sUnits` (line 1426), `NumberField.finite_nondegenerateSolution_fg` (line 1449), and for homogeneous classes `NumberField.finite_projectivization_nondegenerateHomogeneousSolution_sUnits` (line 1415) | finiteness of the solutions in S-units | not given: no function of n or of S | affine form: every nonempty subsum is nonzero; homogeneous form: every nonempty proper subsum | not walked; from row 9 by descent in the number of terms |
| 11 | `TauCeti.exists_proper_subspaces_large_cell` (`EssAbsSubspace.lean`, line 977) | the number of proper subspaces for each cell, for the solutions with `affLogH >= R_1(n)` and twisted height at most `Q^(-7/(8n))` | `C(n, r) = sum over p < n of [2^((n+1) b) + G_p^(b-1) m'_p s_p (1 + 8n^2)^r]`, `b = binom(n, p)`; the cut-off is `R_1(n) = 1024 n^6 4^n + 2n^3 + sum of q_p`, with `q_p >= (4/e_0)^(2^(m-1))`; at `n = 3`, `4/e_0 = 52224`, m is about `7.54 * 10^6`, C about `2^(7.5 * 10^6) 73^r`, and `log2 log2 R_1` about `7.5 * 10^6` | none: only `sum y_i = 1` and the condition on the division group | nothing found below (1,194 walked); one reading of its proof stops at files it did not have |
| 12 | the private lemmas `TauCeti.cover_fixed_p` (line 832), `TauCeti.cover_bucket` (line 749) and `TauCeti.lacunary_block_count_lt` (line 481) of the same file | counts: subspaces for each exterior degree and each box; the number k of lacunary heights in a box | `C_p = 2^((n+1) b) + G_p^(b-1) J_p`; `J_p = m'_p s_p (1 + 8n^2)^r`; `k < m'_p = b!(m - 1) + 1`; no bound on the first or the last height | none (the sum 1 only) | not walked; they reach the Roth index lemma, in a file not read |
| 13 | `TauCeti.ess_small_height_card_le` (`EssBounds.lean`, line 534) | the size of the cover for `symLogH <= R_0 = 2n^3` | `u^2 v (1 + 2R_0/delta)^(r+1) <= e^(3E_n/4)`, with `u = (n+1)!`, `v = u!`, `1/delta = 2nu(u+1)(1+uv)` | none | nothing found below (a numerical inequality) |
| 14 | `TauCeti.ess_medium_height_card_le` (line 632) | the size of the cover for `R_0 < symLogH <= 2n R_1` | `m_med (1 + 8n^2)^(r+1) <= e^(3E_n/4)`, `m_med = ceil(log2(2n R_1)) + 1` | none | nothing found below (a numerical inequality) |
| 15 | `TauCeti.ess_large_height_card_le` (line 883) | the number of cells times the count for each cell | `(1 + 32n^2)^(r+1) C(n, r+1) <= e^(3E_n/4)` | none | nothing found below (a numerical inequality) |
| 16 | `TauCeti.ess_combine_regime_bounds` (line 1085) and `TauCeti.ess_inductive_factor_le` (line 490) | the count, assembled from the three ranges | `(V_s + V_m + V_l) 2^(n-1) e^(2E_(n-1)) <= e^(E_n)`; `log 3 + (n-1) log 2 + 2E_(n-1) <= E_n/4` | none in the arithmetic; nondegeneracy is used inside each subspace | nothing found below |
| 17 | Evertse and Ferretti (2013), Theorem 3.1, in print; not among the Lean declarations read | the number of subspaces above the cut-off `max((H*)^(1/(3RD)), n^(n/eps))` | `10^9 2^(2n) n^14 eps^-3 log(3 eps^-1 RD) log(eps^-1 log(3RD))`, as one reading reports it; L13500 draws `e^(95r/2)` fast crossings from it | none | published; used by L13500; the formula was not checked against the print |
| 18 | Evertse (1984), Theorem 2, in print; not stated in the Lean files read | a size: `abs(sum x_i) >= C (max abs(x_i))^(1 - eps)` | not given: `C(eps, S, K, n)` is not specified, and there is no threshold in n and `eps` | every nonempty subsum is nonzero, the whole sum among them | published; on file; not effective |
| 19 | Evertse, Schlickewei and Schmidt (2002), Theorem 1.1, which L611 imports; in Lean `TauCeti.evertseSchlickeweiSchmidt_unitEquation_bound_aux` (`EssUnitProof.lean`, line 295) and the private `TauCeti.card_nondegenerate_finset_charZero_le` (line 279) | the number of nondegenerate solutions; no height and no place | `exp((6n)^(3n) (r+1))`; no primes; at `n = 2 rho + 1` with fixed ends, `r <= n`, it is `exp((2 rho + 2)(12 rho + 6)^(6 rho + 3))` | every nonempty subsum of the `a_i x_i` is nonzero | published and imported by L611 (tier 1); the Lean forms: nothing found below (1,284 and 1,283 walked); one reading of the proof stops at two files it did not have |
| 20 | Evertse and Győry (1988), Theorem 1, in the statement of L611 | the number of nondegenerate solutions | not given: `C_1(n, G)`, not explicit for `n > 2` | nondegenerate solutions only | published; on file in L611 |
| 21 | `TauCeti.exists_proper_subspaces_small_height` (`EssSmallHeight.lean`, line 948), the small range | the number of proper subspaces that hold the solutions with `symLogH <= R_0` | `D^2 Q (1 + 2 R_0/delta)^r`, `D = (n+1)!`, `Q = D!`, `delta = 1/(2 n D (D+1)(1 + D Q))`; used at `R_0 = 2 n^3` with the exponent `r + 1`; no primes | none | nothing found below (80 walked); the definitions were unfolded in one reading only |
| 22 | `TauCeti.symLogH_le_of_linearIndependent_ball` (`EssHeightRegimes.lean`, line 519) | the height of the centre of a ball that holds n independent solutions | `n^2 ln n + n^2 delta`; no rank and no primes | none; it asks for linear independence | nothing found below (47 walked) |
| 23 | the cover of the medium range: `TauCeti.exists_proper_subspaces_dyadic_shell` (`EssHeightRegimes.lean`, line 725) and `TauCeti.exists_proper_subspaces_medium_height` (line 779), with the inequality of row 14 | the number of proper subspaces for `2 n^3 < h_s <= 2 n R_1` | `(ceil(log2(2 n R_1)) + 1)(1 + 8 n^2)^(r+1)`, `R_1 = 1024 n^6 4^n + 2 n^3 + sum over p < n of L_p`; no primes | none | the inequality: nothing found below; the two cover statements: not walked |
| 24 | the cover of the large range: `TauCeti.exists_large_height_cells` (`EssLargeCells.lean`, line 313) and the statement of row 11, with the inequality of row 15 | the number of proper subspaces for `h_a >= R_1`, at twisted height at most `H^(-7/(8n))` | `(1 + 32 n^2)^(r+1) * sum over p < n of [2^((n+1) d) + g_p^(d-1) t_p j_p (1 + 8 n^2)^(r+1)]`, `d = binom(n, p)`; no primes | none | the inequality: nothing found below; `exists_large_height_cells`: not walked; one reading of the proof stops at the file of the Roth index lemma |
| 25 | `TauCeti.ess_combine_regime_bounds` (`EssBounds.lean`, line 1085), the induction inside a subspace | the number of solutions in each subspace, and the total | `(V_s + V_m + V_l) 2^(n-1) exp(2 (6(n-1))^(3(n-1)) (r+1)) <= exp((6n)^(3n) (r+1))`, with each `V <= exp((3/4)(6n)^(3n) (r+1))` | nondegeneracy of the two smaller equations, with k and `n - k` terms | nothing found below |
| 26 | the preprint of Evertse, Schlickewei and Schmidt, Corollaries 10.2 and 11.3, as one reading reports them | the number of subspaces: for the large solutions (`h_a > 4 n log n`) and for the small ones | `2^(2(n+9)^2) (8 n^2 + 2n)^(n+4+s)` and `2^n + q_0 (16 n^3 q_0)^s`, `q_0 = e^((4n)^(3n))`, s the rank; no primes | not recorded | published; read once, and not checked against the print for this table |
| 27 | Evertse and Ferretti (2013), Theorem 3.1, as L13500 uses it | the number of fast crossings; no height | not given: what was read has only `e^(95 r/2)`, r the span of the crossings, and not the number of subspaces in n | not recorded | published; L13500 (tier 0) imports it as published |
| 28 | L13493, the windows of route 24, counted by a quantitative Subspace theorem | the number of admissible windows with increasing hops: a frequency, which excludes no orbit | not given; it depends on the number of terms | not recorded | on file (tier 1); the route stopped |
| 29 | Evertse (1984), sums of S-units, as the pages on the cone clause and on two long gaps use it | a size of the sum; no count | not given; those pages report a threshold that is not uniform in the number of groups | no vanishing subsum | published |

## What the table shows

- **No row bounds a height or the length of a window.** The nearest
  statement is the count of rows 1 and 19, whose logarithm is
  `4 * 18^9 = 793,437,161,472` at one gap. One start with fixed ends
  supplies at most two lengths against it, as
  [[research/g2_divergence/growth_ceiling_l984/outside_counts|the page on outside counts reports]].
- **The quantitative Subspace theorem of the library gives no number of
  subspaces as a function of the number of terms** (row 6). Its statement
  opens with the existence of `t_0` and `B_0`, after n, s, D and `eps`
  are fixed. Row 8 states that `t_0` cannot be uniform in the number of
  places.
- **The proof of the count is three ranges of height, and each is a
  count of subspaces** (rows 11 to 16 and 21 to 25). The number of terms
  enters each of them. The small range costs
  `D^2 Q (1 + 2 R_0/delta)^(r+1)` subspaces with `D = (n+1)!` and
  `Q = D!`. The medium range costs `(1 + 8 n^2)^(r+1)` for each dyadic
  shell of heights up to `2 n R_1`. The large range costs
  `(1 + 32 n^2)^(r+1) C(n, r+1)`, at the exponent `-7/(8n)` of the twisted
  height. Each subspace then costs `2^(n-1) exp(2 (6(n-1))^(3(n-1)) (r+1))`
  by induction on n. One window supplies one vector.
- **The primes 2 and 3 change no constant.** No statement of the table
  takes a set of primes. For tuples of powers of 2 and 3 only the rank
  moves: 2 for two fixed tuples, at most `2 rho + 1` for fixed ends, `2n`
  for free coordinates.
- **Eleven periods of `1^d 0^g`.** Step 6 asks for the line at which a
  theorem with a hypothesis on subsums parts from this control. By the
  first reading, the vanishing subsum is in the equation with one term
  for each letter. In the equation of a window with fixed ends, which has
  `2 rho + 1` terms and for which the page on outside counts argues that
  no subsum vanishes, the control is one nondegenerate solution: at eleven
  periods of `1^41 0^24`, 715 letters, the equation has `n = 23` terms.
  So the count's hypothesis does not exclude it, and the count allows it.
  That reading was not checked against the page on outside counts when it
  was made.

## Standing

*Report.* The table is from the scan of 2026-12-06 that the library's
card describes. Two readings of the Lean files filled its rows. A later
pass set the rows against the Lean text that it had: the statement of
the count (row 19), the four numerical inequalities of `EssBounds.lean`
(rows 13 to 16 and 25) and the opening of the statement of row 6. They
bear out the shapes of the three ranges and the split of the exponent
into `3/4` and `1/4`. The cover statements, and the definitions behind
D, Q, `delta` and `R_1`, were read once.

For this page every Lean name, file and line in the table was checked
against the library's files at the commit, and the statements of rows 6
and 19 were read there. Nothing else was checked again, and no number
was computed again. The rows on theorems in print repeat what the pages
of the corpus say, or one reading's account of the print, as each row
says. No record is filed, and nothing on this page has a tier.

## What this page does not give

- **Not the reading that step 6 proposes.** The three theorems were not
  read in print for this table. A Lean statement of the count exists with
  the same constant as the import of L611; the page of L611 records it.
- **No accepted proof.** No statement of the library is taken as proved
  here. "Nothing found below" is the outcome of a walk over names, and
  nothing was built.
- **No bound for a window and no route.** The table records what the
  statements bound. It excludes no orbit and no window, and it is no step
  toward the gap floor.
