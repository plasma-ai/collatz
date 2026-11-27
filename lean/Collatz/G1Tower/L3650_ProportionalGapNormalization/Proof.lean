/-
Collatz/G1Tower/L3650_ProportionalGapNormalization/Proof.lean -- proof of
claim L3650.

Wiki claim: wiki/theory/g1_tower/L3650_proportional_gap_normalization (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Clocks: `g_i = (3(11+i)+9)/10` (`gStep_eq`), so `g_(i+10) = g_i + 3`;
  `S_(i+1) = S_i + d_i` (`clockS_succ`) and
  `G_(n+10) = G_n + 3n + 51` (`clockG_add_ten`).
* Dyadic norms: `‖2‖ = 1/2`, `‖a‖ = 1` for odd `a`, `‖q‖ = 2`, and
  `‖2^g - 1‖ = 1`, so `‖bankTerm i‖ = 2^(-(G_i + S_(i+1)))`
  (`norm_bankTerm`) and the bank series is summable
  (`summable_bankTerm`).
* Telescoping: the normalized orbit `z_i = 2^(G_i) q^(-S_i) y_i` is
  `2^10 M + η ∑_(t<i) bankTerm t` (`zSeq_eq`). At `M = rho` it is the
  tail `-η ∑_(t≥i) bankTerm t`, of norm at most `2^(-(G_i+S_(i+1)))` by
  the ultrametric inequality, so `‖y_i(rho)‖ ≤ 2^(-d_i)`
  (`rho_compat`). For an integer bank with integral `y_i`, `z_i -> 0`
  while `z_i -> 2^10 M + η ∑ bankTerm`, forcing `M = rho`
  (`integer_bank`).
* Ten-step source: unrolling the resets (`resetY_unroll`) with the
  ten-step product `C(m-10, m) = h_m` (`Hprod_ten`) gives
  `u_m = η ∑_e C_e(m) (1 - 2^(-g_(m-1-e)))` (`source_eq`), split into
  the twenty components `comp` (`source_eq_sum_comp`); each scales by
  its mode under `m -> m+10` (`comp_add_ten`, from
  `h*_(t+10) = nu h*_t`) and is nowhere zero (`comp_ne_zero`).
* Modes: `mode (e,b) = a^(10e) / 2^(13e+3b)`, so the 2-adic valuation
  `13e + 3b` separates the twenty modes (`mode_injective`).
* Annihilation: `F_0` is the product of the twenty factors
  `1 - mode X` (`F0_eq`); `F_0(B) f` at `m` reads `f` at `m - 10i` for
  `i ≤ deg F_0` (`aeval_shiftB_apply`). Each factor kills its
  component from `m = 20` on, the other nineteen factors keep that
  vanishing from `m = 210` on, and the source differs from the
  component sum only below `m = 10` (`annihilate`).
-/
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Statement

namespace Collatz.L3650

open Polynomial Filter Topology

/-! Clocks -/

theorem gStep_eq (i : ℕ) : gStep i = (3 * (11 + i) + 9) / 10 := by
  unfold gStep
  rw [Nat.ceil_eq_iff (by omega)]
  constructor
  · have h : 10 * ((3 * (11 + i) + 9) / 10 - 1) < 3 * (11 + i) := by omega
    rw [lt_div_iff₀ (by norm_num)]
    have h' : (((3 * (11 + i) + 9) / 10 - 1 : ℕ) : ℚ) * 10 < ((3 * (11 + i) : ℕ) : ℚ) := by
      exact_mod_cast (by omega : ((3 * (11 + i) + 9) / 10 - 1) * 10 < 3 * (11 + i))
    push_cast at h'
    linarith
  · rw [div_le_iff₀ (by norm_num)]
    have h' : ((3 * (11 + i) : ℕ) : ℚ) ≤ (((3 * (11 + i) + 9) / 10 : ℕ) : ℚ) * 10 := by
      exact_mod_cast (by omega : 3 * (11 + i) ≤ (3 * (11 + i) + 9) / 10 * 10)
    push_cast at h'
    linarith

theorem gStep_add_ten (i : ℕ) : gStep (i + 10) = gStep i + 3 := by
  rw [gStep_eq, gStep_eq]; omega

theorem one_le_gStep (i : ℕ) : 1 ≤ gStep i := by
  rw [gStep_eq]; omega

theorem clockS_succ (i : ℕ) : clockS (i + 1) = clockS i + dStep i := by
  unfold clockS dStep
  have h : (i + 1) * (i + 1 + 19) = i * (i + 19) + 2 * (i + 10) := by ring
  rw [h, Nat.add_mul_div_left _ _ (by norm_num)]
  omega

theorem clockG_succ (i : ℕ) : clockG (i + 1) = clockG i + gStep i := by
  simp [clockG, Finset.sum_range_succ]

theorem clockG_add_ten (n : ℕ) : clockG (n + 10) = clockG n + 3 * n + 51 := by
  induction n with
  | zero => simp [clockG, Finset.sum_range_succ, gStep_eq]
  | succ k ih =>
    rw [show k + 1 + 10 = (k + 10) + 1 by omega, clockG_succ, ih, clockG_succ,
      gStep_add_ten]
    ring

theorem le_clockG (i : ℕ) : i ≤ clockG i := by
  induction i with
  | zero => simp [clockG]
  | succ k ih => rw [clockG_succ]; have := one_le_gStep k; omega

theorem clockG_mono {i j : ℕ} (h : i ≤ j) : clockG i ≤ clockG j := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => rw [clockG_succ]; omega

theorem clockS_mono {i j : ℕ} (h : i ≤ j) : clockS i ≤ clockS j := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => rw [clockS_succ]; omega

/-! Dyadic norms -/

theorem norm_two : ‖(2 : ℚ_[2])‖ = 2⁻¹ := by
  have := Padic.norm_p (p := 2)
  simpa using this

theorem norm_odd {a : ℕ} (ha : Odd a) : ‖(a : ℚ_[2])‖ = 1 := by
  rw [Padic.norm_natCast_eq_one_iff]
  exact (Nat.coprime_two_left).mpr ha

theorem norm_qRatio {a : ℕ} (ha : Odd a) : ‖qRatio ℚ_[2] a‖ = 2 := by
  rw [qRatio, norm_div, norm_odd ha, norm_two]; norm_num

theorem norm_two_pow_sub_one {g : ℕ} (hg : 1 ≤ g) : ‖(2 : ℚ_[2]) ^ g - 1‖ = 1 := by
  obtain ⟨k, rfl⟩ : ∃ k, g = k + 1 := ⟨g - 1, by omega⟩
  have hP : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  have h : ((2 : ℚ_[2]) ^ (k + 1) - 1) = ((2 * (2 ^ k - 1) + 1 : ℕ) : ℚ_[2]) := by
    rw [Nat.cast_add, Nat.cast_mul, Nat.cast_sub hP]; push_cast; ring
  rw [h, norm_odd ⟨_, rfl⟩]

theorem qRatio_ne_zero (K : Type) [Field K] [CharZero K] {a : ℕ} (ha : 2 < a) :
    qRatio K a ≠ 0 := by
  unfold qRatio
  have : (a : K) ≠ 0 := by exact_mod_cast (by omega : a ≠ 0)
  exact div_ne_zero this two_ne_zero

theorem norm_eta {η : ℤ} (hη : η = 1 ∨ η = -1) : ‖(η : ℚ_[2])‖ = 1 := by
  rcases hη with rfl | rfl <;> simp

theorem norm_bankTerm {a : ℕ} (ha : Odd a) (i : ℕ) :
    ‖bankTerm a i‖ = ((2 : ℝ) ^ (clockG i + clockS (i + 1)))⁻¹ := by
  rw [bankTerm, norm_mul, norm_mul, norm_inv, norm_pow, norm_pow,
    norm_two_pow_sub_one (one_le_gStep i), norm_two, norm_qRatio ha, pow_add, inv_pow]
  ring

/-! The bank series and the telescoped normal form -/

theorem summable_bankTerm {a : ℕ} (ha : Odd a) : Summable (bankTerm a) := by
  refine Summable.of_norm_bounded (g := fun i : ℕ => (1 / 2 : ℝ) ^ i)
    summable_geometric_two (fun i => ?_)
  rw [norm_bankTerm ha, one_div, inv_pow]
  apply inv_anti₀ (by positivity)
  apply pow_le_pow_right₀ (by norm_num)
  have := le_clockG i
  omega

/-- The normalized orbit `z_i = 2^(G_i) q^(-S_i) y_i`. -/
noncomputable def zSeq (a : ℕ) (η : ℤ) (M : ℚ_[2]) (i : ℕ) : ℚ_[2] :=
  2 ^ clockG i * (qRatio ℚ_[2] a ^ clockS i)⁻¹ * resetY ℚ_[2] a η M i

theorem zSeq_eq {a : ℕ} (ha : 2 < a) (η : ℤ) (M : ℚ_[2]) (i : ℕ) :
    zSeq a η M i = 2 ^ 10 * M + η * ∑ t ∈ Finset.range i, bankTerm a t := by
  induction i with
  | zero => simp [zSeq, clockG, clockS, resetY]
  | succ k ih =>
    have hq := qRatio_ne_zero ℚ_[2] ha
    rw [Finset.sum_range_succ, mul_add, ← add_assoc, ← ih]
    simp only [zSeq, resetY, bankTerm, clockG_succ, clockS_succ, pow_add]
    field_simp

theorem two_pow_ten_mul_rho (a : ℕ) (η : ℤ) :
    (2 : ℚ_[2]) ^ 10 * rho a η = -η * ∑' i, bankTerm a i := by
  rw [rho]
  field_simp

theorem rho_compat {a : ℕ} (ha2 : 2 < a) (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1)
    (i : ℕ) : ∃ m : ℤ_[2], resetY ℚ_[2] a η (rho a η) i = 2 ^ dStep i * (m : ℚ_[2]) := by
  have hs := summable_bankTerm ha
  have hq := qRatio_ne_zero ℚ_[2] ha2
  have htail : zSeq a η (rho a η) i = -η * ∑' t, bankTerm a (t + i) := by
    rw [zSeq_eq ha2, two_pow_ten_mul_rho, ← hs.sum_add_tsum_nat_add i]
    ring
  have htn : ‖∑' t, bankTerm a (t + i)‖ ≤ ((2 : ℝ) ^ (clockG i + clockS (i + 1)))⁻¹ := by
    apply IsUltrametricDist.norm_tsum_le_of_forall_le_of_nonneg (by positivity)
    intro t
    rw [norm_bankTerm ha]
    apply inv_anti₀ (by positivity)
    apply pow_le_pow_right₀ (by norm_num)
    have := clockG_mono (Nat.le_add_left i t)
    have := clockS_mono (show i + 1 ≤ t + i + 1 by omega)
    omega
  have hzn : ‖zSeq a η (rho a η) i‖ ≤ ((2 : ℝ) ^ (clockG i + clockS (i + 1)))⁻¹ := by
    rw [htail, norm_mul, norm_neg, norm_eta hη, one_mul]
    exact htn
  have hy : resetY ℚ_[2] a η (rho a η) i =
      (2 ^ clockG i)⁻¹ * qRatio ℚ_[2] a ^ clockS i * zSeq a η (rho a η) i := by
    rw [zSeq]
    field_simp
  have hyn : ‖resetY ℚ_[2] a η (rho a η) i‖ ≤ ((2 : ℝ) ^ dStep i)⁻¹ := by
    rw [hy, norm_mul, norm_mul, norm_inv, norm_pow, norm_pow, norm_two, norm_qRatio ha]
    calc ((2 : ℝ)⁻¹ ^ clockG i)⁻¹ * 2 ^ clockS i * ‖zSeq a η (rho a η) i‖
        ≤ ((2 : ℝ)⁻¹ ^ clockG i)⁻¹ * 2 ^ clockS i *
          ((2 : ℝ) ^ (clockG i + clockS (i + 1)))⁻¹ := by
          gcongr
      _ = ((2 : ℝ) ^ dStep i)⁻¹ := by
          rw [clockS_succ, pow_add, pow_add, inv_pow]
          field_simp
  refine ⟨⟨resetY ℚ_[2] a η (rho a η) i / 2 ^ dStep i, ?_⟩, ?_⟩
  · rw [norm_div, norm_pow, norm_two, div_le_one (by positivity)]
    simpa [inv_pow] using hyn
  · show _ = 2 ^ dStep i * (resetY ℚ_[2] a η (rho a η) i / 2 ^ dStep i)
    field_simp

theorem resetY_map {K L : Type} [Field K] [Field L] (f : K →+* L) (a : ℕ) (η : ℤ) (M : K)
    (i : ℕ) : f (resetY K a η M i) = resetY L a η (f M) i := by
  induction i with
  | zero => simp [resetY, map_ofNat]
  | succ k ih => simp [resetY, ih, qRatio, map_inv₀, map_ofNat]

theorem integer_bank {a : ℕ} (ha2 : 2 < a) (ha : Odd a) {η : ℤ} (hη : η = 1 ∨ η = -1)
    (M : ℤ) (hM : ∀ i, ∃ n : ℤ, resetY ℚ a η (M : ℚ) i = n) : (M : ℚ_[2]) = rho a η := by
  have hs := summable_bankTerm ha
  have hy : ∀ i, ‖resetY ℚ_[2] a η (M : ℚ_[2]) i‖ ≤ 1 := by
    intro i
    obtain ⟨n, hn⟩ := hM i
    have h := resetY_map (Rat.castHom ℚ_[2]) a η (M : ℚ) i
    simp only [Rat.coe_castHom, hn, Rat.cast_intCast] at h
    rw [← h]
    exact Padic.norm_int_le_one n
  have hz0 : Tendsto (zSeq a η (M : ℚ_[2])) atTop (𝓝 0) := by
    apply squeeze_zero_norm (a := fun i : ℕ => ((2 : ℝ) ^ i)⁻¹)
    · intro i
      rw [zSeq, norm_mul, norm_mul, norm_inv, norm_pow, norm_pow, norm_two, norm_qRatio ha]
      calc (2 : ℝ)⁻¹ ^ clockG i * (2 ^ clockS i)⁻¹ * ‖resetY ℚ_[2] a η (M : ℚ_[2]) i‖
          ≤ (2 : ℝ)⁻¹ ^ clockG i * 1 * 1 := by
            gcongr
            · exact inv_le_one_of_one_le₀ (one_le_pow₀ (by norm_num))
            · exact hy i
        _ ≤ ((2 : ℝ) ^ i)⁻¹ := by
            rw [mul_one, mul_one, inv_pow]
            apply inv_anti₀ (by positivity)
            exact pow_le_pow_right₀ (by norm_num) (le_clockG i)
    · exact tendsto_inv_atTop_zero.comp (tendsto_pow_atTop_atTop_of_one_lt one_lt_two)
  have hz1 : Tendsto (zSeq a η (M : ℚ_[2])) atTop
      (𝓝 (2 ^ 10 * (M : ℚ_[2]) + η * ∑' i, bankTerm a i)) := by
    have hf : zSeq a η (M : ℚ_[2]) =
        fun i => 2 ^ 10 * (M : ℚ_[2]) + η * ∑ t ∈ Finset.range i, bankTerm a t := by
      funext i
      exact zSeq_eq ha2 η _ i
    rw [hf]
    exact tendsto_const_nhds.add (tendsto_const_nhds.mul hs.hasSum.tendsto_sum_nat)
  have h := tendsto_nhds_unique hz1 hz0
  rw [rho]
  rcases hη with rfl | rfl <;> (push_cast at h ⊢; field_simp; linear_combination h)

/-! The ten-step source and its twenty-term presentation -/

/-- One reset multiplier `h*_t = q^(d_t) 2^(-g_t)`. -/
def hStar (a t : ℕ) : ℚ := qRatio ℚ a ^ dStep t * (2 ^ gStep t)⁻¹

/-- `C(lo, hi) = ∏_(lo ≤ t < hi) h*_t`. -/
def Hprod (a lo hi : ℕ) : ℚ := ∏ t ∈ Finset.Ico lo hi, hStar a t

theorem Hprod_succ (a : ℕ) {lo hi : ℕ} (h : lo ≤ hi) :
    Hprod a lo (hi + 1) = Hprod a lo hi * hStar a hi := by
  rw [Hprod, Hprod, Finset.prod_Ico_succ_top h]

theorem Hprod_self (a hi : ℕ) : Hprod a hi hi = 1 := by
  rw [Hprod, Finset.Ico_self, Finset.prod_empty]

theorem resetY_unroll (a : ℕ) (η : ℤ) (M : ℚ) (n k : ℕ) :
    resetY ℚ a η M (n + k) = Hprod a n (n + k) * resetY ℚ a η M n +
      η * ∑ s ∈ Finset.Ico n (n + k), Hprod a (s + 1) (n + k) * (1 - (2 ^ gStep s)⁻¹) := by
  induction k with
  | zero => simp [Hprod]
  | succ k ih =>
    have hstep : resetY ℚ a η M (n + k + 1) =
        hStar a (n + k) * resetY ℚ a η M (n + k) + η * (1 - (2 ^ gStep (n + k))⁻¹) := by
      rw [resetY, hStar]
    have hin : ∀ s ∈ Finset.Ico n (n + k),
        Hprod a (s + 1) (n + k + 1) = Hprod a (s + 1) (n + k) * hStar a (n + k) := by
      intro s hs
      rw [Finset.mem_Ico] at hs
      exact Hprod_succ a (by omega)
    have hsum : ∑ s ∈ Finset.Ico n (n + k),
          Hprod a (s + 1) (n + k + 1) * (1 - (2 ^ gStep s)⁻¹) =
        hStar a (n + k) *
          ∑ s ∈ Finset.Ico n (n + k), Hprod a (s + 1) (n + k) * (1 - (2 ^ gStep s)⁻¹) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl (fun s hs => ?_)
      rw [hin s hs]
      ring
    rw [← add_assoc, hstep, ih, Finset.sum_Ico_succ_top (by omega), hsum]
    rw [Hprod_succ a (by omega), Hprod_self]
    ring

theorem Hprod_ten (a n : ℕ) : Hprod a n (n + 10) = hTen a (n + 10) := by
  unfold Hprod hTen hStar
  rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, Finset.prod_inv_distrib,
    Finset.prod_pow_eq_pow_sum]
  have h1 : ∑ t ∈ Finset.Ico n (n + 10), dStep t = 10 * (n + 10) + 45 := by
    rw [Finset.sum_Ico_eq_sum_range]
    simp [Finset.sum_range_succ, dStep]
    ring
  have h2 : ∑ t ∈ Finset.Ico n (n + 10), gStep t = 3 * (n + 10) + 21 := by
    have h : clockG n + ∑ t ∈ Finset.Ico n (n + 10), gStep t = clockG (n + 10) := by
      unfold clockG
      exact Finset.sum_range_add_sum_Ico _ (by omega)
    rw [clockG_add_ten] at h
    omega
  rw [h1, h2]

theorem source_eq (a : ℕ) (η : ℤ) (M : ℚ) (n : ℕ) :
    source a η M (n + 10) = η * ∑ s ∈ Finset.Ico n (n + 10),
      Hprod a (s + 1) (n + 10) * (1 - (2 ^ gStep s)⁻¹) := by
  rw [source, resetY_unroll a η M n 10, Hprod_ten, Nat.add_sub_cancel]
  ring

/-- The component sequences: the `e`th summand `η C_e(m)` of the source
(`false`) and its second part `-η C_e(m) 2^(-g_(m-1-e))` (`true`). -/
def comp (a : ℕ) (η : ℤ) (k : Fin 10 × Bool) (m : ℕ) : ℚ :=
  η * Hprod a (m - k.1) m * (if k.2 then -(2 ^ gStep (m - 1 - k.1))⁻¹ else 1)

theorem source_eq_sum_comp (a : ℕ) (η : ℤ) (M : ℚ) {m : ℕ} (hm : 10 ≤ m) :
    source a η M m = ∑ k, comp a η k m := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 10 := ⟨m - 10, by omega⟩
  rw [source_eq, Fintype.sum_prod_type, Finset.sum_Ico_eq_sum_range, Nat.add_sub_cancel_left,
    ← Finset.sum_range_reflect, Finset.sum_range, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun e _ => ?_)
  have he := e.isLt
  rw [Fintype.sum_bool]
  simp only [comp]
  rw [show n + (10 - 1 - (e : ℕ)) + 1 = n + 10 - e by omega,
    show n + 10 - 1 - (e : ℕ) = n + (10 - 1 - e) by omega]
  simp only [ite_true, ite_false, Bool.false_eq_true]
  ring

theorem hStar_add_ten (a t : ℕ) : hStar a (t + 10) = nu a * hStar a t := by
  unfold hStar nu dStep
  rw [gStep_add_ten, show 10 + (t + 10) = (10 + t) + 10 by ring, pow_add, pow_add]
  ring

theorem Hprod_add_ten (a lo hi : ℕ) :
    Hprod a (lo + 10) (hi + 10) = nu a ^ (hi - lo) * Hprod a lo hi := by
  unfold Hprod
  rw [← Finset.prod_Ico_add']
  simp_rw [hStar_add_ten]
  rw [Finset.prod_mul_distrib, Finset.prod_const, Nat.card_Ico]

theorem comp_add_ten (a : ℕ) (η : ℤ) (k : Fin 10 × Bool) {m : ℕ} (hm : 10 ≤ m) :
    comp a η k (m + 10) = mode a k * comp a η k m := by
  obtain ⟨e, b⟩ := k
  have he := e.isLt
  simp only [comp, mode]
  rw [show m + 10 - (e : ℕ) = (m - e) + 10 by omega, Hprod_add_ten,
    show m - (m - (e : ℕ)) = e by omega,
    show m + 10 - 1 - (e : ℕ) = (m - 1 - e) + 10 by omega, gStep_add_ten]
  cases b
  · simp only [ite_false, Bool.false_eq_true]
    ring
  · simp only [ite_true]
    rw [pow_add]
    ring

theorem Hprod_ne_zero {a : ℕ} (ha : 2 < a) (lo hi : ℕ) : Hprod a lo hi ≠ 0 := by
  unfold Hprod hStar
  exact Finset.prod_ne_zero_iff.mpr (fun t _ =>
    mul_ne_zero (pow_ne_zero _ (qRatio_ne_zero ℚ ha)) (inv_ne_zero (pow_ne_zero _ two_ne_zero)))

theorem comp_ne_zero {a : ℕ} (ha : 2 < a) {η : ℤ} (hη : η = 1 ∨ η = -1)
    (k : Fin 10 × Bool) (m : ℕ) : comp a η k m ≠ 0 := by
  have hη0 : (η : ℚ) ≠ 0 := by rcases hη with rfl | rfl <;> norm_num
  unfold comp
  refine mul_ne_zero (mul_ne_zero hη0 (Hprod_ne_zero ha _ _)) ?_
  split_ifs <;> simp

/-! The twenty modes -/

theorem nu_ne_zero {a : ℕ} (ha : 2 < a) : nu a ≠ 0 := by
  unfold nu
  exact div_ne_zero (pow_ne_zero _ (qRatio_ne_zero ℚ ha)) (by norm_num)

theorem mode_ne_zero {a : ℕ} (ha : 2 < a) (k : Fin 10 × Bool) : mode a k ≠ 0 := by
  unfold mode
  split_ifs <;> simp [nu_ne_zero ha]

theorem nu_eq (a : ℕ) : nu a = (a : ℚ) ^ 10 / 2 ^ 13 := by
  unfold nu qRatio
  ring

theorem mode_eq (a : ℕ) (k : Fin 10 × Bool) :
    mode a k = ((a ^ (10 * (k.1 : ℕ)) : ℕ) : ℚ) /
      ((2 ^ (13 * (k.1 : ℕ) + 3 * (if k.2 then 1 else 0)) : ℕ) : ℚ) := by
  unfold mode
  rw [nu_eq]
  split_ifs <;> push_cast <;> simp only [div_pow, ← pow_mul] <;> ring

theorem mode_injective {a : ℕ} (ha2 : 2 < a) (ha : Odd a) : Function.Injective (mode a) := by
  rintro ⟨e, b⟩ ⟨e', b'⟩ h
  rw [mode_eq, mode_eq, div_eq_div_iff (by positivity) (by positivity), ← Nat.cast_mul,
    ← Nat.cast_mul, Nat.cast_inj] at h
  have hN := congrArg (padicValNat 2) h
  simp only at hN
  have hodd : ∀ j : ℕ, ¬ 2 ∣ a ^ j := fun j => (ha.pow).not_two_dvd_nat
  have ha0 : ∀ j : ℕ, a ^ j ≠ 0 := fun j => pow_ne_zero _ (by omega)
  rw [padicValNat.mul (ha0 _) (by positivity), padicValNat.mul (ha0 _) (by positivity),
    padicValNat.eq_zero_of_not_dvd (hodd _), padicValNat.eq_zero_of_not_dvd (hodd _),
    padicValNat.prime_pow, padicValNat.prime_pow] at hN
  have he := e.isLt
  have he' := e'.isLt
  cases b <;> cases b' <;> simp only [ite_true, ite_false, Bool.false_eq_true] at hN <;>
    first
    | (have : (e : ℕ) = e' := by omega
       exact Prod.ext (Fin.ext this) rfl)
    | omega

/-- `F_0` as the product of the twenty linear factors `1 - mode · X`. -/
theorem F0_eq (a : ℕ) : F0 a = ∏ k : Fin 10 × Bool, (1 - C (mode a k) * X) := by
  rw [Fintype.prod_prod_type, F0, Finset.prod_range]
  refine Finset.prod_congr rfl (fun e _ => ?_)
  rw [Fintype.prod_bool]
  simp only [mode, ite_true, ite_false, Bool.false_eq_true]
  ring

/-! The shift calculus -/

theorem shiftB_pow_apply (k : ℕ) (f : ℕ → ℚ) (m : ℕ) : (shiftB ^ k) f m = f (m - 10 * k) := by
  induction k generalizing f with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Module.End.mul_apply, ih]
    simp only [shiftB, LinearMap.funLeft_apply]
    rw [show m - 10 * k - 10 = m - 10 * (k + 1) by omega]

theorem aeval_shiftB_apply (P : ℚ[X]) (f : ℕ → ℚ) (m : ℕ) :
    aeval shiftB P f m = ∑ i ∈ Finset.range (P.natDegree + 1), P.coeff i * f (m - 10 * i) := by
  rw [aeval_eq_sum_range, LinearMap.sum_apply, Finset.sum_apply]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  rw [LinearMap.smul_apply, Pi.smul_apply, shiftB_pow_apply, smul_eq_mul]

theorem aeval_shiftB_vanish (P : ℚ[X]) {d N : ℕ} (hP : P.natDegree ≤ d) (f : ℕ → ℚ)
    (hf : ∀ m, N ≤ m → f m = 0) (m : ℕ) (hm : N + 10 * d ≤ m) : aeval shiftB P f m = 0 := by
  rw [aeval_shiftB_apply]
  refine Finset.sum_eq_zero (fun i hi => ?_)
  rw [Finset.mem_range] at hi
  rw [hf _ (by omega), mul_zero]

theorem natDegree_linear (r : ℚ) : (1 - C r * X).natDegree ≤ 1 := by
  compute_degree

theorem natDegree_prod_linear (s : Finset (Fin 10 × Bool)) (a : ℕ) :
    (∏ k ∈ s, (1 - C (mode a k) * X)).natDegree ≤ s.card := by
  have h1 := natDegree_prod_le (s := s) (f := fun k => (1 - C (mode a k) * X : ℚ[X]))
  have h2 : ∑ k ∈ s, (1 - C (mode a k) * X : ℚ[X]).natDegree ≤ ∑ _k ∈ s, 1 :=
    Finset.sum_le_sum (fun k _ => natDegree_linear _)
  rw [Finset.sum_const, smul_eq_mul, mul_one] at h2
  exact h1.trans h2

theorem annihilate {a : ℕ} (η : ℤ) (M : ℚ) (m : ℕ) (hm : 210 ≤ m) :
    aeval shiftB (F0 a) (source a η M) m = 0 := by
  have hsplit : source a η M =
      (source a η M - ∑ k, comp a η k) + ∑ k, comp a η k := by
    abel
  rw [hsplit, map_add, map_sum, Pi.add_apply, Finset.sum_apply]
  have h1 : aeval shiftB (F0 a) (source a η M - ∑ k, comp a η k) m = 0 := by
    refine aeval_shiftB_vanish (F0 a) (d := 20) (N := 10) ?_ _ (fun m' hm' => ?_) m (by omega)
    · rw [F0_eq]
      exact (natDegree_prod_linear _ a).trans (by simp)
    · rw [Pi.sub_apply, Finset.sum_apply, source_eq_sum_comp a η M hm', sub_self]
  have h2 : ∀ k, aeval shiftB (F0 a) (comp a η k) m = 0 := by
    intro k
    rw [F0_eq, ← Finset.mul_prod_erase _ _ (Finset.mem_univ k), mul_comm, map_mul,
      Module.End.mul_apply]
    refine aeval_shiftB_vanish _ (d := 19) (N := 20) ?_ _ (fun m' hm' => ?_) m (by omega)
    · refine (natDegree_prod_linear _ a).trans ?_
      rw [Finset.card_erase_of_mem (Finset.mem_univ k)]
      simp
    · have hc := comp_add_ten a η k (m := m' - 10) (by omega)
      rw [show m' - 10 + 10 = m' by omega] at hc
      simp [shiftB, LinearMap.funLeft_apply, hc]
  rw [h1, zero_add]
  exact Finset.sum_eq_zero (fun k _ => h2 k)

/-! The claim -/

theorem claim : statement := by
  intro a ha2 ha η hη
  exact ⟨summable_bankTerm ha, rho_compat ha2 ha hη,
    fun M _hM hint => integer_bank ha2 ha hη M hint,
    fun M m hm => annihilate (a := a) η M m hm, mode_injective ha2 ha, mode_ne_zero ha2,
    comp a η, fun M _m hm => source_eq_sum_comp a η M hm,
    fun k _m hm => comp_add_ten a η k hm, fun k m _ => comp_ne_zero ha2 hη k m⟩

end Collatz.L3650
