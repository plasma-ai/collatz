/-
Collatz/G2Divergence/L9434_QuantitativePdRefinementBanks/Proof.lean -- proof of
claim L9434.

Wiki claim: wiki/theory/g2_divergence/L9434_quantitative_pd_refinement_banks (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Period laws (L9433's, proved here): the ternary sign
  `g(x) = (-1)^(floor x + floor 3x)` obeys the third-shift identities
  `sum_j g(x + j/3) = 1` and `sum_j g(x + j/3) g(2x + 2j/3) = -1`
  (`gg_third_sum`, `gg_pair_sum`). Averaging over third shifts
  (`key_third`) and integer dilation (`integral_dilate`) peel the lowest
  clock level (`GG_decomp`, `GG_mean_step`), giving `|E G| <= 1/3` and
  `E G <= 1/9` for two or more rows (`GG_mean_abs`, `GG_mean_two`), the
  `8/27` three-layer bound by conditioning on the tripling coordinate
  (`half_bound`, `GG_three_layer`), mean-zero single-refinement characters
  (`FF_mean_zero`) and the joint `1/3` bound (`joint_bound`). The
  codimension-three digit bound `11/36` uses that at most three nonzero
  combinations of three independent functionals are coordinate vectors
  (`card_single_le`, `codim3_bound`). Each of the three annihilator events
  has period mass at most `1/3` (`badW_period_bound`, `badD_period_bound`,
  `bad3_period_bound`).
* Phase measure: the logarithmic block bound
  `int_A^B f(y)/y dy <= p log(B/A) + 2p/A` (`block_log`), the change of
  variables `y = C 3^theta` (`sector_bound`), constant clock levels between
  the breakpoints `fract(s rho)` (`aN_const`, `cqθ_eq`) and the split at the
  breakpoints (`split_bound`) bound each event's phase measure by `31/90`
  under (H) (`phase_bound`, `phase_badW`, `phase_badD`, `phase_bad3`).
* Orbit: `log_3 w_t` advances by `epsilon_t - rho + b_t` with
  `0 <= b_t <= 1/w_t` (`bd_bounds`, `Lw_add`), so phases and clocks follow
  the rotation up to the accumulated drift (`theta_add`, `k_add`);
  `R_t = (z_0 + c_t)/(1 + c_t)` decreases to `R` in `[1, z_0]`
  (`Rt_tendsto`, `one_le_Rlim`, `Rlim_le_z0`) and
  `u_t^h' = floor(R_t 3^h' 3^theta_t)` (`uq_eq`). Under DIV the weights grow,
  the drift and the `R` error vanish, and the refinements become legal
  (`w_eventually_ge`, `bd_eventually_le`, `logR_eventually_le`, `legal_of`).
* Clean starts: on a phase ball free of column boundaries the ideal columns
  are constant (`ZFree.floor`, `ZFree.cqθ_eq`), and with drift and `R`
  errors at most half the radius the window is clean (`clean_of`); on clean
  starts the parity columns are the ideal ones and every digit entry is at
  most six (`colW_clean`, `colD_clean`, `Dc_le_six`).
* Counting: the boundary points of one period number at most `J`
  (`bpts_mem`, `card_bpts`); at most `8J` rotation points see one within
  `2/q` (`card_notgood`, through L4361's `block_count`); the `q` cells of
  the rational rotation tile a period (`cells_sum`), so the good points
  carrying an event number at most `q` times its phase measure
  (`count_bad`); L4367's score count gives `5 #pd >= 2q - 3V` on
  `(T - q, T]` (`pd_window`).
* Ranks: full rank and rank at least `M - 1` through annihilators
  (`rk_full`, `rk_low`); `banks_proof` refutes every annihilator by the
  margin that (Q) leaves, and `admissibleSpans_proof` reads the
  approximation as the power test (`approx_iff`) and takes L4361's
  approximants.
* `claim` assembles the parts.
-/
import Collatz.G2Divergence.L9434_QuantitativePdRefinementBanks.Statement
import Collatz.G2Divergence.L4367_CleanPdBankExtraction.Proof
import Collatz.G2Divergence.L4361_FiniteDepositShadowAlignment.Proof

namespace Collatz.L9434

section PeriodLaws

open MeasureTheory

/-! ## Signs, bounded measurable functions and periodic integrals -/

/-- The character `chi(x) = (-1)^x` of `F_2`. -/
def chi (x : ZMod 2) : ℝ := if x = 0 then 1 else -1

theorem zmod2_cases (x : ZMod 2) : x = 0 ∨ x = 1 := by
  fin_cases x
  · left; rfl
  · right; rfl

theorem zmod2_one_ne : (1 : ZMod 2) ≠ 0 := by decide

theorem zmod2_one_add_one : (1 : ZMod 2) + 1 = 0 := by decide

theorem chi_add (x y : ZMod 2) : chi (x + y) = chi x * chi y := by
  rcases zmod2_cases x with rfl | rfl <;> rcases zmod2_cases y with rfl | rfl <;>
    simp [chi, zmod2_one_add_one]

theorem chi_sq (x : ZMod 2) : chi x * chi x = 1 := by
  rcases zmod2_cases x with rfl | rfl <;> simp [chi]

theorem abs_chi (x : ZMod 2) : |chi x| = 1 := by
  rcases zmod2_cases x with rfl | rfl <;> simp [chi]

theorem chi_eq_one_iff (x : ZMod 2) : chi x = 1 ↔ x = 0 := by
  rcases zmod2_cases x with rfl | rfl <;> simp [chi]; norm_num

theorem chi_sum {ι : Type*} (s : Finset ι) (f : ι → ZMod 2) :
    chi (∑ i ∈ s, f i) = ∏ i ∈ s, chi (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [chi]
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.prod_insert ha, chi_add, ih]

/-- The sign `(-1)^n` of an integer. -/
def sg (n : ℤ) : ℝ := chi (n : ZMod 2)

theorem sg_add (m n : ℤ) : sg (m + n) = sg m * sg n := by
  simp only [sg, Int.cast_add, chi_add]

theorem sg_two_mul (n : ℤ) : sg (2 * n) = 1 := by
  simp only [sg, Int.cast_mul]
  have : ((2 : ℤ) : ZMod 2) = 0 := by decide
  rw [this, zero_mul]; simp [chi]

theorem sg_even {n : ℤ} (h : n % 2 = 0) : sg n = 1 := by
  have := sg_two_mul (n / 2)
  rwa [show 2 * (n / 2) = n by omega] at this

theorem sg_one : sg 1 = -1 := by simp [sg, chi]

theorem sg_odd {n : ℤ} (h : n % 2 = 1) : sg n = -1 := by
  rw [show n = 2 * (n / 2) + 1 by omega, sg_add, sg_two_mul, sg_one]; ring

theorem abs_sg (n : ℤ) : |sg n| = 1 := abs_chi _

/-- Bounded measurable real functions. -/
def BM (f : ℝ → ℝ) : Prop := Measurable f ∧ ∃ C : ℝ, ∀ x, |f x| ≤ C

theorem BM.ii {f : ℝ → ℝ} (hf : BM f) (a b : ℝ) : IntervalIntegrable f volume a b := by
  obtain ⟨hm, C, hC⟩ := hf
  rw [intervalIntegrable_iff]
  exact Measure.integrableOn_of_bounded (by simp [Real.volume_uIoc])
    hm.aestronglyMeasurable (ae_of_all _ (fun x => by simpa [Real.norm_eq_abs] using hC x))

theorem BM.mul {f g : ℝ → ℝ} (hf : BM f) (hg : BM g) : BM (fun x => f x * g x) := by
  obtain ⟨hfm, C, hC⟩ := hf
  obtain ⟨hgm, D, hD⟩ := hg
  refine ⟨hfm.mul hgm, C * D, fun x => ?_⟩
  rw [abs_mul]
  exact mul_le_mul (hC x) (hD x) (abs_nonneg _) (le_trans (abs_nonneg _) (hC x))

theorem BM.add {f g : ℝ → ℝ} (hf : BM f) (hg : BM g) : BM (fun x => f x + g x) := by
  obtain ⟨hfm, C, hC⟩ := hf
  obtain ⟨hgm, D, hD⟩ := hg
  exact ⟨hfm.add hgm, C + D, fun x => le_trans (abs_add_le _ _) (add_le_add (hC x) (hD x))⟩

theorem BM.const (c : ℝ) : BM (fun _ => c) := ⟨measurable_const, |c|, fun _ => le_rfl⟩

theorem BM.comp_affine {f : ℝ → ℝ} (hf : BM f) (a b : ℝ) : BM (fun x => f (a * x + b)) := by
  obtain ⟨hfm, C, hC⟩ := hf
  exact ⟨hfm.comp ((measurable_const.mul measurable_id).add measurable_const), C,
    fun _ => hC _⟩

theorem BM.prod {ι : Type*} (s : Finset ι) {f : ι → ℝ → ℝ} (hf : ∀ i ∈ s, BM (f i)) :
    BM (fun x => ∏ i ∈ s, f i x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using BM.const 1
  | insert a s ha ih =>
    simp only [Finset.prod_insert ha]
    exact (hf a (Finset.mem_insert_self a s)).mul
      (ih (fun i hi => hf i (Finset.mem_insert_of_mem hi)))

theorem BM.sg_floor (m : ℝ) : BM (fun x => sg ⌊m * x⌋) :=
  ⟨(measurable_from_top (f := sg)).comp (Int.measurable_floor.comp (measurable_const.mul
    measurable_id)), 1, fun _ => le_of_eq (abs_sg _)⟩

/-- Integer dilation preserves the mean of a 1-periodic function. -/
theorem integral_dilate {f : ℝ → ℝ} (hf : BM f) (hp : Function.Periodic f 1) (n : ℕ)
    (hn : 1 ≤ n) : ∫ x in (0 : ℝ)..1, f (n * x) = ∫ x in (0 : ℝ)..1, f x := by
  have hn' : (n : ℝ) ≠ 0 := by positivity
  rw [intervalIntegral.integral_comp_mul_left f hn', mul_zero, mul_one]
  have h := hp.intervalIntegral_add_zsmul_eq (n : ℤ) 0 (fun a b => hf.ii a b)
  simp only [zero_add, zsmul_eq_mul, Int.cast_natCast, mul_one] at h
  rw [h, smul_eq_mul]
  field_simp

/-- Translation preserves the integral over a period. -/
theorem integral_shift {f : ℝ → ℝ} {T : ℝ} (hp : Function.Periodic f T) (c : ℝ) :
    ∫ x in (0 : ℝ)..T, f (x + c) = ∫ x in (0 : ℝ)..T, f x := by
  rw [intervalIntegral.integral_comp_add_right, zero_add, add_comm T c,
    hp.intervalIntegral_add_eq c 0, zero_add]

/-! ## The ternary sign `g` and its third-shift identities -/

/-- `g(x) = (-1)^(floor x + floor 3x)`. -/
noncomputable def gg (x : ℝ) : ℝ := sg (⌊x⌋ + ⌊3 * x⌋)

/-- The residue pattern of `g`: `-1` when `m = 1 mod 3`, else `1`. -/
def pat (m : ℤ) : ℝ := if m % 3 = 1 then -1 else 1

theorem gg_eq (x : ℝ) : gg x = pat ⌊3 * x⌋ := by
  have h1 : ⌊x⌋ = ⌊3 * x⌋ / 3 := by
    have := Int.floor_div_natCast (3 * x) 3
    rw [show (3 * x) / ((3 : ℕ) : ℝ) = x by push_cast; ring] at this
    rw [this]; norm_num
  unfold gg pat
  rw [h1]
  split_ifs with h
  · exact sg_odd (by omega)
  · exact sg_even (by omega)

theorem abs_gg (x : ℝ) : |gg x| = 1 := abs_sg _

theorem pat_add_three (m : ℤ) : pat (m + 3) = pat m := by
  unfold pat; rw [show (m + 3) % 3 = m % 3 by omega]

theorem gg_periodic : Function.Periodic gg 1 := by
  intro x
  rw [gg_eq, gg_eq, show 3 * (x + 1) = 3 * x + ((3 : ℤ) : ℝ) by push_cast; ring,
    Int.floor_add_intCast, pat_add_three]

theorem BM.gg_mul (m : ℝ) : BM (fun x => gg (m * x)) :=
  ⟨(measurable_from_top (f := sg)).comp ((Int.measurable_floor.comp (measurable_const.mul
    measurable_id)).add (Int.measurable_floor.comp (measurable_const.mul
    (measurable_const.mul measurable_id)))), 1, fun _ => le_of_eq (abs_gg _)⟩

theorem floor_three_shift (x : ℝ) (j : ℤ) : ⌊3 * (x + j / 3)⌋ = ⌊3 * x⌋ + j := by
  rw [show 3 * (x + j / 3) = 3 * x + (j : ℝ) by ring, Int.floor_add_intCast]

/-- `sum_j g(x + j/3) = 1`. -/
theorem gg_third_sum (x : ℝ) : gg x + gg (x + 1 / 3) + gg (x + 2 / 3) = 1 := by
  have e1 := floor_three_shift x 1
  have e2 := floor_three_shift x 2
  push_cast at e1 e2
  rw [gg_eq, gg_eq, gg_eq, e1, e2]
  unfold pat
  split_ifs <;> first | (exfalso; omega) | norm_num

/-- `sum_j g(x + j/3) g(2x + 2j/3) = -1`. -/
theorem gg_pair_sum (x : ℝ) :
    gg x * gg (2 * x) + gg (x + 1 / 3) * gg (2 * (x + 1 / 3)) +
      gg (x + 2 / 3) * gg (2 * (x + 2 / 3)) = -1 := by
  have e1 := floor_three_shift x 1
  have e2 := floor_three_shift x 2
  have f1 := floor_three_shift (2 * x) 2
  have f2 := floor_three_shift (2 * x) 4
  have hm : ⌊3 * x⌋ = ⌊3 * (2 * x)⌋ / 2 := by
    have := Int.floor_div_natCast (3 * (2 * x)) 2
    rw [show (3 * (2 * x)) / ((2 : ℕ) : ℝ) = 3 * x by push_cast; ring] at this
    rw [this]; norm_num
  push_cast at e1 e2 f1 f2
  rw [show 2 * (x + 1 / 3) = 2 * x + 2 / 3 by ring, show 2 * (x + 2 / 3) = 2 * x + 4 / 3 by ring]
  rw [gg_eq, gg_eq, gg_eq, gg_eq, gg_eq, gg_eq, e1, e2, f1, f2, hm]
  unfold pat
  split_ifs <;> first | (exfalso; omega) | norm_num

/-- A 1-periodic function sums to the same over the shifts `N j / 3` when
`3 ∤ N`. -/
theorem third_perm {φ : ℝ → ℝ} (hφ : Function.Periodic φ 1) (N : ℕ) (hN : N % 3 ≠ 0)
    (X : ℝ) : φ X + φ (X + N / 3) + φ (X + 2 * N / 3) =
      φ X + φ (X + 1 / 3) + φ (X + 2 / 3) := by
  have hper : ∀ (y : ℝ) (n : ℕ), φ (y + n) = φ y := fun y n => by
    simpa using (hφ.nat_mul n) y
  obtain ⟨b, hb⟩ : ∃ b, N = 3 * b + 1 ∨ N = 3 * b + 2 := ⟨N / 3, by omega⟩
  rcases hb with hb | hb
  · have h1 : X + (N : ℝ) / 3 = (X + 1 / 3) + (b : ℕ) := by rw [hb]; push_cast; ring
    have h2 : X + 2 * (N : ℝ) / 3 = (X + 2 / 3) + ((2 * b : ℕ) : ℝ) := by
      rw [hb]; push_cast; ring
    rw [h1, h2, hper, hper]
  · have h1 : X + (N : ℝ) / 3 = (X + 2 / 3) + (b : ℕ) := by rw [hb]; push_cast; ring
    have h2 : X + 2 * (N : ℝ) / 3 = (X + 1 / 3) + ((2 * b + 1 : ℕ) : ℝ) := by
      rw [hb]; push_cast; ring
    rw [h1, h2, hper, hper]; ring

theorem BM.comp_mul {f : ℝ → ℝ} (hf : BM f) (a : ℝ) : BM (fun x => f (a * x)) := by
  simpa using hf.comp_affine a 0

theorem gg_add_nat (x : ℝ) (m : ℕ) : gg (x + m) = gg x := by
  simpa using (gg_periodic.nat_mul m) x

/-- Products of `g(m_s z)` over natural `m_s` are 1-periodic. -/
theorem prod_gg_periodic (m : ℕ → ℕ) (L : Finset ℕ) :
    Function.Periodic (fun z => ∏ s ∈ L, gg (m s * z)) 1 := by
  intro z
  apply Finset.prod_congr rfl
  intro s _
  rw [mul_add, mul_one]
  exact gg_add_nat _ _

theorem BM.prod_gg (m : ℕ → ℕ) (L : Finset ℕ) : BM (fun z => ∏ s ∈ L, gg (m s * z)) :=
  BM.prod L (fun _ _ => BM.gg_mul _)

theorem abs_prod_gg (m : ℕ → ℕ) (L : Finset ℕ) (z : ℝ) : |∏ s ∈ L, gg (m s * z)| = 1 := by
  rw [Finset.abs_prod]
  exact Finset.prod_eq_one (fun s _ => abs_gg _)

/-- The key third-averaging identity: if `A` averages to `c` over the shifts
by `j/3`, then `int_0^1 A(x) Xi(3x) dx = c int_0^1 Xi` for 1-periodic `Xi`. -/
theorem key_third {A Ξ : ℝ → ℝ} {c : ℝ} (hA : BM A) (hΞ : BM Ξ) (hp : Function.Periodic Ξ 1)
    (havg : ∀ x, A x + A (x + 1 / 3) + A (x + 2 / 3) = 3 * c) :
    ∫ x in (0 : ℝ)..1, A x * Ξ (3 * x) = c * ∫ x in (0 : ℝ)..1, Ξ x := by
  have hB : BM (fun x => A x * Ξ (3 * x)) := hA.mul (hΞ.comp_mul 3)
  have hsh : ∀ d : ℝ, BM (fun x => A (x + d) * Ξ (3 * x)) := fun d =>
    (by simpa using hA.comp_affine 1 d : BM (fun x => A (x + d))).mul (hΞ.comp_mul 3)
  have e1 : ∫ x in (1 / 3 : ℝ)..(2 / 3), A x * Ξ (3 * x) =
      ∫ x in (0 : ℝ)..(1 / 3), A (x + 1 / 3) * Ξ (3 * x) := by
    have := intervalIntegral.integral_comp_add_right (fun x => A x * Ξ (3 * x)) (1 / 3 : ℝ)
      (a := 0) (b := 1 / 3)
    rw [show (0 : ℝ) + 1 / 3 = 1 / 3 by norm_num,
      show (1 / 3 : ℝ) + 1 / 3 = 2 / 3 by norm_num] at this
    rw [← this]
    apply intervalIntegral.integral_congr
    intro x _
    simp only
    rw [show 3 * (x + 1 / 3) = 3 * x + 1 by ring, hp]
  have e2 : ∫ x in (2 / 3 : ℝ)..1, A x * Ξ (3 * x) =
      ∫ x in (0 : ℝ)..(1 / 3), A (x + 2 / 3) * Ξ (3 * x) := by
    have := intervalIntegral.integral_comp_add_right (fun x => A x * Ξ (3 * x)) (2 / 3 : ℝ)
      (a := 0) (b := 1 / 3)
    rw [show (0 : ℝ) + 2 / 3 = 2 / 3 by norm_num,
      show (1 / 3 : ℝ) + 2 / 3 = 1 by norm_num] at this
    rw [← this]
    apply intervalIntegral.integral_congr
    intro x _
    simp only
    rw [show 3 * (x + 2 / 3) = (3 * x + 1) + 1 by ring, hp, hp]
  have e3 : ∫ x in (0 : ℝ)..(1 / 3), (A x + A (x + 1 / 3) + A (x + 2 / 3)) * Ξ (3 * x) =
      (∫ x in (0 : ℝ)..(1 / 3), A x * Ξ (3 * x)) +
        (∫ x in (0 : ℝ)..(1 / 3), A (x + 1 / 3) * Ξ (3 * x)) +
        (∫ x in (0 : ℝ)..(1 / 3), A (x + 2 / 3) * Ξ (3 * x)) := by
    simp only [add_mul]
    rw [intervalIntegral.integral_add ((hB.add (hsh _)).ii _ _) ((hsh _).ii _ _),
      intervalIntegral.integral_add (hB.ii _ _) ((hsh _).ii _ _)]
  have e4 : ∫ x in (0 : ℝ)..(1 / 3), (A x + A (x + 1 / 3) + A (x + 2 / 3)) * Ξ (3 * x) =
      3 * c * ((3 : ℝ)⁻¹ * ∫ x in (0 : ℝ)..1, Ξ x) := by
    rw [intervalIntegral.integral_congr (g := fun x => (3 * c) * Ξ (3 * x))
      (fun x _ => by simp only; rw [havg]), intervalIntegral.integral_const_mul,
      intervalIntegral.integral_comp_mul_left Ξ (by norm_num : (3 : ℝ) ≠ 0)]
    norm_num
  rw [← intervalIntegral.integral_add_adjacent_intervals (b := 1 / 3) (hB.ii _ _) (hB.ii _ _),
    ← intervalIntegral.integral_add_adjacent_intervals (a := 1 / 3) (b := 2 / 3)
      (hB.ii _ _) (hB.ii _ _), e1, e2, ← add_assoc, ← e3, e4]
  ring

theorem two_pow_mod_three (k : ℕ) : 2 ^ k % 3 ≠ 0 := by
  intro h
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three (Nat.dvd_of_mod_eq_zero h)
  omega

/-- The single-row average: `sum_j g(2^k (x + j/3)) = 1`. -/
theorem avg_single (k : ℕ) (x : ℝ) :
    gg (2 ^ k * x) + gg (2 ^ k * (x + 1 / 3)) + gg (2 ^ k * (x + 2 / 3)) = 3 * (1 / 3) := by
  have h := third_perm gg_periodic (2 ^ k) (two_pow_mod_three k) (2 ^ k * x)
  push_cast at h
  rw [show (2 : ℝ) ^ k * (x + 1 / 3) = 2 ^ k * x + 2 ^ k / 3 by ring,
    show (2 : ℝ) ^ k * (x + 2 / 3) = 2 ^ k * x + 2 * 2 ^ k / 3 by ring, h, gg_third_sum]
  norm_num

/-- The double-row average: `sum_j g(2^(k+1)(x + j/3)) g(2^k (x + j/3)) = -1`. -/
theorem avg_double (k : ℕ) (x : ℝ) :
    gg (2 ^ (k + 1) * x) * gg (2 ^ k * x) +
      gg (2 ^ (k + 1) * (x + 1 / 3)) * gg (2 ^ k * (x + 1 / 3)) +
      gg (2 ^ (k + 1) * (x + 2 / 3)) * gg (2 ^ k * (x + 2 / 3)) = 3 * (-1 / 3) := by
  have hφ : Function.Periodic (fun X => gg X * gg (2 * X)) 1 := by
    intro X
    simp only
    rw [gg_periodic, show 2 * (X + 1) = 2 * X + ((2 : ℕ) : ℝ) by push_cast; ring, gg_add_nat]
  have h := third_perm hφ (2 ^ k) (two_pow_mod_three k) (2 ^ k * x)
  push_cast at h
  have hp := gg_pair_sum (2 ^ k * x)
  rw [pow_succ]
  have r : ∀ d : ℝ, gg (2 ^ k * 2 * (x + d)) * gg (2 ^ k * (x + d)) =
      gg (2 ^ k * x + 2 ^ k * d) * gg (2 * (2 ^ k * x + 2 ^ k * d)) := by
    intro d; rw [mul_comm]; congr 2 <;> ring
  rw [show 2 ^ k * 2 * x = 2 ^ k * 2 * (x + 0) by ring,
    show 2 ^ k * x = 2 ^ k * (x + 0) by ring, r, r, r]
  simp only [mul_zero, add_zero]
  rw [show (2 : ℝ) ^ k * (1 / 3) = 2 ^ k / 3 by ring,
    show (2 : ℝ) ^ k * (2 / 3) = 2 * 2 ^ k / 3 by ring, h]
  rw [show 2 * (2 ^ k * x + 1 / 3) = 2 * (2 ^ k * x) + 2 / 3 by ring] at *
  linarith [hp]

/-! ## Clock levels and the lowest-level decomposition -/

/-- Valid clock levels on rows `0, ..., M`: nondecreasing, and strictly higher
two rows on. -/
def ValidA (M : ℕ) (a : ℕ → ℕ) : Prop :=
  (∀ s s' : ℕ, s ≤ s' → s' ≤ M → a s ≤ a s') ∧ ∀ s : ℕ, s + 2 ≤ M → a s < a (s + 2)

/-- The row multipliers `n_s = 3^(a_s) 2^(M-s)`. -/
def nA (M : ℕ) (a : ℕ → ℕ) (s : ℕ) : ℕ := 3 ^ a s * 2 ^ (M - s)

/-- `G_L(y) = prod_(s in L) g(n_s y)`. -/
noncomputable def GG (n : ℕ → ℕ) (L : Finset ℕ) (y : ℝ) : ℝ := ∏ s ∈ L, gg (n s * y)

theorem GG_periodic (n : ℕ → ℕ) (L : Finset ℕ) : Function.Periodic (GG n L) 1 :=
  prod_gg_periodic n L

theorem BM.GG (n : ℕ → ℕ) (L : Finset ℕ) : BM (GG n L) := BM.prod_gg n L

theorem abs_GG (n : ℕ → ℕ) (L : Finset ℕ) (y : ℝ) : |GG n L y| = 1 := abs_prod_gg n L y

/-- The lowest occupied level of `L` splits `G_L(y) = A(3^l0 y) B(3^(l0+1) y)`,
with `A` averaging to `+-1/3` over third shifts and `B` the remaining levels. -/
theorem GG_decomp {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hne : L.Nonempty) :
    ∃ (l0 : ℕ) (A B : ℝ → ℝ) (c : ℝ) (L' : Finset ℕ),
      L' ⊆ L ∧
      (∀ y, GG (nA M a) L y = A (3 ^ l0 * y) * B (3 * (3 ^ l0 * y))) ∧
      (∀ y, GG (nA M a) L' y = B (3 ^ (l0 + 1) * y)) ∧
      BM A ∧ BM B ∧ Function.Periodic A 1 ∧ Function.Periodic B 1 ∧
      (∀ z, |B z| = 1) ∧ (∀ x, |A x| = 1) ∧
      (∀ x, A x + A (x + 1 / 3) + A (x + 2 / 3) = 3 * c) ∧ |c| = 1 / 3 ∧
      (L' = ∅ → 2 ≤ L.card → c = -1 / 3) := by
  classical
  set l0 := L.inf' hne a with hl0
  set L0 := L.filter (fun s => a s = l0) with hL0
  set L' := L.filter (fun s => ¬ a s = l0) with hL'
  have hl0le : ∀ s ∈ L, l0 ≤ a s := fun s hs => Finset.inf'_le a hs
  obtain ⟨s1, hs1, hs1e⟩ := Finset.exists_mem_eq_inf' hne a
  have hL0ne : L0.Nonempty := ⟨s1, Finset.mem_filter.mpr ⟨hs1, hs1e.symm⟩⟩
  set s0 := L0.min' hL0ne with hs0
  have hs0mem : s0 ∈ L0 := Finset.min'_mem L0 hL0ne
  have hs0L : s0 ∈ L := (Finset.mem_filter.mp hs0mem).1
  have hs0a : a s0 = l0 := (Finset.mem_filter.mp hs0mem).2
  have hsub : ∀ s ∈ L0, s = s0 ∨ s = s0 + 1 := by
    intro s hs
    have hsL := (Finset.mem_filter.mp hs).1
    have hsa := (Finset.mem_filter.mp hs).2
    have hle : s0 ≤ s := Finset.min'_le L0 s hs
    have hsM : s ≤ M := by have := hL hsL; simp at this; omega
    by_contra hne'
    push Not at hne'
    have h2 := ha.2 s0 (by omega)
    have h3 := ha.1 (s0 + 2) s (by omega) hsM
    omega
  -- the two factors
  set A : ℝ → ℝ := fun x => ∏ s ∈ L0, gg ((2 ^ (M - s) : ℕ) * x) with hA
  set B : ℝ → ℝ := fun z => ∏ s ∈ L', gg ((3 ^ (a s - l0 - 1) * 2 ^ (M - s) : ℕ) * z) with hB
  have hlev : ∀ s ∈ L', a s = (a s - l0 - 1) + 1 + l0 := by
    intro s hs
    have h1 := (Finset.mem_filter.mp hs).2
    have h2 := hl0le s (Finset.mem_filter.mp hs).1
    omega
  have hfacB : ∀ s ∈ L', ∀ y : ℝ, ((nA M a s : ℕ) : ℝ) * y =
      ((3 ^ (a s - l0 - 1) * 2 ^ (M - s) : ℕ) : ℝ) * (3 ^ (l0 + 1) * y) := by
    intro s hs y
    simp only [nA]; push_cast
    rw [hlev s hs, pow_add, pow_add]
    rw [show a s - l0 - 1 + 1 + l0 - l0 - 1 = a s - l0 - 1 by omega]
    ring
  refine ⟨l0, A, B, if s0 + 1 ∈ L0 then -1 / 3 else 1 / 3, L', Finset.filter_subset _ _,
    ?_, ?_, BM.prod_gg _ _, BM.prod_gg _ _, prod_gg_periodic _ _, prod_gg_periodic _ _,
    abs_prod_gg _ _, abs_prod_gg _ _, ?_, ?_, ?_⟩
  · intro y
    rw [GG, ← Finset.prod_filter_mul_prod_filter_not L (fun s => a s = l0)]
    congr 1
    · apply Finset.prod_congr rfl
      intro s hs
      have hsa := (Finset.mem_filter.mp hs).2
      congr 1
      simp only [nA]; push_cast; rw [hsa]; ring
    · apply Finset.prod_congr rfl
      intro s hs
      rw [hfacB s hs]
      congr 1; ring
  · intro y
    apply Finset.prod_congr rfl
    intro s hs
    rw [hfacB s hs]
  · intro x
    by_cases h1 : s0 + 1 ∈ L0
    · simp only [h1, ↓reduceIte]
      have hL0eq : L0 = {s0, s0 + 1} := by
        ext s
        constructor
        · intro hs; rcases hsub s hs with rfl | rfl <;> simp
        · intro hs; simp at hs; rcases hs with rfl | rfl
          · exact hs0mem
          · exact h1
      have hM : s0 + 1 ≤ M := by
        have := hL (Finset.mem_filter.mp h1).1; simp at this; omega
      simp only [hA, hL0eq]
      rw [Finset.prod_pair (by omega), Finset.prod_pair (by omega), Finset.prod_pair (by omega)]
      have hk : M - s0 = (M - (s0 + 1)) + 1 := by omega
      rw [hk]
      push_cast
      exact avg_double (M - (s0 + 1)) x
    · simp only [h1, ↓reduceIte]
      have hL0eq : L0 = {s0} := by
        ext s
        constructor
        · intro hs; rcases hsub s hs with rfl | rfl
          · simp
          · exact absurd hs h1
        · intro hs; simp at hs; rw [hs]; exact hs0mem
      simp only [hA, hL0eq, Finset.prod_singleton]
      push_cast
      exact avg_single (M - s0) x
  · split_ifs <;> norm_num [abs_div]
  · intro hL'e hcard
    have hL0L : L0 = L := by
      rw [hL0]
      apply Finset.filter_true_of_mem
      intro s hs
      by_contra hns
      have : s ∈ L' := Finset.mem_filter.mpr ⟨hs, hns⟩
      rw [hL'e] at this; simp at this
    obtain ⟨u, hu, hne2⟩ := Finset.exists_mem_ne hcard s0
    rw [← hL0L] at hu
    rcases hsub u hu with h | h
    · exact absurd h hne2
    · rw [h] at hu; simp only [hu, ↓reduceIte]

/-! ## Exact means of the digit characters -/

theorem abs_integral_le_one {f : ℝ → ℝ} (hf : BM f) (h1 : ∀ x, |f x| ≤ 1) :
    |∫ x in (0 : ℝ)..1, f x| ≤ 1 := by
  calc |∫ x in (0 : ℝ)..1, f x| ≤ ∫ x in (0 : ℝ)..1, |f x| :=
        intervalIntegral.abs_integral_le_integral_abs (by norm_num)
    _ ≤ ∫ x in (0 : ℝ)..1, (1 : ℝ) := by
        have habs : BM (fun x => |f x|) := by
          obtain ⟨hm, C, hC⟩ := hf
          exact ⟨hm.abs, C, fun x => by rw [abs_abs]; exact hC x⟩
        exact intervalIntegral.integral_mono_on (by norm_num) (habs.ii 0 1)
          ((BM.const 1).ii 0 1) (fun x _ => h1 x)
    _ = 1 := by simp

/-- Dilation by `3^l` in the integer form used below. -/
theorem integral_dilate_three {f : ℝ → ℝ} (hf : BM f) (hp : Function.Periodic f 1) (l : ℕ) :
    ∫ y in (0 : ℝ)..1, f (3 ^ l * y) = ∫ x in (0 : ℝ)..1, f x := by
  have := integral_dilate hf hp (3 ^ l) (Nat.one_le_pow _ _ (by norm_num))
  push_cast at this
  exact this

theorem Psi_periodic {A B : ℝ → ℝ} (hA : Function.Periodic A 1) (hB : Function.Periodic B 1) :
    Function.Periodic (fun x => A x * B (3 * x)) 1 := by
  intro x
  simp only
  rw [hA, show 3 * (x + 1) = (3 * x + 1) + 1 + 1 by ring, hB, hB, hB]

/-- One level step: `E[G_L] = c E[G_L']`. -/
theorem GG_mean_step {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hne : L.Nonempty) :
    ∃ (c : ℝ) (L' : Finset ℕ), L' ⊆ L ∧ |c| = 1 / 3 ∧ (L' = ∅ → 2 ≤ L.card → c = -1 / 3) ∧
      ∫ y in (0 : ℝ)..1, GG (nA M a) L y = c * ∫ y in (0 : ℝ)..1, GG (nA M a) L' y := by
  obtain ⟨l0, A, B, c, L', hL'L, hdec, hdec', hAm, hBm, hAp, hBp, hB1, hA1, havg, hc, hc2⟩ :=
    GG_decomp ha hL hne
  refine ⟨c, L', hL'L, hc, hc2, ?_⟩
  have hPsi : BM (fun x => A x * B (3 * x)) := hAm.mul (hBm.comp_mul 3)
  calc ∫ y in (0 : ℝ)..1, GG (nA M a) L y
      = ∫ y in (0 : ℝ)..1, (fun x => A x * B (3 * x)) (3 ^ l0 * y) := by
        apply intervalIntegral.integral_congr; intro y _; simp only; rw [hdec]
    _ = ∫ x in (0 : ℝ)..1, A x * B (3 * x) := integral_dilate_three hPsi (Psi_periodic hAp hBp) l0
    _ = c * ∫ x in (0 : ℝ)..1, B x := key_third hAm hBm hBp havg
    _ = c * ∫ y in (0 : ℝ)..1, GG (nA M a) L' y := by
        rw [← integral_dilate_three hBm hBp (l0 + 1)]
        congr 1
        apply intervalIntegral.integral_congr; intro y _; simp only; rw [hdec']

/-- A nonempty level set has `|E[G_L]| <= 1/3`. -/
theorem GG_mean_abs {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hne : L.Nonempty) :
    |∫ y in (0 : ℝ)..1, GG (nA M a) L y| ≤ 1 / 3 := by
  obtain ⟨c, L', _, hc, _, he⟩ := GG_mean_step ha hL hne
  rw [he, abs_mul, hc]
  have := abs_integral_le_one (BM.GG (nA M a) L') (fun y => le_of_eq (abs_GG _ _ y))
  linarith [abs_nonneg (∫ y in (0 : ℝ)..1, GG (nA M a) L' y)]

/-- Two or more selected rows give `E[G_L] <= 1/9`. -/
theorem GG_mean_two {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hcard : 2 ≤ L.card) :
    ∫ y in (0 : ℝ)..1, GG (nA M a) L y ≤ 1 / 9 := by
  have hne : L.Nonempty := Finset.card_pos.mp (by omega)
  obtain ⟨c, L', hL'L, hc, hc2, he⟩ := GG_mean_step ha hL hne
  rw [he]
  rcases L'.eq_empty_or_nonempty with h | h
  · rw [hc2 h hcard, h]
    simp [GG]
    norm_num
  · have h1 := GG_mean_abs ha (hL'L.trans hL) h
    have h2 : |c * ∫ y in (0 : ℝ)..1, GG (nA M a) L' y| ≤ 1 / 9 := by
      rw [abs_mul, hc]
      nlinarith [abs_nonneg (∫ y in (0 : ℝ)..1, GG (nA M a) L' y)]
    exact le_trans (le_abs_self _) h2

/-! ## Conditioning on the tripling coordinate -/

theorem periodic_comp_nat {f : ℝ → ℝ} (hf : Function.Periodic f 1) (n : ℕ) :
    Function.Periodic (fun x => f (n * x)) 1 := by
  intro x
  simp only
  rw [mul_add, mul_one]
  simpa using (hf.nat_mul n) (n * x)

theorem integral_comp_three {f : ℝ → ℝ} (hf : BM f) (hp : Function.Periodic f 1) :
    ∫ x in (0 : ℝ)..1, f (3 * x) = ∫ x in (0 : ℝ)..1, f x := by
  have := integral_dilate hf hp 3 (by norm_num)
  push_cast at this
  exact this

/-- `int (1 + A(x)B(3x))/2 * Xi(3x) <= (2/3) int Xi` for nonnegative 1-periodic `Xi`:
conditionally on `3x mod 1` the `+1` event has probability at most `2/3`. -/
theorem half_bound {A B Ξ : ℝ → ℝ} {c : ℝ} (hA : BM A) (hB : BM B) (hBp : Function.Periodic B 1)
    (hB1 : ∀ z, |B z| = 1) (hΞ : BM Ξ) (hΞp : Function.Periodic Ξ 1) (hΞ0 : ∀ z, 0 ≤ Ξ z)
    (havg : ∀ x, A x + A (x + 1 / 3) + A (x + 2 / 3) = 3 * c) (hc : |c| = 1 / 3) :
    ∫ x in (0 : ℝ)..1, (1 + A x * B (3 * x)) / 2 * Ξ (3 * x) ≤
      2 / 3 * ∫ x in (0 : ℝ)..1, Ξ x := by
  have hBΞ : BM (fun z => B z * Ξ z) := hB.mul hΞ
  have hBΞp : Function.Periodic (fun z => B z * Ξ z) 1 := by
    intro z; simp only; rw [hBp, hΞp]
  have e1 : ∫ x in (0 : ℝ)..1, (1 + A x * B (3 * x)) / 2 * Ξ (3 * x) =
      1 / 2 * (∫ x in (0 : ℝ)..1, Ξ (3 * x)) +
        1 / 2 * (∫ x in (0 : ℝ)..1, A x * (fun z => B z * Ξ z) (3 * x)) := by
    rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul,
      ← intervalIntegral.integral_add (((BM.const _).mul (hΞ.comp_mul 3)).ii _ _)
        (((BM.const _).mul (hA.mul (hBΞ.comp_mul 3))).ii _ _)]
    apply intervalIntegral.integral_congr; intro x _; simp only; ring
  have e2 := key_third hA hBΞ hBΞp havg
  have e3 := integral_comp_three hΞ hΞp
  have e4 : |∫ z in (0 : ℝ)..1, B z * Ξ z| ≤ ∫ z in (0 : ℝ)..1, Ξ z := by
    calc |∫ z in (0 : ℝ)..1, B z * Ξ z| ≤ ∫ z in (0 : ℝ)..1, |B z * Ξ z| :=
          intervalIntegral.abs_integral_le_integral_abs (by norm_num)
      _ = ∫ z in (0 : ℝ)..1, Ξ z := by
          apply intervalIntegral.integral_congr; intro z _
          simp only; rw [abs_mul, hB1, one_mul, abs_of_nonneg (hΞ0 z)]
  have e5 : c * ∫ z in (0 : ℝ)..1, B z * Ξ z ≤ 1 / 3 * ∫ z in (0 : ℝ)..1, Ξ z := by
    calc c * ∫ z in (0 : ℝ)..1, B z * Ξ z ≤ |c * ∫ z in (0 : ℝ)..1, B z * Ξ z| := le_abs_self _
      _ = 1 / 3 * |∫ z in (0 : ℝ)..1, B z * Ξ z| := by rw [abs_mul, hc]
      _ ≤ 1 / 3 * ∫ z in (0 : ℝ)..1, Ξ z := by linarith
  rw [e1, e2]
  linarith

/-- `Pr(G(y) = G(3y) = G(9y) = +1) <= 8/27`. -/
theorem GG_three_layer {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hne : L.Nonempty) :
    ∫ y in (0 : ℝ)..1, (1 + GG (nA M a) L y) / 2 * ((1 + GG (nA M a) L (3 * y)) / 2) *
      ((1 + GG (nA M a) L (9 * y)) / 2) ≤ 8 / 27 := by
  obtain ⟨l0, A, B, c, L', _, hdec, _, hAm, hBm, hAp, hBp, hB1, hA1, havg, hc, _⟩ :=
    GG_decomp ha hL hne
  set Ψ : ℝ → ℝ := fun x => A x * B (3 * x) with hΨ
  have hΨm : BM Ψ := hAm.mul (hBm.comp_mul 3)
  have hΨp : Function.Periodic Ψ 1 := Psi_periodic hAp hBp
  have hΨ1 : ∀ x, |Ψ x| ≤ 1 := fun x => by
    simp only [hΨ]; rw [abs_mul, hA1, hB1]; norm_num
  have hh : ∀ x, 0 ≤ (1 + Ψ x) / 2 := fun x => by
    have := (abs_le.mp (hΨ1 x)).1; linarith
  have hhm : BM (fun x => (1 + Ψ x) / 2) := by
    have := ((BM.const 1).add hΨm).mul (BM.const (1 / 2))
    simpa [div_eq_mul_inv] using this
  have hhp : Function.Periodic (fun x => (1 + Ψ x) / 2) 1 := by
    intro x; simp only; rw [hΨp]
  -- the three nested weights
  set Ξ2 : ℝ → ℝ := fun w => (1 + Ψ w) / 2 with hΞ2
  set Ξ1 : ℝ → ℝ := fun z => (1 + Ψ z) / 2 * Ξ2 (3 * z) with hΞ1
  have hΞ1m : BM Ξ1 := hhm.mul (hhm.comp_mul 3)
  have hΞ1p : Function.Periodic Ξ1 1 := by
    intro z; simp only [hΞ1, hΞ2]
    rw [hΨp, show 3 * (z + 1) = 3 * z + 1 + 1 + 1 by ring, hΨp, hΨp, hΨp]
  have hΞ10 : ∀ z, 0 ≤ Ξ1 z := fun z => mul_nonneg (hh z) (hh _)
  set Θ : ℝ → ℝ := fun x => (1 + Ψ x) / 2 * Ξ1 (3 * x) with hΘ
  have hΘm : BM Θ := hhm.mul (hΞ1m.comp_mul 3)
  have hΘp : Function.Periodic Θ 1 := by
    intro x; simp only [hΘ]
    rw [hΨp, show 3 * (x + 1) = 3 * x + 1 + 1 + 1 by ring, hΞ1p, hΞ1p, hΞ1p]
  have step0 : ∫ y in (0 : ℝ)..1, (1 + GG (nA M a) L y) / 2 * ((1 + GG (nA M a) L (3 * y)) / 2) *
      ((1 + GG (nA M a) L (9 * y)) / 2) = ∫ y in (0 : ℝ)..1, Θ (3 ^ l0 * y) := by
    apply intervalIntegral.integral_congr; intro y _
    simp only [hΘ, hΞ1, hΞ2, hΨ]
    rw [hdec, hdec, hdec]
    rw [show 3 ^ l0 * (3 * y) = 3 * (3 ^ l0 * y) by ring,
      show 3 ^ l0 * (9 * y) = 3 * (3 * (3 ^ l0 * y)) by ring]
    ring
  have b1 : ∫ x in (0 : ℝ)..1, Θ x ≤ 2 / 3 * ∫ z in (0 : ℝ)..1, Ξ1 z :=
    half_bound hAm hBm hBp hB1 hΞ1m hΞ1p hΞ10 havg hc
  have b2 : ∫ z in (0 : ℝ)..1, Ξ1 z ≤ 2 / 3 * ∫ w in (0 : ℝ)..1, Ξ2 w :=
    half_bound hAm hBm hBp hB1 hhm hhp hh havg hc
  have b3 : ∫ w in (0 : ℝ)..1, Ξ2 w ≤ 2 / 3 * ∫ w in (0 : ℝ)..1, (fun _ => (1 : ℝ)) w := by
    have := half_bound (Ξ := fun _ => (1 : ℝ)) hAm hBm hBp hB1 (BM.const 1)
      (fun _ => rfl) (fun _ => zero_le_one) havg hc
    simpa [hΞ2, hΨ] using this
  have b4 : 0 ≤ ∫ w in (0 : ℝ)..1, Ξ2 w :=
    intervalIntegral.integral_nonneg (by norm_num) (fun w _ => hh w)
  have b5 : 0 ≤ ∫ z in (0 : ℝ)..1, Ξ1 z :=
    intervalIntegral.integral_nonneg (by norm_num) (fun z _ => hΞ10 z)
  rw [step0, integral_dilate_three hΘm hΘp l0]
  simp only [intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_one] at b3
  nlinarith

/-! ## The single-refinement characters -/

/-- `F_L(y) = prod_(s in L) (-1)^(floor(m_s y))`. -/
noncomputable def FF (m : ℕ → ℕ) (L : Finset ℕ) (y : ℝ) : ℝ := ∏ s ∈ L, sg ⌊(m s : ℝ) * y⌋

theorem BM.FF (m : ℕ → ℕ) (L : Finset ℕ) : BM (FF m L) := BM.prod L (fun _ _ => BM.sg_floor _)

theorem FF_periodic (m : ℕ → ℕ) (L : Finset ℕ) : Function.Periodic (FF m L) 2 := by
  intro y
  apply Finset.prod_congr rfl
  intro s _
  rw [show (m s : ℝ) * (y + 2) = (m s : ℝ) * y + ((2 * m s : ℕ) : ℤ) by push_cast; ring,
    Int.floor_add_intCast, sg_add]
  rw [show ((2 * m s : ℕ) : ℤ) = 2 * (m s : ℤ) by push_cast; ring, sg_two_mul, mul_one]

theorem FF_mul_FF (m : ℕ → ℕ) (L : Finset ℕ) (y : ℝ) :
    FF m L y * FF (fun s => 3 * m s) L y = GG m L y := by
  rw [FF, FF, GG, ← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro s _
  rw [gg, sg_add]
  push_cast
  ring_nf

/-- `F_L` has mean zero over its period when `L` is nonempty. -/
theorem FF_mean_zero (M : ℕ) (b : ℕ → ℕ) {L : Finset ℕ} (hL : L ⊆ Finset.range (M + 1))
    (hne : L.Nonempty) :
    ∫ y in (0 : ℝ)..2, FF (fun s => 3 ^ b s * 2 ^ (M - s)) L y = 0 := by
  set m : ℕ → ℕ := fun s => 3 ^ b s * 2 ^ (M - s) with hm
  set s1 := L.max' hne
  have hs1 : s1 ∈ L := Finset.max'_mem L hne
  have hs1M : s1 ≤ M := by have := hL hs1; simp at this; omega
  set d : ℝ := 1 / 2 ^ (M - s1)
  have hflip : ∀ y, FF m L (y + d) = -FF m L y := by
    intro y
    have hfac : ∀ s ∈ L, (m s : ℝ) * (y + d) =
        (m s : ℝ) * y + ((3 ^ b s * 2 ^ (s1 - s) : ℕ) : ℤ) := by
      intro s hs
      have hss : s ≤ s1 := Finset.le_max' L s hs
      simp only [hm, d]; push_cast
      rw [show M - s = (M - s1) + (s1 - s) by omega, pow_add]
      field_simp
    have h1 : sg ((3 ^ b s1 * 2 ^ (s1 - s1) : ℕ) : ℤ) = -1 := by
      apply sg_odd
      simp only [Nat.sub_self, pow_zero, mul_one]
      have : Odd (3 ^ b s1) := Odd.pow (by decide)
      push_cast
      exact Int.odd_iff.mp (by exact_mod_cast this)
    have h2 : ∏ s ∈ L.erase s1, sg ((3 ^ b s * 2 ^ (s1 - s) : ℕ) : ℤ) = 1 := by
      apply Finset.prod_eq_one
      intro s hs
      have hne' := Finset.ne_of_mem_erase hs
      have hss : s ≤ s1 := Finset.le_max' L s (Finset.mem_of_mem_erase hs)
      rw [show 3 ^ b s * 2 ^ (s1 - s) = 2 * (3 ^ b s * 2 ^ (s1 - s - 1)) by
        obtain ⟨e, he⟩ : ∃ e, s1 - s = e + 1 := ⟨s1 - s - 1, by omega⟩
        rw [he, Nat.add_sub_cancel, pow_succ]; ring]
      push_cast
      exact sg_two_mul _
    have hprod : ∏ s ∈ L, sg ((3 ^ b s * 2 ^ (s1 - s) : ℕ) : ℤ) = -1 := by
      rw [← Finset.mul_prod_erase L _ hs1, h1, h2]; ring
    rw [FF, FF, Finset.prod_congr rfl (fun s hs => by rw [hfac s hs, Int.floor_add_intCast, sg_add]),
      Finset.prod_mul_distrib, hprod]
    ring
  have hp := FF_periodic m L
  have hsh := integral_shift hp d
  have : ∫ y in (0 : ℝ)..2, FF m L (y + d) = -∫ y in (0 : ℝ)..2, FF m L y := by
    rw [← intervalIntegral.integral_neg]
    apply intervalIntegral.integral_congr; intro y _; exact hflip y
  linarith

/-- The joint two-refinement annihilator event has mass at most `1/3` on a
period: `(1/2) int_0^2 (1 + F)(1 + F_3)/4 <= 1/3`. -/
theorem joint_bound {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {L : Finset ℕ}
    (hL : L ⊆ Finset.range (M + 1)) (hne : L.Nonempty) :
    ∫ y in (0 : ℝ)..2, (1 + FF (nA M a) L y) * (1 + FF (fun s => 3 * nA M a s) L y) / 4 ≤
      2 / 3 := by
  have h0 := FF_mean_zero M a hL hne
  have e0 : (fun s => 3 ^ a s * 2 ^ (M - s)) = nA M a := rfl
  rw [e0] at h0
  have h1 := FF_mean_zero M (fun s => a s + 1) hL hne
  have e3 : (fun s => 3 ^ (a s + 1) * 2 ^ (M - s)) = (fun s => 3 * nA M a s) := by
    funext s; simp only [nA]; ring
  rw [e3] at h1
  have hG := GG_mean_abs ha hL hne
  have hGp := GG_periodic (nA M a) L
  have hG2 : ∫ y in (0 : ℝ)..2, GG (nA M a) L y = 2 * ∫ y in (0 : ℝ)..1, GG (nA M a) L y := by
    have := hGp.intervalIntegral_add_zsmul_eq 2 0 (fun a b => (BM.GG _ _).ii a b)
    simp only [zero_add, zsmul_eq_mul, Int.cast_ofNat, mul_one] at this
    exact this
  have hF := BM.FF (nA M a) L
  have hF3 := BM.FF (fun s => 3 * nA M a s) L
  have e : ∫ y in (0 : ℝ)..2, (1 + FF (nA M a) L y) * (1 + FF (fun s => 3 * nA M a s) L y) / 4 =
      (∫ y in (0 : ℝ)..2, (1 : ℝ)) / 4 + (∫ y in (0 : ℝ)..2, FF (nA M a) L y) / 4 +
        (∫ y in (0 : ℝ)..2, FF (fun s => 3 * nA M a s) L y) / 4 +
        (∫ y in (0 : ℝ)..2, GG (nA M a) L y) / 4 := by
    have hpt : ∀ y, (1 + FF (nA M a) L y) * (1 + FF (fun s => 3 * nA M a s) L y) / 4 =
        1 / 4 + FF (nA M a) L y / 4 + FF (fun s => 3 * nA M a s) L y / 4 +
          GG (nA M a) L y / 4 := by
      intro y; rw [← FF_mul_FF]; ring
    rw [intervalIntegral.integral_congr (fun y _ => hpt y)]
    have i1 := (BM.const (1 / 4 : ℝ)).ii 0 2
    have i2 := (hF.ii 0 2).div_const 4
    have i3 := (hF3.ii 0 2).div_const 4
    have i4 := ((BM.GG (nA M a) L).ii 0 2).div_const 4
    rw [intervalIntegral.integral_add ((i1.add i2).add i3) i4,
      intervalIntegral.integral_add (i1.add i2) i3, intervalIntegral.integral_add i1 i2,
      intervalIntegral.integral_div, intervalIntegral.integral_div, intervalIntegral.integral_div]
    simp
  rw [e, h0, h1, hG2]
  simp only [intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_one]
  have := (abs_le.mp hG).2
  linarith

/-! ## Parity columns and supports -/

/-- The support of a parity vector, as natural row indices. -/
def suppN {M : ℕ} (v : Fin (M + 1) → ZMod 2) : Finset ℕ :=
  (Finset.univ.filter (fun s => v s = 1)).image Fin.val

theorem suppN_sub {M : ℕ} (v : Fin (M + 1) → ZMod 2) : suppN v ⊆ Finset.range (M + 1) := by
  intro n hn
  simp only [suppN, Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and] at hn
  obtain ⟨s, _, rfl⟩ := hn
  exact Finset.mem_range.mpr s.isLt

/-- The parity column `floor(m_s y) mod 2`, rows `0, ..., M`. -/
noncomputable def colY (M : ℕ) (m : ℕ → ℕ) (y : ℝ) : Fin (M + 1) → ZMod 2 :=
  fun s => ((⌊(m s : ℝ) * y⌋ : ℤ) : ZMod 2)

theorem chi_dot {M : ℕ} (v w : Fin (M + 1) → ZMod 2) :
    chi (v ⬝ᵥ w) = ∏ s ∈ Finset.univ.filter (fun s => v s = 1), chi (w s) := by
  rw [dotProduct, chi_sum, Finset.prod_filter]
  apply Finset.prod_congr rfl
  intro s _
  rcases zmod2_cases (v s) with h | h
  · rw [h, zero_mul]; simp [chi]
  · rw [h, one_mul]; simp

theorem prod_suppN {M : ℕ} (v : Fin (M + 1) → ZMod 2) (f : ℕ → ℝ) :
    ∏ n ∈ suppN v, f n = ∏ s ∈ Finset.univ.filter (fun s => v s = 1), f s := by
  rw [suppN, Finset.prod_image (fun a _ b _ h => Fin.ext h)]

theorem chi_dot_colY {M : ℕ} (v : Fin (M + 1) → ZMod 2) (m : ℕ → ℕ) (y : ℝ) :
    chi (v ⬝ᵥ colY M m y) = FF m (suppN v) y := by
  rw [chi_dot, FF, prod_suppN]
  rfl

theorem chi_dot_digit {M : ℕ} (v : Fin (M + 1) → ZMod 2) (m : ℕ → ℕ) (y : ℝ) :
    chi (v ⬝ᵥ (colY M m y + colY M (fun s => 3 * m s) y)) = GG m (suppN v) y := by
  rw [chi_dot, GG, prod_suppN]
  apply Finset.prod_congr rfl
  intro s _
  simp only [Pi.add_apply, colY, chi_add, gg, sg_add]
  push_cast
  rw [show 3 * (m s : ℝ) * y = 3 * ((m s : ℝ) * y) by ring]
  rfl

theorem suppN_nonempty {M : ℕ} {v : Fin (M + 1) → ZMod 2} (hv : v ≠ 0) : (suppN v).Nonempty := by
  obtain ⟨s, hs⟩ : ∃ s, v s ≠ 0 := by
    by_contra h; push Not at h; exact hv (funext h)
  have h1 : v s = 1 := by rcases zmod2_cases (v s) with h | h; exacts [absurd h hs, h]
  exact ⟨s, Finset.mem_image.mpr ⟨s, by simp [h1], rfl⟩⟩

/-- At most three nonzero combinations of three independent vectors are
single coordinate vectors. -/
theorem card_single_le {M : ℕ} (Λ : Fin 3 → Fin (M + 1) → ZMod 2)
    (hΛ : LinearIndependent (ZMod 2) Λ) :
    ((Finset.univ.filter (fun c : Fin 3 → ZMod 2 =>
      (suppN (∑ i, c i • Λ i)).card = 1))).card ≤ 3 := by
  classical
  set μ : (Fin 3 → ZMod 2) → (Fin (M + 1) → ZMod 2) := fun c => ∑ i, c i • Λ i with hμ
  set S1 := Finset.univ.filter (fun c : Fin 3 → ZMod 2 => (suppN (μ c)).card = 1)
  have hμinj : Function.Injective μ := by
    intro c c' h
    have := Fintype.linearIndependent_iff.mp hΛ (c - c') (by
      simp only [Pi.sub_apply, sub_smul, Finset.sum_sub_distrib]
      exact sub_eq_zero.mpr h)
    funext i; exact sub_eq_zero.mp (this i)
  -- each such combination is a coordinate vector
  have hsingle : ∀ c ∈ S1, ∃ s : Fin (M + 1), μ c = Pi.single s 1 := by
    intro c hc
    have hc1 := (Finset.mem_filter.mp hc).2
    obtain ⟨n, hn⟩ := Finset.card_eq_one.mp hc1
    have hnmem : n ∈ suppN (μ c) := by rw [hn]; simp
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hnmem
    refine ⟨s, funext fun r => ?_⟩
    by_cases hr : r = s
    · subst hr; simpa using hs
    · rw [Pi.single_apply]
      simp only [hr, ↓reduceIte]
      rcases zmod2_cases (μ c r) with h | h
      · exact h
      · exfalso
        have : r.val ∈ suppN (μ c) := Finset.mem_image.mpr ⟨r, by simp [h], rfl⟩
        rw [hn, Finset.mem_singleton] at this
        exact hr (Fin.ext this)
  choose! r hr using hsingle
  have hrinj : Set.InjOn r S1 := by
    intro c hc c' hc' h
    apply hμinj
    rw [hr c hc, hr c' hc', h]
  set R := S1.image r
  have hcard : R.card = S1.card := Finset.card_image_of_injOn hrinj
  -- the coordinate vectors of `R` are independent inside the span of `Λ`
  let b : R → (Fin (M + 1) → ZMod 2) := fun s => Pi.single (s : Fin (M + 1)) 1
  have hb : LinearIndependent (ZMod 2) b := by
    have := (Pi.basisFun (ZMod 2) (Fin (M + 1))).linearIndependent.comp
      (fun s : R => (s : Fin (M + 1))) Subtype.val_injective
    convert this using 1
    funext s
    simp [b]
  have hle : Submodule.span (ZMod 2) (Set.range b) ≤ Submodule.span (ZMod 2) (Set.range Λ) := by
    rw [Submodule.span_le]
    rintro _ ⟨⟨s, hs⟩, rfl⟩
    obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp hs
    simp only [b]
    rw [← hr c hc]
    exact Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩))
  have h1 := finrank_span_eq_card hb
  have h2 := Submodule.finrank_mono hle
  have h3 : Module.finrank (ZMod 2) (Submodule.span (ZMod 2) (Set.range Λ)) ≤ 3 := by
    have := finrank_span_le_card (R := ZMod 2) (Set.range Λ)
    refine le_trans this ?_
    rw [Set.toFinset_range]
    exact le_trans Finset.card_image_le (by simp)
  simp only [Fintype.card_coe] at h1
  omega

/-- A codimension-three digit event has mass at most `11/36` on a period. -/
theorem codim3_bound {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) (Λ : Fin 3 → Fin (M + 1) → ZMod 2)
    (hΛ : LinearIndependent (ZMod 2) Λ) :
    ∫ y in (0 : ℝ)..1, ∏ i, (1 + GG (nA M a) (suppN (Λ i)) y) / 2 ≤ 11 / 36 := by
  classical
  set n := nA M a
  set μ : (Fin 3 → ZMod 2) → (Fin (M + 1) → ZMod 2) := fun c => ∑ i, c i • Λ i with hμ
  have hexp : ∀ y, ∏ i, (1 + GG n (suppN (Λ i)) y) / 2 =
      1 / 8 * ∑ c : Fin 3 → ZMod 2, GG n (suppN (μ c)) y := by
    intro y
    have h1 : ∀ i, (1 + GG n (suppN (Λ i)) y) / 2 =
        1 / 2 * ∑ e : ZMod 2,
          chi (e * (Λ i ⬝ᵥ (colY M n y + colY M (fun s => 3 * n s) y))) := by
      intro i
      have hc0 : chi 0 = 1 := by simp [chi]
      rw [← chi_dot_digit, show (Finset.univ : Finset (ZMod 2)) = {0, 1} by decide,
        Finset.sum_pair (by decide), zero_mul, one_mul, hc0]
      ring
    simp_rw [h1, Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
    congr 1
    · norm_num
    · apply Finset.sum_congr rfl
      intro c _
      rw [← chi_dot_digit, ← chi_sum]
      congr 1
      simp only [hμ, sum_dotProduct, smul_dotProduct, smul_eq_mul]
  have hint : ∀ c : Fin 3 → ZMod 2, IntervalIntegrable (GG n (suppN (μ c))) MeasureTheory.volume 0 1 :=
    fun c => (BM.GG _ _).ii 0 1
  rw [intervalIntegral.integral_congr (fun y _ => hexp y), intervalIntegral.integral_const_mul,
    intervalIntegral.integral_finsetSum (fun c _ => hint c)]
  -- bound each mean
  have hb : ∀ c : Fin 3 → ZMod 2, c ≠ 0 →
      ∫ y in (0 : ℝ)..1, GG n (suppN (μ c)) y ≤
        1 / 9 + 2 / 9 * (if (suppN (μ c)).card = 1 then 1 else 0) := by
    intro c hc
    have hμc : μ c ≠ 0 := by
      intro h
      apply hc
      funext i
      exact Fintype.linearIndependent_iff.mp hΛ c h i
    have hne := suppN_nonempty hμc
    split_ifs with h1
    · have := GG_mean_abs ha (suppN_sub _) hne
      have := (abs_le.mp this).2
      linarith
    · have h2 : 2 ≤ (suppN (μ c)).card := by
        have := hne.card_pos; omega
      have := GG_mean_two ha (suppN_sub _) h2
      linarith
  have h0 : ∫ y in (0 : ℝ)..1, GG n (suppN (μ 0)) y = 1 := by
    have : μ 0 = 0 := by simp [hμ]
    rw [this]
    have : suppN (0 : Fin (M + 1) → ZMod 2) = ∅ := by
      simp [suppN]
    rw [this]; simp [GG]
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ (0 : Fin 3 → ZMod 2)), h0]
  have hsum : ∑ c ∈ Finset.univ.erase (0 : Fin 3 → ZMod 2), ∫ y in (0 : ℝ)..1, GG n (suppN (μ c)) y ≤
      ∑ c ∈ Finset.univ.erase (0 : Fin 3 → ZMod 2),
        (1 / 9 + 2 / 9 * (if (suppN (μ c)).card = 1 then (1 : ℝ) else 0)) :=
    Finset.sum_le_sum (fun c hc => hb c (Finset.ne_of_mem_erase hc))
  have hcount : ∑ c ∈ Finset.univ.erase (0 : Fin 3 → ZMod 2),
      (if (suppN (μ c)).card = 1 then (1 : ℝ) else 0) ≤ 3 := by
    rw [← Finset.sum_filter]
    simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
    have := card_single_le Λ hΛ
    have hsub : (Finset.univ.erase (0 : Fin 3 → ZMod 2)).filter
        (fun c => (suppN (μ c)).card = 1) ⊆
        Finset.univ.filter (fun c : Fin 3 → ZMod 2 => (suppN (∑ i, c i • Λ i)).card = 1) := by
      intro c hc
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hc ⊢
      exact hc.2
    have := (Finset.card_le_card hsub).trans this
    exact_mod_cast this
  have hcard7 : (Finset.univ.erase (0 : Fin 3 → ZMod 2)).card = 7 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ _)]; simp
  rw [Finset.sum_add_distrib, Finset.sum_const, hcard7, ← Finset.mul_sum] at hsum
  simp only [nsmul_eq_mul] at hsum
  push_cast at hsum
  nlinarith

/-! ## The three annihilator events on the period -/

/-- The four refinement columns `floor(3^j n_s y) mod 2`, `j = 0, ..., 3`. -/
noncomputable def cqY (M : ℕ) (a : ℕ → ℕ) (y : ℝ) : Fin 4 → Fin (M + 1) → ZMod 2 :=
  fun j => colY M (fun s => 3 ^ (j : ℕ) * nA M a s) y

/-- The joint event `v.W^h = v.W^(h+1) = 0`. -/
noncomputable def badW {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : Fin 4 → Fin (M + 1) → ZMod 2) :
    ℝ :=
  (1 + chi (v ⬝ᵥ cq 0)) / 2 * ((1 + chi (v ⬝ᵥ cq 1)) / 2)

/-- The event that three functionals annihilate the digit column `D^h`. -/
noncomputable def badD {M : ℕ} (Λ : Fin 3 → Fin (M + 1) → ZMod 2)
    (cq : Fin 4 → Fin (M + 1) → ZMod 2) : ℝ :=
  ∏ i, (1 + chi (Λ i ⬝ᵥ (cq 0 + cq 1))) / 2

/-- The event that `v` annihilates the three digit layers. -/
noncomputable def bad3 {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : Fin 4 → Fin (M + 1) → ZMod 2) :
    ℝ :=
  (1 + chi (v ⬝ᵥ (cq 0 + cq 1))) / 2 * ((1 + chi (v ⬝ᵥ (cq 1 + cq 2))) / 2) *
    ((1 + chi (v ⬝ᵥ (cq 2 + cq 3))) / 2)

theorem half_chi_nonneg (x : ZMod 2) : 0 ≤ (1 + chi x) / 2 := by
  rcases zmod2_cases x with h | h <;> simp [h, chi]

theorem half_chi_zero : (1 + chi 0) / 2 = 1 := by simp [chi]

theorem badW_nonneg {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : Fin 4 → Fin (M + 1) → ZMod 2) :
    0 ≤ badW v cq := mul_nonneg (half_chi_nonneg _) (half_chi_nonneg _)

theorem badD_nonneg {M : ℕ} (Λ : Fin 3 → Fin (M + 1) → ZMod 2)
    (cq : Fin 4 → Fin (M + 1) → ZMod 2) : 0 ≤ badD Λ cq :=
  Finset.prod_nonneg (fun _ _ => half_chi_nonneg _)

theorem bad3_nonneg {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : Fin 4 → Fin (M + 1) → ZMod 2) :
    0 ≤ bad3 v cq :=
  mul_nonneg (mul_nonneg (half_chi_nonneg _) (half_chi_nonneg _)) (half_chi_nonneg _)

theorem colY_shift {M : ℕ} (m : ℕ → ℕ) (j : ℕ) (y : ℝ) :
    colY M (fun s => 3 ^ j * m s) y = colY M m (3 ^ j * y) := by
  funext s; simp only [colY]; push_cast; ring_nf

theorem cqY_digit {M : ℕ} (a : ℕ → ℕ) (j : ℕ) (hj : j < 3) (y : ℝ) (v : Fin (M + 1) → ZMod 2) :
    chi (v ⬝ᵥ (cqY M a y ⟨j, by omega⟩ + cqY M a y ⟨j + 1, by omega⟩)) =
      GG (nA M a) (suppN v) (3 ^ j * y) := by
  simp only [cqY]
  rw [colY_shift, show (fun s => 3 ^ (j + 1) * nA M a s) = (fun s => 3 ^ j * (3 * nA M a s)) by
    funext s; ring, colY_shift, chi_dot_digit]

theorem badW_y {M : ℕ} (a : ℕ → ℕ) (v : Fin (M + 1) → ZMod 2) (y : ℝ) :
    badW v (cqY M a y) =
      (1 + FF (nA M a) (suppN v) y) * (1 + FF (fun s => 3 * nA M a s) (suppN v) y) / 4 := by
  simp only [badW, cqY]
  rw [show (fun s => 3 ^ ((0 : Fin 4) : ℕ) * nA M a s) = nA M a by funext s; simp,
    show (fun s => 3 ^ ((1 : Fin 4) : ℕ) * nA M a s) = (fun s => 3 * nA M a s) by funext s; simp,
    chi_dot_colY, chi_dot_colY]
  ring

theorem badD_y {M : ℕ} (a : ℕ → ℕ) (Λ : Fin 3 → Fin (M + 1) → ZMod 2) (y : ℝ) :
    badD Λ (cqY M a y) = ∏ i, (1 + GG (nA M a) (suppN (Λ i)) y) / 2 := by
  simp only [badD]
  apply Finset.prod_congr rfl
  intro i _
  have := cqY_digit (M := M) a 0 (by norm_num) y (Λ i)
  simp only [pow_zero, one_mul] at this
  rw [← this]
  rfl

theorem bad3_y {M : ℕ} (a : ℕ → ℕ) (v : Fin (M + 1) → ZMod 2) (y : ℝ) :
    bad3 v (cqY M a y) = (1 + GG (nA M a) (suppN v) y) / 2 *
      ((1 + GG (nA M a) (suppN v) (3 * y)) / 2) * ((1 + GG (nA M a) (suppN v) (9 * y)) / 2) := by
  have h0 := cqY_digit (M := M) a 0 (by norm_num) y v
  have h1 := cqY_digit (M := M) a 1 (by norm_num) y v
  have h2 := cqY_digit (M := M) a 2 (by norm_num) y v
  simp only [pow_zero, one_mul, pow_one] at h0 h1 h2
  rw [show (3 : ℝ) ^ 2 * y = 9 * y by ring] at h2
  simp only [bad3]
  rw [← h0, ← h1, ← h2]
  rfl

theorem periodic_two_of_one {f : ℝ → ℝ} (hf : BM f) (hp : Function.Periodic f 1) :
    ∫ y in (0 : ℝ)..2, f y = 2 * ∫ y in (0 : ℝ)..1, f y := by
  have := hp.intervalIntegral_add_zsmul_eq 2 0 (fun a b => hf.ii a b)
  simp only [zero_add, zsmul_eq_mul, Int.cast_ofNat, mul_one] at this
  exact this

theorem BM.half (f : ℝ → ℝ) (hf : BM f) : BM (fun y => (1 + f y) / 2) := by
  have := ((BM.const 1).add hf).mul (BM.const (1 / 2))
  simpa [div_eq_mul_inv] using this

theorem badW_period_bound {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {v : Fin (M + 1) → ZMod 2}
    (hv : v ≠ 0) : ∫ y in (0 : ℝ)..2, badW v (cqY M a y) ≤ 2 / 3 := by
  simp_rw [badW_y]
  exact joint_bound ha (suppN_sub v) (suppN_nonempty hv)

theorem badD_period_bound {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a)
    {Λ : Fin 3 → Fin (M + 1) → ZMod 2} (hΛ : LinearIndependent (ZMod 2) Λ) :
    ∫ y in (0 : ℝ)..2, badD Λ (cqY M a y) ≤ 2 / 3 := by
  simp_rw [badD_y]
  have hBM : BM (fun y => ∏ i, (1 + GG (nA M a) (suppN (Λ i)) y) / 2) :=
    BM.prod _ (fun i _ => BM.half _ (BM.GG _ _))
  have hp : Function.Periodic (fun y => ∏ i, (1 + GG (nA M a) (suppN (Λ i)) y) / 2) 1 := by
    intro y; simp only; simp_rw [GG_periodic (nA M a) _ y]
  rw [periodic_two_of_one hBM hp]
  have := codim3_bound ha Λ hΛ
  linarith

theorem bad3_period_bound {M : ℕ} {a : ℕ → ℕ} (ha : ValidA M a) {v : Fin (M + 1) → ZMod 2}
    (hv : v ≠ 0) : ∫ y in (0 : ℝ)..2, bad3 v (cqY M a y) ≤ 2 / 3 := by
  simp_rw [bad3_y]
  set G := GG (nA M a) (suppN v)
  have hG : BM G := BM.GG (nA M a) (suppN v)
  have hGp : Function.Periodic G 1 := GG_periodic (nA M a) (suppN v)
  have hBM : BM (fun y => (1 + G y) / 2 * ((1 + G (3 * y)) / 2) * ((1 + G (9 * y)) / 2)) :=
    ((BM.half _ hG).mul (BM.half _ (hG.comp_mul 3))).mul (BM.half _ (hG.comp_mul 9))
  have hp : Function.Periodic
      (fun y => (1 + G y) / 2 * ((1 + G (3 * y)) / 2) * ((1 + G (9 * y)) / 2)) 1 := by
    intro y; simp only
    rw [hGp, show 3 * (y + 1) = 3 * y + 1 + 1 + 1 by ring, hGp, hGp, hGp,
      show 9 * (y + 1) = 9 * y + ((9 : ℕ) : ℝ) by push_cast; ring]
    rw [show G (9 * y + ((9 : ℕ) : ℝ)) = G (9 * y) by simpa using (hGp.nat_mul 9) (9 * y)]
  rw [periodic_two_of_one hBM hp]
  have := GG_three_layer ha (suppN_sub v) (suppN_nonempty hv)
  linarith

end PeriodLaws

section PhaseMeasure

open MeasureTheory

/-! ## Phase measure: the logarithmic weight on a period -/

section Block

variable {f : ℝ → ℝ} {p : ℝ}

theorem ii_div_y (hf : BM f) {A B : ℝ} (hA : 0 < A) (hAB : A ≤ B) :
    IntervalIntegrable (fun y => f y / y) volume A B := by
  simp only [div_eq_mul_inv]
  refine (hf.ii A B).mul_continuousOn ?_
  apply ContinuousOn.inv₀ continuousOn_id
  intro y hy
  rw [Set.uIcc_of_le hAB] at hy
  exact ne_of_gt (lt_of_lt_of_le hA hy.1)

/-- One period: `int_A^(A+2) f(y)/y dy <= 2p/A`. -/
theorem block_one (hf : BM f) (hf0 : ∀ y, 0 ≤ f y) (hp : Function.Periodic f 2)
    (hmean : ∫ y in (0 : ℝ)..2, f y ≤ 2 * p) {A : ℝ} (hA : 0 < A) :
    ∫ y in A..(A + 2), f y / y ≤ 2 * p / A := by
  have h1 : ∫ y in A..(A + 2), f y / y ≤ ∫ y in A..(A + 2), f y / A := by
    apply intervalIntegral.integral_mono_on (by linarith) (ii_div_y hf hA (by linarith))
      ((hf.ii _ _).div_const A)
    intro y hy
    exact div_le_div_of_nonneg_left (hf0 y) hA hy.1
  have h2 : ∫ y in A..(A + 2), f y / A = (∫ y in (0 : ℝ)..2, f y) / A := by
    rw [intervalIntegral.integral_div, hp.intervalIntegral_add_eq A 0, zero_add]
  rw [h2] at h1
  calc _ ≤ (∫ y in (0 : ℝ)..2, f y) / A := h1
    _ ≤ 2 * p / A := div_le_div_of_nonneg_right hmean hA.le

/-- The logarithmic block bound `int_A^B f(y)/y dy <= p log(B/A) + 2p/A`. -/
theorem block_log (hf : BM f) (hf0 : ∀ y, 0 ≤ f y) (hp : Function.Periodic f 2)
    (hmean : ∫ y in (0 : ℝ)..2, f y ≤ 2 * p) (hp0 : 0 ≤ p) :
    ∀ K : ℕ, ∀ A B : ℝ, 0 < A → A ≤ B → B ≤ A + 2 * (K + 1) →
      ∫ y in A..B, f y / y ≤ p * Real.log (B / A) + 2 * p / A := by
  have hlog0 : ∀ A B : ℝ, 0 < A → A ≤ B → 0 ≤ Real.log (B / A) := fun A B hA hAB =>
    Real.log_nonneg (by rw [le_div_iff₀ hA]; linarith)
  have base : ∀ A B : ℝ, 0 < A → A ≤ B → B ≤ A + 2 →
      ∫ y in A..B, f y / y ≤ p * Real.log (B / A) + 2 * p / A := by
    intro A B hA hAB hB
    have h1 : ∫ y in A..B, f y / y ≤ ∫ y in A..(A + 2), f y / y := by
      rw [← intervalIntegral.integral_add_adjacent_intervals (b := B)
        (ii_div_y hf hA hAB) (ii_div_y hf (by linarith) hB)]
      have : 0 ≤ ∫ y in B..(A + 2), f y / y :=
        intervalIntegral.integral_nonneg hB (fun y hy =>
          div_nonneg (hf0 y) (by linarith [hy.1]))
      linarith
    have := block_one hf hf0 hp hmean hA
    have := hlog0 A B hA hAB
    nlinarith
  intro K
  induction K with
  | zero => intro A B hA hAB hB; exact base A B hA hAB (by simpa using hB)
  | succ K ih =>
    intro A B hA hAB hB
    rcases le_or_gt B (A + 2) with h | h
    · exact base A B hA hAB h
    · have hA2 : 0 < A + 2 := by linarith
      have e := intervalIntegral.integral_add_adjacent_intervals (b := A + 2)
        (ii_div_y hf hA (by linarith)) (ii_div_y hf hA2 h.le)
      have h1 := block_one hf hf0 hp hmean hA
      have h2 := ih (A + 2) B hA2 h.le (by push_cast at hB ⊢; linarith)
      have hlog : Real.log (B / A) = Real.log (B / (A + 2)) + Real.log ((A + 2) / A) := by
        rw [← Real.log_mul (div_pos (by linarith) hA2).ne' (div_pos hA2 hA).ne']
        congr 1; field_simp
      have hl2 : 2 / (A + 2) ≤ Real.log ((A + 2) / A) := by
        have := Real.one_sub_inv_le_log_of_pos (show 0 < (A + 2) / A by positivity)
        rw [inv_div] at this
        have e2 : 1 - A / (A + 2) = 2 / (A + 2) := by field_simp; ring
        linarith
      rw [← e, hlog]
      have : 2 * p / (A + 2) ≤ p * Real.log ((A + 2) / A) := by
        rw [show 2 * p / (A + 2) = p * (2 / (A + 2)) by ring]
        exact mul_le_mul_of_nonneg_left hl2 hp0
      linarith

/-- The phase bound on one sector: with `y = C 3^theta`,
`int_lo^hi f(C 3^theta) dtheta <= p (hi - lo) + 2p/(C 3^lo log 3)`. -/
theorem sector_bound (hf : BM f) (hf0 : ∀ y, 0 ≤ f y) (hp : Function.Periodic f 2)
    (hmean : ∫ y in (0 : ℝ)..2, f y ≤ 2 * p) (hp0 : 0 ≤ p) {C lo hi : ℝ} (hC : 0 < C)
    (hlohi : lo ≤ hi) :
    ∫ θ in lo..hi, f (C * (3 : ℝ) ^ θ) ≤
      p * (hi - lo) + 2 * p / (C * (3 : ℝ) ^ lo * Real.log 3) := by
  have hl3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  set F : ℝ → ℝ := fun θ => C * (3 : ℝ) ^ θ with hF
  set F' : ℝ → ℝ := fun θ => C * ((3 : ℝ) ^ θ * Real.log 3) with hF'
  have hFd : ∀ θ, HasDerivAt F (F' θ) θ := fun θ =>
    ((Real.hasStrictDerivAt_const_rpow (by norm_num : (0 : ℝ) < 3) θ).hasDerivAt).const_mul C
  have hFmono : StrictMono F := fun x y hxy => by
    simp only [hF]
    exact mul_lt_mul_of_pos_left (Real.rpow_lt_rpow_of_exponent_lt (by norm_num) hxy) hC
  set A := F lo
  set B := F hi
  have hA : 0 < A := by simp only [A, hF]; positivity
  have hAB : A ≤ B := hFmono.monotone hlohi
  set g : ℝ → ℝ := fun y => f y / (y * Real.log 3) with hg
  have hcv := integral_image_eq_integral_abs_deriv_smul (s := Set.Ioc lo hi) (f := F) (f' := F')
    measurableSet_Ioc (fun θ _ => (hFd θ).hasDerivWithinAt) hFmono.injective.injOn g
  have hrhs : ∫ θ in Set.Ioc lo hi, |F' θ| • g (F θ) = ∫ θ in Set.Ioc lo hi, f (C * (3 : ℝ) ^ θ) := by
    apply setIntegral_congr_fun measurableSet_Ioc
    intro θ _
    simp only [hF', hg, hF, smul_eq_mul]
    have h3 : 0 < (3 : ℝ) ^ θ := by positivity
    rw [abs_of_pos (by positivity)]
    field_simp
  have himg : F '' Set.Ioc lo hi ⊆ Set.Icc A B := by
    rintro _ ⟨θ, hθ, rfl⟩
    exact ⟨hFmono.monotone hθ.1.le, hFmono.monotone hθ.2⟩
  have hgint : IntegrableOn g (Set.Icc A B) := by
    have := (ii_div_y hf hA hAB).div_const (Real.log 3)
    rw [intervalIntegrable_iff_integrableOn_Icc_of_le hAB] at this
    refine this.congr_fun (fun y _ => ?_) measurableSet_Icc
    simp only [hg]; field_simp
  have hg0 : ∀ y ∈ Set.Icc A B, 0 ≤ g y := fun y hy =>
    div_nonneg (hf0 y) (mul_nonneg (by linarith [hy.1]) hl3.le)
  have hle : ∫ y in F '' Set.Ioc lo hi, g y ≤ ∫ y in Set.Icc A B, g y :=
    setIntegral_mono_set hgint (ae_restrict_of_forall_mem measurableSet_Icc hg0)
      (Filter.Eventually.of_forall himg)
  have hIcc : ∫ y in Set.Icc A B, g y = (∫ y in A..B, f y / y) / Real.log 3 := by
    rw [intervalIntegral.integral_of_le hAB, integral_Icc_eq_integral_Ioc, ← integral_div]
    apply setIntegral_congr_fun measurableSet_Ioc
    intro y _; simp only [hg]; field_simp
  -- the logarithmic block bound on `[A, B]`
  obtain ⟨K, hK⟩ := exists_nat_ge ((B - A) / 2)
  have hblk := block_log hf hf0 hp hmean hp0 K A B hA hAB (by
    rw [div_le_iff₀ (by norm_num)] at hK; linarith)
  have hBA : Real.log (B / A) = (hi - lo) * Real.log 3 := by
    simp only [B, A, hF]
    rw [show C * (3 : ℝ) ^ hi / (C * (3 : ℝ) ^ lo) = (3 : ℝ) ^ (hi - lo) by
      rw [Real.rpow_sub (by norm_num)]; field_simp]
    rw [Real.log_rpow (by norm_num)]
  rw [intervalIntegral.integral_of_le hlohi, ← hrhs, ← hcv]
  calc ∫ y in F '' Set.Ioc lo hi, g y ≤ (∫ y in A..B, f y / y) / Real.log 3 := hle.trans hIcc.le
    _ ≤ (p * Real.log (B / A) + 2 * p / A) / Real.log 3 :=
        div_le_div_of_nonneg_right hblk hl3.le
    _ = p * (hi - lo) + 2 * p / (C * (3 : ℝ) ^ lo * Real.log 3) := by
        rw [hBA]; simp only [A, hF]; field_simp

end Block

/-! ## Splitting `[0, 1]` at finitely many breakpoints -/

/-- If every breakpoint-free subinterval of `[0,1]` obeys `int <= p (v-u) + E`,
then `int_0^1 <= p + (#breakpoints + 1) E`. -/
theorem split_bound {Φ : ℝ → ℝ} (hΦ : BM Φ) (P : Finset ℝ) {p E : ℝ} (hE : 0 ≤ E)
    (hsec : ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ 1 → (∀ x ∈ P, x ∉ Set.Ioo u v) →
      ∫ θ in u..v, Φ θ ≤ p * (v - u) + E) :
    ∫ θ in (0 : ℝ)..1, Φ θ ≤ p + (P.card + 1) * E := by
  classical
  have key : ∀ n : ℕ, ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ 1 →
      (P.filter (fun x => x ∈ Set.Ioo u v)).card ≤ n →
      ∫ θ in u..v, Φ θ ≤ p * (v - u) + (n + 1) * E := by
    intro n
    induction n with
    | zero =>
      intro u v hu huv hv hc
      have h0 : ∀ x ∈ P, x ∉ Set.Ioo u v := by
        intro x hx hxi
        have : x ∈ P.filter (fun x => x ∈ Set.Ioo u v) := Finset.mem_filter.mpr ⟨hx, hxi⟩
        have := Finset.card_pos.mpr ⟨x, this⟩
        omega
      have := hsec u v hu huv hv h0
      push_cast; linarith
    | succ n ih =>
      intro u v hu huv hv hc
      by_cases hemp : (P.filter (fun x => x ∈ Set.Ioo u v)).Nonempty
      · set x := (P.filter (fun x => x ∈ Set.Ioo u v)).max' hemp
        have hxmem := Finset.max'_mem _ hemp
        have hxP := (Finset.mem_filter.mp hxmem).1
        have hxI := (Finset.mem_filter.mp hxmem).2
        have h1 : ∫ θ in u..x, Φ θ ≤ p * (x - u) + (n + 1) * E := by
          apply ih u x hu hxI.1.le (by linarith [hxI.2])
          have hsub : P.filter (fun y => y ∈ Set.Ioo u x) ⊆
              (P.filter (fun y => y ∈ Set.Ioo u v)).erase x := by
            intro y hy
            have hy1 := (Finset.mem_filter.mp hy)
            refine Finset.mem_erase.mpr ⟨ne_of_lt hy1.2.2, Finset.mem_filter.mpr
              ⟨hy1.1, hy1.2.1, lt_trans hy1.2.2 hxI.2⟩⟩
          have := Finset.card_le_card hsub
          rw [Finset.card_erase_of_mem hxmem] at this
          omega
        have h2 : ∫ θ in x..v, Φ θ ≤ p * (v - x) + E := by
          apply hsec x v (by linarith [hxI.1]) hxI.2.le hv
          intro y hy hyi
          have : y ∈ P.filter (fun y => y ∈ Set.Ioo u v) :=
            Finset.mem_filter.mpr ⟨hy, lt_trans hxI.1 hyi.1, hyi.2⟩
          have := Finset.le_max' _ y this
          linarith [hyi.1]
        rw [← intervalIntegral.integral_add_adjacent_intervals (hΦ.ii u x) (hΦ.ii x v)]
        push_cast
        linarith
      · have h0 : ∀ x ∈ P, x ∉ Set.Ioo u v := by
          intro x hx hxi
          exact hemp ⟨x, Finset.mem_filter.mpr ⟨hx, hxi⟩⟩
        have := hsec u v hu huv hv h0
        push_cast
        nlinarith
  have := key P.card 0 1 le_rfl zero_le_one le_rfl (Finset.card_filter_le _ _)
  simpa using this

end PhaseMeasure

section PhaseSectors

open MeasureTheory


/-! ## The ideal phase columns and their clock sectors -/

theorem half_lt_rho : 1 / 2 < L4361.rho := by
  rw [L4361.rho_eq_log, lt_div_iff₀ (Real.log_pos (by norm_num))]
  have h : Real.log 3 < Real.log 4 := Real.log_lt_log (by norm_num) (by norm_num)
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  linarith

/-- The ideal clock levels `a_s = ceil(s rho - theta)` as natural numbers. -/
noncomputable def aN (θ : ℝ) (s : ℕ) : ℕ := (⌈(s : ℝ) * L4361.rho - θ⌉).toNat

theorem aN_cast {θ : ℝ} (hθ1 : θ < 1) (s : ℕ) : ((aN θ s : ℕ) : ℤ) = ⌈(s : ℝ) * L4361.rho - θ⌉ := by
  apply Int.toNat_of_nonneg
  apply Int.le_ceil_iff.mpr
  have : 0 ≤ (s : ℝ) * L4361.rho := mul_nonneg (Nat.cast_nonneg _) L4361.rho_pos.le
  push_cast; linarith

theorem aN_valid {θ : ℝ} (hθ1 : θ < 1) (M : ℕ) : ValidA M (aN θ) := by
  constructor
  · intro s s' hss' _
    have h1 := aN_cast hθ1 s
    have h2 := aN_cast hθ1 s'
    have : ⌈(s : ℝ) * L4361.rho - θ⌉ ≤ ⌈(s' : ℝ) * L4361.rho - θ⌉ := Int.ceil_le_ceil (by
      have : (s : ℝ) ≤ s' := by exact_mod_cast hss'
      nlinarith [L4361.rho_pos])
    omega
  · intro s _
    have h1 := aN_cast hθ1 s
    have h2 := aN_cast hθ1 (s + 2)
    have : ⌈(s : ℝ) * L4361.rho - θ⌉ + 1 ≤ ⌈((s + 2 : ℕ) : ℝ) * L4361.rho - θ⌉ := by
      rw [← Int.ceil_add_one]
      apply Int.ceil_le_ceil
      push_cast
      linarith [half_lt_rho]
    omega

theorem fract_sub_eq {θ : ℝ} (hθ1 : θ < 1) (s : ℕ) :
    Int.fract (θ - (s : ℝ) * L4361.rho) = (aN θ s : ℝ) + θ - s * L4361.rho := by
  have h := aN_cast hθ1 s
  have h' : ((aN θ s : ℕ) : ℝ) = ((⌈(s : ℝ) * L4361.rho - θ⌉ : ℤ) : ℝ) := by exact_mod_cast h
  rw [h', Int.fract, show θ - (s : ℝ) * L4361.rho = -((s : ℝ) * L4361.rho - θ) by ring, Int.floor_neg]
  push_cast; ring

/-- The ideal parity columns at the four refinements `h + j`:
`floor(R 3^(h+j) 3^fract(theta - s rho)) mod 2`. -/
noncomputable def cqθ (R : ℝ) (h M : ℕ) (θ : ℝ) : Fin 4 → Fin (M + 1) → ZMod 2 :=
  fun j s => ((⌊R * 3 ^ (h + (j : ℕ)) * (3 : ℝ) ^ Int.fract (θ - ((s : ℕ) : ℝ) * L4361.rho)⌋ : ℤ) : ZMod 2)

theorem cqθ_periodic (R : ℝ) (h M : ℕ) (θ : ℝ) : cqθ R h M (θ + 1) = cqθ R h M θ := by
  funext j s
  simp only [cqθ]
  rw [show θ + 1 - ((s : ℕ) : ℝ) * L4361.rho = (θ - ((s : ℕ) : ℝ) * L4361.rho) + ((1 : ℤ) : ℝ) by push_cast; ring,
    Int.fract_add_intCast]

/-- On the unit phase interval the ideal columns are the period columns at
`y = C 3^theta` with `C = R 3^h / 2^M`, for the clock levels of `theta`. -/
theorem cqθ_eq (R : ℝ) (h M : ℕ) {θ : ℝ} (hθ1 : θ < 1) :
    cqθ R h M θ = cqY M (aN θ) (R * 3 ^ h / 2 ^ M * (3 : ℝ) ^ θ) := by
  funext j s
  simp only [cqθ, cqY, colY]
  have hs : (s : ℕ) ≤ M := Nat.lt_succ_iff.mp s.isLt
  have key : R * 3 ^ (h + (j : ℕ)) * (3 : ℝ) ^ Int.fract (θ - ((s : ℕ) : ℝ) * L4361.rho) =
      ((3 ^ (j : ℕ) * nA M (aN θ) s : ℕ) : ℝ) * (R * 3 ^ h / 2 ^ M * (3 : ℝ) ^ θ) := by
    rw [fract_sub_eq hθ1, Real.rpow_sub (by norm_num), Real.rpow_add (by norm_num),
      Real.rpow_natCast, L4361.three_rpow_rho_mul, nA]
    push_cast
    have h2 : (2 : ℝ) ^ M = 2 ^ (M - (s : ℕ)) * 2 ^ (s : ℕ) := by
      rw [← pow_add, Nat.sub_add_cancel hs]
    rw [h2, pow_add]
    field_simp
  rw [key]

/-- The clock breakpoints `fract(s rho)`, `1 <= s <= M`. -/
noncomputable def brk (M : ℕ) : Finset ℝ :=
  (Finset.Icc 1 M).image (fun s : ℕ => Int.fract ((s : ℝ) * L4361.rho))

theorem card_brk (M : ℕ) : (brk M).card ≤ M := by
  have := Finset.card_image_le (s := Finset.Icc 1 M) (f := fun s : ℕ => Int.fract ((s : ℝ) * L4361.rho))
  rw [brk]
  simpa using this

/-- Between consecutive breakpoints the clock levels are constant. -/
theorem aN_const {M : ℕ} {u v θ θ' : ℝ} (hu : 0 ≤ u) (hv : v ≤ 1)
    (hP : ∀ x ∈ brk M, x ∉ Set.Ioo u v) (hθ : θ ∈ Set.Ioo u v) (hθ' : θ' ∈ Set.Ioo u v)
    (s : ℕ) (hs : s ≤ M) : aN θ s = aN θ' s := by
  have key : ∀ θ1 θ2 : ℝ, θ1 ∈ Set.Ioo u v → θ2 ∈ Set.Ioo u v → θ1 ≤ θ2 →
      ⌈(s : ℝ) * L4361.rho - θ1⌉ = ⌈(s : ℝ) * L4361.rho - θ2⌉ := by
    intro θ1 θ2 h1 h2 h12
    have hle : ⌈(s : ℝ) * L4361.rho - θ2⌉ ≤ ⌈(s : ℝ) * L4361.rho - θ1⌉ := Int.ceil_le_ceil (by linarith)
    by_contra hne
    have hlt : ⌈(s : ℝ) * L4361.rho - θ2⌉ < ⌈(s : ℝ) * L4361.rho - θ1⌉ := lt_of_le_of_ne hle (Ne.symm hne)
    set n := ⌈(s : ℝ) * L4361.rho - θ2⌉
    have hn1 : (s : ℝ) * L4361.rho - θ2 ≤ n := Int.le_ceil _
    have hn2 : (n : ℝ) < (s : ℝ) * L4361.rho - θ1 := Int.lt_ceil.mp hlt
    set x := (s : ℝ) * L4361.rho - n
    have hx1 : θ1 < x := by simp only [x]; linarith
    have hx2 : x ≤ θ2 := by simp only [x]; linarith
    have hxI : x ∈ Set.Ioo u v := ⟨lt_trans h1.1 hx1, lt_of_le_of_lt hx2 h2.2⟩
    have hx0 : 0 < x := lt_of_le_of_lt hu hxI.1
    have hx1' : x < 1 := lt_of_lt_of_le hxI.2 hv
    have hs1 : 1 ≤ s := by
      by_contra h0
      have hs0 : s = 0 := by omega
      simp only [x, hs0, Nat.cast_zero, zero_mul, zero_sub] at hx0 hx1'
      have : (0 : ℤ) < -n := by exact_mod_cast hx0
      have : -n < (1 : ℤ) := by exact_mod_cast hx1'
      omega
    have hfr : Int.fract ((s : ℝ) * L4361.rho) = x := by
      rw [Int.fract, show ⌊(s : ℝ) * L4361.rho⌋ = n by
        rw [Int.floor_eq_iff]; constructor <;> simp only [x] at hx0 hx1' <;> linarith]
    exact hP x (Finset.mem_image.mpr ⟨s, Finset.mem_Icc.mpr ⟨hs1, hs⟩, hfr⟩) hxI
  simp only [aN]
  rcases le_total θ θ' with h | h
  · rw [key θ θ' hθ hθ' h]
  · rw [key θ' θ hθ' hθ h]

theorem cqY_congr {M : ℕ} {a b : ℕ → ℕ} (hab : ∀ s ≤ M, a s = b s) (y : ℝ) :
    cqY M a y = cqY M b y := by
  funext j s
  simp only [cqY, colY, nA]
  rw [hab s (Nat.lt_succ_iff.mp s.isLt)]

theorem cqY_periodic (M : ℕ) (a : ℕ → ℕ) (y : ℝ) : cqY M a (y + 2) = cqY M a y := by
  funext j s
  simp only [cqY, colY]
  rw [show ((3 ^ (j : ℕ) * nA M a s : ℕ) : ℝ) * (y + 2) =
      ((3 ^ (j : ℕ) * nA M a s : ℕ) : ℝ) * y + ((2 * (3 ^ (j : ℕ) * nA M a s) : ℕ) : ℤ) by
    push_cast; ring, Int.floor_add_intCast]
  push_cast
  have h2 : (2 : ZMod 2) = 0 := by decide
  rw [h2, zero_mul, add_zero]

/-- The phase-measure bound: with `R >= 1` and `3^h >= 60(M+1)2^M`, an event of
period mass at most `1/3` in every clock sector has phase measure at most
`31/90`. -/
theorem phase_bound {M h : ℕ} {R : ℝ} (hR : 1 ≤ R) (hh : 60 * (M + 1) * 2 ^ M ≤ 3 ^ h)
    (Bad : (Fin 4 → Fin (M + 1) → ZMod 2) → ℝ) (hB0 : ∀ cq, 0 ≤ Bad cq)
    (hBy : ∀ a : ℕ → ℕ, ValidA M a → BM (fun y => Bad (cqY M a y)) ∧
      ∫ y in (0 : ℝ)..2, Bad (cqY M a y) ≤ 2 / 3)
    (hBθ : BM (fun θ => Bad (cqθ R h M θ))) :
    ∫ θ in (0 : ℝ)..1, Bad (cqθ R h M θ) ≤ 31 / 90 := by
  have hl3 : 1 < Real.log 3 := L4361.one_lt_log_three
  set C : ℝ := R * 3 ^ h / 2 ^ M with hC
  have hCpos : 0 < C := by positivity
  set E : ℝ := 2 * (1 / 3) / (C * Real.log 3) with hE
  have hE0 : 0 ≤ E := by positivity
  have hsec : ∀ u v : ℝ, 0 ≤ u → u ≤ v → v ≤ 1 → (∀ x ∈ brk M, x ∉ Set.Ioo u v) →
      ∫ θ in u..v, Bad (cqθ R h M θ) ≤ 1 / 3 * (v - u) + E := by
    intro u v hu huv hv hP
    rcases eq_or_lt_of_le huv with heq | hlt
    · subst heq; simp [hE0]
    set θ0 := (u + v) / 2
    have hθ0 : θ0 ∈ Set.Ioo u v := ⟨by simp only [θ0]; linarith, by simp only [θ0]; linarith⟩
    set f : ℝ → ℝ := fun y => Bad (cqY M (aN θ0) y) with hf
    obtain ⟨hfm, hfmean⟩ := hBy (aN θ0) (aN_valid (by linarith [hθ0.2]) M)
    have hfp : Function.Periodic f 2 := fun y => by simp only [hf]; rw [cqY_periodic]
    have heq : ∫ θ in u..v, Bad (cqθ R h M θ) = ∫ θ in u..v, f (C * (3 : ℝ) ^ θ) := by
      apply intervalIntegral.integral_congr_ae
      have hae : ∀ᵐ x ∂volume, x ≠ v := MeasureTheory.ae_iff.mpr (by simp)
      filter_upwards [hae] with x hxv hx
      rw [Set.uIoc_of_le huv] at hx
      have hxI : x ∈ Set.Ioo u v := ⟨hx.1, lt_of_le_of_ne hx.2 hxv⟩
      simp only [hf]
      rw [cqθ_eq R h M (by linarith [hxI.2]), cqY_congr (fun s hs => aN_const hu hv hP hxI hθ0 s hs)]
    have hsb := sector_bound hfm (fun y => hB0 _) hfp (by linarith) (by norm_num : (0 : ℝ) ≤ 1 / 3)
      hCpos huv
    have h3u : 1 ≤ (3 : ℝ) ^ u := Real.one_le_rpow (by norm_num) hu
    have : 2 * (1 / 3) / (C * (3 : ℝ) ^ u * Real.log 3) ≤ E := by
      rw [hE]
      apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
      have : C * Real.log 3 ≤ C * (3 : ℝ) ^ u * Real.log 3 := by
        have := mul_le_mul_of_nonneg_left h3u hCpos.le
        nlinarith
      exact this
    rw [heq]
    linarith
  have hsplit := split_bound hBθ (brk M) hE0 hsec
  have hcard : ((brk M).card + 1 : ℝ) ≤ M + 1 := by
    have := card_brk M
    have : ((brk M).card : ℝ) ≤ M := by exact_mod_cast this
    linarith
  have hnum : ((M : ℝ) + 1) * E ≤ 1 / 90 := by
    have hh' : (60 * (M + 1) * 2 ^ M : ℝ) ≤ 3 ^ h := by exact_mod_cast hh
    have hCge : 60 * ((M : ℝ) + 1) ≤ C := by
      rw [hC, le_div_iff₀ (by positivity)]
      nlinarith [pow_pos (by norm_num : (0 : ℝ) < 2) M, pow_pos (by norm_num : (0 : ℝ) < 3) h]
    rw [hE, mul_div_assoc', div_le_iff₀ (by positivity)]
    nlinarith
  have : ((brk M).card + 1 : ℝ) * E ≤ (M + 1) * E := mul_le_mul_of_nonneg_right hcard hE0
  linarith

end PhaseSectors

section PhaseEvents

open MeasureTheory


/-! ## The three events on the phase circle -/

theorem BM.chi_dot {M : ℕ} (v : Fin (M + 1) → ZMod 2) (ψ : ℝ → Fin (M + 1) → ZMod 2)
    (hψ : ∀ s, Measurable (fun θ => chi (ψ θ s))) : BM (fun θ => chi (v ⬝ᵥ ψ θ)) := by
  simp_rw [Collatz.L9434.chi_dot]
  exact BM.prod _ (fun s _ => ⟨hψ s, 1, fun θ => le_of_eq (abs_chi _)⟩)

theorem meas_chi_add {ψ1 ψ2 : ℝ → ZMod 2} (h1 : Measurable (fun θ => chi (ψ1 θ)))
    (h2 : Measurable (fun θ => chi (ψ2 θ))) : Measurable (fun θ => chi (ψ1 θ + ψ2 θ)) := by
  simp_rw [chi_add]; exact h1.mul h2

theorem meas_chi_cqθ (R : ℝ) (h M : ℕ) (j : Fin 4) (s : Fin (M + 1)) :
    Measurable (fun θ => chi (cqθ R h M θ j s)) := by
  have hφ : Measurable (fun θ : ℝ => R * 3 ^ (h + (j : ℕ)) *
      (3 : ℝ) ^ Int.fract (θ - ((s : ℕ) : ℝ) * L4361.rho)) :=
    measurable_const.mul ((measurable_const : Measurable fun _ : ℝ => (3 : ℝ)).pow
      (measurable_fract.comp (measurable_id.sub_const _)))
  exact (measurable_from_top (f := sg)).comp (Int.measurable_floor.comp hφ)

theorem meas_chi_cqY (M : ℕ) (a : ℕ → ℕ) (j : Fin 4) (s : Fin (M + 1)) :
    Measurable (fun y => chi (cqY M a y j s)) :=
  (measurable_from_top (f := sg)).comp (Int.measurable_floor.comp
    (measurable_const.mul measurable_id))

/-- Any column family whose entries are floor parities of measurable maps
makes the three events bounded measurable. -/
theorem BM.badW_of {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : ℝ → Fin 4 → Fin (M + 1) → ZMod 2)
    (hcq : ∀ j s, Measurable (fun x => chi (cq x j s))) : BM (fun x => badW v (cq x)) :=
  (BM.half _ (BM.chi_dot v _ (hcq 0))).mul (BM.half _ (BM.chi_dot v _ (hcq 1)))

theorem BM.badD_of {M : ℕ} (Λ : Fin 3 → Fin (M + 1) → ZMod 2)
    (cq : ℝ → Fin 4 → Fin (M + 1) → ZMod 2)
    (hcq : ∀ j s, Measurable (fun x => chi (cq x j s))) : BM (fun x => badD Λ (cq x)) :=
  BM.prod _ (fun i _ => BM.half _ (BM.chi_dot (Λ i) (fun x => cq x 0 + cq x 1)
    (fun s => meas_chi_add (hcq 0 s) (hcq 1 s))))

theorem BM.bad3_of {M : ℕ} (v : Fin (M + 1) → ZMod 2) (cq : ℝ → Fin 4 → Fin (M + 1) → ZMod 2)
    (hcq : ∀ j s, Measurable (fun x => chi (cq x j s))) : BM (fun x => bad3 v (cq x)) :=
  ((BM.half _ (BM.chi_dot v (fun x => cq x 0 + cq x 1)
    (fun s => meas_chi_add (hcq 0 s) (hcq 1 s)))).mul
    (BM.half _ (BM.chi_dot v (fun x => cq x 1 + cq x 2)
      (fun s => meas_chi_add (hcq 1 s) (hcq 2 s))))).mul
    (BM.half _ (BM.chi_dot v (fun x => cq x 2 + cq x 3)
      (fun s => meas_chi_add (hcq 2 s) (hcq 3 s))))

/-- The three phase-measure bounds. -/
theorem phase_badW {M h : ℕ} {R : ℝ} (hR : 1 ≤ R) (hh : 60 * (M + 1) * 2 ^ M ≤ 3 ^ h)
    {v : Fin (M + 1) → ZMod 2} (hv : v ≠ 0) :
    ∫ θ in (0 : ℝ)..1, badW v (cqθ R h M θ) ≤ 31 / 90 :=
  phase_bound hR hh (badW v) (badW_nonneg v)
    (fun a ha => ⟨BM.badW_of v _ (meas_chi_cqY M a), badW_period_bound ha hv⟩)
    (BM.badW_of v _ (meas_chi_cqθ R h M))

theorem phase_badD {M h : ℕ} {R : ℝ} (hR : 1 ≤ R) (hh : 60 * (M + 1) * 2 ^ M ≤ 3 ^ h)
    {Λ : Fin 3 → Fin (M + 1) → ZMod 2} (hΛ : LinearIndependent (ZMod 2) Λ) :
    ∫ θ in (0 : ℝ)..1, badD Λ (cqθ R h M θ) ≤ 31 / 90 :=
  phase_bound hR hh (badD Λ) (badD_nonneg Λ)
    (fun a ha => ⟨BM.badD_of Λ _ (meas_chi_cqY M a), badD_period_bound ha hΛ⟩)
    (BM.badD_of Λ _ (meas_chi_cqθ R h M))

theorem phase_bad3 {M h : ℕ} {R : ℝ} (hR : 1 ≤ R) (hh : 60 * (M + 1) * 2 ^ M ≤ 3 ^ h)
    {v : Fin (M + 1) → ZMod 2} (hv : v ≠ 0) :
    ∫ θ in (0 : ℝ)..1, bad3 v (cqθ R h M θ) ≤ 31 / 90 :=
  phase_bound hR hh (bad3 v) (bad3_nonneg v)
    (fun a ha => ⟨BM.bad3_of v _ (meas_chi_cqY M a), bad3_period_bound ha hv⟩)
    (BM.bad3_of v _ (meas_chi_cqθ R h M))

end PhaseEvents

section Orbit

open Filter Topology


/-! ## The normalized orbit: phases, drift and the limit `R` -/

/-- `log_3 w_t`. -/
noncomputable def Lw (x0 t : ℕ) : ℝ := Real.logb 3 (L4361.w x0 t)

theorem theta_eq_fract (x0 t : ℕ) : theta x0 t = Int.fract (Lw x0 t) := by
  simp only [theta, Lw, L4361.a, Int.fract]

theorem theta_nonneg (x0 t : ℕ) : 0 ≤ theta x0 t := by
  rw [theta_eq_fract]; exact Int.fract_nonneg _

theorem theta_lt_one (x0 t : ℕ) : theta x0 t < 1 := by
  rw [theta_eq_fract]; exact Int.fract_lt_one _

/-- The drift `b_t = log_3 w_(t+1) - log_3 w_t - epsilon_t + rho`. -/
noncomputable def bd (x0 t : ℕ) : ℝ := Lw x0 (t + 1) - Lw x0 t - L4361.eps x0 t + L4361.rho

theorem logb_one_add_le {x : ℝ} (hx : 0 ≤ x) : Real.logb 3 (1 + x) ≤ x := by
  have h1 : Real.log (1 + x) ≤ x := by
    have := Real.log_le_sub_one_of_pos (show 0 < 1 + x by linarith); linarith
  have hl3 := L4361.one_lt_log_three
  rw [Real.logb, div_le_iff₀ (by linarith)]
  nlinarith [Real.log_nonneg (show (1 : ℝ) ≤ 1 + x by linarith)]

theorem bd_bounds (x0 t : ℕ) : 0 ≤ bd x0 t ∧ bd x0 t ≤ 1 / L4361.w x0 t := by
  have hw := L4361.w_pos x0 t
  have hw1 := L4361.one_le_w x0 t
  rcases L4361.step_cases x0 t with ⟨h, hz⟩ | ⟨h, hz⟩
  · have e : bd x0 t = Real.logb 3 (1 + 1 / L4361.w x0 t) := by
      simp only [bd, Lw, h, Nat.cast_zero, sub_zero]
      rw [L4361.w_succ_of_even h hz, L4361.rho, Real.logb_div (by linarith) (by norm_num),
        show (1 : ℝ) + 1 / L4361.w x0 t = (L4361.w x0 t + 1) / L4361.w x0 t by field_simp,
        Real.logb_div (by linarith) hw.ne']
      ring
    have h0 : 0 ≤ 1 / L4361.w x0 t := by positivity
    rw [e]
    exact ⟨Real.logb_nonneg (by norm_num) (by linarith), logb_one_add_le h0⟩
  · have e : bd x0 t = 0 := by
      simp only [bd, Lw, h, Nat.cast_one]
      rw [L4361.w_succ_of_odd h hz, L4361.rho, Real.logb_div (by positivity) (by norm_num),
        Real.logb_mul (by norm_num) hw.ne', Real.logb_self_eq_one (by norm_num)]
      ring
    rw [e]
    exact ⟨le_rfl, by positivity⟩

/-- The accumulated drift `B(t, i) = sum_(u<i) b_(t+u)`. -/
noncomputable def Bd (x0 t i : ℕ) : ℝ := ∑ u ∈ Finset.range i, bd x0 (t + u)

theorem Bd_nonneg (x0 t i : ℕ) : 0 ≤ Bd x0 t i :=
  Finset.sum_nonneg (fun u _ => (bd_bounds x0 (t + u)).1)

theorem Lw_add (x0 t i : ℕ) :
    Lw x0 (t + i) = Lw x0 t + ((L4361.oddCount x0 (t + i) : ℝ) - L4361.oddCount x0 t) -
      i * L4361.rho + Bd x0 t i := by
  induction i with
  | zero => simp [Bd]
  | succ i ih =>
    have hb : Lw x0 (t + i + 1) = Lw x0 (t + i) + L4361.eps x0 (t + i) - L4361.rho + bd x0 (t + i) := by
      simp only [bd]; ring
    rw [← add_assoc, hb, ih]
    simp only [Bd, Finset.sum_range_succ, L4361.oddCount_succ, ← add_assoc]
    push_cast; ring

theorem theta_add (x0 t i : ℕ) :
    theta x0 (t + i) = Int.fract (theta x0 t - i * L4361.rho + Bd x0 t i) := by
  rw [theta_eq_fract, theta_eq_fract, Lw_add]
  rw [show Lw x0 t + ((L4361.oddCount x0 (t + i) : ℝ) - L4361.oddCount x0 t) - i * L4361.rho + Bd x0 t i =
      (Int.fract (Lw x0 t) - i * L4361.rho + Bd x0 t i) +
        ((⌊Lw x0 t⌋ + ((L4361.oddCount x0 (t + i) : ℤ) - L4361.oddCount x0 t) : ℤ) : ℝ) by
    rw [← Int.self_sub_floor]; push_cast; ring, Int.fract_add_intCast]

theorem k_add (x0 t i : ℕ) :
    k x0 (t + i) - k x0 t = ⌈(i : ℝ) * L4361.rho - theta x0 t - Bd x0 t i⌉ := by
  have ha : L4361.a x0 (t + i) = L4361.a x0 t + ((L4361.oddCount x0 (t + i) : ℤ) -
      L4361.oddCount x0 t) + ⌊theta x0 t - i * L4361.rho + Bd x0 t i⌋ := by
    simp only [L4361.a]
    rw [show Real.logb 3 (L4361.w x0 (t + i)) = (theta x0 t - i * L4361.rho + Bd x0 t i) +
        ((⌊Lw x0 t⌋ + ((L4361.oddCount x0 (t + i) : ℤ) - L4361.oddCount x0 t) : ℤ) : ℝ) by
      rw [← Lw, Lw_add, theta_eq_fract, ← Int.self_sub_floor]; push_cast; ring,
      Int.floor_add_intCast]
    simp only [Lw]; ring
  simp only [k]
  rw [ha, show (i : ℝ) * L4361.rho - theta x0 t - Bd x0 t i = -(theta x0 t - i * L4361.rho + Bd x0 t i) by ring,
    Int.ceil_neg]
  ring

/-- `R_t = (z_0 + c_t)/(1 + c_t)`. -/
theorem Rt_eq (x0 t : ℕ) : Rt x0 t = ((L4361.z x0 0 : ℝ) + L4361.c x0 t) / (1 + L4361.c x0 t) := by
  have hc := L4361.c_nonneg x0 t
  simp only [Rt]
  rw [L4361.z_real, L4361.w_eq]
  field_simp

theorem z0_ge_one (x0 : ℕ) : (1 : ℝ) ≤ L4361.z x0 0 := by
  simp only [L4361.z]; push_cast; linarith [(Nat.cast_nonneg _ : (0 : ℝ) ≤ L4361.orbit x0 0)]

theorem one_le_Rt (x0 t : ℕ) : 1 ≤ Rt x0 t := by
  have hc := L4361.c_nonneg x0 t
  rw [Rt_eq, le_div_iff₀ (by linarith)]
  linarith [z0_ge_one x0]

theorem Rt_le_z0 (x0 t : ℕ) : Rt x0 t ≤ L4361.z x0 0 := by
  have hc := L4361.c_nonneg x0 t
  rw [Rt_eq, div_le_iff₀ (by linarith)]
  nlinarith [z0_ge_one x0]

theorem Rt_anti (x0 : ℕ) : Antitone (Rt x0) := by
  intro i j hij
  have hci := L4361.c_nonneg x0 i
  have hcj := L4361.c_nonneg x0 j
  have hc := L4361.c_mono x0 hij
  rw [Rt_eq, Rt_eq, div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [z0_ge_one x0]

theorem Rt_tendsto (x0 : ℕ) : Tendsto (Rt x0) atTop (𝓝 (Rlim x0)) := by
  have h := tendsto_atTop_ciInf (Rt_anti x0) ⟨1, by rintro _ ⟨t, rfl⟩; exact one_le_Rt x0 t⟩
  rw [Rlim, h.limUnder_eq]
  exact h

theorem Rlim_le (x0 t : ℕ) : Rlim x0 ≤ Rt x0 t :=
  (Rt_anti x0).le_of_tendsto (Rt_tendsto x0) t

theorem one_le_Rlim (x0 : ℕ) : 1 ≤ Rlim x0 :=
  ge_of_tendsto (Rt_tendsto x0) (Eventually.of_forall (fun t => one_le_Rt x0 t))

theorem Rlim_le_z0 (x0 : ℕ) : Rlim x0 ≤ L4361.z x0 0 := le_trans (Rlim_le x0 0) (Rt_le_z0 x0 0)

/-- `u_t^h' = floor(R_t 3^h' 3^theta_t)`. -/
theorem uq_eq (x0 h' t : ℕ) :
    uq x0 h' t = ⌊Rt x0 t * 3 ^ h' * (3 : ℝ) ^ theta x0 t⌋ := by
  have hw := L4361.w_pos x0 t
  simp only [uq, Rt]
  congr 1
  rw [theta, Real.rpow_sub (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) hw,
    Real.rpow_intCast, zpow_sub₀ (by norm_num), zpow_natCast]
  field_simp

end Orbit

section CleanStarts

open Filter Topology


/-! ## Late behaviour under DIV -/

theorem z_le_z0_w (x0 t : ℕ) : (L4361.z x0 t : ℝ) ≤ L4361.z x0 0 * L4361.w x0 t := by
  have h := Rt_le_z0 x0 t
  have hw := L4361.w_pos x0 t
  simp only [Rt] at h
  rwa [div_le_iff₀ hw] at h

theorem w_eventually_ge {x0 : ℕ} (hdiv : Div x0) (W : ℝ) :
    ∀ᶠ t in atTop, W ≤ L4361.w x0 t := by
  have hz0 : (0 : ℝ) < L4361.z x0 0 := by have := z0_ge_one x0; linarith
  have := (tendsto_natCast_atTop_atTop.comp hdiv).eventually_ge_atTop (W * L4361.z x0 0)
  filter_upwards [this] with t ht
  simp only [Function.comp] at ht
  have h1 := z_le_z0_w x0 t
  have h2 : (L4361.orbit x0 t : ℝ) ≤ L4361.z x0 t := by simp [L4361.z]
  have : W * L4361.z x0 0 ≤ L4361.z x0 0 * L4361.w x0 t := by linarith
  nlinarith

theorem bd_eventually_le {x0 : ℕ} (hdiv : Div x0) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ t in atTop, bd x0 t ≤ ε := by
  filter_upwards [w_eventually_ge hdiv (1 / ε)] with t ht
  have hw := L4361.w_pos x0 t
  calc bd x0 t ≤ 1 / L4361.w x0 t := (bd_bounds x0 t).2
    _ ≤ ε := by rw [div_le_iff₀ hw]; rw [div_le_iff₀ hε] at ht; linarith

theorem logR_eventually_le (x0 : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ t in atTop, |Real.logb 3 (Rt x0 t / Rlim x0)| ≤ ε := by
  have hR := one_le_Rlim x0
  have h1 : Tendsto (fun t => Rt x0 t / Rlim x0) atTop (𝓝 1) := by
    have := (Rt_tendsto x0).div_const (Rlim x0)
    rwa [div_self (by linarith)] at this
  have h2 : Tendsto (fun t => Real.logb 3 (Rt x0 t / Rlim x0)) atTop (𝓝 0) := by
    have hc : ContinuousAt (Real.logb 3) 1 := Real.continuousAt_logb (by norm_num)
    have := hc.tendsto.comp h1
    rw [Real.logb_one] at this
    exact this
  filter_upwards [(h2.eventually (Metric.closedBall_mem_nhds 0 hε))] with t ht
  simpa [Real.dist_eq] using ht

theorem legal_of {x0 h' t : ℕ} (hw : (3 : ℝ) ^ h' ≤ L4361.w x0 t) : Legal x0 h' t := by
  refine ⟨?_, by have := L4361.a_le x0 t; have : (0 : ℤ) ≤ h' := Nat.cast_nonneg _; omega⟩
  simp only [L4361.a]
  apply Int.le_floor.mpr
  have := Real.logb_le_logb_of_le (b := 3) (by norm_num) (by positivity) hw
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num), mul_one] at this
  exact_mod_cast this

/-! ## The limiting formula and phase stability -/

theorem fract_sub_int (θ : ℝ) (s : ℕ) :
    Int.fract (θ - s * L4361.rho) = (aS θ s : ℝ) + θ - s * L4361.rho := by
  rw [aS, Int.fract, show θ - (s : ℝ) * L4361.rho = -((s : ℝ) * L4361.rho - θ) by ring, Int.floor_neg]
  push_cast; ring

theorem ideal_val (x0 h M j s : ℕ) (hs : s ≤ M) (θ : ℝ) :
    nS M θ s * (3 ^ j * yPh x0 h M θ) =
      Rlim x0 * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (θ - s * L4361.rho) := by
  rw [fract_sub_int, Real.rpow_sub (by norm_num), Real.rpow_add (by norm_num),
    Real.rpow_intCast, L4361.three_rpow_rho_mul, nS, yPh]
  have h2 : (2 : ℝ) ^ M = 2 ^ (M - s) * 2 ^ s := by rw [← pow_add, Nat.sub_add_cancel hs]
  rw [h2, pow_add]
  field_simp

/-- No boundary of the ideal columns within distance `r` of `theta`. -/
def ZFree (R : ℝ) (h M : ℕ) (θ r : ℝ) : Prop :=
  ∀ s : ℕ, s ≤ M → ∀ j : ℕ, j ≤ 3 → ∀ θ' : ℝ, |θ' - θ| ≤ r →
    Int.fract (θ' - s * L4361.rho) ≠ 0 ∧ ∀ n : ℤ, R * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (θ' - s * L4361.rho) ≠ n

theorem ZFree.shift {R : ℝ} {h M : ℕ} {θ r : ℝ} (hZ : ZFree R h M θ r) (m : ℤ) :
    ZFree R h M (θ + m) r := by
  intro s hs j hj θ' hθ'
  have := hZ s hs j hj (θ' - m) (by rw [show θ' - m - θ = θ' - (θ + m) by ring]; exact hθ')
  rwa [show θ' - (m : ℝ) - s * L4361.rho = (θ' - s * L4361.rho) + ((-m : ℤ) : ℝ) by push_cast; ring,
    Int.fract_add_intCast] at this

theorem ZFree.mono {R : ℝ} {h M : ℕ} {θ r θ1 r1 : ℝ} (hZ : ZFree R h M θ r)
    (h1 : |θ1 - θ| + r1 ≤ r) : ZFree R h M θ1 r1 := by
  intro s hs j hj θ' hθ'
  apply hZ s hs j hj θ'
  calc |θ' - θ| = |(θ' - θ1) + (θ1 - θ)| := by ring_nf
    _ ≤ |θ' - θ1| + |θ1 - θ| := abs_add_le _ _
    _ ≤ r := by linarith

theorem ZFree.phi {R : ℝ} {h M : ℕ} {θ r : ℝ} (hZ : ZFree R h M θ r) {s : ℕ} (hs : s ≤ M) :
    r < Int.fract (θ - s * L4361.rho) ∧ Int.fract (θ - s * L4361.rho) < 1 - r ∧
      ∀ δ : ℝ, |δ| ≤ r → Int.fract (θ + δ - s * L4361.rho) = Int.fract (θ - s * L4361.rho) + δ := by
  set φ := Int.fract (θ - s * L4361.rho) with hφ
  have hφ0 : 0 ≤ φ := Int.fract_nonneg _
  have hφ1 : φ < 1 := Int.fract_lt_one _
  have hfl : θ - s * L4361.rho - φ = ⌊θ - s * L4361.rho⌋ := by rw [hφ, Int.self_sub_fract]
  have h1 : r < φ := by
    by_contra hle
    push Not at hle
    have hb : |(θ - φ) - θ| ≤ r := by
      rw [show θ - φ - θ = -φ by ring, abs_neg, abs_of_nonneg hφ0]; exact hle
    have := (hZ s hs 0 (by norm_num) (θ - φ) hb).1
    apply this
    rw [show θ - φ - s * L4361.rho = ((⌊θ - s * L4361.rho⌋ : ℤ) : ℝ) by linarith]
    exact Int.fract_intCast _
  have h2 : φ < 1 - r := by
    by_contra hle
    push Not at hle
    have hb : |(θ + (1 - φ)) - θ| ≤ r := by
      rw [show θ + (1 - φ) - θ = 1 - φ by ring, abs_of_nonneg (by linarith)]; linarith
    have := (hZ s hs 0 (by norm_num) (θ + (1 - φ)) hb).1
    apply this
    rw [show θ + (1 - φ) - s * L4361.rho = ((⌊θ - s * L4361.rho⌋ + 1 : ℤ) : ℝ) by push_cast; linarith]
    exact Int.fract_intCast _
  refine ⟨h1, h2, fun δ hδ => ?_⟩
  have hδ' := abs_le.mp hδ
  rw [Int.fract_eq_iff]
  refine ⟨by linarith, by linarith, ⌊θ - s * L4361.rho⌋, by linarith⟩

/-- A strictly increasing floor argument with no integer value on
`[phi - r, phi + r]` has constant floor there. -/
theorem floor_stab {c r φ φ1 φ2 : ℝ} (hc : 0 < c)
    (hno : ∀ φ' : ℝ, φ - r ≤ φ' → φ' ≤ φ + r → ∀ n : ℤ, c * (3 : ℝ) ^ φ' ≠ n)
    (h1 : φ - r ≤ φ1) (h12 : φ1 ≤ φ2) (h2 : φ2 ≤ φ + r) :
    ⌊c * (3 : ℝ) ^ φ1⌋ = ⌊c * (3 : ℝ) ^ φ2⌋ := by
  have hmono : c * (3 : ℝ) ^ φ1 ≤ c * (3 : ℝ) ^ φ2 :=
    mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le (by norm_num) h12) hc.le
  have hle := Int.floor_mono hmono
  by_contra hne
  have hlt : ⌊c * (3 : ℝ) ^ φ1⌋ < ⌊c * (3 : ℝ) ^ φ2⌋ := lt_of_le_of_ne hle hne
  set n := ⌊c * (3 : ℝ) ^ φ2⌋
  have hn1 : c * (3 : ℝ) ^ φ1 < n := by
    have := Int.lt_floor_add_one (c * (3 : ℝ) ^ φ1)
    have : ((⌊c * (3 : ℝ) ^ φ1⌋ + 1 : ℤ) : ℝ) ≤ n := by exact_mod_cast hlt
    push_cast at this; linarith
  have hn2 : (n : ℝ) ≤ c * (3 : ℝ) ^ φ2 := Int.floor_le _
  have hpos : 0 < (n : ℝ) := lt_of_le_of_lt (by positivity) hn1
  set φ' := Real.logb 3 (n / c)
  have hv : c * (3 : ℝ) ^ φ' = n := by
    rw [Real.rpow_logb (by norm_num) (by norm_num) (by positivity)]; field_simp
  have hφ1' : φ1 < φ' := by
    by_contra hh; push Not at hh
    have := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le (by norm_num : (1 : ℝ) ≤ 3)
      hh) hc.le
    linarith
  have hφ2' : φ' ≤ φ2 := by
    by_contra hh; push Not at hh
    have := mul_lt_mul_of_pos_left (Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1 : ℝ) < 3)
      hh) hc
    linarith
  exact hno φ' (by linarith) (by linarith) n hv

theorem ZFree.floor {R : ℝ} (hR : 0 < R) {h M : ℕ} {θ r : ℝ} (hZ : ZFree R h M θ r) {s j : ℕ}
    (hs : s ≤ M) (hj : j ≤ 3) {δ : ℝ} (hδ : |δ| ≤ r) :
    ⌊R * 3 ^ (h + j) * (3 : ℝ) ^ (Int.fract (θ - s * L4361.rho) + δ)⌋ =
      ⌊R * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (θ - s * L4361.rho)⌋ := by
  obtain ⟨_, _, hsh⟩ := hZ.phi hs
  set φ := Int.fract (θ - s * L4361.rho)
  have hno : ∀ φ' : ℝ, φ - r ≤ φ' → φ' ≤ φ + r → ∀ n : ℤ,
      R * 3 ^ (h + j) * (3 : ℝ) ^ φ' ≠ n := by
    intro φ' h1 h2 n
    have hb : |φ' - φ| ≤ r := abs_le.mpr ⟨by linarith, by linarith⟩
    have := (hZ s hs j hj (θ + (φ' - φ)) (by rw [show θ + (φ' - φ) - θ = φ' - φ by ring]; exact hb)).2 n
    rwa [hsh _ hb, show φ + (φ' - φ) = φ' by ring] at this
  have hδ' := abs_le.mp hδ
  have hc : 0 < R * 3 ^ (h + j) := by positivity
  rcases le_total δ 0 with hd | hd
  · exact floor_stab hc hno (by linarith) (by linarith) (by linarith)
  · exact (floor_stab hc hno (by linarith) (by linarith) (by linarith)).symm

/-- The ideal columns are constant on a boundary-free ball. -/
theorem ZFree.cqθ_eq {R : ℝ} (hR : 0 < R) {h M : ℕ} {θ r : ℝ} (hZ : ZFree R h M θ r) {θ' : ℝ}
    (hθ' : |θ' - θ| ≤ r) : cqθ R h M θ' = cqθ R h M θ := by
  funext j s
  have hs : (s : ℕ) ≤ M := Nat.lt_succ_iff.mp s.isLt
  have hj : (j : ℕ) ≤ 3 := Nat.lt_succ_iff.mp j.isLt
  obtain ⟨_, _, hsh⟩ := hZ.phi hs
  simp only [cqθ]
  rw [show θ' = θ + (θ' - θ) by ring, hsh _ hθ', hZ.floor hR hs hj hθ']

/-! ## Clean starts -/

/-- A start whose phase is boundary-free at radius `r`, with drift and `R`
errors at most `r/2` along its window, is clean. -/
theorem clean_of {x0 h M t : ℕ} {r : ℝ} (hZ : ZFree (Rlim x0) h M (theta x0 t) r)
    (hB : ∀ s ≤ M, Bd x0 t s ≤ r / 2)
    (hRe : ∀ s ≤ M, |Real.logb 3 (Rt x0 (t + s) / Rlim x0)| ≤ r / 2) : Clean x0 h M t := by
  have hR := one_le_Rlim x0
  intro s hs
  obtain ⟨h1, h2, hsh⟩ := hZ.phi hs
  set θ := theta x0 t
  set φ := Int.fract (θ - s * L4361.rho) with hφ
  have hB0 := Bd_nonneg x0 t s
  have hBs := hB s hs
  have hm : θ - s * L4361.rho = (⌊θ - s * L4361.rho⌋ : ℝ) + φ := (Int.floor_add_fract _).symm
  constructor
  · rw [k_add, aS]
    have e1 : ⌈(s : ℝ) * L4361.rho - θ - Bd x0 t s⌉ = -⌊θ - s * L4361.rho⌋ := by
      rw [Int.ceil_eq_iff]; push_cast; constructor <;> linarith
    have e2 : ⌈(s : ℝ) * L4361.rho - θ⌉ = -⌊θ - s * L4361.rho⌋ := by
      rw [Int.ceil_eq_iff]; push_cast; constructor <;> linarith
    rw [e1, e2]
  · intro j hj
    have hRt : 0 < Rt x0 (t + s) := lt_of_lt_of_le one_pos (one_le_Rt x0 (t + s))
    set ℓ := Real.logb 3 (Rt x0 (t + s) / Rlim x0)
    have hℓ : (3 : ℝ) ^ ℓ = Rt x0 (t + s) / Rlim x0 :=
      Real.rpow_logb (by norm_num) (by norm_num) (by positivity)
    have hδ : |Bd x0 t s + ℓ| ≤ r := by
      have := hRe s hs
      calc |Bd x0 t s + ℓ| ≤ |Bd x0 t s| + |ℓ| := abs_add_le _ _
        _ ≤ r := by rw [abs_of_nonneg hB0]; linarith
    have hfr : Int.fract (θ - s * L4361.rho + Bd x0 t s) = φ + Bd x0 t s := by
      rw [show θ - s * L4361.rho + Bd x0 t s = θ + Bd x0 t s - s * L4361.rho by ring]
      exact hsh _ (by rw [abs_of_nonneg hB0]; linarith)
    rw [uq_eq, theta_add, ideal_val x0 h M j s hs, hfr,
      ← hZ.floor (by linarith) hs hj hδ]
    congr 1
    rw [show Int.fract (θ - s * L4361.rho) + (Bd x0 t s + ℓ) = (φ + Bd x0 t s) + ℓ by rw [hφ]; ring,
      Real.rpow_add (by norm_num) _ ℓ, hℓ]
    field_simp

theorem three_pow_zmod (e : ℕ) : (((3 : ℤ) ^ e : ℤ) : ZMod 2) = 1 := by
  push_cast
  rw [show (3 : ZMod 2) = 1 by decide, one_pow]

theorem uq_clean {x0 h M t : ℕ} (hc : Clean x0 h M t) {s j : ℕ} (hs : s ≤ M) (hj : j ≤ 3) :
    uq x0 (h + j) (t + s) = ⌊Rlim x0 * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (theta x0 t - s * L4361.rho)⌋ := by
  rw [(hc s hs).2 j hj, ideal_val x0 h M j s hs]

theorem colW_clean {x0 h M t : ℕ} (hc : Clean x0 h M t) (j : Fin 4) :
    colW x0 (h + j) M t = cqθ (Rlim x0) h M (theta x0 t) j := by
  funext s
  have hs : (s : ℕ) ≤ M := Nat.lt_succ_iff.mp s.isLt
  have hj : (j : ℕ) ≤ 3 := Nat.lt_succ_iff.mp j.isLt
  simp only [colW, Wc, cqθ]
  rw [uq_clean hc hs hj, Int.cast_mul, three_pow_zmod, one_mul]

theorem colD_clean {x0 h M t : ℕ} (hc : Clean x0 h M t) (j : ℕ) (hj : j ≤ 2) :
    colD x0 (h + j) M t = cqθ (Rlim x0) h M (theta x0 t) ⟨j, by omega⟩ +
      cqθ (Rlim x0) h M (theta x0 t) ⟨j + 1, by omega⟩ := by
  have e1 := colW_clean hc ⟨j, by omega⟩
  have e2 := colW_clean hc ⟨j + 1, by omega⟩
  simp only at e1 e2
  rw [← e1, ← e2]
  funext s
  simp only [colD, colW, Dc, Pi.add_apply, ← add_assoc]
  push_cast
  rw [show (3 : ZMod 2) = 1 by decide]
  ring_nf
  rw [sub_eq_add_neg, ZMod.neg_eq_self_mod_two]

theorem floor_three_sub (X : ℝ) : 0 ≤ ⌊3 * X⌋ - 3 * ⌊X⌋ ∧ ⌊3 * X⌋ - 3 * ⌊X⌋ ≤ 2 := by
  have h1 := Int.floor_le X
  have h2 := Int.lt_floor_add_one X
  have h3 := Int.floor_le (3 * X)
  have h4 := Int.lt_floor_add_one (3 * X)
  have a1 : 3 * ⌊X⌋ ≤ ⌊3 * X⌋ := Int.le_floor.mpr (by push_cast; linarith)
  have a2 : ⌊3 * X⌋ < 3 * ⌊X⌋ + 3 := Int.floor_lt.mpr (by push_cast; linarith)
  omega

theorem uq_succ (x0 h' t : ℕ) :
    0 ≤ uq x0 (h' + 1) t - 3 * uq x0 h' t ∧ uq x0 (h' + 1) t - 3 * uq x0 h' t ≤ 2 := by
  have e : uq x0 (h' + 1) t = ⌊3 * ((L4361.z x0 t : ℝ) / (3 : ℝ) ^ (L4361.a x0 t - h'))⌋ := by
    simp only [uq]
    congr 1
    rw [show L4361.a x0 t - ((h' + 1 : ℕ) : ℤ) = (L4361.a x0 t - h') - 1 by push_cast; ring,
      zpow_sub₀ (by norm_num), zpow_one]
    field_simp
  rw [e]
  exact floor_three_sub _

theorem Dc_le_six {x0 h M t : ℕ} (hc : Clean x0 h M t) {s : ℕ} (hs : s ≤ M) (h' : ℕ) :
    Dc x0 h' t s ≤ 6 := by
  have hk := (hc s hs).1
  have hθ0 := theta_nonneg x0 t
  have hθ1 := theta_lt_one x0 t
  set e := L4367.Kc s - k x0 (t + s) + k x0 t
  have he : e = L4367.Kc s - aS (theta x0 t) s := by simp only [e]; rw [← hk]; ring
  have he1 : e ≤ 1 := by
    rw [he, L4367.Kc, aS]
    have : ⌈(s : ℝ) * L4361.rho⌉ - 1 ≤ ⌈(s : ℝ) * L4361.rho - theta x0 t⌉ := by
      rw [← Int.ceil_sub_one]; exact Int.ceil_le_ceil (by linarith)
    omega
  have hu := uq_succ x0 h' (t + s)
  simp only [Dc, Wc]
  have hpow : (3 : ℤ) ^ e.toNat ≤ 3 := by
    have : e.toNat ≤ 1 := by omega
    calc (3 : ℤ) ^ e.toNat ≤ 3 ^ 1 := pow_le_pow_right₀ (by norm_num) this
      _ = 3 := by norm_num
  have hpos : 0 < (3 : ℤ) ^ e.toNat := by positivity
  have : (3 : ℤ) ^ e.toNat * uq x0 (h' + 1) (t + s) - 3 * ((3 : ℤ) ^ e.toNat * uq x0 h' (t + s)) =
      (3 : ℤ) ^ e.toNat * (uq x0 (h' + 1) (t + s) - 3 * uq x0 h' (t + s)) := by ring
  rw [this]
  nlinarith [hu.1, hu.2]

end CleanStarts

section Counting

open MeasureTheory

/-! ## Counting rotation points -/

theorem integral_shift_int {Φ : ℝ → ℝ} (hp : Function.Periodic Φ 1) (a b : ℝ) (k : ℤ) :
    ∫ x in (a + k)..(b + k), Φ x = ∫ x in a..b, Φ x := by
  rw [← intervalIntegral.integral_comp_add_right]
  apply intervalIntegral.integral_congr
  intro x _
  simpa using (hp.int_mul k) x

/-- The `q` cells `[theta* - i p/q, theta* - i p/q + 1/q]` tile one period. -/
theorem cells_sum {Φ : ℝ → ℝ} (hΦ : BM Φ) (hp : Function.Periodic Φ 1) {p : ℤ} {q : ℕ}
    (hq : 0 < q) (hcop : IsCoprime (q : ℤ) p) (θs : ℝ) :
    ∑ i ∈ Finset.range q, ∫ x in (θs - i * p / q)..(θs - i * p / q + 1 / q), Φ x =
      ∫ x in (0 : ℝ)..1, Φ x := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hqz : (0 : ℤ) < q := by exact_mod_cast hq
  set J : ℕ → ℕ := fun i => (-((i : ℤ) * p) % q).toNat with hJ
  have hJz : ∀ i : ℕ, ((J i : ℕ) : ℤ) = -((i : ℤ) * p) % q := fun i =>
    Int.toNat_of_nonneg (Int.emod_nonneg _ hqz.ne')
  have hJlt : ∀ i, J i < q := fun i => by
    have := Int.emod_lt_of_pos (-((i : ℤ) * p)) hqz
    have := hJz i
    omega
  have hcell : ∀ i : ℕ, ∫ x in (θs - i * p / q)..(θs - i * p / q + 1 / q), Φ x =
      ∫ x in (θs + J i / q)..(θs + (J i + 1) / q), Φ x := by
    intro i
    have hdec : -((i : ℤ) * p) = q * (-((i : ℤ) * p) / q) + (J i : ℤ) := by
      rw [hJz]; exact (Int.mul_ediv_add_emod _ _).symm
    have hr : θs - i * p / q = (θs + J i / q) + ((-((i : ℤ) * p) / q : ℤ) : ℝ) := by
      have : ((-((i : ℤ) * p) : ℤ) : ℝ) = (q : ℝ) * ((-((i : ℤ) * p) / q : ℤ) : ℝ) + (J i : ℝ) := by
        exact_mod_cast hdec
      push_cast at this
      field_simp
      linarith
    rw [hr, show θs + (J i : ℝ) / q + ((-((i : ℤ) * p) / q : ℤ) : ℝ) + 1 / q =
      (θs + (J i + 1) / q) + ((-((i : ℤ) * p) / q : ℤ) : ℝ) by ring, integral_shift_int hp]
  have hinj : Set.InjOn J (Finset.range q) := by
    intro i hi i' hi' h
    simp only [Finset.coe_range, Set.mem_Iio] at hi hi'
    have h1 : -((i : ℤ) * p) % q = -((i' : ℤ) * p) % q := by rw [← hJz, ← hJz, h]
    have hdvd : (q : ℤ) ∣ ((i : ℤ) - i') * p := by
      have := Int.ModEq.dvd h1.symm
      rw [show -((i : ℤ) * p) - -((i' : ℤ) * p) = -(((i : ℤ) - i') * p) by ring] at this
      exact (dvd_neg).mp this
    have hd := hcop.dvd_of_dvd_mul_right hdvd
    have habs : |(i : ℤ) - i'| < q := by rw [abs_lt]; constructor <;> omega
    have := Int.eq_zero_of_abs_lt_dvd hd habs
    omega
  have himg : (Finset.range q).image J = Finset.range q := by
    apply Finset.eq_of_subset_of_card_le
    · intro j hj
      obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hj
      exact Finset.mem_range.mpr (hJlt i)
    · rw [Finset.card_image_of_injOn hinj]
  rw [Finset.sum_congr rfl (fun i _ => hcell i)]
  rw [← Finset.sum_image (f := fun j : ℕ => ∫ x in (θs + j / q)..(θs + (j + 1) / q), Φ x) hinj,
    himg]
  have := intervalIntegral.sum_integral_adjacent_intervals (f := Φ) (μ := volume)
    (a := fun k : ℕ => θs + k / q) (n := q) (fun k _ => hΦ.ii _ _)
  push_cast at this
  rw [this, show θs + (q : ℝ) / q = θs + 1 by field_simp, zero_div, add_zero,
    hp.intervalIntegral_add_eq θs 0, zero_add]

/-- Good rotation points carrying the event on their `2/q` ball number at most
`q int_0^1 Phi`. -/
theorem count_bad {Φ : ℝ → ℝ} (hΦ : BM Φ) (hp : Function.Periodic Φ 1) (hΦ0 : ∀ x, 0 ≤ Φ x)
    {ξ : ℝ} {p : ℤ} {q : ℕ} (hq : 0 < q) (hcop : IsCoprime (q : ℤ) p)
    (happ : |ξ - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2) (θs : ℝ) (G : ℕ → Prop) [DecidablePred G]
    (hG : ∀ i < q, G i → ∀ x : ℝ, |x - (θs - i * ξ)| ≤ 2 / q → Φ x = 1) :
    (((Finset.range q).filter G).card : ℝ) ≤ q * ∫ x in (0 : ℝ)..1, Φ x := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hq1 : (0 : ℝ) < 1 / q := by positivity
  set cell : ℕ → ℝ := fun i => ∫ x in (θs - i * p / q)..(θs - i * p / q + 1 / q), Φ x
  have hcell0 : ∀ i, 0 ≤ cell i := fun i =>
    intervalIntegral.integral_nonneg (by linarith) (fun x _ => hΦ0 x)
  have hcellG : ∀ i ∈ (Finset.range q).filter G, cell i = 1 / q := by
    intro i hi
    obtain ⟨hiq, hGi⟩ := Finset.mem_filter.mp hi
    have hiq' := Finset.mem_range.mp hiq
    have hdist : |(θs - i * ξ) - (θs - i * p / q)| ≤ 1 / q := by
      rw [show (θs - i * ξ) - (θs - i * p / q) = -(i * (ξ - p / q)) by ring, abs_neg, abs_mul,
        Nat.abs_cast]
      have hi' : (i : ℝ) ≤ q := by exact_mod_cast hiq'.le
      calc (i : ℝ) * |ξ - p / q| ≤ q * (1 / q ^ 2) := by
            apply mul_le_mul hi' happ.le (abs_nonneg _) hq'.le
        _ = 1 / q := by field_simp
    have : cell i = ∫ x in (θs - i * p / q)..(θs - i * p / q + 1 / q), (1 : ℝ) := by
      apply intervalIntegral.integral_congr
      intro x hx
      rw [Set.uIcc_of_le (by linarith)] at hx
      apply hG i hiq' hGi x
      calc |x - (θs - i * ξ)| = |(x - (θs - i * p / q)) - ((θs - i * ξ) - (θs - i * p / q))| := by
            ring_nf
        _ ≤ |x - (θs - i * p / q)| + |(θs - i * ξ) - (θs - i * p / q)| := abs_sub _ _
        _ ≤ 1 / q + 1 / q := by
            apply add_le_add _ hdist
            rw [abs_of_nonneg (by linarith [hx.1])]; linarith [hx.2]
        _ = 2 / q := by ring
    rw [this]; simp
  have hsum : ∑ i ∈ (Finset.range q).filter G, cell i ≤ ∑ i ∈ Finset.range q, cell i :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
      (fun i _ _ => hcell0 i)
  rw [Finset.sum_congr rfl hcellG, Finset.sum_const, nsmul_eq_mul] at hsum
  have htot := cells_sum hΦ hp hq hcop θs
  simp only [cell] at hsum
  rw [htot] at hsum
  have : (((Finset.range q).filter G).card : ℝ) * (1 / q) * q =
      (((Finset.range q).filter G).card : ℝ) := by field_simp
  nlinarith


/-! ## The boundary points -/

/-- The boundary points of the ideal columns in one period: the clock resets
`fract(s rho)` and the floor crossings `fract(s rho + log_3(n / (R 3^(h+j))))`. -/
noncomputable def bpts (R : ℝ) (h M : ℕ) : Finset ℝ :=
  (Finset.range (M + 1)).biUnion (fun s => (Finset.range 4).biUnion (fun j =>
    insert (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j))))))))

theorem bpts_mem {R : ℝ} (hR : 0 < R) {h M s j : ℕ} (hs : s ≤ M) (hj : j ≤ 3) {θ' : ℝ}
    (hb : Int.fract (θ' - s * L4361.rho) = 0 ∨
      ∃ n : ℤ, R * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (θ' - s * L4361.rho) = n) :
    ∃ b ∈ bpts R h M, ∃ m : ℤ, θ' = b + m := by
  have hmem : ∀ b, b ∈ insert (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j)))))) →
      b ∈ bpts R h M := by
    intro b hb'
    simp only [bpts, Finset.mem_biUnion, Finset.mem_range]
    exact ⟨s, by omega, j, by omega, hb'⟩
  have hfl := Int.floor_add_fract (θ' - s * L4361.rho)
  rcases hb with h0 | ⟨n, hn⟩
  · refine ⟨Int.fract ((s : ℝ) * L4361.rho), hmem _ (Finset.mem_insert_self _ _),
      ⌊(s : ℝ) * L4361.rho⌋ + ⌊θ' - s * L4361.rho⌋, ?_⟩
    have := Int.floor_add_fract ((s : ℝ) * L4361.rho)
    push_cast
    rw [h0] at hfl
    linarith
  · set X : ℝ := R * 3 ^ (h + j) with hX
    have hX0 : 0 < X := by positivity
    set φ := Int.fract (θ' - s * L4361.rho)
    have h31 : (1 : ℝ) ≤ 3 ^ φ := Real.one_le_rpow (by norm_num) (Int.fract_nonneg _)
    have h33 : (3 : ℝ) ^ φ < 3 := by
      have := Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1 : ℝ) < 3) (Int.fract_lt_one (θ' - s * L4361.rho))
      simpa using this
    have hnmem : n ∈ Finset.Ico ⌈X⌉ ⌈3 * X⌉ := by
      rw [Finset.mem_Ico]
      constructor
      · apply Int.ceil_le.mpr; rw [← hn]; nlinarith
      · apply Int.lt_ceil.mpr; rw [← hn]; nlinarith
    have hφ : φ = Real.logb 3 (n / X) := by
      rw [← hn, show X * (3 : ℝ) ^ φ / X = (3 : ℝ) ^ φ by field_simp,
        Real.logb_rpow (by norm_num) (by norm_num)]
    refine ⟨Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / X)),
      hmem _ (Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨n, hnmem, rfl⟩)),
      ⌊(s : ℝ) * L4361.rho + Real.logb 3 (n / X)⌋ + ⌊θ' - s * L4361.rho⌋, ?_⟩
    have := Int.floor_add_fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / X))
    push_cast
    rw [← hφ] at this ⊢
    linarith

theorem card_bpts {R : ℝ} (hR : 0 < R) {z0 : ℝ} (hRz : R ≤ z0) (h M : ℕ) :
    ((bpts R h M).card : ℝ) ≤ (M + 1) * (80 * 3 ^ h * z0 + 8) := by
  have hinner : ∀ s j : ℕ, ((insert (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j))))))).card : ℝ) ≤
      2 + 2 * z0 * 3 ^ (h + j) := by
    intro s j
    set X : ℝ := R * 3 ^ (h + j)
    have h1 := Finset.card_insert_le (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈X⌉ ⌈3 * X⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / X))))
    have h2 := Finset.card_image_le (s := Finset.Ico ⌈X⌉ ⌈3 * X⌉)
      (f := fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / X)))
    rw [Int.card_Ico] at h2
    have h3 : (((⌈3 * X⌉ - ⌈X⌉).toNat : ℕ) : ℝ) ≤ 2 * X + 1 := by
      have a1 := Int.ceil_lt_add_one (3 * X)
      have a2 := Int.le_ceil X
      rcases le_or_gt 0 (⌈3 * X⌉ - ⌈X⌉) with hh | hh
      · have : (((⌈3 * X⌉ - ⌈X⌉).toNat : ℕ) : ℝ) = ((⌈3 * X⌉ - ⌈X⌉ : ℤ) : ℝ) := by
          exact_mod_cast Int.toNat_of_nonneg hh
        rw [this]; push_cast; linarith
      · rw [Int.toNat_of_nonpos hh.le]; push_cast; positivity
    have hX : X ≤ z0 * 3 ^ (h + j) := by
      simp only [X]; exact mul_le_mul_of_nonneg_right hRz (by positivity)
    have : ((insert (Int.fract ((s : ℝ) * L4361.rho)) ((Finset.Ico ⌈X⌉ ⌈3 * X⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / X))))).card : ℝ) ≤
        (((⌈3 * X⌉ - ⌈X⌉).toNat : ℕ) : ℝ) + 1 := by exact_mod_cast le_trans h1 (by omega)
    linarith
  have hb := Finset.card_biUnion_le (s := Finset.range (M + 1)) (t := fun s =>
    (Finset.range 4).biUnion (fun j => insert (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j))))))))
  have hs : ∀ s : ℕ, (((Finset.range 4).biUnion (fun j => insert (Int.fract ((s : ℝ) * L4361.rho))
      ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
        (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j)))))))).card : ℝ) ≤
      80 * 3 ^ h * z0 + 8 := by
    intro s
    have hb2 := Finset.card_biUnion_le (s := Finset.range 4) (t := fun j =>
      insert (Int.fract ((s : ℝ) * L4361.rho))
        ((Finset.Ico ⌈R * 3 ^ (h + j)⌉ ⌈3 * (R * 3 ^ (h + j))⌉).image
          (fun n : ℤ => Int.fract ((s : ℝ) * L4361.rho + Real.logb 3 (n / (R * 3 ^ (h + j)))))))
    have := (Nat.cast_le (α := ℝ)).mpr hb2
    push_cast at this
    refine le_trans this (le_trans (Finset.sum_le_sum (fun j _ => hinner s j)) ?_)
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, pow_add]
    norm_num
    ring_nf
    rfl
  have := (Nat.cast_le (α := ℝ)).mpr hb
  push_cast at this
  rw [bpts]
  refine le_trans this (le_trans (Finset.sum_le_sum (fun s _ => hs s)) ?_)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  push_cast
  exact le_refl _

