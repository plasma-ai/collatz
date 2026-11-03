/-
Collatz/G1Tower/L756_RenewalDegreePrice/Proof.lean -- proof of claim
L756.

Wiki claim: wiki/theory/g1_tower/L756_renewal_degree_price (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Upper price (`upperPart_proved`): the weighted-row construction
  `weightedV` turns a nonzero integer kernel vector of a box system
  (`box_kernel`, a pigeonhole count against `H^(s+1)`) into a renewal row
  `V`, `U = lowPart N (V * S_M)`, with the coefficient bounds
  `weightedV_sPoly_low/high` and `contact_height_from_bounds`; at the
  logarithmic scales the exponent budget (`scale_bounds`,
  `exponent_budget`) gives `asympPart_proved`.
* Period pair (`cheapPart_proved`): the periodic word has the closed
  period numerator and denominator `1 - 2^h z^p`; contact at every order,
  primitivity, `ℚ`-coprimality (via a common-root argument over `ℂ`),
  height `2^h` and the relative escape bound (`perDen_escape`) are
  computed directly.
* Lower price (`lowerPart_proved`): a pair not sharing the period
  function has a cross-determinant `P B - Q A_s = z^k T` with
  `deg T < t` after cancellation (`residual_after_cancellation`); an
  irreducible binomial `z^t - 2^h` (`two_pow_binomial_irreducible`) and
  its norm (`auxiliary_norm_lower`, `auxiliary_norm_divisibility`) give
  the lower bound `small_residual_lower_bound` on every height.
* Consequences of the lower price: renewal rows do not share the period
  function (`renewal_not_sharing`), whence `lowerRenewalPart_of_lowerPart`;
  the window estimates (`window_data`, `lowerBd_window_estimate`,
  `eventual_lowerBd_afford`) give `windowPart_of_lowerPart`.
* Span (`spanPart_proved`): affordable pairs share the period function
  (`affordable_sharing`), so their coefficient vectors lie in the image of
  the injective linear map `periodMap` from `ℚ^(L - p + 1)`
  (`periodMap_injective`, `sharing_in_period_range`), and the shifted
  period pairs are affordable (`affordable_period_shift`), so the span is
  exactly that image (`period_span_finrank`).
* The claim assembles the seven parts.
-/
import Collatz.G1Tower.L756_RenewalDegreePrice.Statement

open Polynomial Finset

set_option linter.unusedSimpArgs false
set_option linter.unnecessarySeqFocus false
set_option maxRecDepth 2048

namespace Collatz.L756

lemma cSeq_pos (b : ℕ → ℕ) (i : ℕ) : 0 < cSeq b i := by
  induction i with
  | zero => simp [cSeq]
  | succ i ih => simpa [cSeq] using Nat.mul_pos (by positivity : 0 < 2 ^ b i) ih

lemma cSeq_eq_pow (b : ℕ → ℕ) (i : ℕ) :
    cSeq b i = 2 ^ (∑ j ∈ range i, b j) := by
  induction i with
  | zero => simp [cSeq]
  | succ i ih => simp [cSeq, ih, sum_range_succ, pow_add, mul_comm]

lemma cSeq_mono (b : ℕ → ℕ) : Monotone (cSeq b) := by
  apply monotone_nat_of_le_succ
  intro i
  rw [cSeq]
  exact Nat.le_mul_of_pos_left _ (by positivity)

lemma cSeq_le_double (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1) (i : ℕ) :
    cSeq b (i + 1) ≤ 2 * cSeq b i := by
  rw [cSeq]
  exact Nat.mul_le_mul_right _ (by simpa using Nat.pow_le_pow_right (by decide : 1 ≤ 2) (hb i))

lemma cSeq_add_le (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1) (i j : ℕ) :
    cSeq b (i + j) ≤ 2 ^ j * cSeq b i := by
  induction j with
  | zero => simp
  | succ j ih =>
    calc
      cSeq b (i + (j + 1)) ≤ 2 * cSeq b (i + j) := cSeq_le_double b hb _
      _ ≤ 2 * (2 ^ j * cSeq b i) := Nat.mul_le_mul_left _ ih
      _ = 2 ^ (j + 1) * cSeq b i := by ring

lemma cSeq_dvd (b : ℕ → ℕ) {i j : ℕ} (hij : i ≤ j) : cSeq b i ∣ cSeq b j := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hij
  induction k with
  | zero => simp
  | succ k ih => simpa [cSeq] using dvd_mul_of_dvd_right (ih (by omega)) (2 ^ b (i + k))

lemma gPoly_coeff (b : ℕ → ℕ) (K i : ℕ) :
    (gPoly b K).coeff i = if i < K then (cSeq b i : ℤ) else 0 := by
  simp [gPoly, finsetSum_coeff, coeff_C_mul_X_pow]

lemma sPoly_coeff (b : ℕ → ℕ) (K i : ℕ) :
    (sPoly b K).coeff i =
      if 1 ≤ i ∧ i < K then (2 * cSeq b (i - 1) : ℤ) - cSeq b i else 0 := by
  simp only [sPoly, finsetSum_coeff, coeff_C_mul_X_pow]
  simp

lemma gPoly_natDegree (b : ℕ → ℕ) (K : ℕ) : (gPoly b K).natDegree ≤ K - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  rw [gPoly_coeff, ite_eq_right (by omega)]

lemma renewal_identity (b : ℕ → ℕ) {K : ℕ} (hK : 0 < K) :
    X ^ K ∣ (1 - 2 * X) * gPoly b K - (1 - sPoly b K) := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  cases i with
  | zero => simp [coeff_sub, sub_mul, gPoly_coeff, sPoly_coeff, hK, cSeq]
  | succ i =>
    simp [sub_mul, mul_assoc, coeff_sub, coeff_mul_X, mul_comm X (gPoly b K),
      gPoly_coeff, sPoly_coeff, coeff_one, hi, show i < K by omega]

lemma renewal_to_contact (b : ℕ → ℕ) {K : ℕ} (hK : 0 < K) (U V : ℤ[X])
    (hc : IsContactRow b K U V) :
    X ^ K ∣ (V - U) - ((1 - 2 * X) * V) * gPoly b K := by
  have h2 := (renewal_identity b hK).mul_left V
  have h3 := dvd_sub hc.2 h2
  convert h3 using 1 <;> ring

lemma contact_to_renewal (b : ℕ → ℕ) {K : ℕ} (hK : 0 < K) (A B : ℤ[X])
    (hB : B ≠ 0) (hc : X ^ K ∣ A - B * gPoly b K) :
    IsContactRow b K (B - (1 - 2 * X) * A) B := by
  refine ⟨hB, ?_⟩
  have h1 := hc.mul_left (1 - 2 * X)
  have h2 := (renewal_identity b hK).mul_left B
  have h3 := dvd_add h1 h2
  convert h3 using 1 <;> ring

lemma box_kernel (r s H : ℕ) (hH : 1 ≤ H)
    (hsize : (2 * (r + s + 1)) ^ r * 2 ^ (r * (r - 1) / 2) < H ^ (s + 1))
    (A : Fin r → Fin (r + s + 1) → ℕ) (hA : ∀ j k, A j k ≤ 2 ^ j.val) :
    ∃ z : Fin (r + s + 1) → ℤ, z ≠ 0 ∧ (∀ k, |z k| ≤ H) ∧
      ∀ j, ∑ k, (A j k : ℤ) * z k = 0 := by
  classical
  let u := r + s + 1
  have hu : 0 < u := by dsimp [u]; omega
  let f : (Fin u → Fin (H + 1)) → (j : Fin r) → Fin (u * 2 ^ j.val * H + 1) :=
    fun x j => ⟨∑ k, A j k * (x k).val, by
      have hb : (∑ k, A j k * (x k).val) ≤ u * 2 ^ j.val * H := by
        calc
          _ ≤ ∑ _k : Fin u, 2 ^ j.val * H :=
            sum_le_sum fun k _ => Nat.mul_le_mul (hA j k) (by omega)
          _ = _ := by simp [mul_assoc]
      omega⟩
  have hcard : Fintype.card ((j : Fin r) → Fin (u * 2 ^ j.val * H + 1)) <
      Fintype.card (Fin u → Fin (H + 1)) := by
    simp only [Fintype.card_pi, Fintype.card_fin, Fintype.card_fun, prod_const,
      card_univ, Fintype.card_fin]
    have hprod : (∏ j : Fin r, (u * 2 ^ j.val * H + 1)) ≤
        (2 * u) ^ r * 2 ^ (r * (r - 1) / 2) * H ^ r := by
      calc
        _ ≤ ∏ j : Fin r, ((2 * u * H) * 2 ^ j.val) := by
          apply prod_le_prod
          intro j _
          have hp : 0 < u * 2 ^ j.val * H := by positivity
          nlinarith
        _ = _ := by
          rw [prod_mul_distrib, prod_const, card_univ, Fintype.card_fin,
            prod_pow_eq_pow_sum]
          have hs : (∑ i : Fin r, i.val) = r * (r - 1) / 2 := by
            simpa only [Finset.sum_range] using (sum_range_id r)
          rw [hs]
          simp only [mul_pow]
          ring
    have hlt : (2 * u) ^ r * 2 ^ (r * (r - 1) / 2) * H ^ r < H ^ u := by
      calc
        _ < H ^ (s + 1) * H ^ r := Nat.mul_lt_mul_of_pos_right hsize (by positivity)
        _ = _ := by rw [← pow_add]; congr 1; dsimp [u]; omega
    exact lt_of_le_of_lt hprod (hlt.trans_le (Nat.pow_le_pow_left (by omega) _))
  obtain ⟨x, y, hxy, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  refine ⟨fun k => ((x k).val : ℤ) - (y k).val, ?_, ?_, ?_⟩
  · intro hz
    apply hxy
    funext k
    apply Fin.ext
    have hk := congrFun hz k
    dsimp at hk
    omega
  · intro k
    dsimp
    apply abs_le.mpr
    have hx := (x k).isLt
    have hy := (y k).isLt
    constructor <;> omega
  · intro j
    have hj := congrArg Fin.val (congrFun hf j)
    change (∑ k, A j k * (x k).val) = ∑ k, A j k * (y k).val at hj
    simp only [mul_sub, sum_sub_distrib]
    exact sub_eq_zero.mpr (by exact_mod_cast hj)

def aSeq (b : ℕ → ℕ) (i : ℕ) : ℕ :=
  if i = 0 then 0 else if b (i - 1) = 0 then cSeq b i else 0

lemma aSeq_le (b : ℕ → ℕ) (i : ℕ) : aSeq b i ≤ cSeq b i := by
  unfold aSeq
  split_ifs <;> omega

lemma cSeq_dvd_aSeq (b : ℕ → ℕ) {i j : ℕ} (hij : i ≤ j) :
    cSeq b i ∣ aSeq b j := by
  unfold aSeq
  split_ifs <;> simp_all [cSeq_dvd b hij]

lemma sPoly_coeff_aSeq (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1) (K i : ℕ) :
    (sPoly b K).coeff i = if i < K then (aSeq b i : ℤ) else 0 := by
  rw [sPoly_coeff]
  cases i with
  | zero => simp [aSeq]
  | succ i =>
    have hbit : b i = 0 ∨ b i = 1 := by have := hb i; omega
    rcases hbit with h | h <;> simp [aSeq, cSeq, h] <;> split_ifs <;> ring

def rowWeight (b : ℕ → ℕ) (N k : ℕ) : ℕ := cSeq b N / cSeq b (N - k)

lemma rowWeight_mul (b : ℕ → ℕ) (N k : ℕ) :
    rowWeight b N k * cSeq b (N - k) = cSeq b N := by
  exact Nat.div_mul_cancel (cSeq_dvd b (Nat.sub_le _ _))

lemma rowWeight_pos (b : ℕ → ℕ) (N k : ℕ) : 0 < rowWeight b N k := by
  have h := rowWeight_mul b N k
  have hp := cSeq_pos b N
  nlinarith

lemma rowWeight_le (b : ℕ → ℕ) (N k : ℕ) : rowWeight b N k ≤ cSeq b N := by
  exact Nat.div_le_self _ _

lemma rowWeight_aSeq_low (b : ℕ → ℕ) {N k i : ℕ} (hi : i ≤ N - k) :
    rowWeight b N k * aSeq b i ≤ cSeq b N := by
  calc
    _ ≤ rowWeight b N k * cSeq b (N - k) :=
      Nat.mul_le_mul_left _ ((aSeq_le b i).trans (cSeq_mono b hi))
    _ = _ := rowWeight_mul b N k

lemma rowWeight_aSeq_high (b : ℕ → ℕ) (N k j : ℕ) (hk : k ≤ N) :
    rowWeight b N k * aSeq b (N + j - k) =
      cSeq b N * (aSeq b (N + j - k) / cSeq b (N - k)) := by
  have hi : N - k ≤ N + j - k := by omega
  have hd := Nat.div_mul_cancel (cSeq_dvd_aSeq b hi)
  calc
    _ = rowWeight b N k * ((aSeq b (N + j - k) / cSeq b (N - k)) *
        cSeq b (N - k)) := by rw [hd]
    _ = (rowWeight b N k * cSeq b (N - k)) *
        (aSeq b (N + j - k) / cSeq b (N - k)) := by ring
    _ = _ := by rw [rowWeight_mul]

lemma normalized_aSeq_bound (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1)
    (N k j : ℕ) (hk : k ≤ N) :
    aSeq b (N + j - k) / cSeq b (N - k) ≤ 2 ^ j := by
  have hindex : N + j - k = (N - k) + j := by omega
  rw [hindex]
  have hbound : (aSeq b (N - k + j) / cSeq b (N - k)) * cSeq b (N - k) ≤
      2 ^ j * cSeq b (N - k) := by
    calc
      _ ≤ aSeq b ((N - k) + j) := Nat.div_mul_le_self _ _
      _ ≤ cSeq b ((N - k) + j) := aSeq_le _ _
      _ ≤ _ := cSeq_add_le b hb _ _
  nlinarith [cSeq_pos b (N - k)]

noncomputable def weightedV (b : ℕ → ℕ) (N u : ℕ) (z : Fin u → ℤ) : ℤ[X] :=
  ∑ k : Fin u, C ((rowWeight b N k : ℤ) * z k) * X ^ k.val

lemma weightedV_coeff (b : ℕ → ℕ) (N u : ℕ) (z : Fin u → ℤ) (k : Fin u) :
    (weightedV b N u z).coeff k.val = (rowWeight b N k : ℤ) * z k := by
  simp only [weightedV, finsetSum_coeff, coeff_C_mul_X_pow, Fin.val_inj]
  simp

lemma weightedV_natDegree (b : ℕ → ℕ) (N u : ℕ) (z : Fin u → ℤ) :
    (weightedV b N u z).natDegree ≤ u - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  simp only [weightedV, finsetSum_coeff, coeff_C_mul_X_pow]
  apply sum_eq_zero
  intro k _
  rw [ite_eq_right (by have := k.isLt; omega)]

lemma weightedV_ne_zero (b : ℕ → ℕ) (N u : ℕ) (z : Fin u → ℤ) (hz : z ≠ 0) :
    weightedV b N u z ≠ 0 := by
  intro he
  apply hz
  funext k
  have hc := congrArg (fun p : ℤ[X] => p.coeff k.val) he
  rw [weightedV_coeff, coeff_zero] at hc
  have hw : (rowWeight b N k : ℤ) ≠ 0 := by exact_mod_cast (rowWeight_pos b N k).ne'
  simpa using (mul_eq_zero.mp hc).resolve_left hw

lemma weightedV_mul_coeff (b : ℕ → ℕ) (N u : ℕ) (z : Fin u → ℤ) (T : ℤ[X]) (i : ℕ) :
    (weightedV b N u z * T).coeff i =
      ∑ k : Fin u, if k.val ≤ i then (rowWeight b N k : ℤ) * z k * T.coeff (i - k.val) else 0 := by
  simp only [weightedV, sum_mul, finsetSum_coeff, mul_assoc, coeff_C_mul, coeff_X_pow_mul']
  apply sum_congr rfl
  intro k _
  split_ifs <;> ring

lemma weightedV_height (b : ℕ → ℕ) (N u H : ℕ) (z : Fin u → ℤ)
    (hz : ∀ k, |z k| ≤ H) (i : ℕ) :
    |(weightedV b N u z).coeff i| ≤ cSeq b N * H := by
  by_cases hi : i < u
  · rw [weightedV_coeff b N u z ⟨i, hi⟩, abs_mul, abs_of_nonneg (by positivity)]
    exact mul_le_mul (by exact_mod_cast rowWeight_le b N i) (hz _) (abs_nonneg _) (by positivity)
  · have he : (weightedV b N u z).coeff i = 0 := by
      simp only [weightedV, finsetSum_coeff, coeff_C_mul_X_pow]
      apply sum_eq_zero
      intro k _
      rw [ite_eq_right (by have := k.isLt; omega)]
    rw [he, abs_zero]
    positivity

noncomputable def lowPart (N : ℕ) (T : ℤ[X]) : ℤ[X] :=
  ∑ i ∈ range N, C (T.coeff i) * X ^ i

lemma lowPart_coeff (N : ℕ) (T : ℤ[X]) (i : ℕ) :
    (lowPart N T).coeff i = if i < N then T.coeff i else 0 := by
  simp [lowPart, finsetSum_coeff]

lemma lowPart_natDegree (N : ℕ) (T : ℤ[X]) : (lowPart N T).natDegree ≤ N - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  simp [lowPart_coeff, show ¬i < N by omega]

lemma weightedV_sPoly_low (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1)
    (N u H M : ℕ) (z : Fin u → ℤ) (hz : ∀ k, |z k| ≤ H)
    (i : ℕ) (hi : i ≤ N) :
    |(weightedV b N u z * sPoly b M).coeff i| ≤ u * cSeq b N * H := by
  rw [weightedV_mul_coeff]
  calc
    _ ≤ ∑ k : Fin u, |if k.val ≤ i then
        (rowWeight b N k : ℤ) * z k * (sPoly b M).coeff (i - k.val) else 0| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _k : Fin u, ((cSeq b N : ℤ) * H) := by
      apply sum_le_sum
      intro k _
      split_ifs with hk
      · rw [sPoly_coeff_aSeq b hb]
        split_ifs with hm
        · calc
            _ = ((rowWeight b N k : ℤ) * aSeq b (i - k.val)) * |z k| := by
              rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℤ) ≤ rowWeight b N k),
                abs_of_nonneg (by positivity : (0 : ℤ) ≤ aSeq b (i - k.val))]
              ring
            _ ≤ (cSeq b N : ℤ) * H :=
              mul_le_mul (by exact_mod_cast rowWeight_aSeq_low b (by omega : i - k.val ≤ N - k.val))
                (hz k) (abs_nonneg _) (by positivity)
        · simp; positivity
      · simp; positivity
    _ = _ := by simp [mul_assoc]

