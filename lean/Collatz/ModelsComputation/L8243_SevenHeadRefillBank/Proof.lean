/-
Collatz/ModelsComputation/L8243_SevenHeadRefillBank/Proof.lean -- proof of
claim L8243.

Wiki claim: wiki/theory/models_computation/relational_induction/L8243_seven_head_refill_bank
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine carries and residues: `oddCount` and `carry` compute the affine
  law of a word (`run_affine`), and a word is native exactly on one residue
  class modulo `2 ^ |w|` (`native_iff`), so nativity of a literal word is a
  single congruence.
* Fixed blocks: a block whose affine map fixes a constant `c0` iterates on
  `2 ^ (|P| m) t + c0` (`fixed_pow`); this gives the prefixes `V^k`,
  `(OOE)^l`, `(OEO)^l`, `(EOO)^l`, `O^k` of the seven original heads.
* The `B` run: `stepB` extracts the integer `f(Y)` from nativity of `B`
  and `powB` iterates it, so that `Y_j = f^j(Y_0)` stay integers.
* The bank: the seven literal words `R_i` are native on exactly the source
  `B` guard and carry `H_i(Y)` to `H_(i+1)(f(Y))` (`bank_trans`); the seven
  supplier words reach `H_i(Y_5)` from the prefix values of the heads
  (`supplier`), and the bank words continue through the further `B` blocks
  (`bank_reach`).
* Prices: the seven heads are positive and below `n` (`head_pos`,
  `head_lt`), and the claim composes the pieces.
-/
import Collatz.ModelsComputation.L8243_SevenHeadRefillBank.Statement
import Mathlib

namespace Collatz.L8243

/-! ### Words, affine carries and residues -/

instance instDecNativeL8243 : (W : List Letter) → (x : ℤ) → Decidable (native W x)
  | [], _ => isTrue trivial
  | a :: w, x =>
    haveI := instDecNativeL8243 w (T x)
    inferInstanceAs (Decidable (x % 2 = a.par ∧ native w (T x)))

/-- The number of odd letters of a word. -/
def oddCount : List Letter → ℕ
  | [] => 0
  | Letter.E :: w => oddCount w
  | Letter.O :: w => oddCount w + 1

/-- The carry of a word: `2 ^ |w| * run w x = 3 ^ oddCount w * x + carry w`
on every `x` at which `w` is native. -/
def carry : List Letter → ℤ
  | [] => 0
  | Letter.E :: w => 2 * carry w
  | Letter.O :: w => 3 ^ oddCount w + 2 * carry w

lemma T_even {x : ℤ} (h : x % 2 = 0) : T x = x / 2 := by
  simp [T, h]

lemma T_odd {x : ℤ} (h : x % 2 = 1) : T x = (3 * x + 1) / 2 := by
  unfold T
  split_ifs <;> omega

lemma run_affine : ∀ (W : List Letter) (x : ℤ), native W x →
    2 ^ W.length * run W x = 3 ^ oddCount W * x + carry W
  | [], x, _ => by simp [run, oddCount, carry]
  | Letter.E :: w, x, h => by
    obtain ⟨h1, h2⟩ := h
    simp only [Letter.par] at h1
    have ih := run_affine w (T x) h2
    have hT : 2 * T x = x := by rw [T_even h1]; omega
    simp only [run, oddCount, carry, List.length_cons]
    linear_combination 2 * ih + 3 ^ oddCount w * hT
  | Letter.O :: w, x, h => by
    obtain ⟨h1, h2⟩ := h
    simp only [Letter.par] at h1
    have ih := run_affine w (T x) h2
    have hT : 2 * T x = 3 * x + 1 := by rw [T_odd h1]; omega
    simp only [run, oddCount, carry, List.length_cons]
    linear_combination 2 * ih + 3 ^ oddCount w * hT

lemma T_modEq {x a : ℤ} {L : ℕ} (h : x ≡ a [ZMOD 2 ^ (L + 1)]) :
    T x ≡ T a [ZMOD 2 ^ L] := by
  obtain ⟨m, hm⟩ := Int.modEq_iff_dvd.mp h.symm
  obtain ⟨t, ht⟩ : ∃ t, t = 2 ^ L * m := ⟨_, rfl⟩
  have h2 : x = a + 2 * t := by rw [pow_succ] at hm; linarith
  have hdt : (2:ℤ) ^ L ∣ t := ⟨m, ht⟩
  apply Int.modEq_iff_dvd.mpr
  by_cases ha : a % 2 = 0
  · have hx : x % 2 = 0 := by omega
    rw [T_even ha, T_even hx]
    have : a / 2 - x / 2 = -t := by omega
    rw [this]; exact (dvd_neg.mpr hdt)
  · have ha' : a % 2 = 1 := by omega
    have hx : x % 2 = 1 := by omega
    rw [T_odd ha', T_odd hx]
    have : (3 * a + 1) / 2 - (3 * x + 1) / 2 = -(3 * t) := by omega
    rw [this]; exact (dvd_neg.mpr (dvd_mul_of_dvd_right hdt 3))

lemma native_of_modEq : ∀ (W : List Letter) (a x : ℤ), native W a →
    x ≡ a [ZMOD 2 ^ W.length] → native W x
  | [], _, _, _, _ => trivial
  | b :: w, a, x, ha, hx => by
    obtain ⟨h1, h2⟩ := ha
    rw [List.length_cons] at hx
    obtain ⟨m, hm⟩ := Int.modEq_iff_dvd.mp hx.symm
    obtain ⟨t, ht⟩ : ∃ t, t = 2 ^ w.length * m := ⟨_, rfl⟩
    have h3 : x = a + 2 * t := by rw [pow_succ] at hm; linarith
    refine ⟨by omega, native_of_modEq w (T a) (T x) h2 (T_modEq hx)⟩

lemma isCoprime_two_pow_three (L : ℕ) : IsCoprime ((2:ℤ) ^ L) 3 :=
  IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])

