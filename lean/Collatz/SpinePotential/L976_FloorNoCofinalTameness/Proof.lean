/-
Collatz/SpinePotential/L976_FloorNoCofinalTameness/Proof.lean -- proof of
claim L976.

Wiki claim: wiki/theory/spine_potential/L976_floor_no_cofinal_tameness
(see Statement.lean for the statement transcription; the card's Proof
section carries the prose proof this module renders).

Proof route:

* FLOOR as the DIV-CLOSE hypothesis: L683's first part (odd-time
  reciprocal summability of every divergent positive orbit) is, through
  the odd-point enumeration `summable_oddTimes_iff_oddPointValues`,
  verbatim L325's `DivCloseReciprocalFloor` (`divCloseReciprocalFloor`).
* Clock transport: the odd-step count on `[s₀, k)` is L325's tail count
  `oddSteps (collatzT^[s₀] n) (k - s₀)` (`oddStepsBetween_eq_oddSteps`),
  and an integer window `W` is dominated by the natural window
  `W.toNat`, so every `W`-tame time is an L325 `TClockTame` time
  (`isTameTime_tclockTame`).
* `claim` composes: L325(e) gives finitely many `W.toNat`-tame times, and
  the `W`-tame times form a subset.
-/
import Collatz.SpinePotential.L976_FloorNoCofinalTameness.Statement
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Proof
import Collatz.SpinePotential.L683_GarciaTalFloor.Proof

namespace Collatz.L976

/-- L683 (FLOOR) supplies the DIV-CLOSE reciprocal floor of L325(e). -/
theorem divCloseReciprocalFloor : DivCloseReciprocalFloor := by
  intro n hn hdiv
  exact (summable_oddTimes_iff_oddPointValues n hn).1
    (Collatz.L683.claim n hn hdiv).1

/-- The odd-step count on `[s₀, k)` is the tail count of L325's T-clock. -/
theorem oddStepsBetween_eq_oddSteps (n s₀ k : ℕ) :
    oddStepsBetween n s₀ k = oddSteps (collatzT^[s₀] n) (k - s₀) := by
  rw [oddStepsBetween, Finset.card_filter, Finset.sum_Ico_eq_sum_range,
    oddSteps]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [parityVec, ← Function.iterate_add_apply, Nat.add_comm i s₀]
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[s₀ + i] n) with h | h <;>
    simp [h, Nat.odd_iff]

/-- Every `W`-tame time is a `W.toNat`-tame time of L325's T-clock on the
tail based at `collatzT^[s₀] n`. -/
theorem isTameTime_tclockTame {n s₀ : ℕ} {W : ℤ} {k : ℕ}
    (h : IsTameTime n s₀ W k) :
    TClockTame (collatzT^[s₀] n) W.toNat (k - s₀) := by
  obtain ⟨_, htame⟩ := h
  rw [oddStepsBetween_eq_oddSteps] at htame
  have hW : ((k - s₀ : ℕ) : ℤ) + W ≤ ((k - s₀ + W.toNat : ℕ) : ℤ) := by
    push_cast
    linarith [Int.self_le_toNat W]
  have hle : (3 : ℝ) ^ oddSteps (collatzT^[s₀] n) (k - s₀) ≤
      (2 : ℝ) ^ (k - s₀ + W.toNat) := by
    calc (3 : ℝ) ^ oddSteps (collatzT^[s₀] n) (k - s₀)
        ≤ (2 : ℝ) ^ (((k - s₀ : ℕ) : ℤ) + W) := htame
      _ ≤ (2 : ℝ) ^ (((k - s₀ + W.toNat : ℕ) : ℤ)) :=
        zpow_le_zpow_right₀ (by norm_num) hW
      _ = (2 : ℝ) ^ (k - s₀ + W.toNat) := zpow_natCast _ _
  rw [TClockTame]
  exact_mod_cast hle

/-- **L976, kernel proof.** L683 feeds L325(e); the `W`-tame times sit
inside the finite set of `W.toNat`-tame times. -/
theorem claim : statement := by
  intro n hn hdiv s₀ W
  apply ((Collatz.L325.claim.2.2.2).1 divCloseReciprocalFloor n hn hdiv s₀
    W.toNat).1.subset
  intro k hk
  exact ⟨hk.1, isTameTime_tclockTame hk⟩

end Collatz.L976
