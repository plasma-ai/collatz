/-
Collatz/ModelsComputation/L5414_AnnularTransportOperatorBarrier/Proof.lean --
proof of claim L5414.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The operator lower bound: the indicator of a set `Y ⊆ I_A` with one
  common upper exit has `‖P_A z‖^2 ≥ |Y|^2` and `‖z‖^2 = |Y|`, so
  `G(A) ≥ |Y|` (`G_ge`, `G_ge_leaf`).
* Supported leaves: a `y ≡ 2 (mod 3)` with `3D + 1 ≤ 4y < 4D` is the
  first boundary value of the new selected start `n = (8y - 1)/3` at the
  height `2D` (`leaf_in`), so it lies in `I_(2D)` with the upper exit of
  its path.
* The two heights: the good odd fertile points `V` of `count_leaves`
  (L5412) are topped up to leaves `y`; those with `y ≡ 2 (mod 3)` live at
  height `A`, those with `y ≡ 1 (mod 3)` double into height `2A`
  (`count_two_heights`), so `|V| ≤ G(A) + G(2A)`.
* The Mersenne excursion `T^j(3 * 2^s - 1) = 3^(j+1) 2^(s-j) - 1`
  (`orbit_b`) gives the root `b_s ≡ 2 (mod 3)` that reaches `3^(s+1) - 1`
  (`b_data`), and the dyadic height `A_s` with `3^(s+1)/8 ≤ A_s`,
  `4 A_s < 3^(s+1)`.
* The estimate: L5400's boxed floor and `count_leaves` give
  `|V| ≥ c (X/b)^θ / (9330 (log_2 X + 2))` (`count_height`), and
  `b ≤ 12 A^σ` (`b_le`, from `pow_three_sigma`) turns this into
  `c0 A^ν / log A` (`main_bound`).
* The consequences: `A^(ν-δ)/log A → ∞` along the heights `hgt (t + 100)`
  (`hgt_tendsto`) refutes an eventual bound with `δ < ν` (`not_bound`),
  and `41/32 - log_3 4 < ν` (`nu_gt`).
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5400_BoxedPredecessorExitFloor.Proof
import Collatz.ModelsComputation.L5405_PrimitiveReturnLeafRecurrence.Proof
import Collatz.ModelsComputation.L5412_SelectedLeafFloor.Proof
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Proof
import Collatz.ModelsComputation.L5414_AnnularTransportOperatorBarrier.Statement

namespace Collatz.L5414

open Collatz Collatz.L5405 Collatz.L5413 Collatz.L5412 Filter

/-! ## The operator lower bound -/

