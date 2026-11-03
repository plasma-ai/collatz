/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Rotation.lean --
claim L607, N5, N6, N8, N15.0 and N15: the rotation coding, the
consecutive-halving ban, bounded Sturmian discrepancy, the interior
jitter and the threshold discrepancy set.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L607

open Filter

/-! ### The rotation number -/

/-- `beta = log_r 2 > 1`, since `2 > r`. -/
private theorem rot_one_lt_afsBeta : 1 < afsBeta := by
  unfold afsBeta
  rw [Real.lt_logb_iff_rpow_lt (by norm_num) (by norm_num), Real.rpow_one]
  norm_num

/-- `beta = log_r 2 < 2`, since `2 < r^2`. -/
private theorem rot_afsBeta_lt_two : afsBeta < 2 := by
  unfold afsBeta
  rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num),
    show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
  norm_num

private theorem rot_afsAlpha_pos : 0 < afsAlpha := by
  unfold afsAlpha; linarith [rot_afsBeta_lt_two]

private theorem rot_afsAlpha_lt_one : afsAlpha < 1 := by
  unfold afsAlpha; linarith [rot_one_lt_afsBeta]

/-- One rotation step: `floor(z + alpha)` exceeds `floor z` by one exactly when
`frac z ≥ 1 - alpha`. -/
private theorem rot_floor_add_afsAlpha (z : ℝ) :
    ⌊z + afsAlpha⌋ = ⌊z⌋ + if 1 - afsAlpha ≤ Int.fract z then 1 else 0 := by
  have h0 := rot_afsAlpha_pos
  have h1 := rot_afsAlpha_lt_one
  have hf0 := Int.fract_nonneg z
  have hf1 := Int.fract_lt_one z
  have hz : z + afsAlpha = (Int.fract z + afsAlpha) + (⌊z⌋ : ℝ) := by
    rw [Int.fract]; ring
  rw [hz, Int.floor_add_intCast, add_comm]
  congr 1
  split_ifs with h
  · rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith
  · rw [Int.floor_eq_iff]; push_cast; constructor <;> linarith

