/-
Collatz/G1Tower/L757_FirstDiscrepancyCollision/Proof.lean -- proof of
claim L757.

Wiki claim: wiki/theory/g1_tower/L757_first_discrepancy_collision (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The 2-adic norm: `v2` bounds and equalities are read as bounds and
  equalities of `padicNorm 2` (`le_v2_iff`, `v2_eq_iff`); `q` has norm
  `2^(-a)` (`padicNorm_qPoint`), and a polynomial whose coefficients
  are 2-integral and vanish below `N` has value of norm at most
  `|q|_2^N` at `q` (`padicNorm_eval_le`). `B(q)` is a 2-adic unit
  (`padicNorm_eval_B`).
* Evaluation of the formal series, without 2-adic limits: with
  `F = HB - A`, the series identity `F = B * sum delta_n z^n`
  (`coe_F_eq`) makes `F - B S_N` divisible by `z^N` for the truncation
  `S_N` (`coeff_R_low`), with 2-integral coefficients since every
  `delta_n` is 2-integral (`padicNorm_delta_le_one`, `coeff_R_le`).
* Equation (1): the unique least valuation term of `S_N(q)` gives
  `|S_N(q)|_2 = 2^(-(aj+tau))` (`padicNorm_eval_S`), and with
  `N = j + tau + 1` the remainder is smaller, so
  `|F(q)|_2 = 2^(-(aj+tau))` (`padicNorm_eval_F`).
* Equation (2): `E = QH - P` is divisible by `z^M`, so
  `|E(q)|_2 <= 2^(-aM)`, and the collision gives
  `E(q) = Q(q) F(q) / B(q)` (`padicNorm_eval_Q_le`).
* Height: `N = D^ell Q(q)` is a nonzero integer of the same 2-adic
  norm (`qInt`, `qInt_cast`), so `2^(a(M-j)-tau) <= |N|`
  (`two_zpow_le_abs`), and `|N| <= C D^ell sum q^i <= C D^ell/(1-q)`.
-/
import Collatz.G1Tower.L757_FirstDiscrepancyCollision.Statement

namespace Collatz.L757

open Polynomial

/-! The 2-adic norm and `v2` -/

theorem padicNorm_pow (r : ℚ) (n : ℕ) : padicNorm 2 (r ^ n) = padicNorm 2 r ^ n := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, padicNorm.mul, ih, pow_succ]

theorem le_v2_iff (r : ℚ) (k : ℤ) :
    (k : WithTop ℤ) ≤ v2 r ↔ padicNorm 2 r ≤ (2 : ℚ) ^ (-k) := by
  by_cases hr : r = 0
  · subst hr
    simp only [v2, ↓reduceIte, le_top, padicNorm.zero, true_iff]
    positivity
  · simp only [v2, hr, ↓reduceIte]
    rw [WithTop.coe_le_coe, padicNorm.eq_zpow_of_nonzero hr]
    push_cast
    rw [zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)]
    omega

theorem v2_eq_iff (r : ℚ) (k : ℤ) :
    v2 r = (k : WithTop ℤ) ↔ padicNorm 2 r = (2 : ℚ) ^ (-k) := by
  by_cases hr : r = 0
  · subst hr
    simp only [v2, ↓reduceIte, WithTop.top_ne_coe, false_iff, padicNorm.zero]
    exact ne_of_lt (by positivity)
  · simp only [v2, hr, ↓reduceIte]
    rw [WithTop.coe_inj, padicNorm.eq_zpow_of_nonzero hr]
    push_cast
    constructor
    · intro h
      rw [h]
    · intro h
      have := zpow_right_injective₀ (by norm_num : (0 : ℚ) < 2) (by norm_num) h
      omega

theorem padicNorm_qPoint (a D : ℕ) (hD : Odd D) :
    padicNorm 2 (qPoint a D) = (2 : ℚ) ^ (-(a : ℤ)) := by
  have h2 : padicNorm 2 (2 : ℚ) = 2⁻¹ := by
    simpa using (padicNorm.padicNorm_p_of_prime (p := 2))
  have hDn : padicNorm 2 (D : ℚ) = 1 :=
    (padicNorm.nat_eq_one_iff D).mpr (by rcases hD with ⟨k, rfl⟩; omega)
  rw [qPoint, padicNorm.div, padicNorm_pow, h2, hDn, div_one, inv_pow, zpow_neg,
    zpow_natCast]