theorem G_ge {A : ℕ} (Y : Finset ℕ) (a : ℕ) (hY : ∀ y ∈ Y, y ∈ IA A ∧ piA A y = (a : ℤ)) :
    (Y.card : ℝ) ≤ G A := by
  classical
  rcases Y.eq_empty_or_nonempty with rfl | ⟨y0, hy0⟩
  · simp [G]
  set z : EuclideanSpace ℝ (IA A) :=
    WithLp.toLp 2 (fun b : IA A => if (b : ℕ) ∈ Y then (1 : ℝ) else 0) with hz
  have hzn : ‖z‖ ^ 2 = Y.card := by
    rw [EuclideanSpace.norm_sq_eq]
    simp only [hz, Real.norm_eq_abs]
    have : ∀ b : IA A, |(if (b : ℕ) ∈ Y then (1 : ℝ) else 0)| ^ 2 =
        if (b : ℕ) ∈ Y then 1 else 0 := by
      intro b; split_ifs <;> simp
    simp only [this]
    rw [Finset.sum_boole]
    congr 1
    have hsub : ∀ y ∈ Y, y ∈ IA A := fun y hy => (hY y hy).1
    refine Finset.card_bij (fun b _ => (b : ℕ)) (fun b hb => ?_) (fun b _ b' _ h => Subtype.ext h)
      (fun y hy => ⟨⟨y, hsub y hy⟩, ?_, rfl⟩)
    · simpa using hb
    · simpa using hy
  have haE : a ∈ EA A := by
    unfold EA
    rw [Finset.mem_image]
    refine ⟨y0, (hY y0 hy0).1, ?_⟩
    rw [(hY y0 hy0).2]; simp
  have hPa : (PA A z) ⟨a, haE⟩ = Y.card := by
    show (∑ b : IA A, if piA A b = ((a : ℕ) : ℤ) then z b else 0) = _
    have : ∀ b : IA A, (if piA A b = ((a : ℕ) : ℤ) then z b else 0) =
        if (b : ℕ) ∈ Y then (1 : ℝ) else 0 := by
      intro b
      by_cases hbY : (b : ℕ) ∈ Y
      · have h2 := (hY _ hbY).2
        simp [hz, hbY, h2]
      · split_ifs <;> simp [hz, hbY]
    simp only [this]
    rw [Finset.sum_boole]
    congr 1
    have hsub : ∀ y ∈ Y, y ∈ IA A := fun y hy => (hY y hy).1
    refine Finset.card_bij (fun b _ => (b : ℕ)) (fun b hb => ?_) (fun b _ b' _ h => Subtype.ext h)
      (fun y hy => ⟨⟨y, hsub y hy⟩, ?_, rfl⟩)
    · simpa using hb
    · simpa using hy
  have hPn : (Y.card : ℝ) ^ 2 ≤ ‖PA A z‖ ^ 2 := by
    rw [EuclideanSpace.norm_sq_eq]
    have := Finset.single_le_sum (f := fun a' : EA A => ‖(PA A z) a'‖ ^ 2)
      (fun _ _ => by positivity) (Finset.mem_univ (⟨a, haE⟩ : EA A))
    simp only at this
    rw [hPa, Real.norm_eq_abs, sq_abs] at this
    exact this
  have hop : ‖PA A z‖ ≤ ‖LinearMap.toContinuousLinearMap (PA A)‖ * ‖z‖ :=
    (LinearMap.toContinuousLinearMap (PA A)).le_opNorm z
  have hYpos : (0 : ℝ) < Y.card := by exact_mod_cast Finset.card_pos.mpr ⟨y0, hy0⟩
  unfold G
  have h1 : ‖PA A z‖ ^ 2 ≤ (‖LinearMap.toContinuousLinearMap (PA A)‖ * ‖z‖) ^ 2 :=
    pow_le_pow_left₀ (norm_nonneg _) hop 2
  rw [mul_pow, hzn] at h1
  nlinarith

/-! ## Supported leaves -/

/-- A leaf `y` of height `2D` (`y ≡ 2 mod 3`, `3D + 1 ≤ 4y`, `y < D`) is the
first boundary value of the new selected start `(8y - 1)/3`; it lies in
`I_(2D)` with the upper exit of its path. -/
theorem leaf_in {D y a : ℕ} (hy3 : y % 3 = 2) (hy1 : 3 * D + 1 ≤ 4 * y) (hyD : y < D)
    (hf : FirstExit (2 * (2 * D)) y a) : y ∈ IA (2 * D) ∧ piA (2 * D) y = (a : ℤ) := by
  classical
  have hpi : piA (2 * D) y = (a : ℤ) := piA_eq_iff.mpr hf
  obtain ⟨k, _, ha, _⟩ := hf
  refine ⟨?_, hpi⟩
  set n := (8 * y - 1) / 3 with hn
  have h3n : 3 * n + 1 = 8 * y := by omega
  have hn2 : n % 2 = 1 := by omega
  have hn4 : n % 4 = 1 := by omega
  have e1 : collatzT n = 4 * y := by rw [collatzT_of_odd hn2]; omega
  have e2 : collatzT (4 * y) = 2 * y := by rw [collatzT_of_even (by omega)]; omega
  have e3 : collatzT (2 * y) = y := by rw [collatzT_of_even (by omega)]; omega
  have hfb : firstBoundary (2 * D) n = some y := by
    refine firstBoundary_some.mpr ⟨3, ?_, ?_, fun i hi => ?_⟩
    · simp only [Function.iterate_succ_apply, Function.iterate_zero, id, e1, e2, e3]
    · unfold InAnnulus; omega
    · unfold InAnnulus
      interval_cases i
      · simp only [Function.iterate_zero, id]; omega
      · simp only [Function.iterate_one, e1]; omega
      · simp only [Function.iterate_succ_apply, Function.iterate_zero, id, e1, e2]; omega
  have hw : 0 < w (2 * D) y := by
    unfold w
    refine Finset.card_pos.mpr ⟨n, Finset.mem_filter.mpr ⟨?_, hfb⟩⟩
    unfold NA
    simp only [Finset.mem_filter, Finset.mem_Ico]
    omega
  unfold IA
  simp only [Finset.mem_filter, Finset.mem_range]
  refine ⟨by omega, hw, ?_⟩
  rw [hpi]; exact_mod_cast ha

theorem G_ge_leaf {D a : ℕ} (Y : Finset ℕ)
    (hY : ∀ y ∈ Y, y % 3 = 2 ∧ 3 * D + 1 ≤ 4 * y ∧ y < D ∧ FirstExit (2 * (2 * D)) y a) :
    (Y.card : ℝ) ≤ G (2 * D) :=
  G_ge Y a (fun y hy => leaf_in (hY y hy).1 (hY y hy).2.1 (hY y hy).2.2.1 (hY y hy).2.2.2)
/-! ## The two heights -/

theorem count_two_heights {K b : ℕ} (V : Finset ℕ)
    (hV : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K)
    (hreach : ∃ kk, 4 * 2 ^ (K + 1) ≤ collatzT^[kk] b) :
    (V.card : ℝ) ≤ G (2 * 2 ^ K) + G (2 * (2 * 2 ^ K)) := by
  classical
  set D := 2 ^ K with hD
  obtain ⟨a1, h1⟩ := exists_firstExit (H := 2 * (2 * D)) (n := b) (by
    obtain ⟨kk, hkk⟩ := hreach
    refine ⟨kk, ?_⟩
    have : 2 * (2 * D) ≤ 4 * 2 ^ (K + 1) := by rw [pow_succ]; omega
    omega)
  obtain ⟨a2, h2⟩ := exists_firstExit (H := 2 * (2 * (2 * D))) (n := b) (by
    obtain ⟨kk, hkk⟩ := hreach
    refine ⟨kk, ?_⟩
    have : 2 * (2 * (2 * D)) = 4 * 2 ^ (K + 1) := by rw [pow_succ]; omega
    omega)
  set mm : ℕ → ℕ := fun v => v * 2 ^ (K - 1 - Nat.log 2 v) with hmm
  have hleaf : ∀ v ∈ V, mm v < D ∧ 3 * D + 1 ≤ 4 * mm v ∧ ¬ 3 ∣ mm v ∧
      FirstExit (2 * (2 * D)) (mm v) a1 ∧ FirstExit (2 * (2 * (2 * D))) (2 * mm v) a2 := by
    intro v hv
    obtain ⟨hodd, hv3, hgood, kv, hkv, hbd⟩ := hV v hv
    have hvA : v < 2 ^ K := by
      calc v = collatzT^[0] v := rfl
        _ < 2 ^ K := hbd 0 (Nat.zero_le _)
    obtain ⟨l1, l2, l3⟩ := leaf_facts (e := K - 1 - Nat.log 2 v) hv3 hgood hvA rfl
    refine ⟨l1, l2, l3, ?_, ?_⟩
    · have := exit_lift (H := 2 * (2 * D)) (e := K - 1 - Nat.log 2 v) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv
        (by rw [mul_comm]; omega) h1
      simpa only [hmm, mul_comm] using this
    · have := exit_lift (H := 2 * (2 * (2 * D))) (e := K - 1 - Nat.log 2 v + 1) (v := v)
        (fun j hj => by have := hbd j hj; omega) hkv
        (by rw [pow_succ]; nlinarith [l1]) h2
      have e2 : 2 ^ (K - 1 - Nat.log 2 v + 1) * v = 2 * mm v := by
        simp only [hmm]; rw [pow_succ]; ring
      rwa [e2] at this
  have hinj : ∀ v ∈ V, ∀ v' ∈ V, mm v = mm v' → v = v' := by
    intro v hv v' hv' h
    exact odd_mul_pow_inj (hV v hv).1 (hV v' hv').1 h
  have hsplit := Finset.card_filter_add_card_filter_not (s := V) (fun v => mm v % 3 = 1)
  have hx : ((V.filter fun v => ¬ mm v % 3 = 1).card : ℝ) ≤ G (2 * D) := by
    have hc : ((V.filter fun v => ¬ mm v % 3 = 1).image mm).card =
        (V.filter fun v => ¬ mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h)
    rw [← hc]
    refine G_ge_leaf (D := D) (a := a1) _ (fun y hy => ?_)
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
    exact ⟨by omega, l2, l1, l4⟩
  have hy : ((V.filter fun v => mm v % 3 = 1).card : ℝ) ≤ G (2 * (2 * D)) := by
    have hc : ((V.filter fun v => mm v % 3 = 1).image (fun v => 2 * mm v)).card =
        (V.filter fun v => mm v % 3 = 1).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 (by simpa using h))
    rw [← hc]
    refine G_ge_leaf (D := 2 * D) (a := a2) _ (fun y hy => ?_)
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3, l4, l5⟩ := hleaf v hvV
    exact ⟨by omega, by omega, by omega, l5⟩
  have hN : (V.card : ℝ) = ((V.filter fun v => mm v % 3 = 1).card : ℝ) +
      ((V.filter fun v => ¬ mm v % 3 = 1).card : ℝ) := by
    exact_mod_cast hsplit.symm
  linarith
/-! ## The Mersenne excursion and the dyadic height -/

/-- The root `b_s = 3 * 2^s - 1` (the `T`-image of `2^(s+1) - 1`) follows the
Mersenne path `3^(j+1) 2^(s-j) - 1`. -/
theorem orbit_b (s : ℕ) : ∀ j, j ≤ s →
    collatzT^[j] (3 * 2 ^ s - 1) = 3 ^ (j + 1) * 2 ^ (s - j) - 1 := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega)]
    obtain ⟨r, hr⟩ : ∃ r, s - j = r + 1 := ⟨s - j - 1, by omega⟩
    have e : s - (j + 1) = r := by omega
    rw [hr, e]
    have hpos : 0 < 3 ^ (j + 1) * 2 ^ r := by positivity
    have h1 : 3 ^ (j + 1) * 2 ^ (r + 1) = 2 * (3 ^ (j + 1) * 2 ^ r) := by ring
    have h2 : 3 ^ (j + 1 + 1) * 2 ^ r = 3 * (3 ^ (j + 1) * 2 ^ r) := by ring
    rw [h1, h2]
    generalize 3 ^ (j + 1) * 2 ^ r = m at hpos ⊢
    unfold collatzT
    split_ifs <;> omega

