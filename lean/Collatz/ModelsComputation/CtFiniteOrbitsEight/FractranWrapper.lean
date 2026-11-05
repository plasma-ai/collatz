import Collatz.ModelsComputation.CtFiniteOrbitsEight.FractranProg

/-!
# The budgeted wrapper of a universal machine

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface; with the other
`Fractran*.lean` modules it replaces the Endrullis–Grabmayer–Hendriks premise
of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

`wrap U m c` runs a register machine `U` whose registers lie below `m` under a
step budget. Its registers past `U`'s are the budget `m`, the next budget
`m + 1`, the preserved input `m + 2` and a temporary `m + 3`. Its states are,
in order: a budget check `q` before each instruction `q` of `U` (decrement the
budget and go to the instruction at `L + 1 + q`, or restart when the budget is
zero), the halted state `L`, the instructions of `U` with their own targets
(the check states, and `L` for `U`'s halt), the restart, and one state adding
the constant `c` to register `0`. The restart clears the temporary and the
registers `0, …, m`, copies the next budget into the budget, increments the
next budget, adds `c` to register `0`, copies the preserved input into
register `1` and goes to the check of `U`'s start. Only that one instruction
depends on `c`.

This module defines the wrapper, its well-formedness and the budget phase: run
from a check state with budget `b`, the wrapper follows `U` for up to `b`
steps, halting when `U` halts within the budget (`budget_halt`) and reaching
the restart otherwise (`budget_out`, `budget_loop`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness Function

namespace Conway

/-- The first part of the restart: clear the temporary `m + 3` and the
registers `0, …, m`, copy the next budget `m + 1` into the budget `m`, and
increment the next budget. -/
def restart₁ (m : ℕ) : Prog :=
  .seq (clearReg (m + 3)) (.seq (clearRange m 0) (.seq (copyReg (m + 1) m (m + 3)) (.inc (m + 1))))

/-- The second part of the restart: copy the preserved input `m + 2` into
register `1`. -/
def restart₂ (m : ℕ) : Prog := copyReg (m + 2) 1 (m + 3)

/-- The restart state. -/
def stR (U : RProg) : ℕ := 2 * U.length + 1

/-- The state adding the constant to register `0`. -/
def stA (U : RProg) (m : ℕ) : ℕ := stR U + (restart₁ m).len

/-- The state of the second part of the restart. -/
def stB (U : RProg) (m : ℕ) : ℕ := stA U m + 1

/-- The budgeted wrapper of `U` with the constant `c`. -/
def wrap (U : RProg) (m c : ℕ) : CProg :=
  (List.range U.length).map (fun q => CInstr.dec m (U.length + 1 + q) (stR U)) ++
    (CInstr.halt :: (U.map ofR ++ (((restart₁ m).code (stR U) (stA U m)).map ofR ++
      (CInstr.add 0 c (stB U m) :: ((restart₂ m).code (stB U m) 0).map ofR))))

/-- `U`'s registers `u` below `m`, and `h` from `m` on. -/
def glue (m : ℕ) (u h : ℕ → ℕ) : ℕ → ℕ := fun j => if j < m then u j else h j

section Glue

variable {m : ℕ}

lemma glue_low (u h : ℕ → ℕ) {j : ℕ} (hj : j < m) : glue m u h j = u j := by simp [glue, hj]

lemma glue_high (u h : ℕ → ℕ) {j : ℕ} (hj : m ≤ j) : glue m u h j = h j := by
  simp [glue, show ¬ j < m by omega]

lemma glue_self (v : ℕ → ℕ) : glue m v v = v := by funext j; simp [glue]

lemma update_glue_low (u h : ℕ → ℕ) {r : ℕ} (hr : r < m) (x : ℕ) :
    update (glue m u h) r x = glue m (update u r x) h := by
  funext j
  simp only [glue, update_apply]
  split_ifs <;> first | rfl | omega

lemma update_glue_high (u h : ℕ → ℕ) {r : ℕ} (hr : m ≤ r) (x : ℕ) :
    update (glue m u h) r x = glue m u (update h r x) := by
  funext j
  simp only [glue, update_apply]
  split_ifs <;> first | rfl | omega

end Glue

/-! ### The machine `U` -/

section U

variable {U : RProg} {m : ℕ}

lemma Ustep_glue (hUr : ∀ ι ∈ U, ι.reg < m) (q : ℕ) (u h : ℕ → ℕ) :
    U.step (q, glue m u h) = (U.step (q, u)).map fun d => (d.1, glue m d.2 h) := by
  unfold RProg.step
  cases hq : U[q]? with
  | none => rfl
  | some ι =>
    have hr := hUr ι (List.mem_of_getElem? hq)
    cases ι with
    | inc r q' =>
      simp only [RInstr.reg] at hr
      simp [glue_low _ _ hr, update_glue_low _ _ hr]
    | dec r q₁ q₀ =>
      simp only [RInstr.reg] at hr
      simp only [glue_low _ _ hr, update_glue_low _ _ hr]
      split_ifs <;> rfl

lemma Uiter_glue (hUr : ∀ ι ∈ U, ι.reg < m) (k q : ℕ) (u h : ℕ → ℕ) :
    iter U.step k (q, glue m u h) = (iter U.step k (q, u)).map fun d => (d.1, glue m d.2 h) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [iter_succ, iter_succ, ih]
    cases iter U.step k (q, u) with
    | none => rfl
    | some d => exact Ustep_glue hUr d.1 d.2 h

lemma Ustep_le (hUt : ∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length) {q q' : ℕ} {u u' : ℕ → ℕ}
    (h : U.step (q, u) = some (q', u')) : q' ≤ U.length := by
  unfold RProg.step at h
  cases hq : U[q]? with
  | none => simp [hq] at h
  | some ι =>
    have ht := hUt ι (List.mem_of_getElem? hq)
    cases ι with
    | inc r t =>
      simp only [hq, Option.some.injEq, Prod.mk.injEq] at h
      exact h.1 ▸ ht t rfl
    | dec r t₁ t₀ =>
      simp only [hq] at h
      split_ifs at h <;> simp only [Option.some.injEq, Prod.mk.injEq] at h
      · exact h.1 ▸ ht t₁ (Or.inl rfl)
      · exact h.1 ▸ ht t₀ (Or.inr rfl)

lemma Uiter_le (hUt : ∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length) :
    ∀ k {q q' : ℕ} {u u' : ℕ → ℕ}, q ≤ U.length → iter U.step k (q, u) = some (q', u') →
      q' ≤ U.length := by
  intro k
  induction k with
  | zero =>
    intro q q' u u' hq h
    simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at h
    omega
  | succ k ih =>
    intro q q' u u' hq h
    rw [iter_succ] at h
    cases hk : iter U.step k (q, u) with
    | none => rw [hk] at h; cases h
    | some d =>
      rw [hk, Option.bind_some] at h
      exact Ustep_le hUt h

lemma Ustep_none_iff {q : ℕ} {u : ℕ → ℕ} : U.step (q, u) = none ↔ U.length ≤ q := by
  unfold RProg.step
  cases hq : U[q]? with
  | none => simpa using List.getElem?_eq_none_iff.mp hq
  | some ι =>
    have := (List.getElem?_eq_some_iff.mp hq).1
    constructor
    · intro h; cases ι <;> simp at h; split_ifs at h
    · intro h; omega

end U

/-! ### Looking up the wrapper's instructions -/

section Lookup

variable {U : RProg} {m c : ℕ}

lemma length_restart₁_code (m a e : ℕ) : ((restart₁ m).code a e).length = (restart₁ m).len :=
  Prog.length_code _ _ _

lemma wrap_check {q : ℕ} (hq : q < U.length) :
    (wrap U m c)[q]? = some (.dec m (U.length + 1 + q) (stR U)) := by
  rw [wrap, List.getElem?_append_left (by simpa using hq)]
  simp [hq]

lemma wrap_halt : (wrap U m c)[U.length]? = some .halt := by
  rw [wrap, List.getElem?_append_right (by simp)]
  simp

lemma wrap_U {q : ℕ} (hq : q < U.length) : (wrap U m c)[U.length + 1 + q]? = some (ofR U[q]) := by
  rw [wrap, List.getElem?_append_right (by simp only [List.length_map, List.length_range]; omega)]
  simp only [List.length_map, List.length_range, show U.length + 1 + q - U.length = q + 1 by omega,
    List.getElem?_cons_succ]
  rw [List.getElem?_append_left (by simpa using hq)]
  simp [hq]

lemma wrap_R₁ : CEmbeds (wrap U m c) (stR U) ((restart₁ m).code (stR U) (stA U m)) := by
  intro i hi
  have hi' := hi
  rw [Prog.length_code] at hi'
  have e₁ : stR U + i - U.length = (U.length + i) + 1 := by simp only [stR]; omega
  rw [wrap, List.getElem?_append_right (by
    simp only [List.length_map, List.length_range, stR]; omega)]
  simp only [List.length_map, List.length_range]
  rw [e₁, List.getElem?_cons_succ,
    List.getElem?_append_right (by simp only [List.length_map]; omega)]
  simp only [List.length_map, Nat.add_sub_cancel_left]
  rw [List.getElem?_append_left (by simp only [List.length_map]; exact hi), List.getElem?_map,
    List.getElem?_eq_getElem hi]
  rfl

lemma wrap_add : (wrap U m c)[stA U m]? = some (.add 0 c (stB U m)) := by
  have e₁ : stA U m - U.length = (U.length + (restart₁ m).len) + 1 := by
    simp only [stA, stR]; omega
  rw [wrap, List.getElem?_append_right (by
    simp only [List.length_map, List.length_range, stA, stR]; omega)]
  simp only [List.length_map, List.length_range]
  rw [e₁, List.getElem?_cons_succ,
    List.getElem?_append_right (by simp only [List.length_map]; omega)]
  simp only [List.length_map, Nat.add_sub_cancel_left]
  rw [List.getElem?_append_right (by simp only [List.length_map, Prog.length_code]; omega)]
  simp [Prog.length_code]

lemma wrap_R₂ : CEmbeds (wrap U m c) (stB U m) ((restart₂ m).code (stB U m) 0) := by
  intro i hi
  have e₁ : stB U m + i - U.length = (U.length + ((restart₁ m).len + (i + 1))) + 1 := by
    simp only [stB, stA, stR]; omega
  rw [wrap, List.getElem?_append_right (by
    simp only [List.length_map, List.length_range, stB, stA, stR]; omega)]
  simp only [List.length_map, List.length_range]
  rw [e₁, List.getElem?_cons_succ,
    List.getElem?_append_right (by simp only [List.length_map]; omega)]
  simp only [List.length_map, Nat.add_sub_cancel_left]
  rw [List.getElem?_append_right (by simp only [List.length_map, Prog.length_code]; omega)]
  simp only [List.length_map, Prog.length_code, Nat.add_sub_cancel_left, List.getElem?_cons_succ]
  rw [List.getElem?_map, List.getElem?_eq_getElem hi]
  rfl

lemma length_wrap : (wrap U m c).length = stB U m + (restart₂ m).len := by
  simp [wrap, stB, stA, stR, Prog.length_code]
  omega

end Lookup

/-! ### Well-formedness -/

/-- The registers of the wrapper lie below `m + 4` and its targets inside its
states. -/
lemma wrap_WF {U : RProg} {m c : ℕ} (hUt : ∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length)
    (hUr : ∀ ι ∈ U, ι.reg < m) (hm : 2 < m) : (wrap U m c).WF (m + 4) := by
  have hK := length_wrap (U := U) (m := m) (c := c)
  have h₁ := Prog.len_pos (restart₁ m)
  have h₂ := Prog.len_pos (restart₂ m)
  have hofR : ∀ ι : RInstr, ι.reg < m + 4 → (∀ q, ι.Into q → q < (wrap U m c).length) →
      (ofR ι).WF (m + 4) (wrap U m c).length := by
    intro ι hr ht
    cases ι with
    | inc r q => exact ⟨hr, ht q rfl⟩
    | dec r q₁ q₀ => exact ⟨hr, ht q₁ (Or.inl rfl), ht q₀ (Or.inr rfl)⟩
  intro ι hι
  simp only [wrap, List.mem_append, List.mem_map, List.mem_range, List.mem_cons] at hι
  rcases hι with ⟨q, hq, rfl⟩ | rfl | ⟨ι, hι, rfl⟩ | ⟨ι, hι, rfl⟩ | rfl | ⟨ι, hι, rfl⟩
  · refine ⟨by omega, ?_, ?_⟩ <;> simp only [stB, stA, stR] at hK ⊢ <;> omega
  · trivial
  · exact hofR ι (by have := hUr ι hι; omega) fun q hq => by
      have := hUt ι hι q hq; simp only [stB, stA, stR] at hK; omega
  · refine hofR ι ?_ fun q hq => ?_
    · refine reg_code_lt _ ?_ _ _ ι hι
      have hcl : ∀ n o, o + n < m + 4 → RegsLt (m + 4) (clearRange n o) := by
        intro n
        induction n with
        | zero =>
          intro o ho
          simp only [clearRange, clearReg, RegsLt]
          omega
        | succ n ih =>
          intro o ho
          simp only [clearRange, clearReg, RegsLt]
          exact ⟨⟨by omega, by omega⟩, ih (o + 1) (by omega)⟩
      simp only [restart₁, RegsLt, clearReg, copyReg, moveReg]
      refine ⟨by omega, hcl m 0 (by omega), ?_, by omega⟩
      repeat' apply And.intro
      all_goals omega
    · rcases Prog.into_code _ _ _ ι hι q hq with h | h <;>
        simp only [stB, stA, stR] at hK h ⊢ <;> omega
  · exact ⟨by omega, by omega⟩
  · refine hofR ι ?_ fun q hq => ?_
    · refine reg_code_lt _ ?_ _ _ ι hι
      simp only [restart₂, RegsLt, copyReg, moveReg]
      omega
    · rcases Prog.into_code _ _ _ ι hι q hq with h | h <;> omega

/-! ### The budget phase -/

section Budget

variable {U : RProg} {m c : ℕ} (hUt : ∀ ι ∈ U, ∀ q, ι.Into q → q ≤ U.length)
  (hUr : ∀ ι ∈ U, ι.reg < m)
include hUt hUr

omit hUt in
/-- Two wrapper steps follow each step of `U`, spending one unit of budget. -/
lemma two_steps {q q₁ : ℕ} {u u₁ h : ℕ → ℕ} (hq : q < U.length) (hb : 0 < h m)
    (hs : U.step (q, u) = some (q₁, u₁)) :
    iter (wrap U m c).step 2 (q, glue m u h) = some (q₁, glue m u₁ (update h m (h m - 1))) := by
  have hchk := wrap_check (m := m) (c := c) hq
  have hU : U[q]? = some U[q] := List.getElem?_eq_getElem hq
  have h₁ : (wrap U m c).step (q, glue m u h) =
      some (U.length + 1 + q, glue m u (update h m (h m - 1))) := by
    simp only [CProg.step, hchk, glue_high u h le_rfl, hb, ↓reduceIte]
    rw [update_glue_high _ _ le_rfl]
  have h₂ : (wrap U m c).step (U.length + 1 + q, glue m u (update h m (h m - 1))) =
      some (q₁, glue m u₁ (update h m (h m - 1))) := by
    rw [step_ofR (wrap_U hq) hU, Ustep_glue hUr, hs]
    rfl
  rw [iter_succ', h₁, Option.bind_some, iter_one, h₂]

/-- Within the budget the wrapper follows `U`, two steps for each of `U`'s. -/
lemma budget_run : ∀ j q u h q' u', q ≤ U.length → j ≤ h m →
    iter U.step j (q, u) = some (q', u') →
      iter (wrap U m c).step (2 * j) (q, glue m u h) =
        some (q', glue m u' (update h m (h m - j))) := by
  intro j
  induction j with
  | zero =>
    intro q u h q' u' _ _ hj
    simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at hj
    obtain ⟨rfl, rfl⟩ := hj
    simp
  | succ j ih =>
    intro q u h q' u' hq hj hit
    rw [iter_succ'] at hit
    cases hs : U.step (q, u) with
    | none => rw [hs] at hit; cases hit
    | some d =>
      obtain ⟨q₁, u₁⟩ := d
      rw [hs, Option.bind_some] at hit
      have hqL : q < U.length := by
        by_contra h'
        rw [Ustep_none_iff.mpr (show U.length ≤ q by omega)] at hs
        cases hs
      have h₁ := ih q₁ u₁ (update h m (h m - 1)) q' u' (Ustep_le hUt hs) (by simp; omega) hit
      rw [show 2 * (j + 1) = 2 + 2 * j by ring, iter_add, two_steps (c := c) hUr hqL
        (by omega) hs, Option.bind_some, h₁]
      simp only [update_idem, update_self]
      congr 4
      omega

/-- When `U` halts within the budget, so does the wrapper. -/
lemma budget_halt : ∀ T q u h, q ≤ U.length → iter U.step T (q, u) = none → T ≤ h m + 1 →
    Stops (wrap U m c).step (q, glue m u h) := by
  intro T
  induction T with
  | zero => intro q u h _ hT; simp at hT
  | succ T ih =>
    intro q u h hq hT hTb
    rcases Nat.eq_or_lt_of_le hq with rfl | hqL
    · exact ⟨1, by rw [iter_one]; simp [CProg.step, wrap_halt]⟩
    rw [iter_succ'] at hT
    cases hs : U.step (q, u) with
    | none => exact absurd (Ustep_none_iff.mp hs) (by omega)
    | some d =>
      obtain ⟨q₁, u₁⟩ := d
      rw [hs, Option.bind_some] at hT
      have hT0 : T ≠ 0 := by rintro rfl; simp at hT
      exact stops_of_iter _ (two_steps (c := c) hUr hqL (by omega) hs)
        (ih q₁ u₁ _ (Ustep_le hUt hs) hT (by simp; omega))

/-- After the budget is spent the wrapper reaches the restart, unless it
halts. -/
lemma budget_out {q : ℕ} (hq : q ≤ U.length) (u h : ℕ → ℕ) :
    Stops (wrap U m c).step (q, glue m u h) ∨
      ∃ k u', iter (wrap U m c).step k (q, glue m u h) =
        some (stR U, glue m u' (update h m 0)) := by
  cases hT : iter U.step (h m) (q, u) with
  | none => exact Or.inl (budget_halt hUt hUr _ q u h hq hT (by omega))
  | some d =>
    obtain ⟨q', u'⟩ := d
    have hrun := budget_run (c := c) hUt hUr _ q u h q' u' hq le_rfl hT
    rw [Nat.sub_self] at hrun
    rcases Nat.eq_or_lt_of_le (Uiter_le hUt _ hq hT) with rfl | hqL
    · exact Or.inl (stops_of_iter _ hrun ⟨1, by rw [iter_one]; simp [CProg.step, wrap_halt]⟩)
    · refine Or.inr ⟨2 * h m + 1, u', ?_⟩
      rw [iter_add, hrun, Option.bind_some, iter_one]
      simp [CProg.step, wrap_check hqL, glue_high u' _ (le_refl m)]

/-- When `U` runs for ever, the wrapper reaches the restart. -/
lemma budget_loop {q : ℕ} (hq : q ≤ U.length) {u : ℕ → ℕ} (hU : ¬ Stops U.step (q, u))
    (h : ℕ → ℕ) : ∃ k u', iter (wrap U m c).step k (q, glue m u h) =
      some (stR U, glue m u' (update h m 0)) := by
  cases hT : iter U.step (h m) (q, u) with
  | none => exact absurd ⟨_, hT⟩ hU
  | some d =>
    obtain ⟨q', u'⟩ := d
    have hrun := budget_run (c := c) hUt hUr _ q u h q' u' hq le_rfl hT
    rw [Nat.sub_self] at hrun
    rcases Nat.eq_or_lt_of_le (Uiter_le hUt _ hq hT) with rfl | hqL
    · exact absurd (stops_of_iter _ hT ⟨1, by rw [iter_one]; exact Ustep_none_iff.mpr le_rfl⟩) hU
    · refine ⟨2 * h m + 1, u', ?_⟩
      rw [iter_add, hrun, Option.bind_some, iter_one]
      simp [CProg.step, wrap_check hqL, glue_high u' _ (le_refl m)]

end Budget

end Conway

end Collatz.CtFiniteOrbits
