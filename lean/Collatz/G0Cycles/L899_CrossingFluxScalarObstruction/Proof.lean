/-
Collatz/G0Cycles/L899_CrossingFluxScalarObstruction/Proof.lean -- proof of
claim L899.

Wiki claim: wiki/theory/g0_cycles/L899_crossing_flux_scalar_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Half-word enumeration: the carries of the length-`n`, weight-`k`
  words are composed bit by bit through L889's `S_cons`,
  `S(0w) = 2 S(w)` and `S(1w) = 3^wt(w) + 2 S(w)` (`svals`), and every
  sum over the words of a fiber of a function of the carry is the
  corresponding sum over that list (`sum_svals`, `sum_half`, through
  `sum_cons`).
* Cells: a residue `x` lies in the `i`-th interval exactly when
  `i = floor(((x+1) 2^s - 1)/D)` (`mem_cell_iff`, with `bd_nat`), that
  index is below `2^s` for `x < D` (`cN_lt`), and the interval has
  `floor((i+1)D/2^s) - floor(iD/2^s)` residues (`card_cell`).
* Overlap form: the product of two laws summed over `P_s` against
  `1/|I|` is the double sum over word pairs of the summed products of
  indicators (`law_eq`, `sum_law_mul`), and the indicator sum over `P_s`
  is `1/|I|` at the common interval of the two residues and `0` when the
  residues lie in different intervals (`sum_parts`).
* Exhaustive evaluation: on the carry lists the overlap becomes the sum
  of `1/|I|` over the matched pairs, listed by size in `ms`
  (`sum_ite_filter`, `sum_flatMap_map`, `Q_formula`, `Qplus_eq`,
  `Qminus_eq`); kernel evaluation of the eight matched-size lists
  (`ms_plus_13` through `ms_minus_17`) gives the occupancy tables of the proof and the exact values of
  `Q_s^±` at `s = 13, 14, 16, 17` (`Qplus_13` through `Qminus_17`).
* Coefficient bounds: with these values `V_14 <= V_13` is a linear
  inequality with negative slope in `theta`, and `V_17 <= V_16` one with
  positive slope, giving the two thresholds (`lower_bound`,
  `upper_bound`), which are incompatible (`no_theta`).
* Actual laws: L889's `S_append` and `S_cons` give
  `S(0u1v) = 2 (6561 S(u) + 2239488 + 2048 S(v))` and
  `S(1u0v) = 3^13 + 4374 S(u) + 4096 S(v)` on the weight-6 and weight-7
  fibers, and since `D` is odd with `2 * 6794285 = D + 3^13`, divisibility
  by `D` is equality of the residues (`dvd_two_mul_sub_iff`,
  `actual_laws`).
* Cell conditions: `3^14 < 2^24` gives `14/24 < log_3(2)` (`lt_logb`);
  the strip's lower end and `D >= 2^23` are numeral comparisons
  (`cell_strip`).
* `claim` composes the conductor value, the two bounds, their
  incompatibility, the actual laws and the cell conditions.
-/
import Collatz.G0Cycles.L899_CrossingFluxScalarObstruction.Statement
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Proof

namespace Collatz.L899

open Finset

lemma D_eq : D = 11994247 := by norm_num [D]

/-! Half-word carry enumeration -/

