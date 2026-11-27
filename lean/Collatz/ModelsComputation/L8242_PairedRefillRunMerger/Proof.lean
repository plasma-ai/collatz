/-
Collatz/ModelsComputation/L8242_PairedRefillRunMerger/Proof.lean -- proof of
claim L8242.

Wiki claim: wiki/theory/models_computation/relational_induction/L8242_paired_refill_run_merger
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine carries: `aff w = (k, c)` computes the odd count and carry of a
  word, and `run_iff` shows `run w x = some y` exactly when
  `2 ^ |w| * y = 3 ^ k * x + c`, so nativity is a single divisibility.
* Finite certificates: `aff` of `V`, `B`, `P`, `Q`, `R_i` are evaluated by
  the kernel; the seven-state carry identity (1) is `stepR`.
* Run counter: `stepB` extracts the integer `f(Y)` from nativity of a
  block `B`, `cycle` and `cycles` pair seven `B` blocks with
  `R_0...R_6` and iterate.
* Merger and price: `merger_part` composes the prefix identities, the
  paired runs and `P`, `Q`; `lowSource` shows every nonempty source prefix
  exceeds `n` (`lowV`, `lowB`, `lowP` with the growth `grow_price`); the
  ratio bound `ratio_bound` follows from the growth of the `Y` values.
* Existence: `such_w_exist` takes the residue class of nativity of the
  source word (`exists_class`, `exists_native`) with `9 ∣ n`, and reads `w`
  off the prefix identities (`V_pow_back`).
-/
import Collatz.ModelsComputation.L8242_PairedRefillRunMerger.Statement
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.ZMod.Units

set_option exponentiation.threshold 30000

namespace Collatz.L8242

open Collatz

/-! ### Affine carries -/

/-- The odd count `k` and carry `c` of a word: its affine map is
`(3^k x + c)/2^|w|`. -/
def aff : List Letter → ℕ × ℕ
  | [] => (0, 0)
  | Letter.E :: w => ((aff w).1, 2 * (aff w).2)
  | Letter.O :: w => ((aff w).1 + 1, 3 ^ (aff w).1 + 2 * (aff w).2)

theorem run_nil (x : ℕ) : run [] x = some x := rfl

theorem run_cons (a : Letter) (w : List Letter) (x : ℕ) :
    run (a :: w) x = (step a x).bind (run w) := rfl

theorem run_append (u w : List Letter) (x : ℕ) :
    run (u ++ w) x = (run u x).bind (run w) := by
  induction u generalizing x with
  | nil => simp [run_nil]
  | cons a u ih =>
    rw [List.cons_append, run_cons, run_cons]
    cases step a x with
    | none => rfl
    | some z => simp only [Option.bind_some]; exact ih z

theorem run_iff (w : List Letter) (x y : ℕ) :
    run w x = some y ↔ 2 ^ w.length * y = 3 ^ (aff w).1 * x + (aff w).2 := by
  induction w generalizing x with
  | nil => simp [run_nil, aff, eq_comm]
  | cons a w ih =>
    rw [run_cons]
    cases a with
    | E =>
      simp only [step, aff, List.length_cons]
      by_cases hx : x % 2 = 0
      · simp only [hx, ite_true, Option.bind_some, collatzT]
        rw [ih]
        obtain ⟨x1, rfl⟩ : ∃ x1, x = 2 * x1 := ⟨x / 2, by omega⟩
        have : 2 * x1 / 2 = x1 := by omega
        rw [this, pow_succ]
        constructor <;> intro h <;> nlinarith
      · simp only [hx, ite_false, Option.bind_none]
        have h3 : 3 ^ (aff w).1 % 2 = 1 := by
          rw [Nat.pow_mod]; simp
        have hodd : (3 ^ (aff w).1 * x) % 2 = 1 := by
          rw [Nat.mul_mod, h3]; omega
        constructor
        · intro h; simp at h
        · intro h
          exfalso
          have h2 : (2 ^ (w.length + 1) * y) % 2 = 0 := by
            have : 2 ∣ 2 ^ (w.length + 1) * y :=
              Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) y
            omega
          omega
    | O =>
      simp only [step, aff, List.length_cons]
      by_cases hx : x % 2 = 1
      · simp only [hx, ite_true, Option.bind_some, collatzT, one_ne_zero, ite_false]
        rw [ih]
        obtain ⟨x1, rfl⟩ : ∃ x1, x = 2 * x1 + 1 := ⟨x / 2, by omega⟩
        have : (3 * (2 * x1 + 1) + 1) / 2 = 3 * x1 + 2 := by omega
        rw [this]
        simp only [pow_succ]
        constructor <;> intro h <;> nlinarith
      · have h0 : x % 2 = 0 := by omega
        simp only [hx, ite_false, Option.bind_none]
        have h3 : 3 ^ (aff w).1 % 2 = 1 := by
          rw [Nat.pow_mod]; simp
        have hodd : (3 ^ (aff w).1 * (3 * x + 1)) % 2 = 1 := by
          rw [Nat.mul_mod, h3]; omega
        constructor
        · intro h; simp at h
        · intro h
          exfalso
          have h2 : (2 ^ (w.length + 1) * y) % 2 = 0 := by
            have : 2 ∣ 2 ^ (w.length + 1) * y :=
              Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) y
            omega
          have : 3 ^ ((aff w).1 + 1) * x + (3 ^ (aff w).1 + 2 * (aff w).2)
              = 3 ^ (aff w).1 * (3 * x + 1) + 2 * (aff w).2 := by ring
          omega

theorem run_of_eq (w : List Letter) (x y : ℕ)
    (h : 2 ^ w.length * y = 3 ^ (aff w).1 * x + (aff w).2) : run w x = some y :=
  (run_iff w x y).2 h

theorem pow_zero_word (u : List Letter) : pow u 0 = [] := rfl

theorem pow_succ_word (u : List Letter) (m : ℕ) : pow u (m + 1) = u ++ pow u m := by
  simp [pow, List.replicate_succ]

/-! ### Finite certificates -/

theorem cert_V : aff V = (7, 2363) ∧ V.length = 11 := by decide +kernel

theorem cert_B : aff B = (36, 1052249959640429666) ∧ B.length = 57 := by
  decide +kernel

