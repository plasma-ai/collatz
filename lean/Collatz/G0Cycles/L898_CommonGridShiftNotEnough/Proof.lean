/-
Collatz/G0Cycles/L898_CommonGridShiftNotEnough/Proof.lean -- proof of
claim L898.

Wiki claim: wiki/theory/g0_cycles/L898_common_grid_shift_not_enough (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Residues and cells: at `(A,K) = (30,18)` the residues lie in
  `{0, ..., D-1}`, inside `{0, ..., U-1}` (`fRes_mem`, `gRes_mem`); a
  residue `x` lies in the translated cell of index
  `floor(((x - t) mod U) / n)`, which is a cell of `P_{n,t}`
  (`mem_cell`, `mem_grid`), so two residues with equal indices, the
  event (1), share a cell of `P_{n,t}`.
* One matching pair suffices: a word of a fiber gives its law at least
  `1/binom(15,j)` on a cell containing its residue (`law_ge`); every
  other contribution is nonnegative (`law_nonneg`, `p_nonneg`), so a
  matching pair `(u, v)` in fiber `j` bounds that fiber's cell sum below
  by `1 / (binom(15,j) binom(15,18-j) n)` (`term_ge`) and gives
  `Q_n(t) >= D p_j / (binom(15,j) binom(15,18-j) n)` (`Q_ge`) and
  `Q_{c,n}(t) >= D / (binom(15,j) binom(15,18-j) n)` (`Qc_ge`).
* The retained words: the four pairs `a, b, c, d` of the proof's table,
  in composition order, have the tabulated weights and residues (2)
  (`pair_a`, `pair_b`, `pair_c`, `pair_d`, by kernel evaluation of the
  defining sums, both conductor offsets retained).
* Phase coverage: event (1) for a pair of literal residues is a
  Presburger statement in `t`, so `omega` checks that pairs `a, b` cover
  every width-four phase (`phase_mix`) and pairs `a, c, d` every
  width-sixteen phase (`phase_central`), for every integer `t`.
* Bounds (3) and (4): the hypergeometric weight cancels the fiber sizes,
  giving `D/(4N) = 19609181/9884940` (`bound_mix_a`, `bound_mix_b`) and
  `D/(16 * 5005^2) = 19609181/11451440` (`bound_central`), for every
  integer `t` (`mix`, `central`).
* Cell conditions: `3^K < 2^A` gives `K/A < log_3(2)` (`lt_logb`); the
  strip's lower end and `D >= 2^(A-1)` are integer comparisons
  (`strip_central`).
* Translation: `x ↦ (x + t) mod U` is injective on `{0, ..., U-1}`
  (`transl_iff`), so it keeps the equality event (`transl`).
* `claim` composes the setup values, the two bounds, the strict
  comparisons with 1, the cell conditions and the translation fact.
-/
import Collatz.G0Cycles.L898_CommonGridShiftNotEnough.Statement
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Proof

namespace Collatz.L898

open Finset

/-! Residues and cells -/

lemma D_central : D 15 18 = 686321335 := by norm_num [D]

lemma U_central : U 15 = 1073741824 := by norm_num [U]

lemma fRes_mem (j : ℕ) (u : L889.Word 15) : 0 ≤ fRes 15 18 j u ∧ fRes 15 18 j u < U 15 := by
  unfold fRes
  rw [D_central, U_central]
  have := Int.emod_lt_of_pos (3 ^ (18 - j) * T u) (by norm_num : (0 : ℤ) < 686321335)
  exact ⟨Int.emod_nonneg _ (by norm_num), by omega⟩

lemma gRes_mem (v : L889.Word 15) : 0 ≤ gRes 15 18 v ∧ gRes 15 18 v < U 15 := by
  unfold gRes
  rw [D_central, U_central]
  have := Int.emod_lt_of_pos ((-(2 ^ 15)) * T v) (by norm_num : (0 : ℤ) < 686321335)
  exact ⟨Int.emod_nonneg _ (by norm_num), by omega⟩

lemma mem_cell (n : ℕ) (hn : 0 < n) (t x : ℤ) (hx0 : 0 ≤ x) (hxU : x < U 15) :
    x ∈ cell 15 n t ((x - t) % U 15 / n).toNat := by
  have hU : 0 < U 15 := by rw [U_central]; norm_num
  have hn' : (0 : ℤ) < n := by exact_mod_cast hn
  have hz0 : 0 ≤ (x - t) % U 15 := Int.emod_nonneg _ hU.ne'
  have hk0 : 0 ≤ (x - t) % U 15 / n := Int.ediv_nonneg hz0 hn'.le
  rw [cell, mem_image]
  refine ⟨(x - t) % U 15, ?_, ?_⟩
  · rw [mem_Ico]
    push_cast
    rw [Int.toNat_of_nonneg hk0]
    constructor
    · exact Int.ediv_mul_le _ hn'.ne'
    · exact Int.lt_ediv_add_one_mul_self _ hn'
  · rw [Int.emod_add_emod, sub_add_cancel, Int.emod_eq_of_lt hx0 hxU]

lemma mem_grid (n : ℕ) (hn : 0 < n) (hdvd : n ∣ 2 ^ (15 + 15)) (t x : ℤ) :
    cell 15 n t ((x - t) % U 15 / n).toNat ∈ grid 15 n t := by
  have hU : 0 < U 15 := by rw [U_central]; norm_num
  have hn' : (0 : ℤ) < n := by exact_mod_cast hn
  obtain ⟨m, hm0⟩ : ∃ m, m = 2 ^ (15 + 15) / n := ⟨_, rfl⟩
  have hm : (m : ℤ) * n = U 15 := by
    rw [hm0, U]
    exact_mod_cast Nat.div_mul_cancel hdvd
  have hzU : (x - t) % U 15 < U 15 := Int.emod_lt_of_pos _ hU
  have hk : (x - t) % U 15 / n < m := Int.ediv_lt_of_lt_mul hn' (by rw [hm]; exact hzU)
  have hk0 : 0 ≤ (x - t) % U 15 / n := Int.ediv_nonneg (Int.emod_nonneg _ hU.ne') hn'.le
  have hk' : ((x - t) % U 15 / n).toNat < m := by clear hm0; omega
  exact mem_image_of_mem _ (mem_range.mpr (hm0 ▸ hk'))

/-! One matching pair suffices -/

lemma law_nonneg {a : ℕ} (s : Finset (L889.Word a)) (φ : L889.Word a → ℤ) (I : Finset ℤ) :
    0 ≤ law s φ I := by
  unfold law
  positivity

lemma law_ge {a : ℕ} (s : Finset (L889.Word a)) (φ : L889.Word a → ℤ) (I : Finset ℤ)
    (w : L889.Word a) (hw : w ∈ s) (hI : φ w ∈ I) : 1 / (s.card : ℚ) ≤ law s φ I := by
  unfold law
  apply div_le_div_of_nonneg_right _ (by positivity)
  have : 0 < (s.filter fun w => φ w ∈ I).card := card_pos.mpr ⟨w, mem_filter.mpr ⟨hw, hI⟩⟩
  exact_mod_cast this

lemma p_nonneg (a K j : ℕ) : 0 ≤ p a K j := by
  unfold p
  positivity

lemma term_ge (n : ℕ) (hn : 0 < n) (hdvd : n ∣ 2 ^ (15 + 15)) (j : ℕ)
    (u v : L889.Word 15) (hu : L889.wt u = j) (hv : L889.wt v = 18 - j) (t : ℤ)
    (hc : (fRes 15 18 j u - t) % U 15 / n = (gRes 15 18 v - t) % U 15 / n) :
    1 / ((15 : ℕ).choose j : ℚ) * (1 / ((15 : ℕ).choose (18 - j) : ℚ)) / n ≤
      ∑ I ∈ grid 15 n t, f 15 18 j I * g 15 18 j I / n := by
  have hf := fRes_mem j u
  have hg := gRes_mem v
  set I0 := cell 15 n t ((fRes 15 18 j u - t) % U 15 / n).toNat with hI0
  have hxI : fRes 15 18 j u ∈ I0 := mem_cell n hn t _ hf.1 hf.2
  have hyI : gRes 15 18 v ∈ I0 := by
    rw [hI0, hc]
    exact mem_cell n hn t _ hg.1 hg.2
  have hfI : 1 / ((15 : ℕ).choose j : ℚ) ≤ f 15 18 j I0 := by
    unfold f
    rw [← L889.card_half]
    exact law_ge _ _ _ u (by simp [L889.half, hu]) hxI
  have hgI : 1 / ((15 : ℕ).choose (18 - j) : ℚ) ≤ g 15 18 j I0 := by
    unfold g
    rw [← L889.card_half]
    exact law_ge _ _ _ v (by simp [L889.half, hv]) hyI
  calc 1 / ((15 : ℕ).choose j : ℚ) * (1 / ((15 : ℕ).choose (18 - j) : ℚ)) / n
      ≤ f 15 18 j I0 * g 15 18 j I0 / n := by
        apply div_le_div_of_nonneg_right _ (by positivity)
        exact mul_le_mul hfI hgI (by positivity) (law_nonneg _ _ _)
    _ ≤ ∑ I ∈ grid 15 n t, f 15 18 j I * g 15 18 j I / n := by
        refine single_le_sum (f := fun I => f 15 18 j I * g 15 18 j I / n)
          (fun I _ => ?_) (mem_grid n hn hdvd t _)
        exact div_nonneg (mul_nonneg (law_nonneg _ _ _) (law_nonneg _ _ _)) (Nat.cast_nonneg _)

lemma Q_ge (n : ℕ) (hn : 0 < n) (hdvd : n ∣ 2 ^ (15 + 15)) (j : ℕ) (hj : j ≤ 18)
    (u v : L889.Word 15) (hu : L889.wt u = j) (hv : L889.wt v = 18 - j) (t : ℤ)
    (hc : (fRes 15 18 j u - t) % U 15 / n = (gRes 15 18 v - t) % U 15 / n) :
    (D 15 18 : ℚ) * (p 15 18 j *
      (1 / ((15 : ℕ).choose j : ℚ) * (1 / ((15 : ℕ).choose (18 - j) : ℚ)) / n)) ≤
      Q 15 18 n t := by
  have hD : (0 : ℚ) ≤ D 15 18 := by rw [D_central]; norm_num
  unfold Q
  apply mul_le_mul_of_nonneg_left _ hD
  calc p 15 18 j * (1 / ((15 : ℕ).choose j : ℚ) * (1 / ((15 : ℕ).choose (18 - j) : ℚ)) / n)
      ≤ p 15 18 j * ∑ I ∈ grid 15 n t, f 15 18 j I * g 15 18 j I / n :=
        mul_le_mul_of_nonneg_left (term_ge n hn hdvd j u v hu hv t hc) (p_nonneg _ _ _)
    _ ≤ ∑ j ∈ range (18 + 1), p 15 18 j * ∑ I ∈ grid 15 n t, f 15 18 j I * g 15 18 j I / n := by
        refine single_le_sum
          (f := fun j => p 15 18 j * ∑ I ∈ grid 15 n t, f 15 18 j I * g 15 18 j I / n)
          (fun j' _ => ?_) (mem_range.mpr (by omega))
        refine mul_nonneg (p_nonneg _ _ _) (sum_nonneg fun I _ => ?_)
        exact div_nonneg (mul_nonneg (law_nonneg _ _ _) (law_nonneg _ _ _)) (Nat.cast_nonneg _)

lemma Qc_ge (n : ℕ) (hn : 0 < n) (hdvd : n ∣ 2 ^ (15 + 15)) (j : ℕ)
    (u v : L889.Word 15) (hu : L889.wt u = j) (hv : L889.wt v = 18 - j) (t : ℤ)
    (hc : (fRes 15 18 j u - t) % U 15 / n = (gRes 15 18 v - t) % U 15 / n) :
    (D 15 18 : ℚ) *
      (1 / ((15 : ℕ).choose j : ℚ) * (1 / ((15 : ℕ).choose (18 - j) : ℚ)) / n) ≤
      Qc 15 18 j n t := by
  have hD : (0 : ℚ) ≤ D 15 18 := by rw [D_central]; norm_num
  unfold Qc
  exact mul_le_mul_of_nonneg_left (term_ge n hn hdvd j u v hu hv t hc) hD

/-! The retained words -/

/-- Pair `a`, fiber `j = 9`: `u = 011111110100100`, `v = 110011100110110`. -/
def uA : L889.Word 15 :=
  ![false, true, true, true, true, true, true, true, false, true, false, false, true, false, false]

def vA : L889.Word 15 :=
  ![true, true, false, false, true, true, true, false, false, true, true, false, true, true, false]

/-- Pair `b`, fiber `j = 10`: `u = 111111101001001`, `v = 100111001101100`. -/
def uB : L889.Word 15 :=
  ![true, true, true, true, true, true, true, false, true, false, false, true, false, false, true]

def vB : L889.Word 15 :=
  ![true, false, false, true, true, true, false, false, true, true, false, true, true, false, false]

/-- Pair `c`, fiber `j = 9`: `u = 101101110001011`, `v = 011101001010111`. -/
def uC : L889.Word 15 :=
  ![true, false, true, true, false, true, true, true, false, false, false, true, false, true, true]

def vC : L889.Word 15 :=
  ![false, true, true, true, false, true, false, false, true, false, true, false, true, true, true]

/-- Pair `d`, fiber `j = 9`: `u = 001111111010010`, `v = 011001110011011`. -/
def uD : L889.Word 15 :=
  ![false, false, true, true, true, true, true, true, true, false, true, false, false, true, false]

def vD : L889.Word 15 :=
  ![false, true, true, false, false, true, true, true, false, false, true, true, false, true, true]

lemma pair_a : L889.wt uA = 9 ∧ L889.wt vA = 18 - 9 ∧ L889.S uA = 42694 ∧ L889.S vA = 79079 ∧
    fRes 15 18 9 uA = 221714504 ∧ gRes 15 18 vA = 221714506 := by
  decide +kernel

lemma pair_b : L889.wt uB = 10 ∧ L889.wt vB = 18 - 10 ∧ L889.S uB = 80425 ∧ L889.S vB = 36259 ∧
    fRes 15 18 10 uB = 199983103 ∧ gRes 15 18 vB = 199983104 := by
  decide +kernel

lemma pair_c : L889.wt uC = 9 ∧ L889.wt vC = 18 - 9 ∧ L889.S uC = 96949 ∧ L889.S vC = 161686 ∧
    fRes 15 18 9 uC = 298552829 ∧ gRes 15 18 vC = 298552834 := by
  decide +kernel

lemma pair_d : L889.wt uD = 9 ∧ L889.wt vD = 18 - 9 ∧ L889.S uD = 85388 ∧ L889.S vD = 158158 ∧
    fRes 15 18 9 uD = 529763838 ∧ gRes 15 18 vD = 529763842 := by
  decide +kernel

/-! Phase coverage -/

lemma phase_mix (t : ℤ) :
    (221714504 - t) % 1073741824 / 4 = (221714506 - t) % 1073741824 / 4 ∨
      (199983103 - t) % 1073741824 / 4 = (199983104 - t) % 1073741824 / 4 := by
  omega

lemma phase_central (t : ℤ) :
    (221714504 - t) % 1073741824 / 16 = (221714506 - t) % 1073741824 / 16 ∨
      (298552829 - t) % 1073741824 / 16 = (298552834 - t) % 1073741824 / 16 ∨
      (529763838 - t) % 1073741824 / 16 = (529763842 - t) % 1073741824 / 16 := by
  omega

/-! The bounds (3) and (4) -/

lemma bound_mix_a :
    (D 15 18 : ℚ) * (p 15 18 9 *
      (1 / ((15 : ℕ).choose 9 : ℚ) * (1 / ((15 : ℕ).choose (18 - 9) : ℚ)) / (4 : ℕ))) =
      19609181 / 9884940 := by
  rw [D_central, p, show (15 + 15 : ℕ).choose 18 = 86493225 by decide +kernel,
    show (15 : ℕ).choose 9 = 5005 by decide +kernel]
  norm_num

lemma bound_mix_b :
    (D 15 18 : ℚ) * (p 15 18 10 *
      (1 / ((15 : ℕ).choose 10 : ℚ) * (1 / ((15 : ℕ).choose (18 - 10) : ℚ)) / (4 : ℕ))) =
      19609181 / 9884940 := by
  rw [D_central, p, show (15 + 15 : ℕ).choose 18 = 86493225 by decide +kernel,
    show (15 : ℕ).choose 10 = 3003 by decide +kernel,
    show (15 : ℕ).choose (18 - 10) = 6435 by decide +kernel]
  norm_num

lemma bound_central :
    (D 15 18 : ℚ) *
      (1 / ((15 : ℕ).choose 9 : ℚ) * (1 / ((15 : ℕ).choose (18 - 9) : ℚ)) / (16 : ℕ)) =
      19609181 / 11451440 := by
  rw [D_central, show (15 : ℕ).choose 9 = 5005 by decide +kernel]
  norm_num

lemma mix (t : ℤ) : (19609181 / 9884940 : ℚ) ≤ Q 15 18 4 t := by
  obtain ⟨ha1, ha2, -, -, ha3, ha4⟩ := pair_a
  obtain ⟨hb1, hb2, -, -, hb3, hb4⟩ := pair_b
  rcases phase_mix t with h | h
  · rw [← bound_mix_a]
    refine Q_ge 4 (by norm_num) (by norm_num) 9 (by norm_num) uA vA ha1 ha2 t ?_
    rw [ha3, ha4, U_central]
    exact_mod_cast h
  · rw [← bound_mix_b]
    refine Q_ge 4 (by norm_num) (by norm_num) 10 (by norm_num) uB vB hb1 hb2 t ?_
    rw [hb3, hb4, U_central]
    exact_mod_cast h

lemma central (t : ℤ) : (19609181 / 11451440 : ℚ) ≤ Qc 15 18 9 16 t := by
  obtain ⟨ha1, ha2, -, -, ha3, ha4⟩ := pair_a
  obtain ⟨hc1, hc2, -, -, hc3, hc4⟩ := pair_c
  obtain ⟨hd1, hd2, -, -, hd3, hd4⟩ := pair_d
  rw [← bound_central]
  rcases phase_central t with h | h | h
  · refine Qc_ge 16 (by norm_num) (by norm_num) 9 uA vA ha1 ha2 t ?_
    rw [ha3, ha4, U_central]
    exact_mod_cast h
  · refine Qc_ge 16 (by norm_num) (by norm_num) 9 uC vC hc1 hc2 t ?_
    rw [hc3, hc4, U_central]
    exact_mod_cast h
  · refine Qc_ge 16 (by norm_num) (by norm_num) 9 uD vD hd1 hd2 t ?_
    rw [hd3, hd4, U_central]
    exact_mod_cast h

/-! The strip and the deep conductor -/

lemma lt_logb {K A : ℕ} (hA : 0 < A) (h : 3 ^ K < 2 ^ A) :
    (K : ℝ) / A < Real.logb 3 2 := by
  rw [Real.logb, div_lt_div_iff₀ (by exact_mod_cast hA) (Real.log_pos (by norm_num))]
  have h' : ((3 : ℝ) ^ K) < 2 ^ A := by exact_mod_cast h
  have := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at this
  linarith

lemma strip_central : cellStrip 15 18 := by
  refine ⟨by rw [D_central]; norm_num, by norm_num, lt_logb (by norm_num) (by norm_num),
    by rw [D_central]; norm_num⟩

/-! Translation -/

lemma transl_iff (x y t : ℤ) (hx0 : 0 ≤ x) (hx : x < U 15) (hy0 : 0 ≤ y) (hy : y < U 15) :
    (x + t) % U 15 = (y + t) % U 15 ↔ x = y := by
  constructor
  · intro h
    have h' : x % U 15 = y % U 15 := Int.ModEq.add_right_cancel' t h
    rwa [Int.emod_eq_of_lt hx0 hx, Int.emod_eq_of_lt hy0 hy] at h'
  · rintro rfl
    rfl

lemma transl : translationInvariant 15 18 := by
  intro j t
  refine filter_congr fun uv _ => ?_
  exact transl_iff _ _ t (fRes_mem j uv.1).1 (fRes_mem j uv.1).2 (gRes_mem uv.2).1
    (gRes_mem uv.2).2

theorem claim : statement :=
  ⟨⟨D_central, by decide +kernel, by rw [U_central]; norm_num, by rw [U_central]; norm_num⟩,
    ⟨mix, by norm_num⟩, ⟨central, by norm_num⟩, strip_central, transl⟩

end Collatz.L898