/-- `beta = log_r 2` is irrational: `2^q = r^p` forces `3^p = 2^(p+q)`. -/
private theorem rot_irrational_afsBeta : Irrational afsBeta := by
  rintro ⟨q, hq⟩
  have hpos : (0 : ℝ) < q := by rw [hq]; linarith [rot_one_lt_afsBeta]
  have hnum : 0 < q.num := Rat.num_pos.mpr (by exact_mod_cast hpos)
  obtain ⟨p, hp⟩ : ∃ p : ℕ, q.num = p :=
    ⟨q.num.toNat, (Int.toNat_of_nonneg hnum.le).symm⟩
  have hp1 : 1 ≤ p := by omega
  have hden : 1 ≤ q.den := q.den_pos
  have hq' : (q : ℝ) = p / q.den := by rw [Rat.cast_def, hp]; push_cast; ring
  have hlog : (p : ℝ) * Real.log (3 / 2) = q.den * Real.log 2 := by
    have hl : 0 < Real.log (3 / 2) := Real.log_pos (by norm_num)
    have hd : (0 : ℝ) < q.den := by exact_mod_cast hden
    rw [hq', afsBeta, Real.logb] at hq
    field_simp at hq
    linarith
  rw [← Real.log_pow, ← Real.log_pow] at hlog
  have hpow : ((3 : ℝ) / 2) ^ p = 2 ^ q.den :=
    Real.log_injOn_pos (Set.mem_Ioi.mpr (by positivity)) (Set.mem_Ioi.mpr (by positivity)) hlog
  have hnat : (3 : ℕ) ^ p = 2 ^ (q.den + p) := by
    have h : ((3 : ℝ)) ^ p = 2 ^ (q.den + p) := by
      rw [div_pow] at hpow
      field_simp at hpow
      rw [hpow]; ring
    exact_mod_cast h
  have hodd : (3 ^ p) % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  have heven : (2 ^ (q.den + p)) % 2 = 0 := by
    rw [show q.den + p = (q.den + p - 1) + 1 by omega, pow_succ, Nat.mul_mod_left]
  omega

/-! ### The jitter `theta_k` -/

/-- `theta_{k+1} = r theta_k - (n_k mod 2)/2`, from `2 n_{k+1} = 3 n_k + (n_k mod 2)`. -/
private theorem rot_afsTheta_succ {k : ℕ} (hk : 1 ≤ k) :
    afsTheta (k + 1) = 3 / 2 * afsTheta k - ((afsClassStart k % 2 : ℕ) : ℝ) / 2 := by
  have h : 2 * afsClassStart (k + 1) = 3 * afsClassStart k + afsClassStart k % 2 := by
    rw [afsClassStart_succ hk]; omega
  have h' : (2 * afsClassStart (k + 1) : ℝ) =
      3 * afsClassStart k + ((afsClassStart k % 2 : ℕ) : ℝ) := by
    exact_mod_cast h
  unfold afsTheta
  rw [pow_succ]
  linear_combination (-1 / 2 : ℝ) * h'

/-- Even run: if `n_k = 2^m u` with `u` odd, then `n_j` is even for
`k ≤ j < k + m` and `n_{k+m}` is odd. -/
private theorem rot_even_run (m : ℕ) : ∀ k u : ℕ, 1 ≤ k → u % 2 = 1 →
    afsClassStart k = 2 ^ m * u →
    (∀ j, k ≤ j → j < k + m → afsClassStart j % 2 = 0) ∧
      afsClassStart (k + m) % 2 = 1 := by
  induction m with
  | zero =>
    intro k u _ hu h
    refine ⟨fun j h1 h2 => by omega, ?_⟩
    rw [Nat.add_zero, h, pow_zero, one_mul, hu]
  | succ m ih =>
    intro k u hk hu h
    have h2 : afsClassStart (k + 1) = 2 ^ m * (3 * u) := by
      rw [afsClassStart_succ hk, h, show 2 ^ (m + 1) * u = 2 * (2 ^ m * u) by ring,
        show 2 ^ m * (3 * u) = 3 * (2 ^ m * u) by ring]
      generalize 2 ^ m * u = A
      omega
    obtain ⟨h3, h4⟩ := ih (k + 1) (3 * u) (by omega) (by omega) h2
    refine ⟨fun j h1 h1' => ?_, by rw [show k + (m + 1) = k + 1 + m by ring]; exact h4⟩
    rcases Nat.eq_or_lt_of_le h1 with rfl | h1
    · rw [h, show 2 ^ (m + 1) * u = 2 * (2 ^ m * u) by ring, Nat.mul_mod_right]
    · exact h3 j h1 (by omega)

/-- Odd run: if `n_k + 1 = 2^m u` with `u` odd, then `n_j` is odd for
`k ≤ j < k + m` and `n_{k+m}` is even. -/
private theorem rot_odd_run (m : ℕ) : ∀ k u : ℕ, 1 ≤ k → u % 2 = 1 →
    afsClassStart k + 1 = 2 ^ m * u →
    (∀ j, k ≤ j → j < k + m → afsClassStart j % 2 = 1) ∧
      afsClassStart (k + m) % 2 = 0 := by
  induction m with
  | zero =>
    intro k u _ hu h
    refine ⟨fun j h1 h2 => by omega, ?_⟩
    rw [pow_zero, one_mul] at h
    rw [Nat.add_zero]
    omega
  | succ m ih =>
    intro k u hk hu h
    rw [show 2 ^ (m + 1) * u = 2 * (2 ^ m * u) by ring] at h
    have h2 : afsClassStart (k + 1) + 1 = 2 ^ m * (3 * u) := by
      rw [afsClassStart_succ hk, show 2 ^ m * (3 * u) = 3 * (2 ^ m * u) by ring]
      generalize 2 ^ m * u = A at h ⊢
      omega
    obtain ⟨h3, h4⟩ := ih (k + 1) (3 * u) (by omega) (by omega) h2
    refine ⟨fun j h1 h1' => ?_, by rw [show k + (m + 1) = k + 1 + m by ring]; exact h4⟩
    rcases Nat.eq_or_lt_of_le h1 with rfl | h1
    · generalize 2 ^ m * u = A at h
      omega
    · exact h3 j h1 (by omega)

/-- `n = 2^(v_2 n) u` with `u` odd, for `n ≠ 0`. -/
private theorem rot_two_pow_padic_mul_odd {n : ℕ} (hn : n ≠ 0) :
    ∃ u, u % 2 = 1 ∧ n = 2 ^ padicValNat 2 n * u := by
  obtain ⟨k, u, hu, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  have hu0 : u ≠ 0 := by rintro rfl; simp at hu
  refine ⟨u, Nat.odd_iff.mp hu, ?_⟩
  rw [padicValNat.mul (by positivity) hu0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by rw [Nat.two_dvd_ne_zero]; exact Nat.odd_iff.mp hu),
    Nat.add_zero]