/-- The carries of the length-`n`, weight-`k` words, composed by `Fin.cons`:
`S(0w) = 2 S(w)` and `S(1w) = 3^wt(w) + 2 S(w)` (L889's `S_cons`). -/
def svals : ℕ → ℕ → List ℕ
  | 0, k => if k = 0 then [0] else []
  | n + 1, 0 => (svals n 0).map (2 * ·)
  | n + 1, k + 1 => (svals n (k + 1)).map (2 * ·) ++ (svals n k).map (3 ^ k + 2 * ·)

lemma sum_cons {M : Type*} [AddCommMonoid M] {n : ℕ} (F : L889.Word (n + 1) → M) :
    ∑ w, F w = ∑ v : L889.Word n, F (Fin.cons false v) +
      ∑ v : L889.Word n, F (Fin.cons true v) := by
  rw [← (Fin.consEquiv fun _ : Fin (n + 1) => Bool).sum_comp, Fintype.sum_prod_type,
    Fintype.sum_bool, add_comm]
  rfl

lemma sum_svals {M : Type*} [AddCommMonoid M] : ∀ (n k : ℕ) (F : ℕ → M),
    (∑ w : L889.Word n, if L889.wt w = k then F (L889.S w) else 0) =
      ((svals n k).map F).sum
  | 0, k, F => by
    rw [Fintype.sum_unique]
    cases k <;> simp [svals, L889.wt, L889.S]
  | n + 1, 0, F => by
    rw [sum_cons]
    simp only [L889.wt_cons, L889.S_cons, Bool.false_eq_true, ite_false, zero_add, ite_true]
    have h1 := sum_svals n 0 (fun s => F (2 * s))
    simp only [svals, List.map_map, Function.comp_def]
    rw [← h1]
    simp
  | n + 1, k + 1, F => by
    rw [sum_cons]
    simp only [L889.wt_cons, L889.S_cons, Bool.false_eq_true, ite_false, zero_add, ite_true]
    have h1 := sum_svals n (k + 1) (fun s => F (2 * s))
    have h2 := sum_svals n k (fun s => F (3 ^ k + 2 * s))
    simp only [svals, List.map_append, List.sum_append, List.map_map, Function.comp_def]
    rw [← h1, ← h2]
    congr 1
    refine sum_congr rfl fun v _ => ?_
    by_cases hv : L889.wt v = k
    · simp [hv, add_comm]
    · have : ¬ 1 + L889.wt v = k + 1 := by omega
      simp [hv, this]

lemma sum_half {M : Type*} [AddCommMonoid M] (n k : ℕ) (F : ℕ → M) :
    ∑ w ∈ L889.half n k, F (L889.S w) = ((svals n k).map F).sum := by
  rw [L889.half, Finset.sum_filter, sum_svals]

/-! Cells -/

/-- The index `floor(((x+1) 2^s - 1)/D)` of the interval containing `x`. -/
def cN (s m : ℕ) : ℕ := ((m + 1) * 2 ^ s - 1) / 11994247

/-- The size `floor((i+1)D/2^s) - floor(iD/2^s)` of the `i`-th interval. -/
def csize (s i : ℕ) : ℕ := (i + 1) * 11994247 / 2 ^ s - i * 11994247 / 2 ^ s

lemma bd_nat (s i : ℕ) : bd s i = ((i * 11994247 / 2 ^ s : ℕ) : ℤ) := by
  rw [bd, D_eq]
  push_cast
  rfl

lemma mem_cell_iff (s i m : ℕ) : ((m : ℕ) : ℤ) ∈ cell s i ↔ i = cN s m := by
  rw [cell, Finset.mem_Ico, bd_nat, bd_nat, cN]
  have hp : 0 < 2 ^ s := Nat.two_pow_pos s
  have e1 : i * 11994247 / 2 ^ s ≤ m ↔ i * 11994247 < (m + 1) * 2 ^ s := by
    rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hp]
  have e2 : m < (i + 1) * 11994247 / 2 ^ s ↔ (m + 1) * 2 ^ s ≤ (i + 1) * 11994247 := by
    rw [← Nat.succ_le_iff, Nat.le_div_iff_mul_le hp]
  have hP : 1 ≤ (m + 1) * 2 ^ s := Nat.one_le_iff_ne_zero.mpr (by positivity)
  generalize (m + 1) * 2 ^ s = P at e1 e2 hP
  norm_cast
  rw [e1, e2]
  constructor
  · rintro ⟨h1, h2⟩
    apply le_antisymm
    · rw [Nat.le_div_iff_mul_le (by norm_num)]
      omega
    · rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul (by norm_num)]
      omega
  · rintro rfl
    constructor <;> omega

