import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs

/-!
# The seven-row interpreter

Part of the eight-generator package (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, auxiliary declarations in
`Collatz.CtFiniteOrbits.SevenRows`, no claim surface. The guarded translation
system of the source page's Section 8 (`rows M d`), on the counters
`D, Y, Z, W, Q, U, V, B, K, E, T` (indices `0` to `10`), with the reserve
constants `a = 4 (H + 2) (M + 2)` and `L = a (d + 1)` of Section 7, where `H`
is the highest set bit of `M`.

Here: the rows and the compiler conditions (`rowsOK_rows`); the invariant
linear forms `B + Y`, `K - Y - W - V`, `U + V` of every row, and the counter
sum, preserved by every row but grow (`fires_sector`, `fires_total`); the guards
each row's firing implies; and the configurations `cfg` of the intended sector
`B + Y = M + 1`, `K - Y - W - V = M`, `U + V = d - 1`.
-/

namespace Collatz.CtFiniteOrbits

namespace SevenRows

/-! ### The rows -/

/-- The reserve per input unit, `a = 4 (H + 2) (M + 2)`. -/
def aRate (M : ℕ) : ℕ := 4 * (Nat.log 2 M + 2) * (M + 2)

/-- The reserve per grown input unit, `L = a (d + 1)`. -/
def recharge (M d : ℕ) : ℕ := aRate M * (d + 1)

/-- halve: `W = 0`, `Y ≥ 2`, `K ≥ 2`; `Y - 2`, `Z + 1`, `B + 2`, `K - 2`. -/
def halveRow : Row 11 where
  eqv := ![none, none, none, some 0, none, none, none, none, none, none, none]
  lo := ![0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0]
  delta := ![0, -2, 1, 0, 0, 0, 0, 2, -2, 0, 1]

/-- scan: `B ≥ M`, `K ≥ M + 1`, `Z, D, U ≥ 1`, `E ≥ 4`;
`D - 1`, `W + 1`, `Q + 1`, `U - 1`, `V + 1`, `K + 2`, `E - 4`. -/
def scanRow (M : ℕ) : Row 11 where
  eqv := fun _ => none
  lo := ![1, 0, 1, 0, 0, 1, 0, M, M + 1, 4, 0]
  delta := ![-1, 0, 0, 1, 1, -1, 1, 0, 2, -4, 1]

/-- wrap: `U = 0`, `V = d - 1`, `B ≥ M`, `K ≥ max (M + 1) (d - 2)`, `Z, D ≥ 1`,
`E ≥ 5 - d`; `D - 1`, `W + 1`, `Q + 2`, `U + (d - 1)`, `V - (d - 1)`,
`K + (2 - d)`, `E + (d - 5)`. -/
def wrapRow (M d : ℕ) : Row 11 where
  eqv := ![none, none, none, none, none, some 0, some (d - 1), none, none, none, none]
  lo := ![1, 0, 1, 0, 0, 0, 0, M, max (M + 1) (d - 2), 5 - d, 0]
  delta := ![-1, 0, 0, 1, 2, (d : ℤ) - 1, 1 - (d : ℤ), 0, 2 - (d : ℤ), (d : ℤ) - 5, 1]

/-- mask: `D = 0`, `W, Z, B, E ≥ 1`; `Y + 1`, `Z - 1`, `B - 1`, `K + 1`, `E - 1`. -/
def maskRow : Row 11 where
  eqv := ![some 0, none, none, none, none, none, none, none, none, none, none]
  lo := ![0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0]
  delta := ![0, 1, -1, 0, 0, 0, 0, -1, 1, -1, 1]

/-- restore: `Z = 0`, `W, Q, K ≥ 1`; `D + 1`, `W - 1`, `Q - 1`, `K - 1`, `E + 1`. -/
def restoreRow : Row 11 where
  eqv := ![none, none, some 0, none, none, none, none, none, none, none, none]
  lo := ![0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0]
  delta := ![1, 0, 0, -1, -1, 0, 0, 0, -1, 1, 1]

/-- grow: `W = Y = V = 0`, `U = d - 1`, `B = M + 1`, `K = M`, `Z, Q, D ≥ 1`;
`D + 1`, `Q - 1`, `E + L`. -/
def growRow (M d : ℕ) : Row 11 where
  eqv := ![none, some 0, none, some 0, none, some (d - 1), some 0, some (M + 1), some M, none,
    none]
  lo := ![1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0]
  delta := ![1, 0, 0, 0, -1, 0, 0, 0, 0, (recharge M d : ℤ), 1]

/-- restart: `W = Y = V = Q = 0`, `U = d - 1`, `B = M + 1`, `K = M`, `Z, D ≥ 1`,
`E ≥ M + 1`; `Y + (M + 1)`, `Z - 1`, `B - (M + 1)`, `K + (M + 1)`, `E - (M + 1)`. -/
def restartRow (M d : ℕ) : Row 11 where
  eqv := ![none, some 0, none, some 0, some 0, some (d - 1), some 0, some (M + 1), some M, none,
    none]
  lo := ![1, 0, 1, 0, 0, 0, 0, 0, 0, M + 1, 0]
  delta := ![0, (M : ℤ) + 1, -1, 0, 0, 0, 0, -((M : ℤ) + 1), (M : ℤ) + 1, -((M : ℤ) + 1), 1]

end SevenRows

open SevenRows

/-- The seven rows of the page's Section 8, in the page's order. -/
def rows (M d : ℕ) : List (Row 11) :=
  [halveRow, scanRow M, wrapRow M d, maskRow, restoreRow, growRow M d, restartRow M d]

/-- There are seven rows. -/
theorem rows_length (M d : ℕ) : (rows M d).length = 7 := rfl

namespace SevenRows

lemma mem_rows {M d : ℕ} {ρ : Row 11} :
    ρ ∈ rows M d ↔ ρ = halveRow ∨ ρ = scanRow M ∨ ρ = wrapRow M d ∨ ρ = maskRow ∨
      ρ = restoreRow ∨ ρ = growRow M d ∨ ρ = restartRow M d := by
  simp [rows]

end SevenRows

/-! ### The compiler conditions -/

/-- The rows are sound, have pairwise distinct translations, and all raise the
clock `T`. -/
theorem rowsOK_rows {M d : ℕ} (_hM : Even M) (hM2 : 2 ≤ M) (hd : 2 ≤ d) :
    RowsOK (rows M d) := by
  refine ⟨?_, ?_, 10, ?_⟩
  · intro ρ hρ
    rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      refine ⟨fun i t h => ?_, fun i h => ?_⟩ <;> fin_cases i <;>
      simp [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow] at h ⊢ <;>
      omega
  · simp only [rows, List.pairwise_cons, List.mem_cons, forall_eq_or_imp, List.not_mem_nil,
      IsEmpty.forall_iff, implies_true, List.Pairwise.nil, and_true]
    refine ⟨⟨?_, ?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩,
      ⟨?_, ?_⟩, ?_⟩ <;> intro h <;>
      have h0 := congrFun h 0 <;> have h1 := congrFun h 1 <;> have h3 := congrFun h 3 <;>
      have h4 := congrFun h 4 <;>
      simp [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow] at h0 h1 h3 h4 <;>
      omega
  · intro ρ hρ
    rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> rfl

namespace SevenRows

/-! ### What a firing says -/

/-- The three invariant linear forms `B + Y`, `K - Y - W - V`, `U + V`. -/
def sector (c : Fin 11 → ℕ) : ℤ × ℤ × ℤ :=
  ((c 7 : ℤ) + c 1, (c 8 : ℤ) - c 1 - c 3 - c 6, (c 5 : ℤ) + c 6)

/-- The intended sector: `B + Y = M + 1`, `K = M + Y + W + V`, `U + V = d - 1`. -/
def Intended (M d : ℕ) (c : Fin 11 → ℕ) : Prop :=
  c 7 + c 1 = M + 1 ∧ c 8 = M + c 1 + c 3 + c 6 ∧ c 5 + c 6 = d - 1

/-- The sum of all eleven counters. -/
def total (c : Fin 11 → ℕ) : ℕ :=
  c 0 + c 1 + c 2 + c 3 + c 4 + c 5 + c 6 + c 7 + c 8 + c 9 + c 10

lemma intended_iff {M d : ℕ} (hd : 1 ≤ d) {c : Fin 11 → ℕ} :
    Intended M d c ↔ sector c = ((M : ℤ) + 1, (M : ℤ), (d : ℤ) - 1) := by
  simp only [Intended, sector, Prod.mk.injEq]
  omega

lemma coord_le_total (c : Fin 11 → ℕ) (i : Fin 11) : c i ≤ total c := by
  unfold total
  fin_cases i <;> simp <;> omega

variable {M d : ℕ} {ρ : Row 11} {c c' : Fin 11 → ℕ}

/-- Every row preserves the invariant linear forms. -/
lemma fires_sector (hρ : ρ ∈ rows M d) (h : ρ.Fires c c') : sector c' = sector c := by
  simp only [sector, Prod.mk.injEq]
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> (
      have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
      have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
      have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
      have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
      have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
      have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10) <;> omega

/-- Every row but grow preserves the counter sum. -/
lemma fires_total (hρ : ρ ∈ rows M d) (hg : ρ ≠ growRow M d) (h : ρ.Fires c c') :
    total c' = total c := by
  unfold total
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  all_goals first | exact absurd rfl hg | skip
  all_goals
    have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
    have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
    have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
    have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
    have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
    have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
    simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
      restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
      and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10
    omega

/-- Every row raises the clock `T` by one. -/
lemma fires_clock (hρ : ρ ∈ rows M d) (h : ρ.Fires c c') : c' 10 = c 10 + 1 := by
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> (
      have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
      have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
      have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
      have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
      have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
      have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10) <;> omega

/-- Grow and restart fire only in the intended sector. -/
lemma intended_of_fires (hρ : ρ = growRow M d ∨ ρ = restartRow M d) (h : ρ.Fires c c') :
    Intended M d c := by
  unfold Intended
  rcases hρ with rfl | rfl <;> (
      have e0 := h.2 0; have e1 := h.2 1; have e2 := h.2 2; have e3 := h.2 3
      have e4 := h.2 4; have e5 := h.2 5; have e6 := h.2 6; have e7 := h.2 7
      have e8 := h.2 8; have e9 := h.2 9; have e10 := h.2 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e0 e1 e2 e3 e4 e5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at e6 e7 e8 e9 e10
      have g0 := h.1 0; have g1 := h.1 1; have g2 := h.1 2; have g3 := h.1 3
      have g4 := h.1 4; have g5 := h.1 5; have g6 := h.1 6; have g7 := h.1 7
      have g8 := h.1 8; have g9 := h.1 9; have g10 := h.1 10
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g0 g1 g2 g3 g4 g5
      simp only [halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow,
        restartRow, Matrix.cons_val, reduceCtorEq, Option.some.injEq, false_implies, implies_true,
        and_true, forall_eq', zero_le, true_and] at g6 g7 g8 g9 g10) <;> omega

/-! ### Intended-sector configurations -/

/-- The intended-sector configuration with free counters `D, Y, Z, W, Q, V, E, T`:
`U = d - 1 - V`, `B = M + 1 - Y`, `K = M + Y + W + V`. -/
def cfg (M d D Y Z W Q V E T : ℕ) : Fin 11 → ℕ :=
  ![D, Y, Z, W, Q, d - 1 - V, V, M + 1 - Y, M + Y + W + V, E, T]

lemma intended_cfg {D Y Z W Q V E T : ℕ} (hY : Y ≤ M + 1) (hV : V ≤ d - 1) :
    Intended M d (cfg M d D Y Z W Q V E T) := by
  simp [Intended, cfg]
  omega

lemma eq_cfg (h : Intended M d c) :
    c = cfg M d (c 0) (c 1) (c 2) (c 3) (c 4) (c 6) (c 9) (c 10) := by
  obtain ⟨h1, h2, h3⟩ := h
  funext i
  fin_cases i <;> simp [cfg] <;> omega

end SevenRows

end Collatz.CtFiniteOrbits