theorem two_zpow_pow (a i : ℕ) :
    ((2 : ℚ) ^ (-(a : ℤ))) ^ i = (2 : ℚ) ^ (-((a : ℤ) * i)) := by
  rw [← zpow_natCast, ← zpow_mul]
  ring_nf

/-! Values of 2-integral polynomials at `q` -/

theorem padicNorm_eval_le (p : ℚ[X]) (r : ℚ) (N : ℕ)
    (hc : ∀ i, padicNorm 2 (p.coeff i) ≤ 1) (hlow : ∀ i, i < N → p.coeff i = 0)
    (hr : padicNorm 2 r ≤ 1) :
    padicNorm 2 (p.eval r) ≤ padicNorm 2 r ^ N := by
  rw [eval_eq_sum_range]
  refine padicNorm.sum_le' (fun i _ => ?_) (pow_nonneg (padicNorm.nonneg r) N)
  rw [padicNorm.mul, padicNorm_pow]
  by_cases hi : i < N
  · rw [hlow i hi, padicNorm.zero, zero_mul]
    exact pow_nonneg (padicNorm.nonneg r) N
  · calc padicNorm 2 (p.coeff i) * padicNorm 2 r ^ i ≤ 1 * padicNorm 2 r ^ N :=
          mul_le_mul (hc i) (pow_le_pow_of_le_one (padicNorm.nonneg r) hr (by omega))
            (pow_nonneg (padicNorm.nonneg r) _) zero_le_one
      _ = padicNorm 2 r ^ N := one_mul _

theorem toQ_coeff (p : ℤ[X]) (i : ℕ) : (toQ p).coeff i = (p.coeff i : ℚ) := by
  simp [toQ, coeff_map]

theorem padicNorm_toQ_coeff (p : ℤ[X]) (i : ℕ) : padicNorm 2 ((toQ p).coeff i) ≤ 1 := by
  rw [toQ_coeff]
  exact padicNorm.of_int _

theorem padicNorm_eval_B (B : ℤ[X]) (hB : Odd (B.coeff 0)) (r : ℚ)
    (hr : padicNorm 2 r < 1) :
    padicNorm 2 ((toQ B).eval r) = 1 := by
  have hsplit : (toQ B).eval r =
      (B.coeff 0 : ℚ) + (toQ (B - Polynomial.C (B.coeff 0))).eval r := by
    simp [toQ, Polynomial.map_sub]
  have h0 : padicNorm 2 (B.coeff 0 : ℚ) = 1 :=
    (padicNorm.int_eq_one_iff _).mpr (by rcases hB with ⟨k, hk⟩; omega)
  have hrest : padicNorm 2 ((toQ (B - Polynomial.C (B.coeff 0))).eval r) ≤
      padicNorm 2 r ^ 1 := by
    refine padicNorm_eval_le _ r 1 (padicNorm_toQ_coeff _) (fun i hi => ?_) hr.le
    have : i = 0 := by omega
    subst this
    simp [toQ_coeff]
  rw [pow_one] at hrest
  rw [hsplit, padicNorm.add_eq_max_of_ne (by rw [h0]; intro h; linarith), h0]
  exact max_eq_left (by linarith)

/-! The formal series and its truncation -/

theorem coe_F_eq (H A B : ℤ[X]) (hB : Odd (B.coeff 0)) :
    ((toQ (H * B - A) : ℚ[X]) : PowerSeries ℚ) =
      (toQ B : PowerSeries ℚ) * PowerSeries.mk (delta H A B) := by
  have hmk : PowerSeries.mk (delta H A B) = (toQ H : PowerSeries ℚ) -
      (toQ A : PowerSeries ℚ) * ((toQ B : PowerSeries ℚ))⁻¹ := by
    ext n
    simp [delta]
  have hc : PowerSeries.constantCoeff (toQ B : PowerSeries ℚ) ≠ 0 := by
    rw [Polynomial.constantCoeff_coe, toQ_coeff]
    exact_mod_cast (by rcases hB with ⟨k, hk⟩; omega : B.coeff 0 ≠ 0)
  have hBB := PowerSeries.mul_inv_cancel _ hc
  have hmap : toQ (H * B - A) = toQ H * toQ B - toQ A := by
    simp [toQ, Polynomial.map_sub, Polynomial.map_mul]
  rw [hmk, hmap, Polynomial.coe_sub, Polynomial.coe_mul]
  linear_combination (toQ A : PowerSeries ℚ) * hBB