theorem cert_P :
    aff P = (52, 198213637769300544166615778) ∧ P.length = 86 := by decide +kernel

theorem cert_Q :
    aff Q = (53, 683016158960348730584615015) ∧ Q.length = 88 := by decide +kernel

theorem cert_OOE : aff (word "OOE") = (2, 5) ∧ (word "OOE").length = 3 := by
  decide +kernel

theorem cert_OOEO : aff (word "OOEO") = (3, 23) ∧ (word "OOEO").length = 4 := by
  decide +kernel

/-- The odd counts of `R_0, ..., R_6`. -/
def kTab (i : ℕ) : ℕ := [37, 36, 37, 35, 51, 29, 27].getD i 0

/-- The carries of `R_0, ..., R_6`. -/
def cTab (i : ℕ) : ℕ :=
  [10016071946912374183, 4582767840114689582, 3858779022868720715,
    6195736177724966704, 69636104661994513034858281, 37613179936974359,
    137559541316239016].getD i 0

/-- The exponents `e_i` of the head states `H_i`. -/
def eTab (i : ℕ) : ℕ := [0, 1, 1, 2, 1, 16, 9].getD i 0

/-- The constants `d_i` of the head states `H_i`. -/
def dTab (i : ℕ) : ℕ := [17, 10, 5, 68, 7, 1, 173108].getD i 0

theorem cert_R : ∀ i < 7, (aff (R.getD i [])).1 = kTab i ∧
    (aff (R.getD i [])).2 = cTab i ∧ (R.getD i []).length = 57 := by
  decide +kernel

/-! ### The block `V` and its powers -/

theorem V_step (x a : ℕ) (h : x + 17 = 2 ^ 11 * a) :
    ∃ y, run V x = some y ∧ y + 17 = 3 ^ 7 * a := by
  refine ⟨3 ^ 7 * a - 17, ?_, ?_⟩
  · apply run_of_eq
    rw [cert_V.1, cert_V.2]
    norm_num at h ⊢
    omega
  · norm_num at h ⊢
    omega

theorem V_step_back (x y : ℕ) (h : run V x = some y) :
    ∃ a, x + 17 = 2 ^ 11 * a ∧ y + 17 = 3 ^ 7 * a := by
  rw [run_iff, cert_V.1, cert_V.2] at h
  norm_num at h ⊢
  exact ⟨(x + 17) / 2048, by omega, by omega⟩

