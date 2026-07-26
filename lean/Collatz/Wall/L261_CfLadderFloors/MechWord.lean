/-
Collatz/Wall/L261_CfLadderFloors/MechWord.lean -- the kernel word
certificates of claim L261: the mechanical-word checker `mechCheck`
with its fidelity spec (a passing fold certifies letters of the
closed-form word), the kernel checks that the 4200-letter literal
IS the mechanical word, and the rotating-agreement (`rotAgree`),
rotation-sweep (`rotSweep`), and linear companion-evaluator
(`wordCP`) folds with their fidelity specs. The spec bridges live
TOGETHER with the literals they certify (the fold designs
are the engineered workaround for the kernel wall at these sizes;
`wordCP` is the linear one-pass evaluator).
-/
import Collatz.Wall.L261_CfLadderFloors.Defs
import Collatz.Wall.L261_CfLadderFloors.Literals

set_option maxRecDepth 200000
set_option exponentiation.threshold 30000
set_option maxHeartbeats 4000000

namespace Collatz

/-! ## Theorem Z: the mechanical word and its kernel checkers -/


/-- Kernel checker for the mechanical word: fold carrying
`(t, s) = (3^(e(n)), 2^n)`; at most one exponent bump per step since
`2 < 3`. -/
def mechCheck : List Bool → ℕ → ℕ → Bool
  | [], _, _ => true
  | b :: w, t, s =>
    let s' := 2 * s
    if 3 * t ≤ s' then b && mechCheck w (3 * t) s'
    else (!b) && mechCheck w t s'

