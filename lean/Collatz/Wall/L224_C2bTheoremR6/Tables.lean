/-
Collatz/Wall/L224_C2bTheoremR6/Tables.lean -- the executed data
layer at r = 3..6: witness tables (V-table upper bounds), empty-strip
sweeps, census witnesses and exact minima at r = 6, and the 13
non-word kill certificates.

PROVENANCE + SCOPE (vocabulary landing, no claim surface). Kernel
fragment of the card collatz/theory/wall/chains/L224_c2b_theorem_r6 -- the
card's executed objects, each certified by `decide +kernel` against
the reflection layer (sibling Reflection leaf; every literal below
is re-verified by the kernel at the point of use, so the tables
carry no external provenance):

* `witR3`..`witR6` + `vt_tbl_r3`..`vt_tbl_r6` -- the card's V-table
  UPPER BOUNDS: per-residue completing witnesses certifying
  `Vt(-1, r, m) <= V_max(r)` at every residue (V_max = 329, 2011,
  8807, 35957 for r = 3, 4, 5, 6). Card disclosure: these are the
  upper-bound HALF of the card's (V6) exact V-table; the attainment/
  exactness half (486/486 residues witnessed EXACTLY, prefix-cap-20
  gate) is prose/evidence only, NOT kernelized.
* `empty_3_4` .. `empty_6_9` -- all-walks-fail sweeps: the strip
  classes adjacent to the census are unrealized.
* `mu_le_*` (20) -- class witnesses: `muE <=` the census value.
* `mu_eq_6_*` (6) -- exact census minima at r = 6 (sweep lower
  bounds meet the witnesses).
* `kill_1675` / `kill_4513` (the r = 5 survivors) and the 11 r = 6
  window candidates `kill_4079` .. `kill_18781` -- the card's kill
  group: each candidate is rho of NO positive-letter word of its
  length, any class total, any sign (exhaustive
  increasing-exponent enumeration via `killB`).

No card clause is COMPLETED by this module alone: the census face
(B6) and window closures (X6) assemble these certificates in the
sibling Census leaf.
-/
import Collatz.Wall.L224_C2bTheoremR6.Closures

namespace Collatz

/-! ### Data layer: explicit literals, kernel-re-verified by `decide`
at every point of use -/

/-! #### Witness tables: `Vt (-1) r m ≤ Vmax r` at every residue -/
/-- The 18 completing witnesses at r = 3 (one per residue). -/
def witR3 : List (List ℕ) := [
  [2, 3, 13], [1, 5, 13], [1, 2, 17], [1, 1, 1], [3, 2, 17], [3, 1, 1],
  [5, 2, 17], [5, 1, 1], [2, 5, 1], [1, 7, 1], [2, 1, 7], [1, 3, 7],
  [4, 1, 7], [3, 3, 7], [6, 1, 7], [2, 2, 11], [1, 4, 11], [4, 2, 11]]

/-- The exact V-table bound at r = 3: `Vt ≤ V_max(3) = 329` at every
residue (kernel-checked witness table). -/
theorem vt_tbl_r3 : ∀ m < 2 * 3 ^ (3 - 1), Vt (-1) 3 m ≤ 329 :=
  Vt_le_of_chkWit (cpos := false) (tbl := witR3) rfl (by decide +kernel)

/-- The 54 completing witnesses at r = 4 (one per residue). -/
def witR4 : List (List ℕ) := [
  [3, 2, 2, 47], [3, 1, 4, 47], [2, 2, 3, 49], [1, 1, 2, 53], [1, 1, 1, 1], [3, 1, 2, 53],
  [3, 1, 1, 1], [5, 1, 2, 53], [5, 1, 1, 1], [2, 5, 1, 1], [1, 7, 1, 1], [2, 1, 7, 1],
  [1, 2, 4, 5], [2, 1, 3, 7], [1, 3, 3, 7], [4, 1, 3, 7], [3, 3, 3, 7], [6, 1, 3, 7],
  [2, 1, 4, 11], [1, 3, 4, 11], [4, 1, 4, 11], [2, 1, 5, 13], [2, 1, 2, 17], [1, 3, 2, 17],
  [4, 1, 2, 17], [2, 3, 1, 19], [1, 5, 1, 19], [1, 2, 5, 19], [1, 1, 7, 19], [1, 2, 1, 25],
  [1, 1, 3, 25], [3, 2, 1, 25], [3, 1, 3, 25], [5, 2, 1, 25], [5, 1, 3, 25], [2, 2, 2, 29],
  [1, 4, 2, 29], [1, 2, 3, 31], [1, 1, 5, 31], [3, 2, 3, 31], [3, 1, 5, 31], [2, 1, 1, 37],
  [1, 3, 1, 37], [4, 1, 1, 37], [3, 3, 1, 37], [1, 1, 8, 35], [2, 2, 5, 37], [1, 4, 5, 37],
  [2, 2, 1, 43], [1, 4, 1, 43], [4, 2, 1, 43], [2, 3, 3, 43], [1, 2, 2, 47], [1, 1, 4, 47]]

/-- The exact V-table bound at r = 4: `Vt ≤ V_max(4) = 2011` at every
residue (kernel-checked witness table). -/
theorem vt_tbl_r4 : ∀ m < 2 * 3 ^ (4 - 1), Vt (-1) 4 m ≤ 2011 :=
  Vt_le_of_chkWit (cpos := false) (tbl := witR4) rfl (by decide +kernel)