lemma weightedV_sPoly_high (b : ℕ → ℕ) (hb : ∀ i, b i ≤ 1)
    (N u M j : ℕ) (hu : u ≤ N) (hj : N + j < M) (z : Fin u → ℤ) :
    (weightedV b N u z * sPoly b M).coeff (N + j) =
      (cSeq b N : ℤ) * ∑ k : Fin u,
        ((aSeq b (N + j - k.val) / cSeq b (N - k.val) : ℕ) : ℤ) * z k := by
  rw [weightedV_mul_coeff, mul_sum]
  apply sum_congr rfl
  intro k _
  have hk : k.val ≤ N := by have := k.isLt; omega
  rw [ite_eq_left (by omega), sPoly_coeff_aSeq b hb, ite_eq_left (by omega)]
  have he := rowWeight_aSeq_high b N k j hk
  have he' : (rowWeight b N k : ℤ) * aSeq b (N + j - k.val) =
      (cSeq b N : ℤ) * ((aSeq b (N + j - k.val) / cSeq b (N - k.val) : ℕ) : ℤ) := by
    exact_mod_cast he
  calc
    _ = ((rowWeight b N k : ℤ) * aSeq b (N + j - k.val)) * z k := by ring
    _ = _ := by rw [he']; ring

lemma contact_height_from_bounds (U V : ℤ[X]) (u C H : ℕ) (hu : 2 ≤ u)
    (hU : ∀ i, |U.coeff i| ≤ u * C * H) (hV : ∀ i, |V.coeff i| ≤ C * H) :
    HeightLE (V - U) ((1 - 2 * X) * V) ((u + 1) * C * H) := by
  intro i
  push_cast
  constructor
  · rw [coeff_sub]
    calc
      _ ≤ |V.coeff i| + |U.coeff i| := abs_sub _ _
      _ ≤ (C : ℤ) * H + u * C * H := add_le_add (hV i) (hU i)
      _ = _ := by ring
  · cases i with
    | zero =>
      simp only [sub_mul, one_mul, mul_assoc, coeff_sub, coeff_ofNat_mul,
        coeff_X_mul_zero, mul_zero, sub_zero]
      have hc : (0 : ℤ) ≤ C * H := by positivity
      nlinarith [hV 0]
    | succ i =>
      simp only [sub_mul, one_mul, mul_assoc, coeff_sub, coeff_ofNat_mul, coeff_X_mul]
      calc
        _ ≤ |V.coeff (i + 1)| + |2 * V.coeff i| := abs_sub _ _
        _ = |V.coeff (i + 1)| + 2 * |V.coeff i| := by rw [abs_mul]; norm_num
        _ ≤ (C : ℤ) * H + 2 * (C * H) := add_le_add (hV _) (mul_le_mul_of_nonneg_left (hV _) (by norm_num))
        _ ≤ _ := by
          have hc : (0 : ℤ) ≤ C * H := by positivity
          have hu' : (2 : ℤ) ≤ u := by exact_mod_cast hu
          nlinarith

theorem upperPart_proved : upperPart := by
  intro M hM b hb s hs H hH hsize
  let N := winL M + 1
  let r := winR M
  let u := r + s + 1
  have hMN : M = N + r := by dsimp [N, r, winR, winL]; omega
  have hu : u ≤ N := by dsimp [u, N, r]; omega
  have hu2 : 2 ≤ u := by dsimp [u, r, winR, winL]; omega
  let A : Fin r → Fin u → ℕ := fun j k =>
    aSeq b (N + j.val - k.val) / cSeq b (N - k.val)
  have hA : ∀ j k, A j k ≤ 2 ^ j.val := by
    intro j k
    exact normalized_aSeq_bound b hb N k j (by have := k.isLt; omega)
  obtain ⟨z, hz0, hz, heq⟩ := box_kernel r s H hH hsize A hA
  let V := weightedV b N u z
  let U := lowPart N (V * sPoly b M)
  have hhigh : ∀ i, N ≤ i → i < M → (V * sPoly b M).coeff i = 0 := by
    intro i hNi hiM
    have hj : i - N < r := by omega
    have hidx : i = N + (i - N) := by omega
    rw [hidx]
    change (weightedV b N u z * sPoly b M).coeff (N + (i - N)) = 0
    rw [weightedV_sPoly_high b hb N u M (i - N) hu (by omega) z]
    have he := heq ⟨i - N, hj⟩
    change (∑ k : Fin u, ((aSeq b (N + (i - N) - k.val) / cSeq b (N - k.val) : ℕ) : ℤ) * z k) = 0 at he
    rw [he, mul_zero]
  refine ⟨U, V, ⟨weightedV_ne_zero b N u z hz0, ?_⟩, ?_, ?_, ?_⟩
  · apply X_pow_dvd_iff.mpr
    intro i hi
    change (V * sPoly b M - lowPart N (V * sPoly b M)).coeff i = 0
    rw [coeff_sub, lowPart_coeff]
    by_cases hiN : i < N
    · simp [hiN]
    · rw [ite_eq_right hiN, sub_zero]
      exact hhigh i (by omega) hi
  · exact (lowPart_natDegree N (V * sPoly b M)).trans (by dsimp [N]; omega)
  · exact (weightedV_natDegree b N u z).trans (by dsimp [u, r]; omega)
  · have hU : ∀ i, |U.coeff i| ≤ u * cSeq b N * H := by
      intro i
      change |(lowPart N (V * sPoly b M)).coeff i| ≤ _
      rw [lowPart_coeff]
      split_ifs with hi
      · exact weightedV_sPoly_low b hb N u H M z hz i (by omega)
      · simp; positivity
    have hV : ∀ i, |V.coeff i| ≤ cSeq b N * H := weightedV_height b N u H z hz
    simpa [u, N, r, Nat.add_assoc] using
      contact_height_from_bounds U V u (cSeq b N) H hu2 hU hV

lemma cube_le_two_pow (n : ℕ) (hn : 64 ≤ n) : (n + 6) ^ 3 ≤ 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have hd : 4 ≤ n + 6 := by omega
    have hsq : 4 * (n + 6) ≤ (n + 6) ^ 2 := by nlinarith
    have hcube : 4 * (n + 6) ^ 2 ≤ (n + 6) ^ 3 := by
      nlinarith [Nat.mul_le_mul_right (n + 6) hsq]
    rw [pow_succ 2 n]
    nlinarith

lemma scale_bounds (n : ℕ) (hn : 64 ≤ n) :
    64 ≤ scaleM n ∧ (scaleD n) ^ 2 ≤ scaleM n ∧
    scaleM n ≤ 2 ^ n ∧ scaleM n ≤ scaleS n * scaleD n ∧
    scaleS n * scaleD n < scaleM n + scaleD n ∧
    winR (scaleM n) + scaleS n ≤ winL (scaleM n) - 1 := by
  let d := scaleD n
  let M := scaleM n
  let s := scaleS n
  have hd : 70 ≤ d := by dsimp [d, scaleD]; omega
  have hdr : (0 : ℝ) < d := by exact_mod_cast (show 0 < d by omega)
  have hpow : d ^ 3 ≤ 2 ^ n := cube_le_two_pow n hn
  have hMd : 16 * 2 ^ n ≤ M * d := by
    have h := Nat.le_ceil ((16 * 2 ^ n : ℝ) / d)
    have h' := (div_le_iff₀ hdr).mp h
    change (16 * 2 ^ n : ℝ) ≤ (M : ℝ) * d at h'
    exact_mod_cast h'
  have hMpow : M ≤ 2 ^ n := by
    apply Nat.ceil_le.mpr
    apply (div_le_iff₀ hdr).mpr
    push_cast
    have hd16 : (16 : ℝ) ≤ d := by exact_mod_cast (show 16 ≤ d by omega)
    nlinarith [show (0 : ℝ) < 2 ^ n by positivity]
  have hMlarge : 16 * d ^ 2 ≤ M := by nlinarith
  have hMs : M ≤ s * d := by
    have h := Nat.le_ceil ((M : ℝ) / d)
    have h' := (div_le_iff₀ hdr).mp h
    exact_mod_cast h'
  have hsM : s * d < M + d := by
    have h : (s : ℝ) < (M : ℝ) / d + 1 :=
      Nat.ceil_lt_add_one (by positivity : (0 : ℝ) ≤ (M : ℝ) / d)
    have h' := mul_lt_mul_of_pos_right h hdr
    rw [add_mul, div_mul_cancel₀ _ (ne_of_gt hdr), one_mul] at h'
    exact_mod_cast h'
  have hM64 : 64 ≤ M := by nlinarith
  have hs : 8 * s ≤ M := by nlinarith
  refine ⟨hM64, by nlinarith, hMpow, hMs, hsM, ?_⟩
  dsimp [winR, winL]
  change M - 5 * M / 8 - 1 + s ≤ 5 * M / 8 - 1
  omega

lemma exponent_budget (M d s : ℕ) (hM : 64 ≤ M) (hd : 0 < d)
    (hdM : d ^ 2 ≤ M) (hMs : M ≤ s * d) :
    d * winR M + winR M * (winR M - 1) / 2 <
      (9 * M * d / 128 + M + 1) * (s + 1) := by
  let r := winR M
  let E := 9 * M * d / 128 + M + 1
  have hr : 8 * r ≤ 3 * M := by dsimp [r, winR, winL]; omega
  have hrM : r ≤ M := by omega
  have hds : d ≤ s := by nlinarith
  have hsmall : d * r ≤ M * s := by nlinarith
  have hspos : 0 < s := by nlinarith
  have hE : 9 * M * d + 128 * M < 128 * E := by dsimp [E]; omega
  have hEprod := Nat.mul_lt_mul_of_pos_right hE hspos
  have hmain := Nat.mul_le_mul_left (9 * M) hMs
  have hquad : 64 * r ^ 2 ≤ 9 * M ^ 2 := by nlinarith
  have hdiv := Nat.div_mul_le_self (r * (r - 1)) 2
  have hrr : r * (r - 1) ≤ r ^ 2 := by nlinarith [Nat.sub_le r 1]
  have hq : 128 * (r * (r - 1) / 2) ≤ 9 * M ^ 2 := by nlinarith
  change d * r + r * (r - 1) / 2 < E * (s + 1)
  nlinarith

theorem asympPart_proved : asympPart := by
  refine ⟨4, 64, ?_⟩
  intro n hn M hM b hb
  subst M
  let M := scaleM n
  let d := scaleD n
  let s := scaleS n
  let r := winR M
  let N := winL M + 1
  let E := 9 * M * d / 128 + M + 1
  obtain ⟨hM64, hdM, hMpow, hMs, hsM, hslack⟩ := scale_bounds n hn
  have hd : 0 < d := by dsimp [d, scaleD]; omega
  have hNM : N ≤ M := by dsimp [N, M, winL]; omega
  have hdleM : d ≤ M := by change d ^ 2 ≤ M at hdM; nlinarith
  have huM : r + s + 2 ≤ M := by
    change r + s ≤ winL M - 1 at hslack
    dsimp [r, winR, winL] at *
    omega
  have hu_pow : 2 * (r + s + 1) ≤ 2 ^ d := by
    calc
      _ ≤ 2 * M := by omega
      _ ≤ 2 * 2 ^ n := Nat.mul_le_mul_left _ hMpow
      _ = 2 ^ (n + 1) := by ring
      _ ≤ 2 ^ d := Nat.pow_le_pow_right (by decide) (by dsimp [d, scaleD]; omega)
  have hsize : (2 * (r + s + 1)) ^ r * 2 ^ (r * (r - 1) / 2) < (2 ^ E) ^ (s + 1) := by
    calc
      _ ≤ (2 ^ d) ^ r * 2 ^ (r * (r - 1) / 2) :=
        Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hu_pow r)
      _ = 2 ^ (d * r + r * (r - 1) / 2) := by rw [← pow_mul, ← pow_add]
      _ < 2 ^ (E * (s + 1)) := Nat.pow_lt_pow_right (by decide)
        (exponent_budget M d s hM64 hd hdM hMs)
      _ = _ := pow_mul _ _ _
  obtain ⟨U, V, hrow, hU, hV, hheight⟩ :=
    upperPart_proved M hM64 b hb s hslack (2 ^ E)
      (by
        have : 0 < 2 ^ E := by positivity
        omega) hsize
  refine ⟨hslack, U, V, hrow, hU, hV, 2 ^ (E + N + d), ?_, ?_⟩
  · have hc : cSeq b N ≤ 2 ^ N := by simpa [cSeq] using cSeq_add_le b hb 0 N
    have hu : r + s + 2 ≤ 2 ^ d := by
      calc
        _ ≤ M := huM
        _ ≤ 2 ^ n := hMpow
        _ ≤ 2 ^ d := Nat.pow_le_pow_right (by decide) (by dsimp [d, scaleD]; omega)
    have hbound : (r + s + 2) * cSeq b N * 2 ^ E ≤ 2 ^ (E + N + d) := by
      calc
        _ ≤ 2 ^ d * 2 ^ N * 2 ^ E := Nat.mul_le_mul_right _ (Nat.mul_le_mul hu hc)
        _ = _ := by simp only [pow_add]; ring
    intro i
    obtain ⟨hp, hq⟩ := hheight i
    constructor <;> apply le_trans (by assumption) <;> exact_mod_cast hbound
  · simp only [Nat.cast_pow, Nat.cast_ofNat, Real.logb_pow]
    rw [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2), mul_one]
    have hE : 128 * E ≤ 9 * M * d + 128 * M + 128 := by dsimp [E]; omega
    have hEr : (128 : ℝ) * E ≤ 9 * M * d + 128 * M + 128 := by exact_mod_cast hE
    have hNr : (N : ℝ) ≤ M := by exact_mod_cast hNM
    have hdr : (d : ℝ) ≤ M := by exact_mod_cast hdleM
    have hMr : (1 : ℝ) ≤ M := by exact_mod_cast (show 1 ≤ M from by omega)
    push_cast
    change (E : ℝ) + N + d ≤ 9 * M * d / 128 + 4 * M
    linarith