/-- Fidelity of `mechCheck`: a word it accepts from a bracketed state
`(3^E, 2^N)` (i.e. `3^E ≤ 2^N < 3^(E+1)`) lists exactly the letters
`mechLetter (N), mechLetter (N+1), ...`. -/
theorem mechCheck_spec :
    ∀ (w : List Bool) (E N : ℕ), 3 ^ E ≤ 2 ^ N → 2 ^ N < 3 ^ (E + 1) →
      mechCheck w (3 ^ E) (2 ^ N) = true →
      ∀ i < w.length, (w.getD i false = true ↔ mechLetter (N + i) = 1)
  | [], _, _, _, _, _ => by simp
  | b :: w, E, N, hlo, hhi, hchk => by
    have hE : eL3 N = E :=
      Nat.log_eq_of_pow_le_of_lt_pow hlo hhi
    unfold mechCheck at hchk
    simp only [show 2 * 2 ^ N = 2 ^ (N + 1) by rw [pow_succ]; ring,
      show 3 * 3 ^ E = 3 ^ (E + 1) by rw [pow_succ]; ring] at hchk
    by_cases hbump : 3 ^ (E + 1) ≤ 2 ^ (N + 1)
    · rw [if_pos hbump, Bool.and_eq_true] at hchk
      obtain ⟨hb, hrest⟩ := hchk
      have hhi' : 2 ^ (N + 1) < 3 ^ (E + 1 + 1) := by
        have : (2 : ℕ) ^ (N + 1) = 2 * 2 ^ N := by rw [pow_succ]; ring
        have h3 : (3 : ℕ) ^ (E + 1 + 1) = 3 * 3 ^ (E + 1) := by
          rw [pow_succ]; ring
        calc (2 : ℕ) ^ (N + 1) = 2 * 2 ^ N := this
          _ < 3 * 3 ^ (E + 1) := by
              have := Nat.mul_lt_mul_of_lt_of_le
                (show 2 < 3 by norm_num) (le_of_lt hhi)
              omega
          _ = 3 ^ (E + 1 + 1) := h3.symm
      have hE' : eL3 (N + 1) = E + 1 :=
        Nat.log_eq_of_pow_le_of_lt_pow hbump hhi'
      intro i hi
      cases i with
      | zero =>
          simp only [List.getD_cons_zero, Nat.add_zero]
          unfold mechLetter
          rw [hE', hE]
          simp [hb]
      | succ i =>
          have := mechCheck_spec w (E + 1) (N + 1) hbump hhi' hrest i
            (by simpa using hi)
          rw [List.getD_cons_succ]
          rw [show N + (i + 1) = N + 1 + i by omega]
          exact this
    · rw [if_neg hbump, Bool.and_eq_true] at hchk
      obtain ⟨hb, hrest⟩ := hchk
      push Not at hbump
      have hlo' : 3 ^ E ≤ 2 ^ (N + 1) := by
        calc (3 : ℕ) ^ E ≤ 2 ^ N := hlo
          _ ≤ 2 ^ (N + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have hE' : eL3 (N + 1) = E :=
        Nat.log_eq_of_pow_le_of_lt_pow hlo' hbump
      intro i hi
      cases i with
      | zero =>
          simp only [List.getD_cons_zero, Nat.add_zero]
          unfold mechLetter
          rw [hE', hE]
          simp only [Nat.sub_self]
          constructor
          · intro hcon
            rw [hcon] at hb
            simp at hb
          · omega
      | succ i =>
          have := mechCheck_spec w E (N + 1) hlo' hbump hrest i
            (by simpa using hi)
          rw [List.getD_cons_succ]
          rw [show N + (i + 1) = N + 1 + i by omega]
          exact this

/-- The generated literal passes the checker (one kernel fold). -/
theorem mechW_check : mechCheck mechW 1 1 = true := by decide

/-- The generated literal has the committed length. -/
theorem mechW_length : mechW.length = 4200 := by decide

/-- Letters of the literal are the mechanical word. -/
theorem mechW_letters : ∀ i < 4200,
    (mechW.getD i false = true ↔ mechLetter i = 1) := by
  intro i hi
  have h := mechCheck_spec mechW 0 0 (by norm_num) (by norm_num)
    (by rw [pow_zero, pow_zero]; exact mechW_check) i
    (by rw [mechW_length]; exact hi)
  simpa using h

/-- Rotating-agreement fold: checks a word against the periodic
extension of `prof` starting at the offset encoded by the rest
list `r` (refilling from `prof` at each period boundary). -/
def rotAgree (prof : List Bool) : List Bool → List Bool → Bool
  | [], _ => true
  | b :: w, [] =>
    match prof with
    | [] => false
    | pb :: pr => (b == pb) && rotAgree prof w pr
  | b :: w, pb :: pr => (b == pb) && rotAgree prof w pr

/-- Refill equivalence: an empty rest behaves as a fresh period. -/
theorem rotAgree_nil_eq (prof : List Bool) (w : List Bool) :
    rotAgree prof w [] = rotAgree prof w prof := by
  cases w <;> cases prof <;> rfl

/-- Fidelity of `rotAgree`: acceptance from rest `prof.drop m`
(`m < p`) pins every letter to the periodic profile at offset `m`. -/
theorem rotAgree_spec (prof : List Bool) (w : List Bool) :
    ∀ m : ℕ, m < prof.length →
      rotAgree prof w (prof.drop m) = true →
      ∀ j < w.length,
        w.getD j false = prof.getD ((m + j) % prof.length) false := by
  induction w with
  | nil =>
      intro m _ _ j hj
      simp at hj
  | cons b v ih =>
      intro m hm hchk j hj
      have hd : prof.drop m = prof[m] :: prof.drop (m + 1) :=
        List.drop_eq_getElem_cons hm
      rw [hd] at hchk
      unfold rotAgree at hchk
      rw [Bool.and_eq_true, beq_iff_eq] at hchk
      obtain ⟨hb, hrest⟩ := hchk
      cases j with
      | zero =>
          simp only [List.getD_cons_zero, Nat.add_zero]
          rw [Nat.mod_eq_of_lt hm, hb, List.getD_eq_getElem _ _ hm]
      | succ j =>
          rw [List.getD_cons_succ,
            show m + (j + 1) = (m + 1) + j by omega]
          rcases Nat.lt_or_ge (m + 1) prof.length with hm1 | hm1
          · exact ih (m + 1) hm1 hrest j (by simpa using hj)
          · -- period boundary: `m + 1 = p`, rest emptied, refill
            have hmeq : m + 1 = prof.length := by omega
            have hdrop : prof.drop (m + 1) = [] := by
              rw [hmeq, List.drop_length]
            rw [hdrop, rotAgree_nil_eq] at hrest
            have hp : 0 < prof.length := by omega
            have h0 := ih 0 hp
              (by rw [List.drop_zero]; exact hrest) j (by simpa using hj)
            rw [h0, hmeq]
            congr 1
            rw [Nat.zero_add, Nat.add_mod_left]

/-- Rotation sweep fold: verifies `wordC 3 · ≤ C` for `fuel`
successive rotations of the carried word. -/
def rotSweep (C : ℤ) : ℕ → List Bool → Bool
  | 0, _ => true
  | fuel + 1, w =>
    decide (wordC 3 w ≤ C) &&
      rotSweep C fuel (match w with | [] => [] | b :: v => v ++ [b])

/-- Fidelity of `rotSweep`. -/
theorem rotSweep_spec (C : ℤ) :
    ∀ (fuel : ℕ) (w : List Bool), rotSweep C fuel w = true →
      ∀ r < fuel, wordC 3 (w.rotate r) ≤ C
  | 0, _, _ => by omega
  | fuel + 1, w, hchk => by
    unfold rotSweep at hchk
    rw [Bool.and_eq_true, decide_eq_true_eq] at hchk
    obtain ⟨h0, hrest⟩ := hchk
    intro r hr
    cases r with
    | zero => rwa [List.rotate_zero]
    | succ r =>
        cases w with
        | nil =>
            have := rotSweep_spec C fuel [] hrest r (by omega)
            simpa using this
        | cons b v =>
            have hnext := rotSweep_spec C fuel (v ++ [b]) hrest r
              (by omega)
            rwa [List.rotate_cons_succ]

end Collatz