lemma cN_lt (s m : ℕ) (hm : m < 11994247) : cN s m < 2 ^ s := by
  rw [cN, Nat.div_lt_iff_lt_mul (by norm_num)]
  have hp : 0 < 2 ^ s := Nat.two_pow_pos s
  have : (m + 1) * 2 ^ s ≤ 11994247 * 2 ^ s := Nat.mul_le_mul_right _ (by omega)
  have : 1 ≤ (m + 1) * 2 ^ s := Nat.one_le_iff_ne_zero.mpr (by positivity)
  rw [mul_comm (2 ^ s)]
  omega

lemma card_cell (s i : ℕ) : (cell s i).card = csize s i := by
  rw [cell, Int.card_Ico, bd_nat, bd_nat, csize]
  have : i * 11994247 / 2 ^ s ≤ (i + 1) * 11994247 / 2 ^ s :=
    Nat.div_le_div_right (by nlinarith)
  omega

/-! The overlap as a sum over word pairs -/

lemma law_eq {n : ℕ} (s : Finset (L889.Word n)) (φ : L889.Word n → ℤ) (I : Finset ℤ) :
    law s φ I = (∑ w ∈ s, if φ w ∈ I then (1 : ℝ) else 0) / s.card := by
  rw [law, Finset.card_filter]
  push_cast
  rfl