theorem padicNorm_delta_le_one (H A B : ℤ[X]) (j : ℕ) (γ τ : ℤ)
    (hlow : ∀ n, n < j → delta H A B n = 0)
    (hj : v2 (delta H A B j) = (τ : WithTop ℤ))
    (hhigh : ∀ n, j < n → (γ : WithTop ℤ) ≤ v2 (delta H A B n))
    (hγ : 0 ≤ γ) (hγτ : γ ≤ τ) (n : ℕ) :
    padicNorm 2 (delta H A B n) ≤ 1 := by
  rcases lt_trichotomy n j with h | h | h
  · rw [hlow n h, padicNorm.zero]
    norm_num
  · subst h
    rw [(v2_eq_iff _ _).mp hj]
    exact zpow_le_one_of_nonpos₀ (by norm_num) (by omega)
  · exact ((le_v2_iff _ _).mp (hhigh n h)).trans
      (zpow_le_one_of_nonpos₀ (by norm_num) (by omega))

theorem coeff_R_low (H A B : ℤ[X]) (hB : Odd (B.coeff 0)) (N i : ℕ) (hi : i < N) :
    (toQ (H * B - A) - toQ B * PowerSeries.trunc N (PowerSeries.mk (delta H A B))).coeff i
      = 0 := by
  rw [← Polynomial.coeff_coe, Polynomial.coe_sub, Polynomial.coe_mul, coe_F_eq H A B hB,
    ← mul_sub, PowerSeries.coeff_mul]
  refine Finset.sum_eq_zero (fun p hp => ?_)
  have hp' := (Finset.HasAntidiagonal.mem_antidiagonal).mp hp
  have hlt : p.2 < N := by omega
  rw [map_sub, Polynomial.coeff_coe, Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  simp only [hlt, ↓reduceIte, sub_self, mul_zero]

theorem coeff_R_le (H A B : ℤ[X]) (N : ℕ)
    (hδ : ∀ n, padicNorm 2 (delta H A B n) ≤ 1) (i : ℕ) :
    padicNorm 2
      ((toQ (H * B - A) - toQ B * PowerSeries.trunc N (PowerSeries.mk (delta H A B))).coeff i)
      ≤ 1 := by
  rw [Polynomial.coeff_sub]
  refine padicNorm.sub.trans (max_le (padicNorm_toQ_coeff _ _) ?_)
  rw [Polynomial.coeff_mul]
  refine padicNorm.sum_le' (fun p _ => ?_) zero_le_one
  rw [padicNorm.mul, PowerSeries.coeff_trunc]
  have hs : padicNorm 2 (if p.2 < N then PowerSeries.coeff p.2 (PowerSeries.mk (delta H A B))
      else 0) ≤ 1 := by
    split_ifs
    · rw [PowerSeries.coeff_mk]
      exact hδ _
    · rw [padicNorm.zero]
      norm_num
  calc padicNorm 2 ((toQ B).coeff p.1) *
        padicNorm 2 (if p.2 < N then PowerSeries.coeff p.2 (PowerSeries.mk (delta H A B))
          else 0) ≤ 1 * 1 :=
        mul_le_mul (padicNorm_toQ_coeff _ _) hs (padicNorm.nonneg _) zero_le_one
    _ = 1 := one_mul _

/-! Equation (1) -/

theorem padicNorm_eval_S (a D : ℕ) (hD : Odd D) (H A B : ℤ[X])
    (j : ℕ) (γ τ : ℤ) (hlow : ∀ n, n < j → delta H A B n = 0)
    (hj : v2 (delta H A B j) = (τ : WithTop ℤ))
    (hhigh : ∀ n, j < n → (γ : WithTop ℤ) ≤ v2 (delta H A B n))
    (hτ : τ < γ + a) (K : ℕ) (hK : j < K + 1) :
    padicNorm 2 ((PowerSeries.trunc (K + 1) (PowerSeries.mk (delta H A B))).eval
      (qPoint a D)) = (2 : ℚ) ^ (-((a : ℤ) * j + τ)) := by
  have hq := padicNorm_qPoint a D hD
  rw [eval_eq_sum_range' (PowerSeries.natDegree_trunc_lt _ K)]
  have hsum : ∀ i ∈ Finset.range (K + 1),
      (PowerSeries.trunc (K + 1) (PowerSeries.mk (delta H A B))).coeff i * qPoint a D ^ i =
        delta H A B i * qPoint a D ^ i := by
    intro i hi
    have hlt : i < K + 1 := Finset.mem_range.mp hi
    rw [PowerSeries.coeff_trunc]
    simp only [hlt, ↓reduceIte, PowerSeries.coeff_mk]
  rw [Finset.sum_congr rfl hsum,
    ← Finset.add_sum_erase _ _ (Finset.mem_range.mpr hK)]
  have hlead : padicNorm 2 (delta H A B j * qPoint a D ^ j) =
      (2 : ℚ) ^ (-((a : ℤ) * j + τ)) := by
    rw [padicNorm.mul, padicNorm_pow, hq, (v2_eq_iff _ _).mp hj, two_zpow_pow,
      ← zpow_add₀ (by norm_num)]
    ring_nf
  have hrest : padicNorm 2 (∑ i ∈ (Finset.range (K + 1)).erase j,
      delta H A B i * qPoint a D ^ i) ≤ (2 : ℚ) ^ (-((a : ℤ) * (j + 1) + γ)) := by
    refine padicNorm.sum_le' (fun i hi => ?_) (by positivity)
    have hij := Finset.ne_of_mem_erase hi
    rcases lt_or_gt_of_ne hij with h | h
    · rw [hlow i h, zero_mul, padicNorm.zero]
      positivity
    · rw [padicNorm.mul, padicNorm_pow, hq, two_zpow_pow]
      calc padicNorm 2 (delta H A B i) * (2 : ℚ) ^ (-((a : ℤ) * i))
          ≤ (2 : ℚ) ^ (-γ) * (2 : ℚ) ^ (-((a : ℤ) * (j + 1))) := by
            refine mul_le_mul ((le_v2_iff _ _).mp (hhigh i h))
              (zpow_le_zpow_right₀ (by norm_num) ?_) (by positivity) (by positivity)
            have : (j : ℤ) + 1 ≤ i := by exact_mod_cast h
            nlinarith
        _ = (2 : ℚ) ^ (-((a : ℤ) * (j + 1) + γ)) := by
            rw [← zpow_add₀ (by norm_num)]
            ring_nf
  have hlt : (2 : ℚ) ^ (-((a : ℤ) * (j + 1) + γ)) < (2 : ℚ) ^ (-((a : ℤ) * j + τ)) :=
    zpow_lt_zpow_right₀ (by norm_num) (by linarith)
  rw [padicNorm.add_eq_max_of_ne (by rw [hlead]; intro h; linarith), hlead]
  exact max_eq_left (by linarith)

theorem padicNorm_eval_F (a D : ℕ) (ha : 1 ≤ a) (hD : Odd D) (H A B : ℤ[X])
    (hB : Odd (B.coeff 0)) (j : ℕ) (γ τ : ℤ) (hlow : ∀ n, n < j → delta H A B n = 0)
    (hj : v2 (delta H A B j) = (τ : WithTop ℤ))
    (hhigh : ∀ n, j < n → (γ : WithTop ℤ) ≤ v2 (delta H A B n))
    (hγ : 0 ≤ γ) (hγτ : γ ≤ τ) (hτ : τ < γ + a) :
    padicNorm 2 ((toQ (H * B - A)).eval (qPoint a D)) = (2 : ℚ) ^ (-((a : ℤ) * j + τ)) := by
  have hq := padicNorm_qPoint a D hD
  have hq1 : padicNorm 2 (qPoint a D) < 1 := by
    rw [hq]
    exact zpow_lt_one_of_neg₀ (by norm_num) (by omega)
  set K := j + τ.toNat with hKdef
  set S := PowerSeries.trunc (K + 1) (PowerSeries.mk (delta H A B)) with hSdef
  set R := toQ (H * B - A) - toQ B * S with hRdef
  have hδ := padicNorm_delta_le_one H A B j γ τ hlow hj hhigh hγ hγτ
  have hR : padicNorm 2 (R.eval (qPoint a D)) ≤ padicNorm 2 (qPoint a D) ^ (K + 1) :=
    padicNorm_eval_le R _ (K + 1) (coeff_R_le H A B (K + 1) hδ)
      (fun i hi => coeff_R_low H A B hB (K + 1) i hi) hq1.le
  rw [hq, two_zpow_pow] at hR
  have hBS : padicNorm 2 ((toQ B).eval (qPoint a D) * S.eval (qPoint a D)) =
      (2 : ℚ) ^ (-((a : ℤ) * j + τ)) := by
    rw [padicNorm.mul, padicNorm_eval_B B hB _ hq1, one_mul]
    exact padicNorm_eval_S a D hD H A B j γ τ hlow hj hhigh hτ K (by omega)
  have hlt : (2 : ℚ) ^ (-((a : ℤ) * ((K + 1 : ℕ) : ℤ))) < (2 : ℚ) ^ (-((a : ℤ) * j + τ)) := by
    refine zpow_lt_zpow_right₀ (by norm_num) ?_
    have hK : ((K + 1 : ℕ) : ℤ) = j + τ + 1 := by
      rw [hKdef]
      push_cast
      omega
    rw [hK]
    nlinarith
  have hsplit : (toQ (H * B - A)).eval (qPoint a D) =
      (toQ B).eval (qPoint a D) * S.eval (qPoint a D) + R.eval (qPoint a D) := by
    rw [hRdef, eval_sub, eval_mul]
    ring
  rw [hsplit, padicNorm.add_eq_max_of_ne (by rw [hBS]; intro h; linarith), hBS]
  exact max_eq_left (by linarith)

/-! Equation (2) -/

theorem padicNorm_eval_Q_le (a D : ℕ) (ha : 1 ≤ a) (hD : Odd D) (H A B : ℤ[X])
    (hB : Odd (B.coeff 0)) (j M : ℕ) (γ τ : ℤ) (hlow : ∀ n, n < j → delta H A B n = 0)
    (hj : v2 (delta H A B j) = (τ : WithTop ℤ))
    (hhigh : ∀ n, j < n → (γ : WithTop ℤ) ≤ v2 (delta H A B n))
    (hγ : 0 ≤ γ) (hγτ : γ ≤ τ) (hτ : τ < γ + a) (P Q : ℤ[X])
    (hdvd : (X : ℤ[X]) ^ M ∣ Q * H - P)
    (hQ : (toQ Q).eval (qPoint a D) ≠ 0)
    (hcol : (toQ P).eval (qPoint a D) / (toQ Q).eval (qPoint a D) =
      gEval A B (qPoint a D)) :
    padicNorm 2 ((toQ Q).eval (qPoint a D)) ≤
      (2 : ℚ) ^ (-((a : ℤ) * ((M : ℤ) - j) - τ)) := by
  have hq := padicNorm_qPoint a D hD
  have hq1 : padicNorm 2 (qPoint a D) < 1 := by
    rw [hq]
    exact zpow_lt_one_of_neg₀ (by norm_num) (by omega)
  have hF := padicNorm_eval_F a D ha hD H A B hB j γ τ hlow hj hhigh hγ hγτ hτ
  have hBq := padicNorm_eval_B B hB _ hq1
  have hBne : (toQ B).eval (qPoint a D) ≠ 0 := by
    intro h
    rw [h, padicNorm.zero] at hBq
    norm_num at hBq
  have hE : padicNorm 2 ((toQ (Q * H - P)).eval (qPoint a D)) ≤
      padicNorm 2 (qPoint a D) ^ M :=
    padicNorm_eval_le _ _ M (padicNorm_toQ_coeff _)
      (fun i hi => by rw [toQ_coeff, X_pow_dvd_iff.mp hdvd i hi, Int.cast_zero]) hq1.le
  rw [hq, two_zpow_pow] at hE
  have hP : (toQ P).eval (qPoint a D) =
      gEval A B (qPoint a D) * (toQ Q).eval (qPoint a D) := (div_eq_iff hQ).mp hcol
  have hEq : (toQ (Q * H - P)).eval (qPoint a D) =
      (toQ Q).eval (qPoint a D) * (toQ (H * B - A)).eval (qPoint a D) /
        (toQ B).eval (qPoint a D) := by
    have hm1 : toQ (Q * H - P) = toQ Q * toQ H - toQ P := by
      simp [toQ, Polynomial.map_sub, Polynomial.map_mul]
    have hm2 : toQ (H * B - A) = toQ H * toQ B - toQ A := by
      simp [toQ, Polynomial.map_sub, Polynomial.map_mul]
    rw [hm1, hm2, eval_sub, eval_mul, eval_sub, eval_mul, hP, gEval]
    field_simp
  rw [hEq, padicNorm.div, padicNorm.mul, hF, hBq, div_one] at hE
  rw [show -((a : ℤ) * ((M : ℤ) - j) - τ) = -((a : ℤ) * M) - -((a : ℤ) * j + τ) by ring,
    zpow_sub₀ (by norm_num), le_div_iff₀ (by positivity)]
  exact hE

/-! The height inequality -/

theorem two_zpow_le_abs (n : ℤ) (hn : n ≠ 0) (e : ℤ)
    (h : padicNorm 2 (n : ℚ) ≤ (2 : ℚ) ^ (-e)) : (2 : ℝ) ^ e ≤ |(n : ℝ)| := by
  have hn' : (n : ℚ) ≠ 0 := by exact_mod_cast hn
  rw [padicNorm.eq_zpow_of_nonzero hn', padicValRat.of_int] at h
  push_cast at h
  rw [zpow_le_zpow_iff_right₀ (by norm_num : (1 : ℚ) < 2)] at h
  have hv : e ≤ (padicValInt 2 n : ℤ) := by omega
  have hdvd : 2 ^ padicValInt 2 n ∣ n.natAbs := pow_padicValNat_dvd
  have hle : 2 ^ padicValInt 2 n ≤ n.natAbs := Nat.le_of_dvd (Int.natAbs_pos.mpr hn) hdvd
  calc (2 : ℝ) ^ e ≤ (2 : ℝ) ^ ((padicValInt 2 n : ℕ) : ℤ) :=
        zpow_le_zpow_right₀ (by norm_num) hv
    _ = ((2 ^ padicValInt 2 n : ℕ) : ℝ) := by
        rw [zpow_natCast]
        push_cast
        ring
    _ ≤ (n.natAbs : ℝ) := by exact_mod_cast hle
    _ = |(n : ℝ)| := by
        rw [Nat.cast_natAbs]
        push_cast
        ring

/-- `N = D^ell Q(q)`, as the integer `sum_i Q_i 2^(a i) D^(ell-i)`. -/
def qInt (a D ℓ : ℕ) (Q : ℤ[X]) : ℤ :=
  ∑ i ∈ Finset.range (ℓ + 1), Q.coeff i * 2 ^ (a * i) * (D : ℤ) ^ (ℓ - i)

theorem qInt_cast (a D ℓ : ℕ) (hD : D ≠ 0) (Q : ℤ[X]) (hQ : Q.natDegree ≤ ℓ) :
    (qInt a D ℓ Q : ℚ) = (D : ℚ) ^ ℓ * (toQ Q).eval (qPoint a D) := by
  have hdeg : (toQ Q).natDegree < ℓ + 1 := lt_of_le_of_lt natDegree_map_le (by omega)
  rw [eval_eq_sum_range' hdeg, Finset.mul_sum, qInt]
  push_cast
  refine Finset.sum_congr rfl (fun i hi => ?_)
  have hi' : i ≤ ℓ := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have hD' : (D : ℚ) ≠ 0 := by exact_mod_cast hD
  rw [toQ_coeff, qPoint, show (D : ℚ) ^ ℓ = (D : ℚ) ^ (ℓ - i) * (D : ℚ) ^ i by
    rw [← pow_add]
    congr 1
    omega]
  rw [div_pow, pow_mul]
  field_simp

/-! The claim -/

theorem claim : statement := by
  intro a D ha hD hDa H A B hB j M γ τ hjM hlow hj hhigh hγ hγτ hτ P Q ℓ C hPd hQd hC hPc
    hQc hdvd hQ hcol
  have hQle := padicNorm_eval_Q_le a D ha hD H A B hB j M γ τ hlow hj hhigh hγ hγτ hτ P Q
    hdvd hQ hcol
  refine ⟨(le_v2_iff _ _).mpr hQle, ?_⟩
  have hD0 : D ≠ 0 := by
    rcases hD with ⟨k, rfl⟩
    omega
  have hcast := qInt_cast a D ℓ hD0 Q hQd
  have hN0 : qInt a D ℓ Q ≠ 0 := by
    intro h
    rw [h, Int.cast_zero] at hcast
    exact mul_ne_zero (pow_ne_zero _ (by exact_mod_cast hD0)) hQ hcast.symm
  have hDn : padicNorm 2 ((D : ℚ) ^ ℓ) = 1 := by
    rw [padicNorm_pow, (padicNorm.nat_eq_one_iff D).mpr (by rcases hD with ⟨k, rfl⟩; omega),
      one_pow]
  have hNnorm : padicNorm 2 (qInt a D ℓ Q : ℚ) ≤
      (2 : ℚ) ^ (-((a : ℤ) * ((M : ℤ) - j) - τ)) := by
    rw [hcast, padicNorm.mul, hDn, one_mul]
    exact hQle
  have hlow2 := two_zpow_le_abs _ hN0 _ hNnorm
  have hq0 : 0 ≤ (qPoint a D : ℝ) := by
    rw [qPoint]
    push_cast
    positivity
  have hq1 : (qPoint a D : ℝ) < 1 := by
    have : qPoint a D < 1 := by
      rw [qPoint, div_lt_one (by exact_mod_cast Nat.pos_of_ne_zero hD0)]
      exact_mod_cast hDa
    exact_mod_cast this
  have hNr : (qInt a D ℓ Q : ℝ) = (D : ℝ) ^ ℓ *
      ∑ i ∈ Finset.range (ℓ + 1), (Q.coeff i : ℝ) * (qPoint a D : ℝ) ^ i := by
    have hdeg : (toQ Q).natDegree < ℓ + 1 := lt_of_le_of_lt natDegree_map_le (by omega)
    have := congrArg (fun r : ℚ => (r : ℝ)) hcast
    simp only [eval_eq_sum_range' hdeg, toQ_coeff] at this
    push_cast at this
    exact this
  have hgeom : ∑ i ∈ Finset.range (ℓ + 1), (qPoint a D : ℝ) ^ i ≤
      1 / (1 - (qPoint a D : ℝ)) := by
    rw [le_div_iff₀ (by linarith), geom_sum_mul_neg]
    linarith [pow_nonneg hq0 (ℓ + 1)]
  have habs : |∑ i ∈ Finset.range (ℓ + 1), (Q.coeff i : ℝ) * (qPoint a D : ℝ) ^ i| ≤
      C * ∑ i ∈ Finset.range (ℓ + 1), (qPoint a D : ℝ) ^ i := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum (fun i _ => ?_)
    rw [abs_mul, abs_of_nonneg (pow_nonneg hq0 i)]
    exact mul_le_mul_of_nonneg_right (hQc i) (pow_nonneg hq0 i)
  calc (2 : ℝ) ^ ((a : ℤ) * ((M : ℤ) - j) - τ) ≤ |(qInt a D ℓ Q : ℝ)| := hlow2
    _ = (D : ℝ) ^ ℓ *
        |∑ i ∈ Finset.range (ℓ + 1), (Q.coeff i : ℝ) * (qPoint a D : ℝ) ^ i| := by
        rw [hNr, abs_mul, abs_of_nonneg (by positivity)]
    _ ≤ (D : ℝ) ^ ℓ * (C * (1 / (1 - (qPoint a D : ℝ)))) :=
        mul_le_mul_of_nonneg_left
          (habs.trans (mul_le_mul_of_nonneg_left hgeom (by linarith))) (by positivity)
    _ = C * (D : ℝ) ^ ℓ / (1 - (qPoint a D : ℝ)) := by ring

end Collatz.L757
