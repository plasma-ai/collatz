import Collatz.ModelsComputation.CtFiniteOrbitsEight.FractranWrapper

/-!
# The wrapper halts everywhere exactly on total codes

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface; with the other
`Fractran*.lean` modules it replaces the Endrullis–Grabmayer–Hendriks premise
of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

From the restart state and any registers, the wrapper `wrap U m c` reaches the
check of `U`'s start with `U`'s registers holding `input2 c n` for the
preserved input `n`, the budget set to the old next budget, and the next
budget one larger (`restart_run`). Every restart loop decreases its loop
register, so from any configuration the wrapper halts or reaches the restart
(`stops_or_restart`). Hence, when `U` decides the domain of the universal
function, the wrapper halts from every configuration exactly when `c` is a
total code (`wrap_halts_iff`): the budget grows until it covers `U`'s halting
time on the preserved input, and on an input where `U` runs for ever the
wrapper returns to the restart for ever.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Function

namespace Conway

lemma safe_clearRange : ∀ n o, Safe (clearRange n o) := by
  intro n
  induction n with
  | zero => intro o; simp [clearRange, clearReg, Safe, NoInc]
  | succ n ih => intro o; exact ⟨by simp [clearReg, Safe, NoInc], ih (o + 1)⟩

lemma safe_copyReg {s d t : ℕ} (hsd : s ≠ d) (hst : s ≠ t) : Safe (copyReg s d t) := by
  simp only [copyReg, moveReg, Safe, NoInc, true_and, and_true]
  exact ⟨⟨Ne.symm hsd, Ne.symm hst⟩, hst⟩

lemma safe_restart₁ (m : ℕ) : Safe (restart₁ m) :=
  ⟨by simp [clearReg, Safe, NoInc], safe_clearRange m 0,
    safe_copyReg (by omega) (by omega), trivial⟩

lemma safe_restart₂ (m : ℕ) : Safe (restart₂ m) := safe_copyReg (by omega) (by omega)

/-- The run from `x` halts or reaches the restart state `R`. -/
def StopsOrReaches {α : Type} (f : α × (ℕ → ℕ) → Option (α × (ℕ → ℕ))) (R : α)
    (x : α × (ℕ → ℕ)) : Prop :=
  Stops f x ∨ ∃ k v, iter f k x = some (R, v)

lemma StopsOrReaches.of_iter {α : Type} {f : α × (ℕ → ℕ) → Option (α × (ℕ → ℕ))} {R : α}
    {x y : α × (ℕ → ℕ)} {k : ℕ} (hk : iter f k x = some y) (hy : StopsOrReaches f R y) :
    StopsOrReaches f R x := by
  rcases hy with hy | ⟨k', v, hv⟩
  · exact Or.inl (stops_of_iter f hk hy)
  · exact Or.inr ⟨k + k', v, by rw [iter_add, hk]; exact hv⟩

/-- A run that keeps returning to a set never halts. -/
lemma not_stops_of_return {α : Type} {f : α → Option α} {S : α → Prop}
    (hS : ∀ x, S x → ∃ k y, 0 < k ∧ iter f k x = some y ∧ S y) : ∀ x, S x → ¬ Stops f x := by
  intro x hx ⟨n, hn⟩
  induction n using Nat.strong_induction_on generalizing x with
  | _ n ih =>
  obtain ⟨k, y, hk, hxy, hy⟩ := hS x hx
  rcases Nat.lt_or_ge n k with hnk | hnk
  · rw [iter_none_of_le f hn hnk.le] at hxy; cases hxy
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hnk
    rw [iter_add, hxy] at hn
    exact ih d (by omega) y hy hn

section Restart

variable {U : RProg} {m c : ℕ}

lemma step_add (w : ℕ → ℕ) :
    (wrap U m c).step (stA U m, w) = some (stB U m, update w 0 (w 0 + c)) := by
  simp [CProg.step, wrap_add]