/-- The first odd boundary at or after `k ≥ 1` has index `k + v_2(n_k)`. -/
private theorem rot_even_run_padic {k : ℕ} (hk : 1 ≤ k) :
    (∀ j, k ≤ j → j < k + padicValNat 2 (afsClassStart k) → afsClassStart j % 2 = 0) ∧
      afsClassStart (k + padicValNat 2 (afsClassStart k)) % 2 = 1 := by
  obtain ⟨u, hu, h⟩ :=
    rot_two_pow_padic_mul_odd (show afsClassStart k ≠ 0 by have := one_le_afsClassStart hk; omega)
  exact rot_even_run _ k u hk hu h

/-- The first even boundary at or after `k ≥ 1` has index `k + v_2(n_k + 1)`. -/
private theorem rot_odd_run_padic {k : ℕ} (hk : 1 ≤ k) :
    (∀ j, k ≤ j → j < k + padicValNat 2 (afsClassStart k + 1) → afsClassStart j % 2 = 1) ∧
      afsClassStart (k + padicValNat 2 (afsClassStart k + 1)) % 2 = 0 := by
  obtain ⟨u, hu, h⟩ := rot_two_pow_padic_mul_odd (show afsClassStart k + 1 ≠ 0 by omega)
  exact rot_odd_run _ k u hk hu h

/-- `theta_k > 0`: a zero jitter would stay zero along the even run and turn
negative at the first odd boundary. -/
private theorem rot_afsTheta_pos {k : ℕ} (hk : 1 ≤ k) : 0 < afsTheta k := by
  by_contra hneg
  have h0 : afsTheta k = 0 := le_antisymm (not_lt.mp hneg) (afsTheta_bounds hk).1
  obtain ⟨hrun, hend⟩ := rot_even_run_padic hk
  set m := padicValNat 2 (afsClassStart k)
  have hzero : ∀ i, i ≤ m → afsTheta (k + i) = 0 := by
    intro i
    induction i with
    | zero => intro _; simpa using h0
    | succ i ih =>
      intro hi
      rw [← add_assoc, rot_afsTheta_succ (by omega), ih (by omega),
        hrun (k + i) (by omega) (by omega)]
      simp
  have h1 := rot_afsTheta_succ (k := k + m) (by omega)
  rw [hzero m le_rfl, hend] at h1
  have h2 := (afsTheta_bounds (k := k + m + 1) (by omega)).1
  norm_num at h1
  linarith

/-- `theta_k < 1`: a unit jitter would stay one along the odd run and exceed
one at the first even boundary. -/
private theorem rot_afsTheta_lt_one {k : ℕ} (hk : 1 ≤ k) : afsTheta k < 1 := by
  by_contra hneg
  have h0 : afsTheta k = 1 := le_antisymm (afsTheta_bounds hk).2 (not_lt.mp hneg)
  obtain ⟨hrun, hend⟩ := rot_odd_run_padic hk
  set m := padicValNat 2 (afsClassStart k + 1)
  have hone : ∀ i, i ≤ m → afsTheta (k + i) = 1 := by
    intro i
    induction i with
    | zero => intro _; simpa using h0
    | succ i ih =>
      intro hi
      rw [← add_assoc, rot_afsTheta_succ (by omega), ih (by omega),
        hrun (k + i) (by omega) (by omega)]
      norm_num
  have h1 := rot_afsTheta_succ (k := k + m) (by omega)
  rw [hone m le_rfl, hend] at h1
  have h2 := (afsTheta_bounds (k := k + m + 1) (by omega)).2
  norm_num at h1
  linarith

/-! ### N5: the rotation coding -/

