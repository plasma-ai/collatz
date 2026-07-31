/-
Plain kernel content for L393(a): the exact four-cell factorization, and the
logical use of clause (b).

The displayed factorization is proved without any fake-DIV hypothesis.  The
fake-DIV emptiness is used only by
`l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV`, matching the repaired filed
attribution.
-/
import Collatz.G2Divergence.L393_ExactFactorization.Definitions

namespace Collatz

universe u

/-- `FLOOR`: every divergent member has convergent reciprocal mass. -/
def L393Floor {ι : Type u} (x : ι → ℕ → ℝ) : Prop :=
  ∀ o : ι, L393Divergent (x o) → L393ReciprocalConvergent (x o)

/-- `kill(DIV)`: the cofinally-tame/divergent-mass cell is empty. -/
def L393KillDIV {ι : Type u}
    (x R : ι → ℕ → ℝ) : Prop :=
  ¬ ∃ o : ι,
      L393Divergent (x o) ∧
      L393CofinallyTame (R o) ∧
      ¬ L393ReciprocalConvergent (x o)

/-- `kill(FD)`: the ratio-drift/divergent-mass cell is empty. -/
def L393KillFD {ι : Type u}
    (x R : ι → ℕ → ℝ) : Prop :=
  ¬ ∃ o : ι,
      L393Divergent (x o) ∧
      L393RatioDrifts (R o) ∧
      ¬ L393ReciprocalConvergent (x o)

/-- Emptiness of the whole cofinally-tame side among divergent members. -/
def L393WholeTameSideEmpty {ι : Type u}
    (x R : ι → ℕ → ℝ) : Prop :=
  ∀ o : ι, L393Divergent (x o) → ¬ L393CofinallyTame (R o)

/-- The four cells of L393(a) exhaust every object (and hence every divergent
object).  The first axis is the proved ratio dichotomy; the second is
propositional excluded middle for reciprocal summability. -/
theorem l393_four_cell_classification {ι : Type u}
    (x R : ι → ℕ → ℝ) (o : ι) :
    (L393CofinallyTame (R o) ∧ L393ReciprocalConvergent (x o)) ∨
    (L393CofinallyTame (R o) ∧ ¬ L393ReciprocalConvergent (x o)) ∨
    (L393RatioDrifts (R o) ∧ L393ReciprocalConvergent (x o)) ∨
    (L393RatioDrifts (R o) ∧ ¬ L393ReciprocalConvergent (x o)) := by
  classical
  by_cases hTame : L393CofinallyTame (R o)
  · by_cases hConv : L393ReciprocalConvergent (x o)
    · exact Or.inl ⟨hTame, hConv⟩
    · exact Or.inr (Or.inl ⟨hTame, hConv⟩)
  · have hDrift : L393RatioDrifts (R o) :=
      (l393_ratioDrifts_iff_not_cofinallyTame (R o)).2 hTame
    by_cases hConv : L393ReciprocalConvergent (x o)
    · exact Or.inr (Or.inr (Or.inl ⟨hDrift, hConv⟩))
    · exact Or.inr (Or.inr (Or.inr ⟨hDrift, hConv⟩))

/-- The four cells of L393(a) are pairwise disjoint as well as exhaustive: drift
and cofinal tameness are complements by the axis dichotomy, and reciprocal
summability is decidable propositionally.  Together with
`l393_four_cell_classification` this is the filed word "classify". -/
theorem l393_cells_pairwise_disjoint (R : ℕ → ℝ) :
    ¬ (L393CofinallyTame R ∧ L393RatioDrifts R) := by
  rintro ⟨hTame, hDrift⟩
  exact (l393_ratioDrifts_iff_not_cofinallyTame R).1 hDrift hTame

/-- **L393(a), exact factorization.**

The proof uses only the two exhaustive axes.  In particular it has no
hypothesis asserting the fake-DIV cell empty:

`FLOOR ↔ kill(DIV) ∧ kill(FD)`.
-/
theorem l393_exact_factorization {ι : Type u}
    (x R : ι → ℕ → ℝ) :
    L393Floor x ↔ L393KillDIV x R ∧ L393KillFD x R := by
  classical
  constructor
  · intro hFloor
    constructor
    · rintro ⟨o, hDivergent, _hTame, hNotConv⟩
      exact hNotConv (hFloor o hDivergent)
    · rintro ⟨o, hDivergent, _hDrift, hNotConv⟩
      exact hNotConv (hFloor o hDivergent)
  · rintro ⟨hKillDIV, hKillFD⟩ o hDivergent
    by_contra hNotConv
    by_cases hTame : L393CofinallyTame (R o)
    · exact hKillDIV ⟨o, hDivergent, hTame, hNotConv⟩
    · have hDrift : L393RatioDrifts (R o) :=
        (l393_ratioDrifts_iff_not_cofinallyTame (R o)).2 hTame
      exact hKillFD ⟨o, hDivergent, hDrift, hNotConv⟩

/-- L393(a) with the ratio axis specialized to the filed Syracuse coordinate
`R_p = 3^p/2^{e_p}`, `e_p = ∑_{j<p}v_j`. -/
theorem l393_exact_factorization_syracuse {ι : Type u}
    (x : ι → ℕ → ℝ) (v : ι → ℕ → ℕ) :
    L393Floor x ↔
      L393KillDIV x (fun o => l393Ratio (v o)) ∧
      L393KillFD x (fun o => l393Ratio (v o)) :=
  l393_exact_factorization x (fun o => l393Ratio (v o))

/-- **The sole logical use of L393(b).**

If the fake-DIV cell (divergent, tame, convergent mass) is empty, then
`kill(DIV)` is equivalent to emptiness of the *whole* cofinally-tame side.
No converse between divergent mass and cofinal tameness is asserted.
-/
theorem l393_killDIV_iff_wholeTameSideEmpty_of_fakeDIV {ι : Type u}
    (x R : ι → ℕ → ℝ)
    (hFakeDIV :
      ∀ o : ι,
        L393Divergent (x o) →
        L393CofinallyTame (R o) →
        L393ReciprocalConvergent (x o) →
        False) :
    L393KillDIV x R ↔ L393WholeTameSideEmpty x R := by
  classical
  constructor
  · intro hKill o hDivergent hTame
    by_cases hConv : L393ReciprocalConvergent (x o)
    · exact hFakeDIV o hDivergent hTame hConv
    · exact hKill ⟨o, hDivergent, hTame, hConv⟩
  · intro hWhole
    rintro ⟨o, hDivergent, hTame, _hNotConv⟩
    exact hWhole o hDivergent hTame

end Collatz