/-- The clean run of the restart. -/
lemma restart_run (hm : 2 < m) (v : ℕ → ℕ) : ∃ k h,
    iter (wrap U m c).step k (stR U, v) = some (0, glue m (input2 c (v (m + 2))) h) ∧
      h m = v (m + 1) ∧ h (m + 1) = v (m + 1) + 1 ∧ h (m + 2) = v (m + 2) := by
  obtain ⟨k₁, w₁, h₁, he₁, -⟩ := reach_exit (restart₁ m) (safe_restart₁ m) (wrap_R₁ (c := c))
    (stR U) le_rfl (by have := Prog.len_pos (restart₁ m); omega) v
  have he := he₁ rfl
  simp only [restart₁, eval_seq_iff, eval_clearReg, eval_clearRange, eval_inc_iff,
    exists_eq_left] at he
  obtain ⟨u, hu, hw₁⟩ := he
  rw [eval_copyReg (by omega) (by omega) (by omega) (by simp)] at hu
  subst hu
  have f₁ : ∀ j, w₁ j = if j < m then 0 else if j = m then v (m + 1) else
      if j = m + 1 then v (m + 1) + 1 else if j = m + 3 then 0 else v j := by
    intro j
    rw [hw₁]
    simp only [update_apply]
    split_ifs <;> omega
  clear hw₁ he₁
  have g₀ : w₁ 0 = 0 := by rw [f₁]; simp; omega
  have g₁ : w₁ 1 = 0 := by rw [f₁]; simp; omega
  have g₂ : w₁ (m + 2) = v (m + 2) := by rw [f₁]; simp
  have g₃ : w₁ (m + 3) = 0 := by rw [f₁]; simp
  obtain ⟨k₃, w₃, h₃, he₃, -⟩ := reach_exit (restart₂ m) (safe_restart₂ m) (wrap_R₂ (c := c))
    (stB U m) le_rfl (by have := Prog.len_pos (restart₂ m); omega) (update w₁ 0 c)
  have he := he₃ rfl
  rw [restart₂, eval_copyReg (by omega) (by omega) (by omega)
    (by rw [update_of_ne (by omega), g₃]), update_of_ne (by omega), update_of_ne (by omega),
    g₁, g₂, Nat.zero_add] at he
  subst he
  refine ⟨k₁ + 1 + k₃, update (update w₁ 0 c) 1 (v (m + 2)), ?_, ?_, ?_, ?_⟩
  · rw [iter_add, iter_add, h₁, Option.bind_some, iter_one, step_add, Option.bind_some, g₀,
      Nat.zero_add, h₃]
    congr 2
    funext j
    by_cases hj : j < m
    · rw [glue_low _ _ hj]
      simp only [input2, update_apply, Pi.zero_apply]
      split_ifs <;> first | rfl | (rw [f₁]; simp [hj])
    · rw [glue_high _ _ (by omega)]
  · rw [update_of_ne (by omega), update_of_ne (by omega), f₁]; simp
  · rw [update_of_ne (by omega), update_of_ne (by omega), f₁]; simp
  · rw [update_of_ne (by omega), update_of_ne (by omega), g₂]

end Restart

section Robust

variable {U : RProg} {m c : ℕ} (hUt : ∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length)
  (hUr : ∀ ι ∈ U, ι.reg < m)
include hUt hUr

/-- From any configuration the wrapper halts or reaches the restart. -/
lemma stops_or_restart (s : ℕ) (v : ℕ → ℕ) :
    StopsOrReaches (wrap U m c).step (stR U) (s, v) := by
  -- the check states
  have hchk : ∀ q, q ≤ U.length → ∀ v, StopsOrReaches (wrap U m c).step (stR U) (q, v) := by
    intro q hq v
    rw [← glue_self (m := m) v]
    rcases budget_out (c := c) hUt hUr hq v v with h | ⟨k, u', h⟩
    · exact Or.inl h
    · exact Or.inr ⟨k, _, h⟩
  -- the second part of the restart
  have hB : ∀ s, stB U m ≤ s → s < stB U m + (restart₂ m).len → ∀ v,
      StopsOrReaches (wrap U m c).step (stR U) (s, v) := by
    intro s hs hs' v
    obtain ⟨k, w, h, -, -⟩ := reach_exit (restart₂ m) (safe_restart₂ m) wrap_R₂ s hs hs' v
    exact StopsOrReaches.of_iter h (hchk 0 (Nat.zero_le _) w)
  have hA : ∀ v, StopsOrReaches (wrap U m c).step (stR U) (stA U m, v) := by
    intro v
    refine StopsOrReaches.of_iter (k := 1) (by rw [iter_one, step_add]) (hB _ le_rfl ?_ _)
    have := Prog.len_pos (restart₂ m)
    omega
  have hK := length_wrap (U := U) (m := m) (c := c)
  rcases Nat.lt_or_ge s (U.length + 1) with hs | hs
  · exact hchk s (by omega) v
  rcases Nat.lt_or_ge s (stR U) with hs₁ | hs₁
  · -- an instruction of `U`
    obtain ⟨q, rfl⟩ : ∃ q, s = U.length + 1 + q := ⟨s - (U.length + 1), by omega⟩
    have hq : q < U.length := by simp only [stR] at hs₁; omega
    have hU : U[q]? = some U[q] := List.getElem?_eq_getElem hq
    cases hst : U.step (q, v) with
    | none => exact absurd (Ustep_none_iff.mp hst) (by omega)
    | some d =>
      refine StopsOrReaches.of_iter (k := 1) (by rw [iter_one, step_ofR (wrap_U hq) hU v, hst])
        (hchk _ (Ustep_le hUt hst) _)
  rcases Nat.lt_or_ge s (stA U m) with hs₂ | hs₂
  · -- the first part of the restart
    obtain ⟨k, w, h, -, -⟩ := reach_exit (restart₁ m) (safe_restart₁ m) wrap_R₁ s hs₁
      (by simp only [stA] at hs₂; exact hs₂) v
    exact StopsOrReaches.of_iter h (hA w)
  rcases Nat.eq_or_lt_of_le hs₂ with rfl | hs₃
  · exact hA v
  rcases Nat.lt_or_ge s (stB U m + (restart₂ m).len) with hs₄ | hs₄
  · exact hB s (by simp only [stB]; omega) hs₄ v
  · refine Or.inl ⟨1, ?_⟩
    rw [iter_one]
    simp [CProg.step, List.getElem?_eq_none (show (wrap U m c).length ≤ s by omega)]