/-- The odd step adds `1 + log_r(1 + 1/(3x))` to the ideal coordinate. -/
private theorem rot_idealCoord_collatzT {x : ℕ} (hx : x % 2 = 1) :
    idealCoord (collatzT x) = idealCoord x + 1 + Real.logb (3 / 2) (1 + 1 / (3 * x)) := by
  have hx0 : (x : ℝ) ≠ 0 := by
    have : x ≠ 0 := by omega
    exact_mod_cast this
  have hxpos : (0 : ℝ) < x := lt_of_le_of_ne (Nat.cast_nonneg x) (Ne.symm hx0)
  have hT : (collatzT x : ℝ) = 3 / 2 * x * (1 + 1 / (3 * x)) := by
    have h : 2 * collatzT x = 3 * x + 1 := by
      unfold collatzT; split <;> omega
    have h' : (2 * collatzT x : ℝ) = 3 * x + 1 := by exact_mod_cast h
    field_simp
    linarith
  unfold idealCoord
  rw [hT, Real.logb_mul (mul_ne_zero (by norm_num) hx0) (by positivity),
    Real.logb_mul (by norm_num) hx0, Real.logb_self_eq_one (by norm_num)]
  ring

/-- The even step moves the ideal coordinate by `-beta = alpha - 2`. -/
private theorem rot_idealCoord_half {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) :
    idealCoord (x / 2) = idealCoord x + afsAlpha - 2 := by
  have h : ((x / 2 : ℕ) : ℝ) = x / 2 := by
    have h2 : 2 * (x / 2) = x := by omega
    have h' : ((2 * (x / 2) : ℕ) : ℝ) = x := by rw [h2]
    push_cast at h'
    linarith
  have hx0 : (x : ℝ) ≠ 0 := by
    have : x ≠ 0 := by omega
    exact_mod_cast this
  unfold idealCoord afsAlpha afsBeta
  rw [h, Real.logb_div hx0 (by norm_num)]
  ring

/-- **N5.** The boundary ratios increase to `M > 1` with jitter in `[0, 1)`; odd
steps shift the ideal coordinate by `1 + log_r(1 + 1/(3x))`, even steps rotate
its fractional part by the irrational `alpha`, and where the length tracks the
floor the offset is the rotation's coding letter. -/
theorem rotationCoding_holds : rotationCoding := by
  refine ⟨afsClassStart_div_monotone, afsClassStart_div_tendsto,
    fun k hk => ⟨(afsTheta_bounds hk).1, rot_afsTheta_lt_one hk⟩, afsM_bounds.1,
    fun x hx => rot_idealCoord_collatzT hx, fun x hx hx2 => ?_, fun x hx hx2 h1 h2 => ?_, ?_⟩
  · rw [rot_idealCoord_half hx hx2,
      show idealCoord x + afsAlpha - 2 = idealCoord x + afsAlpha - ((2 : ℤ) : ℝ) by
        push_cast; ring,
      Int.fract_sub_intCast]
  · rw [rot_idealCoord_half hx hx2,
      show idealCoord x + afsAlpha - 2 = idealCoord x + afsAlpha - ((2 : ℤ) : ℝ) by
        push_cast; ring,
      Int.floor_sub_intCast, rot_floor_add_afsAlpha] at h2
    have h3 : (afsOffset x : ℤ) + afsLen (x / 2) = afsLen x := by
      exact_mod_cast afsOffset_add_afsLen_half hx
    split_ifs at h2 with hc
    · simp only [hc, iff_true]; omega
    · simp only [hc, iff_false]; omega
  · unfold afsAlpha
    simpa using rot_irrational_afsBeta.natCast_sub 2

/-! ### N6: the consecutive-halving ban -/

/-- The ban below `n_6 = 12`, by evaluation. -/
private theorem rot_halving_small : ∀ x < 12, x % 2 = 0 → (x / 2) % 2 = 0 →
    (afsOffset x = 1 ∧ afsOffset (x / 2) = 1 ↔ x = 4) := by
  decide

/-- The terminal cycle's even times `0, 2`. -/
private theorem rot_passTime_two_zero : afsPassTime 2 0 = 0 :=
  Nat.nth_count (p := fun t => collatzT^[t] 2 % 2 = 0) (n := 0) (by decide)

