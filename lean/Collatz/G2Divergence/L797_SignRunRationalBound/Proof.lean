/-
Collatz/G2Divergence/L797_SignRunRationalBound/Proof.lean -- proof of claim L797.

Wiki claim: wiki/theory/g2_divergence/L797_sign_run_rational_bound (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The point and the series: `‖alpha‖ = 2^-7` (`norm_alpha`), the integer
  series `ser c = ∑' m, c m * alpha ^ m` is summable with sum in `Z_2`
  (`summable_ser`, `norm_ser_le_one`), splits at any index (`ser_split`),
  and a first nonzero coefficient of valuation at most 6 is its unique
  term of least norm (`norm_ser_lead`).
* Step 1 (the peel is integral): the tails `tail a j` obey
  `tail a j = a j + alpha * tail a (j+1)`; the integers
  `peelNum = 128^j * v * tail a j` have norm at most `2^(-7j)`, so
  `128^j` divides them and the peel `w_j = peel` is an integer with
  `w_j = v * tail a j` (`peel_cast`) and `128 w_{j+1} = 243 (w_j - v a_j)`
  (`peel_succ`).
* Step 2 (growth): `128^j (115|w_j| + 243|v|) <= 243^j (115|u| + 243|v|)`
  (`peel_growth`).
* Step 3 (valuation): the relation combination `S = ∑ eps_t w_{i_t}` is
  `v * ser c` (`relSum_cast`), a nonzero integer divisible by
  `2^(7R + v_2(c_R))`.
* Step 4 (size) and clause (a): `relation_bound`; the automatic valuation
  bound from `|c_R| <= W` (`valuation_automatic`).
* Clause (b): a sign run is the two-term relation run `signRunData` with
  weights `(1, -sigma)`, `W = 2` and `c_R = ±2` (`signRun_isRelationRun`);
  clause (a) then gives the bound after `log_2` (`sign_run_bound`).
* Clause (c): a rational value `num/den` bounds every score.
-/
import Collatz.G2Divergence.L797_SignRunRationalBound.Statement

namespace Collatz.L797

/-! ### The point `alpha` and integer series -/

theorem norm_128 : ‖(128 : ℚ_[2])‖ = 2⁻¹ ^ 7 := by
  have h : (128 : ℚ_[2]) = ((2 : ℕ) : ℚ_[2]) ^ 7 := by norm_num
  rw [h, norm_pow, Padic.norm_p]
  norm_num

theorem norm_243 : ‖(243 : ℚ_[2])‖ = 1 := by
  have h := PadicInt.norm_int_lt_one_iff_dvd (p := 2) 243
  have h1 := PadicInt.norm_le_one ((243 : ℤ) : ℤ_[2])
  have h2 : ¬ ‖((243 : ℤ) : ℤ_[2])‖ < 1 := by rw [h]; norm_num
  have h3 : ‖((243 : ℤ) : ℤ_[2])‖ = 1 := le_antisymm h1 (not_lt.mp h2)
  rw [PadicInt.norm_def] at h3
  push_cast at h3
  exact h3

theorem norm_alpha : ‖alpha‖ = 2⁻¹ ^ 7 := by
  rw [alpha, norm_div, norm_128, norm_243, div_one]

theorem norm_alpha_lt_one : ‖alpha‖ < 1 := by
  rw [norm_alpha]
  norm_num

theorem norm_alpha_pos : 0 < ‖alpha‖ := by
  rw [norm_alpha]
  norm_num

theorem alpha_mul_243 : alpha * 243 = 128 := by
  rw [alpha]
  norm_num

/-- `‖k‖ <= 2^-n` iff `2^n` divides `k`, for an integer `k`. -/
theorem norm_int_le_iff (k : ℤ) (n : ℕ) :
    ‖(k : ℚ_[2])‖ ≤ 2⁻¹ ^ n ↔ (2 : ℤ) ^ n ∣ k := by
  have h := Padic.norm_int_le_pow_iff_dvd (p := 2) k n
  rw [zpow_neg, zpow_natCast] at h
  push_cast at h
  rw [inv_pow]
  exact h

/-- The 2-adic series of an integer sequence at `alpha`. -/
noncomputable def ser (c : ℕ → ℤ) : ℚ_[2] :=
  ∑' m, (c m : ℚ_[2]) * alpha ^ m

theorem norm_term_le (c : ℕ → ℤ) (m : ℕ) :
    ‖(c m : ℚ_[2]) * alpha ^ m‖ ≤ ‖alpha‖ ^ m := by
  rw [norm_mul, norm_pow]
  exact mul_le_of_le_one_left (by positivity) (Padic.norm_int_le_one _)

theorem summable_ser (c : ℕ → ℤ) : Summable (fun m => (c m : ℚ_[2]) * alpha ^ m) :=
  Summable.of_norm_bounded (summable_geometric_of_lt_one (norm_nonneg _) norm_alpha_lt_one)
    (norm_term_le c)

theorem norm_ser_le_one (c : ℕ → ℤ) : ‖ser c‖ ≤ 1 :=
  IsUltrametricDist.norm_tsum_le_of_forall_le fun m =>
    (norm_term_le c m).trans (pow_le_one₀ (norm_nonneg _) norm_alpha_lt_one.le)

theorem ser_split (c : ℕ → ℤ) (n : ℕ) :
    ser c = ∑ m ∈ Finset.range n, (c m : ℚ_[2]) * alpha ^ m +
      alpha ^ n * ser (fun m => c (m + n)) := by
  unfold ser
  rw [← (summable_ser c).sum_add_tsum_nat_add n, ← tsum_mul_left]
  congr 1
  exact tsum_congr fun m => by rw [pow_add]; ring

theorem ser_succ (c : ℕ → ℤ) : ser c = c 0 + alpha * ser (fun m => c (m + 1)) := by
  rw [ser_split c 1]
  simp

/-- A first nonzero coefficient `c R` not divisible by `2^7` is the unique
term of least norm. -/
theorem norm_ser_lead (c : ℕ → ℤ) (R : ℕ) (hz : ∀ m, m < R → c m = 0)
    (hc : ¬ (2 : ℤ) ^ 7 ∣ c R) : ‖ser c‖ = ‖(c R : ℚ_[2])‖ * ‖alpha‖ ^ R := by
  rw [ser_split c (R + 1), Finset.sum_range_succ,
    Finset.sum_eq_zero (fun m hm => by simp [hz m (Finset.mem_range.mp hm)]), zero_add]
  have hcR : 2⁻¹ ^ 7 < ‖(c R : ℚ_[2])‖ := by
    by_contra h
    exact hc ((norm_int_le_iff _ _).mp (not_lt.mp h))
  have hlead : ‖(c R : ℚ_[2]) * alpha ^ R‖ = ‖(c R : ℚ_[2])‖ * ‖alpha‖ ^ R := by
    rw [norm_mul, norm_pow]
  have htail : ‖alpha ^ (R + 1) * ser (fun m => c (m + (R + 1)))‖ ≤ ‖alpha‖ ^ (R + 1) := by
    rw [norm_mul, norm_pow]
    exact mul_le_of_le_one_right (by positivity) (norm_ser_le_one _)
  have hlt : ‖alpha ^ (R + 1) * ser (fun m => c (m + (R + 1)))‖ <
      ‖(c R : ℚ_[2]) * alpha ^ R‖ := by
    rw [hlead]
    calc _ ≤ ‖alpha‖ ^ (R + 1) := htail
      _ = ‖alpha‖ * ‖alpha‖ ^ R := by ring
      _ < ‖(c R : ℚ_[2])‖ * ‖alpha‖ ^ R :=
        mul_lt_mul_of_pos_right (norm_alpha ▸ hcR) (pow_pos norm_alpha_pos R)
  rw [IsUltrametricDist.norm_add_eq_max_of_norm_ne_norm hlt.ne', max_eq_left hlt.le, hlead]

/-! ### Step 1: the peel is integral -/

/-- `T_j = sum_{m>=0} a_{j+m} alpha^m`. -/
noncomputable def tail (a : ℕ → ℤ) (j : ℕ) : ℚ_[2] :=
  ser (fun m => a (j + m))

theorem F2_eq_tail (a : ℕ → ℤ) : F2 a = tail a 0 := by
  simp [F2, tail, ser]

theorem tail_succ (a : ℕ → ℤ) (j : ℕ) : tail a j = a j + alpha * tail a (j + 1) := by
  rw [tail, ser_succ, tail]
  simp only [add_zero]
  congr 3
  funext m
  congr 1
  omega

/-- `128^j w_j`, an integer combination of `u` and `v`. -/
def peelNum (a : ℕ → ℤ) (u v : ℤ) : ℕ → ℤ
  | 0 => u
  | j + 1 => 243 * (peelNum a u v j - v * a j * 128 ^ j)

theorem peelNum_cast {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (j : ℕ) : (peelNum a u v j : ℚ_[2]) = 128 ^ j * v * tail a j := by
  induction j with
  | zero =>
    have hv' : (v : ℚ_[2]) ≠ 0 := Int.cast_ne_zero.mpr hv
    rw [← F2_eq_tail, hF]
    simp only [peelNum, pow_zero, one_mul]
    field_simp
  | succ j ih =>
    simp only [peelNum]
    push_cast
    rw [ih, tail_succ a j]
    linear_combination (128 ^ j * (v : ℚ_[2]) * tail a (j + 1)) * alpha_mul_243

theorem norm_tail_le_one (a : ℕ → ℤ) (j : ℕ) : ‖tail a j‖ ≤ 1 :=
  norm_ser_le_one _

theorem pow_dvd_peelNum {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (j : ℕ) : (128 : ℤ) ^ j ∣ peelNum a u v j := by
  have hn : ‖(peelNum a u v j : ℚ_[2])‖ ≤ 2⁻¹ ^ (7 * j) := by
    rw [peelNum_cast hv hF, norm_mul, norm_mul, norm_pow, norm_128, ← pow_mul]
    have h1 := Padic.norm_int_le_one (p := 2) v
    have h2 := norm_tail_le_one a j
    have h3 : (0 : ℝ) ≤ (2⁻¹ : ℝ) ^ (7 * j) := by positivity
    calc _ ≤ (2⁻¹ : ℝ) ^ (7 * j) * 1 * 1 := by gcongr
      _ = _ := by ring
  have h := (norm_int_le_iff _ _).mp hn
  rw [pow_mul] at h
  norm_num at h
  exact h

/-- The peel `w_j = v T_j`, an integer. -/
def peel (a : ℕ → ℤ) (u v : ℤ) (j : ℕ) : ℤ :=
  peelNum a u v j / 128 ^ j

theorem mul_peel {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (j : ℕ) : 128 ^ j * peel a u v j = peelNum a u v j :=
  Int.mul_ediv_cancel' (pow_dvd_peelNum hv hF j)

theorem peel_cast {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (j : ℕ) : (peel a u v j : ℚ_[2]) = v * tail a j := by
  have h := congrArg (fun z : ℤ => (z : ℚ_[2])) (mul_peel hv hF j)
  simp only [Int.cast_mul, Int.cast_pow, peelNum_cast hv hF] at h
  have h128 : (128 : ℚ_[2]) ^ j ≠ 0 := pow_ne_zero _ (by norm_num)
  apply mul_left_cancel₀ h128
  push_cast at h
  linear_combination h

theorem peel_zero (a : ℕ → ℤ) (u v : ℤ) : peel a u v 0 = u := by
  simp [peel, peelNum]

theorem peel_succ {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (j : ℕ) : 128 * peel a u v (j + 1) = 243 * (peel a u v j - v * a j) := by
  have h1 := mul_peel hv hF (j + 1)
  have h0 := mul_peel hv hF j
  simp only [peelNum] at h1
  have h128 : (128 : ℤ) ^ j ≠ 0 := pow_ne_zero _ (by norm_num)
  apply mul_left_cancel₀ h128
  rw [← h0] at h1
  linear_combination h1

/-! ### Step 2: growth -/

theorem peel_growth {a : ℕ → ℤ} (ha : IsSignSeq a) {u v : ℤ} (hv : v ≠ 0)
    (hF : F2 a = (u : ℚ_[2]) / v) (j : ℕ) :
    128 ^ j * (115 * |peel a u v j| + 243 * |v|) ≤ 243 ^ j * (115 * |u| + 243 * |v|) := by
  induction j with
  | zero => simp [peel_zero]
  | succ j ih =>
    have h1 : 128 * |peel a u v (j + 1)| = 243 * |peel a u v j - v * a j| := by
      have := congrArg (fun z : ℤ => |z|) (peel_succ hv hF j)
      simpa [abs_mul] using this
    have hva : |v * a j| = |v| := by
      rcases ha j with h | h <;> simp [h]
    have h2 : |peel a u v j - v * a j| ≤ |peel a u v j| + |v| := by
      have := abs_sub (peel a u v j) (v * a j)
      rwa [hva] at this
    have h3 : 128 * |peel a u v (j + 1)| ≤ 243 * (|peel a u v j| + |v|) := by
      rw [h1]
      gcongr
    calc (128 : ℤ) ^ (j + 1) * (115 * |peel a u v (j + 1)| + 243 * |v|)
        = 128 ^ j * (115 * (128 * |peel a u v (j + 1)|) + 243 * 128 * |v|) := by ring
      _ ≤ 128 ^ j * (115 * (243 * (|peel a u v j| + |v|)) + 243 * 128 * |v|) := by gcongr
      _ = 243 * (128 ^ j * (115 * |peel a u v j| + 243 * |v|)) := by ring
      _ ≤ 243 * (243 ^ j * (115 * |u| + 243 * |v|)) := by gcongr
      _ = 243 ^ (j + 1) * (115 * |u| + 243 * |v|) := by ring

/-! ### Step 3: valuation of the relation combination -/

theorem ser_coeff (a : ℕ → ℤ) (r : RunData) :
    ser (r.coeff a) = ∑ t, (r.eps t : ℚ_[2]) * tail a (r.pos t) := by
  unfold ser tail ser RunData.coeff
  simp_rw [← tsum_mul_left]
  rw [← Summable.tsum_finsetSum (fun t _ => (summable_ser _).mul_left _)]
  refine tsum_congr fun m => ?_
  push_cast
  rw [Finset.sum_mul]
  exact Finset.sum_congr rfl fun t _ => by ring

/-- `S = sum_t eps_t w_{i_t}`. -/
def relSum (a : ℕ → ℤ) (u v : ℤ) (r : RunData) : ℤ :=
  ∑ t, r.eps t * peel a u v (r.pos t)

theorem relSum_cast {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    (r : RunData) : (relSum a u v r : ℚ_[2]) = v * ser (r.coeff a) := by
  rw [ser_coeff, relSum, Finset.mul_sum]
  push_cast
  exact Finset.sum_congr rfl fun t _ => by rw [peel_cast hv hF]; ring

theorem relSum_dvd {a : ℕ → ℤ} {u v : ℤ} (hv : v ≠ 0) (hF : F2 a = (u : ℚ_[2]) / v)
    {r : RunData} (hr : IsRelationRun a r) :
    relSum a u v r ≠ 0 ∧
      (2 : ℤ) ^ (7 * r.R + padicValInt 2 (r.coeff a r.R)) ∣ relSum a u v r := by
  obtain ⟨⟨_, _, hz, hc⟩, h6⟩ := hr
  have hnd : ¬ (2 : ℤ) ^ 7 ∣ r.coeff a r.R := by
    intro h
    have := (padicValInt_dvd_iff (p := 2) 7 (r.coeff a r.R)).mp (by exact_mod_cast h)
    omega
  have hlead := norm_ser_lead (r.coeff a) r.R hz hnd
  have hnorm : ‖(relSum a u v r : ℚ_[2])‖ =
      ‖(v : ℚ_[2])‖ * (‖(r.coeff a r.R : ℚ_[2])‖ * ‖alpha‖ ^ r.R) := by
    rw [relSum_cast hv hF, norm_mul, hlead]
  refine ⟨?_, ?_⟩
  · intro h0
    have hv' : (v : ℚ_[2]) ≠ 0 := Int.cast_ne_zero.mpr hv
    have hc' : (r.coeff a r.R : ℚ_[2]) ≠ 0 := Int.cast_ne_zero.mpr hc
    have hpos : 0 < ‖(v : ℚ_[2])‖ * (‖(r.coeff a r.R : ℚ_[2])‖ * ‖alpha‖ ^ r.R) := by
      have := norm_pos_iff.mpr hv'
      have := norm_pos_iff.mpr hc'
      have := pow_pos norm_alpha_pos r.R
      positivity
    rw [← hnorm, h0] at hpos
    simp at hpos
  · apply (norm_int_le_iff _ _).mp
    rw [hnorm, norm_alpha, ← pow_mul, pow_add, mul_comm (2⁻¹ ^ (7 * r.R))]
    have h1 := Padic.norm_int_le_one (p := 2) v
    have h2 : ‖(r.coeff a r.R : ℚ_[2])‖ ≤ 2⁻¹ ^ padicValInt 2 (r.coeff a r.R) :=
      (norm_int_le_iff _ _).mpr (by exact_mod_cast padicValInt_dvd (p := 2) (r.coeff a r.R))
    have h3 : (0 : ℝ) ≤ (2⁻¹ : ℝ) ^ (7 * r.R) := by positivity
    calc _ ≤ 1 * ((2⁻¹ : ℝ) ^ padicValInt 2 (r.coeff a r.R) * (2⁻¹ : ℝ) ^ (7 * r.R)) := by
          gcongr
      _ = _ := one_mul _

/-! ### Step 4: size, and clause (a) -/

theorem relation_bound : relationBound := by
  intro a ha u v hv hF r hr
  obtain ⟨hS0, hdvd⟩ := relSum_dvd hv hF hr
  obtain ⟨⟨_, heps, _, hc⟩, _⟩ := hr
  set e := 7 * r.R + padicValInt 2 (r.coeff a r.R)
  set L := r.last
  set K := 115 * |u| + 243 * |v|
  have hpow_le : (2 : ℤ) ^ e ≤ |relSum a u v r| :=
    Int.le_of_dvd (abs_pos.mpr hS0) ((dvd_abs _ _).mpr hdvd)
  have habs : |relSum a u v r| ≤ ∑ t, |r.eps t| * |peel a u v (r.pos t)| := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    exact Finset.sum_congr rfl fun t _ => abs_mul _ _
  have hterm : ∀ t, 115 * 128 ^ L * |peel a u v (r.pos t)| < 243 ^ L * K := by
    intro t
    have hp : r.pos t ≤ L := Finset.le_sup (f := r.pos) (Finset.mem_univ t)
    have g := peel_growth ha hv hF (r.pos t)
    obtain ⟨d, hd⟩ : ∃ d, L = r.pos t + d := ⟨L - r.pos t, by omega⟩
    have hvpos : (0 : ℤ) < 128 ^ L * (243 * |v|) := by
      have := abs_pos.mpr hv
      positivity
    have hK : (0 : ℤ) ≤ K := by positivity
    calc 115 * 128 ^ L * |peel a u v (r.pos t)|
        < 128 ^ L * (115 * |peel a u v (r.pos t)| + 243 * |v|) := by linarith
      _ = 128 ^ d * (128 ^ (r.pos t) * (115 * |peel a u v (r.pos t)| + 243 * |v|)) := by
          rw [hd, pow_add]; ring
      _ ≤ 128 ^ d * (243 ^ (r.pos t) * K) := by gcongr
      _ ≤ 243 ^ d * (243 ^ (r.pos t) * K) := by gcongr; norm_num
      _ = 243 ^ L * K := by rw [hd, pow_add]; ring
  have hT : (Finset.univ : Finset (Fin r.T)).Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    exact hc (by simp [RunData.coeff, h])
  calc 115 * 2 ^ e * 128 ^ L = 115 * 128 ^ L * 2 ^ e := by ring
    _ ≤ 115 * 128 ^ L * |relSum a u v r| := by gcongr
    _ ≤ 115 * 128 ^ L * ∑ t, |r.eps t| * |peel a u v (r.pos t)| := by gcongr
    _ = ∑ t, |r.eps t| * (115 * 128 ^ L * |peel a u v (r.pos t)|) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun t _ => by ring
    _ < ∑ t, |r.eps t| * (243 ^ L * K) :=
        Finset.sum_lt_sum_of_nonempty hT fun t _ =>
          mul_lt_mul_of_pos_left (hterm t) (abs_pos.mpr (heps t))
    _ = r.weight * 243 ^ L * K := by
        rw [← Finset.sum_mul, RunData.weight]
        ring

/-! ### The automatic valuation bound and convergence -/

theorem valuation_automatic : valuationAutomatic := by
  intro a ha r hr hW
  obtain ⟨_, _, _, hc⟩ := hr
  have hle : |r.coeff a r.R| ≤ r.weight := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun t _ => ?_)
    rw [abs_mul]
    rcases ha (r.pos t + r.R) with h | h <;> simp [h]
  by_contra h
  have hd : (2 : ℤ) ^ 7 ∣ r.coeff a r.R := by
    exact_mod_cast (padicValInt_dvd_iff (p := 2) 7 (r.coeff a r.R)).mpr (Or.inr (by omega))
  have := Int.le_of_dvd (abs_pos.mpr hc) ((dvd_abs _ _).mpr hd)
  omega

theorem series_converges : seriesConverges := fun a _ =>
  ⟨summable_ser a, norm_ser_le_one a⟩

/-! ### Clause (b): sign runs -/

/-- The two-term relation run of a sign run: positions `i_0, i_0 + k`,
weights `1, -sigma`, length `R`. -/
def signRunData (σ : ℤ) (k i₀ R : ℕ) : RunData :=
  ⟨2, ![i₀, i₀ + k], ![1, -σ], R⟩

theorem signRunData_coeff (a : ℕ → ℤ) (σ : ℤ) (k i₀ R m : ℕ) :
    (signRunData σ k i₀ R).coeff a m = a (i₀ + m) - σ * a (i₀ + k + m) := by
  show ∑ t : Fin 2, ![1, -σ] t * a (![i₀, i₀ + k] t + m) = _
  rw [Fin.sum_univ_two]
  simp
  ring

theorem signRunData_last (σ : ℤ) (k i₀ R : ℕ) : (signRunData σ k i₀ R).last = i₀ + k := by
  show Finset.univ.sup (![i₀, i₀ + k] : Fin 2 → ℕ) = i₀ + k
  apply le_antisymm
  · refine Finset.sup_le fun t _ => ?_
    fin_cases t <;> simp
  · have h := Finset.le_sup (f := (![i₀, i₀ + k] : Fin 2 → ℕ)) (Finset.mem_univ 1)
    simpa using h

theorem signRunData_weight {σ : ℤ} (hσ : σ = 1 ∨ σ = -1) (k i₀ R : ℕ) :
    (signRunData σ k i₀ R).weight = 2 := by
  show ∑ t : Fin 2, |(![1, -σ] : Fin 2 → ℤ) t| = 2
  rw [Fin.sum_univ_two]
  rcases hσ with rfl | rfl <;> norm_num

/-- A right-maximal sign run is a relation run with `c_R = ±2`. -/
theorem signRun_isRelationRun {a : ℕ → ℤ} (ha : IsSignSeq a) {σ : ℤ} {k i₀ R : ℕ}
    (hs : IsRightMaxSignRun a σ k i₀ R) :
    IsRelationRun a (signRunData σ k i₀ R) ∧
      padicValInt 2 ((signRunData σ k i₀ R).coeff a R) = 1 := by
  obtain ⟨hσ, hk, hrun, hmax⟩ := hs
  have hcR : (signRunData σ k i₀ R).coeff a R = 2 ∨
      (signRunData σ k i₀ R).coeff a R = -2 := by
    rw [signRunData_coeff, show i₀ + k + R = i₀ + R + k by omega]
    have hx := ha (i₀ + R)
    have hy := ha (i₀ + R + k)
    generalize a (i₀ + R) = x at hx hmax ⊢
    generalize a (i₀ + R + k) = y at hy hmax ⊢
    rcases hσ with rfl | rfl <;> rcases hx with rfl | rfl <;>
      rcases hy with rfl | rfl <;> norm_num at hmax <;> norm_num
  have hv : padicValInt 2 ((signRunData σ k i₀ R).coeff a R) = 1 := by
    rcases hcR with h | h <;> rw [h] <;> simp [padicValInt]
  refine ⟨⟨⟨?_, ?_, ?_, ?_⟩, ?_⟩, hv⟩
  · show StrictMono (![i₀, i₀ + k] : Fin 2 → ℕ)
    refine Fin.strictMono_iff_lt_succ.mpr fun i => ?_
    fin_cases i
    simp
    omega
  · show ∀ t : Fin 2, (![1, -σ] : Fin 2 → ℤ) t ≠ 0
    intro t
    rcases hσ with rfl | rfl <;> fin_cases t <;> simp
  · intro m hm
    change m < R at hm
    rw [signRunData_coeff, show i₀ + k + m = i₀ + m + k by omega,
      hrun (i₀ + m) (by omega) (by omega)]
    rcases hσ with rfl | rfl <;> ring
  · change (signRunData σ k i₀ R).coeff a R ≠ 0
    rcases hcR with h | h <;> rw [h] <;> norm_num
  · change padicValInt 2 ((signRunData σ k i₀ R).coeff a R) ≤ 6
    rw [hv]
    norm_num

theorem sign_run_bound : signRunBound := by
  intro a ha u v hv hF σ k i₀ R hs
  obtain ⟨hr, hval⟩ := signRun_isRelationRun ha hs
  have h := relation_bound a ha u v hv hF _ hr
  rw [show (signRunData σ k i₀ R).R = R from rfl, hval, signRunData_last,
    signRunData_weight hs.1] at h
  set n := i₀ + k
  have hR : ((115 : ℤ) * 2 ^ (7 * R + 1) * 128 ^ n : ℝ) <
      (2 * 243 ^ n * (115 * |u| + 243 * |v|) : ℤ) := by exact_mod_cast h
  push_cast at hR
  have hvr : (0 : ℝ) < |(v : ℝ)| := abs_pos.mpr (Int.cast_ne_zero.mpr hv)
  set Y := |(u : ℝ)| + (243 / 115) * |(v : ℝ)|
  have hY : 0 < Y := by positivity
  have h128 : (0 : ℝ) < 128 ^ n := by positivity
  have hlt : (2 : ℝ) ^ (7 * R) < (243 / 128) ^ n * Y := by
    rw [div_pow, div_mul_eq_mul_div, lt_div_iff₀ h128]
    have e1 : (2 : ℝ) ^ (7 * R + 1) = 2 * 2 ^ (7 * R) := by rw [pow_succ]; ring
    rw [e1] at hR
    simp only [Y]
    nlinarith
  have hlog := Real.logb_lt_logb (b := 2) (by norm_num) (by positivity) hlt
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num),
    Real.logb_mul (by positivity) hY.ne', Real.logb_pow] at hlog
  simp only [score]
  have hn : ((n : ℕ) : ℝ) = (i₀ : ℝ) + k := by simp [n]
  rw [hn] at hlog
  push_cast at hlog
  linarith

/-! ### Clause (c) and the claim -/

theorem irrational_of_unbounded : irrationalOfUnbounded := by
  intro a ha hunb q hq
  have hden : (q.den : ℤ) ≠ 0 := by exact_mod_cast q.den_nz
  have hF : F2 a = ((q.num : ℤ) : ℚ_[2]) / ((q.den : ℤ) : ℚ_[2]) := by
    rw [hq, Rat.cast_def]
    push_cast
    rfl
  apply hunb
  refine ⟨Real.logb 2 (|((q.num : ℤ) : ℝ)| + (243 / 115) * |((q.den : ℤ) : ℝ)|), ?_⟩
  rintro s ⟨σ, k, i₀, R, hs, rfl⟩
  exact (sign_run_bound a ha q.num q.den hden hF σ k i₀ R hs).le

theorem claim : statement :=
  ⟨series_converges, valuation_automatic, relation_bound, sign_run_bound,
    irrational_of_unbounded⟩

end Collatz.L797