theorem b_data (s : ℕ) :
    (3 * 2 ^ s - 1) % 3 = 2 ∧ collatzT^[s] (3 * 2 ^ s - 1) = 3 ^ (s + 1) - 1 := by
  refine ⟨?_, ?_⟩
  · have : 0 < 2 ^ s := by positivity
    omega
  · rw [orbit_b s s le_rfl]; simp

/-- The dyadic height `A_s = 2^(floor(log_2((3^(s+1) - 1)/4)))`. -/
def hgt (s : ℕ) : ℕ := 2 ^ Nat.log 2 ((3 ^ (s + 1) - 1) / 4)

theorem hgt_bounds (s : ℕ) (hs : 2 ≤ s) : 4 * hgt s + 1 ≤ 3 ^ (s + 1) ∧ 3 ^ (s + 1) ≤ 8 * hgt s := by
  have h9 : 9 ≤ 3 ^ (s + 1) := by
    calc 9 = 3 ^ 2 := by norm_num
      _ ≤ 3 ^ (s + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hx : (3 ^ (s + 1) - 1) / 4 ≠ 0 := by omega
  have h1 := Nat.pow_log_le_self 2 hx
  have h2 := Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) ((3 ^ (s + 1) - 1) / 4)
  unfold hgt
  rw [pow_succ 2 (Nat.log 2 ((3 ^ (s + 1) - 1) / 4))] at h2
  omega
