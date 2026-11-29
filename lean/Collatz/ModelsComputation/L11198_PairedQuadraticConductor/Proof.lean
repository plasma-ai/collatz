/-
Collatz/ModelsComputation/L11198_PairedQuadraticConductor/Proof.lean -- proof of
claim L11198.

Wiki claim: wiki/theory/models_computation/L11198_paired_quadratic_conductor (see
Statement.lean for the statement transcription; the card's _proof.md page carries the
prose proof this module renders).

Proof route:

* Thue decimation: `epsilon_(2k) = epsilon_k`, `epsilon_(2k+1) = 1 - epsilon_k`, hence
  `E_(2k) = k + epsilon_k`, `E_(2k+1) = k + 1` and the exponent laws of `C(2k)`,
  `C(2k+1)` (`thue_two_mul`, `bigE_even`, `bigE_odd`, `triC_two_mul`); substitution in
  the complete deposits gives both closed forms of `g_k`, `b_k` and the second-order
  recurrence of `b` (`gP_eq`, `bP_eq`, `bP_rec`).
* Exact local valuations: the even half dominates `g_k` at 2 and the odd half at 3, so
  `v2(g_k) = 87k + epsilon_k` and `v3(g_k) = -85k - 46` (`v2_gP`, `v3_gP`), reusing the
  deposit valuations of L11178.
* Binary kernel and tail: the reversing assignment is the unique minimum of every
  2-adic minor (`cost2P_monge`, `det2P_minor`); Cramer vectors on the leftmost `n`
  columns span the kernel with 2-integral coordinates (`decompP`), the pairing of the
  2-adic source (`hasSum_pair`, `LamQP_hasSum`) reindexes the tail of `S U' - V'`, whose
  unique minimum is at `t = n` (`v2_LamP_gamma`, `nuZP_eq`); this gives the bound `nu'`,
  the odd criterion, the odd coordinate ideal and the rank of `Gamma'`
  (`lam_partP`, `coord_ideal`, `finrank_kerG`).
* Ternary kernel: the aligned assignment is the unique minimum of every 3-adic minor
  (`cost3P_monge`, `det3P_minor`); Cramer vectors on the rightmost `n` columns have
  corrections of valuation at least `85 (k - j)` (`v3_M3P_ge`, `decomp3P`), while the
  last deposit of `H_(2(J+j))` gives `v3(W'_j H) = -32 C(J) - 53 (J+j-1) - 46`
  (`v3_WHP`, `etaP_bounds`), so `v3(V') >= -D3' + 7` on `Gamma'` (`v3_VP_ker`).
* Image: `27 U' xi + 35 U' + c V' = -c Lambda'` (`xi_idP`) gives the 2-adic bounds;
  the extremal directions at 2 and 3 (`elems2P`, `elems3P`) give the exact common
  denominator `2^D2' 3^D3'` (`denom_leastP`) and the rank two of the image
  (`rank_twoP`); the claim assembles these (`claim`).
-/
import Collatz.ModelsComputation.L11198_PairedQuadraticConductor.Statement
import Collatz.ModelsComputation.L11178_QuadraticSourceOddConductor.Proof
import Mathlib

namespace Collatz.L11198

open Finset Collatz.L11178