lemma perWord_le (h t s i : ℕ) : perWord h t s i ≤ 1 := by
  unfold perWord
  split_ifs <;> omega

lemma perWord_periodic (h t s i : ℕ) :
    perWord h t s (i + (2 * h + t)) = perWord h t s i := by
  unfold perWord
  rw [show i + (2 * h + t) + s = i + s + (2 * h + t) by omega]
  simp

lemma perWord_sum (h t s : ℕ) : ∑ i ∈ range (2 * h + t), perWord h t s i = h := by
  induction s with
  | zero =>
    have hp : h ≤ 2 * h + t := by omega
    calc
      _ = ∑ i ∈ range (2 * h + t), if i < h then 1 else 0 := by
        apply sum_congr rfl
        intro i hi
        simp [perWord, Nat.mod_eq_of_lt (mem_range.mp hi)]
      _ = ∑ i ∈ range h, if i < h then 1 else 0 := by
        symm
        apply sum_subset (range_mono hp)
        intro i hi hih
        simp only [mem_range, not_lt] at hih
        simp [show ¬i < h by omega]
      _ = ∑ _i ∈ range h, 1 := by
        apply sum_congr rfl
        intro i hi
        rw [ite_eq_left (mem_range.mp hi)]
      _ = h := by simp
  | succ s ih =>
    have hshift : ∀ i, perWord h t (s + 1) i = perWord h t s (i + 1) := by
      intro i
      simp [perWord, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]
    simp_rw [hshift]
    have h1 := sum_range_succ (fun i => perWord h t s i) (2 * h + t)
    have h2 := sum_range_succ' (fun i => perWord h t s i) (2 * h + t)
    have hp := perWord_periodic h t s 0
    simp only [zero_add] at hp
    omega

lemma periodic_cSeq (h t s i : ℕ) :
    cSeq (perWord h t s) (i + (2 * h + t)) = 2 ^ h * cSeq (perWord h t s) i := by
  have hs : (∑ j ∈ range (2 * h + t), perWord h t s (i + j)) = h := by
    convert perWord_sum h t (i + s) using 1
    apply sum_congr rfl
    intro j _
    simp [perWord, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]
  rw [cSeq_eq_pow, sum_range_add, hs, pow_add, ← cSeq_eq_pow]
  ring

lemma perDen_coeff (h t i : ℕ) :
    (perDen h t).coeff i = (if i = 0 then 1 else 0) -
      (if i = 2 * h + t then (2 ^ h : ℤ) else 0) := by
  simp only [perDen, coeff_sub, coeff_one, coeff_C_mul_X_pow]

lemma perDen_zero (h t : ℕ) (hp : 0 < 2 * h + t) : (perDen h t).coeff 0 = 1 := by
  simp [perDen_coeff, show 0 ≠ 2 * h + t by omega]

lemma perDen_ne_zero (h t : ℕ) (hp : 0 < 2 * h + t) : perDen h t ≠ 0 := by
  intro he
  have := perDen_zero h t hp
  rw [he, coeff_zero] at this
  norm_num at this

lemma perDen_natDegree (h t : ℕ) (hp : 0 < 2 * h + t) :
    (perDen h t).natDegree = 2 * h + t := by
  apply le_antisymm
  · apply natDegree_le_iff_coeff_eq_zero.mpr
    intro i hi
    simp [perDen_coeff, show i ≠ 0 by omega, show i ≠ 2 * h + t by omega]
  · apply le_natDegree_of_ne_zero
    rw [perDen_coeff, ite_eq_right (ne_of_gt hp), ite_eq_left rfl, zero_sub]
    exact neg_ne_zero.mpr (by positivity)

lemma perPair_primitive (h t s : ℕ) (hp : 0 < 2 * h + t) :
    ∀ g : ℤ, C g ∣ perNum h t s → C g ∣ perDen h t → IsUnit g := by
  intro g _ hg
  have hd := (C_dvd_iff_dvd_coeff g (perDen h t)).mp hg 0
  rw [perDen_zero h t hp] at hd
  exact isUnit_iff_dvd_one.mpr hd

lemma perPair_height (h t s : ℕ) (hp : 0 < 2 * h + t) :
    HeightLE (perNum h t s) (perDen h t) (2 ^ h) := by
  intro i
  constructor
  · change |(gPoly (perWord h t s) (2 * h + t)).coeff i| ≤ _
    rw [gPoly_coeff]
    split_ifs with hi
    · rw [abs_of_nonneg (by positivity)]
      norm_cast
      calc
        _ ≤ cSeq (perWord h t s) (2 * h + t) := cSeq_mono _ (by omega)
        _ = _ := by simpa [cSeq] using periodic_cSeq h t s 0
    · simp
  · rw [perDen_coeff]
    by_cases hi0 : i = 0
    · subst i
      simp [show 0 ≠ 2 * h + t by omega]
      have : (0 : ℤ) < 2 ^ h := by positivity
      omega
    · by_cases hip : i = 2 * h + t
      · rw [ite_eq_right hi0, ite_eq_left hip, zero_sub, abs_neg, abs_of_nonneg (by positivity)]
        norm_cast
      · simp [hi0, hip]

lemma perDen_height_exact (h t : ℕ) (hp : 0 < 2 * h + t) :
    ∃ i, |(perDen h t).coeff i| = 2 ^ h := by
  refine ⟨2 * h + t, ?_⟩
  rw [perDen_coeff, ite_eq_right (ne_of_gt hp), ite_eq_left rfl, zero_sub, abs_neg,
    abs_of_nonneg (by positivity)]

lemma perPair_contact (h t s K : ℕ) :
    X ^ K ∣ perNum h t s - perDen h t * gPoly (perWord h t s) K := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  simp only [perNum, perDen, sub_mul, one_mul, coeff_sub, mul_assoc,
    coeff_C_mul, coeff_X_pow_mul', gPoly_coeff]
  by_cases hip : i < 2 * h + t
  · simp [hi, hip, show ¬2 * h + t ≤ i by omega]
  · have hpi : 2 * h + t ≤ i := by omega
    have hs : i - (2 * h + t) + (2 * h + t) = i := by omega
    have he := periodic_cSeq h t s (i - (2 * h + t))
    rw [hs] at he
    have he' : (cSeq (perWord h t s) i : ℤ) =
        2 ^ h * cSeq (perWord h t s) (i - (2 * h + t)) := by exact_mod_cast he
    simp [hi, hip, hpi, show i - (2 * h + t) < K by omega, he']

lemma perRenewal_row (M h t s : ℕ) (hM : 0 < M) (hp : 0 < 2 * h + t) :
    IsContactRow (perWord h t s) M
      (perDen h t - (1 - 2 * X) * perNum h t s) (perDen h t) := by
  exact contact_to_renewal _ hM _ _ (perDen_ne_zero h t hp) (perPair_contact h t s M)

lemma perRenewal_natDegree (h t s : ℕ) (hp : 0 < 2 * h + t) :
    (perDen h t - (1 - 2 * X) * perNum h t s).natDegree ≤ 2 * h + t := by
  apply (natDegree_sub_le _ _).trans
  apply max_le
  · exact (perDen_natDegree h t hp).le
  · apply (natDegree_mul_le).trans
    have hA := gPoly_natDegree (perWord h t s) (2 * h + t)
    have hf : (1 - 2 * X : ℤ[X]).natDegree ≤ 1 := by compute_degree
    change _ + (gPoly (perWord h t s) (2 * h + t)).natDegree ≤ _
    omega

lemma perDen_normHalf (h t : ℕ) (hp : 0 < 2 * h + t) :
    normHalf (perDen h t) = 1 + (2 : ℝ) ^ h * (1 / 2) ^ (2 * h + t) := by
  unfold normHalf
  rw [perDen_natDegree h t hp, sum_range_succ]
  have hsum : (∑ i ∈ range (2 * h + t),
      |((perDen h t).coeff i : ℝ)| * (1 / 2) ^ i) = 1 := by
    rw [sum_eq_single 0]
    · simp [perDen_zero h t hp]
    · intro i hi hi0
      have hip : i ≠ 2 * h + t := ne_of_lt (mem_range.mp hi)
      simp [perDen_coeff, hi0, hip]
    · simp [hp]
  rw [hsum, perDen_coeff, ite_eq_right (ne_of_gt hp), ite_eq_left rfl]
  norm_num

lemma half_power_bound (h p : ℕ) (hp : h + 1 ≤ p) :
    (2 : ℝ) ^ h * (1 / 2) ^ p ≤ 1 / 2 := by
  calc
    _ ≤ (2 : ℝ) ^ h * (1 / 2) ^ (h + 1) := mul_le_mul_of_nonneg_left
      (pow_le_pow_of_le_one (by norm_num) (by norm_num) hp) (by positivity)
    _ = 1 / 2 := by rw [pow_succ, ← mul_assoc, ← mul_pow]; norm_num

lemma perDen_escape (M h t : ℕ) (hM : 4 ≤ M) (hp : h + 1 ≤ 2 * h + t)
    (q : ℝ) (hq : 0 < q) (hquarter : q ≤ 1 / 4) : RelEscape M q (perDen h t) := by
  have hp0 : 0 < 2 * h + t := by omega
  have hpow := half_power_bound h (2 * h + t) hp
  have hnorm : normHalf (perDen h t) ≤ 2 := by rw [perDen_normHalf h t hp0]; linarith
  have hnorm0 : 0 ≤ normHalf (perDen h t) := by rw [perDen_normHalf h t hp0]; positivity
  have hqpow : (2 : ℝ) ^ h * q ^ (2 * h + t) ≤ 1 / 2 := by
    apply le_trans _ hpow
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hq.le (by linarith) _) (by positivity)
  have hval : aeval q (perDen h t) = 1 - (2 : ℝ) ^ h * q ^ (2 * h + t) := by
    simp only [perDen, map_sub, map_mul, map_pow, aeval_X, aeval_C, map_one]
    norm_num
  have hvalbound : (1 : ℝ) / 2 ≤ |aeval q (perDen h t)| := by
    rw [hval, abs_of_nonneg (by linarith)]
    linarith
  have hden : 0 < 1 - 2 * q := by linarith
  have hnum : (2 * q) ^ M ≤ (1 : ℝ) / 16 := by
    calc
      _ ≤ ((1 : ℝ) / 2) ^ M := pow_le_pow_left₀ (by linarith) (by linarith) _
      _ ≤ ((1 : ℝ) / 2) ^ 4 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hM
      _ = _ := by norm_num
  have hfrac : (2 * q) ^ M / (1 - 2 * q) ≤ (1 : ℝ) / 8 := by
    apply (div_le_iff₀ hden).mpr
    nlinarith
  unfold RelEscape
  have hprod := mul_le_mul hnorm hfrac (by positivity : 0 ≤ (2 * q) ^ M / (1 - 2 * q)) (by norm_num : (0 : ℝ) ≤ 2)
  nlinarith

lemma cSeq_shift (b : ℕ → ℕ) (i : ℕ) :
    cSeq b (i + 1) = 2 ^ b 0 * cSeq (fun j => b (j + 1)) i := by
  induction i with
  | zero => simp [cSeq]
  | succ i ih =>
    calc
      cSeq b (i + 1 + 1) = 2 ^ b (i + 1) * cSeq b (i + 1) := rfl
      _ = 2 ^ b (i + 1) * (2 ^ b 0 * cSeq (fun j => b (j + 1)) i) := by rw [ih]
      _ = _ := by rw [cSeq]; ring

lemma perWord_shift (h t s i : ℕ) : perWord h t s (i + 1) = perWord h t (s + 1) i := by
  simp only [perWord]
  rw [show i + 1 + s = i + (s + 1) by omega]

lemma perNum_rotate (h t s : ℕ) (hp : 0 < 2 * h + t) :
    C (2 ^ perWord h t s 0 : ℤ) * X * perNum h t (s + 1) = perNum h t s - perDen h t := by
  ext i
  cases i with
  | zero => simp [perNum, gPoly_coeff, perDen_zero h t hp, hp, cSeq]
  | succ i =>
    have hshift := cSeq_shift (perWord h t s) i
    simp_rw [perWord_shift] at hshift
    have hshift' : (cSeq (perWord h t s) (i + 1) : ℤ) =
        2 ^ perWord h t s 0 * cSeq (perWord h t (s + 1)) i := by exact_mod_cast hshift
    simp only [mul_assoc, coeff_C_mul, coeff_X_mul, perNum, gPoly_coeff, coeff_sub,
      perDen_coeff, Nat.add_eq_zero_iff, Nat.one_ne_zero, and_false, ite_false, zero_sub,
      sub_neg_eq_add]
    by_cases hi : i + 1 < 2 * h + t
    · simp [hi, show i < 2 * h + t by omega, ne_of_lt hi, hshift']
    · by_cases he : i + 1 = 2 * h + t
      · have hc : cSeq (perWord h t s) (i + 1) = 2 ^ h := by
          rw [he]
          simpa [cSeq] using periodic_cSeq h t s 0
        have hc' : (cSeq (perWord h t s) (i + 1) : ℤ) = 2 ^ h := by exact_mod_cast hc
        simp only [ite_eq_right hi, ite_eq_left (show i < 2 * h + t by omega),
          ite_eq_left he, zero_add]
        linarith
      · simp [hi, he, show ¬i < 2 * h + t by omega]

lemma perWord_cSeq_zero (h t i : ℕ) (hi : i ≤ 2 * h + t) :
    cSeq (perWord h t 0) i = 2 ^ min i h := by
  induction i with
  | zero => simp [cSeq]
  | succ i ih =>
    have hip : i < 2 * h + t := by omega
    rw [cSeq, ih (by omega)]
    simp only [perWord, Nat.add_zero, Nat.mod_eq_of_lt hip]
    by_cases hih : i < h
    · simp [hih, Nat.min_eq_left (show i + 1 ≤ h by omega), Nat.min_eq_left hih.le, pow_succ, mul_comm]
    · simp [hih, Nat.min_eq_right (show h ≤ i + 1 by omega), Nat.min_eq_right (by omega : h ≤ i)]

lemma perNum_zero_geom (h t : ℕ) :
    perNum h t 0 = (∑ i ∈ range h, (2 * X : ℤ[X]) ^ i) +
      C (2 ^ h : ℤ) * X ^ h * ∑ i ∈ range (h + t), (X : ℤ[X]) ^ i := by
  unfold perNum gPoly
  rw [show 2 * h + t = h + (h + t) by omega, sum_range_add]
  congr 1
  · apply sum_congr rfl
    intro i hi
    rw [perWord_cSeq_zero h t i (by have := mem_range.mp hi; omega),
      Nat.min_eq_left (mem_range.mp hi).le]
    simp [mul_pow]
  · rw [mul_sum]
    apply sum_congr rfl
    intro i hi
    rw [perWord_cSeq_zero h t (h + i) (by have := mem_range.mp hi; omega),
      Nat.min_eq_right (by omega), pow_add]
    simp
    ring

lemma perNum_zero_identity (h t : ℕ) :
    (1 - X) * (1 - 2 * X) * perNum h t 0 =
      (1 - 2 * X) * perDen h t + X * (1 - C (2 ^ h : ℤ) * X ^ h) := by
  rw [perNum_zero_geom, perDen]
  have h1 := mul_neg_geom_sum (2 * X : ℤ[X]) h
  have h2 := mul_neg_geom_sum (X : ℤ[X]) (h + t)
  simp only [show 2 * h + t = h + (h + t) by omega, pow_add, mul_pow, map_pow,
    map_ofNat] at *
  linear_combination (1 - X) * h1 + (2 : ℤ[X]) ^ h * X ^ h * (1 - 2 * X) * h2

lemma perNum_zero_no_common_root (h t : ℕ) (hh : 0 < h) (z : ℂ)
    (hA : aeval z (perNum h t 0) = 0) (hB : aeval z (perDen h t) = 0) : False := by
  have hB' : (2 : ℂ) ^ h * z ^ (2 * h + t) = 1 := by
    have hb := hB
    simp only [perDen, map_sub, map_mul, map_pow, aeval_C, aeval_X, map_one,
      map_ofNat] at hb
    exact (sub_eq_zero.mp hb).symm
  have hz : z ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by omega : 2 * h + t ≠ 0), mul_zero] at hB'
    norm_num at hB'
  have he := congrArg (aeval z) (perNum_zero_identity h t)
  simp only [map_add, map_mul, map_sub, map_one, map_pow, aeval_C, aeval_X, hA, hB,
    mul_zero, zero_add, map_ofNat] at he
  have hA' : (2 : ℂ) ^ h * z ^ h = 1 := by
    have hx : 1 - (2 : ℂ) ^ h * z ^ h = 0 := (mul_eq_zero.mp he.symm).resolve_left hz
    exact (sub_eq_zero.mp hx).symm
  have hAn := congrArg norm hA'
  have hBn := congrArg norm hB'
  simp only [norm_mul, norm_pow, norm_one, Complex.norm_ofNat] at hAn hBn
  have htwo : (1 : ℝ) < 2 ^ h := one_lt_pow₀ (by norm_num) (by omega)
  have hzpos : 0 < ‖z‖ := norm_pos_iff.mpr hz
  have hzlt : ‖z‖ < 1 := by
    by_contra! hh'
    have hx : (1 : ℝ) ≤ ‖z‖ ^ h := one_le_pow₀ hh'
    nlinarith
  have hlt := pow_lt_pow_right_of_lt_one₀ hzpos hzlt (by omega : h < 2 * h + t)
  nlinarith