/-- The 162 completing witnesses at r = 5 (one per residue). -/
def witR5 : List (List ℕ) := [
  [2, 1, 2, 2, 155], [1, 3, 2, 2, 155], [4, 1, 2, 2, 155], [2, 3, 1, 4, 155], [1, 1, 1, 2, 161], [1, 1, 1, 1, 1],
  [3, 1, 1, 2, 161], [3, 1, 1, 1, 1], [5, 1, 1, 2, 161], [5, 1, 1, 1, 1], [2, 5, 1, 1, 1], [1, 7, 1, 1, 1],
  [2, 1, 7, 1, 1], [1, 2, 4, 5, 1], [1, 2, 1, 3, 7], [1, 1, 3, 3, 7], [3, 2, 1, 3, 7], [3, 1, 3, 3, 7],
  [5, 2, 1, 3, 7], [5, 1, 3, 3, 7], [2, 2, 1, 4, 11], [1, 4, 1, 4, 11], [4, 2, 1, 4, 11], [2, 2, 1, 5, 13],
  [1, 4, 1, 5, 13], [2, 1, 3, 2, 17], [1, 3, 3, 2, 17], [4, 1, 3, 2, 17], [2, 1, 5, 1, 19], [2, 1, 2, 5, 19],
  [1, 3, 2, 5, 19], [2, 1, 2, 1, 25], [1, 3, 2, 1, 25], [4, 1, 2, 1, 25], [2, 3, 1, 3, 25], [1, 5, 1, 3, 25],
  [1, 2, 5, 3, 25], [1, 1, 7, 3, 25], [2, 1, 4, 2, 29], [2, 1, 2, 3, 31], [1, 3, 2, 3, 31], [4, 1, 2, 3, 31],
  [1, 2, 1, 1, 37], [1, 1, 3, 1, 37], [3, 2, 1, 1, 37], [3, 1, 3, 1, 37], [2, 1, 2, 6, 35], [5, 1, 3, 1, 37],
  [2, 2, 2, 5, 37], [1, 4, 2, 5, 37], [1, 2, 2, 4, 41], [2, 1, 4, 1, 43], [1, 3, 4, 1, 43], [4, 1, 4, 1, 43],
  [2, 1, 5, 3, 43], [2, 1, 1, 4, 47], [1, 3, 1, 4, 47], [1, 2, 2, 3, 49], [1, 1, 4, 3, 49], [3, 2, 2, 3, 49],
  [2, 1, 1, 1, 55], [1, 3, 1, 1, 55], [4, 1, 1, 1, 55], [3, 3, 1, 1, 55], [1, 1, 7, 2, 53], [2, 2, 5, 1, 55],
  [1, 4, 5, 1, 55], [2, 2, 1, 7, 55], [1, 4, 1, 7, 55], [1, 2, 4, 1, 61], [2, 1, 3, 3, 61], [1, 3, 3, 3, 61],
  [4, 1, 3, 3, 61], [3, 3, 3, 3, 61], [1, 2, 4, 2, 65], [2, 1, 3, 4, 65], [1, 2, 1, 5, 67], [1, 2, 1, 2, 71],
  [1, 1, 3, 2, 71], [3, 2, 1, 2, 71], [3, 1, 3, 2, 71], [2, 2, 3, 1, 73], [1, 1, 2, 5, 73], [1, 1, 1, 7, 73],
  [1, 1, 2, 1, 79], [1, 1, 1, 3, 79], [3, 1, 2, 1, 79], [3, 1, 1, 3, 79], [1, 1, 3, 6, 77], [5, 1, 1, 3, 79],
  [2, 5, 1, 3, 79], [2, 2, 2, 2, 83], [1, 1, 2, 3, 85], [1, 1, 1, 5, 85], [3, 1, 2, 3, 85], [3, 1, 1, 5, 85],
  [5, 1, 2, 3, 85], [1, 2, 3, 2, 89], [2, 1, 3, 1, 91], [1, 3, 3, 1, 91], [4, 1, 3, 1, 91], [3, 3, 3, 1, 91],
  [6, 1, 3, 1, 91], [1, 2, 2, 1, 97], [1, 1, 4, 1, 97], [3, 2, 2, 1, 97], [3, 1, 4, 1, 97], [1, 1, 2, 2, 101],
  [1, 1, 1, 4, 101], [3, 1, 2, 2, 101], [3, 1, 1, 4, 101], [5, 1, 2, 2, 101], [2, 2, 2, 3, 103], [2, 1, 1, 2, 107],
  [1, 3, 1, 2, 107], [4, 1, 1, 2, 107], [2, 3, 1, 1, 109], [1, 5, 1, 1, 109], [1, 2, 5, 1, 109], [1, 1, 7, 1, 109],
  [1, 2, 1, 7, 109], [1, 1, 2, 4, 113], [1, 1, 1, 6, 113], [2, 2, 1, 3, 115], [1, 4, 1, 3, 115], [4, 2, 1, 3, 115],
  [2, 3, 3, 3, 115], [1, 2, 1, 4, 119], [1, 1, 3, 4, 119], [3, 2, 1, 4, 119], [3, 1, 3, 4, 119], [1, 2, 4, 3, 121],
  [2, 2, 1, 2, 125], [1, 4, 1, 2, 125], [1, 2, 3, 1, 127], [1, 1, 5, 1, 127], [3, 2, 3, 1, 127], [3, 1, 5, 1, 127],
  [2, 1, 1, 7, 127], [1, 3, 1, 7, 127], [2, 1, 1, 3, 133], [1, 3, 1, 3, 133], [4, 1, 1, 3, 133], [3, 3, 1, 3, 133],
  [1, 2, 2, 2, 137], [1, 1, 4, 2, 137], [3, 2, 2, 2, 137], [3, 1, 4, 2, 137], [2, 1, 1, 5, 139], [1, 3, 1, 5, 139],
  [4, 1, 1, 5, 139], [2, 2, 1, 1, 145], [1, 4, 1, 1, 145], [1, 1, 2, 6, 143], [2, 3, 3, 1, 145], [1, 2, 2, 5, 145],
  [1, 1, 4, 5, 145], [3, 2, 2, 5, 145], [2, 2, 2, 1, 151], [1, 4, 2, 1, 151], [1, 2, 3, 3, 151], [1, 1, 5, 3, 151]]

/-- The exact V-table bound at r = 5: `Vt ≤ V_max(5) = 8807` at every
residue (kernel-checked witness table). -/
theorem vt_tbl_r5 : ∀ m < 2 * 3 ^ (5 - 1), Vt (-1) 5 m ≤ 8807 :=
  Vt_le_of_chkWit (cpos := false) (tbl := witR5) rfl (by decide +kernel)