theorem V_pow (j : ℕ) : ∀ x a : ℕ, x + 17 = 2 ^ (11 * j) * a →
    ∃ y, run (pow V j) x = some y ∧ y + 17 = 3 ^ (7 * j) * a := by
  induction j with
  | zero => intro x a h; exact ⟨x, rfl, by simpa using h⟩
  | succ j ih =>
    intro x a h
    rw [pow_succ_word]
    obtain ⟨y1, hy1, hy1'⟩ := V_step x (2 ^ (11 * j) * a)
      (by rw [h]; ring)
    obtain ⟨y, hy, hy'⟩ := ih y1 (3 ^ 7 * a) (by rw [hy1']; ring)
    refine ⟨y, ?_, ?_⟩
    · rw [run_append, hy1, Option.bind_some, hy]
    · rw [hy']; ring

theorem V_pow_back (j : ℕ) : ∀ x y : ℕ, run (pow V j) x = some y →
    ∃ a, x + 17 = 2 ^ (11 * j) * a ∧ y + 17 = 3 ^ (7 * j) * a := by
  induction j with
  | zero =>
    intro x y h
    rw [pow_zero_word, run_nil] at h
    cases h
    exact ⟨x + 17, by simp, by simp⟩
  | succ j ih =>
    intro x y h
    rw [pow_succ_word, run_append] at h
    cases hv : run V x with
    | none => rw [hv] at h; simp at h
    | some y1 =>
      rw [hv, Option.bind_some] at h
      obtain ⟨a', ha1, ha2⟩ := V_step_back x y1 hv
      obtain ⟨a'', hb1, hb2⟩ := ih y1 y h
      have hdvd : 2 ^ (11 * j) ∣ a' := by
        have h1 : 2 ^ (11 * j) ∣ 3 ^ 7 * a' := ⟨a'', by omega⟩
        exact (Nat.Coprime.pow (11 * j) 7 (by decide : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h1
      obtain ⟨a0, rfl⟩ := hdvd
      refine ⟨a0, ?_, ?_⟩
      · rw [ha1]; ring
      · have : a'' = 3 ^ 7 * a0 := by
          have hp : 0 < 2 ^ (11 * j) := by positivity
          apply Nat.eq_of_mul_eq_mul_left hp
          rw [← hb1, ha2]; ring
        rw [hb2, this]; ring

/-! ### The seven-state carry identity and the run counter -/

/-- `f = 3^34 (9Y+19) / 2^57`: the head `Y` after one block. -/
def Step (Y f : ℕ) : Prop :=
  2 ^ 57 * f = 3 ^ 34 * (9 * Y + 19)

/-- `m` blocks multiply `Y` by at least `(3^36/2^57)^m`. -/
def Grows (m Y Y' : ℕ) : Prop :=
  (3 ^ 36) ^ m * Y ≤ (2 ^ 57) ^ m * Y'

theorem Step.lt {Y f : ℕ} (h : Step Y f) : Y < f := by
  unfold Step at h
  norm_num at h
  linarith

theorem Step.grows {Y f : ℕ} (h : Step Y f) : Grows 1 Y f := by
  unfold Step at h
  unfold Grows
  norm_num at h ⊢
  linarith

theorem Grows.zero (Y : ℕ) : Grows 0 Y Y := by simp [Grows]

theorem Grows.trans {m m' Y Y' Y'' : ℕ} (h : Grows m Y Y') (h' : Grows m' Y' Y'') :
    Grows (m + m') Y Y'' := by
  unfold Grows at *
  calc (3 ^ 36) ^ (m + m') * Y = (3 ^ 36) ^ m' * ((3 ^ 36) ^ m * Y) := by ring
    _ ≤ (3 ^ 36) ^ m' * ((2 ^ 57) ^ m * Y') := Nat.mul_le_mul_left _ h
    _ = (2 ^ 57) ^ m * ((3 ^ 36) ^ m' * Y') := by ring
    _ ≤ (2 ^ 57) ^ m * ((2 ^ 57) ^ m' * Y'') := Nat.mul_le_mul_left _ h'
    _ = (2 ^ 57) ^ (m + m') * Y'' := by ring

theorem stepB_of {Y f z : ℕ} (hY : 10 ≤ Y) (hf : Step Y f) (hz : z + 17 = 3 * Y) :
    ∃ z1, run B z = some z1 ∧ z1 + 17 = 3 * f := by
  have hlt := hf.lt
  unfold Step at hf
  obtain ⟨z1, hz1⟩ : ∃ z1, 3 * f = 17 + z1 := Nat.exists_eq_add_of_le (by linarith)
  refine ⟨z1, ?_, by linarith⟩
  apply run_of_eq
  rw [cert_B.1, cert_B.2]
  norm_num at hf ⊢
  linarith

theorem stepB_back {Y z z1 : ℕ} (hz : z + 17 = 3 * Y) (h : run B z = some z1) :
    ∃ f, Step Y f ∧ z1 + 17 = 3 * f := by
  rw [run_iff, cert_B.1, cert_B.2] at h
  have e : 2 ^ 57 * (z1 + 17) = 3 ^ 35 * (9 * Y + 19) := by
    norm_num at h ⊢
    linarith
  have h1 : 3 ^ 35 ∣ z1 + 17 :=
    (Nat.Coprime.pow 35 57 (by decide : Nat.Coprime 3 2)).dvd_of_dvd_mul_left ⟨_, e⟩
  obtain ⟨g, hg⟩ := h1
  have hg2 : 2 ^ 57 * g = 9 * Y + 19 := by
    apply Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 3 ^ 35)
    rw [← e, hg]; ring
  refine ⟨3 ^ 34 * g, ?_, ?_⟩
  · unfold Step
    rw [← hg2]; ring
  · rw [hg]; ring

theorem stepR {i : ℕ} (hi : i < 7) {Y f x : ℕ} (hY : 10 ≤ Y) (hf : Step Y f)
    (hx : x + dTab i = 4 * 3 ^ eTab i * Y) :
    ∃ y, run (R.getD i []) x = some y ∧
      y + dTab ((i + 1) % 7) = 4 * 3 ^ eTab ((i + 1) % 7) * f := by
  have hlt := hf.lt
  unfold Step at hf
  obtain ⟨hk, hc, hl⟩ := cert_R i hi
  have key : ∀ y, 2 ^ 57 * y = 3 ^ kTab i * x + cTab i →
      run (R.getD i []) x = some y := by
    intro y hy
    apply run_of_eq
    rw [hl, hk, hc]
    exact hy
  have hle : dTab ((i + 1) % 7) ≤ 4 * 3 ^ eTab ((i + 1) % 7) * f := by
    interval_cases i <;> norm_num [eTab, dTab] <;> linarith
  obtain ⟨y, hy⟩ := Nat.exists_eq_add_of_le hle
  refine ⟨y, key y ?_, by linarith⟩
  interval_cases i <;> norm_num [kTab, cTab, eTab, dTab] at hx hf hy ⊢ <;> linarith

theorem run_append_of {u w : List Letter} {x y z : ℕ} (h1 : run u x = some y)
    (h2 : run w y = some z) : run (u ++ w) x = some z := by
  rw [run_append, h1, Option.bind_some, h2]

theorem run_pow_succ_of {u : List Letter} {j x y z : ℕ} (h1 : run u x = some y)
    (h2 : run (pow u j) y = some z) : run (pow u (j + 1)) x = some z := by
  rw [pow_succ_word]
  exact run_append_of h1 h2

theorem Rall_eq : Rall = R.getD 0 [] ++ (R.getD 1 [] ++ (R.getD 2 [] ++
    (R.getD 3 [] ++ (R.getD 4 [] ++ (R.getD 5 [] ++ R.getD 6 []))))) := by
  decide +kernel

theorem pairStep {i : ℕ} (hi : i < 7) {Y z x' x : ℕ} (U : List Letter) (hY : 10 ≤ Y)
    (hz : z + 17 = 3 * Y) (hx' : x' + dTab i = 4 * 3 ^ eTab i * Y)
    (h : run (B ++ U) z = some x) :
    ∃ f z1 y, Step Y f ∧ 10 ≤ f ∧ z1 + 17 = 3 * f ∧ run B z = some z1 ∧
      run U z1 = some x ∧ y + dTab ((i + 1) % 7) = 4 * 3 ^ eTab ((i + 1) % 7) * f ∧
      run (R.getD i []) x' = some y := by
  rw [run_append] at h
  cases hB : run B z with
  | none => rw [hB] at h; simp at h
  | some z1 =>
    rw [hB, Option.bind_some] at h
    obtain ⟨f, hf, hz1⟩ := stepB_back hz hB
    obtain ⟨y, hy, hy'⟩ := stepR hi hY hf hx'
    exact ⟨f, z1, y, hf, by have := hf.lt; omega, hz1, rfl, h, hy', hy⟩

theorem cycle {Y z z' x : ℕ} (U : List Letter) (hY : 10 ≤ Y) (hz : z + 17 = 3 * Y)
    (hz' : z' + 17 = 4 * Y) (h : run (pow B 7 ++ U) z = some x) :
    ∃ Y' z1 z1', 10 ≤ Y' ∧ Grows 7 Y Y' ∧ z1 + 17 = 3 * Y' ∧
      run (pow B 7) z = some z1 ∧ run U z1 = some x ∧ z1' + 17 = 4 * Y' ∧
      run Rall z' = some z1' := by
  have hx0 : z' + dTab 0 = 4 * 3 ^ eTab 0 * Y := by
    norm_num [dTab, eTab]; omega
  rw [pow_succ_word, List.append_assoc] at h
  obtain ⟨Y1, z1, x1, hs1, hY1, hz1, hB1, h1, hx1, hR1⟩ :=
    pairStep (i := 0) (by norm_num) _ hY hz hx0 h
  rw [pow_succ_word, List.append_assoc] at h1
  obtain ⟨Y2, z2, x2, hs2, hY2, hz2, hB2, h2, hx2, hR2⟩ :=
    pairStep (i := 1) (by norm_num) _ hY1 hz1 hx1 h1
  rw [pow_succ_word, List.append_assoc] at h2
  obtain ⟨Y3, z3, x3, hs3, hY3, hz3, hB3, h3, hx3, hR3⟩ :=
    pairStep (i := 2) (by norm_num) _ hY2 hz2 hx2 h2
  rw [pow_succ_word, List.append_assoc] at h3
  obtain ⟨Y4, z4, x4, hs4, hY4, hz4, hB4, h4, hx4, hR4⟩ :=
    pairStep (i := 3) (by norm_num) _ hY3 hz3 hx3 h3
  rw [pow_succ_word, List.append_assoc] at h4
  obtain ⟨Y5, z5, x5, hs5, hY5, hz5, hB5, h5, hx5, hR5⟩ :=
    pairStep (i := 4) (by norm_num) _ hY4 hz4 hx4 h4
  rw [pow_succ_word, List.append_assoc] at h5
  obtain ⟨Y6, z6, x6, hs6, hY6, hz6, hB6, h6, hx6, hR6⟩ :=
    pairStep (i := 5) (by norm_num) _ hY5 hz5 hx5 h5
  rw [pow_succ_word, List.append_assoc] at h6
  obtain ⟨Y7, z7, x7, hs7, hY7, hz7, hB7, h7, hx7, hR7⟩ :=
    pairStep (i := 6) (by norm_num) _ hY6 hz6 hx6 h6
  rw [pow_zero_word, List.nil_append] at h7
  refine ⟨Y7, z7, x7, hY7, ?_, hz7, ?_, h7, ?_, ?_⟩
  · have g1 := hs1.grows
    have g2 := hs2.grows
    have g3 := hs3.grows
    have g4 := hs4.grows
    have g5 := hs5.grows
    have g6 := hs6.grows
    have g7 := hs7.grows
    exact (((((g1.trans g2).trans g3).trans g4).trans g5).trans g6).trans g7
  · exact run_pow_succ_of hB1 (run_pow_succ_of hB2 (run_pow_succ_of hB3
      (run_pow_succ_of hB4 (run_pow_succ_of hB5 (run_pow_succ_of hB6
        (run_pow_succ_of hB7 rfl))))))
  · simpa [dTab, eTab] using hx7
  · rw [Rall_eq]
    exact run_append_of hR1 (run_append_of hR2 (run_append_of hR3 (run_append_of hR4
      (run_append_of hR5 (run_append_of hR6 (by simpa using hR7))))))

theorem pow_add_word (u : List Letter) (a b : ℕ) : pow u (a + b) = pow u a ++ pow u b := by
  unfold pow
  rw [List.replicate_add, List.flatten_append]

theorem cycles (t : ℕ) : ∀ {Y z z' x : ℕ} (U : List Letter), 10 ≤ Y → z + 17 = 3 * Y →
    z' + 17 = 4 * Y → run (pow B (7 * t) ++ U) z = some x →
    ∃ Y' z1 z1', 10 ≤ Y' ∧ Grows (7 * t) Y Y' ∧ z1 + 17 = 3 * Y' ∧
      run (pow B (7 * t)) z = some z1 ∧ run U z1 = some x ∧ z1' + 17 = 4 * Y' ∧
      run (pow Rall t) z' = some z1' := by
  induction t with
  | zero =>
    intro Y z z' x U hY hz hz' h
    rw [Nat.mul_zero, pow_zero_word, List.nil_append] at h
    exact ⟨Y, z, z', hY, by simpa using Grows.zero Y, hz, by simp [pow_zero_word, run_nil],
      h, hz', by simp [pow_zero_word, run_nil]⟩
  | succ t ih =>
    intro Y z z' x U hY hz hz' h
    rw [Nat.mul_succ, Nat.add_comm, pow_add_word, List.append_assoc] at h
    obtain ⟨Y1, z1, z1', hY1, hg1, hz1, hB1, h1, hz1', hR1⟩ := cycle _ hY hz hz' h
    obtain ⟨Y2, z2, z2', hY2, hg2, hz2, hB2, h2, hz2', hR2⟩ := ih U hY1 hz1 hz1' h1
    refine ⟨Y2, z2, z2', hY2, ?_, hz2, ?_, h2, hz2', ?_⟩
    · rw [Nat.mul_succ, Nat.add_comm]
      exact hg1.trans hg2
    · rw [Nat.mul_succ, Nat.add_comm, pow_add_word]
      exact run_append_of hB1 hB2
    · rw [pow_succ_word]
      exact run_append_of hR1 hR2

/-! ### Original price: every prefix stays above `n` -/

/-- Every nonempty prefix of `W`, run from `x`, lands above `n`. -/
def Low (W : List Letter) (x n : ℕ) : Prop :=
  ∀ k, 1 ≤ k → k ≤ W.length → ∀ y, run (W.take k) x = some y → n < y

theorem Low.append {U1 U2 : List Letter} {x n : ℕ} (h1 : Low U1 x n)
    (h2 : ∀ y, run U1 x = some y → Low U2 y n) : Low (U1 ++ U2) x n := by
  intro k hk1 hk2 y hy
  by_cases hk : k ≤ U1.length
  · rw [List.take_append_of_le_length hk] at hy
    exact h1 k hk1 hk y hy
  · rw [List.take_append, List.take_of_length_le (by omega), run_append] at hy
    cases hr : run U1 x with
    | none => rw [hr] at hy; simp at hy
    | some y1 =>
      rw [hr, Option.bind_some] at hy
      refine h2 y1 hr (k - U1.length) (by omega) ?_ y hy
      rw [List.length_append] at hk2
      omega

theorem low_gen {U : List Letter} {a b n x : ℕ}
    (hU : ∀ k, 1 ≤ k → k ≤ U.length → b * 2 ^ k ≤ a * 3 ^ (aff (U.take k)).1)
    (hx : a * n < b * x) : Low U x n := by
  intro k hk1 hk2 y hy
  have hlen : (U.take k).length = k := by
    rw [List.length_take]; omega
  rw [run_iff, hlen] at hy
  have h1 := hU k hk1 hk2
  set j := (aff (U.take k)).1
  set c := (aff (U.take k)).2
  have hp : 0 < 2 ^ k := by positivity
  have h2 : b * 2 ^ k * x ≤ a * 3 ^ j * x := Nat.mul_le_mul_right _ h1
  have h3 : a * n * 2 ^ k < b * x * 2 ^ k := Nat.mul_lt_mul_of_pos_right hx hp
  have h4 : 2 ^ k * (a * n) < 2 ^ k * (a * y) := by nlinarith
  exact Nat.lt_of_mul_lt_mul_left (Nat.lt_of_mul_lt_mul_left h4)

theorem cert_lowV : ∀ k < 12, 1 ≤ k → 1 * 2 ^ k ≤ 1 * 3 ^ (aff (V.take k)).1 := by
  decide +kernel

theorem cert_lowB : ∀ k < 58, 1 ≤ k → 1 * 2 ^ k ≤ 2 * 3 ^ (aff (B.take k)).1 := by
  decide +kernel

theorem V_ge {x y : ℕ} (h : run V x = some y) : x ≤ y := by
  rw [run_iff, cert_V.1, cert_V.2] at h
  norm_num at h
  omega

theorem B_gt {x y : ℕ} (h : run B x = some y) : x ≤ y := by
  rw [run_iff, cert_B.1, cert_B.2] at h
  norm_num at h
  linarith

theorem lowV {n : ℕ} (m : ℕ) : ∀ x, n < x → Low (pow V m) x n := by
  induction m with
  | zero => intro x hx k hk1 hk2 y hy; simp [pow_zero_word] at hk2; omega
  | succ m ih =>
    intro x hx
    rw [pow_succ_word]
    refine Low.append ?_ ?_
    · refine low_gen (a := 1) (b := 1) ?_ (by omega)
      intro k hk1 hk2
      exact cert_lowV k (by rw [cert_V.2] at hk2; omega) hk1
    · intro y hy
      exact ih y (lt_of_lt_of_le hx (V_ge hy))

theorem lowB {n : ℕ} (m : ℕ) : ∀ x, 2 * n < x → Low (pow B m) x n := by
  induction m with
  | zero => intro x hx k hk1 hk2 y hy; simp [pow_zero_word] at hk2; omega
  | succ m ih =>
    intro x hx
    rw [pow_succ_word]
    refine Low.append ?_ ?_
    · refine low_gen (a := 2) (b := 1) ?_ (by omega)
      intro k hk1 hk2
      exact cert_lowB k (by rw [cert_B.2] at hk2; omega) hk1
    · intro y hy
      exact ih y (lt_of_lt_of_le hx (B_gt hy))

theorem B_pow_ge (m : ℕ) : ∀ {x y : ℕ}, run (pow B m) x = some y → x ≤ y := by
  induction m with
  | zero => intro x y h; rw [pow_zero_word, run_nil] at h; cases h; exact le_rfl
  | succ m ih =>
    intro x y h
    rw [pow_succ_word, run_append] at h
    cases hr : run B x with
    | none => rw [hr] at h; simp at h
    | some y1 =>
      rw [hr, Option.bind_some] at h
      exact (B_gt hr).trans (ih h)

theorem ratio_ge (a b : ℕ) (hb : b * 2 ^ (11 * 37) ≤ a * 3 ^ (7 * 37)) :
    ∀ r, 37 ≤ r → b * 2 ^ (11 * r) ≤ a * 3 ^ (7 * r) ∧
      a * 3 ^ (7 * 37) + b * 2 ^ (11 * r) ≤ a * 3 ^ (7 * r) + b * 2 ^ (11 * 37) := by
  intro r hr
  induction r, hr using Nat.le_induction with
  | base => exact ⟨hb, le_refl _⟩
  | succ r hr ih =>
    obtain ⟨h1, h2⟩ := ih
    have e1 : b * 2 ^ (11 * (r + 1)) = 2 ^ 11 * (b * 2 ^ (11 * r)) := by
      rw [show 11 * (r + 1) = 11 * r + 11 by ring, pow_add]; ring
    have e2 : a * 3 ^ (7 * (r + 1)) = 3 ^ 7 * (a * 3 ^ (7 * r)) := by
      rw [show 7 * (r + 1) = 7 * r + 7 by ring, pow_add]; ring
    have hA := Nat.zero_le (a * 3 ^ (7 * r))
    have hC := Nat.zero_le (b * 2 ^ (11 * r))
    rw [e1, e2]
    constructor <;> linarith

theorem grow_arith {A C D F g e w : ℕ} (hw : 1 ≤ w) (h1 : C ≤ A) (h2 : F + C ≤ A + D)
    (hs : g + D < F + e) : g + C * w < A * w + e := by
  have hw' : (1 : ℤ) ≤ w := by exact_mod_cast hw
  have h1' : (C : ℤ) ≤ A := by exact_mod_cast h1
  have h2' : (F : ℤ) + C ≤ A + D := by exact_mod_cast h2
  have hs' : (g : ℤ) + D < F + e := by exact_mod_cast hs
  have : (g : ℤ) + C * w < A * w + e := by
    nlinarith [mul_nonneg (sub_nonneg.2 h1') (sub_nonneg.2 hw')]
  exact_mod_cast this

theorem grow_price {a b g e w r : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hb : b * 2 ^ (11 * 37) ≤ a * 3 ^ (7 * 37))
    (hs : g + b * 2 ^ (11 * 37) < a * 3 ^ (7 * 37) + e) :
    g + b * 2 ^ (11 * r) * w < a * 3 ^ (7 * r) * w + e := by
  obtain ⟨h1, h2⟩ := ratio_ge a b hb r hr
  exact grow_arith hw h1 h2 hs

theorem cert_lowP : ∀ k < 87, 1 ≤ k →
    2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ ((aff (P.take k)).1 + 2) * 3 ^ 259 ∧
    51 * 3 ^ (aff (P.take k)).1 + 2 ^ (k + 3) * 2 ^ 407 <
      3 ^ ((aff (P.take k)).1 + 2) * 3 ^ 259 + (3 * (aff (P.take k)).2 + 47 * 2 ^ k) := by
  decide +kernel

theorem lowP {r w n z0 : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) (hz0 : z0 + 17 = 3 * (3 ^ (7 * r) * w)) :
    ∀ y1, z0 ≤ y1 → Low P y1 n := by
  intro y1 hy1 k hk1 hk2 y hy
  have hlen : (P.take k).length = k := by
    rw [List.length_take]; omega
  rw [run_iff, hlen] at hy
  rw [cert_P.2] at hk2
  obtain ⟨hb, hs⟩ := cert_lowP k (by omega) hk1
  have hg := grow_price (a := 3 ^ ((aff (P.take k)).1 + 2)) (b := 2 ^ (k + 3))
    (g := 51 * 3 ^ (aff (P.take k)).1) (e := 3 * (aff (P.take k)).2 + 47 * 2 ^ k)
    (w := w) hr hw hb hs
  generalize (aff (P.take k)).1 = j at *
  generalize (aff (P.take k)).2 = c at *
  rw [pow_add, pow_add] at hg
  by_contra hle
  have hle' : y ≤ n := by omega
  have h1 : 2 ^ k * y ≤ 2 ^ k * n := Nat.mul_le_mul_left _ hle'
  have h2 : 3 ^ j * (3 * (3 ^ (7 * r) * w)) ≤ 3 ^ j * (y1 + 17) :=
    Nat.mul_le_mul_left _ (by omega)
  have h3 : 2 ^ k * (3 * n + 47) = 2 ^ k * (8 * (2 ^ (11 * r) * w)) := by rw [hn]
  nlinarith

theorem cert_lowOOE : ∀ k < 4, 1 ≤ k →
    2 ^ k ≤ 3 ^ (aff ((word "OOE").take k)).1 ∧ 0 < (aff ((word "OOE").take k)).2 := by
  decide +kernel

theorem lowOOE {n : ℕ} : Low (word "OOE") n n := by
  intro k hk1 hk2 y hy
  rw [cert_OOE.2] at hk2
  have hlen : ((word "OOE").take k).length = k := by
    rw [List.length_take, cert_OOE.2]; omega
  rw [run_iff, hlen] at hy
  obtain ⟨h1, h2⟩ := cert_lowOOE k (by omega) hk1
  generalize (aff ((word "OOE").take k)).1 = j at *
  generalize (aff ((word "OOE").take k)).2 = c at *
  have h3 : 2 ^ k * n ≤ 3 ^ j * n := Nat.mul_le_mul_right _ h1
  exact Nat.lt_of_mul_lt_mul_left (a := 2 ^ k) (by omega)

theorem lowSource {r t w n : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) : Low (source r t) n n := by
  have hs : source r t = word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ P)) := by
    simp [source, List.append_assoc]
  rw [hs]
  have hq : 2 ^ (11 * 37) ≤ 2 ^ (11 * r) * w := by
    calc 2 ^ (11 * 37) ≤ 2 ^ (11 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 ^ (11 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 2 ^ (11 * r) * w := Nat.mul_le_mul_left _ hw
  have hratio : 16 * 2 ^ (11 * r) ≤ 9 * 3 ^ (7 * r) :=
    (ratio_ge 9 16 (by decide +kernel) r hr).1
  have hratio' : 16 * (2 ^ (11 * r) * w) ≤ 9 * (3 ^ (7 * r) * w) := by
    calc 16 * (2 ^ (11 * r) * w) = (16 * 2 ^ (11 * r)) * w := by ring
      _ ≤ (9 * 3 ^ (7 * r)) * w := Nat.mul_le_mul_right _ hratio
      _ = 9 * (3 ^ (7 * r) * w) := by ring
  have h407 : 100 ≤ 2 ^ (11 * 37) := by decide +kernel
  generalize hq' : 2 ^ (11 * r) * w = q at *
  generalize hp' : 3 ^ (7 * r) * w = p' at *
  refine Low.append lowOOE (fun za hza => ?_)
  have hza' := hza
  rw [run_iff, cert_OOE.1, cert_OOE.2] at hza'
  norm_num at hza'
  have hza2 : za + 17 = 2 ^ (11 * r) * (3 * w) := by
    have : 2 ^ (11 * r) * (3 * w) = 3 * q := by rw [← hq']; ring
    omega
  refine Low.append (lowV r za (by omega)) (fun z0 hz0 => ?_)
  obtain ⟨z0', hz0', hz0e⟩ := V_pow r za (3 * w) hza2
  rw [hz0] at hz0'
  cases hz0'
  have hz0f : z0 + 17 = 3 * (3 ^ (7 * r) * w) := by rw [hz0e]; ring
  rw [hp'] at hz0f
  refine Low.append (lowB (7 * t) z0 (by omega)) (fun y1 hy1 => ?_)
  have hge := B_pow_ge (7 * t) hy1
  refine lowP hr hw ?_ ?_ y1 (by omega)
  · rw [hq']; exact hn
  · rw [hp']; exact hz0f

/-! ### The merger -/

theorem ratio_bound {r t w n x Y' : ℕ} (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w))
    (hG : (3 ^ 36) ^ (7 * t) * (3 ^ (7 * r) * w) ≤ (2 ^ 57) ^ (7 * t) * Y')
    (hx : 3 ^ 53 * Y' < 2 ^ 86 * x) (hnpos : 0 < n) :
    (3 ^ 54 / 2 ^ 89 : ℚ) * rho ^ r * (3 ^ 36 / 2 ^ 57 : ℚ) ^ (7 * t) <
      (x : ℚ) / (n : ℚ) := by
  have N : 3 ^ 54 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t) * n <
      x * 2 ^ 89 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) := by
    calc 3 ^ 54 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t) * n
        = (3 ^ 53 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t)) * (3 * n) := by ring
      _ < (3 ^ 53 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t)) * (8 * (2 ^ (11 * r) * w)) :=
          Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
      _ = 8 * 2 ^ (11 * r) * (3 ^ 53 * ((3 ^ 36) ^ (7 * t) * (3 ^ (7 * r) * w))) := by ring
      _ ≤ 8 * 2 ^ (11 * r) * (3 ^ 53 * ((2 ^ 57) ^ (7 * t) * Y')) := by gcongr
      _ = 8 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) * (3 ^ 53 * Y') := by ring
      _ < 8 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) * (2 ^ 86 * x) :=
          Nat.mul_lt_mul_of_pos_left hx (by positivity)
      _ = x * 2 ^ 89 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) := by ring
  have key : ((3 : ℚ) ^ 54 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t) * n) <
      x * 2 ^ 89 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) := by exact_mod_cast N
  have hn' : (0 : ℚ) < n := by exact_mod_cast hnpos
  have hD : (0 : ℚ) < 2 ^ 89 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t) := by positivity
  rw [lt_div_iff₀ hn']
  have e : (3 ^ 54 / 2 ^ 89 : ℚ) * rho ^ r * (3 ^ 36 / 2 ^ 57 : ℚ) ^ (7 * t) * n =
      ((3 : ℚ) ^ 54 * 3 ^ (7 * r) * (3 ^ 36) ^ (7 * t) * n) /
        (2 ^ 89 * 2 ^ (11 * r) * (2 ^ 57) ^ (7 * t)) := by
    unfold rho
    rw [show (2187 / 2048 : ℚ) = 3 ^ 7 / 2 ^ 11 by norm_num, div_pow, div_pow, ← pow_mul,
      ← pow_mul]
    ring
  rw [e, div_lt_iff₀ hD]
  linarith

theorem merger_part : mergerPart := by
  intro r t w hr hw hodd hmod hnat
  have hw1 : 1 ≤ w := hw
  have hq407 : 2 ^ (11 * 37) ≤ 2 ^ (11 * r) * w := by
    calc 2 ^ (11 * 37) ≤ 2 ^ (11 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 ^ (11 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 2 ^ (11 * r) * w := Nat.mul_le_mul_left _ hw1
  have h407 : 100 ≤ 2 ^ (11 * 37) := by decide +kernel
  have hXq : 2 ^ (11 * r + 3) * w = 8 * (2 ^ (11 * r) * w) := by ring
  have hmod' : 2 ^ (11 * r + 3) * w % 27 = 20 := hmod
  rw [hXq] at hmod'
  have hn3 : 3 * nOf r w + 47 = 8 * (2 ^ (11 * r) * w) := by
    unfold nOf; rw [hXq]; omega
  have h9 : 9 ∣ 8 * nOf r w + 27 := by omega
  have hh9 : 9 * hOf (nOf r w) = 8 * nOf r w + 27 := by unfold hOf; omega
  have hnbig : 100 ≤ nOf r w := by omega
  refine ⟨h9, by omega, by omega, ?_⟩
  obtain ⟨x, hx⟩ := hnat
  have hs : source r t = word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ P)) := by
    simp [source, List.append_assoc]
  have hx0 := hx
  rw [hs, run_append] at hx
  have hza : run (word "OOE") (nOf r w) = some (3 * (2 ^ (11 * r) * w) - 17) := by
    apply run_of_eq
    rw [cert_OOE.1, cert_OOE.2]
    norm_num
    omega
  rw [hza, Option.bind_some, run_append] at hx
  have hza2 : (3 * (2 ^ (11 * r) * w) - 17) + 17 = 2 ^ (11 * r) * (3 * w) := by
    have : 2 ^ (11 * r) * (3 * w) = 3 * (2 ^ (11 * r) * w) := by ring
    omega
  obtain ⟨z0, hz0, hz0e⟩ := V_pow r _ (3 * w) hza2
  rw [hz0, Option.bind_some] at hx
  have h3r : 10 ≤ 3 ^ (7 * r) := by
    calc 10 ≤ 3 ^ 3 := by norm_num
      _ ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hY10 : 10 ≤ 3 ^ (7 * r) * w := by
    calc 10 ≤ 3 ^ (7 * r) := h3r
      _ = 3 ^ (7 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 3 ^ (7 * r) * w := Nat.mul_le_mul_left _ hw1
  have hz0Y : z0 + 17 = 3 * (3 ^ (7 * r) * w) := by rw [hz0e]; ring
  have hzb : run (word "OOEO") (hOf (nOf r w)) = some (4 * (2 ^ (11 * r) * w) - 17) := by
    apply run_of_eq
    rw [cert_OOEO.1, cert_OOEO.2]
    norm_num
    omega
  have hzb2 : (4 * (2 ^ (11 * r) * w) - 17) + 17 = 2 ^ (11 * r) * (4 * w) := by
    have : 2 ^ (11 * r) * (4 * w) = 4 * (2 ^ (11 * r) * w) := by ring
    omega
  obtain ⟨z0', hz0', hz0e'⟩ := V_pow r _ (4 * w) hzb2
  have hz0'Y : z0' + 17 = 4 * (3 ^ (7 * r) * w) := by rw [hz0e']; ring
  obtain ⟨Y', z1, z1', hY'10, hG, hz1, hB, hP, hz1', hR⟩ :=
    cycles t P hY10 hz0Y hz0'Y hx
  have hP' := hP
  rw [run_iff, cert_P.1, cert_P.2] at hP'
  have hQ : run Q z1' = some x := by
    apply run_of_eq
    rw [cert_Q.1, cert_Q.2]
    norm_num at hP' ⊢
    linarith
  have hxK : 3 ^ 53 * Y' < 2 ^ 86 * x := by
    norm_num at hP' ⊢
    linarith
  refine ⟨x, hx0, ?_, ?_, ?_⟩
  · have ht : target r t = word "OOEO" ++ (pow V r ++ (pow Rall t ++ Q)) := by
      simp [target, List.append_assoc]
    rw [ht]
    exact run_append_of hzb (run_append_of hz0' (run_append_of hR hQ))
  · intro p hp hne
    obtain ⟨u, hu⟩ := hp
    have hdef : ∃ y, run p (nOf r w) = some y := by
      rw [← hu, run_append] at hx0
      cases hr : run p (nOf r w) with
      | none => rw [hr] at hx0; simp at hx0
      | some y => exact ⟨y, rfl⟩
    obtain ⟨y, hy⟩ := hdef
    refine ⟨y, hy, ?_⟩
    have hlow := lowSource (t := t) hr hw1 hn3
    have hpos : 1 ≤ p.length := List.length_pos_iff.2 hne
    have hlen : p.length ≤ (source r t).length := by rw [← hu, List.length_append]; omega
    refine hlow p.length hpos hlen y ?_
    rw [← hu, List.take_left]
    exact hy
  · exact ratio_bound hn3 hG hxK (by omega)

/-! ### Existence of sources -/

theorem exists_class (K c d : ℕ) : ∃ m : ℕ, 2 ^ d ∣ 3 ^ K * m + c := by
  have hcop : Nat.Coprime (3 ^ K) (2 ^ d) := Nat.Coprime.pow _ _ (by decide)
  have : NeZero (2 ^ d) := ⟨by positivity⟩
  refine ⟨((ZMod.unitOfCoprime (3 ^ K) hcop)⁻¹ * (-(c : ZMod (2 ^ d))) : ZMod (2 ^ d)).val, ?_⟩
  rw [← ZMod.natCast_eq_zero_iff]
  push_cast
  rw [ZMod.natCast_zmod_val]
  have h1 : ((ZMod.unitOfCoprime (3 ^ K) hcop : (ZMod (2 ^ d))ˣ) : ZMod (2 ^ d)) =
      ((3 ^ K : ℕ) : ZMod (2 ^ d)) := ZMod.coe_unitOfCoprime _ hcop
  have h2 := Units.mul_inv (ZMod.unitOfCoprime (3 ^ K) hcop)
  push_cast at h1
  calc (3 : ZMod (2 ^ d)) ^ K * ((ZMod.unitOfCoprime (3 ^ K) hcop)⁻¹ * -(c : ZMod (2 ^ d))) + c
      = (((ZMod.unitOfCoprime (3 ^ K) hcop : (ZMod (2 ^ d))ˣ) : ZMod (2 ^ d)) *
          ((ZMod.unitOfCoprime (3 ^ K) hcop)⁻¹ : (ZMod (2 ^ d))ˣ)) *
          -(c : ZMod (2 ^ d)) + c := by
        rw [h1]; ring
    _ = 0 := by rw [h2]; ring

theorem exists_native (W : List Letter) : ∃ n0 y : ℕ, 9 ∣ n0 ∧ run W n0 = some y := by
  obtain ⟨m, hm⟩ := exists_class ((aff W).1 + 2) (aff W).2 W.length
  have hm' : 2 ^ W.length ∣ 3 ^ (aff W).1 * (9 * m) + (aff W).2 := by
    have : 3 ^ (aff W).1 * (9 * m) = 3 ^ ((aff W).1 + 2) * m := by ring
    rw [this]; exact hm
  refine ⟨9 * m, (3 ^ (aff W).1 * (9 * m) + (aff W).2) / 2 ^ W.length,
    Dvd.intro _ rfl, ?_⟩
  apply run_of_eq
  exact Nat.mul_div_cancel' hm'

theorem head_E (t : ℕ) : ∃ u, pow B (7 * t) ++ P = Letter.E :: u := by
  cases t with
  | zero => exact ⟨P.tail, by rw [Nat.mul_zero, pow_zero_word, List.nil_append]; decide +kernel⟩
  | succ t =>
    rw [Nat.mul_succ, Nat.add_comm, pow_add_word, List.append_assoc]
    refine ⟨(B.tail ++ (pow B 6 ++ (pow B (7 * t) ++ P))), ?_⟩
    have : B = Letter.E :: B.tail := by decide +kernel
    have h7 : pow B 7 = B ++ pow B 6 := pow_succ_word B 6
    rw [h7, List.append_assoc]
    conv_lhs => rw [this]
    rfl

theorem such_w_exist : suchWExist := by
  intro r t hr
  obtain ⟨n0, y, hn09, hrun⟩ := exists_native (source r t)
  have hrun0 := hrun
  have hs : source r t = word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ P)) := by
    simp [source, List.append_assoc]
  rw [hs, run_append] at hrun
  -- the prefix OOE
  cases ho : run (word "OOE") n0 with
  | none => rw [ho] at hrun; simp at hrun
  | some za =>
    rw [ho, Option.bind_some, run_append] at hrun
    rw [run_iff, cert_OOE.1, cert_OOE.2] at ho
    norm_num at ho
    cases hv : run (pow V r) za with
    | none => rw [hv] at hrun; simp at hrun
    | some z0 =>
      rw [hv, Option.bind_some] at hrun
      obtain ⟨a, ha1, ha2⟩ := V_pow_back r za z0 hv
      -- 3 divides a
      have h3a : 3 ∣ a := by
        have h1 : 3 ∣ 2 ^ (11 * r) * a := by
          have : 3 * (3 * n0 + 47) = 8 * (2 ^ (11 * r) * a) := by omega
          have h8 : 3 ∣ 8 * (2 ^ (11 * r) * a) := ⟨3 * n0 + 47, by omega⟩
          exact (Nat.Coprime.dvd_of_dvd_mul_left (by decide : Nat.Coprime 3 8) h8)
        exact (Nat.Coprime.pow_right (11 * r) (by decide : Nat.Coprime 3 2)).dvd_of_dvd_mul_left h1
      obtain ⟨w, rfl⟩ := h3a
      have hn : 3 * n0 + 47 = 2 ^ (11 * r + 3) * w := by
        have : 2 ^ (11 * r + 3) * w = 8 * (2 ^ (11 * r) * w) := by ring
        rw [this]
        have e : 2 ^ (11 * r) * (3 * w) = 3 * (2 ^ (11 * r) * w) := by ring
        omega
      -- w is odd: the next letter is E
      obtain ⟨u, hu⟩ := head_E t
      rw [hu] at hrun
      have hz0even : z0 % 2 = 0 := by
        obtain ⟨x, hx⟩ : ∃ x, run (Letter.E :: u) z0 = some x := by
          cases hh : run (Letter.E :: u) z0 with
          | none => rw [hh] at hrun; simp at hrun
          | some x => exact ⟨x, rfl⟩
        rw [run_cons] at hx
        by_contra hne
        simp [step, hne] at hx
      have hodd : Odd w := by
        rcases Nat.even_or_odd w with ⟨k, hk⟩ | ho
        · exfalso
          have : 3 ^ (7 * r) * (3 * w) = 2 * (3 ^ (7 * r) * (3 * k)) := by
            rw [hk]; ring
          omega
        · exact ho
      have hwpos : 0 < w := by
        rcases Nat.eq_zero_or_pos w with h0 | h0
        · subst h0; simp at hn
        · exact h0
      have hnO : nOf r w = n0 := by
        unfold nOf; rw [← hn]; omega
      refine ⟨w, hwpos, hodd, ?_, ⟨y, ?_⟩⟩
      · unfold Nat.ModEq; rw [← hn]; omega
      · rw [hnO]; exact hrun0

/-- The claim: the paired run merges at original price, and sources exist. -/
theorem claim : statement :=
  ⟨merger_part, such_w_exist⟩

end Collatz.L8242