lemma modEq_of_native : ∀ (W : List Letter) (a x : ℤ), native W a → native W x →
    x ≡ a [ZMOD 2 ^ W.length]
  | [], _, _, _, _ => by simp [Int.ModEq]
  | b :: w, a, x, ha, hx => by
    obtain ⟨h1, h2⟩ := ha
    obtain ⟨h3, h4⟩ := hx
    have ih := modEq_of_native w (T a) (T x) h2 h4
    obtain ⟨m, hm⟩ := Int.modEq_iff_dvd.mp ih.symm
    rw [List.length_cons]
    apply Int.modEq_iff_dvd.mpr
    have hd : (2:ℤ) ^ w.length ∣ a / 2 - x / 2 := by
      cases b
      · simp only [Letter.par] at h1 h3
        rw [T_even h1, T_even h3] at hm
        exact ⟨-m, by linarith⟩
      · simp only [Letter.par] at h1 h3
        rw [T_odd h1, T_odd h3] at hm
        have h5 : (2:ℤ) ^ w.length ∣ (a / 2 - x / 2) * 3 := by
          refine ⟨-m, ?_⟩
          have : (a / 2 - x / 2) * 3 = (3 * a + 1) / 2 - (3 * x + 1) / 2 := by omega
          rw [this]; linarith
        exact (isCoprime_two_pow_three w.length).dvd_of_dvd_mul_right h5
    obtain ⟨k, hk⟩ := hd
    refine ⟨k, ?_⟩
    have : a - x = 2 * (a / 2 - x / 2) := by
      cases b <;> simp only [Letter.par] at h1 h3 <;> omega
    rw [pow_succ, this, hk]; ring

lemma native_iff (W : List Letter) (a : ℤ) (ha : native W a) (x : ℤ) :
    native W x ↔ x ≡ a [ZMOD 2 ^ W.length] :=
  ⟨fun h => modEq_of_native W a x ha h, fun h => native_of_modEq W a x ha h⟩

/-! ### Appending and powers of words -/

lemma native_append : ∀ (U W : List Letter) (x : ℤ),
    native (U ++ W) x ↔ native U x ∧ native W (run U x)
  | [], W, x => by simp [native, run]
  | a :: u, W, x => by
    simp only [List.cons_append, native, run]
    rw [native_append u W (T x)]
    tauto

lemma run_append : ∀ (U W : List Letter) (x : ℤ), run (U ++ W) x = run W (run U x)
  | [], W, x => by simp [run]
  | a :: u, W, x => by
    simp only [List.cons_append, run]
    exact run_append u W (T x)

lemma pow_zero_word (U : List Letter) : pow U 0 = [] := by
  simp [pow]

lemma pow_succ_word (U : List Letter) (m : ℕ) : pow U (m + 1) = U ++ pow U m := by
  simp [pow, List.replicate_succ]

lemma length_pow_word (U : List Letter) (m : ℕ) : (pow U m).length = U.length * m := by
  induction m with
  | zero => simp [pow_zero_word]
  | succ m ih => rw [pow_succ_word, List.length_append, ih]; ring

/-- A block whose affine map fixes `c0` iterates on `2 ^ (|P| l) t + c0`. -/
lemma fixed_pow (P : List Letter) (c0 : ℤ) (hn : native P c0)
    (hfix : 3 ^ oddCount P * c0 + carry P = 2 ^ P.length * c0) :
    ∀ (l : ℕ) (t : ℤ), native (pow P l) (2 ^ (P.length * l) * t + c0) ∧
      run (pow P l) (2 ^ (P.length * l) * t + c0) = 3 ^ (oddCount P * l) * t + c0 := by
  intro l
  induction l with
  | zero => intro t; simp [pow_zero_word, native, run]
  | succ l ih =>
    intro t
    have hx : 2 ^ (P.length * (l + 1)) * t + c0 = 2 ^ P.length * (2 ^ (P.length * l) * t) + c0 := by
      rw [Nat.mul_succ, pow_add]; ring
    have hmod : 2 ^ (P.length * (l + 1)) * t + c0 ≡ c0 [ZMOD 2 ^ P.length] := by
      apply (Int.modEq_iff_dvd.mpr _).symm
      exact ⟨2 ^ (P.length * l) * t, by rw [hx]; ring⟩
    have hnat := native_of_modEq P c0 _ hn hmod
    have haff := run_affine P _ hnat
    have hrun : run P (2 ^ (P.length * (l + 1)) * t + c0)
        = 2 ^ (P.length * l) * (3 ^ oddCount P * t) + c0 := by
      apply mul_left_cancel₀ (pow_ne_zero P.length (by norm_num : (2:ℤ) ≠ 0))
      rw [haff, hx]
      linear_combination hfix
    rw [pow_succ_word, native_append, run_append, hrun]
    obtain ⟨h1, h2⟩ := ih (3 ^ oddCount P * t)
    refine ⟨⟨hnat, h1⟩, ?_⟩
    rw [h2, Nat.mul_succ, pow_add]; ring

/-! ### The `B` block -/

lemma B_length : B.length = 57 := by decide +kernel

lemma B_odd : oddCount B = 36 := by decide +kernel

lemma B_carry : carry B = 70 * 3 ^ 35 - 17 * 2 ^ 57 := by decide +kernel

lemma stepB (Y : ℤ) (h : native B (3 * Y - 17)) :
    ∃ Y1 : ℤ, run B (3 * Y - 17) = 3 * Y1 - 17 ∧ (Y1 : ℚ) = f (Y : ℚ) := by
  have haff := run_affine B _ h
  rw [B_length, B_odd, B_carry] at haff
  obtain ⟨z, hz⟩ : ∃ z, z = run B (3 * Y - 17) := ⟨_, rfl⟩
  rw [← hz] at haff ⊢
  have h3 : (3:ℤ) ∣ (z + 17) * 2 ^ 57 :=
    ⟨3 ^ 34 * (9 * Y + 19), by linear_combination haff⟩
  obtain ⟨Y1, hY1⟩ := (isCoprime_two_pow_three 57).symm.dvd_of_dvd_mul_right h3
  have hY1' : 2 ^ 57 * Y1 = 3 ^ 36 * Y + 19 * 3 ^ 34 := by
    have : (3:ℤ) * (2 ^ 57 * Y1) = 3 * (3 ^ 36 * Y + 19 * 3 ^ 34) := by
      linear_combination (2 ^ 57) * hY1.symm + haff
    exact mul_left_cancel₀ (by norm_num) this
  refine ⟨Y1, by linarith, ?_⟩
  unfold f
  have : (2:ℚ) ^ 57 * Y1 = 3 ^ 36 * Y + 19 * 3 ^ 34 := by exact_mod_cast hY1'
  field_simp
  linear_combination this