private theorem rot_passTime_two_one : afsPassTime 2 1 = 2 := by
  have h := Nat.nth_count (p := fun t => collatzT^[t] 2 % 2 = 0) (n := 2) (by decide)
  have hc : Nat.count (fun t => collatzT^[t] 2 % 2 = 0) 2 = 1 := by decide
  rw [hc] at h
  exact h

/-- **N6.** Consecutive halvings carry offsets `1, 1` only at `4 -> 2 -> 1`; the
terminal cycle `2 -> 1 -> 2` realizes `1, 1` across one odd step below length
four. -/
theorem consecutiveHalvingBan_holds : consecutiveHalvingBan := by
  refine ⟨fun x hx hx2 => ?_, ?_, ?_, ?_, ?_⟩
  · by_cases hsmall : x < 12
    · exact rot_halving_small x hsmall hx hx2
    refine ⟨fun ⟨h1, h2⟩ => ?_, fun h => by omega⟩
    exfalso
    have hx2' : 2 ≤ x / 2 := by omega
    have hk6 : 6 ≤ afsLen x := by
      have := afsLen_mono (show 12 ≤ x by omega)
      rwa [show afsLen 12 = 6 by decide] at this
    have hhalf := afsOffset_add_afsLen_half hx
    have hc2 := (afsOffset_eq_one_iff hx2 hx2').mp h2
    have hlt := lt_afsClassStart_afsLen_succ x
    obtain ⟨j, hj⟩ : ∃ j, afsLen x = j + 2 := ⟨afsLen x - 2, by omega⟩
    rw [show afsLen (x / 2) - 1 = j by omega] at hc2
    rw [hj] at hlt
    have hj5 : 5 ≤ afsClassStart j := by
      have := afsClassStart_strictMono.monotone (show 4 ≤ j by omega)
      rwa [show afsClassStart 4 = 5 by decide] at this
    have e1 : afsClassStart (j + 1) = (3 * afsClassStart j + 1) / 2 :=
      afsClassStart_succ (by omega)
    have e2 : afsClassStart (j + 2) = (3 * afsClassStart (j + 1) + 1) / 2 :=
      afsClassStart_succ (by omega)
    have e3 : afsClassStart (j + 2 + 1) = (3 * afsClassStart (j + 2) + 1) / 2 :=
      afsClassStart_succ (by omega)
    omega
  · unfold afsPassOffset afsPassSource
    rw [rot_passTime_two_zero]
    decide
  · unfold afsPassOffset afsPassSource
    rw [rot_passTime_two_one]
    decide
  · unfold afsPassRun
    rw [rot_passTime_two_zero, rot_passTime_two_one]
  · unfold afsPassHalf afsPassSource
    rw [rot_passTime_two_one]
    decide

/-! ### N8: bounded Sturmian discrepancy -/

/-- **N8.** The coding letters telescope to `2N - (floor(phi + N alpha) -
floor phi)`, so the discrepancy is a difference of two fractional parts. -/
theorem sturmDiscrepancy_holds : sturmDiscrepancy := by
  intro φ N
  set F : ℕ → ℝ := fun i => (⌊φ + i * afsAlpha⌋ : ℝ) with hF
  have hstep : ∀ i : ℕ, (sturmCoding φ i : ℝ) = 2 - (F (i + 1) - F i) := by
    intro i
    simp only [hF]
    push_cast
    rw [show φ + (i + 1) * afsAlpha = φ + i * afsAlpha + afsAlpha by ring,
      rot_floor_add_afsAlpha]
    unfold sturmCoding
    split_ifs <;> push_cast <;> ring
  rw [Finset.sum_congr rfl (fun i _ => hstep i), Finset.sum_sub_distrib, Finset.sum_range_sub]
  simp only [hF, Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.cast_zero, zero_mul,
    add_zero]
  have hb : afsBeta = 2 - afsAlpha := by unfold afsAlpha; ring
  have f1 := Int.floor_le (φ + N * afsAlpha)
  have f2 := Int.lt_floor_add_one (φ + N * afsAlpha)
  have f3 := Int.floor_le φ
  have f4 := Int.lt_floor_add_one φ
  rw [hb, abs_le]
  constructor <;> nlinarith

/-! ### N15.0: the interior jitter -/

/-- **N15.0.** `0 < theta_k < 1` for `k ≥ 1`, and the parity runs of the boundary
sequence end at the indices `k + v_2(n_k)` and `k + v_2(n_k + 1)`. -/
theorem jitterInterior_holds : jitterInterior :=
  ⟨fun _ hk => ⟨rot_afsTheta_pos hk, rot_afsTheta_lt_one hk⟩,
    fun _ hk => rot_even_run_padic hk, fun _ hk => rot_odd_run_padic hk⟩

/-! ### N15: the threshold discrepancy set -/

/-- The doubled boundary `2 n_{k-1}` lies in class `k` (`k ≥ 2`). -/
private theorem rot_afsLen_two_mul {k : ℕ} (hk : 2 ≤ k) :
    afsLen (2 * afsClassStart (k - 1)) = k := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 2 := ⟨k - 2, by omega⟩
  rw [show j + 2 - 1 = j + 1 by omega, afsLen_eq_iff]
  have h1 := one_le_afsClassStart (show 1 ≤ j + 1 by omega)
  have e1 : afsClassStart (j + 2) = (3 * afsClassStart (j + 1) + 1) / 2 :=
    afsClassStart_succ (by omega)
  have e2 : afsClassStart (j + 2 + 1) = (3 * afsClassStart (j + 2) + 1) / 2 :=
    afsClassStart_succ (by omega)
  omega

/-- For an even source of height `k`, the ideal test `M r^(k-1) ≤ y` is the strict
realized test `n_{k-1} < y`. -/
private theorem rot_ideal_iff {x : ℕ} (hx2 : 2 ≤ x) :
    afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ) ↔ afsClassStart (afsLen x - 1) < x / 2 := by
  have hk : 2 ≤ afsLen x := by
    have := afsLen_mono hx2
    rwa [show afsLen 2 = 2 by decide] at this
  have hj : 1 ≤ afsLen x - 1 := by omega
  have hθ0 := rot_afsTheta_pos hj
  have hθ1 := rot_afsTheta_lt_one hj
  unfold afsTheta at hθ0 hθ1
  constructor
  · intro h
    have : (afsClassStart (afsLen x - 1) : ℝ) < (x / 2 : ℕ) := by linarith
    exact_mod_cast this
  · intro h
    have : ((afsClassStart (afsLen x - 1) + 1 : ℕ) : ℝ) ≤ (x / 2 : ℕ) := by exact_mod_cast h
    push_cast at this
    linarith

