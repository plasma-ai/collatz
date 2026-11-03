import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.UniversalBlocks

/-!
# Register macros

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. The structured programs the compiler of `Universal.lean`
is assembled from, each with its exact big-step semantics: clearing a
register (`clearReg`), moving one register onto another (`moveReg`), copying
through a zero temporary (`copyReg`), and clearing a range (`clearRange`);
and the register discipline of compiled programs (`Clean`, `Regs`, `Spec`).
-/

namespace Collatz.CtCycleFiniteness

open Function

/-- Clear register `r`. -/
def clearReg (r : ℕ) : Prog := .loop r (.dec r)

/-- Add register `s` onto register `d` and clear `s`. -/
def moveReg (s d : ℕ) : Prog := .loop s (.inc d)

/-- Add register `s` onto register `d` through the temporary `t`. -/
def copyReg (s d t : ℕ) : Prog := .seq (.loop s (.seq (.inc d) (.inc t))) (moveReg t s)

/-- Clear the registers `o, …, o + n`. -/
def clearRange : ℕ → ℕ → Prog
  | 0, o => clearReg o
  | n + 1, o => .seq (clearReg o) (clearRange n (o + 1))

lemma eval_clearReg (r : ℕ) : ∀ v w, Eval (clearReg r) v w ↔ w = update v r 0 := by
  suffices h : ∀ N, ∀ v, v r = N → ∀ w, Eval (clearReg r) v w ↔ w = update v r 0 from
    fun v => h _ v rfl
  intro N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
  intro v hv w
  rw [clearReg, eval_loop_iff]
  constructor
  · rintro (⟨h0, rfl⟩ | ⟨h0, u, hu, hw⟩)
    · rw [← h0, update_eq_self]
    · rw [eval_dec_iff] at hu
      subst hu
      rw [← clearReg, ih _ (by simp; omega) _ rfl] at hw
      rw [hw]
      simp
  · intro hw
    rcases Nat.eq_zero_or_pos (v r) with h0 | h0
    · left; exact ⟨h0, by rw [hw, ← h0, update_eq_self]⟩
    · right
      refine ⟨h0, _, eval_dec_iff.mpr rfl, ?_⟩
      rw [← clearReg, ih _ (by simp; omega) _ rfl, hw]
      simp

lemma eval_moveReg {s d : ℕ} (hsd : s ≠ d) :
    ∀ v w, Eval (moveReg s d) v w ↔ w = update (update v d (v d + v s)) s 0 := by
  suffices h : ∀ N, ∀ v, v s = N → ∀ w,
      Eval (moveReg s d) v w ↔ w = update (update v d (v d + v s)) s 0 from
    fun v => h _ v rfl
  intro N
  induction N with
  | zero =>
    intro v hv w
    rw [moveReg, eval_loop_iff]
    simp only [hv, lt_self_iff_false, false_and, or_false, true_and, Nat.add_zero, update_eq_self]
    rw [← hv, update_eq_self]
  | succ N ih =>
    intro v hv w
    rw [moveReg, eval_loop_iff]
    simp only [hv, Nat.add_one_ne_zero, false_and, false_or, Nat.zero_lt_succ, true_and,
      eval_inc_iff, exists_eq_left]
    rw [← moveReg, ih _ (by simp [update_apply, Ne.symm hsd]; omega)]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [update_apply] <;>
      split_ifs <;> subst_vars <;> simp_all <;> omega

lemma eval_copyReg {s d t : ℕ} (hsd : s ≠ d) (hst : s ≠ t) (hdt : d ≠ t) {v : ℕ → ℕ}
    (ht : v t = 0) (w : ℕ → ℕ) : Eval (copyReg s d t) v w ↔ w = update v d (v d + v s) := by
  have hloop : ∀ N, ∀ v : ℕ → ℕ, v s = N → ∀ w, Eval (.loop s (.seq (.inc d) (.inc t))) v w ↔
      w = update (update (update v d (v d + v s)) t (v t + v s)) s 0 := by
    intro N
    induction N with
    | zero =>
      intro v hv w
      rw [eval_loop_iff]
      simp only [hv, lt_self_iff_false, false_and, or_false, true_and, Nat.add_zero,
        update_eq_self]
      rw [← hv, update_eq_self]
    | succ N ih =>
      intro v hv w
      rw [eval_loop_iff]
      simp only [hv, Nat.add_one_ne_zero, false_and, false_or, Nat.zero_lt_succ, true_and,
        eval_seq_iff, eval_inc_iff, exists_eq_left]
      rw [ih _ (by simp [update_apply, hsd, hst])]
      constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [update_apply] <;>
        split_ifs <;> subst_vars <;> simp_all <;> omega
  rw [copyReg, eval_seq_iff]
  simp only [hloop _ v rfl, exists_eq_left, eval_moveReg (Ne.symm hst)]
  constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [update_apply] <;>
    split_ifs <;> subst_vars <;> simp_all