lemma powB : ∀ (j : ℕ) (Y : ℤ), native (pow B j) (3 * Y - 17) →
    ∃ Y' : ℤ, run (pow B j) (3 * Y - 17) = 3 * Y' - 17 ∧ (Y' : ℚ) = f^[j] (Y : ℚ)
  | 0, Y, _ => ⟨Y, by simp [pow_zero_word, run], by simp⟩
  | j + 1, Y, h => by
    rw [pow_succ_word, native_append] at h
    obtain ⟨Y1, h1, h2⟩ := stepB Y h.1
    rw [h1] at h
    obtain ⟨Y', h3, h4⟩ := powB j Y1 h.2
    refine ⟨Y', ?_, ?_⟩
    · rw [pow_succ_word, run_append, h1]; exact h3
    · rw [h4, h2, Function.iterate_succ_apply]

/-! ### The bank -/

/-- The seven bank words `R_0, ..., R_6` (the `bank` field of `words.json`). -/
def R : Fin 7 → List Letter
  | 0 => word "EEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO"
  | 1 => word "EEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEE"
  | 2 => word "EOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOO"
  | 3 => word "EEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEO"
  | 4 => word "EOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOO"
  | 5 => word "OEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEE"
  | 6 => word "EEOOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOE"

/-- The residue modulo `2 ^ 57` on which `R_i` is native. -/
def resR : Fin 7 → ℤ
  | 0 => 144115188075855848
  | 1 => 144115187257968172
  | 2 => 144115188075771042
  | 3 => 144115188075855816
  | 4 => 144115188075855846
  | 5 => 144115188075855805
  | 6 => 144115188075855836

/-- The residue modulo `2 ^ 57` on which `B` is native. -/
def resB : ℤ :=
  96076792050570558


lemma R_length : ∀ i, (R i).length = 57 := by decide +kernel

lemma R_native : ∀ i, native (R i) (resR i) := by decide +kernel

lemma B_native : native B resB := by decide +kernel

lemma R_guard_data : ∀ i : Fin 7,
    ((resR i + p i) - 3 ^ (e i - 1) * (resB + 17)) % 2 ^ 57 = 0 := by decide +kernel

lemma R_shift : ∀ i : Fin 7, oddCount (R i) + e i = 36 + e (i + 1) := by decide +kernel

lemma R_carry : ∀ i : Fin 7, carry (R i) - p i * 3 ^ oddCount (R i)
    = 19 * 3 ^ (34 + e (i + 1)) - 2 ^ 57 * p (i + 1) := by decide +kernel

lemma e_pos : ∀ i : Fin 7, 1 ≤ e i := by decide +kernel

lemma dvd_three_pow_iff (L k : ℕ) (X : ℤ) : (2:ℤ) ^ L ∣ 3 ^ k * X ↔ 2 ^ L ∣ X :=
  ⟨fun h => ((isCoprime_two_pow_three L).pow_right (n := k)).dvd_of_dvd_mul_left h,
    fun h => dvd_mul_of_dvd_right h _⟩

lemma native_B_iff (Y : ℤ) : native B (3 * Y - 17) ↔ (2:ℤ) ^ 57 ∣ (resB + 17) - 3 * Y := by
  rw [native_iff B resB B_native, B_length, Int.modEq_iff_dvd]
  constructor <;> intro h <;> convert h using 1 <;> ring

lemma bank_guard (i : Fin 7) (Y : ℤ) : native (R i) (H i Y) ↔ native B (3 * Y - 17) := by
  rw [native_iff (R i) (resR i) (R_native i), R_length, Int.modEq_iff_dvd, native_B_iff]
  have hd : (2:ℤ) ^ 57 ∣ (resR i + p i) - 3 ^ (e i - 1) * (resB + 17) :=
    Int.dvd_of_emod_eq_zero (R_guard_data i)
  have h3 : (3:ℤ) ^ e i = 3 ^ (e i - 1) * 3 := by
    rw [← pow_succ]; congr 1; have := e_pos i; omega
  have key : (resR i - H i Y) = ((resR i + p i) - 3 ^ (e i - 1) * (resB + 17))
      + 3 ^ (e i - 1) * ((resB + 17) - 3 * Y) := by
    unfold H; rw [h3]; ring
  rw [key]
  constructor
  · intro h
    have := (dvd_add_right hd).mp h
    exact (dvd_three_pow_iff 57 _ _).mp this
  · intro h
    exact dvd_add hd (dvd_mul_of_dvd_right h _)

lemma bank_trans (i : Fin 7) (Y : ℤ) (h : native B (3 * Y - 17)) :
    ∃ Y1 : ℤ, (Y1 : ℚ) = f (Y : ℚ) ∧ run B (3 * Y - 17) = 3 * Y1 - 17 ∧
      native (R i) (H i Y) ∧ run (R i) (H i Y) = H (i + 1) Y1 := by
  obtain ⟨Y1, hz, hf⟩ := stepB Y h
  have hnat := (bank_guard i Y).mpr h
  refine ⟨Y1, hf, hz, hnat, ?_⟩
  have haff := run_affine (R i) _ hnat
  rw [R_length] at haff
  have hB := run_affine B _ h
  rw [B_length, B_odd, B_carry, hz] at hB
  have hY1' : 2 ^ 57 * Y1 = 3 ^ 36 * Y + 19 * 3 ^ 34 := by
    have : (3:ℤ) * (2 ^ 57 * Y1) = 3 * (3 ^ 36 * Y + 19 * 3 ^ 34) := by
      linear_combination hB
    exact mul_left_cancel₀ (by norm_num) this
  have hk' : (3:ℤ) ^ oddCount (R i) * 3 ^ e i = 3 ^ 36 * 3 ^ e (i + 1) := by
    rw [← pow_add, ← pow_add, R_shift i]
  have hc := R_carry i
  apply mul_left_cancel₀ (pow_ne_zero 57 (by norm_num : (2:ℤ) ≠ 0))
  unfold H at haff ⊢
  push_cast at haff ⊢
  linear_combination haff - 3 ^ e (i + 1) * hY1' + Y * hk' + hc

lemma pow_add_word (U : List Letter) (a b : ℕ) : pow U (a + b) = pow U a ++ pow U b := by
  induction a with
  | zero => simp [pow_zero_word]
  | succ a ih => rw [Nat.succ_add, pow_succ_word, pow_succ_word, ih, List.append_assoc]

/-- Shifting a bank index forward by `t` states. -/
def shift : ℕ → Fin 7 → Fin 7
  | 0, m => m
  | t + 1, m => shift t (m + 1)

lemma shift_surj : ∀ t : ℕ, Function.Surjective (shift t)
  | 0 => fun m => ⟨m, rfl⟩
  | t + 1 => by
    intro i
    obtain ⟨m, hm⟩ := shift_surj t i
    exact ⟨m - 1, by simp [shift, hm]⟩

lemma bank_reach : ∀ (t : ℕ) (Y : ℤ) (m : Fin 7), native (pow B t) (3 * Y - 17) →
    ∃ Y' : ℤ, (Y' : ℚ) = f^[t] (Y : ℚ) ∧
      ∃ W : List Letter, native W (H m Y) ∧ run W (H m Y) = H (shift t m) Y'
  | 0, Y, m, _ => ⟨Y, by simp, [], trivial, by simp [run, shift]⟩
  | t + 1, Y, m, h => by
    rw [pow_succ_word, native_append] at h
    obtain ⟨Y1, hf, hz, hnat, hrun⟩ := bank_trans m Y h.1
    rw [hz] at h
    obtain ⟨Y', h1, W, h2, h3⟩ := bank_reach t Y1 (m + 1) h.2
    refine ⟨Y', ?_, R m ++ W, ?_, ?_⟩
    · rw [h1, hf, Function.iterate_succ_apply]
    · rw [native_append, hrun]; exact ⟨hnat, h2⟩
    · rw [run_append, hrun, h3]; rfl