/-! ## The root is below `12 A^sigma` -/

theorem pow_three_sigma (n : ℕ) : (((3 : ℝ) ^ n) ^ Real.logb 3 2) = 2 ^ n := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num), Real.rpow_natCast]

theorem sigma_lt_one : Real.logb 3 2 < 1 := by
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
  norm_num

theorem sigma_pos : 0 < Real.logb 3 2 := Real.logb_pos (by norm_num) (by norm_num)

theorem b_le {s : ℕ} (hs : 2 ≤ s) :
    ((3 * 2 ^ s - 1 : ℕ) : ℝ) ≤ 12 * (hgt s : ℝ) ^ Real.logb 3 2 := by
  obtain ⟨_, h2⟩ := hgt_bounds s hs
  have hA : (0 : ℝ) < hgt s := by
    have : 0 < hgt s := by unfold hgt; positivity
    exact_mod_cast this
  have hM : ((3 : ℝ) ^ (s + 1)) ≤ 8 * hgt s := by exact_mod_cast h2
  have h1 : (((3 : ℝ) ^ (s + 1)) ^ Real.logb 3 2) ≤ (8 * (hgt s : ℝ)) ^ Real.logb 3 2 :=
    Real.rpow_le_rpow (by positivity) hM sigma_pos.le
  rw [pow_three_sigma, Real.mul_rpow (by norm_num) hA.le] at h1
  have h8 : (8 : ℝ) ^ Real.logb 3 2 ≤ 8 := by
    calc (8 : ℝ) ^ Real.logb 3 2 ≤ 8 ^ (1 : ℝ) :=
          Real.rpow_le_rpow_of_exponent_le (by norm_num) sigma_lt_one.le
      _ = 8 := Real.rpow_one 8
  have hAs : 0 ≤ (hgt s : ℝ) ^ Real.logb 3 2 := by positivity
  have h3 : (2 : ℝ) ^ (s + 1) ≤ 8 * (hgt s : ℝ) ^ Real.logb 3 2 := by nlinarith
  have hp : 0 < 2 ^ s := by positivity
  have hb : ((3 * 2 ^ s - 1 : ℕ) : ℝ) ≤ 3 * 2 ^ s := by
    have : 3 * 2 ^ s - 1 ≤ 3 * 2 ^ s := Nat.sub_le _ _
    exact_mod_cast this
  rw [pow_succ] at h3
  nlinarith
/-! ## The lower bound at the height `A_s` -/

theorem pow_46 : ∀ s : ℕ, 100 ≤ s → 2 ^ 46 * 2 ^ s ≤ 3 ^ s := by
  intro s hs
  induction s, hs using Nat.le_induction with
  | base => norm_num
  | succ s hs ih =>
    calc 2 ^ 46 * 2 ^ (s + 1) = 2 * (2 ^ 46 * 2 ^ s) := by ring
      _ ≤ 2 * 3 ^ s := by omega
      _ ≤ 3 ^ (s + 1) := by rw [pow_succ]; omega