/-- The 486 completing witnesses at r = 6 (one per residue). -/
def witR6 : List (List ℕ) := [
  [3, 1, 4, 2, 1, 475], [2, 1, 1, 5, 3, 475], [2, 2, 1, 2, 2, 479], [1, 4, 1, 2, 2, 479], [1, 2, 3, 1, 4, 479], [1, 1, 1, 1, 2, 485],
  [1, 1, 1, 1, 1, 1], [3, 1, 1, 1, 2, 485], [3, 1, 1, 1, 1, 1], [5, 1, 1, 1, 2, 485], [5, 1, 1, 1, 1, 1], [2, 5, 1, 1, 1, 1],
  [1, 7, 1, 1, 1, 1], [2, 1, 7, 1, 1, 1], [1, 2, 4, 5, 1, 1], [1, 2, 1, 3, 7, 1], [2, 2, 1, 2, 4, 5], [2, 1, 1, 3, 3, 7],
  [1, 3, 1, 3, 3, 7], [4, 1, 1, 3, 3, 7], [3, 3, 1, 3, 3, 7], [1, 2, 2, 2, 7, 7], [2, 2, 2, 1, 4, 11], [1, 4, 2, 1, 4, 11],
  [1, 2, 3, 3, 4, 11], [1, 2, 2, 4, 3, 13], [2, 1, 4, 1, 5, 13], [1, 2, 4, 1, 2, 17], [2, 1, 3, 3, 2, 17], [1, 2, 1, 5, 1, 19],
  [1, 2, 1, 2, 5, 19], [1, 1, 3, 2, 5, 19], [1, 2, 1, 2, 1, 25], [1, 1, 3, 2, 1, 25], [3, 2, 1, 2, 1, 25], [3, 1, 3, 2, 1, 25],
  [2, 2, 3, 1, 3, 25], [1, 1, 2, 5, 3, 25], [1, 1, 1, 7, 3, 25], [1, 2, 1, 4, 2, 29], [1, 2, 1, 2, 3, 31], [1, 1, 3, 2, 3, 31],
  [3, 2, 1, 2, 3, 31], [1, 1, 2, 1, 1, 37], [1, 1, 1, 3, 1, 37], [3, 1, 2, 1, 1, 37], [3, 1, 1, 3, 1, 37], [1, 2, 1, 2, 6, 35],
  [1, 1, 3, 2, 6, 35], [2, 5, 1, 3, 1, 37], [2, 2, 2, 2, 5, 37], [1, 1, 2, 3, 7, 37], [1, 2, 1, 4, 1, 43], [1, 1, 3, 4, 1, 43],
  [3, 2, 1, 4, 1, 43], [3, 1, 3, 4, 1, 43], [1, 2, 1, 1, 4, 47], [1, 1, 3, 1, 4, 47], [3, 2, 1, 1, 4, 47], [3, 1, 3, 1, 4, 47],
  [2, 1, 1, 4, 3, 49], [1, 2, 1, 1, 1, 55], [1, 1, 3, 1, 1, 55], [3, 2, 1, 1, 1, 55], [3, 1, 3, 1, 1, 55], [2, 1, 2, 5, 2, 53],
  [5, 1, 3, 1, 1, 55], [2, 2, 2, 5, 1, 55], [1, 4, 2, 5, 1, 55], [1, 2, 2, 4, 5, 55], [1, 1, 2, 4, 1, 61], [1, 1, 1, 6, 1, 61],
  [2, 2, 1, 3, 3, 61], [1, 4, 1, 3, 3, 61], [4, 2, 1, 3, 3, 61], [2, 3, 3, 3, 3, 61], [1, 2, 1, 4, 7, 61], [1, 2, 4, 1, 4, 65],
  [1, 1, 2, 1, 2, 71], [1, 1, 1, 3, 2, 71], [3, 1, 2, 1, 2, 71], [3, 1, 1, 3, 2, 71], [5, 1, 2, 1, 2, 71], [2, 2, 2, 3, 1, 73],
  [2, 1, 1, 2, 5, 73], [1, 3, 1, 2, 5, 73], [4, 1, 1, 2, 5, 73], [2, 1, 1, 1, 3, 79], [1, 3, 1, 1, 3, 79], [4, 1, 1, 1, 3, 79],
  [3, 3, 1, 1, 3, 79], [1, 1, 7, 2, 1, 79], [2, 2, 5, 1, 3, 79], [1, 1, 1, 2, 3, 85], [1, 1, 1, 1, 5, 85], [3, 1, 1, 2, 3, 85],
  [3, 1, 1, 1, 5, 85], [5, 1, 1, 2, 3, 85], [1, 1, 2, 3, 2, 89], [1, 1, 1, 5, 2, 89], [2, 2, 1, 3, 1, 91], [1, 4, 1, 3, 1, 91],
  [4, 2, 1, 3, 1, 91], [2, 3, 3, 3, 1, 91], [1, 1, 2, 2, 1, 97], [1, 1, 1, 4, 1, 97], [3, 1, 2, 2, 1, 97], [3, 1, 1, 4, 1, 97],
  [1, 1, 3, 4, 4, 95], [2, 1, 1, 2, 2, 101], [1, 3, 1, 2, 2, 101], [4, 1, 1, 2, 2, 101], [2, 3, 1, 1, 4, 101], [1, 2, 2, 2, 3, 103],
  [1, 2, 1, 1, 2, 107], [1, 1, 3, 1, 2, 107], [3, 2, 1, 1, 2, 107], [3, 1, 3, 1, 2, 107], [2, 2, 3, 1, 1, 109], [1, 1, 2, 5, 1, 109],
  [1, 1, 1, 7, 1, 109], [1, 1, 2, 1, 7, 109], [1, 1, 1, 3, 7, 109], [3, 1, 2, 1, 7, 109], [1, 2, 2, 1, 3, 115], [1, 1, 4, 1, 3, 115],
  [3, 2, 2, 1, 3, 115], [3, 1, 4, 1, 3, 115], [1, 1, 2, 2, 7, 115], [1, 1, 1, 4, 7, 115], [2, 1, 1, 3, 4, 119], [1, 3, 1, 3, 4, 119],
  [4, 1, 1, 3, 4, 119], [1, 2, 2, 1, 2, 125], [1, 1, 4, 1, 2, 125], [3, 2, 2, 1, 2, 125], [3, 1, 4, 1, 2, 125], [2, 1, 1, 5, 1, 127],
  [1, 3, 1, 5, 1, 127], [4, 1, 1, 5, 1, 127], [2, 2, 1, 1, 7, 127], [1, 2, 1, 1, 3, 133], [1, 1, 3, 1, 3, 133], [3, 2, 1, 1, 3, 133],
  [3, 1, 3, 1, 3, 133], [1, 1, 2, 2, 2, 137], [1, 1, 1, 4, 2, 137], [3, 1, 2, 2, 2, 137], [3, 1, 1, 4, 2, 137], [5, 1, 2, 2, 2, 137],
  [1, 2, 3, 2, 3, 139], [2, 1, 3, 1, 5, 139], [1, 3, 3, 1, 5, 139], [2, 2, 2, 1, 1, 145], [1, 4, 2, 1, 1, 145], [1, 2, 3, 3, 1, 145],
  [1, 1, 5, 3, 1, 145], [2, 1, 2, 2, 5, 145], [1, 3, 2, 2, 5, 145], [4, 1, 2, 2, 5, 145], [2, 2, 2, 2, 1, 151], [1, 1, 2, 3, 3, 151],
  [1, 1, 1, 5, 3, 151], [3, 1, 2, 3, 3, 151], [3, 1, 1, 5, 3, 151], [2, 1, 3, 2, 2, 155], [1, 3, 3, 2, 2, 155], [4, 1, 3, 2, 2, 155],
  [2, 1, 1, 1, 2, 161], [1, 3, 1, 1, 2, 161], [4, 1, 1, 1, 2, 161], [2, 3, 1, 1, 1, 163], [1, 5, 1, 1, 1, 163], [1, 2, 5, 1, 1, 163],
  [1, 1, 7, 1, 1, 163], [1, 2, 1, 7, 1, 163], [1, 1, 2, 4, 5, 163], [1, 1, 2, 1, 3, 169], [1, 1, 1, 3, 3, 169], [3, 1, 2, 1, 3, 169],
  [3, 1, 1, 3, 3, 169], [1, 1, 3, 6, 1, 169], [5, 1, 1, 3, 3, 169], [2, 5, 1, 3, 3, 169], [1, 2, 2, 4, 2, 173], [2, 1, 4, 1, 4, 173],
  [1, 3, 4, 1, 4, 173], [2, 2, 2, 1, 5, 175], [1, 4, 2, 1, 5, 175], [2, 2, 1, 3, 2, 179], [1, 4, 1, 3, 2, 179], [4, 2, 1, 3, 2, 179],
  [2, 2, 1, 5, 1, 181], [1, 4, 1, 5, 1, 181], [2, 1, 3, 2, 5, 181], [1, 3, 3, 2, 5, 181], [2, 1, 3, 2, 1, 187], [1, 3, 3, 2, 1, 187],
  [4, 1, 3, 2, 1, 187], [2, 1, 5, 1, 3, 187], [2, 1, 2, 5, 3, 187], [1, 3, 2, 5, 3, 187], [2, 2, 1, 4, 2, 191], [1, 4, 1, 4, 2, 191],
  [2, 1, 3, 2, 3, 193], [1, 3, 3, 2, 3, 193], [2, 1, 2, 1, 1, 199], [1, 3, 2, 1, 1, 199], [4, 1, 2, 1, 1, 199], [2, 3, 1, 3, 1, 199],
  [1, 5, 1, 3, 1, 199], [1, 2, 5, 3, 1, 199], [1, 1, 7, 3, 1, 199], [2, 1, 4, 2, 5, 199], [2, 1, 2, 3, 7, 199], [1, 2, 4, 2, 1, 205],
  [2, 1, 3, 4, 1, 205], [1, 2, 1, 5, 3, 205], [1, 2, 1, 2, 7, 205], [1, 2, 3, 2, 2, 209], [2, 1, 3, 1, 4, 209], [2, 1, 2, 2, 3, 211],
  [1, 3, 2, 2, 3, 211], [4, 1, 2, 2, 3, 211], [2, 2, 1, 1, 1, 217], [1, 4, 1, 1, 1, 217], [1, 1, 2, 5, 2, 215], [2, 3, 3, 1, 1, 217],
  [1, 2, 2, 5, 1, 217], [1, 1, 4, 5, 1, 217], [3, 2, 2, 5, 1, 217], [2, 2, 2, 1, 7, 217], [1, 4, 2, 1, 7, 217], [2, 2, 1, 1, 6, 221],
  [1, 2, 4, 1, 3, 223], [2, 1, 3, 3, 3, 223], [1, 3, 3, 3, 3, 223], [1, 1, 2, 4, 2, 227], [1, 1, 1, 6, 2, 227], [1, 1, 2, 1, 5, 229],
  [1, 1, 1, 3, 5, 229], [3, 1, 2, 1, 5, 229], [2, 1, 1, 3, 2, 233], [1, 3, 1, 3, 2, 233], [1, 2, 2, 3, 1, 235], [1, 1, 4, 3, 1, 235],
  [3, 2, 2, 3, 1, 235], [1, 1, 1, 2, 1, 241], [1, 1, 1, 1, 3, 241], [3, 1, 1, 2, 1, 241], [3, 1, 1, 1, 3, 241], [2, 1, 2, 1, 6, 239],
  [5, 1, 1, 1, 3, 241], [2, 5, 1, 1, 3, 241], [1, 7, 1, 1, 3, 241], [2, 2, 2, 2, 2, 245], [2, 1, 1, 2, 3, 247], [1, 3, 1, 2, 3, 247],
  [4, 1, 1, 2, 3, 247], [2, 3, 1, 1, 5, 247], [1, 5, 1, 1, 5, 247], [1, 2, 5, 1, 5, 247], [1, 2, 4, 1, 1, 253], [2, 1, 3, 3, 1, 253],
  [1, 3, 3, 3, 1, 253], [4, 1, 3, 3, 1, 253], [3, 3, 3, 3, 1, 253], [1, 2, 4, 2, 5, 253], [2, 1, 1, 4, 1, 259], [1, 3, 1, 4, 1, 259],
  [1, 1, 1, 2, 2, 263], [1, 1, 1, 1, 4, 263], [3, 1, 1, 2, 2, 263], [3, 1, 1, 1, 4, 263], [5, 1, 1, 2, 2, 263], [5, 1, 1, 1, 4, 263],
  [2, 2, 2, 2, 3, 265], [1, 1, 2, 3, 5, 265], [2, 1, 3, 1, 2, 269], [1, 3, 3, 1, 2, 269], [4, 1, 3, 1, 2, 269], [2, 1, 5, 1, 1, 271],
  [2, 1, 2, 5, 1, 271], [1, 3, 2, 5, 1, 271], [2, 1, 2, 1, 7, 271], [2, 1, 1, 2, 4, 275], [1, 3, 1, 2, 4, 275], [1, 2, 2, 4, 1, 277],
  [2, 1, 4, 1, 3, 277], [1, 3, 4, 1, 3, 277], [4, 1, 4, 1, 3, 277], [2, 1, 2, 1, 4, 281], [1, 3, 2, 1, 4, 281], [4, 1, 2, 1, 4, 281],
  [2, 3, 1, 3, 4, 281], [1, 2, 1, 3, 5, 283], [2, 2, 2, 1, 2, 287], [1, 1, 2, 3, 1, 289], [1, 1, 1, 5, 1, 289], [3, 1, 2, 3, 1, 289],
  [3, 1, 1, 5, 1, 289], [5, 1, 2, 3, 1, 289], [1, 2, 3, 2, 5, 289], [2, 1, 3, 1, 7, 289], [2, 2, 1, 1, 3, 295], [1, 4, 1, 1, 3, 295],
  [1, 1, 2, 6, 1, 295], [2, 3, 3, 1, 3, 295], [2, 1, 2, 2, 2, 299], [1, 3, 2, 2, 2, 299], [4, 1, 2, 2, 2, 299], [1, 2, 1, 1, 5, 301],
  [1, 1, 3, 1, 5, 301], [3, 2, 1, 1, 5, 301], [1, 2, 2, 1, 1, 307], [1, 1, 4, 1, 1, 307], [1, 1, 1, 2, 6, 305], [1, 1, 1, 1, 8, 305],
  [1, 1, 2, 2, 5, 307], [1, 1, 1, 4, 5, 307], [3, 1, 2, 2, 5, 307], [3, 1, 1, 4, 5, 307], [1, 2, 2, 2, 4, 311], [2, 1, 4, 2, 1, 313],
  [2, 1, 2, 3, 3, 313], [1, 2, 1, 2, 2, 317], [1, 1, 3, 2, 2, 317], [3, 2, 1, 2, 2, 317], [3, 1, 3, 2, 2, 317], [2, 2, 3, 1, 4, 317],
  [1, 1, 2, 5, 4, 317], [2, 1, 1, 1, 1, 325], [1, 3, 1, 1, 1, 325], [4, 1, 1, 1, 1, 325], [3, 3, 1, 1, 1, 325], [1, 1, 7, 1, 2, 323],
  [2, 2, 5, 1, 1, 325], [1, 1, 2, 4, 6, 323], [2, 2, 1, 7, 1, 325], [1, 2, 1, 2, 4, 329], [2, 1, 2, 1, 3, 331], [1, 3, 2, 1, 3, 331],
  [4, 1, 2, 1, 3, 331], [2, 3, 1, 3, 3, 331], [1, 5, 1, 3, 3, 331], [1, 2, 2, 1, 4, 335], [1, 1, 4, 1, 4, 335], [3, 2, 2, 1, 4, 335],
  [1, 2, 2, 1, 5, 337], [1, 1, 4, 1, 5, 337], [1, 2, 1, 3, 2, 341], [1, 1, 3, 3, 2, 341], [3, 2, 1, 3, 2, 341], [3, 1, 3, 3, 2, 341],
  [1, 2, 4, 3, 1, 343], [2, 2, 1, 2, 5, 343], [1, 4, 1, 2, 5, 343], [2, 2, 1, 2, 1, 349], [1, 4, 1, 2, 1, 349], [1, 2, 3, 1, 3, 349],
  [1, 1, 5, 1, 3, 349], [3, 2, 3, 1, 3, 349], [3, 1, 5, 1, 3, 349], [2, 1, 1, 7, 3, 349], [1, 2, 4, 2, 2, 353], [2, 2, 1, 2, 3, 355],
  [1, 4, 1, 2, 3, 355], [1, 2, 3, 1, 5, 355], [1, 1, 5, 1, 5, 355], [2, 1, 1, 3, 1, 361], [1, 3, 1, 3, 1, 361], [4, 1, 1, 3, 1, 361],
  [3, 3, 1, 3, 1, 361], [1, 2, 2, 2, 5, 361], [1, 1, 4, 2, 5, 361], [1, 1, 2, 2, 4, 365], [1, 1, 1, 4, 4, 365], [2, 2, 1, 4, 1, 367],
  [1, 4, 1, 4, 1, 367], [4, 2, 1, 4, 1, 367], [2, 2, 1, 5, 3, 367], [2, 2, 1, 1, 4, 371], [1, 1, 2, 2, 3, 373], [1, 1, 1, 4, 3, 373],
  [3, 1, 2, 2, 3, 373], [3, 1, 1, 4, 3, 373], [1, 2, 3, 1, 2, 377], [2, 1, 3, 1, 1, 379], [1, 3, 3, 1, 1, 379], [4, 1, 3, 1, 1, 379],
  [3, 3, 3, 1, 1, 379], [6, 1, 3, 1, 1, 379], [1, 2, 2, 1, 7, 379], [1, 1, 4, 1, 7, 379], [1, 2, 1, 1, 6, 383], [1, 2, 1, 3, 3, 385],
  [1, 1, 3, 3, 3, 385], [3, 2, 1, 3, 3, 385], [3, 1, 3, 3, 3, 385], [5, 2, 1, 3, 3, 385], [1, 2, 1, 3, 4, 389], [1, 1, 3, 3, 4, 389],
  [2, 1, 2, 1, 5, 391], [2, 1, 2, 1, 2, 395], [1, 3, 2, 1, 2, 395], [4, 1, 2, 1, 2, 395], [2, 3, 1, 3, 2, 395], [1, 1, 1, 2, 5, 397],
  [1, 1, 1, 1, 7, 397], [3, 1, 1, 2, 5, 397], [2, 1, 1, 2, 1, 403], [1, 3, 1, 2, 1, 403], [1, 1, 2, 1, 6, 401], [2, 3, 1, 1, 3, 403],
  [1, 5, 1, 1, 3, 403], [1, 2, 5, 1, 3, 403], [1, 2, 2, 2, 2, 407], [1, 1, 4, 2, 2, 407], [3, 2, 2, 2, 2, 407], [2, 1, 1, 1, 5, 409],
  [1, 3, 1, 1, 5, 409], [4, 1, 1, 1, 5, 409], [3, 3, 1, 1, 5, 409], [1, 2, 1, 3, 1, 415], [1, 1, 3, 3, 1, 415], [3, 2, 1, 3, 1, 415],
  [3, 1, 3, 3, 1, 415], [1, 1, 3, 1, 8, 413], [5, 1, 3, 3, 1, 415], [2, 1, 2, 2, 1, 421], [1, 3, 2, 2, 1, 421], [4, 1, 2, 2, 1, 421],
  [2, 3, 1, 4, 1, 421], [1, 1, 1, 2, 7, 421], [2, 1, 1, 1, 4, 425], [1, 3, 1, 1, 4, 425], [4, 1, 1, 1, 4, 425], [3, 3, 1, 1, 4, 425],
  [1, 1, 7, 2, 2, 425], [2, 2, 1, 1, 2, 431], [1, 4, 1, 1, 2, 431], [1, 2, 3, 1, 1, 433], [1, 1, 5, 1, 1, 433], [3, 2, 3, 1, 1, 433],
  [3, 1, 5, 1, 1, 433], [2, 1, 1, 7, 1, 433], [1, 1, 1, 2, 4, 437], [1, 1, 1, 1, 6, 437], [3, 1, 1, 2, 4, 437], [2, 2, 2, 1, 3, 439],
  [1, 4, 2, 1, 3, 439], [1, 2, 3, 3, 3, 439], [1, 1, 2, 1, 4, 443], [1, 1, 1, 3, 4, 443], [3, 1, 2, 1, 4, 443], [3, 1, 1, 3, 4, 443],
  [1, 1, 2, 4, 3, 445], [1, 1, 1, 6, 3, 445], [2, 2, 1, 3, 5, 445], [2, 1, 4, 1, 2, 449], [2, 1, 2, 3, 1, 451], [1, 3, 2, 3, 1, 451],
  [4, 1, 2, 3, 1, 451], [1, 2, 1, 1, 7, 451], [1, 1, 3, 1, 7, 451], [3, 2, 1, 1, 7, 451], [1, 2, 3, 2, 1, 457], [2, 1, 3, 1, 3, 457],
  [1, 3, 3, 1, 3, 457], [4, 1, 3, 1, 3, 457], [3, 3, 3, 1, 3, 457], [2, 1, 1, 4, 2, 461], [1, 3, 1, 4, 2, 461], [1, 2, 2, 3, 4, 461],
  [2, 2, 1, 1, 5, 463], [1, 4, 1, 1, 5, 463], [1, 1, 2, 6, 3, 463], [1, 2, 2, 3, 2, 467], [2, 1, 4, 1, 1, 469], [1, 3, 4, 1, 1, 469],
  [2, 1, 1, 1, 8, 467], [2, 1, 5, 3, 1, 469], [2, 1, 1, 4, 5, 469], [1, 2, 2, 2, 1, 475], [1, 1, 4, 2, 1, 475], [3, 2, 2, 2, 1, 475]]

