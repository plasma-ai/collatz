/-
Collatz/G1Tower/L752_ThreeRunRelativeRows/Proof.lean -- proof of claim
L752.

Wiki claim: wiki/theory/g1_tower/L752_three_run_relative_rows (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parameters: `params` records the arithmetic of `h`, `L`, `M`
  (`h + 2 ≤ L`, `h + 2 + L < M`, `L ≤ 2h - 2`, `M ≤ 3h + 1`).
  `coefSeq_word` gives `c_n = 2^min(n-h, h)` along the word.
* Row data: coefficient formulas `pPoly_coeff`, `qPoly_coeff` give the
  degrees, the height bound and, through the block lemma `normN_gMul`
  (`N(G W) = 2 N(W)` for `deg W < h`), `N(Q) = 6`; `margin` is the
  relative-escape estimate on `0 < q ≤ 1/4`.
* Sparse identity: with `F_*` the series of `c_n = 2^min(n-h, h)`,
  `fSer_identity` (via `key_num`) is `(1-z)(1-2z) F_* = rPoly`, and
  `qSer_mul` is (2): `Q F_* = P - 2^(2h) z^(3h+1)`. `contact_pair` gives
  contact `M` and `taylor_eq` .. `taylor_last` the Taylor ratios of
  `P / Q` through `K = 3h + 1` and the first forbidden ratio `1 + 2^h`.
* Primitivity: `coprime_pq`, from the three factors of `Q` and the
  values of `P` at `1`, `1/2` and at `0` (modulo `G`).
* Rigidity: `contact_cross` (a contact pair of degree `≤ L` has
  `V P = U Q`, by the degree count), `q_dvd` (coprimality gives
  `V = Q T` with `deg T ≤ L - h - 2`), and `lowFactor_q`
  (`V_0 = Q S`). Common-factor cancellation preserves `V P = U Q`.
* Failure of constant dominance: `dominance_gW`, since
  `V_0 = G * W` with `deg W < h` and `W(1/2) = 0`
  (`dominance_core`).
* Binomial products: `exists_root` (a primitive `2h`-th root of unity
  over 2 is a root of `G`), `exists_zero_factor`, `sum_two` and
  `binomial_natDegree` force degree `≥ 2h + 1 > L` (`not_binomial`).
* `claim` composes these.
-/
import Collatz.G1Tower.L752_ThreeRunRelativeRows.Statement

namespace Collatz.L752

open Polynomial

theorem params (M : ℕ) (hM : 64 ≤ M) :
    21 ≤ runLen M ∧ runLen M + 2 ≤ degBound M ∧ runLen M + 2 + degBound M < M ∧
    degBound M ≤ 2 * runLen M - 2 ∧ M ≤ 3 * runLen M + 1 ∧ 2 * runLen M + 1 ≤ M := by
  unfold runLen degBound; omega

theorem getD_word (M : ℕ) (hM : 64 ≤ M) (i : ℕ) :
    (word M).getD i 0 = if runLen M ≤ i ∧ i < 2 * runLen M then 1 else 0 := by
  obtain ⟨h21, -, -, -, -, h2⟩ := params M hM
  unfold word
  rw [List.getD_eq_getElem?_getD]
  simp only [List.getElem?_append, List.length_append, List.length_replicate,
    List.getElem?_replicate]
  split_ifs <;> first | omega | simp_all

theorem coefSeq_word (M : ℕ) (hM : 64 ≤ M) (n : ℕ) :
    coefSeq (word M) n = 2 ^ min (n - runLen M) (runLen M) := by
  induction n with
  | zero => simp [coefSeq]
  | succ k ih =>
    rw [coefSeq, ih, getD_word M hM k]
    split_ifs with hk
    · rw [pow_one, ← pow_succ']; congr 1; omega
    · rw [pow_zero, one_mul]; congr 1; omega

theorem two_pow_C {R : Type*} [CommRing R] (h : ℕ) : (2 : R[X]) ^ h = C (2 ^ h) := by
  rw [C_pow]; congr 1

theorem coeff_gMul {R : Type*} [CommRing R] (h : ℕ) (W : R[X]) (j : ℕ) :
    ((1 + 2 ^ h * X ^ h) * W).coeff j =
      W.coeff j + (if h ≤ j then 2 ^ h * W.coeff (j - h) else 0) := by
  have : (1 + 2 ^ h * X ^ h : R[X]) * W = W + C (2 ^ h) * (X ^ h * W) := by
    rw [← two_pow_C]; ring
  rw [this, coeff_add, coeff_C_mul, coeff_X_pow_mul']
  split_ifs <;> simp

theorem w1_coeff {R : Type*} [CommRing R] (j : ℕ) :
    (1 - 2 * X : R[X]).coeff j = if j = 0 then 1 else if j = 1 then -2 else 0 := by
  rcases j with _ | _ | j <;> simp [coeff_one, coeff_X, coeff_ofNat_mul]

theorem w0_coeff {R : Type*} [CommRing R] (j : ℕ) :
    ((1 - X) * (1 - 2 * X) : R[X]).coeff j =
      if j = 0 then 1 else if j = 1 then -3 else if j = 2 then 2 else 0 := by
  have : ((1 - X) * (1 - 2 * X) : R[X]) = 2 * X ^ 2 - 3 * X + 1 := by ring
  rw [this]
  rcases j with _ | _ | _ | j <;>
    simp [coeff_one, coeff_X, coeff_X_pow, coeff_ofNat_mul]

theorem pPoly_coeff (M j : ℕ) :
    (pPoly M).coeff j =
      ((if j = 0 then 1 else if j = 1 then -2 else 0) +
        (if runLen M ≤ j then
          2 ^ runLen M * (if j - runLen M = 0 then 1 else if j - runLen M = 1 then -2 else 0)
         else 0)) + (if j = runLen M + 1 then 1 else 0) := by
  have : pPoly M = (1 + 2 ^ runLen M * X ^ runLen M) * (1 - 2 * X) + X ^ (runLen M + 1) := by
    unfold pPoly gPoly; ring
  rw [this, coeff_add, coeff_gMul, w1_coeff, w1_coeff, coeff_X_pow]

theorem qPoly_coeff (M j : ℕ) :
    (qPoly M).coeff j =
      (if j = 0 then 1 else if j = 1 then -3 else if j = 2 then 2 else 0) +
        (if runLen M ≤ j then
          2 ^ runLen M * (if j - runLen M = 0 then 1 else if j - runLen M = 1 then -3
            else if j - runLen M = 2 then 2 else 0)
         else 0) := by
  have : qPoly M = (1 + 2 ^ runLen M * X ^ runLen M) * ((1 - X) * (1 - 2 * X)) := by
    unfold qPoly gPoly; ring
  rw [this, coeff_gMul, w0_coeff, w0_coeff]

theorem pPoly_natDegree (M : ℕ) (hM : 64 ≤ M) : (pPoly M).natDegree = runLen M + 1 := by
  obtain ⟨h21, -⟩ := params M hM
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [pPoly_coeff]
    split_ifs <;> omega
  · rw [pPoly_coeff]
    have h0 : runLen M ≠ 0 := by omega
    have hpos : (0 : ℤ) < 2 ^ runLen M := by positivity
    simp [h0]
    omega

theorem qPoly_natDegree (M : ℕ) (hM : 64 ≤ M) : (qPoly M).natDegree = runLen M + 2 := by
  obtain ⟨h21, -⟩ := params M hM
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [qPoly_coeff]
    split_ifs <;> omega
  · rw [qPoly_coeff]
    have h0 : runLen M + 2 ≠ 0 := by omega
    have h1 : runLen M + 2 ≠ 1 := by omega
    have h2 : runLen M + 2 ≠ 2 := by omega
    have hpos : (0 : ℤ) < 2 ^ runLen M := by positivity
    simp [h1]
    omega

theorem heights (M : ℕ) (hM : 64 ≤ M) (k : ℕ) :
    |(pPoly M).coeff k| ≤ 3 * 2 ^ runLen M ∧ |(qPoly M).coeff k| ≤ 3 * 2 ^ runLen M := by
  obtain ⟨h21, -⟩ := params M hM
  have hpos : (1 : ℤ) ≤ 2 ^ runLen M := one_le_pow₀ (by norm_num)
  rw [pPoly_coeff, qPoly_coeff]
  constructor <;> rw [abs_le] <;> split_ifs <;> constructor <;> omega

theorem normN_eq_range (V : ℝ[X]) (m : ℕ) (hm : V.natDegree < m) :
    normN V = ∑ j ∈ Finset.range m, |V.coeff j| / 2 ^ j := by
  unfold normN
  apply Finset.sum_subset
  · exact Finset.range_subset_range.mpr (by omega)
  · intro j hj hj'
    have : V.coeff j = 0 := coeff_eq_zero_of_natDegree_lt (by simp at hj hj'; omega)
    simp [this]

theorem normN_gMul (h : ℕ) (hh : 1 ≤ h) (W : ℝ[X]) (hW : W.natDegree < h) :
    normN ((1 + 2 ^ h * X ^ h) * W) = 2 * normN W := by
  have hGW : ((1 + 2 ^ h * X ^ h) * W).natDegree < 2 * h := by
    have : ((1 + 2 ^ h * X ^ h) * W).natDegree ≤ 2 * h - 1 := by
      rw [natDegree_le_iff_coeff_eq_zero]
      intro N hN
      rw [coeff_gMul, coeff_eq_zero_of_natDegree_lt (by omega : W.natDegree < N)]
      split_ifs with hc
      · rw [coeff_eq_zero_of_natDegree_lt (by omega : W.natDegree < N - h)]; simp
      · simp
    omega
  rw [normN_eq_range _ (h + h) (by omega), normN_eq_range W h hW, Finset.sum_range_add]
  have e1 : ∑ x ∈ Finset.range h, |((1 + 2 ^ h * X ^ h) * W).coeff x| / 2 ^ x =
      ∑ j ∈ Finset.range h, |W.coeff j| / 2 ^ j := by
    apply Finset.sum_congr rfl
    intro j hj
    simp only [Finset.mem_range] at hj
    rw [coeff_gMul]; simp [show ¬ h ≤ j by omega]
  have e2 : ∑ x ∈ Finset.range h, |((1 + 2 ^ h * X ^ h) * W).coeff (h + x)| / 2 ^ (h + x) =
      ∑ j ∈ Finset.range h, |W.coeff j| / 2 ^ j := by
    apply Finset.sum_congr rfl
    intro j hj
    have hc : h ≤ h + j := by omega
    rw [coeff_gMul]
    simp only [hc, ↓reduceIte, Nat.add_sub_cancel_left]
    rw [coeff_eq_zero_of_natDegree_lt (by omega : W.natDegree < h + j), zero_add, abs_mul,
      abs_of_pos (by positivity : (0 : ℝ) < 2 ^ h), pow_add]
    field_simp
  rw [e1, e2]; ring

theorem realPoly_qPoly (M : ℕ) :
    realPoly (qPoly M) = (1 + 2 ^ runLen M * X ^ runLen M) * ((1 - X) * (1 - 2 * X)) := by
  simp only [realPoly, qPoly, gPoly, Polynomial.map_mul, Polynomial.map_add,
    Polynomial.map_sub, Polynomial.map_one, Polynomial.map_pow, Polynomial.map_X,
    Polynomial.map_ofNat]
  ring

theorem w0_natDegree_lt : (((1 - X) * (1 - 2 * X) : ℝ[X])).natDegree < 3 := by
  have : (((1 - X) * (1 - 2 * X) : ℝ[X])).natDegree ≤ 2 := by
    rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    rw [w0_coeff]
    split_ifs <;> first | omega | rfl
  omega

theorem normN_w0 : normN ((1 - X) * (1 - 2 * X) : ℝ[X]) = 3 := by
  rw [normN_eq_range _ 3 w0_natDegree_lt]
  simp [Finset.sum_range_succ, w0_coeff]
  norm_num

theorem normN_qPoly (M : ℕ) (hM : 64 ≤ M) : normN (realPoly (qPoly M)) = 6 := by
  obtain ⟨h21, -⟩ := params M hM
  rw [realPoly_qPoly, normN_gMul _ (by omega) _ (by have := w0_natDegree_lt; omega), normN_w0]
  norm_num

theorem qPoly_eval (M : ℕ) (q : ℝ) :
    (realPoly (qPoly M)).eval q =
      (1 - q) * (1 - 2 * q) * (1 + (2 * q) ^ runLen M) := by
  rw [realPoly_qPoly]
  simp only [eval_mul, eval_add, eval_sub, eval_one, eval_pow, eval_X, eval_ofNat]
  ring

theorem margin (M : ℕ) (hM : 64 ≤ M) (q : ℝ) (hq0 : 0 < q) (hq : q ≤ 1 / 4) :
    3 / 8 ≤ (realPoly (qPoly M)).eval q ∧
    normN (realPoly (qPoly M)) * (2 * q) ^ M / (1 - 2 * q) <
      |(realPoly (qPoly M)).eval q| := by
  have hlow : 3 / 8 ≤ (realPoly (qPoly M)).eval q := by
    rw [qPoly_eval]
    have h1 : 0 ≤ (2 * q) ^ runLen M := by positivity
    have h2 : 3 / 8 ≤ (1 - q) * (1 - 2 * q) := by nlinarith
    nlinarith
  refine ⟨hlow, ?_⟩
  rw [normN_qPoly M hM, abs_of_pos (by linarith), div_lt_iff₀ (by linarith)]
  have h1 : (2 * q) ^ M ≤ (1 / 2) ^ M :=
    pow_le_pow_left₀ (by linarith) (by linarith) M
  have h2 : (1 / 2 : ℝ) ^ M ≤ (1 / 2) ^ 64 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hM
  have h3 : (1 / 2 : ℝ) ^ 64 < 1 / 1000 := by norm_num
  nlinarith

theorem key_num (h : ℕ) (hh : 1 ≤ h) (k : ℕ) :
    (2 : ℚ) ^ min (k + 2 - h) h - 3 * 2 ^ min (k + 1 - h) h + 2 * 2 ^ min (k - h) h =
      (if k + 2 = h + 1 then 1 else 0) - (if k + 2 = 2 * h + 1 then 2 ^ h else 0) := by
  rcases (by omega : k + 2 ≤ h ∨ k + 1 = h ∨ (h ≤ k ∧ k + 2 ≤ 2 * h) ∨ k + 2 = 2 * h + 1 ∨
      2 * h ≤ k) with hc | hc | hc | hc | hc
  · rw [show min (k + 2 - h) h = 0 by omega, show min (k + 1 - h) h = 0 by omega,
      show min (k - h) h = 0 by omega]
    simp [show ¬ k + 2 = h + 1 by omega, show ¬ k + 2 = 2 * h + 1 by omega]
    norm_num
  · rw [show min (k + 2 - h) h = 1 by omega, show min (k + 1 - h) h = 0 by omega,
      show min (k - h) h = 0 by omega]
    simp [show k + 2 = h + 1 by omega, show ¬ h = 2 * h by omega]
    norm_num
  · rw [show min (k + 2 - h) h = (k - h) + 2 by omega, show min (k + 1 - h) h = (k - h) + 1 by omega,
      show min (k - h) h = k - h by omega]
    simp [show ¬ k + 2 = h + 1 by omega, show ¬ k + 2 = 2 * h + 1 by omega]
    ring
  · obtain ⟨g, rfl⟩ : ∃ g, h = g + 1 := ⟨h - 1, by omega⟩
    rw [show min (k + 2 - (g + 1)) (g + 1) = g + 1 by omega,
      show min (k + 1 - (g + 1)) (g + 1) = g + 1 by omega,
      show min (k - (g + 1)) (g + 1) = g by omega]
    simp [show k + 2 = 2 * (g + 1) + 1 by omega]
    ring
  · rw [show min (k + 2 - h) h = h by omega, show min (k + 1 - h) h = h by omega,
      show min (k - h) h = h by omega]
    simp [show ¬ k + 2 = h + 1 by omega, show ¬ k + 2 = 2 * h + 1 by omega]
    ring

noncomputable def fSer (h : ℕ) : PowerSeries ℚ :=
  PowerSeries.mk fun n => (2 : ℚ) ^ min (n - h) h

noncomputable def rPoly (h : ℕ) : ℚ[X] :=
  1 - 2 * X + X ^ (h + 1) - 2 ^ h * X ^ (2 * h + 1)

theorem rPoly_coeff (h : ℕ) (n : ℕ) :
    (rPoly h).coeff n = (if n = 0 then 1 else 0) - (if n = 1 then 2 else 0) +
      (if n = h + 1 then 1 else 0) - (if n = 2 * h + 1 then 2 ^ h else 0) := by
  have : rPoly h = 1 - 2 * X + X ^ (h + 1) - C (2 ^ h) * X ^ (2 * h + 1) := by
    unfold rPoly; rw [two_pow_C]
  rw [this]
  simp only [coeff_sub, coeff_add, coeff_one, coeff_C_mul, coeff_X_pow, coeff_ofNat_mul,
    coeff_X]
  have e : (1 = n) ↔ (n = 1) := eq_comm
  simp only [e]
  split_ifs <;> simp

theorem fSer_identity (h : ℕ) (hh : 1 ≤ h) :
    (1 - PowerSeries.X) * (1 - 2 * PowerSeries.X) * fSer h =
      ((rPoly h : ℚ[X]) : PowerSeries ℚ) := by
  have h3 : (3 : PowerSeries ℚ) = PowerSeries.C 3 := (map_ofNat _ 3).symm
  have h2 : (2 : PowerSeries ℚ) = PowerSeries.C 2 := (map_ofNat _ 2).symm
  have e : (1 - PowerSeries.X) * (1 - 2 * PowerSeries.X) * fSer h =
      fSer h - PowerSeries.C 3 * (PowerSeries.X * fSer h) +
        PowerSeries.C 2 * (PowerSeries.X ^ 2 * fSer h) := by
    rw [← h3, ← h2]; ring
  ext n
  rw [e, Polynomial.coeff_coe, rPoly_coeff]
  simp only [map_add, map_sub, PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
  rcases n with _ | _ | k
  · simp [fSer, PowerSeries.coeff_zero_X_mul]
  · simp [fSer, PowerSeries.coeff_succ_X_mul]
    rw [show min (1 - h) h = 0 by omega]
    simp [show h ≠ 0 by omega]
    norm_num
  · simp [fSer, PowerSeries.coeff_succ_X_mul]
    have := key_num h hh k
    simp only [show k + 2 = h + 1 ↔ k + 1 = h by omega,
      show k + 2 = 2 * h + 1 ↔ k + 1 = 2 * h by omega] at this
    exact this

theorem ratPoly_qPoly (M : ℕ) :
    ratPoly (qPoly M) = (1 + 2 ^ runLen M * X ^ runLen M) * ((1 - X) * (1 - 2 * X)) := by
  simp only [ratPoly, qPoly, gPoly, Polynomial.map_mul, Polynomial.map_add,
    Polynomial.map_sub, Polynomial.map_one, Polynomial.map_pow, Polynomial.map_X,
    Polynomial.map_ofNat]
  ring

theorem ratPoly_pPoly (M : ℕ) :
    ratPoly (pPoly M) = (1 + 2 ^ runLen M * X ^ runLen M) * (1 - 2 * X) + X ^ (runLen M + 1) := by
  simp only [ratPoly, pPoly, gPoly, Polynomial.map_mul, Polynomial.map_add,
    Polynomial.map_sub, Polynomial.map_one, Polynomial.map_pow, Polynomial.map_X,
    Polynomial.map_ofNat]
  ring

theorem gR_eq (h : ℕ) :
    (1 + 2 ^ h * X ^ h : ℚ[X]) * rPoly h =
      ((1 + 2 ^ h * X ^ h) * (1 - 2 * X) + X ^ (h + 1)) - C (2 ^ (2 * h)) * X ^ (3 * h + 1) := by
  rw [C_pow, rPoly]
  rw [map_ofNat C 2]
  ring

theorem coe_w0 : (((1 - X) * (1 - 2 * X) : ℚ[X]) : PowerSeries ℚ) =
    (1 - PowerSeries.X) * (1 - 2 * PowerSeries.X) := by
  rw [Polynomial.coe_mul, Polynomial.coe_sub, Polynomial.coe_sub, Polynomial.coe_mul,
    Polynomial.coe_one, Polynomial.coe_X,
    show ((2 : ℚ[X]) : PowerSeries ℚ) = 2 from
      map_ofNat (Polynomial.coeToPowerSeries.ringHom (R := ℚ)) 2]

theorem qSer_mul (M : ℕ) (hM : 64 ≤ M) :
    ((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) * fSer (runLen M) =
      ((ratPoly (pPoly M) : ℚ[X]) : PowerSeries ℚ) -
        PowerSeries.C ((2 : ℚ) ^ (2 * runLen M)) * PowerSeries.X ^ (3 * runLen M + 1) := by
  obtain ⟨h21, -⟩ := params M hM
  rw [ratPoly_qPoly, Polynomial.coe_mul, mul_assoc, coe_w0, fSer_identity _ (by omega),
    ← Polynomial.coe_mul, gR_eq, ← ratPoly_pPoly]
  simp

theorem hPoly_coeff (M j : ℕ) :
    (hPoly M).coeff j = if j < M then ((coefSeq (word M) j : ℕ) : ℤ) else 0 := by
  simp [hPoly, coeff_X_pow]

theorem hSer_dvd (M : ℕ) (hM : 64 ≤ M) :
    (PowerSeries.X : PowerSeries ℚ) ^ M ∣
      ((ratPoly (hPoly M) : ℚ[X]) : PowerSeries ℚ) - fSer (runLen M) := by
  rw [PowerSeries.X_pow_dvd_iff]
  intro m hm
  simp [Polynomial.coeff_coe, ratPoly, hPoly_coeff, fSer, coefSeq_word M hM, hm]

theorem contact_pair (M : ℕ) (hM : 64 ≤ M) :
    X ^ M ∣ qPoly M * hPoly M - pPoly M := by
  obtain ⟨-, -, -, -, hMK, -⟩ := params M hM
  rw [Polynomial.X_pow_dvd_iff]
  intro d hd
  have hdiv : (PowerSeries.X : PowerSeries ℚ) ^ M ∣
      ((ratPoly (qPoly M * hPoly M - pPoly M) : ℚ[X]) : PowerSeries ℚ) := by
    have e : ((ratPoly (qPoly M * hPoly M - pPoly M) : ℚ[X]) : PowerSeries ℚ) =
        ((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) *
          (((ratPoly (hPoly M) : ℚ[X]) : PowerSeries ℚ) - fSer (runLen M)) -
        PowerSeries.C ((2 : ℚ) ^ (2 * runLen M)) * PowerSeries.X ^ (3 * runLen M + 1) := by
      have := qSer_mul M hM
      simp only [ratPoly, Polynomial.map_sub, Polynomial.map_mul] at this ⊢
      rw [Polynomial.coe_sub, Polynomial.coe_mul, mul_sub, this]
      ring
    rw [e]
    exact dvd_sub (dvd_mul_of_dvd_right (hSer_dvd M hM) _)
      (dvd_mul_of_dvd_right (pow_dvd_pow _ hMK) _)
  have := (PowerSeries.X_pow_dvd_iff.mp hdiv) d hd
  rw [Polynomial.coeff_coe] at this
  simp only [ratPoly, coeff_map, eq_intCast, Int.cast_eq_zero] at this
  exact this

theorem coprime_linear {K : Type*} [Field K] (p : K[X]) (r : K) (hr : p.eval r ≠ 0) : IsCoprime p (X - C r) := by
  have := (irreducible_X_sub_C r).coprime_iff_not_dvd (n := p)
  exact (this.mpr (by rw [dvd_iff_isRoot]; exact hr)).symm

theorem coprime_pq (M : ℕ) (hM : 64 ≤ M) :
    IsCoprime (ratPoly (pPoly M)) (ratPoly (qPoly M)) := by
  obtain ⟨h21, -⟩ := params M hM
  set h := runLen M with hh
  have hP : ratPoly (pPoly M) = (1 + 2 ^ h * X ^ h) * (1 - 2 * X) + X ^ (h + 1) :=
    ratPoly_pPoly M
  rw [ratPoly_qPoly]
  have hG : IsCoprime (ratPoly (pPoly M)) (1 + 2 ^ h * X ^ h : ℚ[X]) := by
    rw [hP, add_comm]
    refine IsCoprime.add_mul_left_left ?_ _
    refine IsCoprime.pow_left ?_
    have := coprime_linear (1 + 2 ^ h * X ^ h : ℚ[X]) 0 (by simp [show h ≠ 0 by omega])
    simpa using this.symm
  have h1 : IsCoprime (ratPoly (pPoly M)) (1 - X : ℚ[X]) := by
    have := coprime_linear (ratPoly (pPoly M)) 1 (by
      rw [hP]; simp
      have hpos : (0 : ℚ) < 2 ^ h := by positivity
      intro hc; linarith)
    rw [show (1 - X : ℚ[X]) = C (-1) * (X - C 1) by simp,
      isCoprime_mul_unit_left_right (by simp)]
    exact this
  have h2 : IsCoprime (ratPoly (pPoly M)) (1 - 2 * X : ℚ[X]) := by
    have := coprime_linear (ratPoly (pPoly M)) (1 / 2) (by
      rw [hP]; simp)
    rw [show (1 - 2 * X : ℚ[X]) = C (-2) * (X - C (1 / 2)) by
        rw [mul_sub, ← C_mul, show (-2 : ℚ) * (1 / 2) = -1 by norm_num, map_neg, map_neg,
          map_one, map_ofNat C 2]
        ring,
      isCoprime_mul_unit_left_right (by simp)]
    exact this
  exact hG.mul_right (h1.mul_right h2)

theorem qPoly_coeff_zero (M : ℕ) (hM : 64 ≤ M) : (qPoly M).coeff 0 = 1 := by
  obtain ⟨h21, -⟩ := params M hM
  rw [qPoly_coeff]
  simp
  omega

theorem taylor_eq (M : ℕ) (hM : 64 ≤ M) (n : ℕ) :
    taylorCoeff M n =
      (2 : ℚ) ^ min (n - runLen M) (runLen M) +
        (if 3 * runLen M + 1 ≤ n then
          2 ^ (2 * runLen M) * PowerSeries.coeff (n - (3 * runLen M + 1))
            (((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ))⁻¹ else 0) := by
  have hq0 : PowerSeries.constantCoeff ((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) ≠ 0 := by
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, Polynomial.coeff_coe]
    simp [ratPoly, coeff_map, qPoly_coeff_zero M hM]
  have hinv := PowerSeries.mul_inv_cancel _ hq0
  have key : ((ratPoly (pPoly M) : ℚ[X]) : PowerSeries ℚ) *
      (((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ))⁻¹ =
      fSer (runLen M) + PowerSeries.C ((2 : ℚ) ^ (2 * runLen M)) *
        PowerSeries.X ^ (3 * runLen M + 1) *
          (((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ))⁻¹ := by
    have h1 := qSer_mul M hM
    have h2 : ((ratPoly (pPoly M) : ℚ[X]) : PowerSeries ℚ) =
        ((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) * fSer (runLen M) +
          PowerSeries.C ((2 : ℚ) ^ (2 * runLen M)) * PowerSeries.X ^ (3 * runLen M + 1) := by
      rw [h1]; ring
    rw [h2, add_mul]
    congr 1
    calc _ = fSer (runLen M) * (((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) *
          (((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ))⁻¹) := by ring
      _ = _ := by rw [hinv, mul_one]
  unfold taylorCoeff
  rw [key, map_add, mul_assoc, PowerSeries.coeff_C_mul, PowerSeries.coeff_X_pow_mul']
  simp [fSer]

theorem taylor_lt (M : ℕ) (hM : 64 ≤ M) (n : ℕ) (hn : n < 3 * runLen M + 1) :
    taylorCoeff M n = (2 : ℚ) ^ min (n - runLen M) (runLen M) := by
  rw [taylor_eq M hM n]
  simp [show ¬ 3 * runLen M + 1 ≤ n by omega]

theorem taylor_K (M : ℕ) (hM : 64 ≤ M) :
    taylorCoeff M (3 * runLen M + 1) = 2 ^ runLen M + 2 ^ (2 * runLen M) := by
  obtain ⟨h21, -⟩ := params M hM
  have hq0 : PowerSeries.constantCoeff ((ratPoly (qPoly M) : ℚ[X]) : PowerSeries ℚ) = 1 := by
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, Polynomial.coeff_coe]
    simp [ratPoly, coeff_map, qPoly_coeff_zero M hM]
  rw [taylor_eq M hM]
  simp only [le_refl, ↓reduceIte, Nat.sub_self,
    PowerSeries.coeff_zero_eq_constantCoeff_apply, PowerSeries.constantCoeff_inv, hq0]
  rw [show min (3 * runLen M + 1 - runLen M) (runLen M) = runLen M by omega]
  simp

theorem taylor_ratio (M : ℕ) (hM : 64 ≤ M) (n : ℕ) (hn : n + 1 < 3 * runLen M + 1) :
    taylorCoeff M n ≠ 0 ∧
      (taylorCoeff M (n + 1) / taylorCoeff M n = 1 ∨
        taylorCoeff M (n + 1) / taylorCoeff M n = 2) := by
  rw [taylor_lt M hM n (by omega), taylor_lt M hM (n + 1) hn]
  refine ⟨by positivity, ?_⟩
  rcases (by omega : min (n + 1 - runLen M) (runLen M) = min (n - runLen M) (runLen M) ∨
      min (n + 1 - runLen M) (runLen M) = min (n - runLen M) (runLen M) + 1) with e | e
  · left; rw [e]; exact div_self (by positivity)
  · right; rw [e, pow_succ]; field_simp

theorem taylor_last (M : ℕ) (hM : 64 ≤ M) :
    taylorCoeff M (3 * runLen M + 1) / taylorCoeff M (3 * runLen M) = 1 + 2 ^ runLen M := by
  obtain ⟨h21, -⟩ := params M hM
  rw [taylor_K M hM, taylor_lt M hM (3 * runLen M) (by omega),
    show min (3 * runLen M - runLen M) (runLen M) = runLen M by omega, two_mul, pow_add]
  field_simp

theorem realPoly_eq_map (p : ℤ[X]) :
    realPoly p = (ratPoly p).map (algebraMap ℚ ℝ) := by
  rw [realPoly, ratPoly, Polynomial.map_map]
  congr 1

theorem coprime_real (M : ℕ) (hM : 64 ≤ M) :
    IsCoprime (realPoly (pPoly M)) (realPoly (qPoly M)) := by
  rw [realPoly_eq_map, realPoly_eq_map]
  exact (coprime_pq M hM).map (Polynomial.mapRingHom (algebraMap ℚ ℝ))

theorem contact_real (M : ℕ) (hM : 64 ≤ M) :
    X ^ M ∣ realPoly (qPoly M) * realPoly (hPoly M) - realPoly (pPoly M) := by
  have := Polynomial.map_dvd (Int.castRingHom ℝ) (contact_pair M hM)
  simpa [realPoly, Polynomial.map_sub, Polynomial.map_mul] using this

theorem natDegree_realPoly_pPoly (M : ℕ) (hM : 64 ≤ M) :
    (realPoly (pPoly M)).natDegree ≤ runLen M + 1 := by
  rw [← pPoly_natDegree M hM]
  exact natDegree_map_le

theorem natDegree_realPoly_qPoly (M : ℕ) (hM : 64 ≤ M) :
    (realPoly (qPoly M)).natDegree = runLen M + 2 := by
  rw [← qPoly_natDegree M hM]
  exact natDegree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℝ)) _

/-- A contact pair of degree at most `L` satisfies `V P = U Q`. -/
theorem contact_cross (M : ℕ) (hM : 64 ≤ M) (U V : ℝ[X])
    (hU : U.natDegree ≤ degBound M) (hV : V.natDegree ≤ degBound M) (hc : Contact M U V) :
    V * realPoly (pPoly M) = U * realPoly (qPoly M) := by
  obtain ⟨-, -, hlt, -⟩ := params M hM
  have h1 := natDegree_realPoly_pPoly M hM
  have h2 := natDegree_realPoly_qPoly M hM
  have hd : X ^ M ∣ V * realPoly (pPoly M) - U * realPoly (qPoly M) := by
    have e : V * realPoly (pPoly M) - U * realPoly (qPoly M) =
        -(V * (realPoly (qPoly M) * realPoly (hPoly M) - realPoly (pPoly M))) +
          realPoly (qPoly M) * (V * realPoly (hPoly M) - U) := by ring
    rw [e]
    exact dvd_add (dvd_neg.mpr (dvd_mul_of_dvd_right (contact_real M hM) _))
      (dvd_mul_of_dvd_right hc _)
  have hz := eq_zero_of_dvd_of_natDegree_lt hd (by
    rw [natDegree_X_pow]
    calc _ ≤ max (V * realPoly (pPoly M)).natDegree (U * realPoly (qPoly M)).natDegree :=
          natDegree_sub_le _ _
      _ < M := by
        have e1 : (V * realPoly (pPoly M)).natDegree ≤
            V.natDegree + (realPoly (pPoly M)).natDegree := natDegree_mul_le
        have e2 : (U * realPoly (qPoly M)).natDegree ≤
            U.natDegree + (realPoly (qPoly M)).natDegree := natDegree_mul_le
        apply max_lt <;> omega)
  exact sub_eq_zero.mp hz

theorem qPoly_real_ne_zero (M : ℕ) (hM : 64 ≤ M) : realPoly (qPoly M) ≠ 0 := by
  intro h0
  have := natDegree_realPoly_qPoly M hM
  rw [h0, natDegree_zero] at this
  omega

/-- A nonzero `V` of degree at most `L` with `V P = U Q` is `Q T` with
`deg T ≤ L - h - 2`. -/
theorem q_dvd (M : ℕ) (hM : 64 ≤ M) (V U : ℝ[X]) (hV : V ≠ 0)
    (hdeg : V.natDegree ≤ degBound M) (h : V * realPoly (pPoly M) = U * realPoly (qPoly M)) :
    ∃ T : ℝ[X], V = realPoly (qPoly M) * T ∧ T ≠ 0 ∧
      T.natDegree + (runLen M + 2) ≤ degBound M := by
  have hcop : IsCoprime (realPoly (qPoly M)) (realPoly (pPoly M)) := (coprime_real M hM).symm
  have hdvd : realPoly (qPoly M) ∣ V * realPoly (pPoly M) := ⟨U, by rw [h]; ring⟩
  obtain ⟨T, hT⟩ := hcop.dvd_of_dvd_mul_right hdvd
  have hT0 : T ≠ 0 := by
    rintro rfl
    exact hV (by simpa using hT)
  refine ⟨T, hT, hT0, ?_⟩
  have := natDegree_mul (qPoly_real_ne_zero M hM) hT0
  rw [← hT, natDegree_realPoly_qPoly M hM] at this
  omega

theorem lowFactor_spec (V : ℝ[X]) (hV : V ≠ 0) :
    V = X ^ V.natTrailingDegree * lowFactor V ∧ (lowFactor V).coeff 0 ≠ 0 := by
  have hdvd : X ^ V.natTrailingDegree ∣ V := by
    rw [X_pow_dvd_iff]
    intro d hd
    exact coeff_eq_zero_of_lt_natTrailingDegree hd
  have hmod := (modByMonic_eq_zero_iff_dvd (monic_X_pow V.natTrailingDegree)).mpr hdvd
  have heq : V = X ^ V.natTrailingDegree * lowFactor V := by
    have := modByMonic_add_div V (X ^ V.natTrailingDegree)
    rw [hmod, zero_add] at this
    exact this.symm
  refine ⟨heq, ?_⟩
  have hc : V.coeff V.natTrailingDegree ≠ 0 := by
    have := trailingCoeff_nonzero_iff_nonzero.mpr hV
    exact this
  intro h0
  apply hc
  have h2 : V.coeff V.natTrailingDegree =
      (X ^ V.natTrailingDegree * lowFactor V).coeff V.natTrailingDegree := by rw [← heq]
  rw [h2, coeff_X_pow_mul']
  simpa using h0

theorem coprime_X_pow_q (M : ℕ) (hM : 64 ≤ M) (v : ℕ) :
    IsCoprime ((X : ℝ[X]) ^ v) (realPoly (qPoly M)) := by
  obtain ⟨h21, -⟩ := params M hM
  refine IsCoprime.pow_left ?_
  have := coprime_linear (realPoly (qPoly M)) 0 (by
    rw [qPoly_eval]; simp [show runLen M ≠ 0 by omega])
  simpa using this.symm

/-- `lowFactor` of `Q * T` is `Q * S` with `S ≠ 0`, `deg S ≤ deg T`. -/
theorem lowFactor_q (M : ℕ) (hM : 64 ≤ M) (V T : ℝ[X]) (hV : V ≠ 0)
    (hT : V = realPoly (qPoly M) * T) (hT0 : T ≠ 0) :
    ∃ S : ℝ[X], lowFactor V = realPoly (qPoly M) * S ∧ S ≠ 0 ∧ S.natDegree ≤ T.natDegree ∧
      (lowFactor V).coeff 0 ≠ 0 := by
  obtain ⟨hspec, hc0⟩ := lowFactor_spec V hV
  set v := V.natTrailingDegree with hv
  have hdvd : X ^ v ∣ realPoly (qPoly M) * T := by rw [← hT]; exact ⟨_, hspec⟩
  obtain ⟨S, hS⟩ := (coprime_X_pow_q M hM v).dvd_of_dvd_mul_left hdvd
  have hXv : (X : ℝ[X]) ^ v ≠ 0 := pow_ne_zero _ X_ne_zero
  have hS0 : S ≠ 0 := by
    rintro rfl
    exact hT0 (by simpa using hS)
  refine ⟨S, ?_, hS0, ?_, hc0⟩
  · apply mul_left_cancel₀ hXv
    rw [← hspec, hT, hS]; ring
  · have := natDegree_mul hXv hS0
    rw [← hS, natDegree_X_pow] at this
    omega

theorem tailMass_eq_range (V : ℝ[X]) :
    tailMass V = ∑ i ∈ Finset.range V.natDegree, |V.coeff (i + 1)| / 2 ^ (i + 1) := by
  unfold tailMass
  have : Finset.Icc 1 V.natDegree = Finset.Ico 1 (V.natDegree + 1) := by
    ext x; simp only [Finset.mem_Icc, Finset.mem_Ico]; omega
  rw [this, Finset.range_eq_Ico, Finset.sum_Ico_add' (fun j => |V.coeff j| / 2 ^ j) 0
    V.natDegree 1]

theorem normN_split (V : ℝ[X]) : normN V = |V.coeff 0| + tailMass V := by
  rw [tailMass_eq_range, normN, Finset.sum_range_succ', add_comm]
  simp

theorem dominance_gW (h : ℕ) (hh : 1 ≤ h) (W : ℝ[X]) (hW : W.natDegree < h)
    (hroot : W.eval (1 / 2) = 0) (hW0 : W.coeff 0 ≠ 0) :
    4 * |((1 + 2 ^ h * X ^ h) * W).coeff 0| ≤ normN ((1 + 2 ^ h * X ^ h) * W) ∧
      ¬ tailMass ((1 + 2 ^ h * X ^ h) * W) ≤ |((1 + 2 ^ h * X ^ h) * W).coeff 0| := by
  have hc : ((1 + 2 ^ h * X ^ h) * W).coeff 0 = W.coeff 0 := by
    rw [coeff_gMul]; simp [show ¬ h ≤ 0 by omega]
  have hN := normN_gMul h hh W hW
  have htail : |W.coeff 0| ≤ tailMass W := by
    rw [eval_eq_sum_range, Finset.sum_range_succ'] at hroot
    simp only [pow_zero, mul_one] at hroot
    have h1 : W.coeff 0 = -∑ i ∈ Finset.range W.natDegree, W.coeff (i + 1) * (1 / 2) ^ (i + 1) := by
      linarith
    rw [h1, abs_neg, tailMass_eq_range]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    apply Finset.sum_congr rfl
    intro i _
    rw [abs_mul, abs_of_pos (by positivity : (0 : ℝ) < (1 / 2) ^ (i + 1)), one_div,
      inv_pow, div_eq_mul_inv]
  have hs := normN_split W
  have hs2 := normN_split ((1 + 2 ^ h * X ^ h) * W)
  have hpos : 0 < |W.coeff 0| := abs_pos.mpr hW0
  rw [hc] at hs2 ⊢
  constructor
  · linarith
  · intro hle
    linarith

theorem dominance_core (M : ℕ) (hM : 64 ≤ M) (V T : ℝ[X]) (hV : V ≠ 0)
    (hT : V = realPoly (qPoly M) * T) (hT0 : T ≠ 0)
    (hTd : T.natDegree + (runLen M + 2) ≤ degBound M) : ConstantDominanceFails V := by
  obtain ⟨h21, -, -, hL, -⟩ := params M hM
  obtain ⟨S, hlow, hS0, hSd, hc0⟩ := lowFactor_q M hM V T hV hT hT0
  have hlow' : lowFactor V = (1 + 2 ^ runLen M * X ^ runLen M) *
      (((1 - X) * (1 - 2 * X)) * S) := by
    rw [hlow, realPoly_qPoly, mul_assoc]
  have hWd : (((1 - X) * (1 - 2 * X)) * S : ℝ[X]).natDegree < runLen M := by
    have h1 := w0_natDegree_lt
    have h2 : (((1 - X) * (1 - 2 * X)) * S : ℝ[X]).natDegree ≤
        ((1 - X) * (1 - 2 * X) : ℝ[X]).natDegree + S.natDegree := natDegree_mul_le
    omega
  have hroot : ((((1 - X) * (1 - 2 * X)) * S : ℝ[X])).eval (1 / 2) = 0 := by
    simp [eval_mul]
  have hW0 : ((((1 - X) * (1 - 2 * X)) * S : ℝ[X])).coeff 0 ≠ 0 := by
    have := hc0
    rw [hlow', coeff_gMul] at this
    simpa [show ¬ runLen M ≤ 0 by omega] using this
  have := dominance_gW (runLen M) (by omega) _ hWd hroot hW0
  unfold ConstantDominanceFails
  rw [hlow']
  exact this

theorem factor_natDegree (s p : ℕ) (hp : 1 ≤ p) :
    (1 - 2 ^ s * X ^ p : ℝ[X]).natDegree = p := by
  rw [two_pow_C]
  have h2 : (2 : ℝ) ^ s ≠ 0 := by positivity
  have h3 : (C ((2 : ℝ) ^ s) * X ^ p : ℝ[X]).natDegree = p := natDegree_C_mul_X_pow p _ h2
  rw [natDegree_sub_eq_right_of_natDegree_lt (by rw [h3, natDegree_one]; omega), h3]

theorem prod_factors (fs : List (ℕ × ℕ)) (h : ∀ f ∈ fs, 1 ≤ f.2) :
    (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod ≠ 0 ∧
      (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod.natDegree =
        (fs.map Prod.snd).sum := by
  induction fs with
  | nil => simp
  | cons f t ih =>
    obtain ⟨ih1, ih2⟩ := ih (fun g hg => h g (List.mem_cons_of_mem _ hg))
    have hf := h f (List.mem_cons_self)
    have hf0 : (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X]) ≠ 0 := by
      intro h0
      have := factor_natDegree f.1 f.2 hf
      rw [h0, natDegree_zero] at this
      omega
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    refine ⟨mul_ne_zero hf0 ih1, ?_⟩
    rw [natDegree_mul hf0 ih1, factor_natDegree f.1 f.2 hf, ih2]

theorem binomial_natDegree (c : ℝ) (m : ℕ) (fs : List (ℕ × ℕ)) (hc : c ≠ 0)
    (h : ∀ f ∈ fs, 1 ≤ f.2) :
    (C c * X ^ m * (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod).natDegree =
      m + (fs.map Prod.snd).sum := by
  obtain ⟨h1, h2⟩ := prod_factors fs h
  have h3 : (C c * X ^ m : ℝ[X]) ≠ 0 := mul_ne_zero (by simpa using hc) (pow_ne_zero _ X_ne_zero)
  rw [natDegree_mul h3 h1, h2, natDegree_C_mul_X_pow m c hc]

theorem sum_two (fs : List (ℕ × ℕ)) (a b : ℕ × ℕ) (ha : a ∈ fs) (hb : b ∈ fs) (hab : a ≠ b) :
    a.2 + b.2 ≤ (fs.map Prod.snd).sum := by
  induction fs with
  | nil => simp at ha
  | cons f t ih =>
    simp only [List.map_cons, List.sum_cons]
    rcases List.mem_cons.mp ha with rfl | ha'
    · rcases List.mem_cons.mp hb with rfl | hb'
      · exact absurd rfl hab
      · have : b.2 ≤ (t.map Prod.snd).sum :=
          List.single_le_sum (fun x hx => Nat.zero_le x) _ (List.mem_map_of_mem hb')
        omega
    · rcases List.mem_cons.mp hb with rfl | hb'
      · have : a.2 ≤ (t.map Prod.snd).sum :=
          List.single_le_sum (fun x hx => Nat.zero_le x) _ (List.mem_map_of_mem ha')
        omega
      · have := ih ha' hb'
        omega

theorem aeval_binomial (x : ℂ) (c : ℝ) (m : ℕ) (fs : List (ℕ × ℕ)) :
    aeval x (C c * X ^ m * (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod) =
      (c : ℂ) * x ^ m * (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * x ^ f.2 : ℂ)).prod := by
  rw [map_mul, map_mul, map_list_prod, List.map_map]
  congr 1
  · simp
  · congr 1
    apply List.map_congr_left
    intro f _
    simp [map_ofNat (aeval x) 2]

theorem exists_zero_factor (x : ℂ) (hx : x ≠ 0) (c : ℝ) (hc : c ≠ 0) (m : ℕ)
    (fs : List (ℕ × ℕ))
    (hz : aeval x (C c * X ^ m * (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * X ^ f.2 : ℝ[X])).prod)
      = 0) :
    ∃ f ∈ fs, (1 - 2 ^ f.1 * x ^ f.2 : ℂ) = 0 := by
  rw [aeval_binomial] at hz
  have hc' : (c : ℂ) ≠ 0 := by exact_mod_cast hc
  have : (fs.map fun f : ℕ × ℕ => (1 - 2 ^ f.1 * x ^ f.2 : ℂ)).prod = 0 := by
    rcases mul_eq_zero.mp hz with h | h
    · exact absurd h (mul_ne_zero hc' (pow_ne_zero _ hx))
    · exact h
  rw [List.prod_eq_zero_iff, List.mem_map] at this
  obtain ⟨f, hf, h0⟩ := this
  exact ⟨f, hf, h0⟩

theorem exists_root (M : ℕ) (hM : 64 ≤ M) :
    ∃ ρ : ℂ, ρ ≠ 0 ∧ aeval ρ (realPoly (qPoly M)) = 0 ∧
      ∀ s p : ℕ, 1 ≤ p → (1 - 2 ^ s * ρ ^ p : ℂ) = 0 → s = p ∧ 2 * runLen M ∣ p := by
  obtain ⟨h21, -⟩ := params M hM
  have hne : 2 * runLen M ≠ 0 := by omega
  have hζ := Complex.isPrimitiveRoot_exp (2 * runLen M) hne
  generalize Complex.exp (2 * ↑Real.pi * Complex.I / ↑(2 * runLen M)) = ζ at hζ
  have hζ0 : ζ ≠ 0 := hζ.ne_zero hne
  have hneg : ζ ^ runLen M = -1 := by
    have h1 : (ζ ^ runLen M) ^ 2 = 1 := by
      rw [← pow_mul, mul_comm, hζ.pow_eq_one]
    have h2 : ζ ^ runLen M ≠ 1 := hζ.pow_ne_one_of_pos_of_lt (by omega) (by omega)
    have h3 : (ζ ^ runLen M - 1) * (ζ ^ runLen M + 1) = 0 := by linear_combination h1
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd (sub_eq_zero.mp h) h2
    · exact eq_neg_of_add_eq_zero_left h
  refine ⟨ζ / 2, div_ne_zero hζ0 two_ne_zero, ?_, ?_⟩
  · rw [realPoly_qPoly]
    have : (1 + 2 ^ runLen M * (ζ / 2) ^ runLen M : ℂ) = 0 := by
      rw [div_pow, hneg]; field_simp; ring
    simp [this, map_ofNat (aeval (ζ / 2)) 2]
  · intro s p hp h0
    have h1 : (2 : ℂ) ^ s * (ζ / 2) ^ p = 1 := by linear_combination -h0
    have hn : ‖ζ‖ = 1 := hζ.norm'_eq_one hne
    have h2 : (2 : ℝ) ^ s * (1 / 2) ^ p = 1 := by
      have := congrArg (fun z : ℂ => ‖z‖) h1
      simpa [norm_mul, norm_pow, norm_div, hn] using this
    have hsp : s = p := by
      have h3 : (2 : ℝ) ^ s = 2 ^ p := by
        have : (2 : ℝ) ^ p * (1 / 2) ^ p = 1 := by rw [← mul_pow]; norm_num
        have h4 : (2 : ℝ) ^ s * (1 / 2) ^ p = 2 ^ p * (1 / 2) ^ p := by rw [h2, this]
        exact mul_right_cancel₀ (by positivity) h4
      exact (pow_right_inj₀ (by norm_num : (0 : ℝ) < 2) (by norm_num : (2 : ℝ) ≠ 1)).mp h3
    subst hsp
    refine ⟨rfl, hζ.dvd_of_pow_eq_one s ?_⟩
    have : ζ ^ s = 1 := by
      have e : (2 : ℂ) ^ s * (ζ / 2) ^ s = ζ ^ s := by rw [div_pow]; field_simp
      rw [← e]; exact h1
    exact this

theorem not_binomial (M : ℕ) (hM : 64 ≤ M) (V T : ℝ[X])
    (hT : V = realPoly (qPoly M) * T) (hdeg : V.natDegree ≤ degBound M) :
    ¬ IsBinomialProduct V := by
  obtain ⟨h21, -, -, hL, -⟩ := params M hM
  rintro ⟨c, m, fs, hc, hfs, hVeq⟩
  obtain ⟨ρ, hρ0, hρQ, hρf⟩ := exists_root M hM
  have hVρ : aeval ρ V = 0 := by rw [hT, map_mul, hρQ, zero_mul]
  have hQ1 : aeval (1 : ℂ) (realPoly (qPoly M)) = 0 := by
    rw [realPoly_qPoly]; simp
  have hV1 : aeval (1 : ℂ) V = 0 := by rw [hT, map_mul, hQ1, zero_mul]
  rw [hVeq] at hVρ hV1
  obtain ⟨fa, hfa, ha⟩ := exists_zero_factor ρ hρ0 c hc m fs hVρ
  obtain ⟨fb, hfb, hb⟩ := exists_zero_factor 1 one_ne_zero c hc m fs hV1
  have hb0 : fb.1 = 0 := by
    have h2 : (2 : ℂ) ^ fb.1 = 1 := by
      simp only [one_pow, mul_one] at hb; linear_combination -hb
    have h3 : (2 : ℕ) ^ fb.1 = 1 := by exact_mod_cast h2
    simpa using h3
  obtain ⟨hs, hdvd⟩ := hρf fa.1 fa.2 (hfs fa hfa).1 ha
  have hpa : 2 * runLen M ≤ fa.2 := Nat.le_of_dvd (by have := (hfs fa hfa).1; omega) hdvd
  have hne : fa ≠ fb := by
    intro h
    rw [h] at hs hpa
    omega
  have hsum := sum_two fs fa fb hfa hfb hne
  have hdeg' := binomial_natDegree c m fs hc (fun f hf => (hfs f hf).1)
  rw [← hVeq] at hdeg'
  have := (hfs fb hfb).1
  omega

theorem claim : statement := by
  intro M hM
  obtain ⟨-, hL1, -⟩ := params M hM
  refine ⟨coprime_pq M hM, pPoly_natDegree M hM, qPoly_natDegree M hM, hL1,
    fun k => heights M hM k, contact_pair M hM, normN_qPoly M hM,
    fun q h0 h1 => margin M hM q h0 h1, fun n hn => taylor_ratio M hM n hn,
    taylor_last M hM, ?_⟩
  intro U V hU hV hV0 hc
  have hx := contact_cross M hM U V hU hV hc
  obtain ⟨T, hT, hT0, hTd⟩ := q_dvd M hM V U hV0 hV hx
  refine ⟨dominance_core M hM V T hV0 hT hT0 hTd, ?_, not_binomial M hM V T hT hV⟩
  intro A U' V' hUA hVA
  have hA : A ≠ 0 := by
    rintro rfl
    exact hV0 (by simpa using hVA)
  have hV'0 : V' ≠ 0 := by
    rintro rfl
    exact hV0 (by simpa using hVA)
  have hV'deg : V'.natDegree ≤ degBound M := by
    have := natDegree_mul hA hV'0
    rw [← hVA] at this
    omega
  have hx' : V' * realPoly (pPoly M) = U' * realPoly (qPoly M) := by
    apply mul_left_cancel₀ hA
    rw [hUA, hVA] at hx
    linear_combination hx
  obtain ⟨T', hT', hT'0, hT'd⟩ := q_dvd M hM V' U' hV'0 hV'deg hx'
  exact dominance_core M hM V' T' hV'0 hT' hT'0 hT'd

end Collatz.L752
