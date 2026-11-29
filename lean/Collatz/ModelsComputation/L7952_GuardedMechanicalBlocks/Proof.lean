/-
Collatz/ModelsComputation/L7952_GuardedMechanicalBlocks/Proof.lean -- proof of
claim L7952.

Wiki claim: wiki/theory/models_computation/L7952_guarded_mechanical_blocks (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Arithmetic of `L = log2 a` and the block lengths: `e_i` is the difference
  of floors, `1 ≤ e_i ≤ ⌊L⌋ + 1`, the lengths sum to `⌊qL⌋`, and every power
  `2^j`, `j ≤ e_i - 1`, is below `a` (`blockLen_pos`, `blockLen_le`,
  `sum_blockLen`, `two_pow_lt_a`).
* Heights: the inverse bit word is built block by block (`wb`); every
  nonempty prefix, whole blocks plus a partial block, has height in
  `(0, 3L-2)` (`wb_height`).
* Block maps: composing a block's inverse steps gives `(2^e z - c d)/a`
  (`applyInv_blockBits`), the guard `d` is unique at an integer `z` since the
  `d` are distinct below `a` (`block_unique`), and floor and ceiling readings
  follow (`blockFacts`).
* Classes: the affine identity `a^K x_n = 2^n y - c R_n` of a realization
  (`affine`); conversely every positive `y` with `a^K | 2^s y - c R_s` is the
  endpoint of a realization, the forward map forcing each parity
  (`back_step`, `exists_realization`); hence the class of a word is the
  residue `cls`, unique because `2` is invertible modulo `a^(q+2)`
  (`class_char`).
* Distinctness: two words with the same class share a positive endpoint; at
  the first differing block the entrance integers agree, and two distinct
  guards cannot both give an integer (`cls_inj`), so the class count is
  `∏ e_i` (`ncard_classes`).
* Sub-record paths: for `c = 1` every term of a realization is below the
  endpoint, by the affine identity and the positive heights
  (`subrecord_of_height`).
* `a = 3`: all `e_i ∈ {1, 2}`, so the product is `2^(⌊qL⌋ - q)`, and the
  density is a rpow computation (`prod_three`, `density_three`).
-/
import Collatz.ModelsComputation.L7952_GuardedMechanicalBlocks.Statement

namespace Collatz.L7952

/-! ## Arithmetic of `L = log2 a` and the block lengths -/

theorem lg_gt_one {a : ℕ} (ha : 3 ≤ a) : 1 < lg a := by
  unfold lg
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by positivity)]
  have : (3 : ℝ) ≤ a := by exact_mod_cast ha
  norm_num; linarith

theorem rpow_lg {a : ℕ} (ha : 3 ≤ a) : (2 : ℝ) ^ (lg a) = a := by
  unfold lg
  apply Real.rpow_logb (by norm_num) (by norm_num)
  have : (3 : ℝ) ≤ a := by exact_mod_cast ha
  linarith

theorem lg_pos {a : ℕ} (ha : 3 ≤ a) : 0 < lg a := by linarith [lg_gt_one ha]

/-- `2^s < a^K` when the pure height `K L - s` is positive. -/
theorem pow_lt_of_height {a : ℕ} (ha : 3 ≤ a) {K s : ℕ} (h : 0 < (K : ℝ) * lg a - s) :
    2 ^ s < a ^ K := by
  have h1 : ((2 : ℝ) ^ s) < (a : ℝ) ^ K := by
    have e1 : ((2 : ℝ) ^ s) = (2 : ℝ) ^ (s : ℝ) := (Real.rpow_natCast _ _).symm
    have e2 : ((a : ℝ) ^ K) = (2 : ℝ) ^ ((K : ℝ) * lg a) := by
      rw [mul_comm, Real.rpow_mul (by norm_num), rpow_lg ha, Real.rpow_natCast]
    rw [e1, e2]
    exact Real.rpow_lt_rpow_of_exponent_lt (by norm_num) (by linarith)
  exact_mod_cast h1

/-- The floor `⌊i L⌋`. -/
noncomputable def fl (a i : ℕ) : ℕ := ⌊(i : ℝ) * lg a⌋₊

theorem blockLen_eq {a : ℕ} (k : ℕ) : blockLen a (k + 1) = fl a (k + 1) - fl a k := by
  unfold blockLen fl
  have : (((k + 1 : ℕ) : ℝ) - 1) = (k : ℝ) := by push_cast; ring
  rw [this]

theorem fl_mono {a : ℕ} (ha : 3 ≤ a) (k : ℕ) : fl a k + 1 ≤ fl a (k + 1) := by
  unfold fl
  have hL := lg_gt_one ha
  have h0 : (0 : ℝ) ≤ (k : ℝ) * lg a := by have := lg_pos ha; positivity
  have : (⌊(k : ℝ) * lg a⌋₊ : ℕ) + 1 = ⌊(k : ℝ) * lg a + 1⌋₊ := (Nat.floor_add_one h0).symm
  rw [this]
  apply Nat.floor_le_floor
  push_cast; nlinarith

theorem blockLen_add {a : ℕ} (ha : 3 ≤ a) (k : ℕ) : fl a k + blockLen a (k + 1) = fl a (k + 1) := by
  rw [blockLen_eq]; have := fl_mono ha k; omega

theorem blockLen_pos {a : ℕ} (ha : 3 ≤ a) (k : ℕ) : 1 ≤ blockLen a (k + 1) := by
  rw [blockLen_eq]; have := fl_mono ha k; omega

theorem blockLen_le {a : ℕ} (ha : 3 ≤ a) (k : ℕ) : blockLen a (k + 1) ≤ ⌊lg a⌋₊ + 1 := by
  have h := blockLen_add ha k
  unfold fl at h
  have hL := lg_pos ha
  have hlt : (⌊((k + 1 : ℕ) : ℝ) * lg a⌋₊) < ⌊(k : ℝ) * lg a⌋₊ + ⌊lg a⌋₊ + 2 := by
    rw [Nat.floor_lt (by positivity)]
    have h1 := Nat.lt_floor_add_one ((k : ℝ) * lg a)
    have h2 := Nat.lt_floor_add_one (lg a)
    push_cast at *
    nlinarith
  omega

theorem sum_blockLen {a : ℕ} (ha : 3 ≤ a) (q : ℕ) :
    ∑ k ∈ Finset.range q, blockLen a (k + 1) = fl a q := by
  induction q with
  | zero => simp [fl]
  | succ q ih => rw [Finset.sum_range_succ, ih]; exact blockLen_add ha q