lemma perNum_no_common_root (h t s : ℕ) (hh : 0 < h) (z : ℂ)
    (hB : aeval z (perDen h t) = 0) : aeval z (perNum h t s) ≠ 0 := by
  induction s with
  | zero => exact fun hA => perNum_zero_no_common_root h t hh z hA hB
  | succ s ih =>
    intro hA
    have he := congrArg (aeval z) (perNum_rotate h t s (by omega))
    simp only [map_mul, map_sub, hA, hB, mul_zero, sub_zero] at he
    exact ih he.symm

lemma perPair_coprime (h t s : ℕ) (hh : 0 < h) :
    IsCoprime ((perNum h t s).map (Int.castRingHom ℚ))
      ((perDen h t).map (Int.castRingHom ℚ)) := by
  apply (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℚ ℂ
    ((perNum h t s).map (Int.castRingHom ℚ)) ((perDen h t).map (Int.castRingHom ℚ))).mpr
  have hcomp : (algebraMap ℚ ℂ).comp (Int.castRingHom ℚ) = Int.castRingHom ℂ := by
    ext x
    simp
  intro z
  by_cases hB : aeval z (perDen h t) = 0
  · left
    simpa [aeval_def, eval₂_map, hcomp] using perNum_no_common_root h t s hh z hB
  · right
    simpa [aeval_def, eval₂_map, hcomp] using hB

theorem cheapPart_proved : cheapPart := by
  intro M h t hM hd s
  have ht : 4 ≤ t := hd.2.2.1
  have hth : t ≤ h := hd.2.2.2.1
  have hpL : 2 * h + t ≤ winL M - 1 := hd.2.2.2.2
  have hp : 0 < 2 * h + t := by omega
  refine ⟨perRenewal_row M h t s (by omega) hp,
    (perRenewal_natDegree h t s hp).trans (by omega), perDen_natDegree h t hp,
    by omega, perPair_primitive h t s hp, perPair_coprime h t s (by omega),
    perPair_height h t s hp, perDen_height_exact h t hp, perPair_contact h t s, ?_⟩
  intro q hq hquarter
  exact perDen_escape M h t (by omega) (by omega) q hq hquarter

lemma aeval_rat_int (P : ℤ[X]) (z : ℂ) :
    aeval z (P.map (Int.castRingHom ℚ)) = aeval z P := by
  simp only [aeval_def, eval₂_map, RingHom.eq_intCast']

lemma perDen_linear_coprime (h t : ℕ) (hp : h + 1 ≤ 2 * h + t) :
    IsCoprime ((perDen h t).map (Int.castRingHom ℚ))
      ((1 - 2 * X : ℤ[X]).map (Int.castRingHom ℚ)) := by
  apply (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℚ ℂ _ _).mpr
  intro z
  simp only [aeval_rat_int]
  by_cases hB : aeval z (perDen h t) = 0
  · right
    intro hl
    have hl' : (1 : ℂ) - 2 * z = 0 := by
      simpa only [map_sub, map_one, map_mul, map_ofNat, aeval_X] using hl
    have hz : z = (1 : ℂ) / 2 := by linear_combination -hl' / 2
    have hB' : (2 : ℂ) ^ h * z ^ (2 * h + t) = 1 := by
      simp only [perDen, map_sub, map_mul, map_pow, map_one, aeval_C, aeval_X, map_ofNat] at hB
      exact (sub_eq_zero.mp hB).symm
    rw [hz] at hB'
    have hn := congrArg norm hB'
    norm_num [norm_mul, norm_pow, norm_div, Complex.norm_ofNat] at hn
    have hb := half_power_bound h (2 * h + t) hp
    norm_num [one_div] at hb
    linarith
  · exact Or.inl hB

lemma renewal_not_sharing (h t s : ℕ) (hh : 0 < h) (U V : ℤ[X]) (hV : V ≠ 0)
    (hdeg : V.natDegree < 2 * h + t) :
    (V - U) * perDen h t ≠ ((1 - 2 * X) * V) * perNum h t s := by
  intro he
  let f := Int.castRingHom ℚ
  have hmap := congrArg (fun P : ℤ[X] => P.map f) he
  simp only [Polynomial.map_mul] at hmap
  have hd : (perDen h t).map f ∣
      ((1 - 2 * X : ℤ[X]).map f * V.map f) * (perNum h t s).map f := by
    rw [← hmap]
    exact dvd_mul_left _ _
  have hcop := (perPair_coprime h t s hh).symm
  have hdiv := hcop.dvd_of_dvd_mul_right hd
  have hcoplin := perDen_linear_coprime h t (by omega)
  have hdV := hcoplin.dvd_of_dvd_mul_left hdiv
  have hVmap : V.map f ≠ 0 := by
    intro hv
    apply hV
    exact (Polynomial.map_eq_zero_iff (Int.cast_injective (α := ℚ))).mp hv
  have hnd := natDegree_le_of_dvd hdV hVmap
  rw [natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)),
    natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)), perDen_natDegree h t (by omega)] at hnd
  omega

theorem lowerRenewalPart_of_lowerPart (hl : lowerPart) : lowerRenewalPart := by
  intro M h t hM hd s v hv U V hrow hU hV
  have ht : 4 ≤ t := hd.2.2.1
  have hth : t ≤ h := hd.2.2.2.1
  have hvm : V.natDegree < winL M - v := lt_of_lt_of_le hV (min_le_left _ _)
  have hvp : V.natDegree < 2 * h + t := lt_of_lt_of_le hV (min_le_right _ _)
  have hK : 0 < M - v := by dsimp [winL] at hv; omega
  have hQ : (1 - 2 * X : ℤ[X]) * V ≠ 0 := by
    apply mul_ne_zero _ hrow.1
    intro he
    have he' := congrArg (fun p : ℤ[X] => p.coeff 0) he
    norm_num at he'
  apply hl M h t hM hd s v hv (V - U) ((1 - 2 * X) * V) (Or.inr hQ)
  · exact (natDegree_sub_le _ _).trans (max_le hvm.le hU)
  · apply (natDegree_mul_le).trans
    have hf : (1 - 2 * X : ℤ[X]).natDegree ≤ 1 := by compute_degree
    omega
  · exact renewal_to_contact _ hK U V hrow
  · exact renewal_not_sharing h t s (by omega) U V hrow.1 hvp

lemma largestOdd_bounds (r h : ℕ) (hh : IsLargestOdd r h) :
    2 * h ≤ r ∧ r ≤ 2 * h + 3 := by
  refine ⟨hh.2.1, ?_⟩
  by_contra! hr
  have hodd : Odd (h + 2) := by
    obtain ⟨k, hk⟩ := hh.1
    exact ⟨k + 1, by omega⟩
  have := hh.2.2 (h + 2) hodd (by omega)
  omega

lemma window_data (n M t h : ℕ) (hn : 512 ≤ n) (hw : Windows n M t h) :
    64 ≤ M ∧ LowerData M h t ∧ M ≤ 8 * h ∧ h ≤ M ∧ 2 * h + t + 2 ≤ M ∧
      ((winR M : ℝ) + M / (128 * scaleD n) - 3 < ((2 * h + t : ℕ) : ℝ)) := by
  obtain ⟨hM, htdata, hodd⟩ := hw
  obtain ⟨htpow, htle, htgt⟩ := htdata
  obtain ⟨hM64, hdM, hMpow, hMs, hsM, hslack⟩ := scale_bounds n (by omega)
  rw [← hM] at hM64 hdM
  have hd : 518 ≤ scaleD n := by unfold scaleD; omega
  obtain ⟨hhr, hrh⟩ := largestOdd_bounds (winR M) h hodd
  have ht4 : 4 ≤ t := by nlinarith
  have htM : 64 * t ≤ M := by nlinarith
  have hlow : M ≤ 8 * h := by unfold winR winL at *; omega
  have htH : t ≤ h := by omega
  have hpL : 2 * h + t ≤ winL M - 1 := by unfold winR winL at *; omega
  have hhM : h ≤ M := by unfold winR winL at hhr; omega
  have hpM : 2 * h + t + 2 ≤ M := by unfold winL at hpL; omega
  refine ⟨hM64, ⟨hodd, htpow, ht4, htH, hpL⟩, hlow, hhM, hpM, ?_⟩
  have hdr : (0 : ℝ) < 128 * scaleD n := by positivity
  have htnat : M < 128 * scaleD n * t := by nlinarith only [htgt]
  have htgt' : (M : ℝ) < (128 * scaleD n) * t := by exact_mod_cast htnat
  have hdiv : (M : ℝ) / (128 * scaleD n) < t :=
    (div_lt_iff₀ hdr).mpr (by simpa only [mul_comm] using htgt')
  have hrh' : (winR M : ℝ) ≤ 2 * h + 3 := by exact_mod_cast hrh
  push_cast
  linarith

lemma lowerBd_window_estimate (n M t h : ℕ) (hn : 512 ≤ n) (hw : Windows n M t h) :
    (M : ℝ) * scaleD n - 4 * M ≤
      ((h : ℝ) ^ 2 - h) / t - h - 2 - Real.logb 2 ((2 * h + t : ℕ) + 2) := by
  obtain ⟨hM64, hd, hlow, hhM, hpM, _⟩ := window_data n M t h hn hw
  have htpos : (0 : ℝ) < t := by exact_mod_cast (show 0 < t from by have := hd.2.2.1; omega)
  have hMpos : (0 : ℝ) < M := by exact_mod_cast (show 0 < M by omega)
  have htr : (64 : ℝ) * scaleD n * t ≤ M := by exact_mod_cast hw.2.1.2.1
  have hlr : (M : ℝ) ≤ 8 * h := by exact_mod_cast hlow
  have hhr : (h : ℝ) ≤ M := by exact_mod_cast hhM
  have hdleM : scaleD n ≤ M := by
    have h := (scale_bounds n (by omega)).2.1
    rw [← hw.1] at h
    have : 0 < scaleD n := by unfold scaleD; omega
    nlinarith
  have hdr : (scaleD n : ℝ) ≤ M := by exact_mod_cast hdleM
  have hquot : (M : ℝ) * scaleD n - 64 * scaleD n ≤ ((h : ℝ) ^ 2 - h) / t := by
    apply (le_div_iff₀ htpos).mpr
    have hhpos : (0 : ℝ) ≤ h := by positivity
    have hbig : (M : ℝ) * M ≤ 64 * (h : ℝ) ^ 2 := by nlinarith
    have hm64 : (64 : ℝ) ≤ M := by exact_mod_cast hM64
    nlinarith [mul_le_mul_of_nonneg_left htr (show 0 ≤ (M : ℝ) - 64 by linarith)]
  have hlog : Real.logb 2 ((2 * h + t : ℕ) + 2) ≤ M := by
    have hpos : (0 : ℝ) < ((2 * h + t : ℕ) + 2) := by positivity
    calc
      _ ≤ Real.logb 2 ((2 : ℝ) ^ M) :=
        Real.logb_le_logb_of_le (by norm_num) hpos (by
          have hnat : 2 * h + t + 2 ≤ 2 ^ M := hpM.trans (Nat.le_of_lt (Nat.lt_two_pow_self (n := M)))
          exact_mod_cast hnat)
      _ = _ := by rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one]
  have hdsmall : 64 * scaleD n ≤ M := by
    have hd2 := (scale_bounds n (by omega)).2.1
    rw [← hw.1] at hd2
    have hdn : 64 ≤ scaleD n := by unfold scaleD; omega
    nlinarith
  have hdsmallr : (64 : ℝ) * scaleD n ≤ M := by exact_mod_cast hdsmall
  have hMr : (2 : ℝ) ≤ M := by exact_mod_cast (show 2 ≤ M by omega)
  linarith

lemma affordCap_pos (c : ℝ) (n M : ℕ) : 0 < affordCap c n M := by
  unfold affordCap
  positivity