/-! ### The suppliers -/

/-- The residue modulo `2 ^ 285` on which `B^5` is native. -/
def resB5 : ℤ :=
  10168293047646957083398175100516193612157341107319237523848917498382361777952425071934

/-- The seven supplier words (the `suppliers` field of `words.json`). -/
def S : Fin 7 → List Letter
  | 0 => word "OOOOEOOEOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOOOEOOOOEEEOEOOEOEEEOEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEEOOEEEOOEEEOOOOOEEEOEEOOEEOOEEOOEOEOOOEEEEOOOOEEOOEEEOOOEEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEEEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO"
  | 1 => word "OOOOEOEEEEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOOOEEEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEOOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEEEOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOOEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEO"
  | 2 => word "OOOOOEEOOOOOEEOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEOOEOEEOEOEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOEEEOOEEEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEOOEOEOEOOEEOOEOEEOEEEEEEEEOEOEEEEOOOEEEOEEEEOOEOOOEEEOOOEEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOE"
  | 3 => word "EEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEEEOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOOEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOEOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOO"
  | 4 => word "EOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOOEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEEEOOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEEEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEE"
  | 5 => word "OEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEEEOOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEEEEOEEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEEEOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOO"
  | 6 => word "EEOOEOEEOOOEOOEOOOOOOEOOEEOEOOEEOEOEEEEOEEEOEEOEOOEOEEEEEEOEOEEOOOEOOOOOEEEEOOOOEOEEOEEEEEOOOEEEOEEOEEOOOEOOOEEEOOEEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOEOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOOEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEE"

/-- The bank index `H_(sig j)` at which the supplier word of head `j` arrives. -/
def sig : Fin 7 → Fin 7
  | 0 => 1
  | 1 => 4
  | 2 => 0
  | 3 => 5
  | 4 => 2
  | 5 => 3
  | 6 => 6

/-- The power of two in the head value `alpha_j` after the original prefix. -/
def vexp : Fin 7 → ℕ
  | 0 => 7
  | 1 => 6
  | 2 => 4
  | 3 => 0
  | 4 => 0
  | 5 => 0
  | 6 => 0

/-- The power of three in `alpha_j`. -/
def aexp : Fin 7 → ℕ
  | 0 => 0
  | 1 => 0
  | 2 => 0
  | 3 => 2
  | 4 => 2
  | 5 => 3
  | 6 => 18

/-- The power of three dividing `Y_0` in the head value `alpha_j (Y_0 / 3^bexp_j) - cexp_j`. -/
def bexp : Fin 7 → ℕ
  | 0 => 4
  | 1 => 3
  | 2 => 3
  | 3 => 0
  | 4 => 0
  | 5 => 0
  | 6 => 0

/-- The anchor `cexp_j` of the head value. -/
def cexp : Fin 7 → ℕ
  | 0 => 17
  | 1 => 17
  | 2 => 17
  | 3 => 5
  | 4 => 7
  | 5 => 10
  | 6 => 1

/-- A representative of the residue class of `Y_0 / 3^bexp_j` modulo `2 ^ 285`. -/
def u0 : Fin 7 → ℤ
  | 0 => 3367566058491976339859647441724691599898759613798392092035402798147187425610366914869
  | 1 => 10102698175475929019578942325174074799696278841395176276106208394441562276831100744607
  | 2 => 10102698175475929019578942325174074799696278841395176276106208394441562276831100744607
  | 3 => 24111232532956762450940318706289599541571453318995900734635638203342432968173032337861
  | 4 => 24111232532956762450940318706289599541571453318995900734635638203342432968173032337861
  | 5 => 24111232532956762450940318706289599541571453318995900734635638203342432968173032337861
  | 6 => 24111232532956762450940318706289599541571453318995900734635638203342432968173032337861

/-- The head value after the original prefix. -/
def alpha (j : Fin 7) : ℤ :=
  2 ^ vexp j * 3 ^ aexp j

lemma S_length : ∀ j, (S j).length = 285 + vexp j := by decide +kernel

lemma S_native : ∀ j, native (S j) (alpha j * u0 j - cexp j) := by decide +kernel

lemma u0_guard : ∀ j : Fin 7, (resB5 + 17 - 3 ^ (bexp j + 1) * u0 j) % 2 ^ 285 = 0 := by
  decide +kernel