open Classical in
/-- At most `8 |bpts|` of the `q` rotation points see a boundary within `2/q`. -/
theorem card_notgood {R : ℝ} (hR : 0 < R) {h M : ℕ} {ξ : ℝ} {p : ℤ} {q : ℕ} (hq : 5 ≤ q)
    (hcop : IsCoprime (q : ℤ) p) (happ : |ξ - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2) (θs : ℝ) :
    (((Finset.range q).filter (fun i : ℕ => ¬ ZFree R h M (θs + i * ξ) (2 / q))).card : ℝ) ≤
      8 * (bpts R h M).card := by
  have hq' : (5 : ℝ) ≤ q := by exact_mod_cast hq
  have hq0 : (0 : ℝ) < q := by linarith
  have hsub : (Finset.range q).filter (fun i : ℕ => ¬ ZFree R h M (θs + i * ξ) (2 / q)) ⊆
      (bpts R h M).biUnion (fun b => (Finset.range q).filter
        (fun i : ℕ => Int.fract ((θs - b + 2 / q) + i * ξ) ∈ Set.Ico (0 : ℝ) (0 + 5 / (q : ℝ)))) := by
    intro i hi
    obtain ⟨hiq, hnz⟩ := Finset.mem_filter.mp hi
    simp only [ZFree, not_forall, not_and_or, not_not] at hnz
    obtain ⟨s, hs, j, hj, θ', hθ', hb⟩ := hnz
    have hb' : Int.fract (θ' - s * L4361.rho) = 0 ∨
        ∃ n : ℤ, R * 3 ^ (h + j) * (3 : ℝ) ^ Int.fract (θ' - s * L4361.rho) = n := by
      rcases hb with hb | ⟨n, hn⟩
      · exact Or.inl hb
      · exact Or.inr ⟨n, hn⟩
    obtain ⟨b, hbB, m, hm⟩ := bpts_mem hR hs hj hb'
    rw [Finset.mem_biUnion]
    refine ⟨b, hbB, Finset.mem_filter.mpr ⟨hiq, ?_⟩⟩
    have hθ'' := abs_le.mp hθ'
    have hfr : Int.fract ((θs - b + 2 / q) + i * ξ) = (θs - b + 2 / q) + i * ξ - m := by
      rw [Int.fract_eq_iff]
      have e4 : 4 / (q : ℝ) = 2 / q + 2 / q := by ring
      refine ⟨by linarith, ?_, ⟨m, by ring⟩⟩
      have : 4 / (q : ℝ) < 1 := by rw [div_lt_one hq0]; linarith
      linarith
    rw [hfr, Set.mem_Ico]
    constructor
    · linarith
    · have : 4 / (q : ℝ) < 5 / q := div_lt_div_of_pos_right (by norm_num) hq0
      have e4 : 4 / (q : ℝ) = 2 / q + 2 / q := by ring
      linarith
  have hcard := Finset.card_le_card hsub
  have hbu := Finset.card_biUnion_le (s := bpts R h M) (t := fun b => (Finset.range q).filter
    (fun i : ℕ => Int.fract ((θs - b + 2 / q) + i * ξ) ∈ Set.Ico (0 : ℝ) (0 + 5 / (q : ℝ))))
  have hblk : ∀ b ∈ bpts R h M, (((Finset.range q).filter
      (fun i : ℕ => Int.fract ((θs - b + 2 / q) + i * ξ) ∈ Set.Ico (0 : ℝ) (0 + 5 / (q : ℝ)))).card : ℝ) ≤ 8 := by
    intro b _
    have := L4361.block_count (ξ := ξ) (c := θs - b + 2 / q) (α := 0) (η := 5 / q)
      (by positivity) (by omega) hcop happ
    have e : (q : ℝ) * (5 / q) + 3 = 8 := by field_simp; norm_num
    linarith
  have h1 : (((Finset.range q).filter (fun i : ℕ => ¬ ZFree R h M (θs + i * ξ) (2 / q))).card : ℝ) ≤
      ∑ b ∈ bpts R h M, (((Finset.range q).filter
        (fun i : ℕ => Int.fract ((θs - b + 2 / q) + i * ξ) ∈ Set.Ico (0 : ℝ) (0 + 5 / (q : ℝ)))).card : ℝ) := by
    exact_mod_cast le_trans hcard hbu
  refine le_trans h1 (le_trans (Finset.sum_le_sum hblk) ?_)
  simp [mul_comm]

end Counting

/-! ## Ranks over `F_2` through annihilators -/

/-- A column set no nonzero functional annihilates has full row rank. -/
theorem rk_full {M : ℕ} (X : Set (Fin (M + 1) → ZMod 2))
    (hX : ∀ v : Fin (M + 1) → ZMod 2, v ≠ 0 → ∃ x ∈ X, v ⬝ᵥ x ≠ 0) : rk M X = M + 1 := by
  have htop : Submodule.span (ZMod 2) X = ⊤ := by
    by_contra hne
    obtain ⟨f, hf, hle⟩ := Submodule.exists_le_ker_of_lt_top _ (lt_top_iff_ne_top.mpr hne)
    set v : Fin (M + 1) → ZMod 2 := fun s => f (Pi.single s 1)
    have hfv : ∀ x, f x = v ⬝ᵥ x := by
      intro x
      conv_lhs => rw [pi_eq_sum_univ x]
      rw [map_sum, dotProduct]
      apply Finset.sum_congr rfl
      intro s _
      rw [map_smul, smul_eq_mul, mul_comm]
      simp only [v]
      congr 2
      funext j
      simp [Pi.single_apply, eq_comm]
    have hv : v ≠ 0 := by
      intro h0
      apply hf
      apply LinearMap.ext
      intro x
      rw [hfv, h0, zero_dotProduct, LinearMap.zero_apply]
    obtain ⟨x, hx, hvx⟩ := hX v hv
    apply hvx
    rw [← hfv]
    exact hle (Submodule.subset_span hx)
  rw [rk, htop, finrank_top, Module.finrank_fintype_fun_eq_card, Fintype.card_fin]

/-- A column set of rank at most `M - 2` is annihilated by three independent
functionals. -/
theorem rk_low {M : ℕ} (X : Set (Fin (M + 1) → ZMod 2)) (hlow : rk M X + 3 ≤ M + 1) :
    ∃ Λ : Fin 3 → Fin (M + 1) → ZMod 2, LinearIndependent (ZMod 2) Λ ∧
      ∀ i, ∀ x ∈ X, Λ i ⬝ᵥ x = 0 := by
  set W := Submodule.span (ZMod 2) X
  let B : (Fin (M + 1) → ZMod 2) →ₗ[ZMod 2] (Fin (M + 1) → ZMod 2) →ₗ[ZMod 2] ZMod 2 :=
    LinearMap.mk₂ (ZMod 2) (fun v w => v ⬝ᵥ w) add_dotProduct smul_dotProduct
      dotProduct_add dotProduct_smul
  let φ := B.compl₂ W.subtype
  have hrn := LinearMap.finrank_range_add_finrank_ker φ
  have hr : Module.finrank (ZMod 2) (LinearMap.range φ) ≤ Module.finrank (ZMod 2) W := by
    have := Submodule.finrank_le (LinearMap.range φ)
    rwa [Subspace.dual_finrank_eq] at this
  rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at hrn
  have hlow' : Module.finrank (ZMod 2) W + 3 ≤ M + 1 := hlow
  have h3 : 3 ≤ Module.finrank (ZMod 2) (LinearMap.ker φ) := by
    omega
  let b := Module.finBasis (ZMod 2) (LinearMap.ker φ)
  refine ⟨fun i => (b (Fin.castLE h3 i) : Fin (M + 1) → ZMod 2), ?_, ?_⟩
  · have := (b.linearIndependent.comp (Fin.castLE h3) (Fin.castLE_injective h3)).map'
      (LinearMap.ker φ).subtype (Submodule.ker_subtype _)
    exact this
  · intro i x hx
    have hker := (b (Fin.castLE h3 i)).2
    rw [LinearMap.mem_ker] at hker
    have := LinearMap.congr_fun hker ⟨x, Submodule.subset_span hx⟩
    exact this

section Banks

open Filter Topology


/-! ## Computable spans -/

theorem approx_iff (p : ℤ) (q : ℕ) (hq : 0 < q) :
    |L4361.rho - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 ↔
      (3 : ℝ) ^ (p * q - 1) < 2 ^ (q ^ 2) ∧ (2 : ℝ) ^ (q ^ 2) < 3 ^ (p * q + 1) := by
  have hq' : (0 : ℝ) < q := by exact_mod_cast hq
  have hq2 : (0 : ℝ) < (q : ℝ) ^ 2 := by positivity
  have h2 : (2 : ℝ) ^ (q ^ 2) = (3 : ℝ) ^ (((q ^ 2 : ℕ) : ℝ) * L4361.rho) := by
    rw [L4361.three_rpow_rho_mul]
  have e : |L4361.rho - (p : ℝ) / q| < 1 / (q : ℝ) ^ 2 ↔ |(q : ℝ) ^ 2 * L4361.rho - p * q| < 1 := by
    rw [show (q : ℝ) ^ 2 * L4361.rho - p * q = (q : ℝ) ^ 2 * (L4361.rho - p / q) by field_simp, abs_mul,
      abs_of_pos hq2, lt_div_iff₀ hq2, mul_comm]
  rw [e, abs_lt, h2, ← Real.rpow_intCast, ← Real.rpow_intCast,
    Real.rpow_lt_rpow_left_iff (by norm_num), Real.rpow_lt_rpow_left_iff (by norm_num)]
  push_cast
  constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith

theorem admissibleSpans_proof : admissibleSpans := by
  refine ⟨approx_iff, fun N => ?_⟩
  obtain ⟨p, q, hQ, hq, hcop, happ⟩ := L4361.exists_good_approx L4361.rho_irrational (N + 1)
  exact ⟨p, q, hcop.symm, happ, by omega⟩

/-! ## The pd count on a late window -/

open Classical in
/-- `5 #{pd in (T - q, T]} >= 2q - 3V` at a pd endpoint of depth at most `V`. -/
theorem pd_window {x0 V T q p0 : ℕ} (hp0 : L4367.IsPd x0 p0) (hTq : p0 + q ≤ T)
    (hT : L4367.IsPd x0 T) (hdep : L4367.dep x0 T ≤ V) :
    2 * (q : ℤ) - 3 * V ≤
      5 * (((Finset.range q).filter (fun i => L4367.IsPd x0 (T - q + 1 + i))).card : ℤ) := by
  set p := Nat.findGreatest (fun v => L4367.IsPd x0 v) (T - q)
  have hp : L4367.IsPd x0 p := Nat.findGreatest_spec (P := fun v => L4367.IsPd x0 v)
    (by omega : p0 ≤ T - q) hp0
  have hpT : p ≤ T - q := Nat.findGreatest_le _
  have hc := L4367.pd_count x0 (T - p) p T le_rfl hp hT (by omega)
  have hset : (Finset.Ioc p T).filter (fun v => L4367.IsPd x0 v) =
      ((Finset.range q).filter (fun i => L4367.IsPd x0 (T - q + 1 + i))).image
        (fun i => T - q + 1 + i) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_Ioc, Finset.mem_image, Finset.mem_range]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      have hv : T - q < v := by
        by_contra hle
        exact Nat.findGreatest_is_greatest (P := fun v => L4367.IsPd x0 v) h1 (by omega) h3
      have hq1 : q ≤ T := by omega
      have e : T - q + 1 + (v - (T - q + 1)) = v := by omega
      refine ⟨v - (T - q + 1), ⟨by omega, ?_⟩, e⟩
      rw [e]; exact h3
    · rintro ⟨i, ⟨hi, h3⟩, rfl⟩
      exact ⟨⟨by omega, by omega⟩, h3⟩
  rw [hset, Finset.card_image_of_injective _ (fun a b h => by simpa using h)] at hc
  have hq1 : q ≤ T := by omega
  have hs : 2 * (q : ℤ) - 3 * V ≤ L4367.score x0 p - L4367.score x0 T := by
    simp only [L4367.score]
    have : (p : ℤ) + q ≤ T := by omega
    have : (L4367.dep x0 T : ℤ) ≤ V := by exact_mod_cast hdep
    have : (0 : ℤ) ≤ L4367.dep x0 p := Nat.cast_nonneg _
    linarith
  linarith