lemma affordCap_log_bound (c : ℝ) (n M : ℕ) :
    Real.logb 2 (affordCap c n M) ≤ (M : ℝ) * scaleD n / 2 + |c / Real.log 2| * M := by
  have h3 : Real.logb 2 3 ≤ 2 := by
    calc
      _ ≤ Real.logb 2 ((2 : ℝ) ^ 2) := Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by norm_num)
      _ = _ := by rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; norm_num
  have hexp : Real.logb 2 (Real.exp (c * M)) = (c / Real.log 2) * M := by
    rw [Real.logb, Real.log_exp]
    ring
  rw [affordCap, Real.logb_mul (by positivity) (by positivity),
    Real.logb_rpow_eq_mul_logb_of_pos (by positivity), Real.logb_pow, hexp]
  have hm : (0 : ℝ) ≤ M := by positivity
  have hd : (0 : ℝ) ≤ scaleD n := by positivity
  have hcoef := mul_le_mul_of_nonneg_left h3 (mul_nonneg hm hd)
  have hc := mul_le_mul_of_nonneg_right (le_abs_self (c / Real.log 2)) hm
  nlinarith

lemma eventual_lowerBd_afford (c : ℝ) :
    ∃ n₀ : ℕ, 512 ≤ n₀ ∧ ∀ n ≥ n₀, ∀ M t h, Windows n M t h →
      ∀ Y, lowerBd h t Y → affordCap c n M < Y := by
  refine ⟨512 + ⌈2 * (|c / Real.log 2| + 4)⌉₊ + 1, by omega, ?_⟩
  intro n hn M t h hw Y hY
  have hn512 : 512 ≤ n := by omega
  have hceil := Nat.le_ceil (2 * (|c / Real.log 2| + 4))
  have hdn : ⌈2 * (|c / Real.log 2| + 4)⌉₊ + 1 ≤ scaleD n := by unfold scaleD; omega
  have hdr : (⌈2 * (|c / Real.log 2| + 4)⌉₊ : ℝ) + 1 ≤ scaleD n := by exact_mod_cast hdn
  have hc : 2 * (|c / Real.log 2| + 4) < (scaleD n : ℝ) := by linarith
  have hM := (window_data n M t h hn512 hw).1
  have hMr : (0 : ℝ) < M := by exact_mod_cast (show 0 < M by omega)
  have hlogcap : Real.logb 2 (affordCap c n M) < (M : ℝ) * scaleD n - 4 * M := by
    have hcM := mul_lt_mul_of_pos_right hc hMr
    have hcap := affordCap_log_bound c n M
    nlinarith
  have hbd := lowerBd_window_estimate n M t h hn512 hw
  unfold lowerBd at hY
  have hlogY : Real.logb 2 (affordCap c n M) < Real.logb 2 Y :=
    hlogcap.trans (hbd.trans_lt hY)
  have hYpos : (0 : ℝ) < Y := by
    by_contra! hY0
    have hy : Y = 0 := by exact_mod_cast (le_antisymm hY0 (Nat.cast_nonneg Y))
    subst Y
    rw [Nat.cast_zero, Real.logb_zero] at hY
    have hd : (4 : ℝ) < scaleD n := by exact_mod_cast (show 4 < scaleD n by unfold scaleD; omega)
    nlinarith
  exact (Real.logb_lt_logb_iff (by norm_num) (affordCap_pos c n M) hYpos).mp hlogY

theorem windowPart_of_lowerPart (hl : lowerPart) : windowPart := by
  intro c
  obtain ⟨n₀, hn₀, hafford⟩ := eventual_lowerBd_afford c
  refine ⟨n₀, ?_⟩
  intro n hn M t h hw
  obtain ⟨hM, hd, _, _, _, hprice⟩ := window_data n M t h (by omega) hw
  refine ⟨hd, hprice, ?_⟩
  intro s v hv U V hrow hU hV F P' Q' hF hP hQ hprimitive Y hheight
  have hb := lowerRenewalPart_of_lowerPart hl M h t hM hd s v hv U V hrow hU hV
    F P' Q' hF hP hQ hprimitive Y hheight
  exact hafford n hn M t h hw Y hb

lemma contact_cross_dvd (h t s K : ℕ) (P Q : ℤ[X])
    (hc : X ^ K ∣ P - Q * gPoly (perWord h t s) K) :
    X ^ K ∣ P * perDen h t - Q * perNum h t s := by
  have h1 := hc.mul_right (perDen h t)
  have h2 := (perPair_contact h t s K).mul_left Q
  convert dvd_sub h1 h2 using 1 <;> ring

lemma cancel_power_contact (F D : ℤ[X]) (hF : F ≠ 0) (hD : D ≠ 0) (K : ℕ)
    (hc : X ^ K ∣ F * D) : X ^ (K - F.natDegree) ∣ D := by
  have ht := le_natTrailingDegree (mul_ne_zero hF hD) (X_pow_dvd_iff.mp hc)
  rw [natTrailingDegree_mul hF hD] at ht
  have hf := natTrailingDegree_le_natDegree F
  apply X_pow_dvd_iff.mpr
  intro i hi
  exact coeff_eq_zero_of_lt_natTrailingDegree (by omega)