lemma coef_data : ∀ j : Fin 7, 2 ^ (S j).length * 3 ^ e (sig j) * 3 ^ 181 * 3 ^ bexp j
    = 3 ^ (oddCount (S j) + 1) * 2 ^ 285 * alpha j := by decide +kernel

lemma const_data : ∀ j : Fin 7, 2 ^ (S j).length * 3 ^ e (sig j) *
      (carry (pow B 5) - 17 * 3 ^ 180 + 17 * 2 ^ 285) - 3 * 2 ^ (285 + (S j).length) * p (sig j)
    = 3 * 2 ^ 285 * (carry (S j) - 3 ^ oddCount (S j) * cexp j) := by decide +kernel

lemma sig_surj : ∀ i : Fin 7, ∃ j, sig j = i := by decide +kernel

lemma B5_length : (pow B 5).length = 285 := by
  rw [length_pow_word, B_length]

lemma B5_odd : oddCount (pow B 5) = 180 := by decide +kernel

set_option exponentiation.threshold 1000 in
lemma supplier (j : Fin 7) (u Y0 Y5 : ℤ) (hu : 3 ^ bexp j * u = Y0)
    (h5 : native (pow B 5) (3 * Y0 - 17)) (hY5 : run (pow B 5) (3 * Y0 - 17) = 3 * Y5 - 17) :
    native (S j) (alpha j * u - cexp j) ∧
      run (S j) (alpha j * u - cexp j) = H (sig j) Y5 := by
  have hres := (native_iff (pow B 5) resB5 (by decide +kernel) _).mp h5
  rw [B5_length, Int.modEq_iff_dvd] at hres
  have hg := Int.dvd_of_emod_eq_zero (u0_guard j)
  have hdiff : (2:ℤ) ^ 285 ∣ 3 ^ (bexp j + 1) * (u0 j - u) := by
    have : 3 ^ (bexp j + 1) * (u0 j - u) = (resB5 - (3 * Y0 - 17)) - (resB5 + 17 - 3 ^ (bexp j + 1) * u0 j) := by
      rw [← hu, pow_succ]; ring
    rw [this]; exact dvd_sub hres hg
  have hd2 := (dvd_three_pow_iff 285 _ _).mp hdiff
  have hmod : alpha j * u - cexp j ≡ alpha j * u0 j - cexp j [ZMOD 2 ^ (S j).length] := by
    rw [S_length, Int.modEq_iff_dvd, pow_add]
    obtain ⟨k, hk⟩ := hd2
    refine ⟨3 ^ aexp j * k, ?_⟩
    unfold alpha
    have : u0 j = u + 2 ^ 285 * k := by linarith
    rw [this]; ring
  have hnat := native_of_modEq (S j) _ _ (S_native j) hmod
  refine ⟨hnat, ?_⟩
  have hS := run_affine (S j) _ hnat
  have hB := run_affine (pow B 5) _ h5
  rw [B5_length, B5_odd, hY5] at hB
  have hE1 := coef_data j
  have hE2 := const_data j
  have hne : (3:ℤ) * 2 ^ 285 * 2 ^ (S j).length ≠ 0 := by positivity
  apply mul_left_cancel₀ hne
  unfold H
  push_cast
  subst hu
  unfold alpha at hE1 hS ⊢
  rw [pow_add] at hE2
  linear_combination (3 * 2 ^ 285) * hS - (2 ^ (S j).length * 3 ^ e (sig j)) * hB - u * hE1 - hE2

/-! ### The source prefix and the head prefixes -/

/-- `Y_0 = 3^(7r) w`. -/
def Y0z (r w : ℕ) : ℤ :=
  3 ^ (7 * r) * w

lemma OOE_data : (word "OOE").length = 3 ∧ oddCount (word "OOE") = 2 ∧
    carry (word "OOE") = 5 := by decide +kernel

lemma V_data : V.length = 11 ∧ oddCount V = 7 ∧ native V (-17) ∧
    3 ^ oddCount V * (-17) + carry V = 2 ^ V.length * (-17) := by decide +kernel

lemma source_B (r w q n : ℕ) (hn : 3 * n + 47 = 2 ^ (11 * r + 3) * w)
    (h : native (word "OOE" ++ pow V r ++ pow B q) n) :
    native (pow B q) (3 * Y0z r w - 17) := by
  rw [native_append] at h
  obtain ⟨h1, h2⟩ := h
  rw [native_append] at h1
  rw [run_append] at h2
  obtain ⟨hl, ho, hc⟩ := OOE_data
  have hrun : run (word "OOE") n = 3 * 2 ^ (11 * r) * w - 17 := by
    have haff := run_affine _ _ h1.1
    rw [hl, ho, hc] at haff
    have hn' : (3:ℤ) * n + 47 = 2 ^ (11 * r + 3) * w := by exact_mod_cast hn
    apply mul_left_cancel₀ (by norm_num : (24:ℤ) ≠ 0)
    linear_combination 3 * haff + 9 * hn'
  rw [hrun] at h2
  obtain ⟨vl, vo, vn, vf⟩ := V_data
  have hv := fixed_pow V (-17) vn vf r (3 * w)
  rw [vl, vo] at hv
  have hx : 3 * 2 ^ (11 * r) * (w : ℤ) - 17 = 2 ^ (11 * r) * (3 * w) + -17 := by ring
  rw [hx, hv.2] at h2
  convert h2 using 2
  unfold Y0z
  ring

lemma block_data : (word "OOE").length = 3 ∧ oddCount (word "OOE") = 2 ∧ native (word "OOE") (-5) ∧
      3 ^ oddCount (word "OOE") * (-5) + carry (word "OOE") = 2 ^ (word "OOE").length * (-5) ∧
    (word "OEO").length = 3 ∧ oddCount (word "OEO") = 2 ∧ native (word "OEO") (-7) ∧
      3 ^ oddCount (word "OEO") * (-7) + carry (word "OEO") = 2 ^ (word "OEO").length * (-7) ∧
    (word "EOO").length = 3 ∧ oddCount (word "EOO") = 2 ∧ native (word "EOO") (-10) ∧
      3 ^ oddCount (word "EOO") * (-10) + carry (word "EOO") = 2 ^ (word "EOO").length * (-10) ∧
    (word "O").length = 1 ∧ oddCount (word "O") = 1 ∧ native (word "O") (-1) ∧
      3 ^ oddCount (word "O") * (-1) + carry (word "O") = 2 ^ (word "O").length * (-1) := by
  decide +kernel