theorem thue_two_mul (k : ℕ) : thueTape (2 * k) = thueTape k := by
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · simp
  · unfold thueTape
    rw [Nat.digits_def' (by norm_num) (by omega)]
    simp [Nat.mul_mod_right]

theorem thue_two_mul_add_one (k : ℕ) : thueTape (2 * k + 1) = !thueTape k := by
  unfold thueTape
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have h1 : (2 * k + 1) % 2 = 1 := by omega
  have h2 : (2 * k + 1) / 2 = k := by omega
  rw [h1, h2, List.sum_cons]
  by_cases h : (Nat.digits 2 k).sum % 2 = 1
  · simp [h]; omega
  · have : (Nat.digits 2 k).sum % 2 = 0 := by omega
    simp [this]; omega

theorem bit_two_mul (k : ℕ) : bit thueTape (2 * k) = bit thueTape k := by
  unfold bit; rw [thue_two_mul]

theorem bit_two_mul_add_one (k : ℕ) : bit thueTape (2 * k + 1) + bit thueTape k = 1 := by
  unfold bit; rw [thue_two_mul_add_one]; cases thueTape k <;> simp

theorem bigE_odd (k : ℕ) : bigE thueTape (2 * k + 1) = k + 1 := by
  induction k with
  | zero =>
    have h := bit_two_mul_add_one 0
    rw [bigE_succ]
    have : bigE thueTape 0 = bit thueTape 0 := by simp [bigE]
    simp at h ⊢
    omega
  | succ k ih =>
    have h1 := bit_two_mul_add_one (k + 1)
    have h2 := bit_two_mul (k + 1)
    have e1 : 2 * (k + 1) + 1 = 2 * k + 2 + 1 := by ring
    have e2 : 2 * (k + 1) = 2 * k + 2 := by ring
    rw [e1] at h1
    rw [e2] at h2
    rw [e1, bigE_succ, bigE_succ, ih]
    have e3 : bit thueTape (2 * k + 1 + 1) = bit thueTape (2 * k + 2) := rfl
    omega

theorem bigE_even (k : ℕ) : bigE thueTape (2 * k) = k + bit thueTape k := by
  rcases k with _ | k
  · simp [bigE]
  · have h2 := bit_two_mul (k + 1)
    rw [show 2 * (k + 1) = (2 * k + 1) + 1 by ring, bigE_succ, bigE_odd, ← show 2 * (k + 1) = (2 * k + 1) + 1 by ring, h2]

theorem triC_two_mul (k : ℕ) : triC (2 * k) = 4 * triC k + k := by
  have h := triC_add k k
  rcases k with _ | m
  · simp [triC]
  · have h2 := two_mul_triC (m + 1)
    have : (m + 1) * (m + 1) = 2 * triC (m + 1) + (m + 1) := by
      rw [h2]; simp; ring
    rw [show 2 * (m + 1) = (m + 1) + (m + 1) by ring, h]
    omega

theorem triC_two_mul_add_one (k : ℕ) : triC (2 * k + 1) = 4 * triC k + 3 * k := by
  have h := triC_add (2 * k) 1
  rw [triC_two_mul] at h
  have : triC 1 = 0 := rfl
  omega

theorem fk_even_eq (k : ℕ) : fk thueTape (2 * k) =
    Qp ^ triC k * ((2 / 3 : ℚ) ^ bit thueTape k *
      (c0 * (rR * qR * z0 ^ 2) ^ k + c1 * (rR * qR * z1 ^ 2) ^ k)) := by
  simp only [fk, hk, bigE_even, triC_two_mul, Qp, rR]
  ring

theorem fk_odd_eq (k : ℕ) : fk thueTape (2 * k + 1) =
    Qp ^ triC k * (rR * (c0 * z0 * (qR ^ 2 * (rR * qR * z0 ^ 2)) ^ k +
      c1 * z1 * (qR ^ 2 * (rR * qR * z1 ^ 2)) ^ k)) := by
  simp only [fk, hk, bigE_odd, triC_two_mul_add_one, Qp, rR]
  ring

theorem Qp_pow_ne_zero (k : ℕ) : Qp ^ k ≠ 0 := by
  unfold Qp qR; positivity

theorem gP_eq (k : ℕ) : gP k =
    ∑ i : Fin 2, cv i * ((5 + zetaP k) * alphaP i ^ k / 6 + rR * zv i * betaP i ^ k) := by
  have hz : (2 / 3 : ℚ) ^ bit thueTape k = (5 + zetaP k) / 6 := by
    unfold zetaP bit
    cases thueTape k <;> norm_num
  unfold gP
  rw [fk_even_eq, fk_odd_eq, ← mul_add, mul_div_cancel_left₀ _ (Qp_pow_ne_zero (triC k)), hz]
  simp only [Fin.sum_univ_two, cv, zv, alphaP, betaP, Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

theorem bP_eq (k : ℕ) : bP k = ∑ i : Fin 2, cv i * (rR * zv i * betaP i ^ k) := by
  unfold bP
  rw [fk_odd_eq, mul_div_cancel_left₀ _ (Qp_pow_ne_zero (triC k))]
  simp only [Fin.sum_univ_two, cv, zv, alphaP, betaP, Matrix.cons_val_zero, Matrix.cons_val_one]
  ring

theorem bP_rec (k : ℕ) : bP (k + 2) = (betaP 0 + betaP 1) * bP (k + 1) - betaP 0 * betaP 1 * bP k := by
  simp only [bP_eq, Fin.sum_univ_two]
  ring

theorem vq_add_eq_left (p : ℕ) [Fact p.Prime] {x y : ℚ} (h : vq p x < vq p y) :
    vq p (x + y) = vq p x := by
  rw [AddValuation.map_add_eq_of_lt_left _ h]

theorem vq2_qR_pow (n : ℕ) : vq 2 (qR ^ n) = (((10 * n : ℕ) : ℤ) : WithTop ℤ) := by
  rw [vq_apply, Rat.cast_pow, AddValuation.map_pow, v2_q]
  rw [show (10 : WithTop ℤ) = ((10 : ℤ) : WithTop ℤ) from rfl, nsmul_coe]
  congr 1; push_cast; ring

theorem vq3_qR_pow (n : ℕ) : vq 3 (qR ^ n) = ((-((8 * n : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  rw [vq_apply, Rat.cast_pow, AddValuation.map_pow, v3_q]
  rw [show (-8 : WithTop ℤ) = ((-8 : ℤ) : WithTop ℤ) from rfl, nsmul_coe]
  congr 1; push_cast; ring

theorem Qp_eq_pow : Qp = qR ^ 4 := rfl

theorem vq2_Qp_pow (n : ℕ) : vq 2 (Qp ^ n) = (((40 * n : ℕ) : ℤ) : WithTop ℤ) := by
  rw [Qp_eq_pow, ← pow_mul, vq2_qR_pow]
  congr 2; ring

theorem vq3_Qp_pow (n : ℕ) : vq 3 (Qp ^ n) = ((-((32 * n : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  rw [Qp_eq_pow, ← pow_mul, vq3_qR_pow]
  congr 2; push_cast; ring

theorem vq2_fk (m : ℕ) : vq 2 (fk thueTape m) =
    (((10 * triC m + 38 * m + bigE thueTape m : ℕ) : ℤ) : WithTop ℤ) := by
  have h := v2_entry thueTape (triC m) m
  rw [vq_apply]
  exact h

theorem vq3_fk (m : ℕ) : vq 3 (fk thueTape m) =
    ((-((8 * triC m + 30 * m + bigE thueTape m + 15 : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  have h := v3_entry thueTape (triC m) m
  rw [vq_apply]
  exact h

theorem vq2_f_even (k : ℕ) : vq 2 (fk thueTape (2 * k)) =
    (((40 * triC k + 87 * k + bit thueTape k : ℕ) : ℤ) : WithTop ℤ) := by
  rw [vq2_fk, triC_two_mul, bigE_even]
  congr 2; ring

theorem vq2_f_odd (k : ℕ) : vq 2 (fk thueTape (2 * k + 1)) =
    (((40 * triC k + 107 * k + 39 : ℕ) : ℤ) : WithTop ℤ) := by
  rw [vq2_fk, triC_two_mul_add_one, bigE_odd]
  congr 2; ring

theorem vq3_f_even (k : ℕ) : vq 3 (fk thueTape (2 * k)) =
    ((-((32 * triC k + 69 * k + bit thueTape k + 15 : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  rw [vq3_fk, triC_two_mul, bigE_even]
  congr 2; push_cast; ring

theorem vq3_f_odd (k : ℕ) : vq 3 (fk thueTape (2 * k + 1)) =
    ((-((32 * triC k + 85 * k + 46 : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  rw [vq3_fk, triC_two_mul_add_one, bigE_odd]
  congr 2; push_cast; ring

theorem v2_gP (k : ℕ) : vq 2 (gP k) = (((87 * k + bit thueTape k : ℕ) : ℤ) : WithTop ℤ) := by
  have hb := bit_le_one thueTape k
  have hlt : vq 2 (fk thueTape (2 * k)) < vq 2 (fk thueTape (2 * k + 1)) := by
    rw [vq2_f_even, vq2_f_odd]
    exact_mod_cast (by omega : ((40 * triC k + 87 * k + bit thueTape k : ℕ) : ℤ) <
      ((40 * triC k + 107 * k + 39 : ℕ) : ℤ))
  unfold gP
  rw [div_eq_mul_inv, AddValuation.map_mul, vq_add_eq_left 2 hlt, vq2_f_even, vq_apply,
    Rat.cast_inv, AddValuation.map_inv, ← vq_apply, vq2_Qp_pow]
  rw [← WithTop.LinearOrderedAddCommGroup.coe_neg, ← WithTop.coe_add]
  congr 1; push_cast; ring

theorem v3_gP (k : ℕ) : vq 3 (gP k) = ((-((85 * k + 46 : ℕ) : ℤ) : ℤ) : WithTop ℤ) := by
  have hb := bit_le_one thueTape k
  have hlt : vq 3 (fk thueTape (2 * k + 1)) < vq 3 (fk thueTape (2 * k)) := by
    rw [vq3_f_even, vq3_f_odd]
    exact_mod_cast (by omega : -((32 * triC k + 85 * k + 46 : ℕ) : ℤ) <
      -((32 * triC k + 69 * k + bit thueTape k + 15 : ℕ) : ℤ))
  unfold gP
  rw [div_eq_mul_inv, AddValuation.map_mul, add_comm (fk thueTape (2 * k)), vq_add_eq_left 3 hlt, vq3_f_odd, vq_apply,
    Rat.cast_inv, AddValuation.map_inv, ← vq_apply, vq3_Qp_pow]
  rw [← WithTop.LinearOrderedAddCommGroup.coe_neg, ← WithTop.coe_add]
  congr 1; push_cast; ring

/-- The 2-adic cost of the entry in row value `a`, column value `b`. -/
def cost2P (J a b : ℕ) : ℤ := 40 * a * b + 87 * (J + a + b) + bit thueTape (J + a + b)

theorem cost2P_monge (J a a' b b' : ℕ) (ha : a < a') (hb : b < b') :
    cost2P J a b' + cost2P J a' b < cost2P J a b + cost2P J a' b' := by
  obtain ⟨u, rfl⟩ : ∃ u, a' = a + u + 1 := ⟨a' - a - 1, by omega⟩
  obtain ⟨v, rfl⟩ : ∃ v, b' = b + v + 1 := ⟨b' - b - 1, by omega⟩
  have h1 := bit_le_one thueTape (J + a + (b + v + 1))
  have h2 := bit_le_one thueTape (J + (a + u + 1) + b)
  have h3 := bit_le_one thueTape (J + a + b)
  have h4 := bit_le_one thueTape (J + (a + u + 1) + (b + v + 1))
  have hp : (1 : ℤ) ≤ ((u : ℤ) + 1) * ((v : ℤ) + 1) := by
    have : (0 : ℤ) ≤ u := by positivity
    have : (0 : ℤ) ≤ v := by positivity
    nlinarith
  unfold cost2P
  push_cast
  have h1' : (bit thueTape (J + a + (b + v + 1)) : ℤ) ≤ 1 := by exact_mod_cast h1
  have h2' : (bit thueTape (J + (a + u + 1) + b) : ℤ) ≤ 1 := by exact_mod_cast h2
  have h3' : (0 : ℤ) ≤ bit thueTape (J + a + b) := by positivity
  have h4' : (0 : ℤ) ≤ bit thueTape (J + (a + u + 1) + (b + v + 1)) := by positivity
  nlinarith

theorem cost2P_step (J a k : ℕ) :
    cost2P J a (k + 1) - cost2P J a k =
      40 * (a : ℤ) + 87 + (bit thueTape (J + a + (k + 1)) : ℤ) - bit thueTape (J + a + k) := by
  unfold cost2P
  push_cast
  ring

theorem cost2P_mono (J a b b' : ℕ) (h : b ≤ b') : cost2P J a b + 86 * ((b' : ℤ) - b) ≤ cost2P J a b' := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le h
  rcases Nat.eq_zero_or_pos u with rfl | hu
  · simp [cost2P]
  have h1 := bit_le_one thueTape (J + a + b)
  have h2 : (0 : ℤ) ≤ bit thueTape (J + a + (b + u)) := by positivity
  have h1' : (bit thueTape (J + a + b) : ℤ) ≤ 1 := by exact_mod_cast h1
  unfold cost2P
  push_cast
  have : (0 : ℤ) ≤ (a : ℤ) * u := by positivity
  have : (1 : ℤ) ≤ u := by exact_mod_cast hu
  nlinarith

theorem v2_entryP (a k : ℕ) :
    vv 2 ((Qp ^ a * gP k : ℚ) : ℚ_[2]) = (((40 * a + 87 * k + bit thueTape k : ℕ) : ℤ) : WithTop ℤ) := by
  rw [← vq_apply, AddValuation.map_mul, vq2_Qp_pow, v2_gP, ← WithTop.coe_add]
  congr 1; push_cast; ring

theorem v2_entry_costP (J a b : ℕ) :
    vv 2 ((Qp ^ (a * b) * gP (J + a + b) : ℚ) : ℚ_[2]) = ((cost2P J a b : ℤ) : WithTop ℤ) := by
  rw [v2_entryP]
  congr 1
  unfold cost2P
  push_cast; ring

/-- Determinant of a 2-adic minor with increasing row values `r` and column values `s`. -/
theorem det2P_minor (J : ℕ) {m : ℕ} (r s : Fin m → ℕ)
    (hr : StrictMono r) (hs : StrictMono s) :
    vv 2 ((Matrix.of fun i j : Fin m => ((Qp ^ (r i * s j) * gP (J + r i + s j) : ℚ) : ℚ_[2])).det)
      = ((∑ i, cost2P J (r i) (s (Fin.revPerm i)) : ℤ) : WithTop ℤ) := by
  apply det_val (vv 2) _ (fun i j => cost2P J (r i) (s j))
  · intro i j
    exact v2_entry_costP J (r i) (s j)
  · intro σ hσ
    exact rev_unique_min (fun i j => cost2P J (r i) (s j))
      (fun i i' j j' hi hj => cost2P_monge J _ _ _ _ (hr hi) (hs hj)) σ hσ

/-- The entry `A_(t,j)` as a function of natural-number indices. -/
def AP (J t j : ℕ) : ℚ := Qp ^ (t * j) * gP (J + t + j)

/-- The `(n+1) x (n+1)` determinant on rows `(0..n-1, t)`, columns `(0..n-1, j)`. -/
def DP (J n t j : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin (n + 1) => AP J (rowSeq n t a) (rowSeq n j b)).det

/-- The `n x n` determinant `det B`. -/
def BP (J n : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin n => AP J a b).det

theorem v2_DP (J n t j : ℕ) (ht : n ≤ t) (hj : n ≤ j) :
    vv 2 ((DP J n t j : ℚ) : ℚ_[2]) =
      ((∑ a : Fin (n + 1), cost2P J (rowSeq n t a) (rowSeq n j (Fin.revPerm a)) : ℤ) : WithTop ℤ) := by
  have := det2P_minor J (rowSeq n t) (rowSeq n j) (rowSeq_strictMono ht) (rowSeq_strictMono hj)
  rw [← this, DP, cast_det_padic]
  rfl

theorem v2_BP (J n : ℕ) :
    vv 2 ((BP J n : ℚ) : ℚ_[2]) =
      ((∑ a : Fin n, cost2P J a (Fin.revPerm a) : ℤ) : WithTop ℤ) := by
  have := det2P_minor J (fun a : Fin n => (a : ℕ)) (fun a : Fin n => (a : ℕ))
    (fun a b h => h) (fun a b h => h)
  rw [← this, BP, cast_det_padic]
  rfl

theorem pair_eq (k : ℕ) : fk thueTape (2 * k) + fk thueTape (2 * k + 1) = Qp ^ triC k * gP k := by
  unfold gP
  rw [mul_div_cancel₀ _ (Qp_pow_ne_zero (triC k))]

theorem Hj_pair (N : ℕ) : Hj thueTape (2 * N) =
    ∑ k ∈ Finset.range N, (fk thueTape (2 * k) + fk thueTape (2 * k + 1)) := by
  induction N with
  | zero => simp [Hj]
  | succ N ih =>
    rw [Finset.sum_range_succ, ← ih, show 2 * (N + 1) = 2 * N + 1 + 1 by ring]
    unfold Hj
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    ring

theorem hasSum_pair : HasSum (fun m : ℕ => (((Qp ^ triC m * gP m : ℚ)) : ℚ_[2])) (Ssrc thueTape) := by
  have hf := summable_fq thueTape
  have he : Summable (fun m : ℕ => ((fk thueTape (2 * m) : ℚ) : ℚ_[2])) :=
    hf.comp_injective (i := fun m : ℕ => 2 * m) (fun a b h => by simpa using h)
  have ho : Summable (fun m : ℕ => ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2])) :=
    hf.comp_injective (i := fun m : ℕ => 2 * m + 1) (fun a b h => by simpa using h)
  have h1 : HasSum (fun k : ℕ => ((fk thueTape k : ℚ) : ℚ_[2]))
      ((∑' m, ((fk thueTape (2 * m) : ℚ) : ℚ_[2])) +
        ∑' m, ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2])) :=
    HasSum.even_add_odd he.hasSum ho.hasSum
  have h2 : HasSum (fun m : ℕ => ((fk thueTape (2 * m) : ℚ) : ℚ_[2]) +
      ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2]))
      ((∑' m, ((fk thueTape (2 * m) : ℚ) : ℚ_[2])) +
        ∑' m, ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2])) := he.hasSum.add ho.hasSum
  have h3 : Ssrc thueTape = (∑' m, ((fk thueTape (2 * m) : ℚ) : ℚ_[2])) +
      ∑' m, ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2]) := h1.tsum_eq
  have h4 : (fun m : ℕ => (((Qp ^ triC m * gP m : ℚ)) : ℚ_[2])) =
      fun m : ℕ => ((fk thueTape (2 * m) : ℚ) : ℚ_[2]) +
        ((fk thueTape (2 * m + 1) : ℚ) : ℚ_[2]) := by
    funext m
    rw [← pair_eq, Rat.cast_add]
  rw [h4, h3]
  exact h2

theorem W_mul_g (J i m : ℕ) :
    WP J i * (Qp ^ triC (J + i + m) * gP (J + i + m)) = Qp ^ triC (J + m) * AP J m i := by
  have hq : (Qp : ℚ) ≠ 0 := by have := Qp_pow_ne_zero 1; simpa using this
  have e : triC (J + i + m) = (triC i + J * i) + (triC (J + m) + m * i) := by
    have := triC_add i (J + m)
    rw [show J + i + m = i + (J + m) by ring, this]
    ring
  unfold WP Lj AP
  rw [e, pow_add, pow_add, show J + i + m = J + m + i by ring, pow_add Qp (triC (J + m)) (m * i)]
  field_simp
  ring

/-- `U'` of a rational coefficient vector. -/
def UQP (J d : ℕ) (l : ℕ → ℚ) : ℚ := ∑ i ∈ Finset.range (d + 1), WP J i * l i

/-- `V'` of a rational coefficient vector. -/
def VQP (J d : ℕ) (l : ℕ → ℚ) : ℚ :=
  ∑ i ∈ Finset.range (d + 1), WP J i * l i * Hj thueTape (2 * (J + i))

/-- `Lambda' = S U' - V'` of a rational coefficient vector. -/
noncomputable def LamQP (J d : ℕ) (l : ℕ → ℚ) : ℚ_[2] :=
  Ssrc thueTape * ((UQP J d l : ℚ) : ℚ_[2]) - ((VQP J d l : ℚ) : ℚ_[2])

theorem LamQP_hasSum (J d : ℕ) (l : ℕ → ℚ) :
    HasSum (fun m : ℕ => ((Qp ^ triC (J + m) *
      ∑ i ∈ Finset.range (d + 1), AP J m i * l i : ℚ) : ℚ_[2])) (LamQP J d l) := by
  have hf := hasSum_pair
  have hi : ∀ i ∈ Finset.range (d + 1),
      HasSum (fun m : ℕ => ((l i * (Qp ^ triC (J + m) * AP J m i) : ℚ) : ℚ_[2]))
        (((WP J i * l i : ℚ) : ℚ_[2]) *
          (Ssrc thueTape - ((Hj thueTape (2 * (J + i)) : ℚ) : ℚ_[2]))) := by
    intro i _
    have h1 := ((hasSum_nat_add_iff' (J + i)).2 hf).mul_left (((WP J i * l i : ℚ) : ℚ_[2]))
    have e : ((Hj thueTape (2 * (J + i)) : ℚ) : ℚ_[2]) =
        ∑ k ∈ Finset.range (J + i), (((Qp ^ triC k * gP k : ℚ)) : ℚ_[2]) := by
      rw [Hj_pair, Rat.cast_sum]
      exact Finset.sum_congr rfl fun k _ => by rw [pair_eq]
    rw [e]
    convert h1 using 2 with m
    · rw [← W_mul_g J i m, show m + (J + i) = J + i + m by ring]
      push_cast
      ring
  have h2 := hasSum_sum hi
  convert h2 using 1
  · funext m
    push_cast
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  · unfold LamQP UQP VQP
    push_cast
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => by ring

theorem cost2P_mono0 (J a b b' : ℕ) (h : b ≤ b') : cost2P J a b ≤ cost2P J a b' := by
  have := cost2P_mono J a b b' h
  have h2 : (b : ℤ) ≤ b' := by exact_mod_cast h
  linarith

/-- The `n x n` minor with columns `(0..n-1, j)` minus column `c`. -/
def McP (J n j : ℕ) (c : Fin (n + 1)) : ℚ :=
  (Matrix.of fun a b : Fin n => AP J (a : ℕ) (rowSeq n j (c.succAbove b))).det

theorem McP_last (J n j : ℕ) : McP J n j (Fin.last n) = BP J n := by
  unfold McP BP
  congr 1
  ext a b
  simp [rowSeq, Fin.succAbove_last]

/-- The kernel vector attached to the free column `j`. -/
def kapP (J n j : ℕ) (i : ℕ) : ℚ :=
  if h : i < n then (-1) ^ (n + i) * McP J n j ⟨i, by omega⟩
  else if i = j then BP J n else 0

theorem DP_submatrix (J n t j : ℕ) (c : Fin (n + 1)) :
    (Matrix.of fun a b : Fin (n + 1) => AP J (rowSeq n t a) (rowSeq n j b)).submatrix
      (Fin.last n).succAbove c.succAbove =
    Matrix.of fun a b : Fin n => AP J (a : ℕ) (rowSeq n j (c.succAbove b)) := by
  ext a b
  simp [rowSeq, Fin.succAbove_last]

theorem kapP_rowdot (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) :
    ∑ i ∈ Finset.range (d + 1), AP J t i * kapP J n j i = DP J n t j := by
  have h1 : DP J n t j = ∑ c : Fin (n + 1), (-1) ^ (n + (c : ℕ)) *
      AP J t (rowSeq n j c) * McP J n j c := by
    unfold DP
    rw [Matrix.det_succ_row _ (Fin.last n)]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [DP_submatrix]
    simp only [Fin.val_last, Matrix.of_apply, rowSeq, lt_irrefl, if_false, McP]
  rw [h1, Fin.sum_univ_castSucc]
  have hsub : (∑ i ∈ Finset.range (d + 1), AP J t i * kapP J n j i) =
      ∑ i ∈ insert j (Finset.range n), AP J t i * kapP J n j i := by
    symm
    apply Finset.sum_subset
    · intro i hi
      simp only [Finset.mem_insert, Finset.mem_range] at hi ⊢
      omega
    · intro i hi hni
      simp only [Finset.mem_insert, Finset.mem_range, not_or, not_lt] at hni
      simp [kapP, show ¬ i < n by omega, hni.1]
  rw [hsub, Finset.sum_insert (by simp; omega), Finset.sum_range]
  have hk1 : kapP J n j j = BP J n := by simp [kapP, show ¬ j < n by omega]
  have hj1 : rowSeq n j (Fin.last n) = j := by simp [rowSeq]
  rw [hk1, hj1, McP_last, Fin.val_last, add_comm]
  congr 1
  · refine Finset.sum_congr rfl fun i _ => ?_
    have : rowSeq n j (Fin.castSucc i) = (i : ℕ) := by simp [rowSeq]
    rw [this]
    simp only [kapP, i.2, dif_pos, Fin.val_castSucc]
    have e : (⟨(i : ℕ), Nat.lt_succ_of_lt i.2⟩ : Fin (n + 1)) = i.castSucc := rfl
    rw [e]
    ring
  · rw [show n + n = 2 * n by ring, pow_mul]
    simp

theorem DP_zero (J n t j : ℕ) (ht : t < n) : DP J n t j = 0 := by
  unfold DP
  apply Matrix.det_zero_of_row_eq (i := ⟨t, by omega⟩) (j := Fin.last n)
  · intro h
    have := congrArg Fin.val h
    simp at this
    omega
  · ext b
    simp [rowSeq, ht]

theorem kapP_mem (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) (ht : t < n) :
    ∑ i ∈ Finset.range (d + 1), AP J t i * kapP J n j i = 0 := by
  rw [kapP_rowdot J n d j t hnj hjd, DP_zero J n t j ht]


/-- `gamma_n = v2 (det B)`, as a sum of costs. -/
def gamP (J n : ℕ) : ℤ := ∑ a : Fin n, cost2P J a (Fin.revPerm a)

theorem v2_McP_ge (J n j : ℕ) (hnj : n ≤ j) (c : Fin (n + 1)) :
    ((gamP J n : ℤ) : WithTop ℤ) ≤ vv 2 ((McP J n j c : ℚ) : ℚ_[2]) := by
  have hs : StrictMono (fun b : Fin n => rowSeq n j (c.succAbove b)) :=
    (rowSeq_strictMono hnj).comp (Fin.strictMono_succAbove c)
  have := det2P_minor J (fun a : Fin n => (a : ℕ)) (fun b : Fin n => rowSeq n j (c.succAbove b))
    (fun a b h => h) hs
  have e : vv 2 ((McP J n j c : ℚ) : ℚ_[2]) =
      ((∑ a : Fin n, cost2P J a (rowSeq n j (c.succAbove (Fin.revPerm a))) : ℤ) : WithTop ℤ) := by
    rw [← this, McP, cast_det_padic]
    rfl
  rw [e]
  refine WithTop.coe_le_coe.2 (Finset.sum_le_sum fun a _ => ?_)
  exact cost2P_mono0 J a _ _ (le_apply_of_strictMono_fin _ hs _)

/-- The part of `v2 (D_(t,j))` not depending on `t`. -/
def KjP (J n j : ℕ) : ℤ :=
  ∑ a : Fin n, cost2P J a (rowSeq n j (Fin.rev (Fin.castSucc a)))

theorem sumDP (J n t j : ℕ) (hn : 1 ≤ n) :
    ∑ a : Fin (n + 1), cost2P J (rowSeq n t a) (rowSeq n j (Fin.revPerm a)) =
      KjP J n j + cost2P J t 0 := by
  rw [Fin.sum_univ_castSucc]
  congr 1
  · refine Finset.sum_congr rfl fun a _ => ?_
    have : rowSeq n t (Fin.castSucc a) = (a : ℕ) := by simp [rowSeq]
    rw [this]; rfl
  · have h1 : rowSeq n t (Fin.last n) = t := by simp [rowSeq]
    have h2 : rowSeq n j (Fin.revPerm (Fin.last n)) = 0 := by simp [rowSeq]; omega
    rw [h1, h2]


theorem KjP_sub (J n j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) :
    KjP J n j - KjP J n n = cost2P J 0 j - cost2P J 0 n := by
  unfold KjP
  rw [← Finset.sum_sub_distrib]
  have : ∀ a : Fin n, cost2P J a (rowSeq n j (Fin.rev (Fin.castSucc a))) -
      cost2P J a (rowSeq n n (Fin.rev (Fin.castSucc a))) =
      if (a : ℕ) = 0 then cost2P J 0 j - cost2P J 0 n else 0 := by
    intro a
    by_cases ha : (a : ℕ) = 0
    · have h1 : rowSeq n j (Fin.rev (Fin.castSucc a)) = j := by
        simp [rowSeq, Fin.val_rev, ha]
      have h2 : rowSeq n n (Fin.rev (Fin.castSucc a)) = n := by
        simp [rowSeq, Fin.val_rev, ha]
      rw [h1, h2, ha]; simp [ha]
    · have h1 : rowSeq n j (Fin.rev (Fin.castSucc a)) = rowSeq n n (Fin.rev (Fin.castSucc a)) := by
        have : (Fin.rev (Fin.castSucc a) : ℕ) < n := by simp [Fin.val_rev]; omega
        unfold rowSeq
        rw [if_pos this, if_pos this]
      rw [h1]; simp [ha]
  rw [Finset.sum_congr rfl fun a _ => this a]
  rw [Finset.sum_ite]
  have : (Finset.univ.filter fun a : Fin n => (a : ℕ) = 0).card = 1 := by
    rw [Finset.card_eq_one]
    exact ⟨⟨0, by omega⟩, by ext a; simp [Fin.ext_iff]⟩
  simp [this]

theorem UQP_lin (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    UQP J d (fun i => ∑ j ∈ s, c j * f j i) = ∑ j ∈ s, c j * UQP J d (f j) := by
  unfold UQP
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

theorem VQP_lin (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    VQP J d (fun i => ∑ j ∈ s, c j * f j i) = ∑ j ∈ s, c j * VQP J d (f j) := by
  unfold VQP
  simp only [Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

theorem LamQP_lin (J d : ℕ) (s : Finset ℕ) (c : ℕ → ℚ) (f : ℕ → ℕ → ℚ) :
    LamQP J d (fun i => ∑ j ∈ s, c j * f j i) =
      ∑ j ∈ s, ((c j : ℚ) : ℚ_[2]) * LamQP J d (f j) := by
  unfold LamQP
  rw [UQP_lin, VQP_lin]
  push_cast
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem LamQP_congr (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) :
    LamQP J d l = LamQP J d l' := by
  have h1 : UQP J d l = UQP J d l' :=
    Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]
  have h2 : VQP J d l = VQP J d l' :=
    Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]
  unfold LamQP; rw [h1, h2]

theorem BP_ne_zero (J n : ℕ) : (BP J n : ℚ) ≠ 0 := by
  intro h
  have := v2_BP J n
  rw [h] at this
  simp only [Rat.cast_zero, (vv 2).map_zero] at this
  exact WithTop.top_ne_coe this

/-- The normalized kernel vector `g^(j) = kap_j / det B`. -/
def gvP (J n j i : ℕ) : ℚ := kapP J n j i / BP J n

theorem decompP (J n d : ℕ) (hd : n + 1 ≤ d) (l : ℕ → ℚ)
    (hker : ∀ t < n, ∑ i ∈ Finset.range (d + 1), AP J t i * l i = 0) :
    ∀ i ≤ d, l i = ∑ j ∈ Finset.Ico n (d + 1), l j * gvP J n j i := by
  have hB := BP_ne_zero J n
  set r : ℕ → ℚ := fun i => l i - ∑ j ∈ Finset.Ico n (d + 1), l j * gvP J n j i with hr
  have hr1 : ∀ i, n ≤ i → i ≤ d → r i = 0 := by
    intro i hi1 hi2
    simp only [hr, gvP, kapP]
    rw [Finset.sum_eq_single i]
    · simp [show ¬ i < n by omega]; field_simp; ring
    · intro j hj hji
      simp [show ¬ i < n by omega, hji.symm]
    · intro h; simp at h; omega
    all_goals try simp
  have hr2 : ∀ t < n, ∑ i ∈ Finset.range n, AP J t i * r i = 0 := by
    intro t ht
    have h1 : ∑ i ∈ Finset.range n, AP J t i * r i =
        ∑ i ∈ Finset.range (d + 1), AP J t i * r i := by
      apply Finset.sum_subset
      · intro i hi; simp at hi ⊢; omega
      · intro i hi hni
        simp at hi hni
        rw [hr1 i hni (by omega)]; simp
    rw [h1]
    have h2 : ∑ i ∈ Finset.range (d + 1), AP J t i * r i =
        ∑ i ∈ Finset.range (d + 1), AP J t i * l i -
        ∑ j ∈ Finset.Ico n (d + 1), l j / BP J n *
          ∑ i ∈ Finset.range (d + 1), AP J t i * kapP J n j i := by
      simp only [hr, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by
        simp only [gvP]; ring
    rw [h2, hker t ht]
    rw [Finset.sum_eq_zero]
    · simp
    · intro j hj
      simp at hj
      rw [kapP_mem J n d j t hj.1 (by omega) ht]; simp
  have hr3 : ∀ i < n, r i = 0 := by
    have hdet : (Matrix.of fun a b : Fin n => AP J a b).det ≠ 0 := hB
    have := Matrix.eq_zero_of_mulVec_eq_zero hdet
      (v := fun i : Fin n => r i) (by
        ext a
        simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
        rw [← Finset.sum_range (fun i => AP J (a : ℕ) i * r i)]
        exact hr2 a a.2)
    intro i hi
    exact congrFun this ⟨i, hi⟩
  intro i hi
  have : r i = 0 := by
    by_cases h : i < n
    · exact hr3 i h
    · exact hr1 i (by omega) hi
  simpa [hr, sub_eq_zero] using this

theorem v2_termP (J n m j : ℕ) (hn : 1 ≤ n) (hm : n ≤ m) (hj : n ≤ j) :
    vv 2 ((Qp ^ triC (J + m) * DP J n m j : ℚ) : ℚ_[2]) =
      ((40 * (triC (J + m) : ℤ) + KjP J n j + cost2P J m 0 : ℤ) : WithTop ℤ) := by
  have hD : vq 2 (DP J n m j) = ((KjP J n j + cost2P J m 0 : ℤ) : WithTop ℤ) := by
    have := v2_DP J n m j hm hj
    rw [sumDP J n m j hn] at this
    exact this
  rw [← vq_apply, AddValuation.map_mul, vq2_Qp_pow, hD, ← WithTop.coe_add]
  congr 1; push_cast; ring

theorem v2_LamP_kap (J n d j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) (hjd : j ≤ d) :
    vv 2 (LamQP J d (kapP J n j)) =
      ((40 * (triC (J + n) : ℤ) + KjP J n j + cost2P J n 0 : ℤ) : WithTop ℤ) := by
  have hs := LamQP_hasSum J d (kapP J n j)
  simp only [fun m => kapP_rowdot J n d j m hnj hjd] at hs
  have h0 : ∀ i ∈ Finset.range n,
      ((Qp ^ triC (J + i) * DP J n i j : ℚ) : ℚ_[2]) = 0 := by
    intro i hi
    rw [DP_zero J n i j (Finset.mem_range.1 hi)]; simp
  have h1 := (hasSum_nat_add_iff' n).2 hs
  rw [Finset.sum_eq_zero h0, sub_zero] at h1
  apply vv_hasSum_eq_first _ _ h1
  · simpa using v2_termP J n (0 + n) j hn (by omega) hnj
  · intro k
    rw [v2_termP J n (k + 1 + n) j hn (by omega) hnj]
    refine WithTop.coe_le_coe.2 ?_
    have e1 := triC_mono (J + n) (J + (k + 1 + n)) (by omega)
    have h1 := bit_le_one thueTape (J + (k + 1 + n))
    have h2 := bit_le_one thueTape (J + n)
    unfold cost2P
    simp only [add_zero]
    have e3 : (triC (J + n) : ℤ) ≤ triC (J + (k + 1 + n)) := by exact_mod_cast e1
    have h1' : (bit thueTape (J + (k + 1 + n)) : ℤ) ≥ 0 := by positivity
    have h2' : (bit thueTape (J + n) : ℤ) ≤ 1 := by exact_mod_cast h2
    push_cast
    nlinarith

/-- `tau_j`: the valuation of `Lambda'(kap_j)`. -/
def tauJP (J n j : ℕ) : ℤ :=
  40 * (triC (J + n) : ℤ) + KjP J n j + cost2P J n 0

/-- `nu = tau_n - gamma_n` as an integer. -/
def nuZP (J n : ℕ) : ℤ := tauJP J n n - gamP J n

theorem LamQP_gv (J n d j : ℕ) :
    LamQP J d (gvP J n j) = (((BP J n)⁻¹ : ℚ) : ℚ_[2]) * LamQP J d (kapP J n j) := by
  have := LamQP_lin J d {0} (fun _ => (BP J n)⁻¹) (fun _ i => kapP J n j i)
  simp only [Finset.sum_singleton] at this
  rw [← this]
  congr 1
  funext i
  simp [gvP, div_eq_inv_mul]

theorem v2_LamP_gv (J n d j : ℕ) (hn : 1 ≤ n) (hnj : n ≤ j) (hjd : j ≤ d) :
    vv 2 (LamQP J d (gvP J n j)) = ((tauJP J n j - gamP J n : ℤ) : WithTop ℤ) := by
  rw [LamQP_gv, AddValuation.map_mul, v2_LamP_kap J n d j hn hnj hjd, Rat.cast_inv,
    AddValuation.map_inv, v2_BP]
  unfold tauJP gamP
  rw [← WithTop.LinearOrderedAddCommGroup.coe_neg, ← WithTop.coe_add]
  congr 1
  ring

theorem KjP_ge (J n j : ℕ) (hn : 1 ≤ n) (hnj : n < j) :
    tauJP J n n + 1 ≤ tauJP J n j := by
  have h1 := KjP_sub J n j hn hnj.le
  have h2 := cost2P_mono J 0 n j hnj.le
  have h4 : (n : ℤ) + 1 ≤ j := by exact_mod_cast hnj
  unfold tauJP
  linarith


theorem v2_LamP_gamma (J n d : ℕ) (hn : 1 ≤ n) (hd : n + 1 ≤ d) (l : ℕ → ℤ)
    (hker : ∀ t < n, ∑ i ∈ Finset.range (d + 1), AP J t i * (l i : ℚ) = 0) :
    ((nuZP J n : ℤ) : WithTop ℤ) ≤ vv 2 (LamQP J d (fun i => (l i : ℚ))) ∧
      (vv 2 (LamQP J d (fun i => (l i : ℚ))) = ((nuZP J n : ℤ) : WithTop ℤ) ↔ Odd (l n)) := by
  have hdec := decompP J n d hd (fun i => (l i : ℚ)) hker
  have e : LamQP J d (fun i => (l i : ℚ)) =
      ∑ j ∈ Finset.Ico n (d + 1), ((l j : ℚ) : ℚ_[2]) * LamQP J d (gvP J n j) := by
    rw [LamQP_congr J d _ (fun i => ∑ j ∈ Finset.Ico n (d + 1), (l j : ℚ) * gvP J n j i) hdec]
    exact LamQP_lin J d _ (fun j => (l j : ℚ)) (fun j i => gvP J n j i)
  have hmem : n ∈ Finset.Ico n (d + 1) := by simp; omega
  rw [e, ← Finset.add_sum_erase _ _ hmem]
  have hrest : ((nuZP J n + 1 : ℤ) : WithTop ℤ) ≤
      vv 2 (∑ j ∈ (Finset.Ico n (d + 1)).erase n,
        ((l j : ℚ) : ℚ_[2]) * LamQP J d (gvP J n j)) := by
    apply AddValuation.map_le_sum
    intro j hj
    have hj1 := Finset.ne_of_mem_erase hj
    have hj2 := Finset.mem_Ico.1 (Finset.mem_of_mem_erase hj)
    rw [AddValuation.map_mul, v2_LamP_gv J n d j hn hj2.1 (by omega)]
    have := KjP_ge J n j hn (by omega)
    have h3 : ((nuZP J n + 1 : ℤ) : WithTop ℤ) ≤ ((tauJP J n j - gamP J n : ℤ) : WithTop ℤ) :=
      WithTop.coe_le_coe.2 (by unfold nuZP; linarith)
    exact le_trans h3 (le_add_of_nonneg_left (vv_int_nonneg _))
  have hTn : vv 2 (((l n : ℚ) : ℚ_[2]) * LamQP J d (gvP J n n)) =
      vv 2 ((l n : ℚ) : ℚ_[2]) + ((nuZP J n : ℤ) : WithTop ℤ) := by
    rw [AddValuation.map_mul, v2_LamP_gv J n d n hn le_rfl (by omega)]
    rfl
  have hlt : ((nuZP J n : ℤ) : WithTop ℤ) < ((nuZP J n + 1 : ℤ) : WithTop ℤ) := by
    exact_mod_cast Int.lt_succ _
  by_cases hodd : Odd (l n)
  · have h0 : vv 2 ((l n : ℚ) : ℚ_[2]) = 0 := by
      rw [Rat.cast_intCast]
      apply vv_int_unit
      intro h
      exact (Int.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 (by exact_mod_cast h))
    rw [h0, zero_add] at hTn
    have hv : vv 2 (((l n : ℚ) : ℚ_[2]) * LamQP J d (gvP J n n) +
        ∑ j ∈ (Finset.Ico n (d + 1)).erase n, ((l j : ℚ) : ℚ_[2]) * LamQP J d (gvP J n j))
        = ((nuZP J n : ℤ) : WithTop ℤ) := by
      rw [AddValuation.map_add_eq_of_lt_left, hTn]
      rw [hTn]; exact lt_of_lt_of_le hlt hrest
    rw [hv]
    exact ⟨le_rfl, ⟨fun _ => hodd, fun _ => rfl⟩⟩
  · have h1 := vv_int_even_ge_one (l n) hodd
    have h2 : ((nuZP J n + 1 : ℤ) : WithTop ℤ) ≤
        vv 2 (((l n : ℚ) : ℚ_[2]) * LamQP J d (gvP J n n)) := by
      rw [hTn]
      have : ((nuZP J n + 1 : ℤ) : WithTop ℤ) = 1 + ((nuZP J n : ℤ) : WithTop ℤ) := by
        rw [show (1 : WithTop ℤ) = ((1 : ℤ) : WithTop ℤ) from rfl, ← WithTop.coe_add]
        congr 1; ring
      rw [this]
      exact add_le_add_left h1 _
    have h3 := le_trans (le_min h2 hrest) (AddValuation.map_add _ _ _)
    refine ⟨le_trans hlt.le h3, ⟨fun h => ?_, fun h => absurd h hodd⟩⟩
    rw [h] at h3
    exact absurd (lt_of_lt_of_le hlt h3) (lt_irrefl _)

theorem nuZP_eq (J n : ℕ) (hn : 1 ≤ n) : nuZP J n = (nuP J n : ℤ) := by
  have hrow : ∀ b : Fin (n + 1), rowSeq n n b = (b : ℕ) := by
    intro b; unfold rowSeq; split_ifs with h
    · rfl
    · have := b.2; omega
  have hK : KjP J n n = ∑ a : Fin n, cost2P J a (n - (a : ℕ)) := by
    unfold KjP
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [hrow]; simp [Fin.val_rev]
  have hg : gamP J n = ∑ a : Fin n, cost2P J a (n - 1 - (a : ℕ)) := by
    unfold gamP
    refine Finset.sum_congr rfl fun a _ => ?_
    simp [Fin.val_rev]
    congr 1; omega
  have hdiff : ∀ a : Fin n, cost2P J a (n - (a : ℕ)) - cost2P J a (n - 1 - (a : ℕ)) =
      40 * (a : ℤ) + 87 + ((bit thueTape (J + n) : ℤ) - bit thueTape (J + n - 1)) := by
    intro a
    obtain ⟨k, hk⟩ : ∃ k, n = (a : ℕ) + 1 + k := ⟨n - a - 1, by have := a.2; omega⟩
    have e1 : n - (a : ℕ) = k + 1 := by omega
    have e2 : n - 1 - (a : ℕ) = k := by omega
    rw [e1, e2, cost2P_step]
    have e3 : J + (a : ℕ) + (k + 1) = J + n := by omega
    have e4 : J + (a : ℕ) + k = J + n - 1 := by omega
    rw [e3, e4]
    ring
  have hsum : ∑ a : Fin n, (40 * (a : ℤ) + 87 + ((bit thueTape (J + n) : ℤ) - bit thueTape (J + n - 1))) =
      40 * (triC n : ℤ) + 87 * n + n * ((bit thueTape (J + n) : ℤ) - bit thueTape (J + n - 1)) := by
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [Fin.sum_univ_eq_sum_range (fun i => (i : ℤ)) n]
    have h2 : (∑ i ∈ Finset.range n, (i : ℤ)) * 2 = (n : ℤ) * ((n : ℤ) - 1) := by
      have := Finset.sum_range_id_mul_two n
      zify [hn] at this
      exact this
    have h3 := two_mul_triC n
    have h4 : (2 : ℤ) * (triC n : ℤ) = (n : ℤ) * ((n : ℤ) - 1) := by
      zify [hn] at h3
      exact h3
    have h5 : ∑ i ∈ Finset.range n, (i : ℤ) = triC n := by linarith
    rw [h5]
    ring
  have hlast : cost2P J n 0 = 87 * ((J : ℤ) + n) + bit thueTape (J + n) := by
    unfold cost2P; simp
  have hT : KjP J n n + cost2P J n 0 - gamP J n =
      40 * (triC n : ℤ) + 87 * n + n * ((bit thueTape (J + n) : ℤ) - bit thueTape (J + n - 1)) + 87 * ((J : ℤ) + n) +
        bit thueTape (J + n) := by
    rw [hK, hg, hlast, add_sub_right_comm, ← Finset.sum_sub_distrib,
      Finset.sum_congr rfl fun a _ => hdiff a, hsum]
    ring
  unfold nuZP tauJP
  have := hT
  unfold nuP
  linarith

theorem v2_WP (J i : ℕ) : vq 2 (WP J i) = ((-(40 * Lj J i : ℕ) : ℤ) : WithTop ℤ) := by
  unfold WP
  rw [vq_apply, Rat.cast_inv, AddValuation.map_inv, ← vq_apply, vq2_Qp_pow,
    ← WithTop.LinearOrderedAddCommGroup.coe_neg]

theorem v3_WP (J i : ℕ) : vq 3 (WP J i) = (((32 * Lj J i : ℕ) : ℤ) : WithTop ℤ) := by
  unfold WP
  rw [vq_apply, Rat.cast_inv, AddValuation.map_inv, ← vq_apply, vq3_Qp_pow]
  rw [← WithTop.LinearOrderedAddCommGroup.coe_neg, neg_neg]

theorem cost2P_lt (J a b b' : ℕ) (h : b < b') : cost2P J a b < cost2P J a b' := by
  have h1 := cost2P_mono J a b b' h.le
  have h2 : (b : ℤ) + 1 ≤ b' := by exact_mod_cast h
  linarith

theorem UP_eq (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    UP J d l = UQP J d (fun i => (extZ l i : ℚ)) :=
  sum_fin_extZ l (fun i x => WP J i * x)

theorem VP_eq (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    VP J d l = VQP J d (fun i => (extZ l i : ℚ)) :=
  sum_fin_extZ l (fun i x => WP J i * x * Hj thueTape (2 * (J + i)))

theorem LamP_eq (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    LamP J d l = LamQP J d (fun i => (extZ l i : ℚ)) := by
  unfold LamP LamQP; rw [UP_eq, VP_eq]

theorem mem_kerG_iff (J n d : ℕ) (l : Fin (d + 1) → ℤ) :
    l ∈ kerG J n d ↔
      ∀ t < n, ∑ i ∈ range (d + 1), AP J t i * (extZ l i : ℚ) = 0 := by
  have e : ∀ t : Fin n, ∑ j, Gmat J n d t j * (l j : ℚ) =
      ∑ i ∈ range (d + 1), AP J t i * (extZ l i : ℚ) := fun t =>
    sum_fin_extZ l (fun i x => AP J t i * x)
  change (∀ t : Fin n, _) ↔ _
  constructor
  · intro h t ht; rw [← e ⟨t, ht⟩]; exact h ⟨t, ht⟩
  · intro h t; rw [e t]; exact h t t.2


theorem UQP_congr (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) : UQP J d l = UQP J d l' :=
  Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]

theorem VQP_congr (J d : ℕ) (l l' : ℕ → ℚ) (h : ∀ i ≤ d, l i = l' i) :
    VQP J d l = VQP J d l' :=
  Finset.sum_congr rfl fun i hi => by rw [h i (by simpa [Nat.lt_succ_iff] using hi)]


theorem gvP_self (J n j : ℕ) (hnj : n ≤ j) : gvP J n j j = 1 := by
  simp [gvP, kapP, show ¬ j < n by omega, BP_ne_zero]

theorem gvP_off (J n j i : ℕ) (hi : n ≤ i) (hij : i ≠ j) : gvP J n j i = 0 := by
  simp [gvP, kapP, show ¬ i < n by omega, hij]

theorem gvP_lt (J n j i : ℕ) (hi : i < n) :
    gvP J n j i = (-1) ^ (n + i) * McP J n j ⟨i, by omega⟩ / BP J n := by
  simp [gvP, kapP, hi]

theorem v2_BP' (J n : ℕ) : vq 2 (BP J n) = ((gamP J n : ℤ) : WithTop ℤ) :=
  v2_BP J n

theorem v2_gvP_nonneg (J n j i : ℕ) (hnj : n ≤ j) : 0 ≤ vq 2 (gvP J n j i) := by
  by_cases hi : i < n
  · rw [gvP_lt _ _ _ _ hi]
    have h1 : ((gamP J n + 0 : ℤ) : WithTop ℤ) ≤ vq 2 ((-1) ^ (n + i) * McP J n j ⟨i, by omega⟩) := by
      rw [AddValuation.map_mul, vq_neg_one_pow, zero_add, add_zero]
      exact v2_McP_ge J n j hnj ⟨i, by omega⟩
    have := vq_div_ge 2 _ _ (BP_ne_zero J n) _ _ h1 (v2_BP' J n)
    simpa using this
  · by_cases hij : i = j
    · subst hij; rw [gvP_self _ _ _ hnj]; simp
    · rw [gvP_off _ _ _ _ (by omega) hij]; simp


theorem v2_McP_gt (J n j : ℕ) (hnj : n ≤ j) (c : Fin (n + 1))
    (hc : c ≠ Fin.last n) : ((gamP J n + 1 : ℤ) : WithTop ℤ) ≤ vq 2 (McP J n j c) := by
  have hs : StrictMono (fun b : Fin n => rowSeq n j (c.succAbove b)) :=
    (rowSeq_strictMono hnj).comp (Fin.strictMono_succAbove c)
  have := det2P_minor J (fun a : Fin n => (a : ℕ)) (fun b : Fin n => rowSeq n j (c.succAbove b))
    (fun a b h => h) hs
  have e : vq 2 (McP J n j c) =
      ((∑ a : Fin n, cost2P J a (rowSeq n j (c.succAbove (Fin.revPerm a))) : ℤ) : WithTop ℤ) := by
    rw [← this, vq_apply, McP, cast_det_padic]
    rfl
  rw [e]
  refine WithTop.coe_le_coe.2 ?_
  have hcn : (c : ℕ) ≠ n := fun h => hc (Fin.ext (by simp [h]))
  have hn : 0 < n := by have := c.2; omega
  have hlt : ∑ a : Fin n, cost2P J a (Fin.revPerm a) <
      ∑ a : Fin n, cost2P J a (rowSeq n j (c.succAbove (Fin.revPerm a))) := by
    apply Finset.sum_lt_sum
    · intro a _; exact cost2P_mono0 J a _ _ (le_apply_of_strictMono_fin _ hs _)
    · refine ⟨⟨0, hn⟩, mem_univ _, cost2P_lt J _ _ _ ?_⟩
      have hb : ((Fin.revPerm (⟨0, hn⟩ : Fin n)) : ℕ) = n - 1 := by simp [Fin.val_rev]
      have hle : c ≤ Fin.castSucc (Fin.revPerm (⟨0, hn⟩ : Fin n)) := by
        rw [Fin.le_def, Fin.coe_castSucc, hb]; have := c.2; omega
      rw [Fin.succAbove_of_le_castSucc _ _ hle]
      have : rowSeq n j (Fin.revPerm (⟨0, hn⟩ : Fin n)).succ = j := by
        simp only [rowSeq, Fin.val_succ, hb]; rw [if_neg (by omega)]
      rw [this, hb]; omega
  unfold gamP; omega

theorem v2_gvP_pos (J n j i : ℕ) (hnj : n ≤ j) (hi : i < n) :
    1 ≤ vq 2 (gvP J n j i) := by
  rw [gvP_lt _ _ _ _ hi]
  have h1 : ((gamP J n + 1 : ℤ) : WithTop ℤ) ≤
      vq 2 ((-1) ^ (n + i) * McP J n j ⟨i, by omega⟩) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add]
    exact v2_McP_gt J n j hnj ⟨i, by omega⟩ (fun h => by
      have := congrArg Fin.val h; simp at this; omega)
  have := vq_div_ge 2 _ _ (BP_ne_zero J n) _ _ h1 (v2_BP' J n)
  simpa using this

theorem v2_UP_gv (J n d j : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) :
    vq 2 (UQP J d (gvP J n j)) = ((-(40 * Lj J j : ℕ) : ℤ) : WithTop ℤ) := by
  unfold UQP
  apply val_sum_eq_of_unique _ _ _ j (by simp; omega)
  · rw [gvP_self _ _ _ hnj, mul_one, v2_WP]
  · intro i _ hij
    by_cases hin : i < n
    · rw [AddValuation.map_mul, v2_WP]
      have := v2_gvP_pos J n j i hnj hin
      have hL := Lj_mono J i j (by omega)
      calc ((-(40 * Lj J j : ℕ) + 1 : ℤ) : WithTop ℤ)
          ≤ ((-(40 * Lj J i : ℕ) + 1 : ℤ) : WithTop ℤ) :=
            WithTop.coe_le_coe.2 (by push_cast; omega)
        _ ≤ _ := wt_add_le le_rfl (by exact_mod_cast this)
    · rw [gvP_off J n j i (by omega) hij, mul_zero, AddValuation.map_zero]; exact le_top

theorem gvP_ker (J n d j t : ℕ) (hnj : n ≤ j) (hjd : j ≤ d) (ht : t < n) :
    ∑ i ∈ range (d + 1), AP J t i * gvP J n j i = 0 := by
  have := kapP_mem J n d j t hnj hjd ht
  simp only [gvP, mul_div_assoc', ← Finset.sum_div, this, zero_div]

theorem exists_y2P (J n d : ℕ) :
    ∃ m : ℕ, 0 < m ∧ ¬ 2 ∣ m ∧ ∃ Y : ℕ → Fin (d + 1) → ℤ, ∀ j, n ≤ j → j ≤ d →
      Y j ∈ kerG J n d ∧ ∀ i ≤ d, (extZ (Y j) i : ℚ) = m * gvP J n j i := by
  classical
  obtain ⟨m, hm0, hz, hp⟩ := exists_scale ((Finset.Ico n (d + 1)) ×ˢ (range (d + 1)))
    (fun a => gvP J n a.1 a.2)
  have h2 : ¬ 2 ∣ m := hp 2 (fun a ha => by
    rw [← vq_nonneg_iff]
    exact v2_gvP_nonneg J n a.1 a.2 (by simp at ha; omega))
  choose! Z hZ using hz
  refine ⟨m, hm0, h2, fun j => finV d (fun i => Z (j, i)), fun j hj1 hj2 => ?_⟩
  have hv : ∀ i ≤ d, (extZ (finV d (fun i => Z (j, i))) i : ℚ) = m * gvP J n j i := by
    intro i hi
    rw [extZ_finV d _ i hi]
    exact hZ (j, i) (by simp; omega)
  refine ⟨?_, hv⟩
  rw [mem_kerG_iff]
  intro t ht
  rw [Finset.sum_congr rfl fun i hi => by
    rw [hv i (by simp at hi; omega)]]
  have := gvP_ker J n d j t hj1 hj2 ht
  calc ∑ i ∈ range (d + 1), AP J t i * (m * gvP J n j i)
      = m * ∑ i ∈ range (d + 1), AP J t i * gvP J n j i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    _ = 0 := by rw [this, mul_zero]

theorem odd_cosetP (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ l ∈ kerG J n d, Odd (l ⟨n, by omega⟩) := by
  obtain ⟨m, -, hm2, Y, hY⟩ := exists_y2P J n d
  refine ⟨Y n, (hY n le_rfl (by omega)).1, ?_⟩
  have h := (hY n le_rfl (by omega)).2 n (by omega)
  rw [gvP_self _ _ _ le_rfl, mul_one] at h
  have e : extZ (Y n) n = Y n ⟨n, by omega⟩ := by simp [extZ, show n < d + 1 by omega]
  rw [e] at h
  have h' : Y n ⟨n, by omega⟩ = (m : ℤ) := by exact_mod_cast h
  rw [h']
  have : Odd m := Nat.odd_iff.2 (by omega)
  exact_mod_cast this

theorem finrank_kerG (J n d : ℕ) (hd : n + 1 ≤ d) :
    Module.finrank ℤ (kerG J n d) = d + 1 - n := by
  obtain ⟨m, hm0, -, Y, hY⟩ := exists_y2P J n d
  apply le_antisymm
  · let f : kerG J n d →ₗ[ℤ] (Fin (d + 1 - n) → ℤ) :=
      (LinearMap.pi fun k : Fin (d + 1 - n) =>
        LinearMap.proj (R := ℤ) (φ := fun _ : Fin (d + 1) => ℤ) ⟨n + k, by omega⟩) ∘ₗ
        (kerG J n d).subtype
    have hf : Function.Injective f := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro x hx
      have hfree : ∀ k : Fin (d + 1 - n), (x : Fin (d + 1) → ℤ) ⟨n + k, by omega⟩ = 0 :=
        fun k => congrFun hx k
      have hker := (mem_kerG_iff J n d x).1 x.2
      have hdec := decompP J n d hd (fun i => (extZ (x : Fin (d + 1) → ℤ) i : ℚ)) hker
      apply Subtype.ext
      funext i
      have h1 := hdec i (by omega)
      rw [Finset.sum_eq_zero fun j hj => by
        have hj' := Finset.mem_Ico.1 hj
        have : extZ (x : Fin (d + 1) → ℤ) j = 0 := by
          have e : (⟨j, by omega⟩ : Fin (d + 1)) = ⟨n + (⟨j - n, by omega⟩ : Fin (d + 1 - n)), by
            simp; omega⟩ := Fin.ext (by simp; omega)
          simp only [extZ, show j < d + 1 by omega, dif_pos]
          rw [e]; exact hfree ⟨j - n, by omega⟩
        rw [this]; simp] at h1
      rw [extZ_fin] at h1
      simpa using h1
    have := LinearMap.finrank_le_finrank_of_injective hf
    simpa using this
  · let v : Fin (d + 1 - n) → kerG J n d := fun k =>
      ⟨Y (n + k), (hY (n + k) (by omega) (by omega)).1⟩
    have hv : LinearIndependent ℤ v := by
      rw [Fintype.linearIndependent_iff]
      intro g hg k
      have h1 := congrArg (fun x : kerG J n d =>
        ((x : Fin (d + 1) → ℤ) ⟨n + k, by omega⟩ : ℚ)) hg
      simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
        smul_eq_mul, Int.cast_sum, Int.cast_mul, ZeroMemClass.coe_zero, Pi.zero_apply,
        Int.cast_zero, v] at h1
      have h2 : ∀ k' : Fin (d + 1 - n), ((Y (n + k') ⟨n + k, by omega⟩ : ℤ) : ℚ) =
          if k' = k then (m : ℚ) else 0 := by
        intro k'
        have := (hY (n + k') (by omega) (by omega)).2 (n + k) (by omega)
        rw [show extZ (Y (n + k')) (n + k) = Y (n + k') ⟨n + k, by omega⟩ by
          simp [extZ, show n + (k : ℕ) < d + 1 by omega]] at this
        rw [this]
        by_cases hk : k' = k
        · subst hk; rw [gvP_self _ _ _ (by omega)]; simp
        · rw [gvP_off _ _ _ _ (by omega) (fun h => hk (Fin.ext (by omega)))]; simp [hk]
      simp only [h2, mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true] at h1
      have hm : (m : ℚ) ≠ 0 := by exact_mod_cast hm0.ne'
      have : (g k : ℚ) = 0 := by
        rcases mul_eq_zero.1 h1 with h | h
        · exact h
        · exact absurd h hm
      exact_mod_cast this
    have := hv.fintype_card_le_finrank
    simpa using this

theorem nuP_nonneg (J n : ℕ) : 0 ≤ nuP J n := by
  have h1 := bit_le_one thueTape (J + n)
  have h2 := bit_le_one thueTape (J + n - 1)
  have h1' : (0 : ℤ) ≤ bit thueTape (J + n) := by positivity
  have h2' : (bit thueTape (J + n - 1) : ℤ) ≤ 1 := by exact_mod_cast h2
  have h3 : (n : ℤ) * bit thueTape (J + n - 1) ≤ n * 1 :=
    mul_le_mul_of_nonneg_left h2' (by positivity)
  have h4 : (0 : ℤ) ≤ (n : ℤ) * bit thueTape (J + n) := by positivity
  have h5 : (0 : ℤ) ≤ triC (J + n) := by positivity
  have h6 : (0 : ℤ) ≤ triC n := by positivity
  unfold nuP
  nlinarith

theorem nuP_nat (J n : ℕ) : ∃ m : ℕ, nuP J n = (m : ℤ) :=
  ⟨(nuP J n).toNat, (Int.toNat_of_nonneg (nuP_nonneg J n)).symm⟩

theorem lam_partP (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerG J n d) :
    ‖LamP J d l‖ ≤ (1 / 2 : ℝ) ^ nuP J n ∧
      (‖LamP J d l‖ = (1 / 2 : ℝ) ^ nuP J n ↔ Odd (l ⟨n, by omega⟩)) := by
  have hker := (mem_kerG_iff J n d l).1 hl
  obtain ⟨h1, h2⟩ := v2_LamP_gamma J n d hn hd (extZ l) hker
  rw [nuZP_eq J n hn, ← LamP_eq] at h1 h2
  have e : extZ l n = l ⟨n, by omega⟩ := by simp [extZ, show n < d + 1 by omega]
  rw [e] at h2
  obtain ⟨m, hm⟩ := nuP_nat J n
  rw [hm] at h1 h2 ⊢
  have c1 := vv_ge_iff_norm 2 (x := LamP J d l) m
  have c2 := vv_eq_iff_norm 2 (x := LamP J d l) m
  simp only [Nat.cast_ofNat] at c1 c2
  rw [zpow_natCast]
  exact ⟨c1.1 h1, c2.symm.trans h2⟩

theorem coord_ideal (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ g : ℤ, Odd g ∧
      Ideal.span {a : ℤ | ∃ l ∈ kerG J n d, l ⟨n, by omega⟩ = a} = Ideal.span {g} := by
  obtain ⟨l0, hl0, hodd⟩ := odd_cosetP n d hd J
  let I : Ideal ℤ := Ideal.span {a : ℤ | ∃ l ∈ kerG J n d, l ⟨n, by omega⟩ = a}
  have hI : I = Ideal.span {Submodule.IsPrincipal.generator I} :=
    (Ideal.span_singleton_generator I).symm
  refine ⟨Submodule.IsPrincipal.generator I, ?_, hI⟩
  have hmem : l0 ⟨n, by omega⟩ ∈ I := Ideal.subset_span ⟨l0, hl0, rfl⟩
  rw [hI, Ideal.mem_span_singleton] at hmem
  obtain ⟨c, hc⟩ := hmem
  rw [hc] at hodd
  exact (Int.odd_mul.1 hodd).1

/-- The 3-adic cost: the entry in row value `a`, column value `b` has valuation `-cost3P`. -/
def cost3P (J a b : ℕ) : ℤ := 32 * a * b + 85 * (J + a + b) + 46

theorem cost3P_monge (J a a' b b' : ℕ) (ha : a < a') (hb : b < b') :
    cost3P J a b' + cost3P J a' b < cost3P J a b + cost3P J a' b' := by
  obtain ⟨u, rfl⟩ : ∃ u, a' = a + u + 1 := ⟨a' - a - 1, by omega⟩
  obtain ⟨v, rfl⟩ : ∃ v, b' = b + v + 1 := ⟨b' - b - 1, by omega⟩
  have hp : (1 : ℤ) ≤ ((u : ℤ) + 1) * ((v : ℤ) + 1) := by
    have : (0 : ℤ) ≤ u := by positivity
    have : (0 : ℤ) ≤ v := by positivity
    nlinarith
  unfold cost3P
  push_cast
  nlinarith

theorem cost3P_lin (J a b b' : ℕ) (h : b ≤ b') :
    cost3P J a b + 85 * ((b' : ℤ) - b) ≤ cost3P J a b' := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le h
  unfold cost3P
  push_cast
  have : (0 : ℤ) ≤ (a : ℤ) * u := by positivity
  nlinarith

theorem v3_entry_costP (J a b : ℕ) :
    vv 3 ((Qp ^ (a * b) * gP (J + a + b) : ℚ) : ℚ_[3]) = ((-cost3P J a b : ℤ) : WithTop ℤ) := by
  rw [← vq_apply, AddValuation.map_mul, vq3_Qp_pow, v3_gP, ← WithTop.coe_add]
  congr 1
  unfold cost3P
  push_cast; ring

/-- Determinant of a 3-adic minor with increasing row values `r` and column values `s`. -/
theorem det3P_minor (J : ℕ) {m : ℕ} (r s : Fin m → ℕ)
    (hr : StrictMono r) (hs : StrictMono s) :
    vv 3 ((Matrix.of fun i j : Fin m => ((Qp ^ (r i * s j) * gP (J + r i + s j) : ℚ) : ℚ_[3])).det)
      = ((-∑ i, cost3P J (r i) (s i) : ℤ) : WithTop ℤ) := by
  rw [← Finset.sum_neg_distrib]
  have := det_val (vv 3)
    (Matrix.of fun i j : Fin m => ((Qp ^ (r i * s j) * gP (J + r i + s j) : ℚ) : ℚ_[3]))
    (fun i j => -cost3P J (r i) (s j)) (fun i j => v3_entry_costP J (r i) (s j)) 1
    (fun σ hσ => id_unique_min (fun i j => -cost3P J (r i) (s j))
      (fun i i' j j' hi hj => by have := cost3P_monge J _ _ _ _ (hr hi) (hs hj); linarith) σ hσ)
  simpa using this

/-- The `n x n` minor with columns `colSeq` minus column `c`. -/
def M3P (J n m j : ℕ) (c : Fin (n + 1)) : ℚ :=
  (Matrix.of fun a b : Fin n => AP J (a : ℕ) (colSeq n m j (c.succAbove b))).det

/-- The `n x n` determinant on the last columns `m+1, ..., m+n`. -/
def B3P (J n m : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin n => AP J (a : ℕ) (m + 1 + b)).det

theorem M3P_zero (J n m j : ℕ) : M3P J n m j 0 = B3P J n m := by
  unfold M3P B3P; congr 1; ext a b; simp [colSeq_succ]

/-- The `(n+1) x (n+1)` determinant on rows `(0..n-1, t)`, columns `colSeq`. -/
def Dt3P (J n m t j : ℕ) : ℚ :=
  (Matrix.of fun a b : Fin (n + 1) => AP J (rowSeq n t a) (colSeq n m j b)).det

theorem Dt3P_submatrix (J n m t j : ℕ) (c : Fin (n + 1)) :
    (Matrix.of fun a b : Fin (n + 1) => AP J (rowSeq n t a) (colSeq n m j b)).submatrix
      (Fin.last n).succAbove c.succAbove =
    Matrix.of fun a b : Fin n => AP J (a : ℕ) (colSeq n m j (c.succAbove b)) := by
  ext a b
  simp [rowSeq, Fin.succAbove_last]

theorem Dt3P_expand (J n m t j : ℕ) :
    Dt3P J n m t j = ∑ c : Fin (n + 1), (-1) ^ (n + (c : ℕ)) *
      AP J t (colSeq n m j c) * M3P J n m j c := by
  unfold Dt3P
  rw [Matrix.det_succ_row _ (Fin.last n)]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [Dt3P_submatrix]
  simp only [Fin.val_last, Matrix.of_apply, rowSeq, lt_irrefl, if_false, M3P]

theorem Dt3P_zero (J n m t j : ℕ) (ht : t < n) : Dt3P J n m t j = 0 := by
  unfold Dt3P
  apply Matrix.det_zero_of_row_eq (i := ⟨t, by omega⟩) (j := Fin.last n)
  · intro h
    have := congrArg Fin.val h
    simp at this
    omega
  · ext b
    simp [rowSeq, ht]

/-- The kernel vector of the free column `j <= m`, pivots `m+1, ..., m+n`. -/
def kap3P (J n m j : ℕ) (i : ℕ) : ℚ :=
  if i = j then (-1) ^ n * B3P J n m
  else if h : m < i ∧ i ≤ m + n then (-1) ^ (n + (i - m)) * M3P J n m j ⟨i - m, by omega⟩
  else 0

theorem kap3P_rowdot (J n m j t : ℕ) (hj : j ≤ m) :
    ∑ i ∈ range (m + n + 1), AP J t i * kap3P J n m j i = Dt3P J n m t j := by
  rw [Dt3P_expand, Fin.sum_univ_succ]
  have hsub : (∑ i ∈ range (m + n + 1), AP J t i * kap3P J n m j i) =
      ∑ i ∈ insert j (Finset.Ico (m + 1) (m + n + 1)), AP J t i * kap3P J n m j i := by
    symm
    apply Finset.sum_subset
    · intro i hi
      simp only [Finset.mem_insert, Finset.mem_Ico, Finset.mem_range] at hi ⊢
      omega
    · intro i _ hni
      simp only [Finset.mem_insert, Finset.mem_Ico, not_or, not_and, not_lt] at hni
      have h1 : ¬ (m < i ∧ i ≤ m + n) := fun h => by have := hni.2 (by omega); omega
      simp [kap3P, hni.1, h1]
  rw [hsub, Finset.sum_insert (by simp; omega)]
  congr 1
  · rw [show kap3P J n m j j = (-1) ^ n * B3P J n m by simp [kap3P]]
    simp only [Fin.val_zero, add_zero, colSeq_zero, M3P_zero]
    ring
  · rw [Finset.sum_Ico_eq_sum_range, show m + n + 1 - (m + 1) = n by omega,
      ← Fin.sum_univ_eq_sum_range (fun k => AP J t (m + 1 + k) * kap3P J n m j (m + 1 + k))]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [colSeq_succ]
    simp only [kap3P]
    rw [ite_cond_eq_false _ _ (by simp; omega), dif_pos (by omega)]
    have e : (⟨m + 1 + (b : ℕ) - m, by omega⟩ : Fin (n + 1)) = b.succ := Fin.ext (by simp; omega)
    rw [e, Fin.val_succ, show m + 1 + (b : ℕ) - m = (b : ℕ) + 1 by omega]
    ring

/-- `G3P` with `v3(B3P) = -G3P`. -/
def G3P (J n m : ℕ) : ℤ := ∑ a : Fin n, cost3P J a (m + 1 + a)

theorem v3_B3P (J n m : ℕ) :
    vq 3 (B3P J n m) = ((-G3P J n m : ℤ) : WithTop ℤ) := by
  have := det3P_minor J (fun a : Fin n => (a : ℕ)) (fun a : Fin n => m + 1 + (a : ℕ))
    (fun a b h => h) (fun a b h => by simp only; have : (a : ℕ) < b := h; omega)
  unfold G3P
  rw [← this, vq_apply, B3P, cast_det_padic]
  rfl

theorem B3P_ne_zero (J n m : ℕ) : B3P J n m ≠ 0 := by
  intro h
  have := v3_B3P J n m
  rw [h, AddValuation.map_zero] at this
  exact WithTop.top_ne_coe this

theorem v3_M3P_ge (J n m j : ℕ) (hj : j ≤ m) (c : Fin (n + 1)) :
    ((-G3P J n m + 85 * ((colSeq n m j c : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 (M3P J n m j c) := by
  have hs : StrictMono (fun b : Fin n => colSeq n m j (c.succAbove b)) :=
    (colSeq_strictMono hj).comp (Fin.strictMono_succAbove c)
  have := det3P_minor J (fun a : Fin n => (a : ℕ)) _ (fun a b h => h) hs
  have e : vq 3 (M3P J n m j c) =
      ((-∑ a : Fin n, cost3P J a (colSeq n m j (c.succAbove a)) : ℤ) : WithTop ℤ) := by
    rw [← this, vq_apply, M3P, cast_det_padic]; rfl
  rw [e]
  refine WithTop.coe_le_coe.2 ?_
  have hsum : (∑ a : Fin n, (colSeq n m j (c.succAbove a) : ℤ)) + colSeq n m j c =
      j + ∑ a : Fin n, ((m + 1 + a : ℕ) : ℤ) := by
    have h1 := Fin.sum_univ_succAbove (fun b => (colSeq n m j b : ℤ)) c
    have h2 := Fin.sum_univ_succ (fun b => (colSeq n m j b : ℤ))
    simp only [colSeq_succ, colSeq_zero] at h2
    linarith
  have hpt : ∀ a : Fin n, cost3P J a (colSeq n m j (c.succAbove a)) +
      85 * (((m + 1 + a : ℕ) : ℤ) - colSeq n m j (c.succAbove a)) ≤ cost3P J a (m + 1 + a) := by
    intro a
    have hle : colSeq n m j (c.succAbove a) ≤ m + 1 + a := by
      rw [← colSeq_succ]; exact (colSeq_strictMono hj).monotone (succAbove_val_le c a)
    exact cost3P_lin J a _ _ hle
  have := Finset.sum_le_sum fun a (_ : a ∈ (univ : Finset (Fin n))) => hpt a
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib] at this
  unfold G3P
  linarith

/-- The normalized kernel vector `w^(j) = kap3_j / ((-1)^n B3P)`, with `w^(j)_j = 1`. -/
def w3P (J n m j i : ℕ) : ℚ := kap3P J n m j i / ((-1) ^ n * B3P J n m)

theorem sB3P_ne_zero (J n m : ℕ) : ((-1 : ℚ) ^ n * B3P J n m) ≠ 0 :=
  mul_ne_zero (pow_ne_zero _ (by norm_num)) (B3P_ne_zero J n m)

theorem w3P_self (J n m j : ℕ) : w3P J n m j j = 1 := by
  rw [w3P, show kap3P J n m j j = (-1) ^ n * B3P J n m by simp [kap3P]]
  exact div_self (sB3P_ne_zero J n m)

theorem w3P_free (J n m j i : ℕ) (hi : i ≤ m) (hij : i ≠ j) : w3P J n m j i = 0 := by
  simp [w3P, kap3P, hij, show ¬ m < i by omega]

theorem w3P_out (J n m j i : ℕ) (hi : m + n < i) (hij : i ≠ j) :
    w3P J n m j i = 0 := by
  simp [w3P, kap3P, hij, show ¬ i ≤ m + n by omega]

theorem w3P_piv (J n m j i : ℕ) (h1 : m < i) (h2 : i ≤ m + n) (hij : i ≠ j) :
    w3P J n m j i =
      (-1) ^ (n + (i - m)) * M3P J n m j ⟨i - m, by omega⟩ / ((-1) ^ n * B3P J n m) := by
  simp only [w3P, kap3P, hij, if_false, dif_pos (show m < i ∧ i ≤ m + n from ⟨h1, h2⟩)]

theorem v3_w3P_piv (J n m j i : ℕ) (hj : j ≤ m) (h1 : m < i) (h2 : i ≤ m + n) :
    ((85 * ((i : ℤ) - j) : ℤ) : WithTop ℤ) ≤ vq 3 (w3P J n m j i) := by
  rw [w3P_piv J n m j i h1 h2 (by omega)]
  have hc := v3_M3P_ge J n m j hj ⟨i - m, by omega⟩
  have hcs : colSeq n m j ⟨i - m, by omega⟩ = i := by
    simp only [colSeq]; rw [if_neg (by omega)]; omega
  rw [hcs] at hc
  have h1' : ((-G3P J n m + 85 * ((i : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 ((-1) ^ (n + (i - m)) * M3P J n m j ⟨i - m, by omega⟩) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add]; exact hc
  have hB : vq 3 ((-1) ^ n * B3P J n m) = ((-G3P J n m : ℤ) : WithTop ℤ) := by
    rw [AddValuation.map_mul, vq_neg_one_pow, zero_add, v3_B3P]
  have := vq_div_ge 3 _ _ (sB3P_ne_zero J n m) _ _ h1' hB
  have e : (-G3P J n m + 85 * ((i : ℤ) - j) - -G3P J n m : ℤ) = 85 * ((i : ℤ) - j) := by ring
  rw [e] at this
  exact this

theorem v3_w3P_nonneg (J n m j i : ℕ) (hj : j ≤ m) : 0 ≤ vq 3 (w3P J n m j i) := by
  by_cases hij : i = j
  · subst hij; rw [w3P_self]; simp
  by_cases h1 : m < i
  · by_cases h2 : i ≤ m + n
    · have := v3_w3P_piv J n m j i hj h1 h2
      refine le_trans ?_ this
      exact_mod_cast (by omega : (0 : ℤ) ≤ 85 * ((i : ℤ) - j))
    · rw [w3P_out J n m j i (by omega) hij]; simp
  · rw [w3P_free J n m j i (by omega) hij]; simp

theorem w3P_ker (J n m j t : ℕ) (hj : j ≤ m) (ht : t < n) :
    ∑ i ∈ range (m + n + 1), AP J t i * w3P J n m j i = 0 := by
  have := kap3P_rowdot J n m j t hj
  rw [Dt3P_zero J n m t j ht] at this
  simp only [w3P, mul_div_assoc', ← Finset.sum_div, this, zero_div]

theorem decomp3P (J n m : ℕ) (l : ℕ → ℚ)
    (hker : ∀ t < n, ∑ i ∈ range (m + n + 1), AP J t i * l i = 0) :
    ∀ i ≤ m + n, l i = ∑ j ∈ range (m + 1), l j * w3P J n m j i := by
  set r : ℕ → ℚ := fun i => l i - ∑ j ∈ range (m + 1), l j * w3P J n m j i with hr
  have hr1 : ∀ i ≤ m, r i = 0 := by
    intro i hi
    simp only [hr]
    rw [Finset.sum_eq_single i]
    · rw [w3P_self, mul_one, sub_self]
    · intro j _ hji; rw [w3P_free J n m j i hi (Ne.symm hji), mul_zero]
    · intro h; simp at h; omega
  have hr2 : ∀ t < n, ∑ b : Fin n, AP J t (m + 1 + b) * r (m + 1 + b) = 0 := by
    intro t ht
    have h1 : ∑ b : Fin n, AP J t (m + 1 + b) * r (m + 1 + b) =
        ∑ i ∈ range (m + n + 1), AP J t i * r i := by
      rw [Fin.sum_univ_eq_sum_range (fun k => AP J t (m + 1 + k) * r (m + 1 + k)) n]
      have e := Finset.sum_Ico_eq_sum_range (fun i => AP J t i * r i) (m + 1) (m + n + 1)
      rw [show m + n + 1 - (m + 1) = n by omega] at e
      rw [← e, ← Finset.sum_range_add_sum_Ico _ (show m + 1 ≤ m + n + 1 by omega)]
      rw [Finset.sum_eq_zero (s := range (m + 1)) fun i hi => by
        rw [hr1 i (by simp at hi; omega), mul_zero], zero_add]
    rw [h1]
    have h2 : ∑ i ∈ range (m + n + 1), AP J t i * r i =
        ∑ i ∈ range (m + n + 1), AP J t i * l i -
        ∑ j ∈ range (m + 1), l j *
          ∑ i ∈ range (m + n + 1), AP J t i * w3P J n m j i := by
      simp only [hr, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum]
      congr 1
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
    rw [h2, hker t ht]
    rw [Finset.sum_eq_zero]
    · simp
    · intro j hj
      rw [w3P_ker J n m j t (by simp at hj; omega) ht, mul_zero]
  have hr3 : ∀ b : Fin n, r (m + 1 + b) = 0 := by
    have hdet : (Matrix.of fun a b : Fin n => AP J (a : ℕ) (m + 1 + b)).det ≠ 0 :=
      B3P_ne_zero J n m
    have := Matrix.eq_zero_of_mulVec_eq_zero hdet
      (v := fun b : Fin n => r (m + 1 + b)) (by
        ext a
        simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
        exact hr2 a a.2)
    intro b
    exact congrFun this b
  intro i hi
  have : r i = 0 := by
    by_cases h : i ≤ m
    · exact hr1 i h
    · have := hr3 ⟨i - m - 1, by omega⟩
      simp only at this
      rwa [show m + 1 + (i - m - 1) = i by omega] at this
  simpa [hr, sub_eq_zero] using this

/-- `eta`: the valuation of `W'_i H_(2(J+i))` when `J+i >= 1`. -/
def etaP (J i : ℕ) : ℤ := -((32 * triC J + 53 * (J + i - 1) + 46 : ℕ) : ℤ)

theorem v3_WHP (J i : ℕ) (hJi : 1 ≤ J + i) :
    vq 3 (WP J i * Hj thueTape (2 * (J + i))) = ((etaP J i : ℤ) : WithTop ℤ) := by
  obtain ⟨x, hx⟩ : ∃ x, J + i = x + 1 := ⟨J + i - 1, by omega⟩
  have hH : vq 3 (Hj thueTape (2 * (J + i))) = ((-phi3 thueTape (2 * x + 1) : ℤ) : WithTop ℤ) := by
    rw [show 2 * (J + i) = (2 * x + 1) + 1 by omega]
    exact v3_H thueTape (2 * x + 1)
  rw [AddValuation.map_mul, v3_WP, hH, ← WithTop.coe_add]
  congr 1
  have e1 : J + i - 1 = x := by omega
  have hC1 : (triC (x + 1) : ℤ) = triC x + x := by
    have := triC_add x 1
    have h1 : triC 1 = 0 := rfl
    rw [this, h1]; push_cast; ring
  have hC2 : (triC (J + i) : ℤ) = triC J + triC i + J * i := by
    rw [triC_add]; push_cast; ring
  rw [hx] at hC2
  have hkey : (triC x : ℤ) + x = triC J + triC i + J * i := by linarith
  unfold etaP phi3 Lj
  rw [e1, bigE_odd, triC_two_mul_add_one]
  push_cast
  linarith

theorem WHP_zero (J i : ℕ) (hJi : J + i = 0) : WP J i * Hj thueTape (2 * (J + i)) = 0 := by
  rw [hJi]; simp [Hj]

theorem etaP_bounds (J i k : ℕ) (hJi : 1 ≤ J + i) (hik : i ≤ k) :
    etaP J i - 53 * ((k : ℤ) - i) ≤ etaP J k ∧
      etaP J k + 53 * ((k : ℤ) - i) ≤ etaP J i := by
  unfold etaP
  constructor <;> omega

theorem v3_UP_w0 (J n m : ℕ) : vq 3 (UQP J (m + n) (w3P J n m 0)) = 0 := by
  unfold UQP
  have := val_sum_eq_of_unique (vq 3) (range (m + n + 1)) (fun i => WP J i * w3P J n m 0 i) 0
    (by simp) 0 (by rw [w3P_self, mul_one, v3_WP]; simp [Lj, triC]) (fun i hi hi0 => by
      by_cases h1 : m < i
      · rw [AddValuation.map_mul, v3_WP]
        have := v3_w3P_piv J n m 0 i (by omega) h1 (by simp at hi; omega)
        refine le_trans ?_ (wt_add_le le_rfl this)
        exact_mod_cast (by omega : (0 : ℤ) + 1 ≤ ((32 * Lj J i : ℕ) : ℤ) + 85 * ((i : ℤ) - (0 : ℕ)))
      · rw [w3P_free J n m 0 i (by omega) hi0, mul_zero, AddValuation.map_zero]; exact le_top)
  simpa using this

theorem v3_termP_piv (J n m j i : ℕ) (hj : j ≤ m) (hm : 1 ≤ m) (h1 : m < i)
    (h2 : i ≤ m + n) :
    ((etaP J m + 1 + 85 * ((m : ℤ) - j) : ℤ) : WithTop ℤ) ≤
      vq 3 (WP J i * w3P J n m j i * Hj thueTape (2 * (J + i))) := by
  rw [show WP J i * w3P J n m j i * Hj thueTape (2 * (J + i)) = w3P J n m j i * (WP J i * Hj thueTape (2 * (J + i))) by
    ring, AddValuation.map_mul, v3_WHP J i (by omega)]
  have hw := v3_w3P_piv J n m j i hj h1 h2
  have he := (etaP_bounds J m i (by omega) h1.le).1
  refine le_trans ?_ (wt_add_le hw le_rfl)
  exact_mod_cast (by linarith : etaP J m + 1 + 85 * ((m : ℤ) - j) ≤
    85 * ((i : ℤ) - j) + etaP J i)

theorem v3_VP_wm (J n m : ℕ) (hm : 1 ≤ m) :
    vq 3 (VQP J (m + n) (w3P J n m m)) = ((etaP J m : ℤ) : WithTop ℤ) := by
  unfold VQP
  apply val_sum_eq_of_unique _ _ _ m (Finset.mem_range.2 (by omega))
  · rw [w3P_self, mul_one, v3_WHP J m (by omega)]
  · intro i hi him
    by_cases h1 : m < i
    · have := v3_termP_piv J n m m i le_rfl hm h1 (by simp at hi; omega)
      simpa using this
    · rw [w3P_free J n m m i (by omega) him, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_VP_w0 (J n m : ℕ) (hm : 1 ≤ m) :
    ((etaP J m + 1 : ℤ) : WithTop ℤ) ≤ vq 3 (VQP J (m + n) (w3P J n m 0)) := by
  unfold VQP
  apply AddValuation.map_le_sum
  intro i hi
  by_cases h1 : m < i
  · have := v3_termP_piv J n m 0 i (by omega) hm h1 (by simp at hi; omega)
    refine le_trans ?_ this
    exact_mod_cast (by omega : etaP J m + 1 ≤ etaP J m + 1 + 85 * ((m : ℤ) - (0 : ℕ)))
  · by_cases hi0 : i = 0
    · subst hi0
      rw [w3P_self, mul_one]
      by_cases hJ : J = 0
      · rw [WHP_zero J 0 (by omega), AddValuation.map_zero]; exact le_top
      · rw [v3_WHP J 0 (by omega)]
        have := (etaP_bounds J 0 m (by omega) (by omega)).2
        exact_mod_cast (by push_cast at this; linarith : etaP J m + 1 ≤ etaP J 0)
    · rw [w3P_free J n m 0 i (by omega) hi0, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_VP_wj (J n m j : ℕ) (hj : j ≤ m) (hm : 1 ≤ m) :
    ((etaP J m : ℤ) : WithTop ℤ) ≤ vq 3 (VQP J (m + n) (w3P J n m j)) := by
  unfold VQP
  apply AddValuation.map_le_sum
  intro i hi
  by_cases h1 : m < i
  · have := v3_termP_piv J n m j i hj hm h1 (by simp at hi; omega)
    refine le_trans ?_ this
    exact_mod_cast (by omega : etaP J m ≤ etaP J m + 1 + 85 * ((m : ℤ) - j))
  · by_cases hij : i = j
    · subst hij
      rw [w3P_self, mul_one]
      by_cases hJ : J + i = 0
      · rw [WHP_zero J i hJ, AddValuation.map_zero]; exact le_top
      · rw [v3_WHP J i (by omega)]
        have := (etaP_bounds J i m (by omega) hj).2
        exact_mod_cast (by linarith : etaP J m ≤ etaP J i)
    · rw [w3P_free J n m j i (by omega) hij, mul_zero, zero_mul, AddValuation.map_zero]
      exact le_top

theorem v3_VP_ker (J n m : ℕ) (hm : 1 ≤ m) (l : ℕ → ℤ)
    (hker : ∀ t < n, ∑ i ∈ range (m + n + 1), AP J t i * (l i : ℚ) = 0) :
    ((etaP J m : ℤ) : WithTop ℤ) ≤ vq 3 (VQP J (m + n) (fun i => (l i : ℚ))) := by
  have hdec := decomp3P J n m (fun i => (l i : ℚ)) hker
  rw [VQP_congr J (m + n) _ (fun i => ∑ j ∈ range (m + 1), (l j : ℚ) * w3P J n m j i) hdec,
    VQP_lin J (m + n) _ (fun j => (l j : ℚ)) (fun j i => w3P J n m j i)]
  apply AddValuation.map_le_sum
  intro j hj
  rw [AddValuation.map_mul]
  have := wt_add_le (vq_int_nonneg 3 (l j)) (v3_VP_wj J n m j (by simp at hj; omega) hm)
  simpa using this

theorem D3P_eq (J n m : ℕ) (hm : 1 ≤ m) : (D3P J n (m + n) : ℤ) = 7 - etaP J m := by
  unfold D3P etaP
  push_cast
  omega

theorem v2_UP_ge (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((-(D2P J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (UP J d l) := by
  apply AddValuation.map_le_sum
  intro j _
  rw [AddValuation.map_mul, v2_WP]
  refine le_trans ?_ (wt_add_le le_rfl (vq_int_nonneg 2 (l j)))
  have := Lj_mono J j d (by omega)
  exact_mod_cast (by unfold D2P; push_cast; omega :
    -((D2P J d : ℕ) : ℤ) ≤ -((40 * Lj J j : ℕ) : ℤ) + 0)

theorem v3_UQP_nonneg (J d : ℕ) (l : ℕ → ℚ) (h : ∀ i, 0 ≤ vq 3 (l i)) : 0 ≤ vq 3 (UQP J d l) := by
  apply AddValuation.map_le_sum
  intro i _
  rw [AddValuation.map_mul, v3_WP]
  have := add_le_add (show (0 : WithTop ℤ) ≤ (((32 * Lj J i : ℕ) : ℤ) : WithTop ℤ) by
    exact_mod_cast (Int.natCast_nonneg _)) (h i)
  simpa using this

theorem v3_UP_nonneg (J d : ℕ) (l : Fin (d + 1) → ℤ) : 0 ≤ vq 3 (UP J d l) := by
  rw [UP_eq]; exact v3_UQP_nonneg J d _ fun i => vq_int_nonneg 3 _

theorem xi_idP (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    (((imgMapP J d l).1 : ℚ) : ℚ_[2]) * xiSrc thueTape + (((imgMapP J d l).2 : ℚ) : ℚ_[2]) =
      -((cR : ℚ) : ℚ_[2]) * LamP J d l := by
  simp only [imgMapP, xiSrc, LamP]
  push_cast
  field_simp
  ring

theorem v2_LamP_ge (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerG J n d) :
    ((nuP J n : ℤ) : WithTop ℤ) ≤ vv 2 (LamP J d l) := by
  have hker := (mem_kerG_iff J n d l).1 hl
  have h1 := (v2_LamP_gamma J n d hn hd (extZ l) hker).1
  rw [nuZP_eq J n hn, ← LamP_eq] at h1
  exact h1

/-- The 2-adic congruence `v2(a xi + b) >= 11 + nu` on `Gamma`. -/
theorem v2_congP (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerG J n d) :
    ((11 + nuP J n : ℤ) : WithTop ℤ) ≤
      vv 2 ((((imgMapP J d l).1 : ℚ) : ℚ_[2]) * xiSrc thueTape + (((imgMapP J d l).2 : ℚ) : ℚ_[2])) := by
  rw [xi_idP, AddValuation.map_mul, AddValuation.map_neg]
  have h := v2_c; rw [vq_apply] at h
  rw [h]
  exact wt_add_le le_rfl (v2_LamP_ge n hn d hd J l hl)

theorem v2_bP_ge (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerG J n d) :
    ((-(D2P J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMapP J d l).2 := by
  have e : (((imgMapP J d l).2 : ℚ) : ℚ_[2]) =
      ((((imgMapP J d l).1 : ℚ) : ℚ_[2]) * xiSrc thueTape + (((imgMapP J d l).2 : ℚ) : ℚ_[2])) +
        (-(xiSrc thueTape * (((imgMapP J d l).1 : ℚ) : ℚ_[2]))) := by ring
  rw [vq_apply, e]
  refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
  · refine le_trans ?_ (v2_congP n hn d hd J l hl)
    exact_mod_cast (by have := nuP_nonneg J n; omega : -((D2P J d : ℕ) : ℤ) ≤ 11 + nuP J n)
  · rw [AddValuation.map_neg, AddValuation.map_mul]
    have ha : ((-(D2P J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMapP J d l).1 := by
      simp only [imgMapP]
      rw [AddValuation.map_mul, v2_27, zero_add]
      exact v2_UP_ge J d l
    have := wt_add_le (a := 0) (by simpa using v2_xi_nonneg thueTape) ha
    rw [vq_apply] at this
    simpa using this

theorem UQP_smul (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) : UQP J d (fun i => c * l i) = c * UQP J d l := by
  unfold UQP; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring

theorem VQP_smul (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) :
    VQP J d (fun i => c * l i) = c * VQP J d l := by
  unfold VQP; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring

theorem LamQP_smul (J d : ℕ) (c : ℚ) (l : ℕ → ℚ) :
    LamQP J d (fun i => c * l i) = ((c : ℚ) : ℚ_[2]) * LamQP J d l := by
  unfold LamQP; rw [UQP_smul, VQP_smul]; push_cast; ring

theorem det_imgP (J d : ℕ) (y1 y2 : Fin (d + 1) → ℤ) :
    ((((imgMapP J d y1).1 * (imgMapP J d y2).2 - (imgMapP J d y2).1 * (imgMapP J d y1).2 : ℚ)
      : ℚ_[2])) = 27 * ((cR : ℚ) : ℚ_[2]) *
        (((UP J d y2 : ℚ) : ℚ_[2]) * LamP J d y1 - ((UP J d y1 : ℚ) : ℚ_[2]) * LamP J d y2) := by
  simp only [imgMapP, LamP]
  push_cast
  ring

theorem elems2P (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ y1 ∈ kerG J n d, ∃ y2 ∈ kerG J n d,
      vq 2 (imgMapP J d y1).1 = ((-(D2P J d : ℤ) : ℤ) : WithTop ℤ) ∧
      vq 2 ((imgMapP J d y1).1 * (imgMapP J d y2).2 - (imgMapP J d y2).1 * (imgMapP J d y1).2)
        = ((11 + nuP J n - D2P J d : ℤ) : WithTop ℤ) := by
  obtain ⟨m, -, hm2, Y, hY⟩ := exists_y2P J n d
  have hU : ∀ j, n ≤ j → j ≤ d → UP J d (Y j) = m * UQP J d (gvP J n j) := by
    intro j h1 h2
    rw [UP_eq, UQP_congr J d _ (fun i => (m : ℚ) * gvP J n j i) (hY j h1 h2).2, UQP_smul]
  have hL : ∀ j, n ≤ j → j ≤ d → LamP J d (Y j) = ((m : ℚ) : ℚ_[2]) * LamQP J d (gvP J n j) := by
    intro j h1 h2
    rw [LamP_eq, LamQP_congr J d _ (fun i => (m : ℚ) * gvP J n j i) (hY j h1 h2).2, LamQP_smul]
  have hm : vq 2 (m : ℚ) = 0 := by
    have := vq_int_unit 2 (m : ℤ) (by exact_mod_cast hm2); simpa using this
  refine ⟨Y d, (hY d (by omega) le_rfl).1, Y n, (hY n le_rfl (by omega)).1, ?_, ?_⟩
  · simp only [imgMapP]
    rw [AddValuation.map_mul, v2_27, zero_add, hU d (by omega) le_rfl, AddValuation.map_mul, hm,
      zero_add, v2_UP_gv J n d d (by omega) le_rfl]
    rfl
  · rw [vq_apply, det_imgP, hU d (by omega) le_rfl, hU n le_rfl (by omega), hL d (by omega) le_rfl,
      hL n le_rfl (by omega)]
    have e : ((((m : ℚ) * UQP J d (gvP J n n) : ℚ)) : ℚ_[2]) * (((m : ℚ) : ℚ_[2]) *
        LamQP J d (gvP J n d)) - (((m * UQP J d (gvP J n d) : ℚ)) : ℚ_[2]) *
        (((m : ℚ) : ℚ_[2]) * LamQP J d (gvP J n n)) =
        (((m : ℚ) ^ 2 : ℚ) : ℚ_[2]) * (-(((UQP J d (gvP J n d) : ℚ) : ℚ_[2]) *
          LamQP J d (gvP J n n)) + ((UQP J d (gvP J n n) : ℚ) : ℚ_[2]) *
          LamQP J d (gvP J n d)) := by push_cast; ring
    rw [e]
    have hc := v2_c; rw [vq_apply] at hc
    have hm' : vv 2 (((m : ℚ) ^ 2 : ℚ) : ℚ_[2]) = 0 := by
      rw [← vq_apply, AddValuation.map_pow, hm, nsmul_zero]
    have h27 : vv 2 (27 : ℚ_[2]) = 0 := by have := v2_27; rw [vq_apply] at this; simpa using this
    have hT2 : vv 2 (-(((UQP J d (gvP J n d) : ℚ) : ℚ_[2]) * LamQP J d (gvP J n n))) =
        ((nuP J n - D2P J d : ℤ) : WithTop ℤ) := by
      rw [AddValuation.map_neg, AddValuation.map_mul, ← vq_apply, v2_UP_gv J n d d (by omega) le_rfl,
        v2_LamP_gv J n d n hn le_rfl (by omega), show tauJP J n n - gamP J n = nuZP J n from rfl,
        nuZP_eq J n hn, ← WithTop.coe_add]
      congr 1; unfold D2P; push_cast; ring
    have hT1 : ((nuP J n - D2P J d + 1 : ℤ) : WithTop ℤ) ≤
        vv 2 (((UQP J d (gvP J n n) : ℚ) : ℚ_[2]) * LamQP J d (gvP J n d)) := by
      rw [AddValuation.map_mul, ← vq_apply, v2_UP_gv J n d n le_rfl (by omega),
        v2_LamP_gv J n d d hn (by omega) le_rfl, ← WithTop.coe_add]
      refine WithTop.coe_le_coe.2 ?_
      have h1 := KjP_ge J n d hn (by omega)
      have h2 := nuZP_eq J n hn
      have h3 := Lj_mono J n d (by omega)
      unfold nuZP at h2
      unfold D2P
      push_cast
      omega
    rw [AddValuation.map_mul, AddValuation.map_mul, AddValuation.map_mul, h27, hc, hm',
      AddValuation.map_add_eq_of_lt_left, hT2]
    · rw [zero_add, zero_add, ← WithTop.coe_add]
      congr 1; ring
    · rw [hT2]; exact lt_of_lt_of_le (by exact_mod_cast Int.lt_succ _) hT1

theorem v3_bP_ge (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ)
    (l : Fin (d + 1) → ℤ) (hl : l ∈ kerG J n d) :
    ((-(D3P J n d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 3 (imgMapP J d l).2 := by
  obtain ⟨m, rfl⟩ : ∃ m, d = m + n := ⟨d - n, by omega⟩
  have hm : 1 ≤ m := by omega
  have hker := (mem_kerG_iff J n (m + n) l).1 hl
  have hV := v3_VP_ker J n m hm (extZ l) hker
  rw [← VP_eq] at hV
  simp only [imgMapP]
  refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
  · rw [AddValuation.map_mul, v3_35, zero_add]
    refine le_trans ?_ (v3_UP_nonneg J (m + n) l)
    exact_mod_cast (by omega : -((D3P J n (m + n) : ℕ) : ℤ) ≤ 0)
  · rw [AddValuation.map_mul, v3_c]
    have := wt_add_le (le_refl ((-7 : ℤ) : WithTop ℤ)) hV
    refine le_trans ?_ this
    have := D3P_eq J n m hm
    exact_mod_cast (by omega : -((D3P J n (m + n) : ℕ) : ℤ) ≤ -7 + etaP J m)

theorem exists_y3P (J n m : ℕ) :
    ∃ k : ℕ, 0 < k ∧ ¬ 3 ∣ k ∧ ∃ Y : ℕ → Fin (m + n + 1) → ℤ, ∀ j ≤ m,
      Y j ∈ kerG J n (m + n) ∧ ∀ i ≤ m + n, (extZ (Y j) i : ℚ) = k * w3P J n m j i := by
  classical
  obtain ⟨k, hk0, hz, hp⟩ := exists_scale ((range (m + 1)) ×ˢ (range (m + n + 1)))
    (fun a => w3P J n m a.1 a.2)
  have h3 : ¬ 3 ∣ k := hp 3 (fun a ha => by
    rw [← vq_nonneg_iff]
    exact v3_w3P_nonneg J n m a.1 a.2 (by simp at ha; omega))
  choose! Z hZ using hz
  refine ⟨k, hk0, h3, fun j => finV (m + n) (fun i => Z (j, i)), fun j hj => ?_⟩
  have hv : ∀ i ≤ m + n, (extZ (finV (m + n) (fun i => Z (j, i))) i : ℚ) = k * w3P J n m j i := by
    intro i hi
    rw [extZ_finV (m + n) _ i hi]
    exact hZ (j, i) (by simp; omega)
  refine ⟨?_, hv⟩
  rw [mem_kerG_iff]
  intro t ht
  rw [Finset.sum_congr rfl fun i hi => by
    rw [hv i (by simp at hi; omega)]]
  have := w3P_ker J n m j t hj ht
  calc ∑ i ∈ range (m + n + 1), AP J t i * (k * w3P J n m j i)
      = k * ∑ i ∈ range (m + n + 1), AP J t i * w3P J n m j i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    _ = 0 := by rw [this, mul_zero]

theorem elems3P (n : ℕ) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    ∃ y3 ∈ kerG J n d, ∃ y4 ∈ kerG J n d,
      vq 3 (imgMapP J d y3).1 = ((3 : ℤ) : WithTop ℤ) ∧
      ((-(D3P J n d : ℤ) + 1 : ℤ) : WithTop ℤ) ≤ vq 3 (imgMapP J d y3).2 ∧
      vq 3 (imgMapP J d y4).2 = ((-(D3P J n d : ℤ) : ℤ) : WithTop ℤ) := by
  obtain ⟨m, rfl⟩ : ∃ m, d = m + n := ⟨d - n, by omega⟩
  have hm : 1 ≤ m := by omega
  have hD := D3P_eq J n m hm
  have hD22 : 53 ≤ D3P J n (m + n) := by unfold D3P; omega
  obtain ⟨k, -, hk3, Y, hY⟩ := exists_y3P J n m
  have hU : ∀ j ≤ m, UP J (m + n) (Y j) = k * UQP J (m + n) (w3P J n m j) := by
    intro j hj
    rw [UP_eq, UQP_congr J (m + n) _ (fun i => (k : ℚ) * w3P J n m j i) (hY j hj).2, UQP_smul]
  have hV : ∀ j ≤ m, VP J (m + n) (Y j) = k * VQP J (m + n) (w3P J n m j) := by
    intro j hj
    rw [VP_eq, VQP_congr J (m + n) _ (fun i => (k : ℚ) * w3P J n m j i) (hY j hj).2, VQP_smul]
  have hk : vq 3 (k : ℚ) = 0 := by
    have := vq_int_unit 3 (k : ℤ) (by exact_mod_cast hk3); simpa using this
  have hb : ∀ j ≤ m, (imgMapP J (m + n) (Y j)).2 =
      k * (35 * UQP J (m + n) (w3P J n m j) + cR * VQP J (m + n) (w3P J n m j)) := by
    intro j hj; simp only [imgMapP]; rw [hU j hj, hV j hj]; ring
  have hUn : ∀ j ≤ m, 0 ≤ vq 3 (35 * UQP J (m + n) (w3P J n m j)) := by
    intro j hj
    rw [AddValuation.map_mul, v3_35, zero_add]
    exact v3_UQP_nonneg J (m + n) _ fun i => v3_w3P_nonneg J n m j i hj
  refine ⟨Y 0, (hY 0 (by omega)).1, Y m, (hY m le_rfl).1, ?_, ?_, ?_⟩
  · simp only [imgMapP]
    rw [hU 0 (by omega), AddValuation.map_mul, AddValuation.map_mul, v3_27, hk, v3_UP_w0]
    rfl
  · rw [hb 0 (by omega), AddValuation.map_mul, hk, zero_add]
    refine le_trans (le_min ?_ ?_) (AddValuation.map_add _ _ _)
    · refine le_trans ?_ (hUn 0 (by omega))
      exact_mod_cast (by omega : -((D3P J n (m + n) : ℕ) : ℤ) + 1 ≤ 0)
    · rw [AddValuation.map_mul, v3_c]
      refine le_trans ?_ (wt_add_le le_rfl (v3_VP_w0 J n m hm))
      exact_mod_cast (by omega : -((D3P J n (m + n) : ℕ) : ℤ) + 1 ≤ -7 + (etaP J m + 1))
  · rw [hb m le_rfl, AddValuation.map_mul, hk, zero_add, add_comm,
      AddValuation.map_add_eq_of_lt_left]
    · rw [AddValuation.map_mul, v3_c, v3_VP_wm J n m hm, ← WithTop.coe_add]
      congr 1; omega
    · rw [AddValuation.map_mul, v3_c, v3_VP_wm J n m hm, ← WithTop.coe_add]
      refine lt_of_lt_of_le ?_ (hUn m le_rfl)
      exact_mod_cast (by omega : -7 + etaP J m < 0)

theorem IsS_WP (J j : ℕ) : IsS (WP J j) := by
  have : (Qp : ℚ)⁻¹ = ((3 : ℚ) ^ 8 * (2⁻¹) ^ 10) ^ 4 := by norm_num [Qp, qR]
  rw [WP, ← inv_pow, this]
  exact ((((IsS.int 3).pow _).mul (IsS.inv_two.pow _)).pow _).pow _

theorem IsS_imgP (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    IsS (imgMapP J d l).1 ∧ IsS (imgMapP J d l).2 := by
  have hU : IsS (UP J d l) := IsS.sum _ _ fun j _ => (IsS_WP J j).mul (IsS.int _)
  have hV : IsS (VP J d l) :=
    IsS.sum _ _ fun j _ => ((IsS_WP J j).mul (IsS.int _)).mul (IsS_H thueTape _)
  have h27 : IsS 27 := by simpa using IsS.int 27
  have h35 : IsS 35 := by simpa using IsS.int 35
  exact ⟨h27.mul hU, (h35.mul hU).add (IsS_c.mul hV)⟩

/-- `imgMapP` as a `Z`-linear map. -/
def imgLinP (J d : ℕ) : (Fin (d + 1) → ℤ) →ₗ[ℤ] ℚ × ℚ where
  toFun := imgMapP J d
  map_add' := by
    intro a b
    simp only [imgMapP, UP, VP, Pi.add_apply, Int.cast_add, mul_add, add_mul,
      Finset.sum_add_distrib, Prod.mk_add_mk]
    ext <;> simp only <;> ring
  map_smul' := by
    intro m a
    simp only [imgMapP, UP, VP, Prod.smul_mk, RingHom.id_apply, Pi.smul_apply,
      smul_eq_mul, Int.cast_mul, zsmul_eq_mul, Finset.mul_sum, mul_add]
    rw [Prod.mk.injEq]
    refine ⟨?_, ?_⟩
    · exact Finset.sum_congr rfl fun j _ => by ring
    · rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun j _ => by ring

theorem v2_aP_ge (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((-(D2P J d : ℤ) : ℤ) : WithTop ℤ) ≤ vq 2 (imgMapP J d l).1 := by
  simp only [imgMapP]
  rw [AddValuation.map_mul, v2_27, zero_add]
  exact v2_UP_ge J d l

theorem v3_aP_ge (J d : ℕ) (l : Fin (d + 1) → ℤ) :
    ((3 : ℤ) : WithTop ℤ) ≤ vq 3 (imgMapP J d l).1 := by
  simp only [imgMapP]
  rw [AddValuation.map_mul, v3_27]
  have := wt_add_le (b := 0) (le_refl ((3 : ℤ) : WithTop ℤ))
    (by exact_mod_cast v3_UP_nonneg J d l)
  simpa using this

theorem denom_leastP (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    IsLeast {N | IsCommonDenomP J n d N} (2 ^ D2P J d * 3 ^ D3P J n d) := by
  obtain ⟨hN2, hN3⟩ := vN0 (D2P J d) (D3P J n d)
  constructor
  · refine ⟨by positivity, fun l hl => ?_⟩
    obtain ⟨hSa, hSb⟩ := IsS_imgP J d l
    have hNS : IsS ((2 ^ D2P J d * 3 ^ D3P J n d : ℕ) : ℚ) :=
      ⟨0, ((2 ^ D2P J d * 3 ^ D3P J n d : ℕ) : ℤ), by rw [pow_zero, mul_one, Int.cast_natCast]⟩
    constructor
    · apply int_of_IsS _ (hNS.mul hSa)
      · rw [AddValuation.map_mul, hN2]
        refine le_trans ?_ (wt_add_le le_rfl (v2_aP_ge J d l))
        simp
      · rw [AddValuation.map_mul, hN3]
        refine le_trans ?_ (wt_add_le le_rfl (v3_aP_ge J d l))
        exact_mod_cast (by omega : (0 : ℤ) ≤ (D3P J n d : ℤ) + 3)
    · apply int_of_IsS _ (hNS.mul hSb)
      · rw [AddValuation.map_mul, hN2]
        refine le_trans ?_ (wt_add_le le_rfl (v2_bP_ge n hn d hd J l hl))
        simp
      · rw [AddValuation.map_mul, hN3]
        refine le_trans ?_ (wt_add_le le_rfl (v3_bP_ge n d hd J l hl))
        simp
  · rintro N' ⟨hpos, hN'⟩
    obtain ⟨y1, hy1, y2, hy2, ha1, -⟩ := elems2P n hn d hd J
    obtain ⟨y3, hy3, y4, hy4, -, -, hb4⟩ := elems3P n d hd J
    obtain ⟨⟨z1, hz1⟩, -⟩ := hN' y1 hy1
    obtain ⟨-, ⟨z4, hz4⟩⟩ := hN' y4 hy4
    have h2 : 2 ^ D2P J d ∣ N' := by
      have hv : 0 ≤ vq 2 (z1 : ℚ) := vq_int_nonneg 2 z1
      rw [hz1, AddValuation.map_mul, ha1] at hv
      have := wt_sub_le (vq 2 (N' : ℚ)) (-(D2P J d : ℤ)) 0 (by exact_mod_cast hv)
      have h := (vq_ge_iff_dvd 2 (N' : ℤ) (D2P J d)).1 (by simpa using this)
      exact_mod_cast h
    have h3 : 3 ^ D3P J n d ∣ N' := by
      have hv : 0 ≤ vq 3 (z4 : ℚ) := vq_int_nonneg 3 z4
      rw [hz4, AddValuation.map_mul, hb4] at hv
      have := wt_sub_le (vq 3 (N' : ℚ)) (-(D3P J n d : ℤ)) 0 (by exact_mod_cast hv)
      have h := (vq_ge_iff_dvd 3 (N' : ℤ) (D3P J n d)).1 (by simpa using this)
      exact_mod_cast h
    have hcop : Nat.Coprime (2 ^ D2P J d) (3 ^ D3P J n d) := Nat.Coprime.pow _ _ (by norm_num)
    exact Nat.le_of_dvd hpos (hcop.mul_dvd_of_dvd_of_dvd h2 h3)

theorem imgMapP_add (J d : ℕ) (l1 l2 : Fin (d + 1) → ℤ) :
    imgMapP J d (l1 + l2) = imgMapP J d l1 + imgMapP J d l2 :=
  (imgLinP J d).map_add l1 l2

theorem imgMapP_smul (J d : ℕ) (z : ℤ) (l : Fin (d + 1) → ℤ) :
    imgMapP J d (z • l) = z • imgMapP J d l :=
  (imgLinP J d).map_smul z l

theorem rank_twoP (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ) :
    Module.finrank ℤ ((kerG J n d).map (imgLinP J d)) = 2 := by
  obtain ⟨y1, hy1, y2, hy2, -, hdet⟩ := elems2P n hn d hd J
  have hdet0 : (imgMapP J d y1).1 * (imgMapP J d y2).2 -
      (imgMapP J d y2).1 * (imgMapP J d y1).2 ≠ 0 := by
    intro h; rw [h, AddValuation.map_zero] at hdet; exact WithTop.top_ne_coe hdet
  apply le_antisymm
  · let P := (kerG J n d).map (imgLinP J d)
    let b := Module.Free.chooseBasis ℤ P
    have hli : LinearIndependent ℤ (P.subtype ∘ b) :=
      b.linearIndependent.map' P.subtype (Submodule.ker_subtype P)
    have hliQ : LinearIndependent ℚ (P.subtype ∘ b) :=
      (LinearIndependent.iff_fractionRing ℤ ℚ).1 hli
    have := hliQ.fintype_card_le_finrank
    rw [Module.finrank_eq_card_chooseBasisIndex]
    simpa using this
  · have hv : LinearIndependent ℤ ![(⟨imgMapP J d y1, ⟨y1, hy1, rfl⟩⟩ :
        (kerG J n d).map (imgLinP J d)), ⟨imgMapP J d y2, ⟨y2, hy2, rfl⟩⟩] := by
      rw [LinearIndependent.pair_iff]
      intro s t hst
      have h := congrArg Subtype.val hst
      simp only [Submodule.coe_add, Submodule.coe_smul, ZeroMemClass.coe_zero] at h
      have h1 := congrArg Prod.fst h
      have h2 := congrArg Prod.snd h
      simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
        Prod.fst_zero, Prod.snd_zero] at h1 h2
      simp only [zsmul_eq_mul] at h1 h2
      have hs : (s : ℚ) * ((imgMapP J d y1).1 * (imgMapP J d y2).2 -
          (imgMapP J d y2).1 * (imgMapP J d y1).2) = 0 := by
        linear_combination (imgMapP J d y2).2 * h1 - (imgMapP J d y2).1 * h2
      have ht : (t : ℚ) * ((imgMapP J d y1).1 * (imgMapP J d y2).2 -
          (imgMapP J d y2).1 * (imgMapP J d y1).2) = 0 := by
        linear_combination (imgMapP J d y1).1 * h2 - (imgMapP J d y1).2 * h1
      exact ⟨by exact_mod_cast (mul_eq_zero.1 hs).resolve_right hdet0,
        by exact_mod_cast (mul_eq_zero.1 ht).resolve_right hdet0⟩
    have := hv.fintype_card_le_finrank
    simpa using this

theorem span_image_eq (J n d : ℕ) :
    Submodule.span ℤ ((imgMapP J d) '' (kerG J n d : Set (Fin (d + 1) → ℤ))) =
      (kerG J n d).map (imgLinP J d) := by
  rw [show ((imgMapP J d) '' (kerG J n d : Set (Fin (d + 1) → ℤ))) =
    (((kerG J n d).map (imgLinP J d) : Submodule ℤ (ℚ × ℚ)) : Set (ℚ × ℚ)) from
      (Submodule.map_coe (imgLinP J d) (kerG J n d)).symm]
  exact Submodule.span_eq _

theorem claim : statement := by
  refine ⟨fun k => ⟨gP_eq k, bP_eq k, bP_rec k⟩, ?_⟩
  intro n hn d hd J
  refine ⟨finrank_kerG J n d hd, coord_ideal n d hd J, fun l hl => lam_partP n hn d hd J l hl,
    denom_leastP n hn d hd J, ?_⟩
  rw [span_image_eq]
  exact rank_twoP n hn d hd J

end Collatz.L11198