lemma eval_clearRange (n : ℕ) : ∀ o v w, Eval (clearRange n o) v w ↔
    w = fun j => if o ≤ j ∧ j ≤ o + n then 0 else v j := by
  induction n with
  | zero =>
    intro o v w
    rw [clearRange, eval_clearReg]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [update_apply] <;>
      split_ifs <;> omega
  | succ n ih =>
    intro o v w
    rw [clearRange, eval_seq_iff]
    simp only [eval_clearReg, exists_eq_left, ih]
    constructor <;> intro h <;> rw [h] <;> funext j <;> simp only [update_apply] <;>
      split_ifs <;> omega

/-- Registers vanish from `b` on. -/
def Clean (b : ℕ) (v : ℕ → ℕ) : Prop := ∀ j, b ≤ j → v j = 0

/-- Input registers and an output register below the scratch base `b`, the
output distinct from the inputs. -/
def Regs {n : ℕ} (ins : Fin n → ℕ) (out b : ℕ) : Prop :=
  (∀ i, ins i < b) ∧ out < b ∧ ∀ i, ins i ≠ out

/-- The arguments read from the input registers. -/
def args {n : ℕ} (v : ℕ → ℕ) (ins : Fin n → ℕ) : List.Vector ℕ n := List.Vector.ofFn fun i => v (ins i)

/-- `p` computes `f` from the input registers into the zero output register,
with scratch from `b` on: it terminates exactly when `f` is defined, writes the
value into the output register and leaves every other register as it was. -/
def Spec {n : ℕ} (f : List.Vector ℕ n →. ℕ) (ins : Fin n → ℕ) (out b : ℕ) (p : Prog) : Prop :=
  ∀ v, Clean b v → v out = 0 → ∀ w, Eval p v w ↔ ∃ y ∈ f (args v ins), w = update v out y

/-- `f` compiles under every register discipline. -/
def Compilable {n : ℕ} (f : List.Vector ℕ n →. ℕ) : Prop :=
  ∀ ins out b, Regs ins out b → ∃ p, Spec f ins out b p

lemma args_congr {n : ℕ} {v w : ℕ → ℕ} {ins : Fin n → ℕ} (h : ∀ i, w (ins i) = v (ins i)) :
    args w ins = args v ins := by
  simp only [args, h]

/-- A vector written into the registers `o, …, o + n - 1`. -/
def writeVec {n : ℕ} (v : ℕ → ℕ) (o : ℕ) (x : List.Vector ℕ n) : ℕ → ℕ :=
  fun j => if h : o ≤ j ∧ j < o + n then x.get ⟨j - o, by omega⟩ else v j

lemma writeVec_nil (v : ℕ → ℕ) (o : ℕ) : writeVec v o List.Vector.nil = v := by
  funext j
  simp only [writeVec]
  rw [dite_eq_right_of_eq_false (eq_false (by omega))]

lemma writeVec_cons {n : ℕ} (v : ℕ → ℕ) (o a : ℕ) (x : List.Vector ℕ n) :
    writeVec v o (a ::ᵥ x) = writeVec (update v o a) (o + 1) x := by
  funext j
  simp only [writeVec]
  by_cases hj : j = o
  · subst hj
    rw [dite_eq_left_of_eq_true (eq_true (by omega)), dite_eq_right_of_eq_false (eq_false (by omega))]
    simp
  · by_cases hlt : o ≤ j ∧ j < o + (n + 1)
    · rw [dite_eq_left_of_eq_true (eq_true hlt), dite_eq_left_of_eq_true (eq_true (by omega))]
      have : (⟨j - o, by omega⟩ : Fin (n + 1)) = Fin.succ ⟨j - (o + 1), by omega⟩ :=
        Fin.ext (by simp; omega)
      rw [this, List.Vector.get_cons_succ]
    · rw [dite_eq_right_of_eq_false (eq_false hlt), dite_eq_right_of_eq_false (eq_false (by omega)), update_of_ne hj]

lemma writeVec_of_lt {n : ℕ} (v : ℕ → ℕ) {o : ℕ} (x : List.Vector ℕ n) {j : ℕ} (hj : j < o) :
    writeVec v o x j = v j := by
  simp only [writeVec]
  rw [dite_eq_right_of_eq_false (eq_false (by omega))]

lemma writeVec_of_ge {n : ℕ} (v : ℕ → ℕ) {o : ℕ} (x : List.Vector ℕ n) {j : ℕ} (hj : o + n ≤ j) :
    writeVec v o x j = v j := by
  simp only [writeVec]
  rw [dite_eq_right_of_eq_false (eq_false (by omega))]

lemma clean_writeVec {n : ℕ} {v : ℕ → ℕ} {o : ℕ} (hv : Clean o v) (x : List.Vector ℕ n) :
    Clean (o + n) (writeVec v o x) := fun j hj => by
  rw [writeVec_of_ge v x hj]
  exact hv j (by omega)

lemma args_writeVec {n : ℕ} (v : ℕ → ℕ) (o : ℕ) (x : List.Vector ℕ n) :
    args (writeVec v o x) (fun i => o + i) = x := by
  refine List.Vector.ext fun i => ?_
  simp only [args, List.Vector.get_ofFn, writeVec]
  rw [dite_eq_left_of_eq_true (eq_true (by omega))]
  congr 1
  ext
  simp

end Collatz.CtCycleFiniteness