/-- The prefix of head `j`: a native word carrying the head to
`alpha_j * u - cexp_j`, where `3 ^ bexp_j * u = Y_0`. -/
def PrefixSpec (r w : ℕ) (j : Fin 7) : Prop :=
  ∃ (Wp : List Letter) (u : ℤ), 3 ^ bexp j * u = Y0z r w ∧ native Wp (head r w j) ∧
    run Wp (head r w j) = alpha j * u - cexp j

lemma prefix_V0 (s w : ℕ) : PrefixSpec (s + 13) w 0 := by
  obtain ⟨vl, vo, vn, vf⟩ := V_data
  have hfp := fixed_pow V (-17) vn vf (s + 12) (3456 * w)
  rw [vl, vo] at hfp
  have hh : head (s + 13) w 0 = 2 ^ (11 * (s + 12)) * (3456 * w) + -17 := by
    simp only [head]
    rw [show 11 * (s + 13) - 4 = 11 * (s + 12) + 7 by omega]
    push_cast; ring
  refine ⟨pow V (s + 12), 3 ^ (7 * s + 87) * w, ?_, ?_, ?_⟩
  · simp only [bexp, Y0z]; push_cast; ring
  · rw [hh]; exact hfp.1
  · rw [hh, hfp.2]; simp only [alpha, vexp, aexp, cexp]; push_cast; ring

lemma prefix_V1 (s w : ℕ) : PrefixSpec (s + 13) w 1 := by
  obtain ⟨vl, vo, vn, vf⟩ := V_data
  have hfp := fixed_pow V (-17) vn vf (s + 12) (5184 * w)
  rw [vl, vo] at hfp
  have hh : head (s + 13) w 1 = 2 ^ (11 * (s + 12)) * (5184 * w) + -17 := by
    simp only [head]
    rw [show 11 * (s + 13) - 5 = 11 * (s + 12) + 6 by omega]
    push_cast; ring
  refine ⟨pow V (s + 12), 3 ^ (7 * s + 88) * w, ?_, ?_, ?_⟩
  · simp only [bexp, Y0z]; push_cast; ring
  · rw [hh]; exact hfp.1
  · rw [hh, hfp.2]; simp only [alpha, vexp, aexp, cexp]; push_cast; ring

lemma prefix_V2 (s w : ℕ) : PrefixSpec (s + 13) w 2 := by
  obtain ⟨vl, vo, vn, vf⟩ := V_data
  have hfp := fixed_pow V (-17) vn vf s (16 * 3 ^ 88 * w)
  rw [vl, vo] at hfp
  have hh : head (s + 13) w 2 = 2 ^ (11 * s) * (16 * 3 ^ 88 * w) + -17 := by
    simp only [head]
    rw [show 11 * (s + 13) - 139 = 11 * s + 4 by omega]
    push_cast; ring
  refine ⟨pow V s, 3 ^ (7 * s + 88) * w, ?_, ?_, ?_⟩
  · simp only [bexp, Y0z]; push_cast; ring
  · rw [hh]; exact hfp.1
  · rw [hh, hfp.2]; simp only [alpha, vexp, aexp, cexp]; push_cast; ring

lemma prefix_block (P : List Letter) (c0 : ℤ) (hl : P.length = 3) (ho : oddCount P = 2)
    (hn : native P c0)
    (hfix : 3 ^ oddCount P * c0 + carry P = 2 ^ P.length * c0) (w l g E : ℕ)
    (hk : 2 * l + g = E) :
    native (pow P l) (2 ^ (3 * l) * (3 ^ g * w) + c0) ∧
      run (pow P l) (2 ^ (3 * l) * (3 ^ g * w) + c0) = 3 ^ E * w + c0 := by
  have hfp := fixed_pow P c0 hn hfix l (3 ^ g * w)
  rw [hl, ho] at hfp
  refine ⟨hfp.1, ?_⟩
  rw [hfp.2, ← hk]
  ring

lemma prefix_B3 (r w : ℕ) : PrefixSpec r w 3 := by
  obtain ⟨hl, ho, hn, hf, -⟩ := block_data
  obtain ⟨h1, h2⟩ := prefix_block _ _ hl ho hn hf w ((7 * r + 2) / 2) ((7 * r + 2) % 2)
    (7 * r + 2) (by omega)
  have hh : head r w 3 = 2 ^ (3 * ((7 * r + 2) / 2)) * (3 ^ ((7 * r + 2) % 2) * w) + -5 := by
    simp only [head]; ring
  refine ⟨pow (word "OOE") ((7 * r + 2) / 2), Y0z r w, ?_, ?_, ?_⟩
  · simp [bexp]
  · rw [hh]; exact h1
  · rw [hh, h2]; simp only [alpha, vexp, aexp, cexp, Y0z]; push_cast; ring

lemma prefix_B4 (r w : ℕ) : PrefixSpec r w 4 := by
  obtain ⟨-, -, -, -, hl, ho, hn, hf, -⟩ := block_data
  obtain ⟨h1, h2⟩ := prefix_block _ _ hl ho hn hf w ((7 * r + 2) / 2) ((7 * r + 2) % 2)
    (7 * r + 2) (by omega)
  have hh : head r w 4 = 2 ^ (3 * ((7 * r + 2) / 2)) * (3 ^ ((7 * r + 2) % 2) * w) + -7 := by
    simp only [head]; ring
  refine ⟨pow (word "OEO") ((7 * r + 2) / 2), Y0z r w, ?_, ?_, ?_⟩
  · simp [bexp]
  · rw [hh]; exact h1
  · rw [hh, h2]; simp only [alpha, vexp, aexp, cexp, Y0z]; push_cast; ring

