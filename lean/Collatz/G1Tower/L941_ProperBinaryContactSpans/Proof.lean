/-
Collatz/G1Tower/L941_ProperBinaryContactSpans/Proof.lean -- proof of
claim L941.

Wiki claim: wiki/theory/g1_tower/L941_proper_binary_contact_spans (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Explicit rows: `P` and `Q` are rewritten through geometric sums, and
  the Bezout-type identities `id1`, `id3` give the integral row `R_1`
  with `P B_1 - Q A_1 = alpha^e z^M (z - alpha)` (`exists_R1`),
  with coefficient bounds by the monotone majorant calculus `SB`
  (heights at most `H_*`); `contact_iff` and `QH_dvd` give full contact
  `M` for the rows.
* The kernel `K` is identified with the range of an injective linear
  map `Theta` on polynomial pairs of bounded degree, so
  `dim K = 2L - M + 2` (`finrank_range_Theta`); the identity
  `z^M E_R = P B - Q A` and `deg E_R <= delta + 1` are read off the
  contact divisibility (`Epoly_of_eq`).
* The rows `(P, Q)` and `R_1` have the nonzero determinant
  `alpha^e z^M (z - alpha)`, so any space containing them has formal
  rank two and evaluated rank two away from `0` and `alpha`
  (`finrank_two_of_det`, `pair_mul_mem_span`).
* The hyperplane `E_R(alpha) = 0` (`part1`): `C` is an integer coprime
  to `2` (`Cz_exists`, `Cconst_eq`), the evaluations of `P`, `Q` at
  `alpha` (`eval_P_Q`) turn `E_R(alpha)` into an integer-scale quantity
  (`E_eval_zero`), and the price inequality forces it to vanish on every
  integral row of height at most `T`, so `S_T` lies in the hyperplane.
  Conversely the shifts `z^j R` of integral rows (`gen_shift`, with
  `exists_RE`) generate it, giving `dim S_T = 2L - M + 1`. Spaces
  between `S_H` and `S_(F H)` inherit all conclusions.
* The logarithmic family (`family`): the floor and ceiling calibration
  of `Mfam`, `L0fam`, `hfam` (`Mfam_spec`, `L0fam_spec`), the growth
  estimates turning the `o`/`O` hypotheses into the admissibility and
  price inequalities for large `n`, the prescribed point `qfam`
  (`qfam_bounds`), the bounded comparison `PQ_ratio`, and the signed
  separation from the determinant at `qfam`.
* The windows (`windows1`, `windows2`): `Mfam m - 1 < 2^m` gives the
  disjointness, and the word `w x = transBit (hfam (log2 x)) (x - 2^(log2 x))`
  realises every late window.
-/
import Collatz.G1Tower.L941_ProperBinaryContactSpans.Statement

open Polynomial Filter Asymptotics

namespace Collatz.L941

noncomputable section

section Generic
variable {R : Type*} [CommRing R]

def Pg (R : Type*) [CommRing R] (h : ℕ) : R[X] :=
  ∑ j ∈ Finset.range (2 * h + 1), C ((min (2 ^ j) (2 ^ h) : ℕ) : R) * X ^ j
def Qg (R : Type*) [CommRing R] (h : ℕ) : R[X] := 1 - C ((2 : R) ^ h) * X ^ (2 * h + 1)
def G2 (R : Type*) [CommRing R] (h : ℕ) : R[X] := ∑ j ∈ Finset.range h, (C (2:R) * X) ^ j
def G1 (R : Type*) [CommRing R] (h : ℕ) : R[X] := ∑ j ∈ Finset.range h, X ^ j

lemma two_pow_C (h : ℕ) : (C (2:R) * X) ^ h = C ((2:R) ^ h) * X ^ h := by
  rw [mul_pow, ← C_pow]

lemma Pg_decomp (h : ℕ) :
    Pg R h = G2 R h + C ((2:R)^h) * X^h + C ((2:R)^h) * X^(h+1) * G1 R h := by
  unfold Pg G2 G1
  rw [show 2 * h + 1 = (h + 1) + h by ring, Finset.sum_range_add, Finset.sum_range_succ,
    Finset.mul_sum]
  have e1 : ∀ j ∈ Finset.range h, C ((min (2 ^ j) (2 ^ h) : ℕ) : R) * X ^ j
      = (C (2:R) * X) ^ j := by
    intro j hj
    rw [Finset.mem_range] at hj
    rw [min_eq_left (Nat.pow_le_pow_right (by norm_num) hj.le), two_pow_C]
    push_cast; rfl
  have e2 : ∀ x ∈ Finset.range h, C ((min (2 ^ (h + 1 + x)) (2 ^ h) : ℕ) : R) * X ^ (h + 1 + x)
      = C ((2:R)^h) * X^(h+1) * X^x := by
    intro x _
    rw [min_eq_right (Nat.pow_le_pow_right (by norm_num) (by omega)), pow_add]
    push_cast; ring
  rw [Finset.sum_congr rfl e1, Finset.sum_congr rfl e2, min_self]
  push_cast
  ring

lemma G2_rel (h : ℕ) : (C (2:R) * X - 1) * G2 R h = C ((2:R) ^ h) * X ^ h - 1 := by
  rw [G2, mul_geom_sum, two_pow_C]

lemma G1_rel (h : ℕ) : (X - 1) * G1 R h = X ^ h - 1 := by
  rw [G1, mul_geom_sum]

lemma P_rel (h : ℕ) : (1 - X) * Pg R h = Qg R h + X * G2 R h := by
  have hPd := Pg_decomp (R := R) h
  have hG1 := G1_rel (R := R) h
  have hG2 := G2_rel (R := R) h
  unfold Qg
  have h2 : (C (2:R) : R[X]) = 2 := map_ofNat C 2
  linear_combination (1 - X) * hPd - C ((2:R)^h) * X^(h+1) * hG1 - hG2 + X * G2 R h * h2

def B0 (R : Type*) [CommRing R] (h : ℕ) : R[X] :=
  (1 - X) * (1 - C (2:R) * X) * (1 + C ((2:R)^h) * X ^ h)
def A0 (R : Type*) [CommRing R] (h : ℕ) : R[X] :=
  (1 - C (2:R) * X) * (1 + C ((2:R)^h) * X ^ h) + C ((2:R)^h)

lemma core (h : ℕ) : Pg R h * B0 R h - Qg R h * A0 R h = X - C ((2:R)^h) := by
  have hPr := P_rel (R := R) h
  have hG2 := G2_rel (R := R) h
  unfold Qg at hPr ⊢
  unfold B0 A0
  linear_combination (1 - C (2:R) * X) * (1 + C ((2:R)^h) * X^h) * hPr
    - X * (1 + C ((2:R)^h) * X^h) * hG2

def Sg (R : Type*) [CommRing R] (h n : ℕ) : R[X] :=
  ∑ m ∈ Finset.range n, C (((2:R)^h) ^ m) * X ^ (m * (2 * h + 1))

lemma S_rel (h n : ℕ) :
    Qg R h * Sg R h n = 1 - C (((2:R)^h) ^ n) * X ^ (n * (2 * h + 1)) := by
  induction n with
  | zero => simp [Sg]
  | succ n ih =>
    rw [Sg, Finset.sum_range_succ, ← Sg, mul_add, ih, pow_succ, C_mul, add_mul, one_mul,
      pow_add]
    unfold Qg
    ring

/-- rows for the generic cases -/
def B1 (R : Type*) [CommRing R] (h k r : ℕ) : R[X] := C (((2:R)^h) ^ k) * X ^ r * B0 R h
def A1 (R : Type*) [CommRing R] (h k r n : ℕ) : R[X] :=
  C (((2:R)^h) ^ k) * X ^ r * (A0 R h + (X - C ((2:R)^h)) * Sg R h n)

lemma id1 (h k r n : ℕ) :
    Pg R h * B1 R h k r - Qg R h * A1 R h k r n
      = C (((2:R)^h) ^ (k + n)) * X ^ (n * (2 * h + 1) + r) * (X - C ((2:R)^h)) := by
  have hc := core (R := R) h
  have hS := S_rel (R := R) h n
  unfold B1 A1
  rw [pow_add, C_mul, pow_add]
  linear_combination C (((2:R)^h) ^ k) * X ^ r * hc
    - C (((2:R)^h) ^ k) * X ^ r * (X - C ((2:R)^h)) * hS

/-- rows for the case `M = 4h+1`, written with `h = k + 1`. -/
def D3 (R : Type*) [CommRing R] (k : ℕ) : R[X] :=
  (- C (3:R) + C (2:R) * X) + C ((2:R)^(k+1)) * (X ^ k * (1 - C (3:R) * X + C (2:R) * X ^ 2))
def B3 (R : Type*) [CommRing R] (k : ℕ) : R[X] :=
  C ((2:R)^(k+1)) * X ^ (2 * (k+1)) - C (3:R) + C (2:R) * X
    + C ((2:R)^(k+1)) * (X ^ k * (1 - C (3:R) * X + C (2:R) * X ^ 2))
def A3 (R : Type*) [CommRing R] (k : ℕ) : R[X] :=
  C ((2:R)^(k+1)) * (X ^ (2 * (k+1)) * A0 R (k+1))
    + C ((2:R)^(k+1)) * (X ^ (2 * (k+1)) * X - C ((2:R)^(k+1)) * X ^ (2 * (k+1)))
    + Pg R (k+1) * D3 R k

lemma B3_eq (k : ℕ) :
    B3 R k = C ((2:R)^(k+1)) * X ^ (2 * (k+1)) * B0 R (k+1) + Qg R (k+1) * D3 R k := by
  unfold B3 B0 Qg D3
  have h3 : C (3:R) = 1 + C (2:R) := by rw [← C_1, ← C_add]; norm_num
  rw [h3]
  ring

lemma id3 (k : ℕ) :
    Pg R (k+1) * B3 R k - Qg R (k+1) * A3 R k
      = C (((2:R)^(k+1)) ^ 2) * X ^ (4 * (k+1) + 1) * (X - C ((2:R)^(k+1))) := by
  have hc := core (R := R) (k+1)
  have hB := B3_eq (R := R) k
  rw [hB]
  unfold A3
  rw [pow_two, C_mul]
  unfold Qg at hc ⊢
  linear_combination C ((2:R)^(k+1)) * X ^ (2 * (k+1)) * hc

end Generic

/-! ## the real specialisations -/

lemma Ppoly_eq (h : ℕ) : Ppoly h = Pg ℝ h := rfl
lemma Qpoly_eq (h : ℕ) : Qpoly h = Qg ℝ h := rfl

lemma C2R : (C (2:ℝ) : ℝ[X]) = 2 := map_ofNat C 2
lemma C3R : (C (3:ℝ) : ℝ[X]) = 3 := map_ofNat C 3

lemma map_Pg (h : ℕ) : (Pg ℤ h).map (Int.castRingHom ℝ) = Pg ℝ h := by
  unfold Pg
  rw [Polynomial.map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Polynomial.map_mul, map_C, Polynomial.map_pow, map_X]
  simp
lemma map_Qg (h : ℕ) : (Qg ℤ h).map (Int.castRingHom ℝ) = Qg ℝ h := by
  simp [Qg, C2R]
lemma map_B1 (h k r : ℕ) : (B1 ℤ h k r).map (Int.castRingHom ℝ) = B1 ℝ h k r := by
  simp [B1, B0, C2R]
lemma map_A1 (h k r n : ℕ) : (A1 ℤ h k r n).map (Int.castRingHom ℝ) = A1 ℝ h k r n := by
  simp [A1, A0, Sg, Polynomial.map_sum, C2R]
lemma map_B3 (k : ℕ) : (B3 ℤ k).map (Int.castRingHom ℝ) = B3 ℝ k := by
  simp [B3, C2R, C3R]
lemma map_A3 (k : ℕ) : (A3 ℤ k).map (Int.castRingHom ℝ) = A3 ℝ k := by
  have := map_Pg (k+1)
  simp [A3, A0, D3, this, C2R, C3R]

/-! ## the sequence `c` -/

lemma cseq_lt (h : ℕ) : ∀ j, j ≤ 2 * h → cseq h j = min (2 ^ j) (2 ^ h) := by
  intro j
  induction j with
  | zero => intro _; simp [cseq, Nat.one_le_two_pow]
  | succ j ih =>
    intro hj
    rw [cseq, ih (by omega), transBit, Nat.mod_eq_of_lt (by omega)]
    by_cases hjh : j < h
    · rw [min_eq_left (Nat.pow_le_pow_right (by norm_num) hjh.le),
        min_eq_left (Nat.pow_le_pow_right (by norm_num) hjh)]
      simp [hjh, pow_succ]
    · rw [min_eq_right (Nat.pow_le_pow_right (by norm_num) (by omega)),
        min_eq_right (Nat.pow_le_pow_right (by norm_num) (by omega))]
      simp [hjh]

lemma cseq_add (h : ℕ) : ∀ i, cseq h (i + (2 * h + 1)) = 2 ^ h * cseq h i := by
  intro i
  induction i with
  | zero =>
    rw [zero_add]
    show cseq h (2 * h) * (if transBit h (2 * h) then 2 else 1) = 2 ^ h * cseq h 0
    rw [cseq_lt h (2 * h) le_rfl, transBit, Nat.mod_eq_of_lt (by omega),
      min_eq_right (Nat.pow_le_pow_right (by norm_num) (by omega))]
    have : ¬ (2 * h < h) := by omega
    simp [cseq, this]
  | succ i ih =>
    rw [show i + 1 + (2 * h + 1) = (i + (2 * h + 1)) + 1 by ring]
    show cseq h (i + (2 * h + 1)) * (if transBit h (i + (2 * h + 1)) then 2 else 1)
      = 2 ^ h * (cseq h i * (if transBit h i then 2 else 1))
    rw [ih, transBit, transBit, Nat.add_mod_right]
    ring

lemma coeff_Hpoly (h M i : ℕ) :
    (Hpoly h M).coeff i = if i < M then (cseq h i : ℝ) else 0 := by
  simp only [Hpoly, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

lemma coeff_Ppoly (h i : ℕ) :
    (Ppoly h).coeff i = if i < 2 * h + 1 then ((min (2 ^ i) (2 ^ h) : ℕ) : ℝ) else 0 := by
  simp only [Ppoly, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp

lemma QH_dvd (h M : ℕ) (_hM : 2 * h + 1 ≤ M) : X ^ M ∣ Qpoly h * Hpoly h M - Ppoly h := by
  rw [X_pow_dvd_iff]
  intro d hd
  have e : Qpoly h * Hpoly h M = Hpoly h M - C ((2:ℝ)^h) * (X ^ (2 * h + 1) * Hpoly h M) := by
    unfold Qpoly; ring
  rw [coeff_sub, e, coeff_sub, coeff_C_mul, coeff_X_pow_mul', coeff_Hpoly, coeff_Ppoly,
    if_pos hd]
  by_cases hdp : d < 2 * h + 1
  · rw [if_neg (by omega), if_pos hdp, cseq_lt h d (by omega)]
    simp
  · rw [if_pos (by omega), if_neg hdp, coeff_Hpoly, if_pos (by omega)]
    obtain ⟨i, rfl⟩ : ∃ i, d = i + (2 * h + 1) := ⟨d - (2 * h + 1), by omega⟩
    rw [cseq_add, Nat.add_sub_cancel]
    push_cast; ring

lemma isCoprime_X_Q (h : ℕ) : IsCoprime (X : ℝ[X]) (Qpoly h) :=
  ⟨C ((2:ℝ)^h) * X ^ (2 * h), 1, by unfold Qpoly; ring⟩

lemma contact_iff (h M : ℕ) (hM : 2 * h + 1 ≤ M) (R : ℝ[X] × ℝ[X]) :
    Contact h M R ↔ X ^ M ∣ Ppoly h * R.2 - Qpoly h * R.1 := by
  have key : Qpoly h * (R.2 * Hpoly h M - R.1)
      = R.2 * (Qpoly h * Hpoly h M - Ppoly h) + (Ppoly h * R.2 - Qpoly h * R.1) := by ring
  have hQH := QH_dvd h M hM
  unfold Contact
  constructor
  · intro hc
    have h1 : X ^ M ∣ Qpoly h * (R.2 * Hpoly h M - R.1) := dvd_mul_of_dvd_right hc _
    rw [key] at h1
    exact (dvd_add_right (dvd_mul_of_dvd_right hQH _)).mp h1
  · intro hc
    have h1 : X ^ M ∣ Qpoly h * (R.2 * Hpoly h M - R.1) := by
      rw [key]; exact dvd_add (dvd_mul_of_dvd_right hQH _) hc
    exact ((isCoprime_X_Q h).pow_left).dvd_of_dvd_mul_left h1

/-! ## coefficient bounds -/

def SB (f : ℝ[X]) (b : ℝ) : Prop := ∀ i, |f.coeff i| ≤ b

namespace SB
lemma nonneg {f : ℝ[X]} {b : ℝ} (hf : SB f b) : 0 ≤ b := (abs_nonneg _).trans (hf 0)
lemma mono {f : ℝ[X]} {a b : ℝ} (hf : SB f a) (hab : a ≤ b) : SB f b := fun i => (hf i).trans hab
lemma add {f g : ℝ[X]} {a b : ℝ} (hf : SB f a) (hg : SB g b) : SB (f + g) (a + b) := fun i => by
  rw [coeff_add]; exact (abs_add_le _ _).trans (add_le_add (hf i) (hg i))
lemma neg {f : ℝ[X]} {a : ℝ} (hf : SB f a) : SB (-f) a := fun i => by
  rw [coeff_neg, abs_neg]; exact hf i
lemma sub {f g : ℝ[X]} {a b : ℝ} (hf : SB f a) (hg : SB g b) : SB (f - g) (a + b) := by
  rw [sub_eq_add_neg]; exact hf.add hg.neg
lemma C_mul {f : ℝ[X]} {b c : ℝ} (hc : 0 ≤ c) (hf : SB f b) : SB (C c * f) (c * b) := fun i => by
  rw [coeff_C_mul, abs_mul, abs_of_nonneg hc]; exact mul_le_mul_of_nonneg_left (hf i) hc
lemma X_pow_mul {f : ℝ[X]} {b : ℝ} (k : ℕ) (hf : SB f b) : SB (X ^ k * f) b := fun i => by
  rw [coeff_X_pow_mul']
  split_ifs
  · exact hf _
  · simpa using hf.nonneg
lemma X_mul {f : ℝ[X]} {b : ℝ} (hf : SB f b) : SB (X * f) b := by
  simpa using hf.X_pow_mul 1
lemma sum {ι : Type*} (s : Finset ι) (f : ι → ℝ[X]) (b : ι → ℝ) (h : ∀ j ∈ s, SB (f j) (b j)) :
    SB (∑ j ∈ s, f j) (∑ j ∈ s, b j) := fun i => by
  rw [finsetSum_coeff]
  exact (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j hj => h j hj i)
end SB

lemma SB_one : SB 1 1 := fun i => by rw [coeff_one]; split_ifs <;> simp
lemma SB_X_pow (k : ℕ) : SB (X ^ k) 1 := fun i => by rw [coeff_X_pow]; split_ifs <;> simp
lemma SB_X : SB X 1 := by simpa using SB_X_pow 1
lemma SB_C' {c : ℝ} (hc : 0 ≤ c) : SB (C c) c := fun i => by
  rw [coeff_C]; split_ifs
  · rw [abs_of_nonneg hc]
  · simpa using hc

lemma geom_le (a : ℝ) (ha : 2 ≤ a) (n : ℕ) : ∑ m ∈ Finset.range n, a ^ m ≤ a ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ]
    have : 0 ≤ a ^ n := pow_nonneg (by linarith) n
    nlinarith

lemma geom_le2 (a : ℝ) (ha : 2 ≤ a) (n : ℕ) : a * ∑ m ∈ Finset.range n, a ^ m ≤ 2 * a ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ, mul_add]
    have : 0 ≤ a ^ n := pow_nonneg (by linarith) n
    nlinarith

lemma SB_S (h n : ℕ) (h1 : 1 ≤ h) : SB (Sg ℝ h n) (((2:ℝ)^h) ^ n) := by
  have ha : (2:ℝ) ≤ 2 ^ h := by simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h1
  unfold Sg
  have := SB.sum (Finset.range n) (fun m => C (((2:ℝ)^h) ^ m) * X ^ (m * (2 * h + 1)))
    (fun m => ((2:ℝ)^h) ^ m * 1) (fun m _ => SB.C_mul (by positivity) (SB_X_pow _))
  refine this.mono ?_
  simp only [mul_one]
  exact geom_le _ ha n

lemma Ppoly_coeff_le (h i : ℕ) : |(Ppoly h).coeff i| ≤ (2:ℝ)^h := by
  rw [coeff_Ppoly]
  split_ifs
  · rw [abs_of_nonneg (by positivity)]
    exact_mod_cast min_le_right _ _
  · simp

lemma SB_P_mul (h : ℕ) {f : ℝ[X]} {b : ℝ} (hf : SB f b) :
    SB (Pg ℝ h * f) ((2 * h + 1) * (2:ℝ)^h * b) := by
  have e : Pg ℝ h * f = ∑ j ∈ Finset.range (2 * h + 1),
      C ((min (2 ^ j) (2 ^ h) : ℕ) : ℝ) * (X ^ j * f) := by
    unfold Pg; rw [Finset.sum_mul]; refine Finset.sum_congr rfl fun j _ => by ring
  rw [e]
  refine (SB.sum _ _ (fun _ => (2:ℝ)^h * b) fun j _ => ?_).mono ?_
  · refine (SB.C_mul (by positivity) (hf.X_pow_mul j)).mono ?_
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast min_le_right _ _) hf.nonneg
  · simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    push_cast; ring_nf; rfl

lemma A0_exp (h : ℕ) : A0 ℝ h = 1 + C ((2:ℝ)^h) * X ^ h - C 2 * X
    - C 2 * (C ((2:ℝ)^h) * X ^ (h + 1)) + C ((2:ℝ)^h) * 1 := by
  unfold A0; ring

lemma B0_exp (h : ℕ) : B0 ℝ h = 1 - X - C 2 * X + C 2 * X ^ 2 + C ((2:ℝ)^h) * X ^ h
    - C ((2:ℝ)^h) * X ^ (h + 1) - C 2 * (C ((2:ℝ)^h) * X ^ (h + 1))
    + C 2 * (C ((2:ℝ)^h) * X ^ (h + 2)) := by
  unfold B0; ring

lemma natDegree_B1_le (h k r : ℕ) : (B1 ℝ h k r).natDegree ≤ r + h + 2 := by
  unfold B1 B0
  compute_degree
  all_goals omega

lemma natDegree_B3_le (k : ℕ) : (B3 ℝ k).natDegree ≤ 2 * (k + 1) := by
  unfold B3
  compute_degree
  all_goals omega

lemma B1_exp (h k r : ℕ) : B1 ℝ h k r = C (((2:ℝ)^h)^k) * (X ^ r * (1 - X - C 2 * X + C 2 * X ^ 2
    + C ((2:ℝ)^h) * X ^ h - C ((2:ℝ)^h) * X ^ (h + 1) - C 2 * (C ((2:ℝ)^h) * X ^ (h + 1))
    + C 2 * (C ((2:ℝ)^h) * X ^ (h + 2)))) := by
  unfold B1 B0; ring

lemma A1_exp (h k r n : ℕ) : A1 ℝ h k r n = C (((2:ℝ)^h)^k) * (X ^ r * (1 + C ((2:ℝ)^h) * X ^ h
    - C 2 * X - C 2 * (C ((2:ℝ)^h) * X ^ (h + 1)) + C ((2:ℝ)^h) * 1))
    + C (((2:ℝ)^h)^k) * (X ^ r * (X * Sg ℝ h n))
    - C (((2:ℝ)^h)^k) * (X ^ r * (C ((2:ℝ)^h) * Sg ℝ h n)) := by
  unfold A1 A0; ring

set_option maxHeartbeats 1000000 in
lemma exists_R1 (h M : ℕ) (h2 : 2 ≤ h) (hM : 4 * h + 1 ≤ M) :
    ∃ R1 : ℝ[X] × ℝ[X], IsIntRow R1 ∧ R1.2.natDegree ≤ L0 h M ∧ HeightLE R1 (Hstar h M) ∧
      Ppoly h * R1.2 - Qpoly h * R1.1
        = C (((2:ℝ)^h) ^ eExp h M) * X ^ M * (X - C ((2:ℝ)^h)) := by
  set a : ℝ := (2:ℝ)^h with ha_def
  have ha4 : 4 ≤ a := by
    rw [ha_def]; calc (4:ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) h2
  have hp6 : (6:ℝ) ≤ ((2 * h + 1 : ℕ) : ℝ) + 1 := by
    have : (5:ℝ) ≤ ((2 * h + 1 : ℕ) : ℝ) := by exact_mod_cast (by omega : 5 ≤ 2 * h + 1)
    linarith
  set P1 : ℝ := ((2 * h + 1 : ℕ) : ℝ) + 1 with hP1
  have hHs : Hstar h M = 8 * P1 * a ^ (eExp h M + 2) := rfl
  have hdm := Nat.div_add_mod M (2 * h + 1)
  have hr : M % (2 * h + 1) < 2 * h + 1 := Nat.mod_lt _ (by omega)
  set n := M / (2 * h + 1) with hn
  set r := M % (2 * h + 1) with hr_def
  have hM' : M = n * (2 * h + 1) + r := by rw [mul_comm]; omega
  have he : eExp h M = n + (r + h + 2) / (2 * h + 1) := by
    unfold eExp
    rw [hM', show n * (2 * h + 1) + r + h + 2 = (r + h + 2) + n * (2 * h + 1) by ring,
      Nat.add_mul_div_right _ _ (by omega)]
    ring
  have hL0 : L0 h M = M - 2 * h := by unfold L0; omega
  rcases Nat.lt_or_ge n 2 with hn2 | hn2
  · -- n = 1, M = 4h+1
    have hn1 : n = 1 := by
      interval_cases n
      · simp at hM'; omega
      · rfl
    rw [hn1] at hM' he
    have hr2 : r = 2 * h := by omega
    have he2 : eExp h M = 2 := by
      rw [he, Nat.div_eq_of_lt_le (k := 1) (by omega) (by omega)]
    obtain ⟨k, rfl⟩ : ∃ k, h = k + 1 := ⟨h - 1, by omega⟩
    have hMk : M = 4 * (k + 1) + 1 := by omega
    refine ⟨(A3 ℝ k, B3 ℝ k), ⟨A3 ℤ k, B3 ℤ k, by rw [map_A3, map_B3]⟩, ?_, ?_, ?_⟩
    · exact (natDegree_B3_le k).trans (by rw [hL0]; omega)
    · rw [hHs, he2]
      have hk1 : (1:ℝ) ≤ k := by exact_mod_cast (by omega : 1 ≤ k)
      have hP1' : P1 = 2 * (k:ℝ) + 4 := by rw [hP1]; push_cast; ring
      have h16 : (16:ℝ) ≤ a ^ 2 := by nlinarith
      have ha2 : 16 * a ^ 2 ≤ a ^ (2 + 2) := by
        rw [pow_add]; nlinarith [mul_nonneg (sq_nonneg a) (sub_nonneg.mpr h16)]
      have hA : SB (A3 ℝ k) (8 * P1 * a ^ (2 + 2)) := by
        unfold A3 D3; rw [A0_exp]
        apply SB.mono
        · (repeat (first
  | with_reducible apply SB.add
  | with_reducible apply SB.sub
  | with_reducible apply SB.neg
  | with_reducible apply SB.X_pow_mul
  | with_reducible apply SB.X_mul
  | with_reducible apply SB_P_mul
  | (with_reducible apply SB.C_mul; positivity)
  | (with_reducible apply SB_C'; positivity)
  | with_reducible exact SB_one
  | with_reducible exact SB_X
  | with_reducible exact SB_X_pow _
  | (with_reducible refine SB_S _ _ ?_; omega)))
        · rw [← ha_def, hP1']
          push_cast
          have ht : (0:ℝ) ≤ k := by linarith
          have ha4' : 16 * a ^ 2 ≤ a ^ 4 := ha2
          calc _ = 4 * a + 5 * a ^ 2 + (2 * (k:ℝ) + 3) * (5 * a + 6 * a ^ 2) := by ring
            _ ≤ (22 * (k:ℝ) + 43) * a ^ 2 := by
              nlinarith [mul_nonneg (mul_nonneg ht (by linarith : 0 ≤ a - 1)) (by linarith : 0 ≤ a),
                mul_nonneg (by linarith : 0 ≤ a - 1) (by linarith : (0:ℝ) ≤ a)]
            _ ≤ 8 * (2 * (k:ℝ) + 4) * a ^ 4 := by
              nlinarith [mul_nonneg (by linarith : 0 ≤ 2 * (k:ℝ) + 4) (by linarith : 0 ≤ a ^ 4 - 16 * a ^ 2),
                mul_nonneg ht (sq_nonneg a)]
      have hB : SB (B3 ℝ k) (8 * P1 * a ^ (2 + 2)) := by
        unfold B3
        apply SB.mono
        · (repeat (first
  | with_reducible apply SB.add
  | with_reducible apply SB.sub
  | with_reducible apply SB.neg
  | with_reducible apply SB.X_pow_mul
  | with_reducible apply SB.X_mul
  | with_reducible apply SB_P_mul
  | (with_reducible apply SB.C_mul; positivity)
  | (with_reducible apply SB_C'; positivity)
  | with_reducible exact SB_one
  | with_reducible exact SB_X
  | with_reducible exact SB_X_pow _
  | (with_reducible refine SB_S _ _ ?_; omega)))
        · rw [← ha_def, hP1']
          push_cast
          have ht : (0:ℝ) ≤ k := by linarith
          have ha4' : 16 * a ^ 2 ≤ a ^ 4 := ha2
          calc _ = 7 * a + 5 := by ring
            _ ≤ 8 * a ^ 2 := by nlinarith
            _ ≤ 8 * (2 * (k:ℝ) + 4) * a ^ 4 := by
              nlinarith [mul_nonneg (by linarith : 0 ≤ 2 * (k:ℝ) + 4) (by linarith : 0 ≤ a ^ 4 - 16 * a ^ 2),
                mul_nonneg ht (sq_nonneg a)]
      exact fun i => ⟨hA i, hB i⟩
    · rw [he2, hMk]
      exact id3 k
  · -- generic case
    set k := (r + h + 2) / (2 * h + 1) with hk
    have hk1 : k ≤ 1 := by
      rw [hk]; apply Nat.le_of_lt_succ; rw [Nat.div_lt_iff_lt_mul (by omega)]; omega
    have h2p : 2 * (2 * h + 1) ≤ n * (2 * h + 1) := Nat.mul_le_mul_right _ hn2
    refine ⟨(A1 ℝ h k r n, B1 ℝ h k r), ⟨A1 ℤ h k r n, B1 ℤ h k r, by rw [map_A1, map_B1]⟩,
      ?_, ?_, ?_⟩
    · exact (natDegree_B1_le h k r).trans (by rw [hL0]; omega)
    · set c : ℝ := a ^ k with hc
      have hc1 : 1 ≤ c := one_le_pow₀ (by linarith)
      have hca : c ≤ a := by
        calc c = a ^ k := hc
          _ ≤ a ^ 1 := pow_le_pow_right₀ (by linarith) hk1
          _ = a := pow_one a
      set u : ℝ := a ^ n with hu
      have hu1 : 1 ≤ u := one_le_pow₀ (by linarith)
      have hpow : a ^ (eExp h M + 2) = c * u * a ^ 2 := by
        rw [he, hc, hu]; ring
      rw [hHs, hpow]
      have hA : SB (A1 ℝ h k r n) (8 * P1 * (c * u * a ^ 2)) := by
        rw [A1_exp]
        apply SB.mono
        · (repeat (first
  | with_reducible apply SB.add
  | with_reducible apply SB.sub
  | with_reducible apply SB.neg
  | with_reducible apply SB.X_pow_mul
  | with_reducible apply SB.X_mul
  | with_reducible apply SB_P_mul
  | (with_reducible apply SB.C_mul; positivity)
  | (with_reducible apply SB_C'; positivity)
  | with_reducible exact SB_one
  | with_reducible exact SB_X
  | with_reducible exact SB_X_pow _
  | (with_reducible refine SB_S _ _ ?_; omega)))
        · rw [← ha_def, ← hc, ← hu]
          have hw : 1 ≤ c * u := by nlinarith
          have h1 : c * (3 + 4 * a) ≤ 7 * a ^ 2 := by nlinarith
          have h2 : 7 * a ^ 2 ≤ 7 * a ^ 2 * (c * u) := by nlinarith [sq_nonneg a]
          have h3 : c * u + a * (c * u) ≤ a ^ 2 * (c * u) := by
            nlinarith [mul_nonneg (by nlinarith : 0 ≤ a ^ 2 - a - 1) (by linarith : 0 ≤ c * u)]
          have h4 : 0 ≤ a ^ 2 * (c * u) := by positivity
          calc _ = c * (3 + 4 * a) + (c * u + a * (c * u)) := by ring
            _ ≤ 8 * (a ^ 2 * (c * u)) := by linarith
            _ ≤ 8 * P1 * (c * u * a ^ 2) := by nlinarith
      have hB : SB (B1 ℝ h k r) (8 * P1 * (c * u * a ^ 2)) := by
        rw [B1_exp]
        apply SB.mono
        · (repeat (first
  | with_reducible apply SB.add
  | with_reducible apply SB.sub
  | with_reducible apply SB.neg
  | with_reducible apply SB.X_pow_mul
  | with_reducible apply SB.X_mul
  | with_reducible apply SB_P_mul
  | (with_reducible apply SB.C_mul; positivity)
  | (with_reducible apply SB_C'; positivity)
  | with_reducible exact SB_one
  | with_reducible exact SB_X
  | with_reducible exact SB_X_pow _
  | (with_reducible refine SB_S _ _ ?_; omega)))
        · rw [← ha_def, ← hc]
          have hw : 1 ≤ c * u := by nlinarith
          have h1 : c * (6 + 6 * a) ≤ 12 * a ^ 2 := by nlinarith
          have h2 : 12 * a ^ 2 ≤ 12 * a ^ 2 * (c * u) := by nlinarith [sq_nonneg a]
          have h4 : 0 ≤ a ^ 2 * (c * u) := by positivity
          calc _ = c * (6 + 6 * a) := by ring
            _ ≤ 12 * (a ^ 2 * (c * u)) := by linarith
            _ ≤ 8 * P1 * (c * u * a ^ 2) := by nlinarith
      exact fun i => ⟨hA i, hB i⟩
    · have := id1 (R := ℝ) h k r n
      rw [← Ppoly_eq, ← Qpoly_eq] at this
      rw [this, ← hM', show k + n = eExp h M by rw [he]; ring]


/-! ## degrees and coprimality -/

lemma natDegree_Ppoly_le (h : ℕ) : (Ppoly h).natDegree ≤ 2 * h := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_Ppoly, if_neg (by omega)]

lemma natDegree_Ppoly (h : ℕ) : (Ppoly h).natDegree = 2 * h := by
  apply natDegree_eq_of_le_of_coeff_ne_zero (natDegree_Ppoly_le h)
  rw [coeff_Ppoly, if_pos (by omega)]
  positivity

lemma natDegree_Qpoly (h : ℕ) : (Qpoly h).natDegree = 2 * h + 1 := by
  unfold Qpoly
  rw [natDegree_sub_eq_right_of_natDegree_lt] <;>
    rw [natDegree_C_mul_X_pow _ _ (by positivity)]
  simp

lemma Qpoly_ne_zero (h : ℕ) : Qpoly h ≠ 0 := by
  intro h0
  have := natDegree_Qpoly h
  rw [h0, natDegree_zero] at this
  omega

lemma Qpoly_eval_ne (h : ℕ) (h1 : 1 ≤ h) : (Qpoly h).eval ((2:ℝ)^h) ≠ 0 := by
  unfold Qpoly
  simp only [eval_sub, eval_one, eval_mul, eval_C, eval_pow, eval_X]
  have h2 : (2:ℝ) ≤ 2 ^ h := by simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h1
  have h3 : (1:ℝ) ≤ (2 ^ h) ^ (2 * h + 1) := one_le_pow₀ (by linarith)
  nlinarith

lemma isCoprime_Q_P (h : ℕ) (h1 : 1 ≤ h) : IsCoprime (Qpoly h) (Ppoly h) := by
  have hc : IsCoprime (Qpoly h) (X - C ((2:ℝ)^h)) := by
    apply IsCoprime.symm
    rw [Irreducible.coprime_iff_not_dvd (irreducible_X_sub_C _), dvd_iff_isRoot]
    exact Qpoly_eval_ne h h1
  obtain ⟨u, v, huv⟩ := hc
  have hcore := core (R := ℝ) h
  rw [← Ppoly_eq, ← Qpoly_eq] at hcore
  exact ⟨u - v * A0 ℝ h, v * B0 ℝ h, by linear_combination huv + v * hcore⟩

/-! ## linear algebra -/

instance L941_fdLT (n : ℕ) : FiniteDimensional ℝ (degreeLT ℝ n) :=
  (degreeLTEquiv ℝ n).symm.finiteDimensional

lemma finrank_degreeLT' (n : ℕ) : Module.finrank ℝ (degreeLT ℝ n) = n := by
  rw [(degreeLTEquiv ℝ n).finrank_eq, Module.finrank_fin_fun]

lemma natDegree_lt_of_degLT {f : ℝ[X]} {n : ℕ} (hf : f.degree < n) (hn : 1 ≤ n) :
    f.natDegree < n := by
  by_cases h0 : f = 0
  · simp [h0]; omega
  · exact (natDegree_lt_iff_degree_lt h0).mpr hf

lemma degLT_of_natDegree_lt {f : ℝ[X]} {n : ℕ} (hf : f.natDegree < n) : f.degree < n := by
  by_cases h0 : f = 0
  · simp [h0]
  · exact (natDegree_lt_iff_degree_lt h0).mp hf

def Theta (h : ℕ) (As Bs : ℝ[X]) (N m : ℕ) :
    (degreeLT ℝ N × degreeLT ℝ m) →ₗ[ℝ] ℝ[X] × ℝ[X] where
  toFun x := (Ppoly h * (x.1 : ℝ[X]) + (x.2 : ℝ[X]) * As,
    Qpoly h * (x.1 : ℝ[X]) + (x.2 : ℝ[X]) * Bs)
  map_add' x y := by
    simp only [Prod.fst_add, Prod.snd_add, Submodule.coe_add, Prod.mk_add_mk]
    congr 1 <;> ring
  map_smul' c x := by
    simp only [Prod.smul_fst, Prod.smul_snd, Submodule.coe_smul, smul_eq_C_mul,
      RingHom.id_apply, Prod.smul_mk]
    congr 1 <;> ring

lemma Theta_apply (h : ℕ) (As Bs : ℝ[X]) (N m : ℕ) (x : degreeLT ℝ N × degreeLT ℝ m) :
    Theta h As Bs N m x = (Ppoly h * (x.1 : ℝ[X]) + (x.2 : ℝ[X]) * As,
      Qpoly h * (x.1 : ℝ[X]) + (x.2 : ℝ[X]) * Bs) := rfl

lemma mem_range_Theta (h M L : ℕ) (h1 : 1 ≤ h) (hL : 2 * h + 1 ≤ L) (As Bs D : ℝ[X]) (m : ℕ)
    (hm : 1 ≤ m) (hid : Ppoly h * Bs - Qpoly h * As = X ^ M * D)
    (hA : As.natDegree + m ≤ L + 1) (hB : Bs.natDegree + m ≤ L + 1) (R : ℝ[X] × ℝ[X]) :
    R ∈ LinearMap.range (Theta h As Bs (L - (2 * h + 1) + 1) m) ↔
      R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧
        ∃ g : ℝ[X], g.degree < m ∧ Ppoly h * R.2 - Qpoly h * R.1 = X ^ M * D * g := by
  have hPd := natDegree_Ppoly_le h
  have hQd := natDegree_Qpoly h
  constructor
  · rintro ⟨⟨t, g⟩, rfl⟩
    have ht := natDegree_lt_of_degLT (mem_degreeLT.mp t.2) (by omega)
    have hg := natDegree_lt_of_degLT (mem_degreeLT.mp g.2) hm
    refine ⟨?_, ?_, (g : ℝ[X]), mem_degreeLT.mp g.2, ?_⟩
    · show (Ppoly h * (t : ℝ[X]) + (g : ℝ[X]) * As).natDegree ≤ L
      refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
      · exact natDegree_mul_le.trans (by omega)
      · exact natDegree_mul_le.trans (by omega)
    · show (Qpoly h * (t : ℝ[X]) + (g : ℝ[X]) * Bs).natDegree ≤ L
      refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
      · exact natDegree_mul_le.trans (by omega)
      · exact natDegree_mul_le.trans (by omega)
    · show Ppoly h * (Qpoly h * (t : ℝ[X]) + (g : ℝ[X]) * Bs)
        - Qpoly h * (Ppoly h * (t : ℝ[X]) + (g : ℝ[X]) * As) = X ^ M * D * (g : ℝ[X])
      linear_combination (g : ℝ[X]) * hid
  · rintro ⟨hd1, hd2, g, hg, hfg⟩
    have hPB : Ppoly h * (R.2 - g * Bs) = Qpoly h * (R.1 - g * As) := by
      linear_combination hfg - g * hid
    obtain ⟨t, ht⟩ : Qpoly h ∣ R.2 - g * Bs :=
      (isCoprime_Q_P h h1).dvd_of_dvd_mul_left ⟨R.1 - g * As, hPB⟩
    have hA' : R.1 - g * As = Ppoly h * t := by
      apply mul_left_cancel₀ (Qpoly_ne_zero h)
      rw [← hPB, ht]; ring
    have hgn := natDegree_lt_of_degLT hg hm
    have hB'deg : (R.2 - g * Bs).natDegree ≤ L :=
      (natDegree_sub_le _ _).trans (max_le hd2 (natDegree_mul_le.trans (by omega)))
    have htdeg : t.degree < ((L - (2 * h + 1) + 1 : ℕ) : WithBot ℕ) := by
      apply degLT_of_natDegree_lt
      by_cases t0 : t = 0
      · simp [t0]
      · have := natDegree_mul (Qpoly_ne_zero h) t0
        rw [← ht] at this
        omega
    refine ⟨(⟨t, mem_degreeLT.mpr htdeg⟩, ⟨g, mem_degreeLT.mpr hg⟩), ?_⟩
    rw [Theta_apply]
    show (Ppoly h * t + g * As, Qpoly h * t + g * Bs) = R
    rw [← hA', ← ht]
    simp

lemma Theta_injective (h M : ℕ) (As Bs D : ℝ[X]) (N m : ℕ) (hD : D ≠ 0)
    (hid : Ppoly h * Bs - Qpoly h * As = X ^ M * D) :
    Function.Injective (Theta h As Bs N m) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  rintro ⟨t, g⟩ hx
  rw [Theta_apply] at hx
  have h1 : Ppoly h * (t : ℝ[X]) + (g : ℝ[X]) * As = 0 := congrArg Prod.fst hx
  have h2 : Qpoly h * (t : ℝ[X]) + (g : ℝ[X]) * Bs = 0 := congrArg Prod.snd hx
  have hg : (g : ℝ[X]) = 0 := by
    have : X ^ M * D * (g : ℝ[X]) = 0 := by
      linear_combination Ppoly h * h2 - Qpoly h * h1 - (g : ℝ[X]) * hid
    rcases mul_eq_zero.mp this with h0 | h0
    · exact absurd h0 (mul_ne_zero (pow_ne_zero _ X_ne_zero) hD)
    · exact h0
  have ht : (t : ℝ[X]) = 0 := by
    rw [hg, zero_mul, add_zero] at h2
    exact (mul_eq_zero.mp h2).resolve_left (Qpoly_ne_zero h)
  exact Prod.ext (Subtype.ext ht) (Subtype.ext hg)

lemma finrank_range_Theta (h M : ℕ) (As Bs D : ℝ[X]) (N m : ℕ) (hD : D ≠ 0)
    (hid : Ppoly h * Bs - Qpoly h * As = X ^ M * D) :
    Module.finrank ℝ (LinearMap.range (Theta h As Bs N m)) = N + m := by
  rw [LinearMap.finrank_range_of_inj (Theta_injective h M As Bs D N m hD hid),
    Module.finrank_prod, finrank_degreeLT', finrank_degreeLT']

lemma top_of_det {K : Type*} [Field K] (W : Submodule K (K × K)) {a b c d : K}
    (h1 : (a, b) ∈ W) (h2 : (c, d) ∈ W) (hdet : a * d - b * c ≠ 0) : W = ⊤ := by
  rw [eq_top_iff]
  rintro ⟨x, y⟩ -
  have : (x, y) = ((x * d - y * c) / (a * d - b * c)) • (a, b)
      + ((a * y - b * x) / (a * d - b * c)) • (c, d) := by
    simp only [Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul]
    congr 1 <;>
      rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, eq_div_iff hdet] <;> ring
  rw [this]
  exact W.add_mem (W.smul_mem _ h1) (W.smul_mem _ h2)

lemma finrank_two_of_det {K : Type*} [Field K] (W : Submodule K (K × K)) {a b c d : K}
    (h1 : (a, b) ∈ W) (h2 : (c, d) ∈ W) (hdet : a * d - b * c ≠ 0) :
    Module.finrank K W = 2 := by
  rw [top_of_det W h1 h2 hdet, finrank_top, Module.finrank_prod, Module.finrank_self]

lemma pair_mul_mem_span {S : Set (ℝ[X] × ℝ[X])} {U V t : ℝ[X]} {N : ℕ} (ht : t.natDegree < N)
    (hS : ∀ j < N, (X ^ j * U, X ^ j * V) ∈ Submodule.span ℝ S) :
    (t * U, t * V) ∈ Submodule.span ℝ S := by
  have e : (t * U, t * V) = ∑ j ∈ Finset.range N, t.coeff j • (X ^ j * U, X ^ j * V) := by
    refine Prod.ext ?_ ?_
    · show t * U = (∑ j ∈ Finset.range N, t.coeff j • (X ^ j * U, X ^ j * V)).1
      rw [Prod.fst_sum]
      conv_lhs => rw [as_sum_range' t N ht]
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [← C_mul_X_pow_eq_monomial, Prod.smul_fst, smul_eq_C_mul]; ring
    · show t * V = (∑ j ∈ Finset.range N, t.coeff j • (X ^ j * U, X ^ j * V)).2
      rw [Prod.snd_sum]
      conv_lhs => rw [as_sum_range' t N ht]
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [← C_mul_X_pow_eq_monomial, Prod.smul_snd, smul_eq_C_mul]; ring
  rw [e]
  exact Submodule.sum_mem _ fun j hj => Submodule.smul_mem _ _ (hS j (Finset.mem_range.mp hj))

/-! ## the kernel -/

lemma mem_kernelK (h M L : ℕ) (R : ℝ[X] × ℝ[X]) :
    R ∈ kernelK h M L ↔ R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧ Contact h M R := Iff.rfl

lemma natDeg_f_le (h L : ℕ) (R : ℝ[X] × ℝ[X]) (h1 : R.1.natDegree ≤ L) (h2 : R.2.natDegree ≤ L) :
    (Ppoly h * R.2 - Qpoly h * R.1).natDegree ≤ L + 2 * h + 1 := by
  have hPd := natDegree_Ppoly_le h
  have hQd := natDegree_Qpoly h
  refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · exact natDegree_mul_le.trans (by omega)
  · exact natDegree_mul_le.trans (by omega)

lemma dvd_to_g {M e : ℕ} {f : ℝ[X]} (hf : X ^ M ∣ f) (hd : f.natDegree ≤ M + e) :
    ∃ g : ℝ[X], g.natDegree ≤ e ∧ f = X ^ M * g := by
  obtain ⟨g, rfl⟩ := hf
  refine ⟨g, ?_, rfl⟩
  by_cases g0 : g = 0
  · simp [g0]
  · rw [natDegree_mul (pow_ne_zero _ X_ne_zero) g0, natDegree_X_pow] at hd
    omega

lemma Epoly_of_eq (h M : ℕ) (R : ℝ[X] × ℝ[X]) (g : ℝ[X])
    (hg : Ppoly h * R.2 - Qpoly h * R.1 = X ^ M * g) : Epoly h M R = g := by
  unfold Epoly
  rw [hg, mul_divByMonic_cancel_left _ (monic_X_pow M)]

lemma exists_RE (h M : ℕ) (h1 : 1 ≤ h) (hM : 4 * h + 1 ≤ M) :
    ∃ AE BE : ℝ[X], Ppoly h * BE - Qpoly h * AE = X ^ M * 1 ∧ BE.natDegree ≤ 2 * h ∧
      AE.natDegree + (2 * h + 1) ≤ M := by
  obtain ⟨u, v, huv⟩ := isCoprime_Q_P h h1
  have hQ0 := Qpoly_ne_zero h
  have hid : Ppoly h * ((X ^ M * v) % Qpoly h)
      - Qpoly h * (-(X ^ M * u + Ppoly h * ((X ^ M * v) / Qpoly h))) = X ^ M * 1 := by
    rw [EuclideanDomain.mod_eq_sub_mul_div]
    linear_combination X ^ M * huv
  have hBE : ((X ^ M * v) % Qpoly h).natDegree ≤ 2 * h := by
    have hlt := degree_mod_lt (X ^ M * v) hQ0
    rw [degree_eq_natDegree hQ0, natDegree_Qpoly] at hlt
    by_cases h0 : (X ^ M * v) % Qpoly h = 0
    · rw [h0]; simp
    · have := (natDegree_lt_iff_degree_lt h0).mpr hlt
      omega
  refine ⟨_, _, hid, hBE, ?_⟩
  set AE := -(X ^ M * u + Ppoly h * ((X ^ M * v) / Qpoly h))
  set BE := (X ^ M * v) % Qpoly h
  by_cases h0 : AE = 0
  · rw [h0, natDegree_zero]; omega
  · have hQA : Qpoly h * AE = Ppoly h * BE - X ^ M := by linear_combination -hid
    have h2 : (Ppoly h * BE - X ^ M).natDegree ≤ M := by
      refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
      · exact natDegree_mul_le.trans (by have := natDegree_Ppoly_le h; omega)
      · rw [natDegree_X_pow]
    rw [← hQA, natDegree_mul hQ0 h0, natDegree_Qpoly] at h2
    omega

/-! ## the integer constant `C` -/

lemma Cz_exists (h : ℕ) (h1 : 1 ≤ h) : ∃ c : ℤ, IsCoprime c 2 ∧
    c * (((2:ℤ)^h - 1) * (2 * 2^h - 1)) = ((2:ℤ)^h)^(h+1) - 1 := by
  obtain ⟨k, rfl⟩ : ∃ k, h = k + 1 := ⟨h - 1, by omega⟩
  have d1 : (2:ℤ)^(k+1) - 1 ∣ ((2:ℤ)^(k+1))^(k+1+1) - 1 := ⟨_, (mul_geom_sum _ _).symm⟩
  have d2 : 2 * (2:ℤ)^(k+1) - 1 ∣ ((2:ℤ)^(k+1))^(k+1+1) - 1 := by
    have e1 : 2 * (2:ℤ)^(k+1) - 1 ∣ (2 * (2:ℤ)^(k+1))^(k+1+1) - 1 :=
      ⟨_, (mul_geom_sum _ _).symm⟩
    have e2 : (2 * (2:ℤ)^(k+1))^(k+1+1) - 1
        = 2^(k+1+1) * (((2:ℤ)^(k+1))^(k+1+1) - 1) + (2 * (2:ℤ)^(k+1) - 1) := by
      rw [mul_pow, show (2:ℤ)^(k+1+1) = 2 * 2^(k+1) by ring]
      generalize (2:ℤ)^(k+1) = α
      ring
    rw [e2] at e1
    have e3 := (dvd_add_left (dvd_refl (2 * (2:ℤ)^(k+1) - 1))).mp e1
    have hc : IsCoprime (2 * (2:ℤ)^(k+1) - 1) 2 := ⟨-1, (2:ℤ)^(k+1), by ring⟩
    exact hc.pow_right.dvd_of_dvd_mul_left e3
  have hcop : IsCoprime ((2:ℤ)^(k+1) - 1) (2 * (2:ℤ)^(k+1) - 1) := ⟨-2, 1, by ring⟩
  obtain ⟨c, hc⟩ := hcop.mul_dvd d1 d2
  have hodd : Odd (((2:ℤ)^(k+1))^(k+1+1) - 1) :=
    Even.sub_odd (Int.even_pow.mpr ⟨Int.even_pow.mpr ⟨even_two, by omega⟩, by omega⟩) odd_one
  rw [hc] at hodd
  obtain ⟨m, hm⟩ := (Int.odd_mul.mp hodd).2
  exact ⟨c, ⟨1, -m, by rw [hm]; ring⟩, by rw [hc]; ring⟩

lemma Cconst_eq (h : ℕ) (h1 : 1 ≤ h) (c : ℤ)
    (hc : c * (((2:ℤ)^h - 1) * (2 * 2^h - 1)) = ((2:ℤ)^h)^(h+1) - 1) :
    Cconst h = (c : ℝ) := by
  have h2 : (2:ℝ) ≤ 2 ^ h := by simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h1
  have hne : ((2:ℝ)^h - 1) * (2 * 2^h - 1) ≠ 0 := by
    apply mul_ne_zero <;> linarith
  have hr := congrArg (Int.cast : ℤ → ℝ) hc
  push_cast at hr
  unfold Cconst
  rw [div_eq_iff hne, pow_mul, ← hr]

lemma eval_P_Q (h : ℕ) :
    ((2:ℝ)^h - 1) * (2 * 2^h - 1) * (Ppoly h).eval ((2:ℝ)^h)
      = (((2:ℝ)^h)^(h+1) - 1) * ((2 * 2^h - 1) * (((2:ℝ)^h)^(h+1) + 1) - 2^h) ∧
    (Qpoly h).eval ((2:ℝ)^h) = -((((2:ℝ)^h)^(h+1) - 1) * (((2:ℝ)^h)^(h+1) + 1)) := by
  set a : ℝ := (2:ℝ)^h with ha
  have e1 : (1 - a) * (Pg ℝ h).eval a = (Qg ℝ h).eval a + a * (G2 ℝ h).eval a := by
    have := congrArg (eval a) (P_rel (R := ℝ) h)
    simpa using this
  have e2 : (2 * a - 1) * (G2 ℝ h).eval a = a * a ^ h - 1 := by
    have := congrArg (eval a) (G2_rel (R := ℝ) h)
    simpa using this
  have e3 : (Qg ℝ h).eval a = 1 - a * a ^ (2 * h + 1) := by
    unfold Qg; simp only [eval_sub, eval_one, eval_mul, eval_C, eval_pow, eval_X]; rw [← ha]
  rw [Ppoly_eq, Qpoly_eq]
  constructor
  · linear_combination (1 - 2 * a) * e1 - a * e2 + (1 - 2 * a) * e3
  · rw [e3]; ring

lemma E_eval_zero (h M δ : ℕ) (h1 : 1 ≤ h) (hM : 2 * h + 1 ≤ M) (T : ℝ) (R : ℝ[X] × ℝ[X])
    (hR : R ∈ kernelK h M (L0 h M + δ)) (hint : IsIntRow R) (hT : HeightLE R T)
    (hb : 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * T < Cconst h) :
    (Epoly h M R).eval ((2:ℝ)^h) = 0 := by
  have ha2 : (2:ℝ) ≤ 2 ^ h := by simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h1
  obtain ⟨hd1, hd2, hcon⟩ := hR
  rw [contact_iff h M hM] at hcon
  have hfdeg := natDeg_f_le h (L0 h M + δ) R hd1 hd2
  obtain ⟨g, hgdeg, hg⟩ := dvd_to_g (e := δ + 1) hcon (by unfold L0 at hfdeg; omega)
  have hE := Epoly_of_eq h M R g hg
  rw [hE]
  -- the coefficient bound
  have hA : SB R.1 T := fun i => (hT i).1
  have hB : SB R.2 T := fun i => (hT i).2
  have hT0 : 0 ≤ T := hA.nonneg
  have hS2 : SB (Ppoly h * R.2) ((2 * h + 1) * (2:ℝ)^h * T) := SB_P_mul h hB
  have hQA : Qpoly h * R.1 = R.1 - C ((2:ℝ)^h) * (X ^ (2 * h + 1) * R.1) := by
    unfold Qpoly; ring
  have hS1 : SB (Qpoly h * R.1) (T + (2:ℝ)^h * T) := by
    rw [hQA]; exact hA.sub (SB.C_mul (by positivity) (hA.X_pow_mul _))
  have hSf := hS2.sub hS1
  have hcoef : ∀ k, |g.coeff k| ≤ (((2 * h + 1 : ℕ) : ℝ) + 2) * (2:ℝ)^h * T := by
    intro k
    have := hSf (k + M)
    rw [hg, coeff_X_pow_mul] at this
    refine this.trans ?_
    push_cast
    nlinarith
  have hbound : |g.eval ((2:ℝ)^h)| ≤ 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * T := by
    rw [eval_eq_sum_range' (n := δ + 2) (by omega)]
    calc |∑ k ∈ Finset.range (δ + 2), g.coeff k * ((2:ℝ)^h) ^ k|
        ≤ ∑ k ∈ Finset.range (δ + 2), |g.coeff k * ((2:ℝ)^h) ^ k| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ Finset.range (δ + 2),
            (((2 * h + 1 : ℕ) : ℝ) + 2) * (2:ℝ)^h * T * ((2:ℝ)^h) ^ k := by
          refine Finset.sum_le_sum fun k _ => ?_
          have hpk : (0:ℝ) ≤ ((2:ℝ)^h) ^ k := pow_nonneg (by positivity) k
          rw [abs_mul, abs_of_nonneg hpk]
          exact mul_le_mul_of_nonneg_right (hcoef k) hpk
      _ = ((((2 * h + 1 : ℕ) : ℝ) + 2) * T) *
            ((2:ℝ)^h * ∑ k ∈ Finset.range (δ + 2), ((2:ℝ)^h) ^ k) := by
          rw [Finset.mul_sum, Finset.mul_sum]
          refine Finset.sum_congr rfl fun k _ => by ring
      _ ≤ ((((2 * h + 1 : ℕ) : ℝ) + 2) * T) * (2 * ((2:ℝ)^h) ^ (δ + 2)) :=
          mul_le_mul_of_nonneg_left (geom_le2 _ ha2 _) (by positivity)
      _ = _ := by ring
  -- integrality
  obtain ⟨c, hcop, hc⟩ := Cz_exists h h1
  rw [Cconst_eq h h1 c hc] at hb
  obtain ⟨A, B, hAB⟩ := hint
  have hmapf : (Pg ℤ h * B - Qg ℤ h * A).map (Int.castRingHom ℝ)
      = Ppoly h * R.2 - Qpoly h * R.1 := by
    rw [hAB, Polynomial.map_sub, Polynomial.map_mul, Polynomial.map_mul, map_Pg, map_Qg]; rfl
  have hmapX : ((X : ℤ[X]) ^ M).map (Int.castRingHom ℝ) = X ^ M := by simp
  have hz0 : (Pg ℤ h * B - Qg ℤ h * A) %ₘ X ^ M = 0 := by
    apply Polynomial.map_injective (Int.castRingHom ℝ) (RingHom.injective_int _)
    rw [map_modByMonic _ (monic_X_pow M), hmapf, hmapX, Polynomial.map_zero,
      modByMonic_eq_zero_iff_dvd (monic_X_pow M)]
    exact hcon
  have hgz : g = ((Pg ℤ h * B - Qg ℤ h * A) /ₘ X ^ M).map (Int.castRingHom ℝ) := by
    rw [← hE]; unfold Epoly; rw [← hmapf, ← hmapX, ← map_divByMonic _ (monic_X_pow M)]
  have hcast : ((2:ℝ)^h) = (((2:ℤ)^h : ℤ) : ℝ) := by push_cast; ring
  have hev : ∀ p : ℤ[X], (p.map (Int.castRingHom ℝ)).eval ((2:ℝ)^h) = ((p.eval ((2:ℤ)^h) : ℤ) : ℝ) := by
    intro p; rw [hcast, eval_intCast_map]; rfl
  set z : ℤ := ((Pg ℤ h * B - Qg ℤ h * A) /ₘ X ^ M).eval ((2:ℤ)^h) with hz
  have hga : g.eval ((2:ℝ)^h) = (z : ℝ) := by rw [hgz, hev]
  have hXz : X ^ M * ((Pg ℤ h * B - Qg ℤ h * A) /ₘ X ^ M) = Pg ℤ h * B - Qg ℤ h * A := by
    have := modByMonic_add_div (Pg ℤ h * B - Qg ℤ h * A) (X ^ M)
    rw [hz0, zero_add] at this; exact this
  have hint_id : ((2:ℤ)^h)^M * z = (Pg ℤ h).eval ((2:ℤ)^h) * B.eval ((2:ℤ)^h)
      - (Qg ℤ h).eval ((2:ℤ)^h) * A.eval ((2:ℤ)^h) := by
    have := congrArg (eval ((2:ℤ)^h)) hXz
    simp only [eval_mul, eval_pow, eval_X, eval_sub] at this
    rw [hz]; exact this
  -- values of P and Q at α
  obtain ⟨hP, hQ⟩ := eval_P_Q h
  have hDd : ((2:ℝ)^h - 1) * (2 * 2^h - 1) ≠ 0 := by apply mul_ne_zero <;> linarith
  have hcr : (c : ℝ) * (((2:ℝ)^h - 1) * (2 * 2^h - 1)) = ((2:ℝ)^h)^(h+1) - 1 := by
    have := congrArg (Int.cast : ℤ → ℝ) hc; push_cast at this; exact this
  have hPz : (Pg ℤ h).eval ((2:ℤ)^h) = c * ((2 * 2^h - 1) * (((2:ℤ)^h)^(h+1) + 1) - 2^h) := by
    have h1' : (((Pg ℤ h).eval ((2:ℤ)^h) : ℤ) : ℝ) = (Ppoly h).eval ((2:ℝ)^h) := by
      rw [← hev, map_Pg]; rfl
    have h2' : (Ppoly h).eval ((2:ℝ)^h)
        = (c : ℝ) * ((2 * 2^h - 1) * (((2:ℝ)^h)^(h+1) + 1) - 2^h) := by
      apply mul_left_cancel₀ hDd
      rw [hP, ← hcr]; ring
    exact_mod_cast h1'.trans h2'
  have hQz : (Qg ℤ h).eval ((2:ℤ)^h)
      = c * (-((((2:ℤ)^h - 1) * (2 * 2^h - 1)) * (((2:ℤ)^h)^(h+1) + 1))) := by
    have h1' : (((Qg ℤ h).eval ((2:ℤ)^h) : ℤ) : ℝ) = (Qpoly h).eval ((2:ℝ)^h) := by
      rw [← hev, map_Qg]; rfl
    have h2' : (Qpoly h).eval ((2:ℝ)^h)
        = (c : ℝ) * (-((((2:ℝ)^h - 1) * (2 * 2^h - 1)) * (((2:ℝ)^h)^(h+1) + 1))) := by
      rw [hQ, ← hcr]; ring
    exact_mod_cast h1'.trans h2'
  have hdvd : c ∣ ((2:ℤ)^h)^M * z := by
    rw [hint_id, hPz, hQz]
    exact dvd_sub (dvd_mul_of_dvd_left (dvd_mul_right c _) _)
      (dvd_mul_of_dvd_left (dvd_mul_right c _) _)
  have hcop2 : IsCoprime c (((2:ℤ)^h)^M) := by
    rw [← pow_mul]; exact hcop.pow_right
  have hcz : c ∣ z := hcop2.dvd_of_dvd_mul_left hdvd
  have hlt : |z| < c := by
    have : |(z : ℝ)| < (c : ℝ) := by rw [← hga]; exact hbound.trans_lt hb
    exact_mod_cast this
  rw [hga, Int.eq_zero_of_abs_lt_dvd hcz hlt]
  simp

lemma height_PQ (h : ℕ) (T : ℝ) (hT : 1 + (2:ℝ)^h ≤ T) : HeightLE (Ppoly h, Qpoly h) T := by
  intro i
  constructor
  · exact (Ppoly_coeff_le h i).trans (by linarith)
  · have : SB (Qpoly h) (1 + (2:ℝ)^h * 1) := by
      unfold Qpoly; exact SB_one.sub (SB.C_mul (by positivity) (SB_X_pow _))
    exact (this i).trans (by linarith)

lemma Hstar_ge (h M : ℕ) : 1 + (2:ℝ)^h ≤ Hstar h M := by
  unfold Hstar
  have ha : (1:ℝ) ≤ 2^h := one_le_pow₀ (by norm_num)
  have h1 : (2:ℝ)^h ≤ ((2:ℝ)^h) ^ (eExp h M + 2) := by
    calc (2:ℝ)^h = ((2:ℝ)^h)^1 := (pow_one _).symm
      _ ≤ _ := pow_le_pow_right₀ ha (by omega)
  have h2 : (0:ℝ) ≤ ((2 * h + 1 : ℕ) : ℝ) := by positivity
  nlinarith

lemma isIntRow_PQ (h : ℕ) : IsIntRow (Ppoly h, Qpoly h) :=
  ⟨Pg ℤ h, Qg ℤ h, by rw [map_Pg, map_Qg]; rfl⟩

lemma gen_shift (h M L : ℕ) (hM : 2 * h + 1 ≤ M) (T : ℝ) (R : ℝ[X] × ℝ[X]) (j : ℕ)
    (hR : R ∈ kernelK h M L) (hd : R.1.natDegree + j ≤ L ∧ R.2.natDegree + j ≤ L)
    (hint : IsIntRow R) (hT : HeightLE R T) :
    (X ^ j * R.1, X ^ j * R.2) ∈ {R | R ∈ kernelK h M L ∧ IsIntRow R ∧ HeightLE R T} := by
  obtain ⟨-, -, hc⟩ := hR
  rw [contact_iff h M hM] at hc
  refine ⟨⟨?_, ?_, ?_⟩, ?_, ?_⟩
  · exact natDegree_mul_le.trans (by have := natDegree_X_pow_le (R := ℝ) j; omega)
  · exact natDegree_mul_le.trans (by have := natDegree_X_pow_le (R := ℝ) j; omega)
  · rw [contact_iff h M hM]
    show X ^ M ∣ Ppoly h * (X ^ j * R.2) - Qpoly h * (X ^ j * R.1)
    rw [show Ppoly h * (X ^ j * R.2) - Qpoly h * (X ^ j * R.1)
      = X ^ j * (Ppoly h * R.2 - Qpoly h * R.1) by ring]
    exact dvd_mul_of_dvd_right hc _
  · obtain ⟨A, B, hAB⟩ := hint
    refine ⟨X ^ j * A, X ^ j * B, ?_⟩
    rw [hAB]; simp
  · intro i
    exact ⟨SB.X_pow_mul j (fun i => (hT i).1) i, SB.X_pow_mul j (fun i => (hT i).2) i⟩

set_option maxHeartbeats 1000000 in
theorem part1 (h M δ : ℕ) (hadm : Admissible h M δ) :
    (∀ R ∈ kernelK h M (L0 h M + δ),
      X ^ M * Epoly h M R = Ppoly h * R.2 - Qpoly h * R.1 ∧
        (Epoly h M R).natDegree ≤ δ + 1) ∧
    (Module.finrank ℝ (kernelK h M (L0 h M + δ)) : ℤ) = 2 * ((L0 h M + δ : ℕ) : ℤ) - M + 2 ∧
    (∀ T : ℝ, Hstar h M ≤ T →
      2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * T < Cconst h →
        HyperplaneConclusions h M δ (spanS h M (L0 h M + δ) T)) ∧
    (∃ R₁ : ℝ[X] × ℝ[X], PricedPair h M (Ppoly h, Qpoly h) R₁ ∧
      Ppoly h * R₁.2 - Qpoly h * R₁.1 =
        C (((2 : ℝ) ^ h) ^ eExp h M) * X ^ M * (X - C ((2 : ℝ) ^ h))) ∧
    (∀ (F H : ℝ) (V : Submodule ℝ (ℝ[X] × ℝ[X])), Hstar h M ≤ H → 1 ≤ F →
      2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * (F * H) < Cconst h →
      spanS h M (L0 h M + δ) H ≤ V → V ≤ spanS h M (L0 h M + δ) (F * H) →
        HyperplaneConclusions h M δ V) := by
  obtain ⟨h2, hM4, hLM⟩ := hadm
  have hM : 4 * h + 1 ≤ M := by omega
  have h1 : 1 ≤ h := by omega
  have hL0 : L0 h M = M - 2 * h := by unfold L0; omega
  have hLp : 2 * h + 1 ≤ L0 h M + δ := by omega
  have ha0 : (2:ℝ)^h ≠ 0 := by positivity
  obtain ⟨R1, hR1int, hR1deg, hR1H, hR1id⟩ := exists_R1 h M h2 hM
  obtain ⟨AE, BE, hEid, hBE, hAE⟩ := exists_RE h M h1 hM
  have hPd := natDegree_Ppoly h
  have hQd := natDegree_Qpoly h
  -- the exact degree of R1.1
  have hRHS : (C (((2:ℝ)^h) ^ eExp h M) * X ^ M * (X - C ((2:ℝ)^h))).natDegree = M + 1 := by
    rw [show C (((2:ℝ)^h) ^ eExp h M) * X ^ M * (X - C ((2:ℝ)^h))
      = C (((2:ℝ)^h) ^ eExp h M) * X ^ (M + 1) - C (((2:ℝ)^h) ^ eExp h M * (2:ℝ)^h) * X ^ M by
        rw [C_mul, pow_succ]; ring]
    have d1 : (C (((2:ℝ)^h) ^ eExp h M) * X ^ (M + 1)).natDegree = M + 1 :=
      natDegree_C_mul_X_pow _ _ (by positivity)
    have d2 : (C (((2:ℝ)^h) ^ eExp h M * (2:ℝ)^h) * X ^ M).natDegree = M :=
      natDegree_C_mul_X_pow _ _ (by positivity)
    rw [natDegree_sub_eq_left_of_natDegree_lt (by rw [d1, d2]; omega), d1]
  have hR1d1 : R1.1.natDegree = L0 h M := by
    have hQA : Qpoly h * R1.1 = Ppoly h * R1.2
        - C (((2:ℝ)^h) ^ eExp h M) * X ^ M * (X - C ((2:ℝ)^h)) := by
      linear_combination -hR1id
    have hPB : (Ppoly h * R1.2).natDegree ≤ M := natDegree_mul_le.trans (by omega)
    have hdeg : (Qpoly h * R1.1).natDegree = M + 1 := by
      rw [hQA, natDegree_sub_eq_right_of_natDegree_lt (by omega)]; exact hRHS
    have hne : R1.1 ≠ 0 := by
      intro h0; rw [h0, mul_zero, natDegree_zero] at hdeg; omega
    rw [natDegree_mul (Qpoly_ne_zero h) hne, hQd] at hdeg
    omega
  set L := L0 h M + δ with hL
  set N := L - (2 * h + 1) + 1 with hN
  -- K as a range
  have hKiff : ∀ R, R ∈ kernelK h M L ↔ R ∈ LinearMap.range (Theta h AE BE N (δ + 2)) := by
    intro R
    rw [mem_range_Theta h M L h1 hLp AE BE 1 (δ + 2) (by omega) hEid (by omega) (by omega),
      mem_kernelK, contact_iff h M (by omega)]
    constructor
    · rintro ⟨hd1, hd2, hc⟩
      obtain ⟨g, hgd, hg⟩ := dvd_to_g (e := δ + 1) hc
        (by have := natDeg_f_le h L R hd1 hd2; omega)
      exact ⟨hd1, hd2, g, degLT_of_natDegree_lt (by omega), by rw [hg]; ring⟩
    · rintro ⟨hd1, hd2, g, -, hg⟩
      exact ⟨hd1, hd2, ⟨1 * g, by rw [hg]; ring⟩⟩
  have hK : kernelK h M L = LinearMap.range (Theta h AE BE N (δ + 2)) := by
    ext R; exact hKiff R
  -- the hyperplane
  set D1 : ℝ[X] := C (((2:ℝ)^h) ^ eExp h M) * (X - C ((2:ℝ)^h)) with hD1
  have hid1 : Ppoly h * R1.2 - Qpoly h * R1.1 = X ^ M * D1 := by rw [hR1id, hD1]; ring
  have hD1ne : D1 ≠ 0 :=
    mul_ne_zero (C_ne_zero.mpr (pow_ne_zero _ ha0)) (X_sub_C_ne_zero _)
  set Hyp := LinearMap.range (Theta h R1.1 R1.2 N (δ + 1)) with hHyp_def
  have hHyp : ∀ R, R ∈ Hyp ↔ R ∈ kernelK h M L ∧ (Epoly h M R).eval ((2:ℝ)^h) = 0 := by
    intro R
    rw [hHyp_def, mem_range_Theta h M L h1 hLp R1.1 R1.2 D1 (δ + 1) (by omega) hid1
      (by omega) (by omega)]
    constructor
    · rintro ⟨hd1, hd2, g, hg, hfg⟩
      refine ⟨⟨hd1, hd2, (contact_iff h M (by omega) R).mpr ⟨D1 * g, by rw [hfg]; ring⟩⟩, ?_⟩
      rw [Epoly_of_eq h M R (D1 * g) (by rw [hfg]; ring), hD1]
      simp
    · rintro ⟨⟨hd1, hd2, hc⟩, hE0⟩
      rw [contact_iff h M (by omega)] at hc
      obtain ⟨g, hgd, hg⟩ := dvd_to_g (e := δ + 1) hc
        (by have := natDeg_f_le h L R hd1 hd2; omega)
      rw [Epoly_of_eq h M R g hg] at hE0
      have hroot : (X - C ((2:ℝ)^h)) * (g /ₘ (X - C ((2:ℝ)^h))) = g :=
        mul_divByMonic_eq_iff_isRoot.mpr hE0
      have hg'd : (g /ₘ (X - C ((2:ℝ)^h))).natDegree ≤ δ := by
        rw [natDegree_divByMonic _ (monic_X_sub_C _), natDegree_X_sub_C]; omega
      refine ⟨hd1, hd2, C (((2:ℝ)^h) ^ eExp h M)⁻¹ * (g /ₘ (X - C ((2:ℝ)^h))),
        degLT_of_natDegree_lt ((natDegree_C_mul_le _ _).trans_lt (by omega)), ?_⟩
      have hcc : C (((2:ℝ)^h) ^ eExp h M) * C (((2:ℝ)^h) ^ eExp h M)⁻¹ = 1 := by
        rw [← C_mul, mul_inv_cancel₀ (pow_ne_zero _ ha0), C_1]
      rw [hg, hD1]
      conv_lhs => rw [← hroot]
      linear_combination (-(X ^ M * (X - C ((2:ℝ)^h)) * (g /ₘ (X - C ((2:ℝ)^h))))) * hcc
  have hPQK : (Ppoly h, Qpoly h) ∈ kernelK h M L := by
    refine ⟨by show (Ppoly h).natDegree ≤ L; omega, by show (Qpoly h).natDegree ≤ L; omega,
      (contact_iff h M (by omega) _).mpr ?_⟩
    show X ^ M ∣ Ppoly h * Qpoly h - Qpoly h * Ppoly h
    rw [show Ppoly h * Qpoly h - Qpoly h * Ppoly h = 0 by ring]; exact dvd_zero _
  have hPQmem : (Ppoly h, Qpoly h) ∈ Hyp := by
    rw [hHyp]
    refine ⟨hPQK, ?_⟩
    rw [Epoly_of_eq h M _ 0 (by simp; ring)]; simp
  have hone : (1 : ℝ[X]) ∈ degreeLT ℝ (δ + 1) := by
    rw [mem_degreeLT, degree_one]; exact_mod_cast Nat.succ_pos δ
  have hR1mem : R1 ∈ Hyp := ⟨(0, ⟨1, hone⟩), by rw [Theta_apply]; simp⟩
  have hR1K : R1 ∈ kernelK h M L := ((hHyp R1).mp hR1mem).1
  -- the spans
  have hS : ∀ T : ℝ, Hstar h M ≤ T →
      2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * T < Cconst h →
      spanS h M L T = Hyp := by
    intro T hT hb
    apply le_antisymm
    · rw [spanS, Submodule.span_le]
      rintro R ⟨hRK, hRint, hRT⟩
      exact (hHyp R).mpr ⟨hRK, E_eval_zero h M δ h1 (by omega) T R hRK hRint hRT hb⟩
    · rintro R ⟨⟨t, g⟩, rfl⟩
      rw [Theta_apply]
      have e : (Ppoly h * (t : ℝ[X]) + (g : ℝ[X]) * R1.1, Qpoly h * (t : ℝ[X]) + (g : ℝ[X]) * R1.2)
          = ((t : ℝ[X]) * Ppoly h, (t : ℝ[X]) * Qpoly h) + ((g : ℝ[X]) * R1.1, (g : ℝ[X]) * R1.2) := by
        simp only [Prod.mk_add_mk]; congr 1 <;> ring
      rw [e]
      apply add_mem
      · apply pair_mul_mem_span (N := N) (natDegree_lt_of_degLT (mem_degreeLT.mp t.2) (by omega))
        intro j hj
        apply Submodule.subset_span
        exact gen_shift h M L (by omega) T (Ppoly h, Qpoly h) j hPQK
          ⟨by show (Ppoly h).natDegree + j ≤ L; omega, by show (Qpoly h).natDegree + j ≤ L; omega⟩
          (isIntRow_PQ h)
          (height_PQ h T ((Hstar_ge h M).trans hT))
      · apply pair_mul_mem_span (N := δ + 1) (natDegree_lt_of_degLT (mem_degreeLT.mp g.2) (by omega))
        intro j hj
        apply Submodule.subset_span
        exact gen_shift h M L (by omega) T R1 j hR1K ⟨by omega, by omega⟩ hR1int
          (fun i => ⟨(hR1H i).1.trans hT, (hR1H i).2.trans hT⟩)
  -- the conclusions for the hyperplane
  have hHC : HyperplaneConclusions h M δ Hyp := by
    refine ⟨hHyp, ?_, ?_, ?_⟩
    · rw [hHyp_def, finrank_range_Theta h M R1.1 R1.2 D1 N (δ + 1) hD1ne hid1]
      push_cast
      omega
    · unfold formalRank
      have hm1 : (algebraMap ℝ[X] (RatFunc ℝ) (Ppoly h), algebraMap ℝ[X] (RatFunc ℝ) (Qpoly h)) ∈
          Submodule.span (RatFunc ℝ) ((fun R : ℝ[X] × ℝ[X] =>
            ((algebraMap ℝ[X] (RatFunc ℝ) R.1, algebraMap ℝ[X] (RatFunc ℝ) R.2) :
              RatFunc ℝ × RatFunc ℝ)) '' (Hyp : Set (ℝ[X] × ℝ[X]))) :=
        Submodule.subset_span ⟨(Ppoly h, Qpoly h), hPQmem, rfl⟩
      have hm2 : (algebraMap ℝ[X] (RatFunc ℝ) R1.1, algebraMap ℝ[X] (RatFunc ℝ) R1.2) ∈
          Submodule.span (RatFunc ℝ) ((fun R : ℝ[X] × ℝ[X] =>
            ((algebraMap ℝ[X] (RatFunc ℝ) R.1, algebraMap ℝ[X] (RatFunc ℝ) R.2) :
              RatFunc ℝ × RatFunc ℝ)) '' (Hyp : Set (ℝ[X] × ℝ[X]))) :=
        Submodule.subset_span ⟨R1, hR1mem, rfl⟩
      have hne : C (((2:ℝ)^h) ^ eExp h M) * X ^ M * (X - C ((2:ℝ)^h)) ≠ 0 := by
        intro h0; rw [h0, natDegree_zero] at hRHS; omega
      have hdet : algebraMap ℝ[X] (RatFunc ℝ) (Ppoly h) * algebraMap ℝ[X] (RatFunc ℝ) R1.2
          - algebraMap ℝ[X] (RatFunc ℝ) (Qpoly h) * algebraMap ℝ[X] (RatFunc ℝ) R1.1 ≠ 0 := by
        rw [← map_mul, ← map_mul, ← map_sub, hR1id]
        exact (map_ne_zero_iff _ (RatFunc.algebraMap_injective ℝ)).mpr hne
      exact finrank_two_of_det _ hm1 hm2 hdet
    · intro q hq0 hqa
      unfold Collatz.L941.evalRank
      have hm1 : ((Ppoly h).eval q, (Qpoly h).eval q) ∈
          Hyp.map ((Polynomial.leval q).prodMap (Polynomial.leval q)) :=
        ⟨(Ppoly h, Qpoly h), hPQmem, rfl⟩
      have hm2 : (R1.1.eval q, R1.2.eval q) ∈
          Hyp.map ((Polynomial.leval q).prodMap (Polynomial.leval q)) :=
        ⟨R1, hR1mem, rfl⟩
      have hdet : (Ppoly h).eval q * R1.2.eval q - (Qpoly h).eval q * R1.1.eval q ≠ 0 := by
        have := congrArg (eval q) hR1id
        simp only [eval_sub, eval_mul, eval_C, eval_pow, eval_X] at this
        rw [this]
        exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ ha0) (pow_ne_zero _ hq0))
          (sub_ne_zero.mpr hqa)
      exact finrank_two_of_det _ hm1 hm2 hdet
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro R hR
    obtain ⟨hd1, hd2, hc⟩ := hR
    rw [contact_iff h M (by omega)] at hc
    obtain ⟨g, hgd, hg⟩ := dvd_to_g (e := δ + 1) hc
      (by have := natDeg_f_le h L R hd1 hd2; omega)
    rw [Epoly_of_eq h M R g hg]
    exact ⟨hg.symm, hgd⟩
  · rw [hK, finrank_range_Theta h M AE BE 1 N (δ + 2) one_ne_zero hEid]
    push_cast
    omega
  · intro T hT hb
    rw [hS T hT hb]; exact hHC
  · refine ⟨R1, ⟨rfl, isIntRow_PQ h, hR1int, ?_, ?_, height_PQ h _ (Hstar_ge h M), hR1H,
      hPQK.2.2, hR1K.2.2⟩, hR1id⟩
    · unfold rowDeg; simp only; rw [hPd, hQd]; omega
    · unfold rowDeg; rw [hR1d1]; omega
  · intro F H V hH hF hb hSV hVS
    have hH0 : 0 ≤ H := (le_trans (by positivity) (Hstar_ge h M)).trans hH
    have hFH : H ≤ F * H := by nlinarith
    have hb1 : 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * H < Cconst h := by
      refine lt_of_le_of_lt ?_ hb
      exact mul_le_mul_of_nonneg_left hFH (by positivity)
    have hV : V = Hyp := le_antisymm (hVS.trans (hS (F * H) (hH.trans hFH) hb).le)
      ((hS H hH hb1).ge.trans hSV)
    rw [hV]; exact hHC

/-! ## the logarithmic family -/

lemma pow_ge_sq (n : ℕ) (hn : 13 ≤ n) : 16 * (n + 6) ^ 2 ≤ 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih => rw [pow_succ 2 n]; nlinarith

lemma Mfam_spec (n : ℕ) :
    16 * 2 ^ n ≤ Mfam n * (n + 6) ∧ Mfam n * (n + 6) < 16 * 2 ^ n + (n + 6) := by
  have hpos : (0:ℚ) < (n:ℚ) + 6 := by positivity
  have h1 := Nat.le_ceil ((16 * 2 ^ n : ℚ) / (n + 6))
  have h2 := Nat.ceil_lt_add_one (show (0:ℚ) ≤ (16 * 2 ^ n : ℚ) / (n + 6) by positivity)
  unfold Mfam
  set c := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊
  rw [div_le_iff₀ hpos] at h1
  have h2' : (c : ℚ) * (n + 6) < 16 * 2 ^ n + (n + 6) := by
    have := (lt_div_iff₀ hpos).mp (show (c:ℚ) - 1 < (16 * 2 ^ n : ℚ) / (n + 6) by linarith)
    linarith [show ((c:ℚ) - 1) * (n + 6) = c * (n + 6) - (n + 6) by ring]
  constructor
  · exact_mod_cast h1
  · exact_mod_cast h2'

lemma Mfam_le (m : ℕ) (hm : 10 ≤ m) : Mfam m ≤ 2 ^ m := by
  obtain ⟨-, h2⟩ := Mfam_spec m
  by_contra hc
  push Not at hc
  have : (2 ^ m + 1) * (m + 6) ≤ Mfam m * (m + 6) := Nat.mul_le_mul_right _ hc
  have h3 : 2 ^ m * 16 ≤ 2 ^ m * (m + 6) := Nat.mul_le_mul (le_refl _) (by omega)
  nlinarith

lemma L0fam_spec (n : ℕ) (hM : 2 ≤ Mfam n) :
    L0fam n % 2 = Mfam n % 2 ∧ L0fam n ≤ 5 * Mfam n / 8 ∧ 5 * Mfam n / 8 ≤ L0fam n + 1 := by
  have hs : L0fam n % 2 = Mfam n % 2 := by
    unfold L0fam
    by_cases hpar : (5 * Mfam n / 8) % 2 = Mfam n % 2
    · exact Nat.findGreatest_spec (P := fun x => x % 2 = Mfam n % 2) (le_refl _) hpar
    · obtain ⟨k, hk⟩ : ∃ k, 5 * Mfam n / 8 = k + 1 := ⟨5 * Mfam n / 8 - 1, by omega⟩
      have hk2 : (k + 1) % 2 ≠ Mfam n % 2 := by rw [← hk]; exact hpar
      have hk3 : k % 2 = Mfam n % 2 := by
        rcases Nat.mod_two_eq_zero_or_one k with h0 | h0 <;>
          rcases Nat.mod_two_eq_zero_or_one (Mfam n) with h1 | h1
        · rw [h0, h1]
        · exfalso; apply hk2; rw [h1, Nat.succ_mod_two_eq_one_iff]; exact h0
        · exfalso; apply hk2; rw [h1, Nat.succ_mod_two_eq_zero_iff]; exact h0
        · rw [h0, h1]
      exact Nat.findGreatest_spec (P := fun x => x % 2 = Mfam n % 2) (m := k)
        (by omega) hk3
  have hle : L0fam n ≤ 5 * Mfam n / 8 := Nat.findGreatest_le _
  refine ⟨hs, hle, ?_⟩
  by_contra hc
  push Not at hc
  have := Nat.findGreatest_is_greatest (P := fun x => x % 2 = Mfam n % 2)
    (n := 5 * Mfam n / 8) (k := L0fam n + 2) (by unfold L0fam at *; omega) (by omega)
  exact this (by omega)

lemma qfam_bounds (n : ℕ) : 0 < qfam n ∧ qfam n ≤ 1 / 4 := by
  unfold qfam
  set k := Nat.log 2 (3 ^ (n + 6))
  have hk : 2 ^ k ≤ 3 ^ (n + 6) := Nat.pow_log_le_self 2 (by positivity)
  have h4 : 4 * 2 ^ (k - 2) ≤ 3 ^ (n + 6) := by
    rcases Nat.lt_or_ge k 2 with hk2 | hk2
    · rw [Nat.sub_eq_zero_of_le hk2.le, pow_zero, mul_one]
      calc 4 ≤ 3 ^ 2 := by norm_num
        _ ≤ 3 ^ (n + 6) := Nat.pow_le_pow_right (by norm_num) (by omega)
    · calc 4 * 2 ^ (k - 2) = 2 ^ k := by
            rw [show k = (k - 2) + 2 by omega, pow_add]; norm_num; ring
        _ ≤ _ := hk
  have h4' : (4:ℝ) * 2 ^ (k - 2) ≤ 3 ^ (n + 6) := by exact_mod_cast h4
  refine ⟨by positivity, ?_⟩
  rw [div_le_iff₀ (by positivity)]
  linarith

lemma PQ_ratio (h : ℕ) (q : ℝ) (hq : 0 < q) (hq4 : q ≤ 1 / 4) :
    1 ≤ (Ppoly h).eval q / (Qpoly h).eval q ∧ (Ppoly h).eval q / (Qpoly h).eval q < 2 := by
  have e1 : (1 - q) * (Pg ℝ h).eval q = (Qg ℝ h).eval q + q * (G2 ℝ h).eval q := by
    have := congrArg (eval q) (P_rel (R := ℝ) h)
    simpa using this
  have e2 : (2 * q - 1) * (G2 ℝ h).eval q = (2:ℝ) ^ h * q ^ h - 1 := by
    have := congrArg (eval q) (G2_rel (R := ℝ) h)
    simpa using this
  have e3 : (Qg ℝ h).eval q = 1 - ((2:ℝ) ^ h * q ^ h) * q ^ (h + 1) := by
    unfold Qg; simp only [eval_sub, eval_one, eval_mul, eval_C, eval_pow, eval_X]; ring
  rw [Ppoly_eq, Qpoly_eq]
  set P := (Pg ℝ h).eval q
  set Q := (Qg ℝ h).eval q
  set G := (G2 ℝ h).eval q
  set t := (2:ℝ) ^ h * q ^ h with ht
  set s := q ^ (h + 1) with hs
  have ht0 : 0 < t := by positivity
  have ht1 : t ≤ 1 := by
    rw [ht, ← mul_pow]; exact pow_le_one₀ (by positivity) (by linarith)
  have hs0 : 0 < s := by positivity
  have hs1 : s ≤ q := by
    rw [hs, pow_succ]
    exact mul_le_of_le_one_left hq.le (pow_le_one₀ hq.le (by linarith))
  have hQ0 : 0 < Q := by rw [e3]; nlinarith
  have hG0 : 0 ≤ G := by
    have : (1 - 2 * q) * G = 1 - t := by linear_combination -e2
    nlinarith
  have hP0 : 0 < P := by nlinarith
  have hkey : (1 - q) * (1 - 2 * q) * P = (1 - 2 * q) * Q + q * (1 - t) := by
    linear_combination (1 - 2 * q) * e1 - q * e2
  have hmain : q * (1 - t) < (1 - 2 * q) ^ 2 * Q := by
    have h1 : q ≤ (1 - 2 * q) ^ 2 := by nlinarith
    have h2 : 0 ≤ 1 - t * s := by nlinarith
    have h3 : q * (1 - t * s) ≤ (1 - 2 * q) ^ 2 * (1 - t * s) := mul_le_mul_of_nonneg_right h1 h2
    have h4 : 0 < q * t * (1 - s) := by
      apply mul_pos (mul_pos hq ht0); linarith
    rw [e3]; nlinarith
  constructor
  · rw [le_div_iff₀ hQ0]; nlinarith
  · rw [div_lt_iff₀ hQ0]
    by_contra hc
    push Not at hc
    have hpos : 0 ≤ (1 - q) * (1 - 2 * q) := by nlinarith
    have := mul_le_mul_of_nonneg_left hc hpos
    nlinarith

lemma logb23 : 3 / 2 ≤ Real.logb 2 3 ∧ Real.logb 2 3 ≤ 2 := by
  have hl2 : 0 < Real.log 2 := Real.log_pos one_lt_two
  constructor
  · rw [Real.logb, le_div_iff₀ hl2]
    have : Real.log 8 ≤ Real.log 9 := Real.log_le_log (by norm_num) (by norm_num)
    rw [show (8:ℝ) = 2 ^ 3 by norm_num, show (9:ℝ) = 3 ^ 2 by norm_num, Real.log_pow,
      Real.log_pow] at this
    push_cast at this; linarith
  · rw [Real.logb, div_le_iff₀ hl2]
    have : Real.log 3 ≤ Real.log 4 := Real.log_le_log (by norm_num) (by norm_num)
    rw [show (4:ℝ) = 2 ^ 2 by norm_num, Real.log_pow] at this
    push_cast at this; linarith

lemma Cconst_ge (h : ℕ) (h1 : 1 ≤ h) :
    (2:ℝ) ^ ((h:ℝ) * (h + 1) - 2 * h - 2) ≤ Cconst h := by
  have ha : (2:ℝ) ≤ 2 ^ h := by simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) h1
  have hA : (2:ℝ) ≤ 2 ^ (h * (h + 1)) := by
    simpa using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) (by nlinarith : 1 ≤ h * (h + 1))
  have hrw : (2:ℝ) ^ ((h:ℝ) * (h + 1) - 2 * h - 2)
      = (2:ℝ) ^ (h * (h + 1)) / (4 * ((2:ℝ) ^ h) ^ 2) := by
    rw [show (h:ℝ) * (h + 1) - 2 * h - 2 = ((h * (h + 1) : ℕ) : ℝ) - ((2 * h + 2 : ℕ) : ℝ) by
      push_cast; ring, Real.rpow_sub (by norm_num), Real.rpow_natCast, Real.rpow_natCast]
    congr 1
    rw [← pow_mul, pow_add]; ring_nf
  rw [hrw]
  unfold Cconst
  have hden : 0 < ((2:ℝ) ^ h - 1) * (2 * 2 ^ h - 1) := by
    apply mul_pos <;> linarith
  rw [div_le_div_iff₀ (by positivity) hden]
  have hden2 : ((2:ℝ) ^ h - 1) * (2 * 2 ^ h - 1) ≤ 2 * ((2:ℝ) ^ h) ^ 2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hden2 (by positivity : (0:ℝ) ≤ 2 ^ (h * (h + 1)))]

set_option maxHeartbeats 2000000 in
theorem family (δ : ℕ → ℕ) (F H : ℕ → ℝ) (hfh : FamilyHyp δ F H) :
    ∀ᶠ n in atTop,
      Admissible (hfam n) (Mfam n) (δ n) ∧ L0fam n = L0 (hfam n) (Mfam n) ∧
      Hstar (hfam n) (Mfam n) ≤ H n ∧
      2 * (((2 * hfam n + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ hfam n) ^ (δ n + 2) * (F n * H n) <
        Cconst (hfam n) ∧
      ∃ R₁ : ℝ[X] × ℝ[X],
        PricedPair (hfam n) (Mfam n) (Ppoly (hfam n), Qpoly (hfam n)) R₁ ∧
        (Ppoly (hfam n), Qpoly (hfam n)) ∈
          spanS (hfam n) (Mfam n) (L0 (hfam n) (Mfam n) + δ n) (H n) ∧
        R₁ ∈ spanS (hfam n) (Mfam n) (L0 (hfam n) (Mfam n) + δ n) (H n) ∧
        (∀ y u : ℝ, u ≠ 1 →
          y * (Qpoly (hfam n)).eval (qfam n) + (1 - u) * (Ppoly (hfam n)).eval (qfam n) ≠ 0 ∨
          y * R₁.2.eval (qfam n) + (1 - u) * R₁.1.eval (qfam n) ≠ 0) ∧
        1 ≤ (Ppoly (hfam n)).eval (qfam n) / (Qpoly (hfam n)).eval (qfam n) ∧
        (Ppoly (hfam n)).eval (qfam n) / (Qpoly (hfam n)).eval (qfam n) < 2 := by
  obtain ⟨hF, hH, hδ, hFO, hHo⟩ := hfh
  obtain ⟨K, hK⟩ := hFO.bound
  have hδ' := hδ.bound (show (0:ℝ) < 1 / 64 by norm_num)
  have hHo' := hHo.bound (show (0:ℝ) < 1 / 16 by norm_num)
  filter_upwards [hK, hδ', hHo', eventually_ge_atTop (max 13 ⌈64 * (|K| + 8)⌉₊)]
    with n hKn hδn hHn hn
  have hn13 : 13 ≤ n := le_of_max_le_left hn
  have hnK : ⌈64 * (|K| + 8)⌉₊ ≤ n := le_of_max_le_right hn
  obtain ⟨hM1, hM2⟩ := Mfam_spec n
  have hsq := pow_ge_sq n hn13
  have hM256 : 256 * (n + 6) ≤ Mfam n := by
    have : 256 * (n + 6) * (n + 6) ≤ Mfam n * (n + 6) := by nlinarith
    exact Nat.le_of_mul_le_mul_right this (by omega)
  obtain ⟨hpar, hLle, hLge⟩ := L0fam_spec n (by omega)
  have hh2 : 2 * hfam n + L0fam n = Mfam n := by unfold hfam; omega
  have hh16a : 3 * Mfam n ≤ 16 * hfam n := by omega
  have hh16b : 16 * hfam n ≤ 3 * Mfam n + 15 := by omega
  have hm0 : (0:ℝ) ≤ (Mfam n : ℝ) := by positivity
  have hm256 : 256 * ((n:ℝ) + 6) ≤ (Mfam n : ℝ) := by exact_mod_cast hM256
  have hmK : 64 * (|K| + 8) ≤ (Mfam n : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast hnK.trans (by omega : n ≤ Mfam n))
  rw [Real.norm_eq_abs, Real.norm_eq_abs, Nat.abs_cast, Nat.abs_cast] at hδn
  have hδnat : 64 * δ n ≤ Mfam n := by
    have : (64:ℝ) * (δ n) ≤ Mfam n := by linarith
    exact_mod_cast this
  have hadm : Admissible (hfam n) (Mfam n) (δ n) := ⟨by omega, by omega, by unfold L0; omega⟩
  have hL0eq : L0fam n = L0 (hfam n) (Mfam n) := by unfold L0; omega
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg hm0] at hKn
  rw [Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_nonneg (by positivity : (0:ℝ) ≤ (Mfam n : ℝ) * ((n:ℝ) + 6))] at hHn
  have hlog3 : Real.logb 2 ((3:ℝ) ^ (n + 6)) = ((n:ℝ) + 6) * Real.logb 2 3 := by
    rw [Real.logb_pow]; push_cast; ring
  rw [hlog3] at hHn
  obtain ⟨hH1, hH2⟩ := abs_le.mp hHn
  obtain ⟨hL3a, hL3b⟩ := logb23
  have hhr1 : 3 * (Mfam n : ℝ) ≤ 16 * (hfam n : ℝ) := by exact_mod_cast hh16a
  have hhr2 : 16 * (hfam n : ℝ) ≤ 3 * (Mfam n : ℝ) + 15 := by exact_mod_cast hh16b
  have hδr : 64 * (δ n : ℝ) ≤ (Mfam n : ℝ) := by exact_mod_cast hδnat
  set h := hfam n with hh
  set M := Mfam n with hMdef
  set m : ℝ := (M : ℝ) with hmdef
  set lH := Real.logb 2 (H n) with hlH
  set lF := Real.logb 2 (F n) with hlF
  set d : ℝ := (n:ℝ) + 6 with hd
  set L3 := Real.logb 2 3 with hL3
  have hd19 : (19:ℝ) ≤ d := by
    have : (13:ℝ) ≤ n := by exact_mod_cast hn13
    linarith
  have hmd : 0 ≤ m * d := by positivity
  have hlH1 : 5 / 16 * (m * d) ≤ lH := by nlinarith [mul_le_mul_of_nonneg_left hL3a hmd]
  have hlH2 : lH ≤ 9 / 16 * (m * d) := by nlinarith [mul_le_mul_of_nonneg_left hL3b hmd]
  have hlF2 : lF ≤ |K| * m :=
    (le_abs_self lF).trans (hKn.trans (mul_le_mul_of_nonneg_right (le_abs_self K) hm0))
  -- `H_* ≤ H`
  have he4 : eExp h M ≤ 4 := by
    unfold eExp; apply Nat.le_of_lt_succ; rw [Nat.div_lt_iff_lt_mul (by omega)]; omega
  have hHs1 : Hstar h M ≤ (2:ℝ) ^ (8 * h + 5) := by
    unfold Hstar
    have hp : (((2 * h + 1 : ℕ) : ℝ) + 1) ≤ (2:ℝ) ^ (2 * h + 2) := by
      have h' : ((2 * h + 2 : ℕ) : ℝ) < (2:ℝ) ^ (2 * h + 2) := by
        exact_mod_cast Nat.lt_two_pow_self
      push_cast at h' ⊢; linarith
    have hq : ((2:ℝ) ^ h) ^ (eExp h M + 2) ≤ (2:ℝ) ^ (6 * h) := by
      rw [← pow_mul]
      exact pow_le_pow_right₀ (by norm_num)
        (by calc h * (eExp h M + 2) ≤ h * 6 := Nat.mul_le_mul_left h (by omega)
              _ = 6 * h := by ring)
    calc 8 * (((2 * h + 1 : ℕ) : ℝ) + 1) * ((2:ℝ) ^ h) ^ (eExp h M + 2)
        ≤ 8 * (2:ℝ) ^ (2 * h + 2) * (2:ℝ) ^ (6 * h) := by gcongr
      _ = (2:ℝ) ^ (8 * h + 5) := by ring
  have hHs2 : (2:ℝ) ^ (8 * h + 5) ≤ H n := by
    rw [← Real.rpow_logb (by norm_num : (0:ℝ) < 2) (by norm_num) (hH n), ← hlH,
      ← Real.rpow_natCast]
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    push_cast
    nlinarith [mul_le_mul_of_nonneg_left hd19 hm0]
  have hHstar : Hstar h M ≤ H n := hHs1.trans hHs2
  -- the main inequality
  have hFn : F n = (2:ℝ) ^ lF := (Real.rpow_logb (by norm_num) (by norm_num) (hF n)).symm
  have hHn' : H n = (2:ℝ) ^ lH := (Real.rpow_logb (by norm_num) (by norm_num) (hH n)).symm
  have hpow1 : ((2:ℝ) ^ h) ^ (δ n + 2) = (2:ℝ) ^ ((h:ℝ) * ((δ n : ℝ) + 2)) := by
    rw [← pow_mul, ← Real.rpow_natCast]; push_cast; ring_nf
  have hc1 : 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) < (2:ℝ) ^ (2 * (h:ℝ) + 4) := by
    have h' : ((2 * h + 3 : ℕ) : ℝ) < (2:ℝ) ^ (2 * h + 3) := by
      exact_mod_cast Nat.lt_two_pow_self
    rw [show 2 * (h:ℝ) + 4 = ((2 * h + 4 : ℕ) : ℝ) by push_cast; ring, Real.rpow_natCast,
      pow_succ]
    push_cast at h' ⊢; linarith
  have hXY : (2 * (h:ℝ) + 4) + ((h:ℝ) * ((δ n:ℝ) + 2) + lF + lH)
      < (h:ℝ) * (h + 1) - 2 * h - 2 := by
    have hh0 : (0:ℝ) ≤ h := by positivity
    have hδ0 : (0:ℝ) ≤ δ n := by positivity
    have hhm : (h:ℝ) ≤ m / 4 := by linarith
    have p1 : 3 * m * (3 * m) ≤ 16 * (h:ℝ) * (16 * h) :=
      mul_self_le_mul_self (by positivity) hhr1
    have p2 : (h:ℝ) * (δ n) ≤ (m / 4) * (m / 64) :=
      mul_le_mul hhm (by linarith) hδ0 (by positivity)
    have p3 : m * d ≤ m * (m / 256) := mul_le_mul_of_nonneg_left (by linarith) hm0
    have p4 : 64 * (|K| + 8) * m ≤ m * m := mul_le_mul_of_nonneg_right hmK hm0
    have p5 : 0 ≤ |K| * m := mul_nonneg (abs_nonneg K) hm0
    nlinarith
  refine ⟨hadm, hL0eq, hHstar, ?_, ?_⟩
  · calc 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ n + 2) * (F n * H n)
        = 2 * (((2 * h + 1 : ℕ) : ℝ) + 2) *
            ((2:ℝ) ^ ((h:ℝ) * ((δ n : ℝ) + 2)) * (2:ℝ) ^ lF * (2:ℝ) ^ lH) := by
          rw [hpow1, ← hFn, ← hHn']; ring
      _ < (2:ℝ) ^ (2 * (h:ℝ) + 4) *
            ((2:ℝ) ^ ((h:ℝ) * ((δ n : ℝ) + 2)) * (2:ℝ) ^ lF * (2:ℝ) ^ lH) :=
          mul_lt_mul_of_pos_right hc1 (by positivity)
      _ = (2:ℝ) ^ ((2 * (h:ℝ) + 4) + ((h:ℝ) * ((δ n:ℝ) + 2) + lF + lH)) := by
          rw [Real.rpow_add two_pos (2 * (h:ℝ) + 4) ((h:ℝ) * ((δ n:ℝ) + 2) + lF + lH),
            Real.rpow_add two_pos ((h:ℝ) * ((δ n:ℝ) + 2) + lF) lH,
            Real.rpow_add two_pos ((h:ℝ) * ((δ n:ℝ) + 2)) lF]
      _ < (2:ℝ) ^ ((h:ℝ) * (h + 1) - 2 * h - 2) :=
          Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hXY
      _ ≤ Cconst h := Cconst_ge h (by omega)
  · obtain ⟨-, -, -, ⟨R1, hpp, hR1id⟩, -⟩ := part1 h M (δ n) hadm
    have hpp' := hpp
    obtain ⟨-, -, hint1, -, hrow1, -, hhgt1, hc0, hc1'⟩ := hpp'
    have hPd := natDegree_Ppoly h
    have hQd := natDegree_Qpoly h
    have hL0' : L0 h M = M - 2 * h := by unfold L0; omega
    unfold rowDeg at hrow1
    obtain ⟨hq0, hq4⟩ := qfam_bounds n
    have ha4 : (4:ℝ) ≤ 2 ^ h := by
      calc (4:ℝ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ h := pow_le_pow_right₀ (by norm_num) (by omega)
    refine ⟨R1, hpp, ?_, ?_, ?_, PQ_ratio h (qfam n) hq0 hq4⟩
    · apply Submodule.subset_span
      refine ⟨⟨?_, ?_, hc0⟩, isIntRow_PQ h, height_PQ h (H n) ((Hstar_ge h M).trans hHstar)⟩
      · show (Ppoly h).natDegree ≤ L0 h M + δ n; omega
      · show (Qpoly h).natDegree ≤ L0 h M + δ n; omega
    · apply Submodule.subset_span
      refine ⟨⟨?_, ?_, hc1'⟩, hint1, fun i => ⟨(hhgt1 i).1.trans hHstar, (hhgt1 i).2.trans hHstar⟩⟩
      · have := le_max_left R1.1.natDegree R1.2.natDegree; omega
      · have := le_max_right R1.1.natDegree R1.2.natDegree; omega
    · intro y u hu
      by_contra hcon
      push Not at hcon
      obtain ⟨e1, e2⟩ := hcon
      have hdet := congrArg (eval (qfam n)) hR1id
      simp only [eval_sub, eval_mul, eval_C, eval_pow, eval_X] at hdet
      have h0 : (1 - u) * ((Ppoly h).eval (qfam n) * R1.2.eval (qfam n)
          - (Qpoly h).eval (qfam n) * R1.1.eval (qfam n)) = 0 := by
        linear_combination R1.2.eval (qfam n) * e1 - (Qpoly h).eval (qfam n) * e2
      rw [hdet] at h0
      have hne : ((2:ℝ) ^ h) ^ eExp h M * qfam n ^ M * (qfam n - 2 ^ h) ≠ 0 :=
        mul_ne_zero (mul_ne_zero (by positivity) (pow_ne_zero _ hq0.ne'))
          (by intro h0'; linarith)
      rcases mul_eq_zero.mp h0 with h1 | h1
      · exact hu (by linarith)
      · exact hne h1

theorem windows1 : ∃ N : ℕ, ∀ m n : ℕ, N ≤ m → m < n → 2 ^ m + (Mfam m - 1) ≤ 2 ^ n := by
  refine ⟨10, fun m n hm hmn => ?_⟩
  have h1 := Mfam_le m hm
  have h2 : 2 ^ (m + 1) ≤ 2 ^ n := Nat.pow_le_pow_right (by norm_num) hmn
  rw [pow_succ] at h2
  omega

theorem windows2 : ∃ w : ℕ → Bool, ∀ᶠ n in atTop,
    ∀ i < Mfam n - 1, w (2 ^ n + i) = transBit (hfam n) i := by
  refine ⟨fun x => transBit (hfam (Nat.log 2 x)) (x - 2 ^ Nat.log 2 x), ?_⟩
  filter_upwards [eventually_ge_atTop 10] with n hn
  intro i hi
  have h1 := Mfam_le n hn
  have hlog : Nat.log 2 (2 ^ n + i) = n := by
    rw [Nat.log_eq_iff (Or.inr ⟨by norm_num, by positivity⟩)]
    constructor
    · omega
    · rw [pow_succ]; omega
  simp only [hlog, Nat.add_sub_cancel_left]

end

/-- The claim: `statement`. -/
theorem claim : statement := by
  unfold statement
  exact ⟨fun h M δ hadm => part1 h M δ hadm, fun δ F H hfh => family δ F H hfh,
    windows1, windows2⟩

end Collatz.L941