/-- The exact V-table bound at r = 6: `Vt ≤ V_max(6) = 35957` at every
residue -- the row's "exact V-table 486/486" face (kernel-checked
witness table). -/
theorem vt_tbl_r6 : ∀ m < 2 * 3 ^ (6 - 1), Vt (-1) 6 m ≤ 35957 :=
  Vt_le_of_chkWit (cpos := false) (tbl := witR6) rfl (by decide +kernel)

/-! #### Empty strip classes (all-walks-fail sweeps) -/
/-- Class (3,4) at c = -1 is empty (exhaustive sweep). -/
theorem empty_3_4 : ¬ RealizedClass (-1) 3 4 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (3,6) at c = -1 is empty (exhaustive sweep). -/
theorem empty_3_6 : ¬ RealizedClass (-1) 3 6 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (4,5) at c = -1 is empty (exhaustive sweep). -/
theorem empty_4_5 : ¬ RealizedClass (-1) 4 5 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (4,7) at c = -1 is empty (exhaustive sweep). -/
theorem empty_4_7 : ¬ RealizedClass (-1) 4 7 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (5,6) at c = -1 is empty (exhaustive sweep). -/
theorem empty_5_6 : ¬ RealizedClass (-1) 5 6 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (5,8) at c = -1 is empty (exhaustive sweep). -/
theorem empty_5_8 : ¬ RealizedClass (-1) 5 8 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (6,7) at c = -1 is empty (exhaustive sweep). -/
theorem empty_6_7 : ¬ RealizedClass (-1) 6 7 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)
/-- Class (6,9) at c = -1 is empty (exhaustive sweep). -/
theorem empty_6_9 : ¬ RealizedClass (-1) 6 9 :=
  not_realizedClass_of_sweep (cpos := false) rfl (by decide +kernel)