lemma divided_pair_degrees (P Q F P' Q' : ℤ[X]) (m : ℕ)
    (hnz : P ≠ 0 ∨ Q ≠ 0) (hP : P = F * P') (hQ : Q = F * Q')
    (hPd : P.natDegree ≤ m) (hQd : Q.natDegree ≤ m) :
    F.natDegree ≤ m ∧ P'.natDegree ≤ m - F.natDegree ∧ Q'.natDegree ≤ m - F.natDegree := by
  have hF : F ≠ 0 := by rintro rfl; simp [hP, hQ] at hnz
  have hf : F.natDegree ≤ m := by
    rcases hnz with hp | hq
    · have hp' : P' ≠ 0 := by rintro rfl; simp [hP] at hp
      rw [hP, natDegree_mul hF hp'] at hPd
      omega
    · have hq' : Q' ≠ 0 := by rintro rfl; simp [hQ] at hq
      rw [hQ, natDegree_mul hF hq'] at hQd
      omega
  refine ⟨hf, ?_, ?_⟩
  · by_cases hp' : P' = 0
    · simp [hp']
    · rw [hP, natDegree_mul hF hp'] at hPd
      omega
  · by_cases hq' : Q' = 0
    · simp [hq']
    · rw [hQ, natDegree_mul hF hq'] at hQd
      omega

lemma residual_after_cancellation (M h t s v : ℕ) (hM : 64 ≤ M) (hd : LowerData M h t)
    (hv : v < winL M) (P Q F P' Q' : ℤ[X])
    (hnz : P ≠ 0 ∨ Q ≠ 0) (hPd : P.natDegree ≤ winL M - v)
    (hQd : Q.natDegree ≤ winL M - v)
    (hc : X ^ (M - v) ∣ P - Q * gPoly (perWord h t s) (M - v))
    (hshare : P * perDen h t ≠ Q * perNum h t s)
    (hF : F ≠ 0) (hP : P = F * P') (hQ : Q = F * Q') :
    ∃ T : ℤ[X], T ≠ 0 ∧ T.natDegree < t ∧
      P' * perDen h t - Q' * perNum h t s = X ^ (M - v - F.natDegree) * T := by
  have hp : 0 < 2 * h + t := by have := hd.2.2.1; omega
  have hD : P' * perDen h t - Q' * perNum h t s ≠ 0 := by
    intro he
    apply hshare
    have he' := sub_eq_zero.mp he
    rw [hP, hQ]
    calc
      _ = F * (P' * perDen h t) := by ring
      _ = F * (Q' * perNum h t s) := by rw [he']
      _ = _ := by ring
  have hdiv := contact_cross_dvd h t s (M - v) P Q hc
  rw [hP, hQ] at hdiv
  have hdiv' : X ^ (M - v) ∣ F * (P' * perDen h t - Q' * perNum h t s) := by
    convert hdiv using 1 <;> ring
  obtain ⟨T, hT⟩ := cancel_power_contact F _ hF hD (M - v) hdiv'
  have hT0 : T ≠ 0 := by rintro rfl; simp at hT; exact hD hT
  obtain ⟨hf, hP'd, hQ'd⟩ := divided_pair_degrees P Q F P' Q' (winL M - v) hnz hP hQ hPd hQd
  have hdeg : (P' * perDen h t - Q' * perNum h t s).natDegree ≤
      winL M - v - F.natDegree + (2 * h + t) := by
    apply (natDegree_sub_le _ _).trans
    apply max_le
    · exact natDegree_mul_le.trans (Nat.add_le_add hP'd (perDen_natDegree h t hp).le)
    · exact natDegree_mul_le.trans (Nat.add_le_add hQ'd ((gPoly_natDegree _ _).trans (Nat.sub_le _ _)))
  rw [hT, natDegree_mul (pow_ne_zero _ X_ne_zero) hT0, natDegree_X_pow] at hdeg
  have hhr := hd.1.2.1
  refine ⟨T, hT0, ?_, hT⟩
  unfold winR winL at *
  omega

lemma perNum_mul_height (h t s Y : ℕ) (hp : 0 < 2 * h + t)
    (Q : ℤ[X]) (hQ : ∀ i, |Q.coeff i| ≤ Y) (i : ℕ) :
    |(Q * perNum h t s).coeff i| ≤ (2 * h + t) * (2 : ℤ) ^ h * Y := by
  simp only [perNum, gPoly, mul_sum, finsetSum_coeff, ← mul_assoc, coeff_mul_X_pow', coeff_mul_C]
  calc
    _ ≤ ∑ k ∈ range (2 * h + t), |if k ≤ i then
        Q.coeff (i - k) * (cSeq (perWord h t s) k : ℤ) else 0| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _k ∈ range (2 * h + t), (2 : ℤ) ^ h * Y := by
      apply sum_le_sum
      intro k hk
      split_ifs with hki
      · have hci := (perPair_height h t s hp k).1
        change |(gPoly (perWord h t s) (2 * h + t)).coeff k| ≤ _ at hci
        rw [gPoly_coeff, ite_eq_left (mem_range.mp hk)] at hci
        rw [abs_mul, mul_comm]
        exact mul_le_mul (by simpa using hci) (hQ _) (abs_nonneg _) (by positivity)
      · simp
    _ = _ := by simp; push_cast; ring

lemma perDen_mul_height (h t Y : ℕ) (P : ℤ[X]) (hP : ∀ i, |P.coeff i| ≤ Y) (i : ℕ) :
    |(P * perDen h t).coeff i| ≤ ((2 : ℤ) ^ h + 1) * Y := by
  simp only [perDen, mul_sub, mul_one, ← mul_assoc, coeff_sub, coeff_mul_X_pow', coeff_mul_C]
  calc
    _ ≤ |P.coeff i| + |if 2 * h + t ≤ i then P.coeff (i - (2 * h + t)) * 2 ^ h else 0| := abs_sub _ _
    _ ≤ (Y : ℤ) + Y * 2 ^ h := by
      apply add_le_add (hP _)
      split_ifs
      · rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℤ) ≤ 2 ^ h)]
        exact mul_le_mul_of_nonneg_right (hP _) (by positivity)
      · simp
    _ = _ := by ring

lemma cross_height (h t s Y : ℕ) (hp : 0 < 2 * h + t) (P Q : ℤ[X])
    (hheight : HeightLE P Q Y) (i : ℕ) :
    |(P * perDen h t - Q * perNum h t s).coeff i| ≤
      ((2 * h + t + 2 : ℕ) : ℤ) * 2 ^ h * Y := by
  rw [coeff_sub]
  have hp' := perDen_mul_height h t Y P (fun i => (hheight i).1) i
  have hq' := perNum_mul_height h t s Y hp Q (fun i => (hheight i).2) i
  have htwo : (1 : ℤ) ≤ 2 ^ h := one_le_pow₀ (by norm_num)
  have hab := abs_sub ((P * perDen h t).coeff i) ((Q * perNum h t s).coeff i)
  push_cast
  nlinarith

lemma residual_height (h t s Y K : ℕ) (hp : 0 < 2 * h + t) (P Q T : ℤ[X])
    (hheight : HeightLE P Q Y)
    (he : P * perDen h t - Q * perNum h t s = X ^ K * T) (i : ℕ) :
    |T.coeff i| ≤ ((2 * h + t + 2 : ℕ) : ℤ) * 2 ^ h * Y := by
  have h := cross_height h t s Y hp P Q hheight (i + K)
  rw [he, coeff_X_pow_mul] at h
  exact h

lemma two_pow_binomial_irreducible (h t : ℕ) (ht : 0 < t) (hcop : t.Coprime h) :
    Irreducible (X ^ t - C (2 ^ h : ℚ)) := by
  have hnotunit : ¬ IsUnit (X ^ t - C (2 ^ h : ℚ)) := by
    rw [Polynomial.isUnit_iff_degree_eq_zero, degree_X_pow_sub_C ht]
    simp [ne_of_gt ht]
  obtain ⟨g, hg, hgd⟩ := WfDvdMonoid.exists_irreducible_factor hnotunit
    (X_pow_sub_C_ne_zero ht (2 ^ h : ℚ))
  suffices he : g.natDegree = t from
    (associated_of_dvd_of_natDegree_le hgd (X_pow_sub_C_ne_zero ht (2 ^ h : ℚ))
      (he.trans natDegree_X_pow_sub_C.symm).ge).irreducible hg
  have key : (Algebra.norm ℚ (AdjoinRoot.root g)) ^ t = (2 ^ h : ℚ) ^ g.natDegree := by
    have he := eval₂_eq_zero_of_dvd_of_eval₂_eq_zero _ _ hgd (AdjoinRoot.eval₂_root g)
    rw [eval₂_sub, eval₂_pow, eval₂_C, eval₂_X, sub_eq_zero] at he
    rw [← map_pow, he, ← AdjoinRoot.algebraMap_eq, Algebra.norm_algebraMap,
      (AdjoinRoot.powerBasis hg.ne_zero).finrank, AdjoinRoot.powerBasis_dim hg.ne_zero]
  have hv := congrArg (padicValRat 2) key
  have htwo : padicValRat 2 (2 : ℚ) = 1 := by
    change padicValRat 2 ((2 : ℕ) : ℚ) = 1
    exact padicValRat.self (by decide)
  simp only [padicValRat.pow, htwo, mul_one] at hv
  have hdInt : (t : ℤ) ∣ (h : ℤ) * g.natDegree := by
    refine ⟨padicValRat 2 (Algebra.norm ℚ (AdjoinRoot.root g)), ?_⟩
    nlinarith [hv]
  have hdNat : t ∣ h * g.natDegree := by exact_mod_cast hdInt
  have hdt : t ∣ g.natDegree := hcop.dvd_of_dvd_mul_left hdNat
  have hgp : 0 < g.natDegree := natDegree_pos_iff_degree_pos.mpr (Polynomial.degree_pos_of_irreducible hg)
  have hge : t ≤ g.natDegree := Nat.le_of_dvd hgp hdt
  have hle : g.natDegree ≤ t := by
    simpa only [natDegree_X_pow_sub_C] using natDegree_le_of_dvd hgd (X_pow_sub_C_ne_zero ht (2 ^ h : ℚ))
  omega

lemma odd_coprime_two_pow (h t : ℕ) (hh : Odd h) (ht : ∃ j, t = 2 ^ j) : t.Coprime h := by
  obtain ⟨j, rfl⟩ := ht
  exact (Nat.coprime_two_left.mpr hh).pow_left j

noncomputable def powerBasisOfDegree {K : Type*} [Field K] [Algebra ℚ K]
    [FiniteDimensional ℚ K] (x : K)
    (hx : (minpoly ℚ x).natDegree = Module.finrank ℚ K) : PowerBasis ℚ K where
  gen := x
  dim := (minpoly ℚ x).natDegree
  basis := basisOfLinearIndependentOfCardEqFinrank' (fun i : Fin (minpoly ℚ x).natDegree => x ^ i.val)
    (linearIndependent_pow (K := ℚ) x) (by simpa using hx)
  basis_eq_pow := by intro i; simp [basisOfLinearIndependentOfCardEqFinrank']

lemma norm_one_sub_of_minpoly {K : Type*} [Field K] [Algebra ℚ K]
    [FiniteDimensional ℚ K] (x : K)
    (hx : (minpoly ℚ x).natDegree = Module.finrank ℚ K) :
    Algebra.norm ℚ (1 - x) = (minpoly ℚ x).eval 1 := by
  let pb := powerBasisOfDegree x hx
  rw [Algebra.norm_eq_matrix_det pb.basis, map_sub, map_one]
  have he : (1 - Algebra.leftMulMatrix pb.basis x).det =
      (Algebra.leftMulMatrix pb.basis x).charpoly.eval 1 := by
    simpa using (Matrix.eval_charpoly (Algebra.leftMulMatrix pb.basis x) 1).symm
  rw [he]
  have hc : (Algebra.leftMulMatrix pb.basis x).charpoly = minpoly ℚ x := by
    exact charpoly_leftMulMatrix pb
  rw [hc]

lemma binomial_minpoly {K : Type*} [Field K] [Algebra ℚ K]
    (e t : ℕ) (ht : 0 < t) (hc : t.Coprime e) (x : K) (hx : x ^ t = 2 ^ e) :
    minpoly ℚ x = X ^ t - C (2 ^ e : ℚ) := by
  symm
  apply minpoly.eq_of_irreducible_of_monic (two_pow_binomial_irreducible e t ht hc)
  · simp only [map_sub, map_pow, aeval_X, aeval_C, map_ofNat, hx, sub_self]
  · exact monic_X_pow_sub_C _ (ne_of_gt ht)

lemma norm_one_sub_binomial {K : Type*} [Field K] [Algebra ℚ K]
    [FiniteDimensional ℚ K] (e t : ℕ) (ht : 0 < t) (hc : t.Coprime e)
    (hdegree : Module.finrank ℚ K = t) (x : K) (hx : x ^ t = 2 ^ e) :
    Algebra.norm ℚ (1 - x) = 1 - (2 : ℚ) ^ e := by
  have hmin := binomial_minpoly e t ht hc x hx
  rw [norm_one_sub_of_minpoly x (by rw [hmin, natDegree_X_pow_sub_C, hdegree]), hmin]
  simp

lemma auxiliary_norms {K : Type*} [Field K] [Algebra ℚ K] [FiniteDimensional ℚ K]
    (h t : ℕ) (ht : 0 < t) (hc : t.Coprime h) (hdegree : Module.finrank ℚ K = t)
    (x : K) (hx : x ^ t = 2 ^ h) :
    Algebra.norm ℚ (1 - x) = 1 - (2 : ℚ) ^ h ∧
    Algebra.norm ℚ (1 - 2 * x) = 1 - (2 : ℚ) ^ (h + t) ∧
    Algebra.norm ℚ (1 - 2 ^ h * x ^ h) = 1 - (2 : ℚ) ^ (h * (h + t)) := by
  refine ⟨norm_one_sub_binomial h t ht hc hdegree x hx, ?_, ?_⟩
  · apply norm_one_sub_binomial (h + t) t ht (by simpa using hc) hdegree
    rw [mul_pow, hx, pow_add]
    ring
  · have hcop : t.Coprime (h * (h + t)) := hc.mul_right (by simpa using hc)
    apply norm_one_sub_binomial (h * (h + t)) t ht hcop hdegree
    rw [mul_pow, ← pow_mul x h t, Nat.mul_comm h t, pow_mul x t h, hx]
    simp only [← pow_mul, ← pow_add]
    congr 1
    ring

lemma small_auxiliary_eval_ne_zero {K : Type*} [Field K] [Algebra ℚ K]
    (h t : ℕ) (ht : 0 < t) (hc : t.Coprime h) (x : K) (hx : x ^ t = 2 ^ h)
    (T : ℤ[X]) (hT : T ≠ 0) (hdT : T.natDegree < t) : aeval x T ≠ 0 := by
  intro he
  have he' : aeval x (T.map (Int.castRingHom ℚ)) = 0 := by
    simpa only [aeval_def, eval₂_map, RingHom.eq_intCast'] using he
  have hdiv := minpoly.dvd ℚ x he'
  have hmap : T.map (Int.castRingHom ℚ) ≠ 0 := by
    exact mt (Polynomial.map_eq_zero_iff (Int.cast_injective (α := ℚ))).mp hT
  have hdeg := natDegree_le_of_dvd hdiv hmap
  rw [binomial_minpoly h t ht hc x hx, natDegree_X_pow_sub_C,
    natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ))] at hdeg
  omega

lemma auxiliary_den_factor {R : Type*} [CommRing R] (h t : ℕ) (x : R)
    (hx : x ^ t = 2 ^ h) :
    aeval x (perDen h t) = (1 - 2 ^ h * x ^ h) * (1 + 2 ^ h * x ^ h) := by
  simp only [perDen, map_sub, map_mul, map_pow, aeval_C, aeval_X, map_one, map_ofNat]
  rw [pow_add, hx, pow_mul]
  ring

lemma auxiliary_num_dvd {R : Type*} [CommRing R] (h t s : ℕ) (hp : 0 < 2 * h + t)
    (x : R) (hx : x ^ t = 2 ^ h) :
    (1 - 2 ^ h * x ^ h) ∣ (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ s * aeval x (perNum h t s) := by
  have hd : (1 - 2 ^ h * x ^ h) ∣ aeval x (perDen h t) := by
    rw [auxiliary_den_factor h t x hx]
    exact dvd_mul_right _ _
  induction s with
  | zero =>
    have he := congrArg (aeval x) (perNum_zero_identity h t)
    simp only [map_mul, map_add, map_sub, map_one, map_pow, aeval_C, aeval_X, map_ofNat] at he
    simp only [pow_zero, mul_one]
    rw [he]
    exact dvd_add (hd.mul_left _) (dvd_mul_left _ _)
  | succ s ih =>
    have he := congrArg (aeval x) (perNum_rotate h t s hp)
    simp only [map_mul, map_sub, map_pow, aeval_C, aeval_X, map_ofNat] at he
    have hd' := hd.mul_left ((1 - x) * (1 - 2 * x) * 2 ^ s * x ^ s)
    have hsub := dvd_sub ih hd'
    have hshift : (1 - 2 ^ h * x ^ h) ∣
        (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ s * (2 ^ perWord h t s 0 * x * aeval x (perNum h t (s + 1))) := by
      rw [he]
      convert hsub using 1 <;> ring
    have hb : perWord h t s 0 = 0 ∨ perWord h t s 0 = 1 := by have := perWord_le h t s 0; omega
    rcases hb with hb | hb
    · have htwice := hshift.mul_left 2
      convert htwice using 1 <;> rw [hb] <;> simp only [pow_zero, one_mul, pow_succ] <;> ring
    · convert hshift using 1 <;> rw [hb] <;> simp only [pow_one, pow_succ] <;> ring

lemma auxiliary_residual_dvd {R : Type*} [CommRing R] (h t s K : ℕ) (hp : 0 < 2 * h + t)
    (x : R) (hx : x ^ t = 2 ^ h) (P Q T : ℤ[X])
    (he : P * perDen h t - Q * perNum h t s = X ^ K * T) :
    (1 - 2 ^ h * x ^ h) ∣
      (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ (s + K) * aeval x T := by
  have hA := auxiliary_num_dvd h t s hp x hx
  have hB : (1 - 2 ^ h * x ^ h) ∣ aeval x (perDen h t) := by
    rw [auxiliary_den_factor h t x hx]
    exact dvd_mul_right _ _
  have hsub := dvd_sub
    (hB.mul_left ((1 - x) * (1 - 2 * x) * 2 ^ s * x ^ s * aeval x P))
    (hA.mul_left (aeval x Q))
  have hev := congrArg (aeval x) he
  simp only [map_sub, map_mul, map_pow, aeval_X] at hev
  have heq : (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ (s + K) * aeval x T =
      (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ s * (aeval x P * aeval x (perDen h t) - aeval x Q * aeval x (perNum h t s)) := by
    rw [hev, pow_add]
    ring
  rw [heq]
  convert hsub using 1 <;> ring

lemma binomial_root_integral {K : Type*} [Field K] [Algebra ℚ K]
    (h t : ℕ) (ht : 0 < t) (x : K) (hx : x ^ t = 2 ^ h) : IsIntegral ℤ x := by
  refine ⟨X ^ t - C (2 ^ h : ℤ), monic_X_pow_sub_C _ (ne_of_gt ht), ?_⟩
  change aeval x (X ^ t - C (2 ^ h : ℤ)) = 0
  simp only [map_sub, map_pow, aeval_X, aeval_C, map_ofNat, hx, sub_self]

lemma norm_integral_integer {K : Type*} [Field K] [Algebra ℚ K]
    (x : K) (hx : IsIntegral ℤ x) : ∃ z : ℤ, (z : ℚ) = Algebra.norm ℚ x := by
  exact IsIntegrallyClosed.isIntegral_iff.mp (Algebra.isIntegral_norm ℚ hx)

lemma norm_binomial_root {K : Type*} [Field K] [Algebra ℚ K]
    [FiniteDimensional ℚ K] (h t : ℕ) (ht : 0 < t) (hc : t.Coprime h)
    (hdegree : Module.finrank ℚ K = t) (x : K) (hx : x ^ t = 2 ^ h) :
    Algebra.norm ℚ x = (-1 : ℚ) ^ (t + 1) * 2 ^ h := by
  have hmin := binomial_minpoly h t ht hc x hx
  let pb := powerBasisOfDegree x (by rw [hmin, natDegree_X_pow_sub_C, hdegree])
  have hnorm := Algebra.PowerBasis.norm_gen_eq_coeff_zero_minpoly pb
  change Algebra.norm ℚ x = (-1) ^ (minpoly ℚ x).natDegree * (minpoly ℚ x).coeff 0 at hnorm
  rw [hmin, natDegree_X_pow_sub_C] at hnorm
  simp only [coeff_sub, coeff_X_pow, ite_eq_right (ne_of_gt ht).symm, coeff_C_zero,
    zero_sub] at hnorm
  rw [hnorm, pow_succ]
  ring

lemma coprime_two_sub_one (e : ℕ) (he : 0 < e) : IsCoprime ((2 : ℤ) ^ e - 1) 2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (ne_of_gt he)
  refine ⟨-1, 2 ^ k, ?_⟩
  rw [pow_succ]
  ring

lemma integral_eval {K : Type*} [Field K] (x : K) (hx : IsIntegral ℤ x) (T : ℤ[X]) :
    IsIntegral ℤ (aeval x T) := by
  induction T using Polynomial.induction_on' with
  | add P Q hP hQ => simpa only [map_add] using hP.add hQ
  | monomial n a =>
    rw [aeval_monomial]
    exact (isIntegral_algebraMap (R := ℤ) (A := K)).mul (hx.pow n)

lemma auxiliary_integral_divisibility {K : Type*} [Field K] [Algebra ℚ K]
    (h t s k : ℕ) (ht : 0 < t) (x : K) (hx : x ^ t = 2 ^ h) (P Q T : ℤ[X])
    (he : P * perDen h t - Q * perNum h t s = X ^ k * T) :
    ∃ y : K, IsIntegral ℤ y ∧
      (1 - x) * (1 - 2 * x) * 2 ^ s * x ^ (s + k) * aeval x T =
        (1 - 2 ^ h * x ^ h) * y := by
  let x' : integralClosure ℤ K := ⟨x, binomial_root_integral h t ht x hx⟩
  have hx' : x' ^ t = 2 ^ h := by apply Subtype.ext; exact hx
  obtain ⟨y, hy⟩ := auxiliary_residual_dvd h t s k (by omega) x' hx' P Q T he
  refine ⟨y.val, y.property, ?_⟩
  have hy' := congrArg (fun a : integralClosure ℤ K => (a : K)) hy
  have htwo : ((2 : integralClosure ℤ K) : K) = 2 := by
    exact map_ofNat (integralClosure ℤ K).val 2
  simpa [Polynomial.aeval_subalgebra_coe, htwo, x'] using hy'

lemma geom_sum_large (r : ℝ) (hr : 2 ≤ r) (t : ℕ) (ht : 0 < t) :
    (∑ i ∈ range t, r ^ i) ≤ 2 * r ^ (t - 1) := by
  have hgeom := geom_sum_mul r t
  have htp : t = (t - 1) + 1 := by omega
  have hpoweq : r ^ t = r ^ (t - 1) * r := by conv_lhs => rw [htp, pow_succ]
  rw [hpoweq] at hgeom
  have hpow : 0 ≤ r ^ (t - 1) := by positivity
  have hmul : r ^ (t - 1) * r ≤ 2 * r ^ (t - 1) * (r - 1) := by nlinarith
  have hrpos : 0 < r - 1 := by linarith
  apply (mul_le_mul_iff_left₀ hrpos).mp
  nlinarith

lemma eval_height_outside (T : ℤ[X]) (t : ℕ) (ht : 0 < t) (hd : T.natDegree < t)
    (B : ℝ) (hB : 0 ≤ B) (hc : ∀ i, |(T.coeff i : ℝ)| ≤ B)
    (z : ℂ) (hz : 2 ≤ ‖z‖) : ‖aeval z T‖ ≤ 2 * B * ‖z‖ ^ (t - 1) := by
  rw [aeval_eq_sum_range' hd]
  simp only [Algebra.smul_def]
  calc
    _ ≤ ∑ i ∈ range t, ‖(algebraMap ℤ ℂ) (T.coeff i) * z ^ i‖ := norm_sum_le _ _
    _ ≤ ∑ i ∈ range t, B * ‖z‖ ^ i := by
      apply sum_le_sum
      intro i _
      rw [norm_mul, norm_pow]
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      simpa [Complex.norm_intCast, Real.norm_eq_abs] using hc i
    _ = B * ∑ i ∈ range t, ‖z‖ ^ i := (mul_sum _ _ _).symm
    _ ≤ B * (2 * ‖z‖ ^ (t - 1)) := mul_le_mul_of_nonneg_left (geom_sum_large _ hz t ht) hB
    _ = _ := by ring

lemma auxiliary_norm_upper {K : Type*} [Field K] [Algebra ℚ K] [FiniteDimensional ℚ K]
    (h t : ℕ) (ht : 0 < t) (hth : t ≤ h) (hc : t.Coprime h)
    (hdegree : Module.finrank ℚ K = t) (x : K) (hx : x ^ t = 2 ^ h)
    (T : ℤ[X]) (hT : T.natDegree < t) (B : ℝ) (hB : 1 ≤ B)
    (hcoeff : ∀ i, |(T.coeff i : ℝ)| ≤ B) :
    ‖Algebra.norm ℚ (aeval x T)‖ ≤ (2 * B) ^ t * (2 : ℝ) ^ (h * (t - 1)) := by
  classical
  have hn : ∀ y : K, ‖Algebra.norm ℚ y‖ = ∏ σ : K →ₐ[ℚ] ℂ, ‖σ y‖ := by
    intro y
    have he := congrArg norm (Algebra.norm_eq_prod_embeddings ℚ ℂ y)
    simpa [norm_prod, Complex.norm_ratCast, ← Rat.norm_cast_real, Real.norm_eq_abs] using he
  have hrootnorm : ‖Algebra.norm ℚ x‖ = (2 : ℝ) ^ h := by
    rw [norm_binomial_root h t ht hc hdegree x hx]
    simp [norm_mul, norm_pow, ← Rat.norm_cast_real]
  have hcard : Fintype.card (K →ₐ[ℚ] ℂ) ≤ t := by
    simpa [hdegree, Nat.card_eq_fintype_card] using card_algHom_le_finrank ℚ K ℂ
  rw [hn]
  calc
    _ ≤ ∏ σ : K →ₐ[ℚ] ℂ, (2 * B * ‖σ x‖ ^ (t - 1)) := by
      apply Finset.prod_le_prod₀
      · intro σ _; exact norm_nonneg _
      · intro σ _
        have hxσ : (σ x) ^ t = (2 : ℂ) ^ h := by simpa only [map_pow, map_ofNat] using congrArg σ hx
        have hnormσ : ‖σ x‖ ^ t = (2 : ℝ) ^ h := by
          simpa [norm_pow, Complex.norm_ofNat] using congrArg norm hxσ
        have hσ : (2 : ℝ) ≤ ‖σ x‖ := by
          apply le_of_pow_le_pow_left₀ (ne_of_gt ht) (norm_nonneg _)
          rw [hnormσ]
          exact pow_le_pow_right₀ (by norm_num) hth
        have heval : σ (aeval x T) = aeval (σ x) T := by
          exact (Polynomial.aeval_algHom_apply (σ.restrictScalars ℤ) x T).symm
        rw [heval]
        exact eval_height_outside T t ht hT B (by linarith) hcoeff (σ x) hσ
    _ = (2 * B) ^ Fintype.card (K →ₐ[ℚ] ℂ) * (2 : ℝ) ^ (h * (t - 1)) := by
      rw [prod_mul_distrib, prod_const, card_univ, prod_pow, ← hn x, hrootnorm, ← pow_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by linarith) hcard) (by positivity)

lemma auxiliary_norm_divisibility {K : Type*} [Field K] [Algebra ℚ K] [FiniteDimensional ℚ K]
    (h t s k : ℕ) (hh : 0 < h) (ht : 0 < t) (hc : t.Coprime h)
    (hdegree : Module.finrank ℚ K = t) (x : K) (hx : x ^ t = 2 ^ h)
    (P Q T : ℤ[X]) (he : P * perDen h t - Q * perNum h t s = X ^ k * T) :
    ∃ z : ℤ, (z : ℚ) = Algebra.norm ℚ (aeval x T) ∧
      ((2 : ℤ) ^ (h * (h + t)) - 1) ∣ (2 ^ h - 1) * (2 ^ (h + t) - 1) * z := by
  obtain ⟨y, hy, heq⟩ := auxiliary_integral_divisibility h t s k ht x hx P Q T he
  obtain ⟨zy, hzy⟩ := norm_integral_integer y hy
  obtain ⟨zT, hzT⟩ := norm_integral_integer (aeval x T) (integral_eval x (binomial_root_integral h t ht x hx) T)
  obtain ⟨hn1, hn2, hn3⟩ := auxiliary_norms h t ht hc hdegree x hx
  have hnx := norm_binomial_root h t ht hc hdegree x hx
  have hnTwo : Algebra.norm ℚ (2 : K) = (2 : ℚ) ^ t := by
    simpa only [hdegree, Nat.cast_ofNat] using Algebra.norm_natCast (R := ℚ) (S := K) 2
  have hn := congrArg (Algebra.norm ℚ) heq
  simp only [map_mul, map_pow, hn1, hn2, hn3, hnTwo, hnx, ← hzy, ← hzT] at hn
  have hint : (1 - (2 : ℤ) ^ h) * (1 - 2 ^ (h + t)) * (2 ^ t) ^ s *
      ((-1) ^ (t + 1) * 2 ^ h) ^ (s + k) * zT = (1 - 2 ^ (h * (h + t))) * zy := by
    exact_mod_cast hn
  let D : ℤ := 2 ^ (h * (h + t)) - 1
  have hd : D ∣ ((2 : ℤ) ^ t) ^ s * ((-1) ^ (t + 1) * 2 ^ h) ^ (s + k) *
      ((2 ^ h - 1) * (2 ^ (h + t) - 1) * zT) := by
    refine ⟨-zy, ?_⟩
    dsimp [D]
    linear_combination hint
  have hcop2 : IsCoprime D 2 := coprime_two_sub_one _ (by positivity)
  have hcopneg : IsCoprime D ((-1 : ℤ) ^ (t + 1)) := by
    exact IsCoprime.pow_right (isCoprime_one_right.neg_right)
  have hcoproot : IsCoprime D ((-1) ^ (t + 1) * 2 ^ h) := hcopneg.mul_right hcop2.pow_right
  have hcop : IsCoprime D ((2 ^ t) ^ s * ((-1) ^ (t + 1) * 2 ^ h) ^ (s + k)) :=
    (hcop2.pow_right.pow_right).mul_right hcoproot.pow_right
  exact ⟨zT, hzT, hcop.dvd_of_dvd_mul_left hd⟩

lemma power_ratio_lower (h t : ℕ) (hh : 4 ≤ h) (ht : t ≤ h) :
    (((2 : ℤ) ^ h - 1) * (2 ^ (h + t) - 1)) *
      2 ^ (h * (h + t) - (2 * h + t)) < 2 ^ (h * (h + t)) - 1 := by
  have he : 2 * h + t ≤ h * (h + t) := by nlinarith
  have hexp : h * (h + t) = h + (h + t) + (h * (h + t) - (2 * h + t)) := by omega
  have hpw : (2 : ℤ) ^ (h * (h + t)) =
      2 ^ h * 2 ^ (h + t) * 2 ^ (h * (h + t) - (2 * h + t)) := by
    conv_lhs => rw [hexp, pow_add, pow_add]
  rw [hpw]
  have h1 : (2 : ℤ) ≤ 2 ^ h := by
    simpa using (pow_le_pow_right₀ (by norm_num : (1 : ℤ) ≤ 2) (by omega : 1 ≤ h))
  have h2 : (2 : ℤ) ≤ 2 ^ (h + t) := by
    simpa using (pow_le_pow_right₀ (by norm_num : (1 : ℤ) ≤ 2) (by omega : 1 ≤ h + t))
  have h3 : (1 : ℤ) ≤ 2 ^ (h * (h + t) - (2 * h + t)) := one_le_pow₀ (by norm_num)
  nlinarith

lemma auxiliary_norm_lower {K : Type*} [Field K] [Algebra ℚ K] [FiniteDimensional ℚ K]
    (h t s k : ℕ) (hh : 4 ≤ h) (ht : 0 < t) (hth : t ≤ h) (hc : t.Coprime h)
    (hdegree : Module.finrank ℚ K = t) (x : K) (hx : x ^ t = 2 ^ h)
    (P Q T : ℤ[X]) (hT : T ≠ 0) (hdT : T.natDegree < t)
    (he : P * perDen h t - Q * perNum h t s = X ^ k * T) :
    (2 : ℝ) ^ (h * (h + t) - (2 * h + t)) < ‖Algebra.norm ℚ (aeval x T)‖ := by
  obtain ⟨z, hz, hdiv⟩ := auxiliary_norm_divisibility h t s k (by omega) ht hc hdegree x hx P Q T he
  have hnz : z ≠ 0 := by
    intro hz0
    have hn : Algebra.norm ℚ (aeval x T) = 0 := by rw [← hz, hz0]; norm_num
    exact small_auxiliary_eval_ne_zero h t ht hc x hx T hT hdT (Algebra.norm_eq_zero_iff.mp hn)
  have ha : (0 : ℤ) < 2 ^ h - 1 := by have := one_lt_pow₀ (by norm_num : (1 : ℤ) < 2) (by omega : h ≠ 0); omega
  have hb : (0 : ℤ) < 2 ^ (h + t) - 1 := by have := one_lt_pow₀ (by norm_num : (1 : ℤ) < 2) (by omega : h + t ≠ 0); omega
  have hab := mul_pos ha hb
  have hle := Int.le_abs_of_dvd (mul_ne_zero (ne_of_gt hab) hnz) hdiv
  rw [abs_mul, abs_of_pos hab] at hle
  have hpow := power_ratio_lower h t hh hth
  have hsmall : (2 : ℤ) ^ (h * (h + t) - (2 * h + t)) < |z| := by nlinarith
  rw [← hz, Int.norm_cast_rat, Int.norm_eq_abs]
  exact_mod_cast hsmall

lemma small_residual_lower_bound (h t s k Y : ℕ) (hh : 4 ≤ h) (ht : 0 < t)
    (hth : t ≤ h) (hc : t.Coprime h) (P Q T : ℤ[X]) (hT : T ≠ 0)
    (hdT : T.natDegree < t) (he : P * perDen h t - Q * perNum h t s = X ^ k * T)
    (hheight : HeightLE P Q Y) : lowerBd h t Y := by
  have hY : 1 ≤ Y := by
    by_contra! hY
    have hY0 : Y = 0 := by omega
    have hp0 : P = 0 := by
      ext i
      have hh := (hheight i).1
      rw [hY0, Nat.cast_zero] at hh
      exact abs_eq_zero.mp (le_antisymm hh (abs_nonneg _))
    have hq0 : Q = 0 := by
      ext i
      have hh := (hheight i).2
      rw [hY0, Nat.cast_zero] at hh
      exact abs_eq_zero.mp (le_antisymm hh (abs_nonneg _))
    rw [hp0, hq0, zero_mul, zero_mul, sub_self] at he
    exact hT ((mul_eq_zero.mp he.symm).resolve_left (pow_ne_zero _ X_ne_zero))
  let f : ℚ[X] := X ^ t - C (2 ^ h : ℚ)
  have hf : Irreducible f := two_pow_binomial_irreducible h t ht hc
  letI : Fact (Irreducible f) := ⟨hf⟩
  let K := AdjoinRoot f
  let x : K := AdjoinRoot.root f
  have hx : x ^ t = 2 ^ h := by
    have he := AdjoinRoot.eval₂_root f
    change eval₂ _ x (X ^ t - C (2 ^ h : ℚ)) = 0 at he
    rw [eval₂_sub, eval₂_pow, eval₂_X, eval₂_C] at he
    simp only [map_pow, map_ofNat, sub_eq_zero] at he
    exact he
  have hdegree : Module.finrank ℚ K = t := by
    have hd := (AdjoinRoot.powerBasis hf.ne_zero).finrank
    simpa only [AdjoinRoot.powerBasis_dim, f, natDegree_X_pow_sub_C] using hd
  let B : ℝ := ((2 * h + t + 2 : ℕ) : ℝ) * 2 ^ h * Y
  have hB : 1 ≤ B := by
    have hY' : (1 : ℝ) ≤ Y := by exact_mod_cast hY
    have hp : (1 : ℝ) ≤ (2 * h + t + 2 : ℕ) := by exact_mod_cast (show 1 ≤ 2 * h + t + 2 by omega)
    have htwo : (1 : ℝ) ≤ 2 ^ h := one_le_pow₀ (by norm_num)
    dsimp [B]
    nlinarith [mul_le_mul hp htwo (by norm_num) (by positivity)]
  have hcoeff : ∀ i, |(T.coeff i : ℝ)| ≤ B := by
    intro i
    dsimp [B]
    exact_mod_cast residual_height h t s Y k (by omega) P Q T hheight he i
  have hlo := auxiliary_norm_lower h t s k hh ht hth hc hdegree x hx P Q T hT hdT he
  have hhi := auxiliary_norm_upper h t ht hth hc hdegree x hx T hdT B hB hcoeff
  have hpow : (2 : ℝ) ^ (h * (h + t) - (2 * h + t)) <
      (2 * B) ^ t * 2 ^ (h * (t - 1)) := hlo.trans_le hhi
  have hlog := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) (by positivity) hpow
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one, mul_one] at hlog
  have hlogB : Real.logb 2 (2 * B) = 1 + Real.logb 2 ((2 * h + t : ℕ) + 2) + h + Real.logb 2 Y := by
    dsimp [B]
    rw [Real.logb_mul (by norm_num) (by positivity),
      Real.logb_mul (by positivity) (by positivity),
      Real.logb_mul (by positivity) (by positivity),
      Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
    push_cast
    ring
  rw [hlogB] at hlog
  have heNat : 2 * h + t ≤ h * (h + t) := by nlinarith
  have htNat : 1 ≤ t := by omega
  have heReal : ((h * (h + t) - (2 * h + t) : ℕ) : ℝ) = (h : ℝ) * (h + t) - (2 * h + t) := by
    rw [Nat.cast_sub heNat]
    push_cast
    ring
  rw [heReal, Nat.cast_mul, Nat.cast_sub htNat, Nat.cast_one] at hlog
  unfold lowerBd
  have htReal : (0 : ℝ) < t := by exact_mod_cast ht
  have hdiv : ((h : ℝ) ^ 2 - h) / t < Real.logb 2 Y + h + 2 + Real.logb 2 ((2 * h + t : ℕ) + 2) := by
    apply (div_lt_iff₀ htReal).mpr
    nlinarith
  linarith

theorem lowerPart_proved : lowerPart := by
  intro M h t hM hd s v hv P Q hnz hPd hQd hc hshare F P' Q' hF hP hQ _ Y hheight
  obtain ⟨T, hT, hdT, he⟩ := residual_after_cancellation M h t s v hM hd hv P Q F P' Q'
    hnz hPd hQd hc hshare hF hP hQ
  have ht : 4 ≤ t := hd.2.2.1
  have hth : t ≤ h := hd.2.2.2.1
  exact small_residual_lower_bound h t s (M - v - F.natDegree) Y (by omega) (by omega)
    hth (odd_coprime_two_pow h t hd.1.1 hd.2.1) P' Q' T hT hdT he hheight

theorem lowerRenewalPart_proved : lowerRenewalPart := lowerRenewalPart_of_lowerPart lowerPart_proved

theorem windowPart_proved : windowPart := windowPart_of_lowerPart lowerPart_proved

lemma raw_pair_lower_bound (M h t s : ℕ) (hM : 64 ≤ M) (hd : LowerData M h t)
    (P Q : ℤ[X]) (hnz : P ≠ 0 ∨ Q ≠ 0) (hPd : P.natDegree ≤ winL M)
    (hQd : Q.natDegree ≤ winL M)
    (hc : X ^ M ∣ P - Q * gPoly (perWord h t s) M)
    (hshare : P * perDen h t ≠ Q * perNum h t s) (Y : ℕ) (hheight : HeightLE P Q Y) :
    lowerBd h t Y := by
  have hv : 0 < winL M := by unfold winL; omega
  obtain ⟨T, hT, hdT, he⟩ := residual_after_cancellation M h t s 0 hM hd hv P Q 1 P Q
    hnz (by simpa using hPd) (by simpa using hQd) (by simpa using hc) hshare one_ne_zero
    (by simp) (by simp)
  have ht : 4 ≤ t := hd.2.2.1
  have hth : t ≤ h := hd.2.2.2.1
  exact small_residual_lower_bound h t s _ Y (by omega) (by omega) hth
    (odd_coprime_two_pow h t hd.1.1 hd.2.1) P Q T hT hdT he hheight

lemma affordable_sharing (c : ℝ) :
    ∃ n₀ : ℕ, 512 ≤ n₀ ∧ ∀ n ≥ n₀, ∀ M t h, Windows n M t h → ∀ s,
      ∀ pq ∈ affordableSet (affordCap c n M) M h t s,
        pq.1 * perDen h t = pq.2 * perNum h t s := by
  obtain ⟨n₀, hn₀, hafford⟩ := eventual_lowerBd_afford c
  refine ⟨n₀, hn₀, ?_⟩
  intro n hn M t h hw s pq hpq
  by_contra hshare
  obtain ⟨hnz, hP, hQ, hcontact, hheight⟩ := hpq
  obtain ⟨hM, hd, _, _, _, _⟩ := window_data n M t h (by omega) hw
  have hbound : HeightLE pq.1 pq.2 ⌊affordCap c n M⌋₊ := by
    intro i
    have hPnat : (pq.1.coeff i).natAbs ≤ ⌊affordCap c n M⌋₊ := by
      apply (Nat.le_floor_iff (affordCap_pos c n M).le).mpr
      rw [← Int.cast_natCast, Int.natCast_natAbs]
      exact (hheight i).1
    have hQnat : (pq.2.coeff i).natAbs ≤ ⌊affordCap c n M⌋₊ := by
      apply (Nat.le_floor_iff (affordCap_pos c n M).le).mpr
      rw [← Int.cast_natCast, Int.natCast_natAbs]
      exact (hheight i).2
    constructor
    · simpa only [Int.natCast_natAbs] using (show ((pq.1.coeff i).natAbs : ℤ) ≤ ⌊affordCap c n M⌋₊ by exact_mod_cast hPnat)
    · simpa only [Int.natCast_natAbs] using (show ((pq.2.coeff i).natAbs : ℤ) ≤ ⌊affordCap c n M⌋₊ by exact_mod_cast hQnat)
  have hbd := raw_pair_lower_bound M h t s hM hd pq.1 pq.2 hnz hP hQ hcontact hshare _ hbound
  have hlt := hafford n hn M t h hw _ hbd
  exact (Nat.floor_le (affordCap_pos c n M).le).not_gt hlt

noncomputable def coeffPoly (u : ℕ) : (Fin u → ℚ) →ₗ[ℚ] ℚ[X] where
  toFun w := ∑ j : Fin u, C (w j) * X ^ j.val
  map_add' w z := by simp [add_mul, sum_add_distrib]
  map_smul' a w := by simp [smul_sum, smul_mul_assoc, Algebra.smul_def, mul_sum, mul_assoc]

lemma coeffPoly_coeff (u : ℕ) (w : Fin u → ℚ) (j : Fin u) :
    (coeffPoly u w).coeff j.val = w j := by
  simp only [coeffPoly, LinearMap.coe_mk, AddHom.coe_mk, finsetSum_coeff,
    coeff_C_mul_X_pow, Fin.val_inj]
  simp

lemma coeffPoly_degree (u : ℕ) (w : Fin u → ℚ) : (coeffPoly u w).natDegree ≤ u - 1 := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro i hi
  change (∑ j : Fin u, C (w j) * X ^ j.val).coeff i = 0
  simp only [finsetSum_coeff, coeff_C_mul_X_pow]
  apply sum_eq_zero
  intro j _
  rw [ite_eq_right (by have := j.isLt; omega)]

lemma coeffPoly_reconstruct (k : ℕ) (W : ℚ[X]) (hW : W.natDegree ≤ k) :
    coeffPoly (k + 1) (fun j => W.coeff j.val) = W := by
  ext i
  by_cases hi : i < k + 1
  · exact coeffPoly_coeff (k + 1) _ ⟨i, hi⟩
  · rw [coeff_eq_zero_of_natDegree_lt (by have := coeffPoly_degree (k + 1) (fun j => W.coeff j.val); omega),
      coeff_eq_zero_of_natDegree_lt (by omega)]

noncomputable def pairCoeffMap (L : ℕ) (A B : ℚ[X]) :
    ℚ[X] →ₗ[ℚ] (Fin (L + 1) ⊕ Fin (L + 1) → ℚ) where
  toFun W := Sum.elim (fun i => (W * A).coeff i.val) (fun i => (W * B).coeff i.val)
  map_add' W Z := by ext (i | i) <;> simp [add_mul]
  map_smul' a W := by ext (i | i) <;> simp [smul_mul_assoc]

noncomputable def periodMap (L h t s : ℕ) :
    (Fin (L - (2 * h + t) + 1) → ℚ) →ₗ[ℚ] (Fin (L + 1) ⊕ Fin (L + 1) → ℚ) :=
  (pairCoeffMap L ((perNum h t s).map (Int.castRingHom ℚ)) ((perDen h t).map (Int.castRingHom ℚ))).comp
    (coeffPoly (L - (2 * h + t) + 1))

lemma periodMap_injective (L h t s : ℕ) (hp : 0 < 2 * h + t) (hpL : 2 * h + t ≤ L) :
    Function.Injective (periodMap L h t s) := by
  apply (LinearMap.ker_eq_bot).mp
  apply LinearMap.ker_eq_bot'.mpr
  intro w hw
  let W := coeffPoly (L - (2 * h + t) + 1) w
  let B := (perDen h t).map (Int.castRingHom ℚ)
  have hB : B ≠ 0 := by
    exact mt (Polynomial.map_eq_zero_iff (Int.cast_injective (α := ℚ))).mp (perDen_ne_zero h t hp)
  have hdB : B.natDegree = 2 * h + t := by
    rw [natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)), perDen_natDegree h t hp]
  have hW : W.natDegree ≤ L - (2 * h + t) := by simpa using coeffPoly_degree _ w
  have hprod : W * B = 0 := by
    ext i
    by_cases hi : i < L + 1
    · have hc := congrFun hw (Sum.inr ⟨i, hi⟩)
      simpa [periodMap, pairCoeffMap, W, B] using hc
    · rw [coeff_zero, coeff_eq_zero_of_natDegree_lt ((natDegree_mul_le.trans (Nat.add_le_add hW hdB.le)).trans_lt (by omega))]
  have hW0 := (mul_eq_zero.mp hprod).resolve_right hB
  funext j
  have hj := congrArg (fun P : ℚ[X] => P.coeff j.val) hW0
  rw [coeffPoly_coeff, coeff_zero] at hj
  exact hj

lemma eventual_cap_large (c : ℝ) : ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ M,
    (2 : ℝ) ^ M ≤ affordCap c n M := by
  refine ⟨⌈4 * (|c / Real.log 2| + 1)⌉₊, ?_⟩
  intro n hn M
  have hceil := Nat.le_ceil (4 * (|c / Real.log 2| + 1))
  have hn' : (⌈4 * (|c / Real.log 2| + 1)⌉₊ : ℝ) ≤ n := by exact_mod_cast hn
  have hd : 4 * (|c / Real.log 2| + 1) ≤ (scaleD n : ℝ) := by
    unfold scaleD
    push_cast
    linarith
  have h3 : (1 : ℝ) ≤ Real.logb 2 3 := by
    calc
      _ = Real.logb 2 2 := (Real.logb_self_eq_one (by norm_num)).symm
      _ ≤ _ := Real.logb_le_logb_of_le (by norm_num) (by norm_num) (by norm_num)
  have hexp : Real.logb 2 (Real.exp (c * M)) = c / Real.log 2 * M := by rw [Real.logb, Real.log_exp]; ring
  have hlog : (M : ℝ) ≤ Real.logb 2 (affordCap c n M) := by
    rw [affordCap, Real.logb_mul (by positivity) (by positivity),
      Real.logb_rpow_eq_mul_logb_of_pos (by positivity), Real.logb_pow, hexp]
    have hM : (0 : ℝ) ≤ M := by positivity
    have hc := neg_abs_le (c / Real.log 2)
    have h1 := mul_le_mul_of_nonneg_left h3 (show (0 : ℝ) ≤ M * scaleD n by positivity)
    have h2 := mul_le_mul_of_nonneg_right hd hM
    have h3 := mul_le_mul_of_nonneg_right hc hM
    nlinarith
  apply (Real.logb_le_logb (by norm_num : (1 : ℝ) < 2) (by positivity) (affordCap_pos c n M)).mp
  simpa only [Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2), mul_one] using hlog

lemma affordable_period_shift (Tcap : ℝ) (M h t s j : ℕ) (hp : 0 < 2 * h + t)
    (hj : j + (2 * h + t) ≤ winL M) (hcap : (2 : ℝ) ^ h ≤ Tcap) :
    (X ^ j * perNum h t s, X ^ j * perDen h t) ∈ affordableSet Tcap M h t s := by
  have hcap0 : 0 ≤ Tcap := (by positivity : (0 : ℝ) ≤ 2 ^ h).trans hcap
  refine ⟨Or.inr (mul_ne_zero (pow_ne_zero _ X_ne_zero) (perDen_ne_zero h t hp)), ?_, ?_, ?_, ?_⟩
  · apply natDegree_mul_le.trans
    rw [natDegree_X_pow]
    exact (Nat.add_le_add_left ((gPoly_natDegree _ _).trans (Nat.sub_le _ _)) j).trans hj
  · apply natDegree_mul_le.trans
    rw [natDegree_X_pow, perDen_natDegree h t hp]
    exact hj
  · have hc := (perPair_contact h t s M).mul_left (X ^ j)
    convert hc using 1 <;> ring
  · intro i
    simp only [coeff_X_pow_mul']
    by_cases hji : j ≤ i
    · simp only [ite_eq_left hji]
      have hh := perPair_height h t s hp (i - j)
      constructor
      · apply le_trans _ hcap
        exact_mod_cast hh.1
      · apply le_trans _ hcap
        exact_mod_cast hh.2
    · simp [hji, hcap0]

lemma sharing_in_period_range (L h t s : ℕ) (hh : 0 < h) (P Q : ℤ[X])
    (hQ : Q.natDegree ≤ L) (hshare : P * perDen h t = Q * perNum h t s) :
    coeffVec L P Q ∈ LinearMap.range (periodMap L h t s) := by
  let f := Int.castRingHom ℚ
  let A := (perNum h t s).map f
  let B := (perDen h t).map f
  have hB : B ≠ 0 := by
    exact mt (Polynomial.map_eq_zero_iff (Int.cast_injective (α := ℚ))).mp (perDen_ne_zero h t (by omega))
  have hshare' : P.map f * B = Q.map f * A := by simpa only [Polynomial.map_mul] using congrArg (Polynomial.map f) hshare
  have hdiv : B ∣ Q.map f := (perPair_coprime h t s hh).symm.dvd_of_dvd_mul_right (by
    rw [← hshare']; exact dvd_mul_left _ _)
  obtain ⟨W, hW⟩ := hdiv
  have hQW : Q.map f = W * B := by rw [hW, mul_comm]
  have hPW : P.map f = W * A := by
    apply mul_right_cancel₀ hB
    rw [hshare', hQW]
    ring
  have hWd : W.natDegree ≤ L - (2 * h + t) := by
    by_cases hW0 : W = 0
    · simp [hW0]
    · have hnd := congrArg natDegree hQW
      rw [natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)), natDegree_mul hW0 hB] at hnd
      have hBd : B.natDegree = 2 * h + t := by
        rw [natDegree_map_eq_of_injective (Int.cast_injective (α := ℚ)), perDen_natDegree h t (by omega)]
      omega
  refine ⟨fun j => W.coeff j.val, ?_⟩
  change pairCoeffMap L A B (coeffPoly _ (fun j => W.coeff j.val)) = coeffVec L P Q
  rw [coeffPoly_reconstruct _ W hWd]
  ext (i | i)
  · change (W * A).coeff i.val = (P.coeff i.val : ℚ)
    rw [← hPW, coeff_map]
    rfl
  · change (W * B).coeff i.val = (Q.coeff i.val : ℚ)
    rw [← hQW, coeff_map]
    rfl

lemma pairCoeffMap_Xpow (L h t s j : ℕ) :
    pairCoeffMap L ((perNum h t s).map (Int.castRingHom ℚ)) ((perDen h t).map (Int.castRingHom ℚ)) (X ^ j) =
      coeffVec L (X ^ j * perNum h t s) (X ^ j * perDen h t) := by
  ext (i | i)
  · change (X ^ j * (perNum h t s).map (Int.castRingHom ℚ)).coeff i.val = _
    rw [← Polynomial.map_X (Int.castRingHom ℚ), ← Polynomial.map_pow, ← Polynomial.map_mul, coeff_map]
    rfl
  · change (X ^ j * (perDen h t).map (Int.castRingHom ℚ)).coeff i.val = _
    rw [← Polynomial.map_X (Int.castRingHom ℚ), ← Polynomial.map_pow, ← Polynomial.map_mul, coeff_map]
    rfl

lemma periodMap_sum (L h t s : ℕ) (w : Fin (L - (2 * h + t) + 1) → ℚ) :
    periodMap L h t s w = ∑ j : Fin (L - (2 * h + t) + 1),
      w j • coeffVec L (X ^ j.val * perNum h t s) (X ^ j.val * perDen h t) := by
  change pairCoeffMap L ((perNum h t s).map (Int.castRingHom ℚ)) ((perDen h t).map (Int.castRingHom ℚ))
    (∑ j, C (w j) * X ^ j.val) = _
  rw [map_sum]
  apply sum_congr rfl
  intro j _
  rw [show C (w j) * X ^ j.val = w j • (X ^ j.val : ℚ[X]) by simp [Algebra.smul_def],
    map_smul, pairCoeffMap_Xpow]

lemma period_span_finrank (Tcap : ℝ) (M h t s : ℕ) (hh : 0 < h)
    (hpL : 2 * h + t ≤ winL M) (hcap : (2 : ℝ) ^ h ≤ Tcap)
    (hshare : ∀ pq ∈ affordableSet Tcap M h t s,
      pq.1 * perDen h t = pq.2 * perNum h t s) :
    Module.finrank ℚ (Submodule.span ℚ
      ((fun pq : ℤ[X] × ℤ[X] => coeffVec (winL M) pq.1 pq.2) '' affordableSet Tcap M h t s)) =
      winL M - (2 * h + t) + 1 := by
  let S := Submodule.span ℚ
    ((fun pq : ℤ[X] × ℤ[X] => coeffVec (winL M) pq.1 pq.2) '' affordableSet Tcap M h t s)
  have hspan : S = LinearMap.range (periodMap (winL M) h t s) := by
    apply le_antisymm
    · apply Submodule.span_le.mpr
      rintro _ ⟨pq, hpq, rfl⟩
      exact sharing_in_period_range (winL M) h t s hh pq.1 pq.2 hpq.2.2.1 (hshare pq hpq)
    · rintro v ⟨w, rfl⟩
      rw [periodMap_sum]
      apply Submodule.sum_mem
      intro j _
      apply Submodule.smul_mem
      apply Submodule.subset_span
      refine ⟨(X ^ j.val * perNum h t s, X ^ j.val * perDen h t), ?_, rfl⟩
      apply affordable_period_shift Tcap M h t s j (by omega) _ hcap
      have hj := j.isLt
      omega
  change Module.finrank ℚ S = _
  rw [hspan, LinearMap.finrank_range_of_inj (periodMap_injective (winL M) h t s (by omega) hpL)]
  simp

theorem spanPart_proved : spanPart := by
  intro c
  obtain ⟨n₁, hn₁, hshare⟩ := affordable_sharing c
  obtain ⟨n₂, hcap⟩ := eventual_cap_large c
  refine ⟨max n₁ n₂, ?_⟩
  intro n hn M t h hw s
  have hn1 : n₁ ≤ n := (le_max_left _ _).trans hn
  have hn2 : n₂ ≤ n := (le_max_right _ _).trans hn
  obtain ⟨hM, hd, _, hhM, _, _⟩ := window_data n M t h (by omega) hw
  have hsh := hshare n hn1 M t h hw s
  refine ⟨hsh, ?_⟩
  have ht : 4 ≤ t := hd.2.2.1
  have hth : t ≤ h := hd.2.2.2.1
  have hpL := hd.2.2.2.2
  apply period_span_finrank (affordCap c n M) M h t s (by omega) (by omega) _ hsh
  calc
    (2 : ℝ) ^ h ≤ 2 ^ M := pow_le_pow_right₀ (by norm_num) hhM
    _ ≤ _ := hcap n hn2 M

theorem claim : statement := by
  exact ⟨upperPart_proved, asympPart_proved, lowerPart_proved, lowerRenewalPart_proved,
    windowPart_proved, spanPart_proved, cheapPart_proved⟩

end Collatz.L756