/-- Powers `2^j` with `j ≤ e - 1` are below `a`. -/
theorem two_pow_lt_a {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) (k : ℕ) :
    2 ^ (blockLen a (k + 1) - 1) < a := by
  have h1 := blockLen_le ha k
  have hle : 2 ^ ⌊lg a⌋₊ ≤ a := by
    have : (2 : ℝ) ^ ⌊lg a⌋₊ ≤ (a : ℝ) := by
      rw [← rpow_lg ha, ← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le (by norm_num) (Nat.floor_le (lg_pos ha).le)
    exact_mod_cast this
  have hne : 2 ^ ⌊lg a⌋₊ ≠ a := by
    intro h
    rcases Nat.eq_zero_or_pos ⌊lg a⌋₊ with h0 | h0
    · rw [h0] at h; omega
    · have : Even (2 ^ ⌊lg a⌋₊) := (Nat.even_pow.mpr ⟨even_two, h0.ne'⟩)
      rw [h] at this
      exact (Nat.not_even_iff_odd.mpr hodd) this
  calc 2 ^ (blockLen a (k + 1) - 1) ≤ 2 ^ ⌊lg a⌋₊ := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ < a := lt_of_le_of_ne hle hne


/-! ## The bit word and its prefixes -/

/-- The bits of two odd steps followed by `q` blocks, for an `ℕ`-indexed word. -/
noncomputable def wb (a : ℕ) (w : ℕ → ℕ) : ℕ → List Bool
  | 0 => [true, true]
  | q + 1 => wb a w q ++ blockBits (blockLen a (q + 1)) (w q)

theorem wb_congr (a : ℕ) {w w' : ℕ → ℕ} (q : ℕ) (h : ∀ i < q, w i = w' i) :
    wb a w q = wb a w' q := by
  induction q with
  | zero => rfl
  | succ q ih =>
    simp only [wb]
    rw [ih (fun i hi => h i (by omega)), h q (by omega)]

theorem wordBits_succ (a q : ℕ) (w : Fin (q + 1) → ℕ) :
    wordBits a (q + 1) w =
      wordBits a q (fun k => w k.castSucc) ++
        blockBits (blockLen a (q + 1)) (w (Fin.last q)) := by
  unfold wordBits
  rw [List.ofFn_succ', List.concat_eq_append, List.flatten_append]
  simp

/-- Extension of a finite position word by zeros. -/
def extW (q : ℕ) (w : Fin q → ℕ) : ℕ → ℕ := fun i => if h : i < q then w ⟨i, h⟩ else 0

theorem wordBits_eq_wb (a : ℕ) : ∀ (q : ℕ) (w : Fin q → ℕ), wordBits a q w = wb a (extW q w) q := by
  intro q
  induction q with
  | zero => intro w; simp [wordBits, wb]
  | succ q ih =>
    intro w
    rw [wordBits_succ, ih]
    simp only [wb]
    congr 1
    · apply wb_congr
      intro i hi
      simp [extW, hi, show i < q + 1 by omega]
    · simp [extW]; rfl

theorem blockBits_length {e j : ℕ} (h : j < e) : (blockBits e j).length = e := by
  simp [blockBits]; omega

theorem blockBits_count {e j : ℕ} : (blockBits e j).count true = 1 := by
  simp [blockBits, List.count_replicate]

theorem blockBits_take_count {e j r : ℕ} :
    ((blockBits e j).take r).count true = if j < r then 1 else 0 := by
  unfold blockBits
  rw [List.take_append]
  by_cases h : r ≤ j
  · have h' : ¬ j < r := by omega
    simp [h', List.take_replicate, List.count_replicate, h]
  · have h' : j < r := by omega
    simp only [h', ↓reduceIte]
    simp only [List.length_replicate]
    rw [List.take_of_length_le (by simp; omega)]
    have : r - j = (r - j - 1) + 1 := by omega
    rw [this, List.take_succ_cons]
    simp [List.count_replicate, List.take_replicate]

theorem blockBits_take_length {e j r : ℕ} (hj : j < e) (hr : r ≤ e) :
    ((blockBits e j).take r).length = r := by
  rw [List.length_take, blockBits_length hj]; omega

theorem wb_length {a : ℕ} (ha : 3 ≤ a) {w : ℕ → ℕ} (q : ℕ)
    (hw : ∀ i < q, w i < blockLen a (i + 1)) : (wb a w q).length = 2 + fl a q := by
  induction q with
  | zero => simp [wb, fl]
  | succ q ih =>
    simp only [wb, List.length_append]
    rw [ih (fun i hi => hw i (by omega)), blockBits_length (hw q (by omega))]
    have := blockLen_add ha q
    omega

theorem wb_count {a : ℕ} {w : ℕ → ℕ} (q : ℕ) :
    (wb a w q).count true = q + 2 := by
  induction q with
  | zero => simp [wb]
  | succ q ih =>
    simp only [wb, List.count_append]
    rw [ih, blockBits_count]


/-! ## Heights of inverse prefixes -/

theorem fl_bounds {a : ℕ} (ha : 3 ≤ a) (q : ℕ) :
    (fl a q : ℝ) ≤ (q : ℝ) * lg a ∧ (q : ℝ) * lg a < fl a q + 1 := by
  have h0 : (0 : ℝ) ≤ (q : ℝ) * lg a := by have := lg_pos ha; positivity
  exact ⟨Nat.floor_le h0, Nat.lt_floor_add_one _⟩

theorem wb_height {a : ℕ} (ha : 3 ≤ a) {w : ℕ → ℕ} (q : ℕ)
    (hw : ∀ i < q, w i < blockLen a (i + 1)) :
    ∀ n : ℕ, 1 ≤ n → n ≤ (wb a w q).length →
      0 < height a ((wb a w q).take n) ∧ height a ((wb a w q).take n) < 3 * lg a - 2 := by
  have hL := lg_gt_one ha
  induction q with
  | zero =>
    intro n h1 h2
    simp only [wb, List.length_cons, List.length_nil] at h2
    have : n = 1 ∨ n = 2 := by omega
    rcases this with rfl | rfl <;> simp [height, wb] <;> constructor <;> linarith
  | succ q ih =>
    intro n h1 h2
    have ih' := ih (fun i hi => hw i (by omega))
    have hlen := wb_length ha q (fun i hi => hw i (by omega))
    simp only [wb]
    by_cases hn : n ≤ (wb a w q).length
    · rw [List.take_append_of_le_length hn]
      exact ih' n h1 hn
    · obtain ⟨r, rfl⟩ : ∃ r, n = (wb a w q).length + r := ⟨n - (wb a w q).length, by omega⟩
      have hj := hw q (by omega)
      have hr1 : 1 ≤ r := by omega
      have hr2 : r ≤ blockLen a (q + 1) := by
        have := blockBits_length hj
        simp only [wb, List.length_append, hlen] at h2; omega
      rw [List.take_append, List.take_of_length_le (by omega)]
      have e1 : (wb a w q).length + r - (wb a w q).length = r := by omega
      rw [e1]
      have hbl := blockLen_add ha q
      have hb := fl_bounds ha q
      have hb' := fl_bounds ha (q + 1)
      unfold height
      rw [List.count_append, List.length_append, wb_count,
        blockBits_take_count (e := blockLen a (q + 1)) (j := w q) (r := r),
        blockBits_take_length hj hr2, hlen]
      have hq1 : ((q + 1 : ℕ) : ℝ) = (q : ℝ) + 1 := by push_cast; ring
      rw [hq1] at hb'
      have hbl' : (fl a q : ℝ) + (blockLen a (q + 1) : ℝ) = (fl a (q + 1) : ℝ) := by
        exact_mod_cast hbl
      have hr2' : (r : ℝ) ≤ (blockLen a (q + 1) : ℝ) := by exact_mod_cast hr2
      have hr1' : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr1
      by_cases hjr : w q < r
      · have hjr' : (w q : ℝ) + 1 ≤ r := by exact_mod_cast hjr
        simp only [hjr, ↓reduceIte]
        push_cast
        constructor <;> nlinarith
      · have hjr' : (r : ℝ) ≤ w q := by exact_mod_cast (by omega : r ≤ w q)
        have hjb : (w q : ℝ) + 1 ≤ blockLen a (q + 1) := by exact_mod_cast hj
        simp only [hjr, ↓reduceIte]
        push_cast
        constructor <;> nlinarith


/-! ## The affine identity of a realization -/

/-- The numerators `R_n` of the inverse composition. -/
def Rn (a : ℕ) (bits : List Bool) : ℕ → ℕ
  | 0 => 0
  | n + 1 => 2 * Rn a bits n + if bits.getD n false then a ^ ((bits.take n).count true) else 0

theorem take_count_succ (bits : List Bool) {n : ℕ} (hn : n < bits.length) :
    (bits.take (n + 1)).count true =
      (bits.take n).count true + if bits.getD n false then 1 else 0 := by
  rw [List.take_add_one, List.getElem?_eq_getElem hn, List.count_append]
  cases h : bits[n] <;> simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hn, h]

theorem affine {a : ℕ} (ha : 3 ≤ a) {c : ℤ} {bits : List Bool} {x : ℕ → ℤ} (hx : IsRealization a c bits x) :
    ∀ n ≤ bits.length,
      (a : ℤ) ^ ((bits.take n).count true) * x n = 2 ^ n * x 0 - c * (Rn a bits n : ℤ) := by
  intro n
  induction n with
  | zero => intro _; simp [Rn]
  | succ n ih =>
    intro hn
    have ih' := ih (by omega)
    have hstep := hx.2 n (by omega)
    rw [take_count_succ bits (by omega)]
    simp only [Rn]
    cases hb : bits.getD n false
    · simp only [hb, invStep] at hstep ⊢
      have : (x (n + 1) : ℚ) = 2 * x n := by simpa using hstep
      have h2 : x (n + 1) = 2 * x n := by exact_mod_cast this
      simp only [Bool.false_eq_true, ↓reduceIte, add_zero, Nat.cast_mul, Nat.cast_ofNat, h2]
      rw [pow_succ]
      linear_combination 2 * ih'
    · simp only [hb, invStep] at hstep ⊢
      have ha0 : (a : ℚ) ≠ 0 := by
        have : (3 : ℚ) ≤ a := by exact_mod_cast ha
        linarith
      have h2 : (a : ℤ) * x (n + 1) = 2 * x n - c := by
        have : (a : ℚ) * x (n + 1) = 2 * x n - c := by
          simp only [↓reduceIte] at hstep
          rw [hstep]; field_simp
        exact_mod_cast this
      simp only [↓reduceIte, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow]
      linear_combination ((a : ℤ) ^ ((bits.take n).count true)) * h2 + 2 * ih'


/-! ## Backward steps of the forward map -/

theorem step_false {A z u : ℤ} (hA : Odd A) (h : A * z = 2 * u) :
    z = 2 * (z / 2) ∧ A * (z / 2) = u := by
  have hz : Even z := by
    have : Even (A * z) := ⟨u, by linarith⟩
    rcases Int.even_mul.mp this with h | h
    · exact absurd h (Int.not_even_iff_odd.mpr hA)
    · exact h
  obtain ⟨m, hm⟩ := hz
  have hd : z / 2 = m := by omega
  rw [hd]
  refine ⟨by omega, ?_⟩
  subst hm
  have : 2 * (A * m) = 2 * u := by linarith
  linarith

theorem step_true {a A z u c : ℤ} (hA : Odd A) (hc : c = 1 ∨ c = -1)
    (h : A * (a * z) = 2 * u - c * A) :
    z % 2 = 1 ∧ a * z + c = 2 * ((a * z + c) / 2) ∧ A * ((a * z + c) / 2) = u := by
  have hev : Even (a * z + c) := by
    have : Even (A * (a * z + c)) := ⟨u, by linarith⟩
    rcases Int.even_mul.mp this with h | h
    · exact absurd h (Int.not_even_iff_odd.mpr hA)
    · exact h
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  obtain ⟨m, hm⟩ := hev
  have hd : (a * z + c) / 2 = m := by omega
  rw [hd]
  refine ⟨?_, by omega, ?_⟩
  · by_contra hz
    have hz' : Even z := by
      rcases Int.emod_two_eq_zero_or_one z with h0 | h1
      · exact Int.even_iff.mpr h0
      · exact absurd h1 hz
    have : Even (a * z) := hz'.mul_left a
    have h2 : Odd (a * z + c) := this.add_odd hcodd
    exact (Int.not_even_iff_odd.mpr h2) ⟨m, hm⟩
  · have : 2 * (A * m) = 2 * u := by linear_combination h - A * hm
    linarith

theorem fwd_even {a : ℕ} {c : ℤ} {z : ℤ} (h : z % 2 = 0) : fwd a c z = z / 2 := by
  simp [fwd, h]

theorem fwd_odd {a : ℕ} {c : ℤ} {z : ℤ} (h : z % 2 = 1) : fwd a c z = (a * z + c) / 2 := by
  simp [fwd, h]

theorem back_step {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    {bits : List Bool} {n : ℕ} (hn : n < bits.length) {X y : ℤ}
    (hX : (a : ℤ) ^ ((bits.take (n + 1)).count true) * X =
      2 ^ (n + 1) * y - c * (Rn a bits (n + 1) : ℤ)) :
    (a : ℤ) ^ ((bits.take n).count true) * fwd a c X = 2 ^ n * y - c * (Rn a bits n : ℤ) ∧
      (X : ℚ) = invStep a c (bits.getD n false) (fwd a c X : ℤ) := by
  have hAodd : Odd ((a : ℤ) ^ ((bits.take n).count true)) :=
    Odd.pow (by exact_mod_cast hodd)
  rw [take_count_succ bits hn] at hX
  simp only [Rn] at hX
  cases hb : bits.getD n false
  · simp only [hb, Bool.false_eq_true, ↓reduceIte, add_zero, Nat.cast_mul, Nat.cast_ofNat] at hX
    have h1 : (a : ℤ) ^ ((bits.take n).count true) * X =
        2 * (2 ^ n * y - c * (Rn a bits n : ℤ)) := by linear_combination hX
    obtain ⟨hz, hu⟩ := step_false hAodd h1
    have hf : fwd a c X = X / 2 := fwd_even (by omega)
    rw [hf]
    refine ⟨hu, ?_⟩
    simp only [invStep, Bool.false_eq_true, ↓reduceIte]
    have : (X : ℚ) = ((2 * (X / 2) : ℤ) : ℚ) := by exact_mod_cast hz
    rw [this]; push_cast; ring
  · simp only [hb, ↓reduceIte, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow] at hX
    have h1 : (a : ℤ) ^ ((bits.take n).count true) * ((a : ℤ) * X) =
        2 * (2 ^ n * y - c * (Rn a bits n : ℤ)) - c * (a : ℤ) ^ ((bits.take n).count true) := by
      linear_combination hX
    obtain ⟨hz, he, hu⟩ := step_true hAodd hc h1
    have hf : fwd a c X = ((a : ℤ) * X + c) / 2 := fwd_odd hz
    rw [hf]
    refine ⟨hu, ?_⟩
    simp only [invStep, ↓reduceIte]
    have ha0 : (a : ℚ) ≠ 0 := by
      have : (3 : ℚ) ≤ a := by exact_mod_cast ha
      linarith
    have : (a : ℚ) * X + c = 2 * (((a * X + c) / 2 : ℤ) : ℚ) := by exact_mod_cast he
    field_simp
    linarith


/-! ## Existence of realizations in a class -/

theorem fwd_nonpos {a : ℕ} (ha : 3 ≤ a) {c : ℤ} (hc : c = 1 ∨ c = -1) {x : ℤ} (hx : x ≤ 0) :
    fwd a c x ≤ 0 := by
  unfold fwd
  split_ifs with h
  · omega
  · have h1 : x ≤ -1 := by omega
    have h3 : (3 : ℤ) ≤ a := by exact_mod_cast ha
    have h2 : (a : ℤ) * x ≤ -3 := by nlinarith
    generalize (a : ℤ) * x = t at h2 ⊢
    rcases hc with rfl | rfl <;> omega

theorem exists_realization {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    (bits : List Bool) {y : ℤ} (hy : 0 < y)
    (hdiv : (a : ℤ) ^ (bits.count true) ∣
      2 ^ bits.length * y - c * (Rn a bits bits.length : ℤ)) :
    ∃ x : ℕ → ℤ, IsRealization a c bits x ∧ x 0 = y := by
  obtain ⟨xs, hxs⟩ := hdiv
  let x : ℕ → ℤ := fun n => (fwd a c)^[bits.length - n] xs
  have hx : ∀ n < bits.length, x n = fwd a c (x (n + 1)) := by
    intro n hn
    have : bits.length - n = (bits.length - (n + 1)) + 1 := by omega
    simp only [x]
    rw [this, Function.iterate_succ_apply']
  have key : ∀ d, d ≤ bits.length →
      (a : ℤ) ^ ((bits.take (bits.length - d)).count true) * x (bits.length - d) =
        2 ^ (bits.length - d) * y - c * (Rn a bits (bits.length - d) : ℤ) := by
    intro d
    induction d with
    | zero =>
      intro _
      simp only [Nat.sub_zero, List.take_length, x, Nat.sub_self, Function.iterate_zero, id_eq]
      rw [hxs]
    | succ d ih =>
      intro hd
      have h := ih (by omega)
      have hn : bits.length - (d + 1) < bits.length := by omega
      have e : bits.length - d = (bits.length - (d + 1)) + 1 := by omega
      rw [e] at h
      obtain ⟨h1, _⟩ := back_step ha hodd hc hn h
      rw [← hx _ hn] at h1
      exact h1
  have key' : ∀ n ≤ bits.length,
      (a : ℤ) ^ ((bits.take n).count true) * x n = 2 ^ n * y - c * (Rn a bits n : ℤ) := by
    intro n hn
    have := key (bits.length - n) (by omega)
    rwa [Nat.sub_sub_self hn] at this
  have hx0 : x 0 = y := by
    have := key' 0 (by omega)
    simpa [Rn] using this
  refine ⟨x, ⟨?_, ?_⟩, hx0⟩
  · intro n hn
    by_contra hneg
    have hle : x n ≤ 0 := by omega
    have hall : ∀ m, m ≤ bits.length → x m ≤ 0 → x 0 ≤ 0 := by
      intro m
      induction m with
      | zero => intro _ h; exact h
      | succ m ih =>
        intro hm h
        apply ih (by omega)
        rw [hx m (by omega)]
        exact fwd_nonpos ha hc h
    have := hall n hn hle
    omega
  · intro k hk
    have h := key' (k + 1) (by omega)
    obtain ⟨_, h2⟩ := back_step ha hodd hc hk h
    rw [← hx k hk] at h2
    exact h2


/-! ## Realizations are forward orbit segments; the plus sign gives sub-record paths -/

theorem real_fwd {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    {bits : List Bool} {x : ℕ → ℤ} (hx : IsRealization a c bits x) {k : ℕ} (hk : k < bits.length) :
    fwd a c (x (k + 1)) = x k := by
  have hstep := hx.2 k hk
  have ha0 : (a : ℚ) ≠ 0 := by
    have : (3 : ℚ) ≤ a := by exact_mod_cast ha
    linarith
  cases hb : bits.getD k false
  · simp only [hb, invStep, Bool.false_eq_true, ↓reduceIte] at hstep
    have h2 : x (k + 1) = 2 * x k := by exact_mod_cast hstep
    rw [fwd_even (by omega)]
    omega
  · simp only [hb, invStep, ↓reduceIte] at hstep
    have h2 : (a : ℤ) * x (k + 1) = 2 * x k - c := by
      have : (a : ℚ) * x (k + 1) = 2 * x k - c := by
        rw [hstep]; field_simp
      exact_mod_cast this
    have hodd' : Odd (a : ℤ) := by exact_mod_cast hodd
    have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
    have hz : x (k + 1) % 2 = 1 := by
      by_contra hz
      have hz' : Even (x (k + 1)) := by
        rcases Int.emod_two_eq_zero_or_one (x (k + 1)) with h0 | h1
        · exact Int.even_iff.mpr h0
        · exact absurd h1 hz
      have h3 : Even ((a : ℤ) * x (k + 1)) := hz'.mul_left _
      rw [h2] at h3
      have h4 : Odd (2 * x k - c) := by
        have : Even (2 * x k) := even_two_mul _
        exact this.sub_odd hcodd
      exact (Int.not_even_iff_odd.mpr h4) h3
    rw [fwd_odd hz, h2]
    omega

theorem subrecord_of_height {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {bits : List Bool}
    (hlen : 1 ≤ bits.length)
    (hpos : ∀ n, 1 ≤ n → n ≤ bits.length → 2 ^ n < a ^ ((bits.take n).count true))
    {x : ℕ → ℤ} (hx : IsRealization a 1 bits x) :
    IsSubRecordPath a 1 bits.length (fun i => x (bits.length - i)) := by
  have hc : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have hlt : ∀ n, 1 ≤ n → n ≤ bits.length → x n < x 0 := by
    intro n h1 h2
    have h := affine ha hx n h2
    have hp : (2 : ℤ) ^ n < (a : ℤ) ^ ((bits.take n).count true) := by exact_mod_cast hpos n h1 h2
    have hR : (0 : ℤ) ≤ (Rn a bits n : ℤ) := by positivity
    have hx0 : 0 < x 0 := hx.1 0 (by omega)
    have h3 : (a : ℤ) ^ ((bits.take n).count true) * x n <
        (a : ℤ) ^ ((bits.take n).count true) * x 0 := by nlinarith
    have hapos : (0 : ℤ) < (a : ℤ) ^ ((bits.take n).count true) := by
      have : (0 : ℤ) < a := by omega
      positivity
    exact lt_of_mul_lt_mul_left h3 hapos.le
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i hi
    exact hx.1 _ (by omega)
  · intro i hi
    have := real_fwd ha hodd hc hx (k := bits.length - i - 1) (by omega)
    have e : bits.length - i - 1 + 1 = bits.length - i := by omega
    rw [e] at this
    simp only
    rw [this, Nat.sub_sub]
  · simp only [Nat.sub_self]
    have h1 := hlt 1 le_rfl hlen
    have h2 := hx.1 1 hlen
    omega
  · intro i hi
    simp only [Nat.sub_self]
    exact hlt _ (by omega) (by omega)


/-! ## The endpoint class of a position word -/

/-- The endpoint class of the word `W`: the unique residue `r` with `2^s r = c R_s`. -/
noncomputable def cls (a : ℕ) (c : ℤ) (q : ℕ) (W : ℕ → ℕ) : ZMod (a ^ (q + 2)) :=
  (c : ZMod (a ^ (q + 2))) * ((Rn a (wb a W q) (wb a W q).length : ℕ) : ZMod (a ^ (q + 2))) *
    (((2 ^ (wb a W q).length : ℕ) : ZMod (a ^ (q + 2)))⁻¹)

theorem two_pow_mul_cls {a : ℕ} (hodd : Odd a) (c : ℤ) (q : ℕ) (W : ℕ → ℕ) :
    ((2 : ZMod (a ^ (q + 2))) ^ (wb a W q).length) * cls a c q W =
      (c : ZMod (a ^ (q + 2))) * ((Rn a (wb a W q) (wb a W q).length : ℕ) : ZMod (a ^ (q + 2))) := by
  have hcop : Nat.Coprime (2 ^ (wb a W q).length) (a ^ (q + 2)) :=
    Nat.Coprime.pow _ _ (Nat.coprime_two_left.mpr hodd)
  have h := ZMod.coe_mul_inv_eq_one (2 ^ (wb a W q).length) hcop
  unfold cls
  generalize ((2 ^ (wb a W q).length : ℕ) : ZMod (a ^ (q + 2)))⁻¹ = I at h ⊢
  push_cast at h
  linear_combination ((c : ZMod (a ^ (q + 2))) *
    ((Rn a (wb a W q) (wb a W q).length : ℕ) : ZMod (a ^ (q + 2)))) * h

theorem exists_pos_cast {a : ℕ} (ha : 3 ≤ a) {q : ℕ} (r : ZMod (a ^ (q + 2))) :
    ∃ y : ℤ, 0 < y ∧ ((y : ℤ) : ZMod (a ^ (q + 2))) = r := by
  have : NeZero (a ^ (q + 2)) := ⟨pow_ne_zero _ (by omega)⟩
  have hNpos : 0 < a ^ (q + 2) := pow_pos (by omega) _
  refine ⟨(ZMod.val r : ℤ) + ((a ^ (q + 2) : ℕ) : ℤ), ?_, ?_⟩
  · have : (0 : ℤ) < ((a ^ (q + 2) : ℕ) : ℤ) := by exact_mod_cast hNpos
    have h0 : (0 : ℤ) ≤ (ZMod.val r : ℤ) := by positivity
    omega
  · rw [Int.cast_add, Int.cast_natCast, Int.cast_natCast, ZMod.natCast_zmod_val,
      ZMod.natCast_self, add_zero]

theorem class_real {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    {q : ℕ} {W : ℕ → ℕ} {y : ℤ} (hy : 0 < y)
    (hycast : ((y : ℤ) : ZMod (a ^ (q + 2))) = cls a c q W) :
    ∃ x : ℕ → ℤ, IsRealization a c (wb a W q) x ∧ x 0 = y := by
  have : NeZero (a ^ (q + 2)) := ⟨pow_ne_zero _ (by omega)⟩
  have hK : (wb a W q).count true = q + 2 := wb_count q
  have hmain := two_pow_mul_cls hodd c q W
  have hdiv : ((a ^ (q + 2) : ℕ) : ℤ) ∣
      2 ^ (wb a W q).length * y - c * (Rn a (wb a W q) (wb a W q).length : ℕ) := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    push_cast
    rw [hycast]
    linear_combination hmain
  exact exists_realization ha hodd hc (wb a W q) hy
    (by rw [hK]; push_cast at hdiv; exact hdiv)

theorem class_char {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    {q : ℕ} {W : ℕ → ℕ} (r : ZMod (a ^ (q + 2))) :
    (∃ x : ℕ → ℤ, IsRealization a c (wb a W q) x ∧ ((x 0 : ℤ) : ZMod (a ^ (q + 2))) = r) ↔
      r = cls a c q W := by
  have : NeZero (a ^ (q + 2)) := ⟨pow_ne_zero _ (by omega)⟩
  have hK : (wb a W q).count true = q + 2 := wb_count q
  have hmain := two_pow_mul_cls hodd c q W
  have hcop : Nat.Coprime (2 ^ (wb a W q).length) (a ^ (q + 2)) :=
    Nat.Coprime.pow _ _ (Nat.coprime_two_left.mpr hodd)
  have hinv := ZMod.coe_mul_inv_eq_one (2 ^ (wb a W q).length) hcop
  constructor
  · rintro ⟨x, hx, rfl⟩
    have h := affine ha hx (wb a W q).length le_rfl
    rw [List.take_length, hK] at h
    have h2 := congrArg (Int.cast : ℤ → ZMod (a ^ (q + 2))) h
    have ha0 : ((a : ZMod (a ^ (q + 2))) ^ (q + 2)) = 0 := by
      rw [← Nat.cast_pow]; exact ZMod.natCast_self _
    push_cast at h2
    rw [ha0, zero_mul] at h2
    unfold cls
    generalize ((2 ^ (wb a W q).length : ℕ) : ZMod (a ^ (q + 2)))⁻¹ = I at hinv ⊢
    push_cast at hinv
    linear_combination (-(((x 0 : ℤ) : ZMod (a ^ (q + 2))))) * hinv + I * h2 * (-1)
  · intro hr
    subst hr
    obtain ⟨y, hy, hycast⟩ := exists_pos_cast ha (cls a c q W)
    obtain ⟨x, hx, hx0⟩ := class_real ha hodd hc hy hycast
    exact ⟨x, hx, by rw [hx0]; exact hycast⟩

/-! ## Blocks: composition, agreement of realizations, and guards -/

theorem wb_prefix (a : ℕ) (W : ℕ → ℕ) {i q : ℕ} (h : i ≤ q) :
    ∃ rest, wb a W q = wb a W i ++ rest := by
  induction q with
  | zero =>
    have : i = 0 := by omega
    subst this; exact ⟨[], by simp⟩
  | succ q ih =>
    by_cases hi : i = q + 1
    · subst hi; exact ⟨[], by simp⟩
    · obtain ⟨rest, hr⟩ := ih (by omega)
      exact ⟨rest ++ blockBits (blockLen a (q + 1)) (W q), by simp [wb, hr, List.append_assoc]⟩

theorem getD_prefix (P A : List Bool) {k : ℕ} (hk : k < P.length) :
    (P ++ A).getD k false = P.getD k false := by
  simp [List.getD_eq_getElem?_getD, List.getElem?_append_left hk]

theorem getD_mid (P l R : List Bool) {k : ℕ} (hk : k < l.length) :
    (P ++ l ++ R).getD (P.length + k) false = l.getD k false := by
  rw [List.append_assoc]
  simp [List.getD_eq_getElem?_getD, List.getElem?_append_right, hk,
    List.getElem?_append_left hk]

theorem real_agree {a : ℕ} {c : ℤ} {P A B : List Bool} {x x' : ℕ → ℤ}
    (hx : IsRealization a c (P ++ A) x) (hx' : IsRealization a c (P ++ B) x')
    (h0 : x 0 = x' 0) : ∀ n ≤ P.length, x n = x' n := by
  intro n
  induction n with
  | zero => intro _; exact h0
  | succ n ih =>
    intro hn
    have h1 := hx.2 n (by simp; omega)
    have h2 := hx'.2 n (by simp; omega)
    rw [getD_prefix P A (by omega)] at h1
    rw [getD_prefix P B (by omega)] at h2
    rw [ih (by omega)] at h1
    have : (x (n + 1) : ℚ) = x' (n + 1) := by rw [h1, h2]
    exact_mod_cast this

theorem real_list {a : ℕ} {c : ℤ} {x : ℕ → ℤ} (l : List Bool) : ∀ n0 : ℕ,
    (∀ k < l.length, (x (n0 + k + 1) : ℚ) = invStep a c (l.getD k false) (x (n0 + k))) →
      (x (n0 + l.length) : ℚ) = applyInv a c l (x n0) := by
  induction l with
  | nil => intro n0 _; simp [applyInv]
  | cons b t ih =>
    intro n0 h
    have h0 := h 0 (by simp)
    simp only [List.getD_cons_zero, Nat.add_zero] at h0
    have h' := ih (n0 + 1) (by
      intro k hk
      have := h (k + 1) (by simp; omega)
      simpa [Nat.add_assoc, Nat.add_comm 1 k, add_assoc] using this)
    have e : n0 + (b :: t).length = n0 + 1 + t.length := by simp; omega
    rw [e, h']
    simp only [applyInv, List.foldl_cons]
    rw [h0]

theorem real_block {a : ℕ} {c : ℤ} {P l R : List Bool} {x : ℕ → ℤ}
    (hx : IsRealization a c (P ++ l ++ R) x) :
    (x (P.length + l.length) : ℚ) = applyInv a c l (x P.length) := by
  apply real_list
  intro k hk
  have := hx.2 (P.length + k) (by simp; omega)
  rw [getD_mid P l R hk] at this
  exact this

theorem applyInv_append {a : ℕ} {c : ℤ} (l1 l2 : List Bool) (z : ℚ) :
    applyInv a c (l1 ++ l2) z = applyInv a c l2 (applyInv a c l1 z) := by
  simp [applyInv, List.foldl_append]

theorem applyInv_replicate {a : ℕ} {c : ℤ} (n : ℕ) (z : ℚ) :
    applyInv a c (List.replicate n false) z = 2 ^ n * z := by
  induction n generalizing z with
  | zero => simp [applyInv]
  | succ n ih =>
    simp only [List.replicate_succ, applyInv, List.foldl_cons] at ih ⊢
    rw [ih]; simp [invStep]; ring

theorem applyInv_blockBits {a : ℕ} {c : ℤ} {e j : ℕ} (h : j < e) (z : ℚ) :
    applyInv a c (blockBits e j) z = blockMap a c e (2 ^ (e - 1 - j)) z := by
  obtain ⟨r, rfl⟩ : ∃ r, e = j + 1 + r := ⟨e - 1 - j, by omega⟩
  have hr : j + 1 + r - 1 - j = r := by omega
  simp only [blockBits, hr, blockMap]
  rw [applyInv_append, applyInv_replicate]
  simp only [applyInv, List.foldl_cons]
  rw [← applyInv, applyInv_replicate]
  simp only [invStep, ↓reduceIte]
  push_cast
  ring


theorem mem_D {e d : ℕ} (h : d ∈ D e) : ∃ i, i < e ∧ d = 2 ^ i := by
  simp only [D, Finset.mem_image, Finset.mem_range] at h
  obtain ⟨i, hi, rfl⟩ := h
  exact ⟨i, hi, rfl⟩

theorem D_lt {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {k d : ℕ} (h : d ∈ D (blockLen a (k + 1))) :
    1 ≤ d ∧ d < a := by
  obtain ⟨i, hi, rfl⟩ := mem_D h
  refine ⟨Nat.one_le_two_pow, ?_⟩
  calc 2 ^ i ≤ 2 ^ (blockLen a (k + 1) - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ < a := two_pow_lt_a ha hodd k

theorem integral_eq {a : ℕ} (ha : 3 ≤ a) {c : ℤ} {e d : ℕ} {z n : ℤ}
    (h : blockMap a c e d (z : ℚ) = n) : 2 ^ e * z - c * d = a * n := by
  have ha0 : (a : ℚ) ≠ 0 := by
    have : (3 : ℚ) ≤ a := by exact_mod_cast ha
    linarith
  unfold blockMap at h
  have : (2 : ℚ) ^ e * z - c * d = a * n := by
    field_simp at h; linarith
  exact_mod_cast this

theorem block_unique {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1) {k : ℕ}
    {z : ℤ} {d d' : ℕ} (hd : d ∈ D (blockLen a (k + 1))) (hd' : d' ∈ D (blockLen a (k + 1)))
    (h1 : ∃ n : ℤ, blockMap a c (blockLen a (k + 1)) d (z : ℚ) = n)
    (h2 : ∃ n : ℤ, blockMap a c (blockLen a (k + 1)) d' (z : ℚ) = n) : d = d' := by
  obtain ⟨n, hn⟩ := h1
  obtain ⟨n', hn'⟩ := h2
  have e1 := integral_eq ha hn
  have e2 := integral_eq ha hn'
  obtain ⟨hd1, hd2⟩ := D_lt ha hodd hd
  obtain ⟨hd1', hd2'⟩ := D_lt ha hodd hd'
  have hdvd : (a : ℤ) ∣ (d' : ℤ) - d := by
    rcases hc with rfl | rfl
    · exact ⟨n - n', by linear_combination e1 - e2⟩
    · exact ⟨n' - n, by linear_combination e2 - e1⟩
  have hlt : |(d' : ℤ) - d| < a := by
    rw [abs_lt]; constructor <;> omega
  have := Int.eq_zero_of_abs_lt_dvd hdvd hlt
  omega


theorem blockFacts {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1) (k : ℕ) :
    BlockFacts a c (blockLen a (k + 1)) := by
  have ha0 : (0 : ℚ) < a := by
    have : (3 : ℚ) ≤ a := by exact_mod_cast ha
    linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro j hj
    refine ⟨?_, fun z => applyInv_blockBits hj z⟩
    simp only [D, Finset.mem_image, Finset.mem_range]
    exact ⟨blockLen a (k + 1) - 1 - j, by omega, rfl⟩
  · intro d hd
    obtain ⟨i, hi, rfl⟩ := mem_D hd
    refine ⟨blockLen a (k + 1) - 1 - i, ⟨by omega, by congr 1; omega⟩, ?_⟩
    rintro j ⟨hj, hij⟩
    have := Nat.pow_right_injective (le_refl 2) hij
    omega
  · intro z d hd d' hd' h1 h2
    exact block_unique ha hodd hc hd hd' h1 h2
  · intro z d hd n hn
    have e1 := integral_eq ha hn
    obtain ⟨hd1, hd2⟩ := D_lt ha hodd hd
    have hd1' : (1 : ℚ) ≤ d := by exact_mod_cast hd1
    have hd2' : (d : ℚ) < a := by exact_mod_cast hd2
    constructor
    · intro hc1
      subst hc1
      have e1' : 2 ^ blockLen a (k + 1) * z = a * n + d := by linarith
      refine ⟨?_, by linarith⟩
      symm
      rw [Int.floor_eq_iff]
      have hq : ((2 ^ blockLen a (k + 1) * z : ℤ) : ℚ) = a * n + d := by exact_mod_cast e1'
      rw [hq, le_div_iff₀ ha0, div_lt_iff₀ ha0]
      constructor <;> nlinarith
    · intro hc1
      subst hc1
      have e1' : 2 ^ blockLen a (k + 1) * z = a * n - d := by linarith
      refine ⟨?_, by linarith⟩
      symm
      rw [Int.ceil_eq_iff]
      have hq : ((2 ^ blockLen a (k + 1) * z : ℤ) : ℚ) = a * n - d := by exact_mod_cast e1'
      rw [hq, lt_div_iff₀ ha0, div_le_iff₀ ha0]
      constructor <;> nlinarith


/-! ## Distinct position words have distinct endpoint classes -/

theorem cls_inj {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1) {q : ℕ}
    {W W' : ℕ → ℕ} (hw : ∀ i < q, W i < blockLen a (i + 1))
    (hw' : ∀ i < q, W' i < blockLen a (i + 1)) (h : cls a c q W = cls a c q W') :
    ∀ i < q, W i = W' i := by
  classical
  by_contra hcon
  have hex : ∃ i, i < q ∧ W i ≠ W' i := by
    by_contra hno
    exact hcon (fun i hi => by by_contra hne; exact hno ⟨i, hi, hne⟩)
  obtain ⟨i, hiq, hne, hmin⟩ : ∃ i, i < q ∧ W i ≠ W' i ∧ ∀ k < i, W k = W' k :=
    ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, fun k hk => by
      by_contra hk'
      exact Nat.find_min hex hk ⟨by have := (Nat.find_spec hex).1; omega, hk'⟩⟩
  obtain ⟨y, hy, hycast⟩ := exists_pos_cast ha (cls a c q W)
  obtain ⟨x, hx, hx0⟩ := class_real ha hodd hc hy hycast
  obtain ⟨x', hx', hx0'⟩ := class_real ha hodd hc hy (hycast.trans h)
  obtain ⟨rest1, h1⟩ := wb_prefix a W (show i + 1 ≤ q by omega)
  obtain ⟨rest2, h2⟩ := wb_prefix a W' (show i + 1 ≤ q by omega)
  have hP : wb a W i = wb a W' i := wb_congr a i hmin
  have e1 : wb a W q = wb a W i ++ blockBits (blockLen a (i + 1)) (W i) ++ rest1 := by
    rw [h1]; simp [wb]
  have e2 : wb a W' q = wb a W i ++ blockBits (blockLen a (i + 1)) (W' i) ++ rest2 := by
    rw [h2, hP]; simp [wb]
  rw [e1] at hx
  rw [e2] at hx'
  have hagree := real_agree (A := blockBits (blockLen a (i + 1)) (W i) ++ rest1)
    (B := blockBits (blockLen a (i + 1)) (W' i) ++ rest2) (by simpa using hx) (by simpa using hx')
    (by rw [hx0, hx0']) (wb a W i).length le_rfl
  have b1 := real_block hx
  have b2 := real_block hx'
  rw [← hagree] at b2
  have hj := hw i hiq
  have hj' := hw' i hiq
  rw [blockBits_length hj, applyInv_blockBits hj] at b1
  rw [blockBits_length hj', applyInv_blockBits hj'] at b2
  have hmem : ∀ j, j < blockLen a (i + 1) → 2 ^ (blockLen a (i + 1) - 1 - j) ∈ D (blockLen a (i + 1)) := by
    intro j hj
    simp only [D, Finset.mem_image, Finset.mem_range]
    exact ⟨blockLen a (i + 1) - 1 - j, by omega, rfl⟩
  have := block_unique ha hodd hc (z := x (wb a W i).length) (hmem _ hj) (hmem _ hj')
    ⟨_, b1.symm⟩ ⟨_, b2.symm⟩
  have := Nat.pow_right_injective (le_refl 2) this
  exact hne (by omega)


/-! ## Counting the endpoint classes -/

theorem extW_valid {a q : ℕ} {w : Fin q → ℕ} (hw : IsPosWord a q w) :
    ∀ i < q, extW q w i < blockLen a (i + 1) := by
  intro i hi
  simp only [extW, hi, ↓reduceDIte]
  exact hw ⟨i, hi⟩

theorem endpointClasses_eq {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    (q : ℕ) :
    endpointClasses a c q = (fun w => cls a c q (extW q w)) '' {w | IsPosWord a q w} := by
  ext r
  simp only [endpointClasses, Set.mem_ofPred_eq, Set.mem_image]
  constructor
  · rintro ⟨w, hw, x, hx, hr⟩
    refine ⟨w, hw, ?_⟩
    rw [wordBits_eq_wb] at hx
    exact ((class_char ha hodd hc r).mp ⟨x, hx, hr⟩).symm
  · rintro ⟨w, hw, rfl⟩
    obtain ⟨x, hx, hr⟩ := (class_char ha hodd hc (cls a c q (extW q w))).mpr rfl
    exact ⟨w, hw, x, by rw [wordBits_eq_wb]; exact hx, hr⟩

theorem ncard_posWords (a q : ℕ) :
    {w : Fin q → ℕ | IsPosWord a q w}.ncard = ∏ k : Fin q, blockLen a ((k : ℕ) + 1) := by
  have e : {w : Fin q → ℕ | IsPosWord a q w} ≃ ((k : Fin q) → Fin (blockLen a ((k : ℕ) + 1))) :=
    { toFun := fun w k => ⟨w.1 k, w.2 k⟩
      invFun := fun f => ⟨fun k => (f k).1, fun k => (f k).2⟩
      left_inv := fun w => by ext; rfl
      right_inv := fun f => by ext; rfl }
  rw [← Nat.card_coe_set_eq, Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_pi]
  simp

theorem ncard_classes {a : ℕ} (ha : 3 ≤ a) (hodd : Odd a) {c : ℤ} (hc : c = 1 ∨ c = -1)
    (q : ℕ) : (endpointClasses a c q).ncard = ∏ k : Fin q, blockLen a ((k : ℕ) + 1) := by
  rw [endpointClasses_eq ha hodd hc q, Set.InjOn.ncard_image, ncard_posWords]
  intro w hw w' hw' h
  funext k
  have := cls_inj ha hodd hc (extW_valid hw) (extW_valid hw') h k k.2
  simpa [extW] using this


/-! ## The case `a = 3` -/

theorem fl_ge {a : ℕ} (ha : 3 ≤ a) (q : ℕ) : q ≤ fl a q := by
  induction q with
  | zero => omega
  | succ q ih => have := fl_mono ha q; omega

theorem lg_three_lt_two : lg 3 < 2 := by
  unfold lg
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem blockLen_three (k : ℕ) : blockLen 3 (k + 1) = 1 ∨ blockLen 3 (k + 1) = 2 := by
  have h1 := blockLen_pos (a := 3) le_rfl k
  have h2 := blockLen_le (a := 3) le_rfl k
  have : ⌊lg (3 : ℕ)⌋₊ = 1 := by
    rw [Nat.floor_eq_iff (by have := lg_pos (a := 3) le_rfl; linarith)]
    have := lg_gt_one (a := 3) le_rfl
    have h3 := lg_three_lt_two
    push_cast at *
    constructor <;> linarith
  omega

theorem prod_three (q : ℕ) :
    ∏ k : Fin q, blockLen 3 ((k : ℕ) + 1) = 2 ^ (fl 3 q - q) := by
  rw [Fin.prod_univ_eq_prod_range (fun k => blockLen 3 (k + 1)) q]
  induction q with
  | zero => simp [fl]
  | succ q ih =>
    rw [Finset.prod_range_succ, ih]
    have hq := fl_ge (a := 3) le_rfl q
    have hadd := blockLen_add (a := 3) le_rfl q
    have hb := blockLen_three q
    rcases hb with hb | hb
    · rw [hb]; rw [hb] at hadd
      have : fl 3 (q + 1) - (q + 1) = fl 3 q - q := by omega
      rw [this]; simp
    · rw [hb]; rw [hb] at hadd
      have : fl 3 (q + 1) - (q + 1) = (fl 3 q - q) + 1 := by omega
      rw [this, pow_succ]

theorem density_three (q : ℕ) :
    ((2 ^ (fl 3 q - q) : ℕ) : ℝ) / (3 : ℝ) ^ (q + 2) =
      (2 : ℝ) ^ (-(q : ℝ) - Int.fract ((q : ℝ) * lg (3 : ℕ))) / 9 := by
  have hq := fl_ge (a := 3) le_rfl q
  have hL := rpow_lg (a := 3) le_rfl
  have hfl : Int.fract ((q : ℝ) * lg (3 : ℕ)) = (q : ℝ) * lg (3 : ℕ) - (fl 3 q : ℝ) := by
    rw [Int.fract]
    have h0 : (0 : ℝ) ≤ (q : ℝ) * lg (3 : ℕ) := by have := lg_pos (a := 3) le_rfl; positivity
    rw [← Int.natCast_floor_eq_floor h0]
    rfl
  rw [hfl]
  have e1 : -(q : ℝ) - ((q : ℝ) * lg (3 : ℕ) - (fl 3 q : ℝ)) =
      (((fl 3 q - q : ℕ) : ℝ)) - (q : ℝ) * lg (3 : ℕ) := by
    rw [Nat.cast_sub hq]; ring
  have e2 : (3 : ℝ) ^ q = (2 : ℝ) ^ ((q : ℝ) * lg (3 : ℕ)) := by
    rw [mul_comm, Real.rpow_mul (by norm_num), hL, Real.rpow_natCast]
    norm_num
  rw [e1, Real.rpow_sub (by norm_num), Real.rpow_natCast, ← e2]
  push_cast
  rw [pow_add]
  field_simp
  norm_num


/-! ## The claim -/

theorem claim : statement := by
  intro a c hodd ha hc q
  refine ⟨?_, ?_, ncard_classes ha hodd hc q, ?_, ?_⟩
  · intro w hw n h1 h2
    rw [wordBits_eq_wb] at h2 ⊢
    exact wb_height ha q (extW_valid hw) n h1 h2
  · intro i hi _
    obtain ⟨k, rfl⟩ : ∃ k, i = k + 1 := ⟨i - 1, by omega⟩
    exact blockFacts ha hodd hc k
  · intro hc1 w hw x hx
    subst hc1
    rw [wordBits_eq_wb] at hx ⊢
    have hlen := wb_length ha q (extW_valid hw)
    refine subrecord_of_height ha hodd (by omega) ?_ hx
    intro n h1 h2
    have h := (wb_height ha q (extW_valid hw) n h1 h2).1
    have := pow_lt_of_height ha h
    rwa [List.length_take, Nat.min_eq_left h2] at this
  · intro h3
    subst h3
    rw [ncard_classes ha hodd hc q, prod_three]
    exact ⟨rfl, by exact_mod_cast density_three q⟩

end Collatz.L7952