lemma prefix_B5 (r w : ℕ) : PrefixSpec r w 5 := by
  obtain ⟨-, -, -, -, -, -, -, -, hl, ho, hn, hf, -⟩ := block_data
  obtain ⟨h1, h2⟩ := prefix_block _ _ hl ho hn hf w ((7 * r + 3) / 2) ((7 * r + 3) % 2)
    (7 * r + 3) (by omega)
  have hh : head r w 5 = 2 ^ (3 * ((7 * r + 3) / 2)) * (3 ^ ((7 * r + 3) % 2) * w) + -10 := by
    simp only [head]; ring
  refine ⟨pow (word "EOO") ((7 * r + 3) / 2), Y0z r w, ?_, ?_, ?_⟩
  · simp [bexp]
  · rw [hh]; exact h1
  · rw [hh, h2]; simp only [alpha, vexp, aexp, cexp, Y0z]; push_cast; ring

lemma prefix_B6 (r w : ℕ) : PrefixSpec r w 6 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, -, -, -, hl, ho, hn, hf⟩ := block_data
  have hfp := fixed_pow (word "O") (-1) hn hf (7 * r + 18) w
  rw [hl, ho] at hfp
  have hh : head r w 6 = 2 ^ (1 * (7 * r + 18)) * w + -1 := by
    simp only [head]; ring
  refine ⟨pow (word "O") (7 * r + 18), Y0z r w, ?_, ?_, ?_⟩
  · simp [bexp]
  · rw [hh]; exact hfp.1
  · rw [hh, hfp.2]; simp only [alpha, vexp, aexp, cexp, Y0z]; push_cast; ring

lemma prefix_all (r w : ℕ) (hr : 13 ≤ r) (j : Fin 7) : PrefixSpec r w j := by
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 13 := ⟨r - 13, by omega⟩
  match j with
  | 0 => exact prefix_V0 s w
  | 1 => exact prefix_V1 s w
  | 2 => exact prefix_V2 s w
  | 3 => exact prefix_B3 _ w
  | 4 => exact prefix_B4 _ w
  | 5 => exact prefix_B5 _ w
  | 6 => exact prefix_B6 _ w

/-! ### Positivity and the original price -/

lemma bounds_block (r w n k c : ℕ) (hr : 13 ≤ r) (hk : k = 2 ∨ k = 3) (hc1 : 5 ≤ c) (hc : c ≤ 10)
    (hw : 0 < w) (hn : (3:ℤ) * n + 47 = 2 ^ (11 * r + 3) * w) :
    0 < 2 ^ (3 * ((7 * r + k) / 2)) * 3 ^ ((7 * r + k) % 2) * (w:ℤ) - c ∧
      2 ^ (3 * ((7 * r + k) / 2)) * 3 ^ ((7 * r + k) % 2) * (w:ℤ) - c < n := by
  obtain ⟨l, hl⟩ : ∃ l, l = (7 * r + k) / 2 := ⟨_, rfl⟩
  obtain ⟨g, hg⟩ : ∃ g, g = (7 * r + k) % 2 := ⟨_, rfl⟩
  rw [← hl, ← hg]
  have hg1 : g ≤ 1 := by omega
  obtain ⟨d, hd⟩ : ∃ d, d = 11 * r + 3 - 3 * l := ⟨_, rfl⟩
  have hd5 : 5 ≤ d := by omega
  have hdl : 11 * r + 3 = 3 * l + d := by omega
  rw [hdl, pow_add] at hn
  have hA : (2:ℤ) ^ 12 ≤ 2 ^ (3 * l) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hD : (2:ℤ) ^ 5 ≤ 2 ^ d := pow_le_pow_right₀ (by norm_num) hd5
  have hG : (3:ℤ) ^ g ≤ 3 ^ 1 := pow_le_pow_right₀ (by norm_num) hg1
  have hG1 : (1:ℤ) ≤ 3 ^ g := one_le_pow₀ (by norm_num)
  have hw1 : (1:ℤ) ≤ w := by exact_mod_cast hw
  have hcc1 : (5:ℤ) ≤ c := by exact_mod_cast hc1
  have hcc : (c:ℤ) ≤ 10 := by exact_mod_cast hc
  norm_num at hA hD hG
  have hAw : (4096:ℤ) ≤ 2 ^ (3 * l) * w := by nlinarith
  have p1 : 0 ≤ ((2:ℤ) ^ d - 32) * (2 ^ (3 * l) * w) := by nlinarith
  have p2 : 0 ≤ (3 - (3:ℤ) ^ g) * (2 ^ (3 * l) * w) := by nlinarith
  have p3 : (1:ℤ) * (2 ^ (3 * l) * w) ≤ 3 ^ g * (2 ^ (3 * l) * w) := by nlinarith
  constructor
  · nlinarith
  · nlinarith

lemma bounds_two_pow (r w n : ℕ) (hr : 13 ≤ r) (hw : 0 < w)
    (hn : (3:ℤ) * n + 47 = 2 ^ (11 * r + 3) * w) :
    0 < 2 ^ (7 * r + 18) * (w:ℤ) - 1 ∧ 2 ^ (7 * r + 18) * (w:ℤ) - 1 < n := by
  have hdl : 11 * r + 3 = (7 * r + 18) + (4 * r - 15) := by omega
  rw [hdl, pow_add] at hn
  have hA : (2:ℤ) ^ 1 ≤ 2 ^ (7 * r + 18) := pow_le_pow_right₀ (by norm_num) (by omega)
  have hD : (2:ℤ) ^ 6 ≤ 2 ^ (4 * r - 15) := pow_le_pow_right₀ (by norm_num) (by omega)
  have hw1 : (1:ℤ) ≤ w := by exact_mod_cast hw
  norm_num at hA hD
  have hAw : (2:ℤ) ≤ 2 ^ (7 * r + 18) * w := by nlinarith
  have p1 : 0 ≤ ((2:ℤ) ^ (4 * r - 15) - 64) * (2 ^ (7 * r + 18) * w) := by nlinarith
  constructor
  · nlinarith
  · nlinarith