lemma sum_law_mul {m n : ℕ} (A : Finset (L889.Word m)) (B : Finset (L889.Word n))
    (φ : L889.Word m → ℤ) (ψ : L889.Word n → ℤ) (P : Finset (Finset ℤ)) :
    ∑ I ∈ P, law A φ I * law B ψ I / I.card =
      (∑ a ∈ A, ∑ b ∈ B, ∑ I ∈ P,
        (if φ a ∈ I then (1 : ℝ) else 0) * (if ψ b ∈ I then (1 : ℝ) else 0) / I.card) /
        (A.card * B.card) := by
  calc ∑ I ∈ P, law A φ I * law B ψ I / I.card
      = ∑ I ∈ P, ∑ a ∈ A, ∑ b ∈ B,
          (if φ a ∈ I then (1 : ℝ) else 0) * (if ψ b ∈ I then (1 : ℝ) else 0) / I.card /
            (A.card * B.card) := by
        refine sum_congr rfl fun I _ => ?_
        simp only [law_eq, Finset.sum_div, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine sum_congr rfl fun a _ => ?_
        refine sum_congr rfl fun b _ => ?_
        ring
    _ = _ := by
        rw [Finset.sum_div, Finset.sum_comm]
        refine sum_congr rfl fun a _ => ?_
        rw [Finset.sum_div, Finset.sum_comm]
        refine sum_congr rfl fun b _ => ?_
        rw [Finset.sum_div]

lemma sum_parts (s m m' : ℕ) (hm : m < 11994247) :
    ∑ I ∈ parts s, (if ((m : ℕ) : ℤ) ∈ I then (1 : ℝ) else 0) *
        (if ((m' : ℕ) : ℤ) ∈ I then 1 else 0) / I.card =
      if cN s m = cN s m' then 1 / (csize s (cN s m) : ℝ) else 0 := by
  rw [Finset.sum_eq_single (cell s (cN s m))]
  · simp only [mem_cell_iff, card_cell]
    by_cases h : cN s m = cN s m'
    · simp [h]
    · simp [h]
  · intro I hI hne
    rw [parts, Finset.mem_filter, Finset.mem_image] at hI
    obtain ⟨⟨j, -, rfl⟩, -⟩ := hI
    have : ¬ ((m : ℕ) : ℤ) ∈ cell s j := by
      rw [mem_cell_iff]
      rintro rfl
      exact hne rfl
    simp [this]
  · intro hnot
    exfalso
    apply hnot
    rw [parts, Finset.mem_filter, Finset.mem_image]
    exact ⟨⟨cN s m, Finset.mem_range.mpr (cN_lt s m hm), rfl⟩,
      ⟨(m : ℤ), (mem_cell_iff s _ m).mpr rfl⟩⟩

/-! Residues on the carry lists -/

/-- The `f_+` residue as a function of the carry. -/
def xP (t : ℕ) : ℕ := (6561 * t + 2239488) % 11994247

/-- The `f_-` residue as a function of the carry. -/
def xM (t : ℕ) : ℕ := (2187 * t + 6794285) % 11994247

/-- The `g` residue as a function of the carry. -/
def yG (t : ℕ) : ℕ := (11994247 - 2048 * t % 11994247) % 11994247

lemma fPlusRes_eq (u : L889.Word 10) : fPlusRes u = ((xP (L889.S u) : ℕ) : ℤ) := by
  rw [fPlusRes, xP, D_eq]
  push_cast
  rfl

lemma fMinusRes_eq (u : L889.Word 10) : fMinusRes u = ((xM (L889.S u) : ℕ) : ℤ) := by
  rw [fMinusRes, xM, D_eq]
  push_cast
  rfl

lemma gRes_eq (v : L889.Word 12) : gRes v = ((yG (L889.S v) : ℕ) : ℤ) := by
  rw [gRes, yG, D_eq]
  generalize L889.S v = t
  omega

/-- The cells of the `g` residues of the length-12, weight-7 carries. -/
def rc (s : ℕ) : List ℕ := (svals 12 7).map fun r => cN s (yG r)

/-- The sizes of the common intervals of the matched pairs, one entry per
pair of carries whose residues share an interval of `P_s`. -/
def ms (s : ℕ) (x : ℕ → ℕ) : List ℕ :=
  (svals 10 6).flatMap fun t =>
    ((rc s).filter fun c => cN s (x t) = c).map fun _ => csize s (cN s (x t))

lemma sum_ite_filter (l : List ℕ) (f : ℕ → ℕ) (a : ℕ) (c : ℝ) :
    (l.map fun r => if a = f r then c else 0).sum =
      (((l.map f).filter fun c' => a = c').map fun _ => c).sum := by
  induction l with
  | nil => simp
  | cons r l ih =>
    simp only [List.map_cons, List.sum_cons, List.filter_cons, ih]
    by_cases h : a = f r <;> simp [h]

lemma sum_flatMap_map (l : List ℕ) (G : ℕ → List ℕ) (h : ℕ → ℝ) :
    ((l.flatMap G).map h).sum = (l.map fun t => ((G t).map h).sum).sum := by
  induction l with
  | nil => simp
  | cons t l ih => simp [List.flatMap_cons, ih]

lemma Q_formula (x : ℕ → ℕ) (φ : L889.Word 10 → ℤ)
    (hφ : ∀ u, φ u = ((x (L889.S u) : ℕ) : ℤ)) (hx : ∀ t, x t < 11994247) (s : ℕ) :
    (D : ℝ) * ∑ I ∈ parts s, law (L889.half 10 6) φ I * g I / I.card =
      11994247 / (210 * 792) * ((ms s x).map fun n : ℕ => 1 / (n : ℝ)).sum := by
  unfold g
  rw [sum_law_mul, L889.card_half, L889.card_half,
    show Nat.choose 10 6 = 210 by decide, show Nat.choose 12 7 = 792 by decide, D_eq]
  simp only [hφ, gRes_eq, sum_parts s _ _ (hx _)]
  have key : ∀ t, (∑ b ∈ L889.half 12 7,
      if cN s (x t) = cN s (yG (L889.S b)) then 1 / (csize s (cN s (x t)) : ℝ) else 0) =
      ((((rc s).filter fun c => cN s (x t) = c).map fun _ => csize s (cN s (x t))).map
        fun n : ℕ => 1 / (n : ℝ)).sum := by
    intro t
    rw [sum_half 12 7 (fun r =>
      if cN s (x t) = cN s (yG r) then 1 / (csize s (cN s (x t)) : ℝ) else 0),
      sum_ite_filter, rc, List.map_map]
    rfl
  rw [sum_half 10 6 (fun t => ∑ b ∈ L889.half 12 7,
    if cN s (x t) = cN s (yG (L889.S b)) then 1 / (csize s (cN s (x t)) : ℝ) else 0)]
  simp only [key]
  rw [ms, sum_flatMap_map]
  push_cast
  ring

/-! Exhaustive evaluation -/

lemma ms_plus_13 : ms 13 xP =
    [1464, 1464, 1464, 1464, 1464, 1464, 1464, 1464, 1465, 1464, 1464, 1465, 1464, 1464,
      1464, 1464, 1464, 1464, 1464, 1464, 1465] := by
  decide +kernel

lemma ms_minus_13 : ms 13 xM =
    [1464, 1464, 1464, 1464, 1464, 1464, 1465, 1464, 1464, 1465, 1464, 1465, 1464, 1464,
      1464, 1465, 1464, 1465, 1464, 1464] := by
  decide +kernel

lemma ms_plus_14 : ms 14 xP =
    [732, 732, 732, 732, 732, 732, 732, 732, 732, 732, 732, 732, 732, 733] := by
  decide +kernel

lemma ms_minus_14 : ms 14 xM =
    [732, 732, 732, 732, 732, 732, 733, 732, 732, 732, 732, 732, 732, 732] := by
  decide +kernel

lemma ms_plus_16 : ms 16 xP =
    [183, 183, 183, 183] := by
  decide +kernel

lemma ms_minus_16 : ms 16 xM =
    [183, 183, 183, 183, 183, 183, 183] := by
  decide +kernel

lemma ms_plus_17 : ms 17 xP =
    [91, 91, 91] := by
  decide +kernel

lemma ms_minus_17 : ms 17 xM =
    [91, 92, 91, 92] := by
  decide +kernel

lemma Qplus_eq (s : ℕ) :
    Qplus s = 11994247 / (210 * 792) * ((ms s xP).map fun n : ℕ => 1 / (n : ℝ)).sum := by
  unfold Qplus fPlus
  exact Q_formula xP fPlusRes fPlusRes_eq (fun t => Nat.mod_lt _ (by norm_num)) s

lemma Qminus_eq (s : ℕ) :
    Qminus s = 11994247 / (210 * 792) * ((ms s xM).map fun n : ℕ => 1 / (n : ℝ)).sum := by
  unfold Qminus fMinus
  exact Q_formula xM fMinusRes fMinusRes_eq (fun t => Nat.mod_lt _ (by norm_num)) s

lemma Qplus_13 : Qplus 13 = 336035543 / 324878400 := by
  rw [Qplus_eq, ms_plus_13]
  norm_num

lemma Qminus_13 : Qminus 13 = 6095437 / 6188160 := by
  rw [Qminus_eq, ms_minus_13]
  norm_num

lemma Qplus_14 : Qplus 14 = 2017589647 / 1462950720 := by
  rw [Qplus_eq, ms_plus_14]
  norm_num

lemma Qminus_14 : Qminus 14 = 2017589647 / 1462950720 := by
  rw [Qminus_eq, ms_minus_14]
  norm_num

lemma Qplus_16 : Qplus 16 = 196627 / 124740 := by
  rw [Qplus_eq, ms_plus_16]
  norm_num

lemma Qminus_16 : Qminus 16 = 196627 / 71280 := by
  rw [Qminus_eq, ms_minus_16]
  norm_num

lemma Qplus_17 : Qplus 17 = 11994247 / 5045040 := by
  rw [Qplus_eq, ms_plus_17]
  norm_num

lemma Qminus_17 : Qminus 17 = 31810829 / 10090080 := by
  rw [Qminus_eq, ms_minus_17]
  norm_num

/-! Coefficient bounds -/

lemma lower_bound (θ : ℝ) (h : V θ 14 ≤ V θ 13) : (8591495 / 1075311 : ℝ) ≤ θ := by
  rw [V, V, Qplus_13, Qminus_13, Qplus_14, Qminus_14] at h
  linarith

lemma upper_bound (θ : ℝ) (h : V θ 17 ≤ V θ 16) : θ ≤ -4187 / 4323 := by
  rw [V, V, Qplus_16, Qminus_16, Qplus_17, Qminus_17] at h
  linarith

lemma no_theta : ¬ ∃ θ : ℝ, V θ 14 ≤ V θ 13 ∧ V θ 17 ≤ V θ 16 := by
  rintro ⟨θ, h1, h2⟩
  have := lower_bound θ h1
  have := upper_bound θ h2
  linarith

/-! Actual laws -/

lemma dvd_two_mul_sub_iff (X Y : ℤ) :
    (11994247 : ℤ) ∣ 2 * (X - Y) ↔ X % 11994247 = Y % 11994247 := by
  have hcop : IsCoprime (11994247 : ℤ) 2 := by
    rw [Int.isCoprime_iff_gcd_eq_one]
    rfl
  change _ ↔ Int.ModEq 11994247 X Y
  rw [Int.modEq_iff_dvd]
  constructor
  · intro h
    exact dvd_sub_comm.mp (hcop.dvd_of_dvd_mul_left h)
  · intro h
    exact Dvd.dvd.mul_left (dvd_sub_comm.mp h) 2

lemma actual_laws : actualLaws := by
  intro u hu v hv
  have hu' : L889.wt u = 6 := (Finset.mem_filter.mp hu).2
  have hv' : L889.wt v = 7 := (Finset.mem_filter.mp hv).2
  have e1 : L889.S (zeroOne u v) =
      3 ^ L889.wt (Fin.cons true v : L889.Word 13) * L889.S (Fin.cons false u : L889.Word 11) +
        2 ^ 11 * L889.S (Fin.cons true v : L889.Word 13) := L889.S_append _ _
  have e2 : L889.S (oneZero u v) =
      3 ^ L889.wt (Fin.cons false v : L889.Word 13) * L889.S (Fin.cons true u : L889.Word 11) +
        2 ^ 11 * L889.S (Fin.cons false v : L889.Word 13) := L889.S_append _ _
  simp only [L889.wt_cons, L889.S_cons, hu', hv', Bool.false_eq_true, ite_true, ite_false,
    zero_add] at e1 e2
  rw [fPlusRes, fMinusRes, gRes, D_eq, e1, e2]
  push_cast
  constructor
  · rw [show (6561 : ℤ) * (2 * (L889.S u : ℤ)) + 2048 * (2187 + 2 * (L889.S v : ℤ)) =
      2 * ((6561 * (L889.S u : ℤ) + 2239488) - (-2048 * (L889.S v : ℤ))) by ring]
    exact dvd_two_mul_sub_iff _ _
  · rw [← dvd_add_self_right,
      show (2187 : ℤ) * (729 + 2 * (L889.S u : ℤ)) + 2048 * (2 * (L889.S v : ℤ)) +
        11994247 = 2 * ((2187 * (L889.S u : ℤ) + 6794285) - (-2048 * (L889.S v : ℤ))) by ring]
    exact dvd_two_mul_sub_iff _ _

/-! The strip and the deep conductor -/

lemma lt_logb {K A : ℕ} (hA : 0 < A) (h : 3 ^ K < 2 ^ A) :
    (K : ℝ) / A < Real.logb 3 2 := by
  rw [Real.logb, div_lt_div_iff₀ (by exact_mod_cast hA) (Real.log_pos (by norm_num))]
  have h' : ((3 : ℝ) ^ K) < 2 ^ A := by exact_mod_cast h
  have := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at this
  linarith

lemma cell_strip : cellStrip := by
  refine ⟨by norm_num, ?_, by rw [D_eq]; norm_num⟩
  exact_mod_cast lt_logb (K := 14) (A := 24) (by norm_num) (by norm_num)

theorem claim : statement :=
  ⟨D_eq, lower_bound, upper_bound, no_theta, actual_laws, cell_strip⟩

end Collatz.L899