theorem count_height {s : ℕ} (hs : 100 ≤ s) :
    ∃ (K : ℕ) (b : ℕ) (Xn : ℕ) (V : Finset ℕ) (Pc : ℕ),
      hgt s = 2 ^ (K + 1) ∧ 36 ≤ K ∧ Xn = 2 ^ (K - 36) ∧ b = 3 * 2 ^ s - 1 ∧
      64 * b ≤ Xn ∧ (L5400.K b Xn : ℝ) = Pc ∧
      Pc ≤ 9330 * (K - 36 + 2) * V.card ∧
      (V.card : ℝ) ≤ G (hgt s) + G (2 * hgt s) := by
  obtain ⟨hA1, hA2⟩ := hgt_bounds s (by omega)
  have hb2 := pow_46 s hs
  have h46 : (2 : ℕ) ^ 46 = 70368744177664 := by norm_num
  have hp2 : 0 < 2 ^ s := by positivity
  have h3s : 3 ^ (s + 1) = 3 * 3 ^ s := by rw [pow_succ]; ring
  set k := Nat.log 2 ((3 ^ (s + 1) - 1) / 4) with hk
  have hAk : hgt s = 2 ^ k := rfl
  have hk37 : 37 ≤ k := by
    by_contra hlt
    have : 2 ^ k ≤ 2 ^ 36 := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h36 : (2 : ℕ) ^ 36 = 68719476736 := by norm_num
    omega
  obtain ⟨K, hK⟩ : ∃ K, k = K + 1 := ⟨k - 1, by omega⟩
  have hK36 : 36 ≤ K := by omega
  set Xn := 2 ^ (K - 36) with hXn
  have hA37 : hgt s = 2 ^ 37 * Xn := by
    rw [hAk, hK, hXn, ← pow_add]; congr 1; omega
  have h37 : (2 : ℕ) ^ 37 = 137438953472 := by norm_num
  set b := 3 * 2 ^ s - 1 with hb
  obtain ⟨hb3, hbs⟩ := b_data s
  have hXb : 64 * b ≤ Xn := by omega
  have hXbR : 64 * (b : ℝ) ≤ (Xn : ℝ) := by exact_mod_cast hXb
  classical
  have hfin := L5400.boxedStarts_finite b (Xn : ℝ)
  set Pf := hfin.toFinset with hPf
  have hPcard : (L5400.K b (Xn : ℝ) : ℝ) = Pf.card := by
    unfold L5400.K
    rw [Set.ncard_eq_toFinset_card _ hfin]
  have hP : ∀ n ∈ Pf, 1 ≤ n ∧ n ≤ Xn ∧
      ∃ k, collatzT^[k] n = b ∧ ∀ j ≤ k, collatzT^[j] n ≤ Xn := by
    intro n hn
    obtain ⟨h1, h2, kk, hkk, hj⟩ := (Set.Finite.mem_toFinset hfin).mp hn
    exact ⟨h1, by exact_mod_cast h2, kk, hkk, fun j hjk => by exact_mod_cast hj j hjk⟩
  obtain ⟨V, hVc, hV⟩ := count_leaves hb3 Pf hP
  have hlog : Nat.log 2 Xn = K - 36 := by rw [hXn]; exact Nat.log_pow (by norm_num) _
  have h35 : 2 ^ 35 * Xn < 2 ^ K := by
    have : 2 ^ 35 * Xn * 2 = 2 ^ (K) := by
      rw [hXn, ← pow_add, ← pow_succ]; congr 1; omega
    omega
  have hV' : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧
      ∃ kv, collatzT^[kv] v = b ∧ ∀ j ≤ kv, collatzT^[j] v < 2 ^ K := by
    intro v hv
    obtain ⟨h1, h2, h3, kv, hkv, hbd⟩ := hV v hv
    exact ⟨h1, h2, h3, kv, hkv, fun j hj => lt_of_le_of_lt (hbd j hj) h35⟩
  have hreach : ∃ kk, 4 * 2 ^ (K + 1) ≤ collatzT^[kk] b := by
    refine ⟨s, ?_⟩
    rw [hbs, ← hK, ← hAk]; omega
  have hcnt := count_two_heights (b := b) V hV' hreach
  have e1 : 2 * 2 ^ K = hgt s := by rw [hAk, hK, pow_succ]; ring
  rw [e1] at hcnt
  refine ⟨K, b, Xn, V, Pf.card, by rw [hAk, hK], hK36, rfl, rfl, hXb, hPcard, ?_, hcnt⟩
  rw [hlog] at hVc
  exact hVc