/-- **N15.** The realized and ideal threshold tests disagree exactly at
`y = n_{k-1}`, always realized `1` against ideal `2`, so the disagreement set is
the doubled class boundary. -/
theorem thresholdDiscrepancy_holds : thresholdDiscrepancy := by
  have hpart : ∀ x : ℕ, x % 2 = 0 → 2 ≤ x →
      (Xor (afsClassStart (afsLen x - 1) ≤ x / 2)
          (afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ)) ↔
        x / 2 = afsClassStart (afsLen x - 1)) ∧
      (x / 2 = afsClassStart (afsLen x - 1) →
        afsOffset x = 1 ∧ ¬ afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ)) := by
    intro x hx hx2
    rw [rot_ideal_iff hx2]
    refine ⟨by unfold Xor; omega, fun h => ⟨?_, by omega⟩⟩
    exact (afsOffset_eq_one_iff hx hx2).mpr (by omega)
  refine ⟨hpart, ?_, fun k hk => rot_afsLen_two_mul hk⟩
  ext x
  constructor
  · rintro ⟨hx, hx2, hxor⟩
    have hk : 2 ≤ afsLen x := by
      have := afsLen_mono hx2
      rwa [show afsLen 2 = 2 by decide] at this
    have h := ((hpart x hx hx2).1).mp hxor
    exact ⟨afsLen x, hk, by omega⟩
  · rintro ⟨k, hk, rfl⟩
    have h1 := one_le_afsClassStart (show 1 ≤ k - 1 by omega)
    have hx : 2 * afsClassStart (k - 1) % 2 = 0 := by omega
    have hx2 : 2 ≤ 2 * afsClassStart (k - 1) := by omega
    refine ⟨hx, hx2, ((hpart _ hx hx2).1).mpr ?_⟩
    rw [rot_afsLen_two_mul hk]
    omega

end Collatz.L607