open Nat.Partrec (Code) in
/-- When `U` decides the domain of the universal function, the wrapper halts
from every configuration exactly when `c` is a total code. -/
theorem wrap_halts_iff (hm : 2 < m)
    (hU : ∀ c n, Stops U.step (0, input2 c n) ↔ (Code.eval (Denumerable.ofNat Code c) n).Dom) :
    (∀ s v, Stops (wrap U m c).step (s, v)) ↔ c ∈ Tot := by
  constructor
  · intro hS n
    by_contra hn
    have hU' : ¬ Stops U.step (0, input2 c n) := fun h => hn ((hU c n).mp h)
    refine not_stops_of_return (f := (wrap U m c).step)
      (S := fun x => x.1 = stR U ∧ x.2 (m + 2) = n) ?_ (stR U, fun _ => n) ⟨rfl, rfl⟩ (hS _ _)
    rintro ⟨s, v⟩ ⟨rfl, hv⟩
    change v (m + 2) = n at hv
    obtain ⟨k₁, h, h₁, -, -, hh⟩ := restart_run (U := U) (c := c) hm v
    rw [hv] at h₁
    obtain ⟨k₂, u', h₂⟩ := budget_loop (c := c) hUt hUr (Nat.zero_le _) hU' h
    refine ⟨k₁ + k₂, _, ?_, by rw [iter_add, h₁]; exact h₂, rfl, ?_⟩
    · rcases Nat.eq_zero_or_pos k₁ with rfl | hk
      · simp [stR] at h₁
      · omega
    · show glue m u' (update h m 0) (m + 2) = n
      rw [glue_high _ _ (by omega), update_of_ne (by omega), hh, hv]
  · intro hc s v
    -- from the restart with preserved input `n`
    have hR : ∀ n, ∀ d v, v (m + 2) = n →
        (∃ T, iter U.step T (0, input2 c n) = none ∧ T ≤ v (m + 1) + 1 + d) →
          Stops (wrap U m c).step (stR U, v) := by
      intro n d
      induction d with
      | zero =>
        intro v hv ⟨T, hT, hTd⟩
        obtain ⟨k₁, h, h₁, hβ, -, -⟩ := restart_run (U := U) (c := c) hm v
        rw [hv] at h₁
        exact stops_of_iter _ h₁ (budget_halt hUt hUr T 0 _ h (Nat.zero_le _) hT (by omega))
      | succ d ih =>
        intro v hv ⟨T, hT, hTd⟩
        obtain ⟨k₁, h, h₁, hβ, hlam, hν⟩ := restart_run (U := U) (c := c) hm v
        rw [hv] at h₁
        rcases budget_out (c := c) hUt hUr (Nat.zero_le _) (input2 c n) h with h₂ | ⟨k₂, u', h₂⟩
        · exact stops_of_iter _ h₁ h₂
        · refine stops_of_iter _ (by rw [iter_add, h₁]; exact h₂) (ih _ ?_ ⟨T, hT, ?_⟩)
          · rw [glue_high _ _ (by omega), update_of_ne (by omega), hν, hv]
          · rw [glue_high _ _ (by omega), update_of_ne (by omega), hlam]
            omega
    rcases stops_or_restart (c := c) hUt hUr s v with h | ⟨k, v', h⟩
    · exact h
    · obtain ⟨T, hT⟩ := (hU c (v' (m + 2))).mpr (hc (v' (m + 2)))
      exact stops_of_iter _ h (hR _ T v' rfl ⟨T, hT, by omega⟩)

end Robust

end Conway

end Collatz.CtFiniteOrbits