/-! #### Class witnesses: `muE ≤` the census value -/
/-- Census witness: `mu_-(3,5) ≤ 49`, via the walk-verified
word `[3, 1, 1]`. -/
theorem mu_le_3_5 : muE (-1) 3 5 ≤ 49 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([3, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [3, 1, 1] = 49 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(3,7) ≤ 169`, via the walk-verified
word `[5, 1, 1]`. -/
theorem mu_le_3_7 : muE (-1) 3 7 ≤ 169 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([5, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [5, 1, 1] = 169 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(3,8) ≤ 149`, via the walk-verified
word `[2, 5, 1]`. -/
theorem mu_le_3_8 : muE (-1) 3 8 ≤ 149 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 5, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 5, 1] = 149 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(4,6) ≤ 179`, via the walk-verified
word `[3, 1, 1, 1]`. -/
theorem mu_le_4_6 : muE (-1) 4 6 ≤ 179 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([3, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [3, 1, 1, 1] = 179 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(4,8) ≤ 635`, via the walk-verified
word `[5, 1, 1, 1]`. -/
theorem mu_le_4_8 : muE (-1) 4 8 ≤ 635 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([5, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [5, 1, 1, 1] = 635 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(4,9) ≤ 703`, via the walk-verified
word `[2, 5, 1, 1]`. -/
theorem mu_le_4_9 : muE (-1) 4 9 ≤ 703 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 5, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 5, 1, 1] = 703 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(4,10) ≤ 1325`, via the walk-verified
word `[1, 7, 1, 1]`. -/
theorem mu_le_4_10 : muE (-1) 4 10 ≤ 1325 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 7, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 7, 1, 1] = 1325 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,7) ≤ 601`, via the walk-verified
word `[3, 1, 1, 1, 1]`. -/
theorem mu_le_5_7 : muE (-1) 5 7 ≤ 601 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([3, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [3, 1, 1, 1, 1] = 601 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,9) ≤ 2161`, via the walk-verified
word `[5, 1, 1, 1, 1]`. -/
theorem mu_le_5_9 : muE (-1) 5 9 ≤ 2161 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([5, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [5, 1, 1, 1, 1] = 2161 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,10) ≤ 2621`, via the walk-verified
word `[2, 5, 1, 1, 1]`. -/
theorem mu_le_5_10 : muE (-1) 5 10 ≤ 2621 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 5, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 5, 1, 1, 1] = 2621 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,11) ≤ 4999`, via the walk-verified
word `[1, 7, 1, 1, 1]`. -/
theorem mu_le_5_11 : muE (-1) 5 11 ≤ 4999 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 7, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 7, 1, 1, 1] = 4999 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,12) ≤ 5381`, via the walk-verified
word `[2, 1, 7, 1, 1]`. -/
theorem mu_le_5_12 : muE (-1) 5 12 ≤ 5381 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 1, 7, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 1, 7, 1, 1] = 5381 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(5,13) ≤ 4687`, via the walk-verified
word `[1, 2, 4, 5, 1]`. -/
theorem mu_le_5_13 : muE (-1) 5 13 ≤ 4687 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 2, 4, 5, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 2, 4, 5, 1] = 4687 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,6) ≤ 665`, via the walk-verified
word `[1, 1, 1, 1, 1, 1]`. -/
theorem mu_le_6_6 : muE (-1) 6 6 ≤ 665 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 1, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 1, 1, 1, 1, 1] = 665 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,8) ≤ 1931`, via the walk-verified
word `[3, 1, 1, 1, 1, 1]`. -/
theorem mu_le_6_8 : muE (-1) 6 8 ≤ 1931 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([3, 1, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [3, 1, 1, 1, 1, 1] = 1931 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,10) ≤ 6995`, via the walk-verified
word `[5, 1, 1, 1, 1, 1]`. -/
theorem mu_le_6_10 : muE (-1) 6 10 ≤ 6995 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([5, 1, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [5, 1, 1, 1, 1, 1] = 6995 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,11) ≤ 8887`, via the walk-verified
word `[2, 5, 1, 1, 1, 1]`. -/
theorem mu_le_6_11 : muE (-1) 6 11 ≤ 8887 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 5, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 5, 1, 1, 1, 1] = 8887 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,12) ≤ 17045`, via the walk-verified
word `[1, 7, 1, 1, 1, 1]`. -/
theorem mu_le_6_12 : muE (-1) 6 12 ≤ 17045 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 7, 1, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 7, 1, 1, 1, 1] = 17045 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,13) ≤ 20239`, via the walk-verified
word `[2, 1, 7, 1, 1, 1]`. -/
theorem mu_le_6_13 : muE (-1) 6 13 ≤ 20239 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([2, 1, 7, 1, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [2, 1, 7, 1, 1, 1] = 20239 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,14) ≤ 22253`, via the walk-verified
word `[1, 2, 4, 5, 1, 1]`. -/
theorem mu_le_6_14 : muE (-1) 6 14 ≤ 22253 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 2, 4, 5, 1, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 2, 4, 5, 1, 1] = 22253 := by decide +kernel
  rw [hrho] at h
  exact h

/-- Census witness: `mu_-(6,15) ≤ 17533`, via the walk-verified
word `[1, 2, 1, 3, 7, 1]`. -/
theorem mu_le_6_15 : muE (-1) 6 15 ≤ 17533 := by
  have h := muE_le_of_walkV (cpos := false) rfl ([1, 2, 1, 3, 7, 1] : List ℕ)
    (by decide) (by decide +kernel) rfl rfl
  have hrho : rhoL [1, 2, 1, 3, 7, 1] = 17533 := by decide +kernel
  rw [hrho] at h
  exact h

/-! #### Exact census minima at r = 6 (sweep lower bounds) -/
/-- Exact census minimum: `mu_-(6,6) = 665` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_6 : muE (-1) 6 6 = 665 := by
  refine le_antisymm mu_le_6_6 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [1, 1, 1, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-- Exact census minimum: `mu_-(6,8) = 1931` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_8 : muE (-1) 6 8 = 1931 := by
  refine le_antisymm mu_le_6_8 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [3, 1, 1, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-- Exact census minimum: `mu_-(6,10) = 6995` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_10 : muE (-1) 6 10 = 6995 := by
  refine le_antisymm mu_le_6_10 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [5, 1, 1, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-- Exact census minimum: `mu_-(6,11) = 8887` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_11 : muE (-1) 6 11 = 8887 := by
  refine le_antisymm mu_le_6_11 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [2, 5, 1, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-- Exact census minimum: `mu_-(6,12) = 17045` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_12 : muE (-1) 6 12 = 17045 := by
  refine le_antisymm mu_le_6_12 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [1, 7, 1, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-- Exact census minimum: `mu_-(6,13) = 20239` (witness upper bound
+ full-sweep lower bound). -/
theorem mu_eq_6_13 : muE (-1) 6 13 = 20239 := by
  refine le_antisymm mu_le_6_13 (le_muE_of_sweep (cpos := false) rfl (by decide +kernel) ?_)
  exact ⟨rhoL [2, 1, 7, 1, 1, 1], rhoSetE_mem_of_walkV (cpos := false) rfl _
    (by decide) (by decide +kernel) rfl rfl⟩

/-! #### Non-word kills (exhaustive increasing-exponent enumeration) -/
/-- Window candidate 1675 certified a non-word: no positive-letter
5-word has `rho = 1675`. -/
theorem kill_1675 : ∀ e : ℕ → ℕ, (∀ i < 5, 1 ≤ e i) → rho 5 e ≠ 1675 :=
  fun _ he => rho_ne_of_killB (B := 10) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 4513 certified a non-word: no positive-letter
5-word has `rho = 4513`. -/
theorem kill_4513 : ∀ e : ℕ → ℕ, (∀ i < 5, 1 ≤ e i) → rho 5 e ≠ 4513 :=
  fun _ he => rho_ne_of_killB (B := 12) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 4079 certified a non-word: no positive-letter
6-word has `rho = 4079`. -/
theorem kill_4079 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 4079 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 5537 certified a non-word: no positive-letter
6-word has `rho = 5537`. -/
theorem kill_5537 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 5537 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 5971 certified a non-word: no positive-letter
6-word has `rho = 5971`. -/
theorem kill_5971 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 5971 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 7429 certified a non-word: no positive-letter
6-word has `rho = 7429`. -/
theorem kill_7429 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 7429 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 9755 certified a non-word: no positive-letter
6-word has `rho = 9755`. -/
theorem kill_9755 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 9755 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 11213 certified a non-word: no positive-letter
6-word has `rho = 11213`. -/
theorem kill_11213 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 11213 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 12671 certified a non-word: no positive-letter
6-word has `rho = 12671`. -/
theorem kill_12671 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 12671 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 14129 certified a non-word: no positive-letter
6-word has `rho = 14129`. -/
theorem kill_14129 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 14129 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 15587 certified a non-word: no positive-letter
6-word has `rho = 15587`. -/
theorem kill_15587 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 15587 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 17323 certified a non-word: no positive-letter
6-word has `rho = 17323`. -/
theorem kill_17323 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 17323 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he
/-- Window candidate 18781 certified a non-word: no positive-letter
6-word has `rho = 18781`. -/
theorem kill_18781 : ∀ e : ℕ → ℕ, (∀ i < 6, 1 ≤ e i) → rho 6 e ≠ 18781 :=
  fun _ he => rho_ne_of_killB (B := 14) (by norm_num) (by norm_num) (by decide +kernel) he

/-! #### Window closures (lattice candidates in `[floor, mu)`) -/
/-- The (4,8) window is EMPTY: no odd lattice point in the
`[floor, mu)` strip satisfies `2^8 + n ≡ 0 mod 3^4`. -/
theorem window_4_8 : ∀ n < 635, 569 ≤ n → n % 2 = 1 →
    (2 ^ 8 + n) % 3 ^ 4 = 0 → False := by
  intro n h1 h2 h3 h4
  omega
/-- The (5,7) window is EMPTY: no odd lattice point in the
`[floor, mu)` strip satisfies `2^7 + n ≡ 0 mod 3^5`. -/
theorem window_5_7 : ∀ n < 601, 451 ≤ n → n % 2 = 1 →
    (2 ^ 7 + n) % 3 ^ 5 = 0 → False := by
  intro n h1 h2 h3 h4
  omega
/-- The (5,9) window: the odd lattice points in the
`[floor, mu)` strip with `2^9 + n ≡ 0 mod 3^5` are exactly
1675 (each killed as a non-word above). -/
theorem window_5_9 : ∀ n < 2161, 1219 ≤ n → n % 2 = 1 →
    (2 ^ 9 + n) % 3 ^ 5 = 0 → n = 1675 := by
  intro n h1 h2 h3 h4
  omega
/-- The (5,10) window is EMPTY: no odd lattice point in the
`[floor, mu)` strip satisfies `2^10 + n ≡ 0 mod 3^5`. -/
theorem window_5_10 : ∀ n < 2621, 2243 ≤ n → n % 2 = 1 →
    (2 ^ 10 + n) % 3 ^ 5 = 0 → False := by
  intro n h1 h2 h3 h4
  omega
/-- The (5,11) window: the odd lattice points in the
`[floor, mu)` strip with `2^11 + n ≡ 0 mod 3^5` are exactly
4513 (each killed as a non-word above). -/
theorem window_5_11 : ∀ n < 4999, 4291 ≤ n → n % 2 = 1 →
    (2 ^ 11 + n) % 3 ^ 5 = 0 → n = 4513 := by
  intro n h1 h2 h3 h4
  omega
/-- The (6,8) window is EMPTY: no odd lattice point in the
`[floor, mu)` strip satisfies `2^8 + n ≡ 0 mod 3^6`. -/
theorem window_6_8 : ∀ n < 1931, 1145 ≤ n → n % 2 = 1 →
    (2 ^ 8 + n) % 3 ^ 6 = 0 → False := by
  intro n h1 h2 h3 h4
  omega
/-- The (6,10) window: the odd lattice points in the
`[floor, mu)` strip with `2^10 + n ≡ 0 mod 3^6` are exactly
4079 and 5537 (each killed as a non-word above). -/
theorem window_6_10 : ∀ n < 6995, 2681 ≤ n → n % 2 = 1 →
    (2 ^ 10 + n) % 3 ^ 6 = 0 → n = 4079 ∨ n = 5537 := by
  intro n h1 h2 h3 h4
  omega
/-- The (6,11) window: the odd lattice points in the
`[floor, mu)` strip with `2^11 + n ≡ 0 mod 3^6` are exactly
5971 and 7429 (each killed as a non-word above). -/
theorem window_6_11 : ∀ n < 8887, 4729 ≤ n → n % 2 = 1 →
    (2 ^ 11 + n) % 3 ^ 6 = 0 → n = 5971 ∨ n = 7429 := by
  intro n h1 h2 h3 h4
  omega
/-- The (6,12) window: the odd lattice points in the
`[floor, mu)` strip with `2^12 + n ≡ 0 mod 3^6` are exactly
9755, 11213, 12671, 14129, 15587 (each killed as a non-word above). -/
theorem window_6_12 : ∀ n < 17045, 8825 ≤ n → n % 2 = 1 →
    (2 ^ 12 + n) % 3 ^ 6 = 0 → n = 9755 ∨ n = 11213 ∨ n = 12671 ∨ n = 14129 ∨ n = 15587 := by
  intro n h1 h2 h3 h4
  omega
/-- The (6,13) window: the odd lattice points in the
`[floor, mu)` strip with `2^13 + n ≡ 0 mod 3^6` are exactly
17323 and 18781 (each killed as a non-word above). -/
theorem window_6_13 : ∀ n < 20239, 17017 ≤ n → n % 2 = 1 →
    (2 ^ 13 + n) % 3 ^ 6 = 0 → n = 17323 ∨ n = 18781 := by
  intro n h1 h2 h3 h4
  omega



end Collatz
