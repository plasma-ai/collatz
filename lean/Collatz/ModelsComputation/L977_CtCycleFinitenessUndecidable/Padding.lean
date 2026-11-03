import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Orbits

/-!
# Padding a three-counter machine with ray states

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `pad M` adds states `s, …, 2 ^ s - 1`, each with the
instruction "increment counter `0` and stay" for every zero pattern, so that
the state count is a power of two (Section 4 of the card's proof). The padded
machine stays in the promise class (`promise_pad`) and has a periodic
configuration exactly when `M` does (`hasPeriodic_pad`).
-/

namespace Collatz.CtCycleFiniteness

/-- The eight zero patterns of three counters. -/
def pats3 : List (List Bool) :=
  [[false, false, false], [false, false, true], [false, true, false], [false, true, true],
    [true, false, false], [true, false, true], [true, true, false], [true, true, true]]

/-- The ray instructions of a state: increment counter `0` and stay. -/
def rayInstrs (q : ℕ) : List Instr := pats3.map fun u => (q, u, 0, 2, q)

/-- Pad a machine to `2 ^ s` states with ray states. -/
def pad (M : Machine) : Machine :=
  (2 ^ M.1, M.2 ++ (List.range (2 ^ M.1 - M.1)).flatMap fun d => rayInstrs (M.1 + d))

lemma pattern_mem_pats3 (c : Fin 3 → ℕ) : pattern c ∈ pats3 := by
  simp only [pattern, List.ofFn_succ, List.ofFn_zero]
  rcases Nat.eq_zero_or_pos (c 0) with h0 | h0 <;>
  rcases Nat.eq_zero_or_pos (c 1) with h1 | h1 <;>
  rcases Nat.eq_zero_or_pos (c 2) with h2 | h2 <;>
  simp [pats3, h0, h1, h2, Fin.succ, Fin.isValue]

lemma lt_two_pow_self' (s : ℕ) : s < 2 ^ s := Nat.lt_two_pow_self

variable {M : Machine}

lemma mem_pad {ι : Instr} : ι ∈ (pad M).2 ↔ ι ∈ M.2 ∨
    ∃ d < 2 ^ M.1 - M.1, ∃ u ∈ pats3, ι = (M.1 + d, u, 0, 2, M.1 + d) := by
  simp only [pad, List.mem_append, List.mem_flatMap, List.mem_range, rayInstrs, List.mem_map]
  constructor
  · rintro (h | ⟨d, hd, u, hu, rfl⟩)
    · exact Or.inl h
    · exact Or.inr ⟨d, hd, u, hu, rfl⟩
  · rintro (h | ⟨d, hd, u, hu, rfl⟩)
    · exact Or.inl h
    · exact Or.inr ⟨d, hd, u, hu, rfl⟩

variable (hM : Promise 3 M)
include hM

lemma wf_pad : WellFormed 3 (pad M) := by
  have hlt := lt_two_pow_self' M.1
  intro ι hι
  rcases mem_pad.mp hι with h | ⟨d, hd, u, hu, rfl⟩
  · obtain ⟨h1, h2, h3, h4, h5, h6⟩ := hM.1 ι h
    exact ⟨by simp only [pad]; omega, by simp only [pad]; omega, h3, h4, h5, h6⟩
  · refine ⟨by simp only [pad, Instr.src]; omega, by simp only [pad, Instr.tgt]; omega,
      by simp [Instr.ctr], by simp [Instr.op], ?_, by simp [Instr.op]⟩
    simp only [Instr.pat]
    simp only [pats3, List.mem_cons, List.mem_nil_iff, or_false] at hu
    rcases hu with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> rfl

lemma cd_pad : CompleteDet 3 (pad M) := by
  intro q hq c
  rcases Nat.lt_or_ge q M.1 with hqs | hqs
  · obtain ⟨ι, ⟨hι, hs, hp⟩, huniq⟩ := hM.2.1 q hqs c
    refine ⟨ι, ⟨mem_pad.mpr (Or.inl hι), hs, hp⟩, ?_⟩
    rintro ι' ⟨hι', hs', hp'⟩
    rcases mem_pad.mp hι' with h | ⟨d, hd, u, hu, rfl⟩
    · exact huniq ι' ⟨h, hs', hp'⟩
    · simp only [Instr.src] at hs'
      omega
  · refine ⟨(q, pattern c, 0, 2, q), ⟨mem_pad.mpr (Or.inr ⟨q - M.1, ?_, pattern c,
      pattern_mem_pats3 c, by rw [Nat.add_sub_cancel' hqs]⟩), rfl, rfl⟩, ?_⟩
    · have hq' : q < 2 ^ M.1 := hq
      omega
    · rintro ι' ⟨hι', hs', hp'⟩
      rcases mem_pad.mp hι' with h | ⟨d, hd, u, hu, rfl⟩
      · have := (hM.1 ι' h).1
        omega
      · simp only [Instr.src, Instr.pat] at hs' hp'
        subst hs' hp'
        rfl

/-- The padded machine steps as `M` on the states of `M`. -/
lemma step_pad_lt {q : ℕ} (hq : q < M.1) (c : Fin 3 → ℕ) : step (pad M) (q, c) = step M (q, c) := by
  have hlt := lt_two_pow_self' M.1
  obtain ⟨hmem, hs, hp⟩ := pick_spec hM.2.1 hq c
  have := pick_eq (cd_pad hM) (show q < (pad M).1 by simp only [pad]; omega) c
    (mem_pad.mpr (Or.inl hmem)) hs hp
  simp only [step, this]

/-- A ray state increments counter `0` and stays. -/
lemma step_pad_ge {q : ℕ} (hq₁ : M.1 ≤ q) (hq₂ : q < 2 ^ M.1) (c : Fin 3 → ℕ) :
    step (pad M) (q, c) = (q, fun j : Fin 3 => if (j : ℕ) = 0 then c j + 1 else c j) := by
  have := pick_eq (cd_pad hM) (show q < (pad M).1 from hq₂) c
    ((mem_pad (ι := (q, pattern c, 0, 2, q))).mpr (Or.inr ⟨q - M.1, by omega, pattern c,
      pattern_mem_pats3 c, by rw [Nat.add_sub_cancel' hq₁]⟩)) rfl rfl
  simp only [step, this, Instr.tgt]
  refine Prod.ext rfl (funext fun j => ?_)
  show (if (j : ℕ) = (0 : ℕ) then c j + 2 - 1 else c j) = if (j : ℕ) = 0 then c j + 1 else c j
  split_ifs <;> omega

lemma step_lt_of_lt {q : ℕ} (hq : q < M.1) (c : Fin 3 → ℕ) : (step M (q, c)).1 < M.1 := by
  obtain ⟨hmem, -, -⟩ := pick_spec hM.2.1 hq c
  exact (hM.1 _ hmem).2.1

lemma inj_pad : StepInjective 3 (pad M) := by
  intro q₁ hq₁ q₂ hq₂ c₁ c₂ heq
  simp only [pad] at hq₁ hq₂
  rcases Nat.lt_or_ge q₁ M.1 with h₁ | h₁ <;> rcases Nat.lt_or_ge q₂ M.1 with h₂ | h₂
  · rw [step_pad_lt hM h₁, step_pad_lt hM h₂] at heq
    exact hM.2.2 q₁ h₁ q₂ h₂ c₁ c₂ heq
  · rw [step_pad_lt hM h₁, step_pad_ge hM h₂ hq₂] at heq
    have := congrArg Prod.fst heq
    have := step_lt_of_lt hM h₁ c₁
    simp only at *
    omega
  · rw [step_pad_ge hM h₁ hq₁, step_pad_lt hM h₂] at heq
    have := congrArg Prod.fst heq
    have := step_lt_of_lt hM h₂ c₂
    simp only at *
    omega
  · rw [step_pad_ge hM h₁ hq₁, step_pad_ge hM h₂ hq₂] at heq
    obtain ⟨hq, hc⟩ := Prod.ext_iff.mp heq
    refine ⟨hq, funext fun j => ?_⟩
    have := congrFun hc j
    simp only at this
    split_ifs at this <;> omega

/-- The padded machine is in the promise class. -/
lemma promise_pad : Promise 3 (pad M) := ⟨wf_pad hM, cd_pad hM, inj_pad hM⟩

/-- From a state of `M`, the padded machine runs `M`'s orbit. -/
lemma iterate_pad_lt (k : ℕ) {q : ℕ} (hq : q < M.1) (c : Fin 3 → ℕ) :
    (step (pad M))^[k] (q, c) = (step M)^[k] (q, c) := by
  induction k generalizing q c with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, step_pad_lt hM hq]
    have hz : step M (q, c) = ((step M (q, c)).1, (step M (q, c)).2) := rfl
    rw [hz]
    exact ih (step_lt_of_lt hM hq c) _

/-- From a ray state, counter `0` grows by one at every step. -/
lemma iterate_pad_ge (k : ℕ) {q : ℕ} (hq₁ : M.1 ≤ q) (hq₂ : q < 2 ^ M.1) (c : Fin 3 → ℕ) :
    (step (pad M))^[k] (q, c) = (q, fun j : Fin 3 => if (j : ℕ) = 0 then c j + k else c j) := by
  induction k generalizing c with
  | zero =>
    refine Prod.ext rfl (funext fun j => ?_)
    simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, step_pad_ge hM hq₁ hq₂, ih]
    refine Prod.ext rfl (funext fun j => ?_)
    simp only
    split_ifs <;> omega

/-- The padded machine has a periodic configuration exactly when `M` does. -/
lemma hasPeriodic_pad : HasPeriodicConfig 3 (pad M) ↔ HasPeriodicConfig 3 M := by
  constructor
  · rintro ⟨q, hq, c, t, ht, hper⟩
    simp only [pad] at hq
    rcases Nat.lt_or_ge q M.1 with hqs | hqs
    · rw [iterate_pad_lt hM t hqs] at hper
      exact ⟨q, hqs, c, t, ht, hper⟩
    · rw [iterate_pad_ge hM t hqs hq] at hper
      have := congrFun (congrArg Prod.snd hper) 0
      simp at this
      omega
  · rintro ⟨q, hq, c, t, ht, hper⟩
    refine ⟨q, by simp only [pad]; have := lt_two_pow_self' M.1; omega, c, t, ht, ?_⟩
    rw [iterate_pad_lt hM t hq]
    exact hper

end Collatz.CtCycleFiniteness