theorem main_bound {s : ℕ} (hs : 100 ≤ s) :
    (236623599 / 222935164968095780060 : ℝ) / (2 ^ 43 * 9330) * (hgt s : ℝ) ^ nu /
        Real.log (hgt s) ≤ max (G (hgt s)) (G (2 * hgt s)) := by
  obtain ⟨K, b, Xn, V, Pc, hA, hK36, hXn, hb, hXb, hPc, hVc, hV⟩ := count_height hs
  set c : ℝ := 236623599 / 222935164968095780060 with hc
  have hc0 : 0 < c := by rw [hc]; norm_num
  set A : ℝ := (hgt s : ℝ) with hAdef
  have hApos : (0 : ℝ) < A := by
    have : 0 < hgt s := by unfold hgt; positivity
    rw [hAdef]; exact_mod_cast this
  have hA37 : A = 2 ^ 37 * (Xn : ℝ) := by
    have : hgt s = 2 ^ 37 * Xn := by
      rw [hA, hXn, ← pow_add]; congr 1; omega
    rw [hAdef, this]; push_cast; ring
  have hb3 := (b_data s).1
  rw [← hb] at hb3
  have hbpos : (0 : ℝ) < b := by
    have : 0 < b := by omega
    exact_mod_cast this
  have hXpos : (0 : ℝ) < Xn := by rw [hXn]; positivity
  have hbR : (b : ℝ) ≤ 12 * A ^ Real.logb 3 2 := by
    have := b_le (s := s) (by omega)
    rw [← hb] at this
    exact this
  have hXbR : 64 * (b : ℝ) ≤ (Xn : ℝ) := by exact_mod_cast hXb
  have hfloor := L5400.claim.1 b hb3 (Xn : ℝ) hXbR
  rw [hPc] at hfloor
  set y : ℝ := ((Xn : ℝ) / b) ^ ((41 : ℝ) / 64) with hy
  have hAs : 0 < A ^ Real.logb 3 2 := Real.rpow_pos_of_pos hApos _
  have hq : A ^ (1 - Real.logb 3 2) / 2 ^ 41 ≤ (Xn : ℝ) / b := by
    rw [Real.rpow_sub hApos, Real.rpow_one]
    rw [div_div, div_le_div_iff₀ (by positivity) hbpos]
    have h1 : (Xn : ℝ) * 2 ^ 37 = A := by rw [hA37]; ring
    have : A * b ≤ A * (12 * A ^ Real.logb 3 2) := mul_le_mul_of_nonneg_left hbR hApos.le
    nlinarith
  have hyN : A ^ nu / 2 ^ 41 ≤ y := by
    have h1 : (A ^ (1 - Real.logb 3 2) / 2 ^ 41) ^ ((41 : ℝ) / 64) ≤ y :=
      Real.rpow_le_rpow (by positivity) hq (by norm_num)
    rw [Real.div_rpow (by positivity) (by positivity), ← Real.rpow_mul hApos.le] at h1
    have h2 : ((2 : ℝ) ^ 41) ^ ((41 : ℝ) / 64) ≤ 2 ^ 41 := by
      calc ((2 : ℝ) ^ 41) ^ ((41 : ℝ) / 64) ≤ ((2 : ℝ) ^ 41) ^ (1 : ℝ) :=
            Real.rpow_le_rpow_of_exponent_le (by norm_num) (by norm_num)
        _ = 2 ^ 41 := Real.rpow_one _
    have h3 : A ^ nu / 2 ^ 41 ≤ A ^ ((1 - Real.logb 3 2) * ((41 : ℝ) / 64)) /
        ((2 : ℝ) ^ 41) ^ ((41 : ℝ) / 64) := by
      have : nu = (1 - Real.logb 3 2) * ((41 : ℝ) / 64) := by unfold nu; ring
      rw [this]
      exact div_le_div_of_nonneg_left (by positivity) (by positivity) h2
    exact h3.trans h1
  have hk : Real.log A = ((K + 1 : ℕ) : ℝ) * Real.log 2 := by
    rw [hAdef, hA, Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
  have hlog2 : (1 : ℝ) / 2 ≤ Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hKpos : (0 : ℝ) < ((K + 1 : ℕ) : ℝ) := by positivity
  have hlogA : 0 < Real.log A := by rw [hk]; exact mul_pos hKpos (by linarith)
  have hL : ((K - 36 + 2 : ℕ) : ℝ) ≤ 2 * Real.log A := by
    have h1 : ((K - 36 + 2 : ℕ) : ℝ) ≤ ((K + 1 : ℕ) : ℝ) := by exact_mod_cast (by omega)
    rw [hk]; nlinarith
  have hPcR : (Pc : ℝ) ≤ 9330 * ((K - 36 + 2 : ℕ) : ℝ) * V.card := by exact_mod_cast hVc
  have hMaxV : (V.card : ℝ) ≤ 2 * max (G (hgt s)) (G (2 * hgt s)) := by
    have := le_max_left (G (hgt s)) (G (2 * hgt s))
    have := le_max_right (G (hgt s)) (G (2 * hgt s))
    linarith
  set M := max (G (hgt s)) (G (2 * hgt s)) with hM
  have hVpos : (0 : ℝ) ≤ V.card := by positivity
  have hLpos : (0 : ℝ) ≤ ((K - 36 + 2 : ℕ) : ℝ) := by positivity
  have hc1 : c * (A ^ nu / 2 ^ 41) ≤ 9330 * ((K - 36 + 2 : ℕ) : ℝ) * V.card := by
    have := mul_le_mul_of_nonneg_left hyN hc0.le
    linarith
  have hc2 : 9330 * ((K - 36 + 2 : ℕ) : ℝ) * V.card ≤ 9330 * (2 * Real.log A) * (2 * M) :=
    mul_le_mul (mul_le_mul_of_nonneg_left hL (by norm_num)) hMaxV hVpos (by positivity)
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, div_div, div_le_iff₀ (by positivity)]
  nlinarith
/-! ## The subsequence of dyadic heights -/