lemma head_bounds (r w n : ℕ) (hr : 13 ≤ r) (hw : 0 < w)
    (hn : 3 * n + 47 = 2 ^ (11 * r + 3) * w) (j : Fin 7) :
    0 < head r w j ∧ head r w j < n := by
  have hn' : (3:ℤ) * n + 47 = 2 ^ (11 * r + 3) * w := by exact_mod_cast hn
  have hw1 : (1:ℤ) ≤ w := by exact_mod_cast hw
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 13 := ⟨r - 13, by omega⟩
  match j with
  | 0 =>
    have hM : (1:ℤ) ≤ 2 ^ (11 * s + 139) := one_le_pow₀ (by norm_num)
    have e1 : (2:ℤ) ^ (11 * (s + 13) + 3) = 2 ^ 7 * 2 ^ (11 * s + 139) := by
      rw [← pow_add]; congr 1; omega
    have e2 : head (s + 13) w 0 = 27 * 2 ^ (11 * s + 139) * w - 17 := by
      simp only [head]
      rw [show 11 * (s + 13) - 4 = 11 * s + 139 by omega]
      push_cast; ring
    rw [e1] at hn'; rw [e2]
    have hMw : (1:ℤ) ≤ 2 ^ (11 * s + 139) * w := by nlinarith
    constructor <;> nlinarith
  | 1 =>
    have hM : (1:ℤ) ≤ 2 ^ (11 * s + 138) := one_le_pow₀ (by norm_num)
    have e1 : (2:ℤ) ^ (11 * (s + 13) + 3) = 2 ^ 8 * 2 ^ (11 * s + 138) := by
      rw [← pow_add]; congr 1; omega
    have e2 : head (s + 13) w 1 = 81 * 2 ^ (11 * s + 138) * w - 17 := by
      simp only [head]
      rw [show 11 * (s + 13) - 5 = 11 * s + 138 by omega]
      push_cast; ring
    rw [e1] at hn'; rw [e2]
    have hMw : (1:ℤ) ≤ 2 ^ (11 * s + 138) * w := by nlinarith
    constructor <;> nlinarith
  | 2 =>
    have hM : (1:ℤ) ≤ 2 ^ (11 * s + 4) := one_le_pow₀ (by norm_num)
    have e1 : (2:ℤ) ^ (11 * (s + 13) + 3) = 2 ^ 142 * 2 ^ (11 * s + 4) := by
      rw [← pow_add]; congr 1; omega
    have e2 : head (s + 13) w 2 = 3 ^ 88 * 2 ^ (11 * s + 4) * w - 17 := by
      simp only [head]
      rw [show 11 * (s + 13) - 139 = 11 * s + 4 by omega]
      push_cast; ring
    rw [e1] at hn'; rw [e2]
    have hMw : (1:ℤ) ≤ 2 ^ (11 * s + 4) * w := by nlinarith
    have hc : (3:ℤ) ^ 89 < 2 ^ 142 := by norm_num
    have hp : 0 ≤ ((2:ℤ) ^ 142 - 3 ^ 89) * (2 ^ (11 * s + 4) * w) := by
      apply mul_nonneg <;> nlinarith
    constructor <;> nlinarith
  | 3 => exact bounds_block (s + 13) w n 2 5 hr (Or.inl rfl) (by norm_num) (by norm_num) hw hn'
  | 4 => exact bounds_block (s + 13) w n 2 7 hr (Or.inl rfl) (by norm_num) (by norm_num) hw hn'
  | 5 => exact bounds_block (s + 13) w n 3 10 hr (Or.inr rfl) (by norm_num) (by norm_num) hw hn'
  | 6 => exact bounds_two_pow (s + 13) w n hr hw hn'

/-! ### The claim -/

lemma H_int_cast (i : Fin 7) (Y : ℤ) : ((H i Y : ℤ) : ℚ) = H i (Y : ℚ) := by
  simp [H]

lemma head_reach (r w q : ℕ) (hr : 13 ≤ r) (hq : 5 ≤ q) (j : Fin 7)
    (hB : native (pow B q) (3 * Y0z r w - 17)) :
    ∃ Y' : ℤ, (Y' : ℚ) = f^[q] (Y0z r w : ℚ) ∧ ∃ W : List Letter,
      native W (head r w j) ∧ run W (head r w j) = H (shift (q - 5) (sig j)) Y' := by
  obtain ⟨Wp, u, hu, hWn, hWr⟩ := prefix_all r w hr j
  obtain ⟨q', rfl⟩ : ∃ q', q = 5 + q' := ⟨q - 5, by omega⟩
  rw [pow_add_word, native_append] at hB
  obtain ⟨Y5, hz5, hY5⟩ := powB 5 (Y0z r w) hB.1
  obtain ⟨hSn, hSr⟩ := supplier j u (Y0z r w) Y5 hu hB.1 hz5
  have hB2 := hB.2
  rw [hz5] at hB2
  obtain ⟨Y', h1, W2, h2, h3⟩ := bank_reach q' Y5 (sig j) hB2
  refine ⟨Y', ?_, Wp ++ (S j ++ W2), ?_, ?_⟩
  · rw [h1, hY5, ← Function.iterate_add_apply, Nat.add_comm]
  · rw [native_append, native_append, hWr]; exact ⟨hWn, hSn, by rw [hSr]; exact h2⟩
  · rw [run_append, run_append, hWr, hSr, h3, Nat.add_sub_cancel_left]

theorem claim : statement := by
  refine ⟨⟨R, R_length, fun i Y => ⟨bank_guard i Y, fun h => ?_⟩⟩, ?_⟩
  · obtain ⟨Y1, hf, hz, hnat, hrun⟩ := bank_trans i Y h
    refine ⟨?_, ?_⟩
    · rw [hz, ← hf]; push_cast; ring
    · rw [hrun, H_int_cast, hf]
  · intro r hr w hw _ _ q hq n hn hnat i
    have hB := source_B r w q n hn hnat
    obtain ⟨m, hm⟩ := shift_surj (q - 5) i
    obtain ⟨j, hj⟩ := sig_surj m
    obtain ⟨hpos, hlt⟩ := head_bounds r w n hr hw hn j
    refine ⟨j, hpos, hlt, ?_⟩
    obtain ⟨Y', h1, W, h2, h3⟩ := head_reach r w q hr hq j hB
    refine ⟨W, h2, ?_⟩
    have hY0 : ((Y0z r w : ℤ) : ℚ) = 3 ^ (7 * r) * w := by simp [Y0z]
    rw [h3, hj, hm, H_int_cast, h1, hY0]

end Collatz.L8243
