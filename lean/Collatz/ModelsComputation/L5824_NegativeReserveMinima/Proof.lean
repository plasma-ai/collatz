/-
Collatz/ModelsComputation/L5824_NegativeReserveMinima/Proof.lean -- proof of
claim L5824.

Wiki claim: wiki/theory/models_computation/L5824_negative_reserve_minima (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Potential: one step of each letter at a shadow `c ≤ -3` keeps `c' ≤ -3`
  and does not increase `v (2/3)^s` (`step_potential`); induction along the
  word gives `word_potential`, and the split-path form is
  `claim_potential`.
* Finiteness: from `c ≤ -5` every `P` and every `U` shrinks the potential
  by a factor `14/15` (`step_off`, `word_off`) while the potential stays
  at least `4 (2/3)^S` for final charge `≤ S`, which bounds `#P + #U`
  and, through `length + s ≤ 5 #(P,U)` and a lower bound on `s`, the word
  length (`off_length_bound`, `off_finite`). At `-2`, `-3`, `-4` the first
  letters are forced into this range (`finite_m2`, `finite_m3_reduced`,
  `finite_m4_reduced`), and the initial zero-charge loops are stripped by
  `loop_decompose`.
* Transfer: guards agree between an integer `Y` and its shadow while the
  3-adic valuation of `Y - c` outlasts the divisions (`transfer`), with
  the affine law `y' - c' = (2^b/3^a)(Y - c)`; the guard-free offset bound
  `D / alpha ≤ E_a = (1/3)(3/2)^a` is `affine`.
* Minima: the charge `s` of a legal word is `≥ 0` (shadow `-3`) or `≥ -1`
  (shadow `-4`); charge `0` and `-1` words end on the cycle with an
  explicit multiplier (`mult_zero`, `mult_neg_one`), and every other word
  has multiplier at least `4/3 (8/9)^n` (`ratio_nat`, `mult_ge`) so the
  offset bound makes its endpoint larger (`neg3_lower`, `neg4_lower`,
  with the small-`K` inequalities `neg3_phi`, `neg4_psi`, `neg4_alpha0`).
  The minimum is attained by `(UV)^⌊K/2⌋` and by `V (UV)^⌊(K-1)/2⌋`
  (`run_loopUV`, `neg4_attain`).
-/
import Collatz.ModelsComputation.L5824_NegativeReserveMinima.Statement

namespace Collatz.L5824

instance instFintypeLetterL5824 : Fintype Letter :=
  ⟨{Letter.P, Letter.U, Letter.V}, fun x => by cases x <;> simp⟩

/-! Words: running, appending, and the charges -/

theorem run_append (w₁ w₂ : List Letter) (y : ℤ) :
    run (w₁ ++ w₂) y = (run w₁ y).bind (run w₂) := by
  induction w₁ generalizing y with
  | nil => simp [run]
  | cons l w ih =>
    simp only [List.cons_append, run]
    cases step l y <;> simp [ih]

theorem wordA_append (w₁ w₂ : List Letter) : wordA (w₁ ++ w₂) = wordA w₁ + wordA w₂ := by
  simp [wordA]

theorem wordB_append (w₁ w₂ : List Letter) : wordB (w₁ ++ w₂) = wordB w₁ + wordB w₂ := by
  simp [wordB]

theorem wordS_append (w₁ w₂ : List Letter) : wordS (w₁ ++ w₂) = wordS w₁ + wordS w₂ := by
  simp only [wordS, wordA_append, wordB_append]
  push_cast
  ring

theorem wordA_cons (l : Letter) (w : List Letter) : wordA (l :: w) = l.a + wordA w := by
  simp [wordA]

theorem wordB_cons (l : Letter) (w : List Letter) : wordB (l :: w) = l.b + wordB w := by
  simp [wordB]

theorem wordS_cons (l : Letter) (w : List Letter) :
    wordS (l :: w) = (2 * (l.b : ℤ) - 3 * l.a) + wordS w := by
  simp only [wordS, wordA_cons, wordB_cons]
  push_cast
  ring

theorem step_U_some {y y' : ℤ} (h : step .U y = some y') : y % 3 = 0 ∧ 3 * y' = 4 * y := by
  simp only [step] at h
  split_ifs at h with h1
  · cases h
    omega

theorem step_V_some {y y' : ℤ} (h : step .V y = some y') : y % 3 = 2 ∧ 3 * y' = 2 * y - 1 := by
  simp only [step] at h
  split_ifs at h with h1
  · cases h
    omega

theorem step_U_of {y : ℤ} (h : y % 3 = 0) : step .U y = some (4 * y / 3) := by
  simp [step, h]

theorem step_V_of {y : ℤ} (h : y % 3 = 2) : step .V y = some ((2 * y - 1) / 3) := by
  simp [step, h]

/-! The nonincreasing potential -/

theorem potential_add (c m n : ℤ) : potential c (m + n) = potential c m * (2 / 3) ^ n := by
  unfold potential
  rw [zpow_add₀ (by norm_num), mul_assoc]

theorem potential_zero (c : ℤ) : potential c 0 = -((c : ℚ) + 1) := by
  simp [potential]

theorem step_potential {l : Letter} {c c' : ℤ} (hc : c ≤ -3) (h : step l c = some c') :
    c' ≤ -3 ∧ potential c' (2 * (l.b : ℤ) - 3 * l.a) ≤ potential c 0 := by
  have hc' : (c : ℚ) ≤ -3 := by exact_mod_cast hc
  cases l with
  | P =>
    simp only [step, Option.some.injEq] at h
    subst h
    refine ⟨by omega, ?_⟩
    simp only [potential, Letter.a, Letter.b]
    norm_num
    linarith
  | U =>
    obtain ⟨h1, h2⟩ := step_U_some h
    refine ⟨by omega, ?_⟩
    have h3 : (3 : ℚ) * c' = 4 * c := by exact_mod_cast h2
    simp only [potential, Letter.a, Letter.b]
    norm_num
    linarith
  | V =>
    obtain ⟨h1, h2⟩ := step_V_some h
    refine ⟨by omega, ?_⟩
    have h3 : (3 : ℚ) * c' = 2 * c - 1 := by exact_mod_cast h2
    simp only [potential, Letter.a, Letter.b]
    norm_num
    linarith

theorem word_potential (w : List Letter) :
    ∀ c c' : ℤ, c ≤ -3 → run w c = some c' →
      c' ≤ -3 ∧ potential c' (wordS w) ≤ potential c 0 := by
  induction w with
  | nil =>
    intro c c' hc h
    simp only [run, Option.some.injEq] at h
    subst h
    exact ⟨hc, by simp [wordS, wordA, wordB]⟩
  | cons l w ih =>
    intro c c' hc h
    simp only [run] at h
    cases hs : step l c with
    | none => simp [hs] at h
    | some c₁ =>
      rw [hs] at h
      simp only [Option.bind_some] at h
      obtain ⟨hc₁, hp₁⟩ := step_potential hc hs
      obtain ⟨hc', hp'⟩ := ih c₁ c' hc₁ h
      refine ⟨hc', ?_⟩
      rw [wordS_cons, add_comm, potential_add]
      have hpos : (0 : ℚ) ≤ (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a) := by positivity
      calc potential c' (wordS w) * (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a)
          ≤ potential c₁ 0 * (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a) :=
            mul_le_mul_of_nonneg_right hp' hpos
        _ = potential c₁ (2 * (l.b : ℤ) - 3 * l.a) := by
            rw [← potential_add, zero_add]
        _ ≤ potential c 0 := hp₁

theorem claim_potential : potentialNonincreasing := by
  intro c hc w₁ w₂ c₁ c₂ h₁ h₂
  obtain ⟨hc₁, -⟩ := word_potential w₁ c c₁ hc h₁
  obtain ⟨hc₂, hp⟩ := word_potential w₂ c₁ c₂ hc₁ h₂
  refine ⟨hc₂, ?_⟩
  rw [wordS_append, add_comm, potential_add]
  have hpos : (0 : ℚ) ≤ (2 / 3) ^ (wordS w₁) := by positivity
  calc potential c₂ (wordS w₂) * (2 / 3) ^ (wordS w₁)
      ≤ potential c₁ 0 * (2 / 3) ^ (wordS w₁) := mul_le_mul_of_nonneg_right hp hpos
    _ = potential c₁ (wordS w₁) := by rw [← potential_add, zero_add]

/-! Finiteness off the cycle: the strictly decaying potential -/

/-- Contribution of a letter to the count of `P` and `U`. -/
def Letter.h : Letter → ℕ
  | .P => 1
  | .U => 1
  | .V => 0

/-- The number of letters `P`, `U` of a word. -/
def cntPU (w : List Letter) : ℕ :=
  (w.map Letter.h).sum

theorem cntPU_cons (l : Letter) (w : List Letter) : cntPU (l :: w) = l.h + cntPU w := by
  simp [cntPU]

theorem step_off {l : Letter} {c c' : ℤ} (hc : c ≤ -5) (h : step l c = some c') :
    c' ≤ -5 ∧ potential c' (2 * (l.b : ℤ) - 3 * l.a) ≤ (14 / 15) ^ l.h * potential c 0 := by
  have hc' : (c : ℚ) ≤ -5 := by exact_mod_cast hc
  cases l with
  | P =>
    simp only [step, Option.some.injEq] at h
    subst h
    refine ⟨by omega, ?_⟩
    simp only [potential, Letter.a, Letter.b, Letter.h]
    norm_num
    linarith
  | U =>
    obtain ⟨h1, h2⟩ := step_U_some h
    refine ⟨by omega, ?_⟩
    have h3 : (3 : ℚ) * c' = 4 * c := by exact_mod_cast h2
    have h4 : (c : ℚ) ≤ -6 := by exact_mod_cast (by omega : c ≤ -6)
    simp only [potential, Letter.a, Letter.b, Letter.h]
    norm_num
    linarith
  | V =>
    obtain ⟨h1, h2⟩ := step_V_some h
    refine ⟨by omega, ?_⟩
    have h3 : (3 : ℚ) * c' = 2 * c - 1 := by exact_mod_cast h2
    simp only [potential, Letter.a, Letter.b, Letter.h]
    norm_num
    linarith

theorem word_off (w : List Letter) :
    ∀ c c' : ℤ, c ≤ -5 → run w c = some c' →
      c' ≤ -5 ∧ potential c' (wordS w) ≤ (14 / 15) ^ cntPU w * potential c 0 := by
  induction w with
  | nil =>
    intro c c' hc h
    simp only [run, Option.some.injEq] at h
    subst h
    exact ⟨hc, by simp [wordS, wordA, wordB, cntPU]⟩
  | cons l w ih =>
    intro c c' hc h
    simp only [run] at h
    cases hs : step l c with
    | none => simp [hs] at h
    | some c₁ =>
      rw [hs] at h
      simp only [Option.bind_some] at h
      obtain ⟨hc₁, hp₁⟩ := step_off hc hs
      obtain ⟨hc', hp'⟩ := ih c₁ c' hc₁ h
      refine ⟨hc', ?_⟩
      rw [wordS_cons, add_comm, potential_add, cntPU_cons, pow_add]
      have hpos : (0 : ℚ) ≤ (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a) := by positivity
      have hpos' : (0 : ℚ) ≤ (14 / 15) ^ cntPU w := by positivity
      calc potential c' (wordS w) * (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a)
          ≤ ((14 / 15) ^ cntPU w * potential c₁ 0) * (2 / 3) ^ (2 * (l.b : ℤ) - 3 * l.a) :=
            mul_le_mul_of_nonneg_right hp' hpos
        _ = (14 / 15) ^ cntPU w * potential c₁ (2 * (l.b : ℤ) - 3 * l.a) := by
            rw [mul_assoc, ← potential_add, zero_add]
        _ ≤ (14 / 15) ^ cntPU w * ((14 / 15) ^ l.h * potential c 0) :=
            mul_le_mul_of_nonneg_left hp₁ hpos'
        _ = (14 / 15) ^ l.h * (14 / 15) ^ cntPU w * potential c 0 := by ring

theorem length_add_charge_le (w : List Letter) : (w.length : ℤ) + wordS w ≤ 5 * cntPU w := by
  induction w with
  | nil => simp [wordS, wordA, wordB, cntPU]
  | cons l w ih =>
    rw [wordS_cons, cntPU_cons]
    cases l <;> simp only [Letter.a, Letter.b, Letter.h, List.length_cons] <;> push_cast <;> omega

theorem off_length_bound (c : ℤ) (hc : c ≤ -5) (S : ℤ) :
    ∃ L : ℕ, ∀ (w : List Letter) (c' : ℤ), run w c = some c' → wordS w ≤ S → w.length ≤ L := by
  have hc' : (c : ℚ) ≤ -5 := by exact_mod_cast hc
  have hv0 : (0 : ℚ) < -((c : ℚ) + 1) := by linarith
  have hε : (0 : ℚ) < 4 * (2 / 3) ^ S / -((c : ℚ) + 1) := by positivity
  obtain ⟨N, hN⟩ := exists_pow_lt_of_lt_one hε (show (14 / 15 : ℚ) < 1 by norm_num)
  obtain ⟨T, hT⟩ := pow_unbounded_of_one_lt (-((c : ℚ) + 1)) (show (1 : ℚ) < 3 / 2 by norm_num)
  refine ⟨5 * N + T, fun w c' hw hS => ?_⟩
  obtain ⟨hc'le, hpot⟩ := word_off w c c' hc hw
  obtain ⟨-, hpot2⟩ := word_potential w c c' (by omega) hw
  have hv' : (4 : ℚ) ≤ -((c' : ℚ) + 1) := by
    have : (c' : ℚ) ≤ -5 := by exact_mod_cast hc'le
    linarith
  rw [potential_zero] at hpot hpot2
  have hlen := length_add_charge_le w
  have h1 : cntPU w < N := by
    by_contra hge
    replace hge := not_lt.mp hge
    have h2 : (14 / 15 : ℚ) ^ cntPU w ≤ (14 / 15) ^ N :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hge
    have h3 : (2 / 3 : ℚ) ^ S ≤ (2 / 3) ^ wordS w :=
      zpow_le_zpow_right_of_le_one₀ (by norm_num) (by norm_num) hS
    have h4 : 4 * (2 / 3 : ℚ) ^ S ≤ potential c' (wordS w) := by
      unfold potential
      have : (0 : ℚ) < (2 / 3) ^ S := by positivity
      nlinarith
    have h5 : (14 / 15 : ℚ) ^ cntPU w * -((c : ℚ) + 1) < 4 * (2 / 3) ^ S := by
      calc (14 / 15 : ℚ) ^ cntPU w * -((c : ℚ) + 1)
          ≤ (14 / 15) ^ N * -((c : ℚ) + 1) := mul_le_mul_of_nonneg_right h2 hv0.le
        _ < 4 * (2 / 3) ^ S / -((c : ℚ) + 1) * -((c : ℚ) + 1) :=
            mul_lt_mul_of_pos_right hN hv0
        _ = 4 * (2 / 3) ^ S := div_mul_cancel₀ _ hv0.ne'
    linarith
  have h6 : -(T : ℤ) < wordS w := by
    by_contra hle
    replace hle := not_lt.mp hle
    have h3 : (2 / 3 : ℚ) ^ (-(T : ℤ)) ≤ (2 / 3) ^ wordS w :=
      zpow_le_zpow_right_of_le_one₀ (by norm_num) (by norm_num) hle
    have h7 : (2 / 3 : ℚ) ^ (-(T : ℤ)) = (3 / 2) ^ T := by
      rw [zpow_neg, zpow_natCast, ← inv_pow, inv_div]
    have h8 : potential c' (wordS w) ≤ -((c : ℚ) + 1) := by
      simpa [potential_zero] using hpot2
    have : (0 : ℚ) < (2 / 3) ^ wordS w := by positivity
    unfold potential at h8
    nlinarith
  omega

theorem off_finite (c : ℤ) (hc : c ≤ -5) (S : ℤ) :
    {w : List Letter | (run w c).isSome ∧ wordS w ≤ S}.Finite := by
  obtain ⟨L, hL⟩ := off_length_bound c hc S
  refine (List.finite_length_le Letter L).subset ?_
  rintro w ⟨hw, hS⟩
  obtain ⟨c', h⟩ := Option.isSome_iff_exists.mp hw
  exact hL w c' h hS

/-! Finiteness near the cycle -/

theorem run_cons_of {l : Letter} {c c₁ : ℤ} (w : List Letter) (h : step l c = some c₁) :
    run (l :: w) c = run w c₁ := by
  simp [run, h]

theorem step_P_eq (c : ℤ) : step .P c = some (4 * c + 2) := rfl

theorem step_U_m3 : step .U (-3) = some (-4) := by decide

theorem step_V_m4 : step .V (-4) = some (-3) := by decide

theorem step_U_m4 : step .U (-4) = none := by decide

theorem step_V_m3 : step .V (-3) = none := by decide

theorem step_U_m2 : step .U (-2) = none := by decide

theorem step_V_m2 : step .V (-2) = none := by decide

theorem wordS_P_cons (w : List Letter) : wordS (Letter.P :: w) = 4 + wordS w := by
  rw [wordS_cons]; simp [Letter.a, Letter.b]

theorem wordS_U_cons (w : List Letter) : wordS (Letter.U :: w) = 1 + wordS w := by
  rw [wordS_cons]; simp [Letter.a, Letter.b]

theorem wordS_V_cons (w : List Letter) : wordS (Letter.V :: w) = -1 + wordS w := by
  rw [wordS_cons]; simp [Letter.a, Letter.b]

theorem finite_m2 (S : ℤ) :
    {w : List Letter | (run w (-2)).isSome ∧ wordS w ≤ S}.Finite := by
  have hfin : ((List.cons Letter.P) ''
      {w : List Letter | (run w (-6)).isSome ∧ wordS w ≤ S - 4}).Finite :=
    (off_finite (-6) (by norm_num) (S - 4)).image _
  refine ((Set.finite_singleton ([] : List Letter)).union hfin).subset ?_
  rintro w ⟨hw, hS⟩
  cases w with
  | nil => exact Or.inl rfl
  | cons l t =>
    right
    cases l with
    | P =>
      rw [run_cons_of t (step_P_eq (-2))] at hw
      rw [wordS_P_cons] at hS
      exact ⟨t, ⟨by simpa using hw, by omega⟩, rfl⟩
    | U => simp [run, step_U_m2] at hw
    | V => simp [run, step_V_m2] at hw

/-- The words from `-3` that do not begin with the loop `UV`. -/
theorem finite_m3_reduced (S : ℤ) :
    {w : List Letter | (run w (-3)).isSome ∧ wordS w ≤ S ∧
      ¬ List.IsPrefix [Letter.U, Letter.V] w}.Finite := by
  have h1 : ((List.cons Letter.P) ''
      {w : List Letter | (run w (-10)).isSome ∧ wordS w ≤ S - 4}).Finite :=
    (off_finite (-10) (by norm_num) (S - 4)).image _
  have h2 : ((fun t => Letter.U :: Letter.P :: t) ''
      {w : List Letter | (run w (-14)).isSome ∧ wordS w ≤ S - 5}).Finite :=
    (off_finite (-14) (by norm_num) (S - 5)).image _
  refine ((((Set.finite_singleton ([] : List Letter)).union
    (Set.finite_singleton [Letter.U])).union h1).union h2).subset ?_
  rintro w ⟨hw, hS, hn⟩
  cases w with
  | nil => exact Or.inl (Or.inl (Or.inl rfl))
  | cons l t =>
    cases l with
    | P =>
      rw [run_cons_of t (step_P_eq (-3))] at hw
      rw [wordS_P_cons] at hS
      exact Or.inl (Or.inr ⟨t, ⟨by simpa using hw, by omega⟩, rfl⟩)
    | V => simp [run, step_V_m3] at hw
    | U =>
      rw [run_cons_of t step_U_m3] at hw
      rw [wordS_U_cons] at hS
      cases t with
      | nil => exact Or.inl (Or.inl (Or.inr rfl))
      | cons l₂ t₂ =>
        cases l₂ with
        | P =>
          rw [run_cons_of t₂ (step_P_eq (-4))] at hw
          rw [wordS_P_cons] at hS
          exact Or.inr ⟨t₂, ⟨by simpa using hw, by omega⟩, rfl⟩
        | U => simp [run, step_U_m4] at hw
        | V => exact absurd ⟨t₂, rfl⟩ hn

/-- The words from `-4` that do not begin with the loop `VU`. -/
theorem finite_m4_reduced (S : ℤ) :
    {w : List Letter | (run w (-4)).isSome ∧ wordS w ≤ S ∧
      ¬ List.IsPrefix [Letter.V, Letter.U] w}.Finite := by
  have h1 : ((List.cons Letter.P) ''
      {w : List Letter | (run w (-14)).isSome ∧ wordS w ≤ S - 4}).Finite :=
    (off_finite (-14) (by norm_num) (S - 4)).image _
  have h2 : ((fun t => Letter.V :: Letter.P :: t) ''
      {w : List Letter | (run w (-10)).isSome ∧ wordS w ≤ S - 3}).Finite :=
    (off_finite (-10) (by norm_num) (S - 3)).image _
  refine ((((Set.finite_singleton ([] : List Letter)).union
    (Set.finite_singleton [Letter.V])).union h1).union h2).subset ?_
  rintro w ⟨hw, hS, hn⟩
  cases w with
  | nil => exact Or.inl (Or.inl (Or.inl rfl))
  | cons l t =>
    cases l with
    | P =>
      rw [run_cons_of t (step_P_eq (-4))] at hw
      rw [wordS_P_cons] at hS
      exact Or.inl (Or.inr ⟨t, ⟨by simpa using hw, by omega⟩, rfl⟩)
    | U => simp [run, step_U_m4] at hw
    | V =>
      rw [run_cons_of t step_V_m4] at hw
      rw [wordS_V_cons] at hS
      cases t with
      | nil => exact Or.inl (Or.inl (Or.inr rfl))
      | cons l₂ t₂ =>
        cases l₂ with
        | P =>
          rw [run_cons_of t₂ (step_P_eq (-3))] at hw
          rw [wordS_P_cons] at hS
          exact Or.inr ⟨t₂, ⟨by simpa using hw, by omega⟩, rfl⟩
        | U => exact absurd ⟨t₂, rfl⟩ hn
        | V => simp [run, step_V_m3] at hw

/-- Removing initial repetitions of a zero-charge loop. -/
theorem loop_decompose (L : List Letter) (hL : L ≠ []) (c : ℤ) (hrun : run L c = some c)
    (hS : wordS L = 0) :
    ∀ w : List Letter, (run w c).isSome →
      ∃ (j : ℕ) (w' : List Letter), w = (List.replicate j L).flatten ++ w' ∧
        (run w' c).isSome ∧ wordS w' = wordS w ∧ ¬ List.IsPrefix L w' := by
  intro w
  induction' hn : w.length using Nat.strong_induction_on with n ih generalizing w
  intro hw
  by_cases hp : List.IsPrefix L w
  · obtain ⟨w₁, rfl⟩ := hp
    rw [run_append, hrun, Option.bind_some] at hw
    have hlt : w₁.length < n := by
      rw [← hn, List.length_append]
      have := List.length_pos_of_ne_nil hL
      omega
    obtain ⟨j, w', h1, h2, h3, h4⟩ := ih w₁.length hlt w₁ rfl hw
    refine ⟨j + 1, w', ?_, h2, ?_, h4⟩
    · rw [h1, List.replicate_succ, List.flatten_cons, List.append_assoc]
    · rw [h3, wordS_append, hS, zero_add]
  · exact ⟨0, w, by simp, hw, rfl, hp⟩

theorem claim_finiteOnCycle : finiteOnCycle := by
  intro S
  constructor
  · refine ⟨_, finite_m3_reduced S, fun w hw hS => ?_⟩
    have hrun : run [Letter.U, Letter.V] (-3) = some (-3) := by decide
    obtain ⟨j, w', h1, h2, h3, h4⟩ :=
      loop_decompose [Letter.U, Letter.V] (by simp) (-3) hrun (by decide) w hw
    exact ⟨j, w', h1, h2, by omega, h4⟩
  · refine ⟨_, finite_m4_reduced S, fun w hw hS => ?_⟩
    have hrun : run [Letter.V, Letter.U] (-4) = some (-4) := by decide
    obtain ⟨j, w', h1, h2, h3, h4⟩ :=
      loop_decompose [Letter.V, Letter.U] (by simp) (-4) hrun (by decide) w hw
    exact ⟨j, w', h1, h2, by omega, h4⟩

theorem claim_finiteOffCycle : finiteOffCycle := by
  intro c hc h3 h4 S
  by_cases h : c ≤ -5
  · exact off_finite c h S
  · obtain rfl : c = -2 := by omega
    exact finite_m2 S

/-! Shadow transfer and the affine offset bound -/

/-- The multiplier `2^b / 3^a` of a word. -/
noncomputable def mult (w : List Letter) : ℚ :=
  (2 : ℚ) ^ wordB w / 3 ^ wordA w

theorem mult_cons (l : Letter) (w : List Letter) :
    mult (l :: w) = (2 : ℚ) ^ l.b / 3 ^ l.a * mult w := by
  unfold mult
  rw [wordA_cons, wordB_cons, pow_add, pow_add]
  field_simp

theorem mult_nil : mult [] = 1 := by simp [mult, wordA, wordB]

theorem mult_pos (w : List Letter) : 0 < mult w := by
  unfold mult; positivity

/-- Guards agree between an integer and its shadow while the 3-adic
valuation of their difference outlasts the divisions. -/
theorem transfer (w : List Letter) :
    ∀ (k : ℕ) (y c y' : ℤ), (3 : ℤ) ^ k ∣ y - c → wordA w ≤ k → run w y = some y' →
      ∃ c' : ℤ, run w c = some c' ∧ ((y' : ℚ) - c') = mult w * ((y : ℚ) - c) := by
  induction w with
  | nil =>
    intro k y c y' _ _ h
    simp only [run, Option.some.injEq] at h
    subst h
    exact ⟨c, rfl, by simp [mult_nil]⟩
  | cons l w ih =>
    intro k y c y' hd hA h
    simp only [run] at h
    cases hs : step l y with
    | none => simp [hs] at h
    | some y₁ =>
      rw [hs] at h
      simp only [Option.bind_some] at h
      cases l with
      | P =>
        simp only [step, Option.some.injEq] at hs
        subst hs
        have hd1 : (3 : ℤ) ^ k ∣ (4 * y + 2) - (4 * c + 2) := by
          have : (4 * y + 2) - (4 * c + 2) = 4 * (y - c) := by ring
          rw [this]
          exact Dvd.dvd.mul_left hd 4
        rw [wordA_cons] at hA
        obtain ⟨c', hc', hq⟩ := ih k _ (4 * c + 2) y' hd1 (by simpa [Letter.a] using hA) h
        refine ⟨c', ?_, ?_⟩
        · rw [run_cons_of w (step_P_eq c)]; exact hc'
        · rw [mult_cons, hq]
          push_cast
          simp only [Letter.a, Letter.b]
          norm_num
          ring
      | U =>
        obtain ⟨h1, h2⟩ := step_U_some hs
        rw [wordA_cons] at hA
        simp only [Letter.a] at hA
        obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
        obtain ⟨t, ht⟩ := hd
        have ht' : y - c = 3 * (3 ^ k' * t) := by rw [ht, pow_succ]; ring
        generalize hm : 3 ^ k' * t = m at ht'
        have hc3 : c % 3 = 0 := by omega
        have hd1 : (3 : ℤ) ^ k' ∣ y₁ - 4 * c / 3 := by
          refine ⟨4 * t, ?_⟩
          have : (3 : ℤ) ^ k' * (4 * t) = 4 * (3 ^ k' * t) := by ring
          rw [this, hm]
          omega
        obtain ⟨c', hc', hq⟩ := ih k' y₁ (4 * c / 3) y' hd1 (by omega) h
        refine ⟨c', ?_, ?_⟩
        · rw [run_cons_of w (step_U_of hc3)]; exact hc'
        · have e1 : (3 : ℚ) * y₁ = 4 * y := by exact_mod_cast h2
          have e2 : (3 : ℚ) * ((4 * c / 3 : ℤ) : ℚ) = 4 * c := by
            exact_mod_cast (by omega : 3 * (4 * c / 3) = 4 * c)
          have e3 : (y₁ : ℚ) - ((4 * c / 3 : ℤ) : ℚ) = 4 / 3 * ((y : ℚ) - c) := by linarith
          rw [mult_cons, hq, e3]
          simp only [Letter.a, Letter.b]
          norm_num
          ring
      | V =>
        obtain ⟨h1, h2⟩ := step_V_some hs
        rw [wordA_cons] at hA
        simp only [Letter.a] at hA
        obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
        obtain ⟨t, ht⟩ := hd
        have ht' : y - c = 3 * (3 ^ k' * t) := by rw [ht, pow_succ]; ring
        generalize hm : 3 ^ k' * t = m at ht'
        have hc3 : c % 3 = 2 := by omega
        have hd1 : (3 : ℤ) ^ k' ∣ y₁ - (2 * c - 1) / 3 := by
          refine ⟨2 * t, ?_⟩
          have : (3 : ℤ) ^ k' * (2 * t) = 2 * (3 ^ k' * t) := by ring
          rw [this, hm]
          omega
        obtain ⟨c', hc', hq⟩ := ih k' y₁ ((2 * c - 1) / 3) y' hd1 (by omega) h
        refine ⟨c', ?_, ?_⟩
        · rw [run_cons_of w (step_V_of hc3)]; exact hc'
        · have e1 : (3 : ℚ) * y₁ = 2 * y - 1 := by exact_mod_cast h2
          have e2 : (3 : ℚ) * (((2 * c - 1) / 3 : ℤ) : ℚ) = 2 * c - 1 := by
            exact_mod_cast (by omega : 3 * ((2 * c - 1) / 3) = 2 * c - 1)
          have e3 : (y₁ : ℚ) - (((2 * c - 1) / 3 : ℤ) : ℚ) = 2 / 3 * ((y : ℚ) - c) := by linarith
          rw [mult_cons, hq, e3]
          simp only [Letter.a, Letter.b]
          norm_num
          ring

/-- The normalized offset bound `E_a = (1/3) (3/2)^a`. -/
noncomputable def offE (a : ℕ) : ℚ :=
  (1 / 3) * (3 / 2) ^ a

theorem offE_ge (a : ℕ) : 1 / 3 ≤ offE a := by
  unfold offE
  have := one_le_pow₀ (show (1 : ℚ) ≤ 3 / 2 by norm_num) (n := a)
  linarith

theorem offE_succ (a : ℕ) : offE (1 + a) = 3 / 2 * offE a := by
  unfold offE
  rw [pow_add]
  ring

theorem offE_mono {a K : ℕ} (h : a ≤ K) : offE a ≤ offE K := by
  unfold offE
  have := pow_le_pow_right₀ (show (1 : ℚ) ≤ 3 / 2 by norm_num) h
  linarith

/-- A word acts as `w ↦ α w - D` in the coordinate `y + 1`, with the offset
`D / α` at most `E_a`, whatever the number of letters `P`. -/
theorem affine (w : List Letter) :
    ∀ y y' : ℤ, run w y = some y' →
      ∃ D : ℚ, 0 ≤ D ∧ D ≤ mult w * offE (wordA w) ∧
        (y' : ℚ) + 1 = mult w * ((y : ℚ) + 1) - D := by
  induction w with
  | nil =>
    intro y y' h
    simp only [run, Option.some.injEq] at h
    subst h
    exact ⟨0, le_refl _, by simp [mult_nil, wordA]; linarith [offE_ge 0], by simp [mult_nil]⟩
  | cons l w ih =>
    intro y y' h
    simp only [run] at h
    cases hs : step l y with
    | none => simp [hs] at h
    | some y₁ =>
      rw [hs] at h
      simp only [Option.bind_some] at h
      obtain ⟨D, hD0, hD1, hD2⟩ := ih y₁ y' h
      have hα := mult_pos w
      have he := offE_ge (wordA w)
      have h3 := mul_le_mul_of_nonneg_left he hα.le
      cases l with
      | P =>
        simp only [step, Option.some.injEq] at hs
        subst hs
        refine ⟨mult w + D, by positivity, ?_, ?_⟩
        · rw [mult_cons, wordA_cons]
          simp only [Letter.a, Letter.b, zero_add]
          norm_num
          nlinarith
        · rw [mult_cons, hD2]
          simp only [Letter.a, Letter.b]
          push_cast
          norm_num
          ring
      | U =>
        obtain ⟨h1, h2⟩ := step_U_some hs
        have e1 : (3 : ℚ) * y₁ = 4 * y := by exact_mod_cast h2
        refine ⟨mult w / 3 + D, by positivity, ?_, ?_⟩
        · rw [mult_cons, wordA_cons]
          simp only [Letter.a, Letter.b]
          rw [offE_succ]
          norm_num
          nlinarith
        · rw [mult_cons, hD2]
          simp only [Letter.a, Letter.b]
          norm_num
          have : (y₁ : ℚ) = 4 * y / 3 := by linarith
          rw [this]
          ring
      | V =>
        obtain ⟨h1, h2⟩ := step_V_some hs
        have e1 : (3 : ℚ) * y₁ = 2 * y - 1 := by exact_mod_cast h2
        refine ⟨D, hD0, ?_, ?_⟩
        · rw [mult_cons, wordA_cons]
          simp only [Letter.a, Letter.b]
          rw [offE_succ]
          norm_num
          nlinarith
        · rw [mult_cons, hD2]
          simp only [Letter.a, Letter.b]
          norm_num
          have : (y₁ : ℚ) = (2 * y - 1) / 3 := by linarith
          rw [this]
          ring

/-! Arithmetic of the multipliers -/

theorem ratio_nat (n a b : ℕ) (ha : a ≤ 2 * n + 2) (hb : 3 * a + 1 ≤ 2 * b)
    (he : a % 2 = 0 → 3 * a + 2 ≤ 2 * b) : 4 * 8 ^ n * 3 ^ a ≤ 3 * 2 ^ b * 9 ^ n := by
  have h89 : ∀ d : ℕ, 8 ^ d ≤ 9 ^ d := fun d => Nat.pow_le_pow_left (by norm_num) d
  rcases Nat.even_or_odd' a with ⟨i, rfl | rfl⟩
  · have hb' := he (by omega)
    obtain ⟨e, rfl⟩ : ∃ e, b = 3 * i + 1 + e := ⟨b - (3 * i + 1), by omega⟩
    have p2 : (2 : ℕ) ^ (3 * i + 1 + e) = 8 ^ i * 2 * 2 ^ e := by
      rw [pow_add, pow_add, pow_mul]; norm_num
    have h2 : 1 ≤ 2 ^ e := Nat.one_le_two_pow
    by_cases hi : i ≤ n
    · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hi
      have e9 : (3 : ℕ) ^ (2 * i) = 9 ^ i := by rw [pow_mul]; norm_num
      have key : 4 * 8 ^ d ≤ 6 * 2 ^ e * 9 ^ d := by
        have h3 : 9 ^ d ≤ 2 ^ e * 9 ^ d := Nat.le_mul_of_pos_left _ (by positivity)
        have := h89 d
        have h4 : 4 * 8 ^ d ≤ 6 * (2 ^ e * 9 ^ d) := by omega
        calc 4 * 8 ^ d ≤ 6 * (2 ^ e * 9 ^ d) := h4
          _ = 6 * 2 ^ e * 9 ^ d := by ring
      rw [e9, p2]
      calc 4 * 8 ^ (i + d) * 9 ^ i = (8 ^ i * 9 ^ i) * (4 * 8 ^ d) := by ring
        _ ≤ (8 ^ i * 9 ^ i) * (6 * 2 ^ e * 9 ^ d) := Nat.mul_le_mul_left _ key
        _ = 3 * (8 ^ i * 2 * 2 ^ e) * 9 ^ (i + d) := by ring
    · obtain rfl : i = n + 1 := by omega
      have e9 : (3 : ℕ) ^ (2 * (n + 1)) = 9 ^ n * 9 := by rw [mul_add, pow_add, pow_mul]; norm_num
      have p2' : (2 : ℕ) ^ (3 * (n + 1) + 1 + e) = 8 ^ n * 16 * 2 ^ e := by
        rw [pow_add, pow_add, mul_add, pow_add, pow_mul]; norm_num; ring
      rw [e9, p2']
      calc 4 * 8 ^ n * (9 ^ n * 9) = (8 ^ n * 9 ^ n) * 36 := by ring
        _ ≤ (8 ^ n * 9 ^ n) * (48 * 2 ^ e) := Nat.mul_le_mul_left _ (by omega)
        _ = 3 * (8 ^ n * 16 * 2 ^ e) * 9 ^ n := by ring
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (show i ≤ n by omega)
    obtain ⟨e, rfl⟩ : ∃ e, b = 3 * i + 2 + e := ⟨b - (3 * i + 2), by omega⟩
    have p2 : (2 : ℕ) ^ (3 * i + 2 + e) = 8 ^ i * 4 * 2 ^ e := by
      rw [pow_add, pow_add, pow_mul]; norm_num
    have e9 : (3 : ℕ) ^ (2 * i + 1) = 9 ^ i * 3 := by rw [pow_succ, pow_mul]; norm_num
    have key : 8 ^ d ≤ 2 ^ e * 9 ^ d := by
      have h3 : 9 ^ d ≤ 2 ^ e * 9 ^ d := Nat.le_mul_of_pos_left _ (by positivity)
      have := h89 d
      omega
    rw [e9, p2]
    calc 4 * 8 ^ (i + d) * (9 ^ i * 3) = (8 ^ i * 9 ^ i) * (12 * 8 ^ d) := by ring
      _ ≤ (8 ^ i * 9 ^ i) * (12 * (2 ^ e * 9 ^ d)) := Nat.mul_le_mul_left _ (by omega)
      _ = 3 * (8 ^ i * 4 * 2 ^ e) * 9 ^ (i + d) := by ring

/-- If the charge is at least one, the multiplier is at least `4/3 (8/9)^n`
(`n ≥ (a-2)/2`). -/
theorem mult_ge {w : List Letter} {n : ℕ} (hA : wordA w ≤ 2 * n + 2) (hs : 1 ≤ wordS w) :
    4 / 3 * (8 / 9 : ℚ) ^ n ≤ mult w := by
  unfold wordS at hs
  have h := ratio_nat n (wordA w) (wordB w) hA (by omega) (by omega)
  have h' : (4 : ℚ) * 8 ^ n * 3 ^ wordA w ≤ 3 * 2 ^ wordB w * 9 ^ n := by exact_mod_cast h
  unfold mult
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith

theorem mult_zero {w : List Letter} (h : wordS w = 0) :
    wordA w % 2 = 0 ∧ mult w = (8 / 9) ^ (wordA w / 2) := by
  unfold wordS at h
  have hA2 : wordA w % 2 = 0 := by omega
  obtain ⟨j, hj⟩ : ∃ j, wordA w = 2 * j := ⟨wordA w / 2, by omega⟩
  have hB : wordB w = 3 * j := by omega
  refine ⟨hA2, ?_⟩
  unfold mult
  rw [hj, hB, show 2 * j / 2 = j by omega, pow_mul, pow_mul, ← div_pow]
  norm_num

theorem mult_neg_one {w : List Letter} (h : wordS w = -1) :
    wordA w % 2 = 1 ∧ mult w = 2 / 3 * (8 / 9) ^ (wordA w / 2) := by
  unfold wordS at h
  have hA2 : wordA w % 2 = 1 := by omega
  obtain ⟨j, hj⟩ : ∃ j, wordA w = 2 * j + 1 := ⟨wordA w / 2, by omega⟩
  have hB : wordB w = 3 * j + 1 := by omega
  refine ⟨hA2, ?_⟩
  unfold mult
  rw [hj, hB, show (2 * j + 1) / 2 = j by omega, pow_succ, pow_succ, pow_mul, pow_mul]
  rw [show (2 : ℚ) ^ 3 = 8 by norm_num, show (3 : ℚ) ^ 2 = 9 by norm_num, div_pow]
  field_simp

theorem pow3_ge (n : ℕ) : 8 + 4 * offE (n + 3) ≤ (3 : ℚ) ^ (n + 3) := by
  induction n with
  | zero => norm_num [offE]
  | succ n ih =>
    have h1 : offE (n + 1 + 3) = 3 / 2 * offE (n + 3) := by
      unfold offE; rw [show n + 1 + 3 = (n + 3) + 1 by ring, pow_succ]; ring
    have h2 : 0 ≤ offE (n + 3) := by have := offE_ge (n + 3); linarith
    rw [h1, show n + 1 + 3 = (n + 3) + 1 by ring, pow_succ]
    linarith

theorem pow3_ge' (n : ℕ) : 6 + 2 * offE (n + 2) ≤ (3 : ℚ) ^ (n + 2) := by
  induction n with
  | zero => norm_num [offE]
  | succ n ih =>
    have h1 : offE (n + 1 + 2) = 3 / 2 * offE (n + 2) := by
      unfold offE; rw [show n + 1 + 2 = (n + 2) + 1 by ring, pow_succ]; ring
    have h2 : 0 ≤ offE (n + 2) := by have := offE_ge (n + 2); linarith
    rw [h1, show n + 1 + 2 = (n + 2) + 1 by ring, pow_succ]
    linarith

/-! The exact minimum in the -3 phase: the lower bound -/

theorem run_nonneg (w : List Letter) :
    ∀ y y' : ℤ, run w y = some y' → 0 ≤ y → 0 ≤ y' := by
  induction w with
  | nil =>
    intro y y' h hy
    simp only [run, Option.some.injEq] at h
    subst h
    exact hy
  | cons l w ih =>
    intro y y' h hy
    simp only [run] at h
    cases hs : step l y with
    | none => simp [hs] at h
    | some y₁ =>
      rw [hs] at h
      simp only [Option.bind_some] at h
      refine ih y₁ y' h ?_
      cases l with
      | P =>
        simp only [step, Option.some.injEq] at hs
        omega
      | U =>
        obtain ⟨h1, h2⟩ := step_U_some hs
        omega
      | V =>
        obtain ⟨h1, h2⟩ := step_V_some hs
        omega

theorem shadow_data (K : ℕ) (Y c : ℤ) (hc : c ≤ -3) (hd : (3 : ℤ) ^ K ∣ Y - c)
    (w : List Letter) (y' : ℤ) (hA : wordA w ≤ K) (hrun : run w Y = some y') :
    ∃ c' : ℤ, c' ≤ -3 ∧ potential c' (wordS w) ≤ -((c : ℚ) + 1) ∧
      (y' : ℚ) = c' + mult w * ((Y : ℚ) - c) ∧
      mult w * ((Y : ℚ) + 1 - offE K) ≤ (y' : ℚ) + 1 := by
  obtain ⟨c', hc', hq⟩ := transfer w K Y c y' hd hA hrun
  obtain ⟨hc3, hpot⟩ := word_potential w c c' hc hc'
  obtain ⟨D, hD0, hD1, hD2⟩ := affine w Y y' hrun
  rw [potential_zero] at hpot
  refine ⟨c', hc3, hpot, by linarith, ?_⟩
  have h1 : mult w * offE (wordA w) ≤ mult w * offE K :=
    mul_le_mul_of_nonneg_left (offE_mono hA) (mult_pos w).le
  rw [mul_sub]
  linarith

theorem neg3_phi (K : ℕ) (δ : ℚ) (hδ : (3 : ℚ) ^ K ≤ δ) (h4 : 2 ≤ K ∨ 4 ≤ δ) :
    0 ≤ δ - 2 - offE K ∧ 0 ≤ (8 / 9 : ℚ) ^ (K / 2) * (δ - 8 - 4 * offE K) + 6 := by
  rcases K with _ | _ | _ | n
  · have : 4 ≤ δ := by rcases h4 with h | h <;> [omega; exact h]
    simp only [offE]
    norm_num
    constructor <;> linarith
  · have : 4 ≤ δ := by rcases h4 with h | h <;> [omega; exact h]
    simp only [offE]
    norm_num
    constructor <;> linarith
  · simp only [offE] at hδ ⊢
    norm_num at hδ ⊢
    constructor <;> linarith
  · have h1 := pow3_ge n
    have h2 : 0 ≤ offE (n + 3) := by have := offE_ge (n + 3); linarith
    have h3 : 0 < (8 / 9 : ℚ) ^ ((n + 3) / 2) := by positivity
    have h5 : 0 ≤ δ - 8 - 4 * offE (n + 3) := by
      have : (3 : ℚ) ^ (n + 1 + 1 + 1) = 3 ^ (n + 3) := rfl
      linarith
    constructor
    · linarith
    · nlinarith

theorem neg3_lower (K : ℕ) (Y : ℤ) (hY : 0 ≤ Y) (hd : (3 : ℤ) ^ K ∣ Y + 3)
    (w : List Letter) (y' : ℤ) (hA : wordA w ≤ K) (hrun : run w Y = some y') :
    (8 / 9 : ℚ) ^ (K / 2) * ((Y : ℚ) + 3) - 3 ≤ y' := by
  by_cases hsp : K ≤ 1 ∧ Y = 0
  · obtain ⟨hK, rfl⟩ := hsp
    have h0 : K / 2 = 0 := by omega
    have := run_nonneg w 0 y' hrun le_rfl
    rw [h0]
    have : (0 : ℚ) ≤ y' := by exact_mod_cast this
    norm_num
    linarith
  have hK : 2 ≤ K ∨ 4 ≤ ((Y : ℚ) + 3) := by
    by_cases h2 : 2 ≤ K
    · exact Or.inl h2
    · right
      have : Y ≠ 0 := fun h => hsp ⟨by omega, h⟩
      have : (1 : ℤ) ≤ Y := by omega
      have : (1 : ℚ) ≤ Y := by exact_mod_cast this
      linarith
  have hdle : (3 : ℚ) ^ K ≤ (Y : ℚ) + 3 := by
    have h1 : (3 : ℤ) ^ K ≤ Y + 3 := Int.le_of_dvd (by omega) hd
    exact_mod_cast h1
  obtain ⟨hphi1, hphi2⟩ := neg3_phi K _ hdle hK
  have hd' : (3 : ℤ) ^ K ∣ Y - (-3) := by simpa using hd
  obtain ⟨c', hc', hpot, hy, hy1⟩ := shadow_data K Y (-3) (by norm_num) hd' w y' hA hrun
  have hv' : 2 ≤ -((c' : ℚ) + 1) := by
    have : (c' : ℚ) ≤ -3 := by exact_mod_cast hc'
    linarith
  have hpot' : potential c' (wordS w) ≤ 2 := by
    refine hpot.trans (le_of_eq ?_)
    push_cast
    norm_num
  push_cast at hy hy1
  have hα := mult_pos w
  have hα0 : (0 : ℚ) < (8 / 9) ^ (K / 2) := by positivity
  have hδ : (0 : ℚ) < (Y : ℚ) + 3 := by
    have : (0 : ℚ) ≤ Y := by exact_mod_cast hY
    linarith
  by_cases hs1 : 1 ≤ wordS w
  · -- charge at least one
    have hm := mult_ge (n := K / 2) (w := w) (by omega) hs1
    have h1 : (4 / 3 * (8 / 9 : ℚ) ^ (K / 2)) * ((Y : ℚ) + 1 - offE K) ≤
        mult w * ((Y : ℚ) + 1 - offE K) :=
      mul_le_mul_of_nonneg_right hm (by linarith)
    nlinarith
  · -- charge at most zero
    have hs0 : wordS w ≤ 0 := by omega
    have hz : wordS w = 0 := by
      by_contra hne
      have hneg : wordS w ≤ -1 := by omega
      have h3 : (2 / 3 : ℚ) ^ (-1 : ℤ) ≤ (2 / 3) ^ wordS w :=
        zpow_le_zpow_right_of_le_one₀ (by norm_num) (by norm_num) hneg
      have h4 : (3 / 2 : ℚ) ≤ (2 / 3) ^ wordS w := by
        simpa using h3
      unfold potential at hpot'
      nlinarith
    obtain ⟨-, hm⟩ := mult_zero hz
    rw [hz] at hpot'
    have hc3 : (c' : ℚ) = -3 := by
      unfold potential at hpot'
      simp at hpot'
      have : (c' : ℚ) ≤ -3 := by exact_mod_cast hc'
      linarith
    have hge : (8 / 9 : ℚ) ^ (K / 2) ≤ mult w := by
      rw [hm]
      exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.div_le_div_right hA)
    rw [hc3] at hy
    nlinarith

/-! The -3 phase: the attaining word and the claim -/

theorem wordA_loopUV (m : ℕ) : wordA (List.replicate m [Letter.U, Letter.V]).flatten = 2 * m := by
  induction m with
  | zero => simp [wordA]
  | succ m ih =>
    rw [List.replicate_succ, List.flatten_cons, wordA_append, ih]
    simp [wordA, Letter.a]
    ring

theorem run_loopUV (m : ℕ) : ∀ y : ℤ, (3 : ℤ) ^ (2 * m) ∣ y + 3 →
    ∃ y' : ℤ, run (List.replicate m [Letter.U, Letter.V]).flatten y = some y' ∧
      (y' : ℚ) + 3 = (8 / 9) ^ m * ((y : ℚ) + 3) := by
  induction m with
  | zero =>
    intro y _
    exact ⟨y, by simp [run], by simp⟩
  | succ m ih =>
    intro y hd
    obtain ⟨t, ht⟩ := hd
    have ht' : y + 3 = 9 * (3 ^ (2 * m) * t) := by
      rw [ht, show 2 * (m + 1) = 2 * m + 2 by ring, pow_add]; ring
    generalize hu : 3 ^ (2 * m) * t = u at ht'
    have h1 : y % 3 = 0 := by omega
    have h2 : (4 * y / 3) % 3 = 2 := by omega
    have hr : run [Letter.U, Letter.V] y = some ((2 * (4 * y / 3) - 1) / 3) := by
      simp [run, step_U_of h1, step_V_of h2]
    have hd2 : (3 : ℤ) ^ (2 * m) ∣ (2 * (4 * y / 3) - 1) / 3 + 3 := by
      refine ⟨8 * t, ?_⟩
      have : (3 : ℤ) ^ (2 * m) * (8 * t) = 8 * (3 ^ (2 * m) * t) := by ring
      rw [this, hu]
      omega
    obtain ⟨y', hy', hq⟩ := ih _ hd2
    refine ⟨y', ?_, ?_⟩
    · rw [List.replicate_succ, List.flatten_cons, run_append, hr, Option.bind_some]
      exact hy'
    · rw [hq]
      have : (((2 * (4 * y / 3) - 1) / 3 : ℤ) : ℚ) + 3 = 8 / 9 * ((y : ℚ) + 3) := by
        have e : ((2 * (4 * y / 3) - 1) / 3 : ℤ) + 3 = 8 * u := by omega
        have e2 : (y : ℤ) + 3 = 9 * u := ht'
        have : (((2 * (4 * y / 3) - 1) / 3 : ℤ) : ℚ) + 3 = 8 * (u : ℚ) := by exact_mod_cast e
        have e3 : (y : ℚ) + 3 = 9 * u := by exact_mod_cast e2
        rw [this, e3]; ring
      rw [this]
      ring

theorem claim_minimumNegThree : minimumNegThree := by
  intro K Y hY hd
  have hd2 : (3 : ℤ) ^ (2 * (K / 2)) ∣ Y + 3 :=
    (pow_dvd_pow 3 (by omega)).trans hd
  obtain ⟨y₀, hy₀, hq⟩ := run_loopUV (K / 2) Y hd2
  refine ⟨y₀, ⟨⟨_, hy₀, by rw [wordA_loopUV]; omega⟩, ?_⟩, by linarith⟩
  rintro y' ⟨w, hw, hA⟩
  have := neg3_lower K Y hY hd w y' hA hw
  have h3 : (y₀ : ℚ) ≤ y' := by linarith
  exact_mod_cast h3

/-! The exact minimum in the -4 phase -/

theorem run_zero_ge (w : List Letter) :
    ∀ y y' : ℤ, wordA w = 0 → run w y = some y' → 0 ≤ y → y ≤ y' := by
  induction w with
  | nil =>
    intro y y' _ h _
    simp only [run, Option.some.injEq] at h
    omega
  | cons l w ih =>
    intro y y' hA h hy
    rw [wordA_cons] at hA
    cases l with
    | P =>
      rw [run_cons_of w (step_P_eq y)] at h
      have := ih (4 * y + 2) y' (by simpa [Letter.a] using hA) h (by omega)
      omega
    | U => simp [Letter.a] at hA
    | V => simp [Letter.a] at hA

theorem neg4_psi (K : ℕ) (hK : 1 ≤ K) (δ : ℚ) (hδ : (3 : ℚ) ^ K ≤ δ) (h6 : 2 ≤ K ∨ 6 ≤ δ) :
    0 ≤ δ - 3 - offE K ∧
      0 ≤ 2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2) * (δ - 6 - 2 * offE K) + 2 := by
  rcases K with _ | _ | n
  · omega
  · have : 6 ≤ δ := by rcases h6 with h | h <;> [omega; exact h]
    simp only [offE]
    norm_num
    constructor <;> linarith
  · have h1 := pow3_ge' n
    have h2 : 0 ≤ offE (n + 2) := by have := offE_ge (n + 2); linarith
    have h3 : 0 < (8 / 9 : ℚ) ^ ((n + 1 + 1 - 1) / 2) := by positivity
    have h5 : 0 ≤ δ - 6 - 2 * offE (n + 2) := by
      have : (3 : ℚ) ^ (n + 1 + 1) = 3 ^ (n + 2) := rfl
      linarith
    have h4 : offE (n + 1 + 1) = offE (n + 2) := rfl
    rw [h4]
    constructor
    · linarith
    · have : 0 ≤ 2 / 3 * (8 / 9 : ℚ) ^ ((n + 1 + 1 - 1) / 2) := by positivity
      nlinarith

theorem neg4_alpha0 (K : ℕ) (hK : 1 ≤ K) (δ : ℚ) (hδ : (3 : ℚ) ^ K ≤ δ) (h6 : 2 ≤ K ∨ 6 ≤ δ) :
    3 ≤ 2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2) * δ := by
  have h9 : ∀ n : ℕ, (8 / 9 : ℚ) ^ n * 9 ^ n = 8 ^ n := fun n => by
    rw [← mul_pow]; norm_num
  have h1 : ∀ n : ℕ, (1 : ℚ) ≤ 8 ^ n := fun n => one_le_pow₀ (by norm_num)
  have hp : 0 < (8 / 9 : ℚ) ^ ((K - 1) / 2) := by positivity
  rcases Nat.even_or_odd' K with ⟨i, rfl | rfl⟩
  · -- K = 2 i, i ≥ 1
    obtain ⟨n, rfl⟩ : ∃ n, i = n + 1 := ⟨i - 1, by omega⟩
    have e : (2 * (n + 1) - 1) / 2 = n := by omega
    have e3 : (3 : ℚ) ^ (2 * (n + 1)) = 9 ^ n * 9 := by
      rw [mul_add, pow_add, pow_mul]; norm_num
    rw [e]
    rw [e3] at hδ
    have hp' : 0 < (8 / 9 : ℚ) ^ n := by positivity
    have h2 : (8 / 9 : ℚ) ^ n * (9 ^ n * 9) = 9 * 8 ^ n := by rw [← mul_assoc, h9]; ring
    have h3 := mul_le_mul_of_nonneg_left hδ hp'.le
    have := h1 n
    linarith
  · have e : (2 * i + 1 - 1) / 2 = i := by omega
    have e3 : (3 : ℚ) ^ (2 * i + 1) = 9 ^ i * 3 := by
      rw [pow_succ, pow_mul]; norm_num
    rw [e]
    rcases Nat.eq_zero_or_pos i with rfl | hi
    · have : 6 ≤ δ := by rcases h6 with h | h <;> [omega; exact h]
      norm_num
      linarith
    · rw [e3] at hδ
      have := h9 i
      have h8 : (8 : ℚ) ^ i ≥ 2 := by
        calc (8 : ℚ) ^ i ≥ 8 ^ 1 := pow_le_pow_right₀ (by norm_num) hi
          _ ≥ 2 := by norm_num
      have hp' : 0 < (8 / 9 : ℚ) ^ i := by positivity
      have h2 : (8 / 9 : ℚ) ^ i * (9 ^ i * 3) = 3 * 8 ^ i := by rw [← mul_assoc, h9]; ring
      have h3 := mul_le_mul_of_nonneg_left hδ hp'.le
      linarith

theorem neg4_lower (K : ℕ) (hK : 1 ≤ K) (Y : ℤ) (hY : 0 ≤ Y) (hd : (3 : ℤ) ^ K ∣ Y + 4)
    (w : List Letter) (y' : ℤ) (hA : wordA w ≤ K) (hrun : run w Y = some y') :
    2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2) * ((Y : ℚ) + 4) - 3 ≤ y' := by
  have hY' : (0 : ℚ) ≤ Y := by exact_mod_cast hY
  have hdle : (3 : ℚ) ^ K ≤ (Y : ℚ) + 4 := by
    have h1 : (3 : ℤ) ^ K ≤ Y + 4 := Int.le_of_dvd (by omega) hd
    exact_mod_cast h1
  have h6 : 2 ≤ K ∨ 6 ≤ ((Y : ℚ) + 4) := by
    by_cases h2 : 2 ≤ K
    · exact Or.inl h2
    · right
      have hK1 : K = 1 := by omega
      subst hK1
      have h3 : (3 : ℤ) ∣ Y + 4 := by simpa using hd
      have : (6 : ℤ) ≤ Y + 4 := by omega
      have : (6 : ℚ) ≤ (Y : ℚ) + 4 := by exact_mod_cast this
      exact this
  obtain ⟨hpsi1, hpsi2⟩ := neg4_psi K hK _ hdle h6
  have h3a := neg4_alpha0 K hK _ hdle h6
  have hd' : (3 : ℤ) ^ K ∣ Y - (-4) := by simpa using hd
  obtain ⟨c', hc', hpot, hy, hy1⟩ := shadow_data K Y (-4) (by norm_num) hd' w y' hA hrun
  have hv' : 2 ≤ -((c' : ℚ) + 1) := by
    have : (c' : ℚ) ≤ -3 := by exact_mod_cast hc'
    linarith
  have hpot' : potential c' (wordS w) ≤ 3 := by
    refine hpot.trans (le_of_eq ?_)
    push_cast
    norm_num
  push_cast at hy hy1
  have hα := mult_pos w
  have hp : 0 < (8 / 9 : ℚ) ^ ((K - 1) / 2) := by positivity
  have hδ : (0 : ℚ) < (Y : ℚ) + 4 := by linarith
  by_cases hs1 : 1 ≤ wordS w
  · -- charge at least one
    have hm := mult_ge (n := (K - 1) / 2) (w := w) (by omega) hs1
    have h1 : (4 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2)) * ((Y : ℚ) + 1 - offE K) ≤
        mult w * ((Y : ℚ) + 1 - offE K) :=
      mul_le_mul_of_nonneg_right hm (by linarith)
    nlinarith
  · have hs0 : wordS w ≤ 0 := by omega
    have hneg2 : ¬ wordS w ≤ -2 := by
      intro hle
      have h3 : (2 / 3 : ℚ) ^ (-2 : ℤ) ≤ (2 / 3) ^ wordS w :=
        zpow_le_zpow_right_of_le_one₀ (by norm_num) (by norm_num) hle
      have h4 : (9 / 4 : ℚ) ≤ (2 / 3) ^ wordS w := by
        norm_num at h3
        exact h3
      unfold potential at hpot'
      nlinarith
    have hcases : wordS w = -1 ∨ wordS w = 0 := by omega
    rcases hcases with hz | hz
    · -- charge -1: the cycle endpoint -3
      obtain ⟨hodd, hm⟩ := mult_neg_one hz
      rw [hz] at hpot'
      have hc3 : (c' : ℚ) = -3 := by
        unfold potential at hpot'
        norm_num at hpot'
        have : (c' : ℚ) ≤ -3 := by exact_mod_cast hc'
        linarith
      have hge : (8 / 9 : ℚ) ^ ((K - 1) / 2) ≤ (8 / 9) ^ (wordA w / 2) :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      have hge' : 2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2) ≤ mult w := by
        rw [hm]; nlinarith
      rw [hc3] at hy
      nlinarith
    · -- charge 0
      obtain ⟨heven, hm⟩ := mult_zero hz
      rw [hz] at hpot'
      have hcge : (-4 : ℚ) ≤ c' := by
        unfold potential at hpot'
        norm_num at hpot'
        linarith
      have hcle : (c' : ℚ) ≤ -3 := by exact_mod_cast hc'
      have hge : (8 / 9 : ℚ) ^ ((K - 1) / 2 + 1) ≤ mult w := by
        rw [hm]
        exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      have hge1 : 4 / 3 * (2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2)) ≤ mult w := by
        rw [pow_succ] at hge; nlinarith
      have hc' : c' = -3 ∨ c' = -4 := by
        have h1 : -4 ≤ c' := by exact_mod_cast hcge
        omega
      rcases hc' with rfl | rfl
      · have hge' : 2 / 3 * (8 / 9 : ℚ) ^ ((K - 1) / 2) ≤ mult w := by nlinarith
        push_cast at hy
        nlinarith
      · push_cast at hy
        nlinarith

theorem neg4_attain (n : ℕ) (Y : ℤ) (hd : (3 : ℤ) ^ (2 * n + 1) ∣ Y + 4) :
    ∃ y₀ : ℤ, run (Letter.V :: (List.replicate n [Letter.U, Letter.V]).flatten) Y = some y₀ ∧
      (y₀ : ℚ) = 2 / 3 * (8 / 9) ^ n * ((Y : ℚ) + 4) - 3 := by
  obtain ⟨t, ht⟩ := hd
  have ht' : Y + 4 = 3 * (3 ^ (2 * n) * t) := by rw [ht, pow_succ]; ring
  generalize hu : 3 ^ (2 * n) * t = u at ht'
  have h1 : Y % 3 = 2 := by omega
  have hd2 : (3 : ℤ) ^ (2 * n) ∣ (2 * Y - 1) / 3 + 3 := by
    refine ⟨2 * t, ?_⟩
    have : (3 : ℤ) ^ (2 * n) * (2 * t) = 2 * (3 ^ (2 * n) * t) := by ring
    rw [this, hu]
    omega
  obtain ⟨y₀, hy₀, hq⟩ := run_loopUV n _ hd2
  refine ⟨y₀, ?_, ?_⟩
  · rw [run_cons_of _ (step_V_of h1)]
    exact hy₀
  · have e : (2 * Y - 1) / 3 + 3 = 2 * u := by omega
    have e2 : (((2 * Y - 1) / 3 : ℤ) : ℚ) + 3 = 2 * (u : ℚ) := by exact_mod_cast e
    have e3 : (Y : ℚ) + 4 = 3 * u := by exact_mod_cast ht'
    have : (y₀ : ℚ) = (8 / 9) ^ n * (((2 * Y - 1) / 3 : ℤ) + 3) - 3 := by linarith
    rw [this, e2]
    have : (u : ℚ) = ((Y : ℚ) + 4) / 3 := by linarith
    rw [this]
    ring

theorem claim_minimumNegFour : minimumNegFour := by
  intro K Y hY hd
  refine ⟨⟨⟨[], rfl, by simp [wordA]⟩, ?_⟩, fun hK => ?_⟩
  · rintro y' ⟨w, hw, hA⟩
    exact run_zero_ge w Y y' (by omega) hw hY
  · have hd2 : (3 : ℤ) ^ (2 * ((K - 1) / 2) + 1) ∣ Y + 4 :=
      (pow_dvd_pow 3 (by omega)).trans hd
    obtain ⟨y₀, hy₀, hq⟩ := neg4_attain ((K - 1) / 2) Y hd2
    refine ⟨y₀, ⟨⟨_, hy₀, ?_⟩, ?_⟩, hq⟩
    · simp only [wordA_cons, Letter.a, wordA_loopUV]
      omega
    · rintro y' ⟨w, hw, hA⟩
      have := neg4_lower K hK Y hY hd w y' hA hw
      have h3 : (y₀ : ℚ) ≤ y' := by linarith
      exact_mod_cast h3

theorem claim : statement :=
  ⟨claim_potential, claim_finiteOnCycle, claim_finiteOffCycle, claim_minimumNegThree,
    claim_minimumNegFour⟩

end Collatz.L5824
