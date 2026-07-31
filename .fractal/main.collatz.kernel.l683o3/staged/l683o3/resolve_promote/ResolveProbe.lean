/-
RESOLVE 89.1 independent statement-fidelity probe (this seat's own
transcription — written from the pinned seed text and the filed L683
statement, NOT copied from CONVERGE's probes; binders renamed, every
reference fully qualified, `Collatz` deliberately not opened).

If these typecheck against the inherited terms, the compiled terms carry
exactly these statements: drift is excluded by a second, independent
transcription.
-/
import GT6CensusAssembly
import ConvergeGT6Dyadic

namespace ResolveProbe

/-- The pinned qualitative census target, restated inline by this seat. -/
theorem resolve_census_restated :
    ∃ (C r : ℝ) (J : ℕ), 0 ≤ C ∧ 0 ≤ r ∧ r < 1 ∧
      ∀ S : Set ℕ,
        S.Pairwise (fun a b =>
          ¬ ∃ t : ℕ, Collatz.collatzT^[t] a = Collatz.collatzT^[t] b) →
        ∀ j : ℕ, J ≤ j → ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S →
          (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
          (F.card : ℝ) ≤ C * ((2 : ℝ) ^ j * r ^ j) :=
  Collatz.o3d_gt6Census

/-- The same target reached through CONVERGE's stronger route. -/
theorem resolve_census_via_dyadic_restated :
    ∃ (C r : ℝ) (J : ℕ), 0 ≤ C ∧ 0 ≤ r ∧ r < 1 ∧
      ∀ S : Set ℕ,
        S.Pairwise (fun a b =>
          ¬ ∃ t : ℕ, Collatz.collatzT^[t] a = Collatz.collatzT^[t] b) →
        ∀ j : ℕ, J ≤ j → ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S →
          (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
          (F.card : ℝ) ≤ C * ((2 : ℝ) ^ j * r ^ j) :=
  Collatz.cvg_gt6Census

/-- The strongest seed target, restated inline with the majorant expanded. -/
theorem resolve_dyadic_restated :
    ∀ S : Set ℕ,
      S.Pairwise (fun a b =>
        ¬ ∃ t : ℕ, Collatz.collatzT^[t] a = Collatz.collatzT^[t] b) →
      ∀ j : ℕ, 29 ≤ j → ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S →
        (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
        (F.card : ℝ) ≤ (2 : ℝ) ^ j *
          (2 * ((j : ℝ) + 1) *
            (((39 : ℝ) / 40) ^ j + 3 * ((399 : ℝ) / 400) ^ j)) :=
  Collatz.cvg_gt6Dyadic

/-- The eventual form, restated inline. -/
theorem resolve_eventual_restated :
    ∃ J : ℕ, ∀ S : Set ℕ,
      S.Pairwise (fun a b =>
        ¬ ∃ t : ℕ, Collatz.collatzT^[t] a = Collatz.collatzT^[t] b) →
      ∀ j : ℕ, J ≤ j → ∀ F : Finset ℕ, (F : Set ℕ) ⊆ S →
        (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
        (F.card : ℝ) ≤ (2 : ℝ) ^ j *
          (2 * ((j : ℝ) + 1) *
            (((39 : ℝ) / 40) ^ j + 3 * ((399 : ℝ) / 400) ^ j)) :=
  Collatz.cvg_gt6DyadicEventual

/-- The filed L683 positive content, restated inline — via ATTACK's term. -/
theorem resolve_floor_restated :
    ∀ m : ℕ, 1 ≤ m →
      Filter.Tendsto (fun i => Collatz.collatzT^[i] m) Filter.atTop
        Filter.atTop →
      Summable (fun i : {i : ℕ // Odd (Collatz.collatzT^[i] m)} =>
        ((Collatz.collatzT^[i.1] m : ℕ) : ℝ)⁻¹) ∧
      Summable (fun i : ℕ => ((Collatz.collatzT^[i] m : ℕ) : ℝ)⁻¹) :=
  Collatz.o3d_garciaTalFloor

/-- The same, via CONVERGE's term. -/
theorem resolve_floor_via_dyadic_restated :
    ∀ m : ℕ, 1 ≤ m →
      Filter.Tendsto (fun i => Collatz.collatzT^[i] m) Filter.atTop
        Filter.atTop →
      Summable (fun i : {i : ℕ // Odd (Collatz.collatzT^[i] m)} =>
        ((Collatz.collatzT^[i.1] m : ℕ) : ℝ)⁻¹) ∧
      Summable (fun i : ℕ => ((Collatz.collatzT^[i] m : ℕ) : ℝ)⁻¹) :=
  Collatz.cvg_garciaTalFloor

/-- Non-vacuity guards, this seat's own values: the map is the Terras
shortcut map, and the parity bookkeeping is the real orbit's. -/
example : Collatz.collatzT 7 = 11 ∧ Collatz.collatzT 11 = 17 ∧
    Collatz.collatzT 16 = 8 := by decide

example : Collatz.oddSteps 7 3 = 3 ∧ Collatz.collatzT^[3] 7 = 26 := by decide

/-- The affine/carry identity at a hand-computed depth:
`2^5 · T^5(7) = 3^4 · 7 + 73`, i.e. `640 = 567 + 73`. -/
example :
    2 ^ 5 * Collatz.collatzT^[5] 7 =
      3 ^ Collatz.oddSteps 7 5 * 7 + Collatz.o3dCarry 7 5 := by decide

example : Collatz.o3dCarry 7 5 = 73 ∧ Collatz.oddSteps 7 5 = 4 := by decide

#print axioms resolve_census_restated
#print axioms resolve_census_via_dyadic_restated
#print axioms resolve_dyadic_restated
#print axioms resolve_eventual_restated
#print axioms resolve_floor_restated
#print axioms resolve_floor_via_dyadic_restated

end ResolveProbe