theorem hgt_dyadic {s : ℕ} (hs : 2 ≤ s) : IsDyadic (hgt s) := by
  obtain ⟨_, h2⟩ := hgt_bounds s hs
  have h27 : 27 ≤ 3 ^ (s + 1) := by
    calc 27 = 3 ^ 3 := by norm_num
      _ ≤ 3 ^ (s + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  refine ⟨Nat.log 2 ((3 ^ (s + 1) - 1) / 4), ?_, rfl⟩
  by_contra hlt
  have : hgt s ≤ 2 ^ 1 := by
    unfold hgt; exact Nat.pow_le_pow_right (by norm_num) (by omega)
  omega

theorem hgt_ge {s : ℕ} (hs : 100 ≤ s) : s ≤ hgt s := by
  obtain ⟨_, h2⟩ := hgt_bounds s (by omega)
  have h1 : s < 2 ^ s := Nat.lt_two_pow_self
  have h46 := pow_46 s hs
  have h47 : (2 : ℕ) ^ 46 = 70368744177664 := by norm_num
  have h3 : 3 ^ (s + 1) = 3 * 3 ^ s := by rw [pow_succ]; ring
  omega

theorem hgt_tendsto : Tendsto (fun t : ℕ => hgt (t + 100)) atTop atTop :=
  tendsto_atTop_mono (fun t => (by omega : t ≤ t + 100).trans (hgt_ge (by omega)))
    tendsto_id

/-! ## The consequences -/

theorem nu_pos : 0 < nu := by
  unfold nu
  have := sigma_lt_one
  have := sigma_pos
  nlinarith

theorem not_bound : ∀ δ : ℝ, δ < nu → ∀ C : ℝ,
    ¬ ∃ A0 : ℕ, ∀ A : ℕ, IsDyadic A → A0 ≤ A → G A ≤ C * (A : ℝ) ^ δ := by
  rintro δ hδ C ⟨A0, hA0⟩
  set c0 : ℝ := (236623599 / 222935164968095780060 : ℝ) / (2 ^ 43 * 9330) with hc0
  have hc0pos : 0 < c0 := by rw [hc0]; norm_num
  set ε : ℝ := nu - δ with hε
  have hε0 : 0 < ε := by rw [hε]; linarith
  set C' : ℝ := |C| * 2 ^ |δ| with hC'
  have hC'0 : 0 ≤ C' := by rw [hC']; positivity
  set R : ℝ := 2 * C' / ε / c0 with hR
  have hev1 : ∀ᶠ t : ℕ in atTop, (A0 : ℝ) ≤ (hgt (t + 100) : ℝ) :=
    (tendsto_natCast_atTop_atTop.comp hgt_tendsto).eventually_ge_atTop _
  have hev2 : ∀ᶠ t : ℕ in atTop, R < (hgt (t + 100) : ℝ) ^ (ε / 2) :=
    ((tendsto_rpow_atTop (by linarith : 0 < ε / 2)).comp
      (tendsto_natCast_atTop_atTop.comp hgt_tendsto)).eventually_gt_atTop R
  have hev3 : ∀ᶠ t : ℕ in atTop, (1 : ℝ) ≤ (hgt (t + 100) : ℝ) :=
    (tendsto_natCast_atTop_atTop.comp hgt_tendsto).eventually_ge_atTop _
  obtain ⟨t, h1, h2, h3⟩ := (hev1.and (hev2.and hev3)).exists
  set A : ℕ := hgt (t + 100) with hA
  have hAdy : IsDyadic A := hgt_dyadic (by omega)
  have hA0' : A0 ≤ A := by exact_mod_cast h1
  have hApos : (0 : ℝ) < A := by linarith
  have hmain := main_bound (s := t + 100) (by omega)
  rw [← hA] at hmain
  have hG1 : G A ≤ C * (A : ℝ) ^ δ := hA0 A hAdy hA0'
  have hG2 : G (2 * A) ≤ C * ((2 * A : ℕ) : ℝ) ^ δ :=
    hA0 (2 * A) (by obtain ⟨k, hk, hk2⟩ := hAdy; exact ⟨k + 1, by omega, by rw [hk2]; ring⟩)
      (by omega)
  have hAδ : 0 < (A : ℝ) ^ δ := Real.rpow_pos_of_pos hApos _
  have h2δ : ((2 * A : ℕ) : ℝ) ^ δ ≤ 2 ^ |δ| * (A : ℝ) ^ δ := by
    push_cast
    rw [Real.mul_rpow (by norm_num) hApos.le]
    exact mul_le_mul_of_nonneg_right
      (Real.rpow_le_rpow_of_exponent_le (by norm_num) (le_abs_self δ)) hAδ.le
  have hmax : max (G A) (G (2 * A)) ≤ C' * (A : ℝ) ^ δ := by
    rw [hC']
    apply max_le
    · calc G A ≤ C * (A : ℝ) ^ δ := hG1
        _ ≤ |C| * (A : ℝ) ^ δ := mul_le_mul_of_nonneg_right (le_abs_self C) hAδ.le
        _ ≤ |C| * 2 ^ |δ| * (A : ℝ) ^ δ := by
          have : (1 : ℝ) ≤ 2 ^ |δ| := Real.one_le_rpow (by norm_num) (abs_nonneg δ)
          nlinarith [abs_nonneg C, mul_nonneg (abs_nonneg C) hAδ.le]
    · calc G (2 * A) ≤ C * ((2 * A : ℕ) : ℝ) ^ δ := hG2
        _ ≤ |C| * ((2 * A : ℕ) : ℝ) ^ δ :=
          mul_le_mul_of_nonneg_right (le_abs_self C) (by positivity)
        _ ≤ |C| * (2 ^ |δ| * (A : ℝ) ^ δ) := mul_le_mul_of_nonneg_left h2δ (abs_nonneg C)
        _ = |C| * 2 ^ |δ| * (A : ℝ) ^ δ := by ring
  have hlogA : 0 < Real.log A := Real.log_pos (by
    have : (1 : ℝ) ≤ A := h3
    have h4 : (4 : ℝ) ≤ A := by
      obtain ⟨k, hk, hk2⟩ := hAdy
      have : 4 ≤ A := by
        rw [hk2]
        calc 4 = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) hk
      exact_mod_cast this
    linarith)
  have hlog := Real.log_le_rpow_div hApos.le (by linarith : 0 < ε / 2)
  -- c0 A^nu / log A ≤ C' A^δ
  have hν : (A : ℝ) ^ nu = (A : ℝ) ^ δ * (A : ℝ) ^ ε := by
    rw [← Real.rpow_add hApos]; congr 1; rw [hε]; ring
  have hε2 : (A : ℝ) ^ ε = (A : ℝ) ^ (ε / 2) * (A : ℝ) ^ (ε / 2) := by
    rw [← Real.rpow_add hApos]; congr 1; ring
  have hkey : c0 * (A : ℝ) ^ nu ≤ C' * (A : ℝ) ^ δ * Real.log A := by
    have := hmain.trans hmax
    rw [div_le_iff₀ hlogA] at this
    exact this
  have hq : 0 < (A : ℝ) ^ (ε / 2) := Real.rpow_pos_of_pos hApos _
  have h5 : c0 * (A : ℝ) ^ (ε / 2) ≤ 2 * C' / ε := by
    have h6 : C' * (A : ℝ) ^ δ * Real.log A ≤ C' * (A : ℝ) ^ δ * ((A : ℝ) ^ (ε / 2) / (ε / 2)) :=
      mul_le_mul_of_nonneg_left hlog (by positivity)
    have h7 : c0 * ((A : ℝ) ^ δ * ((A : ℝ) ^ (ε / 2) * (A : ℝ) ^ (ε / 2))) ≤
        C' * (A : ℝ) ^ δ * ((A : ℝ) ^ (ε / 2) / (ε / 2)) := by
      rw [hν, hε2] at hkey; exact hkey.trans h6
    have h8 : (A : ℝ) ^ δ * (A : ℝ) ^ (ε / 2) > 0 := by positivity
    rw [le_div_iff₀ hε0]
    have : (c0 * (A : ℝ) ^ (ε / 2) * ε) * ((A : ℝ) ^ δ * (A : ℝ) ^ (ε / 2)) ≤
        (2 * C') * ((A : ℝ) ^ δ * (A : ℝ) ^ (ε / 2)) := by
      have e1 : (c0 * (A : ℝ) ^ (ε / 2) * ε) * ((A : ℝ) ^ δ * (A : ℝ) ^ (ε / 2)) =
          ε * (c0 * ((A : ℝ) ^ δ * ((A : ℝ) ^ (ε / 2) * (A : ℝ) ^ (ε / 2)))) := by ring
      have e2 : (2 * C') * ((A : ℝ) ^ δ * (A : ℝ) ^ (ε / 2)) =
          ε * (C' * (A : ℝ) ^ δ * ((A : ℝ) ^ (ε / 2) / (ε / 2))) := by
        field_simp
      rw [e1, e2]
      exact mul_le_mul_of_nonneg_left h7 hε0.le
    exact le_of_mul_le_mul_right this h8
  have h9 : c0 * R < c0 * (A : ℝ) ^ (ε / 2) := mul_lt_mul_of_pos_left h2 hc0pos
  have h10 : c0 * R = 2 * C' / ε := by rw [hR]; field_simp
  linarith

theorem nu_gt : 41 / 32 - Real.logb 3 4 < nu := by
  have h1 : (5 : ℝ) / 4 < Real.logb 3 4 := by
    rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num)]
    by_contra hge
    push Not at hge
    have h4 : ((4 : ℝ)) ^ 4 ≤ (((3 : ℝ) ^ ((5 : ℝ) / 4)) ^ 4) :=
      pow_le_pow_left₀ (by norm_num) hge 4
    have : (((3 : ℝ) ^ ((5 : ℝ) / 4)) ^ 4) = 3 ^ 5 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this] at h4
    norm_num at h4
  have h2 : Real.logb 3 2 < 2 / 3 := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
    by_contra hge
    push Not at hge
    have h4 : (((3 : ℝ) ^ ((2 : ℝ) / 3)) ^ 3) ≤ (2 : ℝ) ^ 3 :=
      pow_le_pow_left₀ (by positivity) hge 3
    have : (((3 : ℝ) ^ ((2 : ℝ) / 3)) ^ 3) = 3 ^ 2 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    rw [this] at h4
    norm_num at h4
  unfold nu
  nlinarith

/-- The full claim. -/
theorem claim : statement := by
  refine ⟨⟨(236623599 / 222935164968095780060 : ℝ) / (2 ^ 43 * 9330), by norm_num,
    fun t => hgt (t + 100), fun t => hgt_dyadic (by omega), hgt_tendsto,
    fun t => main_bound (by omega)⟩, not_bound, ?_⟩
  intro δ hδ C
  exact not_bound δ (hδ.trans nu_gt) C

end Collatz.L5414