/-! ## The banks -/

theorem cqθ_add_int (R : ℝ) (h M : ℕ) (θ : ℝ) (m : ℤ) : cqθ R h M (θ + m) = cqθ R h M θ := by
  funext j s
  simp only [cqθ]
  rw [show θ + (m : ℝ) - ((s : ℕ) : ℝ) * L4361.rho = (θ - ((s : ℕ) : ℝ) * L4361.rho) + m by ring,
    Int.fract_add_intCast]

theorem Bd_le {x0 t i : ℕ} {ε : ℝ} (h : ∀ u, t ≤ u → bd x0 u ≤ ε) : Bd x0 t i ≤ i * ε := by
  unfold Bd
  calc ∑ u ∈ Finset.range i, bd x0 (t + u) ≤ ∑ _u ∈ Finset.range i, ε :=
        Finset.sum_le_sum (fun u _ => h (t + u) (by omega))
    _ = i * ε := by simp

theorem chi_zero : chi 0 = 1 := by simp [chi]

open Classical in
theorem banks_proof : banks := by
  intro x0 hx0 hdiv V hH2 M hM h hh p q hcop happ hq
  set R := Rlim x0 with hRdef
  have hR1 : 1 ≤ R := one_le_Rlim x0
  have hR0 : 0 < R := by linarith
  have hRz : R ≤ L4361.z x0 0 := Rlim_le_z0 x0
  have hh1 : 60 * (M + 1) * 2 ^ M ≤ 3 ^ h := hh.1
  set J := Jb x0 M h with hJ
  have hq5 : 5 ≤ q := by omega
  have hq0 : (0 : ℝ) < q := by exact_mod_cast (by omega : 0 < q)
  have hcopq : IsCoprime (q : ℤ) p := hcop.symm
  have hcop' : IsCoprime (q : ℤ) (-p) := hcopq.neg_right
  have happ' : |(-L4361.rho) - ((-p : ℤ) : ℝ) / q| < 1 / (q : ℝ) ^ 2 := by
    push_cast
    rw [show -L4361.rho - -(p : ℝ) / q = -(L4361.rho - p / q) by ring, abs_neg]
    exact happ
  -- the onset
  set ε : ℝ := 1 / (2 * q * (q + M + 1)) with hεdef
  have hε : 0 < ε := by positivity
  obtain ⟨T1, hT1⟩ := eventually_atTop.mp (w_eventually_ge hdiv ((3 : ℝ) ^ (h + 3)))
  obtain ⟨T2, hT2⟩ := eventually_atTop.mp (bd_eventually_le hdiv hε)
  obtain ⟨T3, hT3⟩ := eventually_atTop.mp
    (logR_eventually_le x0 (by positivity : (0 : ℝ) < 1 / q / 2))
  obtain ⟨p0, -, hp0, -⟩ := hH2 0
  refine ⟨T1 + T2 + T3 + p0 + q, fun T hT hpd hdep => ?_⟩
  set t0 := T - q + 1 with ht0def
  have ht0 : T1 + T2 + T3 ≤ t0 := by omega
  refine ⟨?_, ?_⟩
  · intro t ht1 ht2 s hs j hj
    apply legal_of
    have := hT1 (t + s) (by omega)
    exact le_trans (pow_le_pow_right₀ (by norm_num) (by omega)) this
  set S := (Finset.Ioc (T - q) T).filter (fun t => L4367.IsPd x0 t ∧ Clean x0 h M t) with hS
  have hSmem : ∀ t ∈ S, T < t + q ∧ t ≤ T ∧ L4367.IsPd x0 t ∧ Clean x0 h M t := by
    intro t ht
    obtain ⟨h1, h2, h3⟩ := Finset.mem_filter.mp ht
    obtain ⟨a1, a2⟩ := Finset.mem_Ioc.mp h1
    exact ⟨by omega, a2, h2, h3⟩
  -- drift along the windows
  have hBd : ∀ t i, t0 ≤ t → i ≤ q + M → Bd x0 t i ≤ 1 / q / 2 := by
    intro t i ht hi
    have h1 := Bd_le (x0 := x0) (t := t) (i := i) (ε := ε) (fun u hu => hT2 u (by omega))
    have hi' : (i : ℝ) ≤ q + M := by exact_mod_cast hi
    have h2 : (i : ℝ) * ε ≤ (q + M) * ε := mul_le_mul_of_nonneg_right hi' hε.le
    have h3 : ((q : ℝ) + M) * ε ≤ 1 / q / 2 := by
      rw [hεdef, mul_one_div, div_le_iff₀ (by positivity)]
      field_simp
      nlinarith
    linarith
  set θs := theta x0 t0 with hθs
  -- good rotation points give clean starts with the ideal columns
  have hgood : ∀ i, i < q → ZFree R h M (θs + i * (-L4361.rho)) (2 / q) →
      Clean x0 h M (t0 + i) ∧ cqθ R h M (theta x0 (t0 + i)) = cqθ R h M (θs + i * (-L4361.rho)) := by
    intro i hi hZ
    set y := θs + i * (-L4361.rho) + Bd x0 t0 i with hy
    have hθy : theta x0 (t0 + i) = y + ((-⌊y⌋ : ℤ) : ℝ) := by
      rw [theta_add, show theta x0 t0 - i * L4361.rho + Bd x0 t0 i = y by rw [hy, hθs]; ring,
        Int.fract]
      push_cast; ring
    have hB0 := Bd_nonneg x0 t0 i
    have hB1 := hBd t0 i le_rfl (by omega)
    have hq2 : 1 / (q : ℝ) / 2 ≤ 1 / q := by
      have : (0 : ℝ) ≤ 1 / q := by positivity
      linarith
    have hdist : |y - (θs + i * (-L4361.rho))| ≤ 1 / q := by
      rw [hy, show θs + i * (-L4361.rho) + Bd x0 t0 i - (θs + i * (-L4361.rho)) = Bd x0 t0 i by ring,
        abs_of_nonneg hB0]
      linarith
    have hZy : ZFree R h M y (1 / q) := hZ.mono (by
      have : (2 : ℝ) / q = 1 / q + 1 / q := by ring
      linarith)
    have hZt : ZFree R h M (theta x0 (t0 + i)) (1 / q) := by rw [hθy]; exact hZy.shift _
    constructor
    · apply clean_of hZt
      · intro s hs
        exact hBd (t0 + i) s (by omega) (by omega)
      · intro s hs
        exact hT3 (t0 + i + s) (by omega)
    · rw [hθy, cqθ_add_int]
      have : (1 : ℝ) / q ≤ 2 / q := div_le_div_of_nonneg_right (by norm_num) hq0.le
      exact hZ.cqθ_eq hR0 (by linarith)
  -- the counting principle: every event of phase measure at most `31/90` misses a clean
  -- pd start
  have key : ∀ Bad : (Fin 4 → Fin (M + 1) → ZMod 2) → ℝ, (∀ cq, 0 ≤ Bad cq) →
      BM (fun θ => Bad (cqθ R h M θ)) → ∫ θ in (0 : ℝ)..1, Bad (cqθ R h M θ) ≤ 31 / 90 →
      ∃ t ∈ S, Bad (cqθ R h M (theta x0 t)) ≠ 1 := by
    intro Bad hB0 hBm hBint
    by_contra hall
    push Not at hall
    have hBp : Function.Periodic (fun θ => Bad (cqθ R h M θ)) 1 := fun θ => by
      simp only; rw [cqθ_periodic]
    -- good pd rotation points carry the event on their whole ball
    have hG : ∀ i : ℕ, i < q → (ZFree R h M (θs + i * (-L4361.rho)) (2 / q) ∧ L4367.IsPd x0 (t0 + i)) →
        ∀ x : ℝ, |x - (θs - i * L4361.rho)| ≤ 2 / q → Bad (cqθ R h M x) = 1 := by
      intro i hi ⟨hZ, hP⟩ x hx
      obtain ⟨hc, hcq⟩ := hgood i hi hZ
      have hmem : t0 + i ∈ S := Finset.mem_filter.mpr
        ⟨Finset.mem_Ioc.mpr ⟨by omega, by omega⟩, hP, hc⟩
      have h1 := hall (t0 + i) hmem
      rw [hcq] at h1
      rw [hZ.cqθ_eq hR0 (by rw [show θs + i * (-L4361.rho) = θs - i * L4361.rho by ring]; exact hx)]
      exact h1
    have hc1 := count_bad hBm hBp (fun θ => hB0 _) (q := q) (by omega) hcopq happ θs _ hG
    have hc2 := card_notgood (h := h) (M := M) hR0 hq5 hcop' happ' θs
    have hc3 := card_bpts hR0 hRz h M
    have hc4 := pd_window hp0 (by omega : p0 + q ≤ T) hpd hdep
    have hsub : (Finset.range q).filter (fun i => L4367.IsPd x0 (T - q + 1 + i)) ⊆
        (Finset.range q).filter (fun i : ℕ => ZFree R h M (θs + i * (-L4361.rho)) (2 / q) ∧
          L4367.IsPd x0 (t0 + i)) ∪
        (Finset.range q).filter (fun i : ℕ => ¬ ZFree R h M (θs + i * (-L4361.rho)) (2 / q)) := by
      intro i hi
      obtain ⟨hiq, hP⟩ := Finset.mem_filter.mp hi
      by_cases hZ : ZFree R h M (θs + i * (-L4361.rho)) (2 / q)
      · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hiq, hZ, hP⟩)
      · exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hiq, hZ⟩)
    have hcs := le_trans (Finset.card_le_card hsub) (Finset.card_union_le _ _)
    have hcs' : (((Finset.range q).filter (fun i => L4367.IsPd x0 (T - q + 1 + i))).card : ℝ) ≤
        (((Finset.range q).filter (fun i : ℕ => ZFree R h M (θs + i * (-L4361.rho)) (2 / q) ∧
          L4367.IsPd x0 (t0 + i))).card : ℝ) +
        (((Finset.range q).filter (fun i : ℕ => ¬ ZFree R h M (θs + i * (-L4361.rho)) (2 / q))).card : ℝ) := by
      exact_mod_cast hcs
    have hc4' : 2 * (q : ℝ) - 3 * V ≤
        5 * (((Finset.range q).filter (fun i => L4367.IsPd x0 (T - q + 1 + i))).card : ℝ) := by
      exact_mod_cast hc4
    have hJr : ((J : ℕ) : ℝ) = (M + 1) * (80 * 3 ^ h * (L4361.z x0 0 : ℝ) + 8) := by
      rw [hJ, Jb]; push_cast; ring
    have hqJ : (1200 : ℝ) * (J + V + 1) < q := by exact_mod_cast hq
    have hint : (q : ℝ) * ∫ θ in (0 : ℝ)..1, Bad (cqθ R h M θ) ≤ q * (31 / 90) :=
      mul_le_mul_of_nonneg_left hBint hq0.le
    have hV : (0 : ℝ) ≤ V := Nat.cast_nonneg _
    have hJ0 : (0 : ℝ) ≤ J := Nat.cast_nonneg _
    linarith
  -- columns of clean starts
  have hW0 : ∀ t ∈ S, colW x0 h M t = cqθ R h M (theta x0 t) 0 := fun t ht => by
    simpa using colW_clean (hSmem t ht).2.2.2 0
  have hW1 : ∀ t ∈ S, colW x0 (h + 1) M t = cqθ R h M (theta x0 t) 1 := fun t ht => by
    simpa using colW_clean (hSmem t ht).2.2.2 1
  have hD : ∀ t ∈ S, ∀ j : ℕ, (hj : j ≤ 2) → colD x0 (h + j) M t =
      cqθ R h M (theta x0 t) ⟨j, by omega⟩ + cqθ R h M (theta x0 t) ⟨j + 1, by omega⟩ :=
    fun t ht j hj => colD_clean (hSmem t ht).2.2.2 j hj
  refine ⟨S, hSmem, ?_, ?_, ?_, ?_⟩
  · -- the joint columns
    apply rk_full
    intro v hv
    obtain ⟨t, ht, hbad⟩ := key (badW v) (badW_nonneg v) (BM.badW_of v _ (meas_chi_cqθ R h M))
      (phase_badW hR1 hh1 hv)
    by_cases h0 : v ⬝ᵥ colW x0 h M t = 0
    · refine ⟨colW x0 (h + 1) M t, Or.inr ⟨t, ht, rfl⟩, fun h1 => hbad ?_⟩
      rw [badW, ← hW0 t ht, ← hW1 t ht, h0, h1, chi_zero]; norm_num
    · exact ⟨colW x0 h M t, Or.inl ⟨t, ht, rfl⟩, h0⟩
  · -- one digit layer
    by_contra hlt
    push Not at hlt
    obtain ⟨Λ, hΛ, hann⟩ := rk_low _ (by omega : rk M {v | ∃ t ∈ S, v = colD x0 h M t} + 3 ≤ M + 1)
    obtain ⟨t, ht, hbad⟩ := key (badD Λ) (badD_nonneg Λ) (BM.badD_of Λ _ (meas_chi_cqθ R h M))
      (phase_badD hR1 hh1 hΛ)
    apply hbad
    have hD0 := hD t ht 0 (by norm_num)
    simp only [Nat.add_zero] at hD0
    rw [badD]
    apply Finset.prod_eq_one
    intro i _
    have h1 := hann i (colD x0 h M t) ⟨t, ht, rfl⟩
    rw [hD0] at h1
    have h2 : Λ i ⬝ᵥ (cqθ R h M (theta x0 t) 0 + cqθ R h M (theta x0 t) 1) = 0 := h1
    rw [h2, chi_zero]; norm_num
  · -- three digit layers
    apply rk_full
    intro v hv
    obtain ⟨t, ht, hbad⟩ := key (bad3 v) (bad3_nonneg v) (BM.bad3_of v _ (meas_chi_cqθ R h M))
      (phase_bad3 hR1 hh1 hv)
    by_contra hall
    push Not at hall
    apply hbad
    have hz : ∀ j : ℕ, (hj : j ≤ 2) → v ⬝ᵥ (cqθ R h M (theta x0 t) ⟨j, by omega⟩ +
        cqθ R h M (theta x0 t) ⟨j + 1, by omega⟩) = 0 := by
      intro j hj
      rw [← hD t ht j hj]
      exact hall _ ⟨t, ht, j, hj, rfl⟩
    have h0 : v ⬝ᵥ (cqθ R h M (theta x0 t) 0 + cqθ R h M (theta x0 t) 1) = 0 :=
      hz 0 (by norm_num)
    have h1 : v ⬝ᵥ (cqθ R h M (theta x0 t) 1 + cqθ R h M (theta x0 t) 2) = 0 :=
      hz 1 (by norm_num)
    have h2 : v ⬝ᵥ (cqθ R h M (theta x0 t) 2 + cqθ R h M (theta x0 t) 3) = 0 :=
      hz 2 (by norm_num)
    rw [bad3, h0, h1, h2, chi_zero]; norm_num
  · intro t ht j hj s hs
    exact Dc_le_six (hSmem t ht).2.2.2 hs (h + j)

theorem claim : statement := ⟨admissibleSpans_proof, banks_proof⟩

end Banks

end Collatz.L9434
