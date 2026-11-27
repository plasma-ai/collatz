/-
Collatz/SpinePotential/L8933_ExactSizeRenewalKernel/Proof.lean -- proof of
claim L8933.

Wiki claim: wiki/theory/spine_potential/L8933_exact_size_renewal_kernel (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Orbit bookkeeping: the odd-input count is additive along the orbit
  (`oddCount_add`), the affine identity `2^t T^t x = 3^o x + B` with the
  remainder bound `2^o B + 2^t 2^o <= 2^t 3^o` (`affine`), and the size and
  carry bounds read off it (`size_bounds`, `carryBound_proof`).
* Renewal: the stopping times satisfy `T^(T_n) m = R^n m`, the coefficients
  factor (`LL_succ`), the block sums partition the time axis, the truncated
  identity follows from the block containing `J`, and the infinite identity
  by monotone convergence of both partial sums; `P^n` is computed by
  induction on `n` with the factorization of `L_n`.
* Tower: `R(2^j z) = R z` and `Lambda(2^j z) = 2^(-sj) Lambda z`.
* Seeds: an odd `z` with `R z = y` is decomposed along its odd inputs into
  forward stages (`decomp`), the stages are matched with the reverse
  recursion `uSeq` (`Bwd`, `Fwd`), giving the preimage description and
  uniqueness (`fwd_unique`); the `z / 2^k` formula is a snoc induction.
* Kernel: reindexing the preimage sum by (admissible choice, `j`) and the
  real-power identity of the tower term.
-/
import Collatz.SpinePotential.L8933_ExactSizeRenewalKernel.Statement

open scoped ENNReal

namespace Collatz.L8933

/-! Orbit bookkeeping -/

theorem collatzT_even (w : ℕ) : collatzT (2 * w) = w := by
  simp [collatzT]

theorem iter_halve (j z : ℕ) : collatzT^[j] (2 ^ j * z) = z := by
  induction j generalizing z with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply, pow_succ, mul_comm (2 ^ j) 2, mul_assoc, collatzT_even]
    exact ih z

theorem collatzT_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ collatzT x := by
  unfold collatzT
  split_ifs <;> omega

theorem iterT_pos {x : ℕ} (hx : 1 ≤ x) (t : ℕ) : 1 ≤ collatzT^[t] x := by
  induction t with
  | zero => simpa using hx
  | succ t ih => rw [Function.iterate_succ_apply']; exact collatzT_pos ih

theorem oddCount_zero (x : ℕ) : oddCount 0 x = 0 := by simp [oddCount]

theorem oddCount_succ (t x : ℕ) :
    oddCount (t + 1) x = oddCount t x + if collatzT^[t] x % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem oddCount_add (a b x : ℕ) :
    oddCount (a + b) x = oddCount a x + oddCount b (collatzT^[a] x) := by
  induction b with
  | zero => simp [oddCount_zero]
  | succ b ih =>
    rw [← add_assoc, oddCount_succ, ih, oddCount_succ, ← Function.iterate_add_apply,
      add_comm b a, Nat.add_assoc]

theorem oddCount_eq_zero {t x : ℕ} (h : ∀ i < t, collatzT^[i] x % 2 = 0) :
    oddCount t x = 0 := by
  unfold oddCount
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro i hi
  have := h i (Finset.mem_range.mp hi)
  omega

/-- The affine identity of an `R`-type run with its remainder bound. -/
theorem affine (t x : ℕ) :
    ∃ B : ℕ, 2 ^ t * collatzT^[t] x = 3 ^ oddCount t x * x + B ∧
      2 ^ oddCount t x * B + 2 ^ t * 2 ^ oddCount t x ≤ 2 ^ t * 3 ^ oddCount t x := by
  induction t with
  | zero => exact ⟨0, by simp [oddCount_zero]⟩
  | succ t ih =>
    obtain ⟨B, h1, h2⟩ := ih
    rw [oddCount_succ, Function.iterate_succ_apply']
    set y := collatzT^[t] x with hy
    set o := oddCount t x with ho
    by_cases hp : y % 2 = 1
    · have hT : collatzT y = (3 * y + 1) / 2 := collatzT_of_odd hp
      have h2y : 2 * collatzT y = 3 * y + 1 := by rw [hT]; omega
      simp only [hp, ↓reduceIte]
      refine ⟨3 * B + 2 ^ t, ?_, ?_⟩
      · have : 2 ^ (t + 1) * collatzT y = 2 ^ t * (3 * y + 1) := by
          calc 2 ^ (t + 1) * collatzT y = 2 ^ t * (2 * collatzT y) := by ring
            _ = _ := by rw [h2y]
        rw [this, pow_succ]
        nlinarith
      · rw [pow_succ 2 o, pow_succ 3 o, pow_succ 2 t]
        nlinarith
    · have hp0 : y % 2 = 0 := by omega
      have hT : collatzT y = y / 2 := collatzT_of_even hp0
      have h2y : 2 * collatzT y = y := by rw [hT]; omega
      simp only [hp, ↓reduceIte]
      refine ⟨B, ?_, ?_⟩
      · have : 2 ^ (t + 1) * collatzT y = 2 ^ t * y := by
          calc 2 ^ (t + 1) * collatzT y = 2 ^ t * (2 * collatzT y) := by ring
            _ = _ := by rw [h2y]
        rw [this, h1]; simp
      · simp only [add_zero]
        rw [pow_succ 2 t]
        nlinarith [Nat.zero_le (2 ^ o * B)]

theorem six_three_pow_le (o : ℕ) : 6 * 3 ^ o ≤ 3 ^ o * 2 ^ o + 6 * 2 ^ o := by
  by_cases ho : o ≤ 2
  · interval_cases o <;> norm_num
  · have h8 : 8 ≤ 2 ^ o := by
      calc 8 = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ o := Nat.pow_le_pow_right (by norm_num) (by omega)
    nlinarith [Nat.zero_le (3 ^ o), Nat.zero_le (2 ^ o)]

theorem tau_of_two_le {x : ℕ} (hx : 2 ≤ x) : tau x = Nat.log 2 x ∧ 1 ≤ Nat.log 2 x := by
  have h1 : 0 < Nat.log 2 x := Nat.log_pos (by norm_num) hx
  exact ⟨by unfold tau; omega, h1⟩

/-- Size and carry bounds of one `R`-step from `x >= 2`. -/
theorem R_bounds {x : ℕ} (hx : 2 ≤ x) :
    ∃ B : ℕ, 2 ^ tau x * R x = 3 ^ oddCount (tau x) x * x + B ∧
      3 ^ oddCount (tau x) x ≤ R x ∧ R x < 3 ^ (oddCount (tau x) x + 1) ∧
      6 * B ≤ 3 ^ oddCount (tau x) x * 2 ^ tau x := by
  obtain ⟨hk, -⟩ := tau_of_two_le hx
  obtain ⟨B, h1, h2⟩ := affine (tau x) x
  refine ⟨B, h1, ?_⟩
  have hlo : 2 ^ tau x ≤ x := by rw [hk]; exact Nat.pow_log_le_self 2 (by omega)
  have hhi : x < 2 ^ (tau x + 1) := by rw [hk]; exact Nat.lt_pow_succ_log_self (by norm_num) x
  have hR : 2 ^ tau x * R x = 3 ^ oddCount (tau x) x * x + B := h1
  set o := oddCount (tau x) x
  set k := tau x
  have hk0 : 0 < 2 ^ k := by positivity
  have ho0 : 0 < 2 ^ o := by positivity
  have hB : B ≤ 2 ^ k * 3 ^ o := by
    nlinarith [Nat.zero_le (2 ^ k * 2 ^ o), Nat.one_le_two_pow (n := o)]
  refine ⟨?_, ?_, ?_⟩
  · by_contra hc
    push Not at hc
    have : 2 ^ k * R x < 2 ^ k * 3 ^ o := Nat.mul_lt_mul_of_pos_left hc hk0
    nlinarith [Nat.mul_le_mul_left (3 ^ o) hlo]
  · by_contra hc
    push Not at hc
    have h3 : 3 ^ o * 3 ≤ R x := by rw [← pow_succ]; exact hc
    have h4 : 2 ^ k * (3 ^ o * 3) ≤ 2 ^ k * R x := Nat.mul_le_mul_left _ h3
    have hhi' : x + 1 ≤ 2 ^ k * 2 := by rw [← pow_succ]; exact hhi
    nlinarith [Nat.mul_le_mul_left (3 ^ o) hhi']
  · have h3 := six_three_pow_le o
    have h4 : 2 ^ k * (6 * 3 ^ o) ≤ 2 ^ k * (3 ^ o * 2 ^ o + 6 * 2 ^ o) :=
      Nat.mul_le_mul_left _ h3
    apply Nat.le_of_mul_le_mul_left _ ho0
    nlinarith

theorem carryBound_proof : carryBound := by
  intro x hx
  obtain ⟨B, h1, -, -, h6⟩ := R_bounds hx
  obtain ⟨hk, -⟩ := tau_of_two_le hx
  have hlo : 2 ^ tau x ≤ x := by rw [hk]; exact Nat.pow_log_le_self 2 (by omega)
  have key : 6 * (2 ^ tau x * R x) ≤ 7 * (3 ^ oddCount (tau x) x * x) := by
    nlinarith [Nat.mul_le_mul_left (3 ^ oddCount (tau x) x) hlo]
  have keyR : (6 : ℝ) * (2 ^ tau x * R x) ≤ 7 * (3 ^ oddCount (tau x) x * x) := by
    exact_mod_cast key
  have hx0 : (0 : ℝ) < x := by exact_mod_cast (by omega : 0 < x)
  unfold lam
  rw [show (6 : ℝ) / 7 * ((R x : ℝ) / x) = 6 * R x / (7 * x) by field_simp,
    div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith

/-! Renewal structure -/

theorem tau_pos (x : ℕ) : 1 ≤ tau x := le_max_left _ _

theorem R_pos {x : ℕ} (hx : 1 ≤ x) : 1 ≤ R x := iterT_pos hx _

theorem R_iter_pos {x : ℕ} (hx : 1 ≤ x) (n : ℕ) : 1 ≤ R^[n] x := by
  induction n with
  | zero => simpa using hx
  | succ n ih => rw [Function.iterate_succ_apply']; exact R_pos ih

theorem lam_nonneg (t x : ℕ) : 0 ≤ lam t x := by unfold lam; positivity

theorem lam_add (a b x : ℕ) : lam (a + b) x = lam a x * lam b (collatzT^[a] x) := by
  unfold lam
  rw [oddCount_add, pow_add, pow_add]
  field_simp

theorem TT_iter (m n : ℕ) : collatzT^[TT m n] m = R^[n] m := by
  induction n with
  | zero => simp [TT]
  | succ n ih =>
    rw [TT, add_comm, Function.iterate_add_apply, ih, Function.iterate_succ_apply']
    rfl

theorem TT_mono (m : ℕ) : Monotone (TT m) :=
  monotone_nat_of_le_succ fun n => by simp [TT]

theorem TT_lt_succ (m n : ℕ) : TT m n < TT m (n + 1) := by
  have := tau_pos (R^[n] m)
  simp only [TT]; omega

theorem le_TT (m n : ℕ) : n ≤ TT m n := by
  induction n with
  | zero => simp
  | succ n ih => have := TT_lt_succ m n; omega

/-- The coefficient of the block `[T_n, T_n + j)` factors. -/
theorem lam_TT_add (m n j : ℕ) :
    lam (TT m n + j) m ^ sExp = LL m n * lam j (R^[n] m) ^ sExp := by
  rw [lam_add, TT_iter, LL, Real.mul_rpow (lam_nonneg _ _) (lam_nonneg _ _)]

theorem LL_succ (m n : ℕ) : LL m (n + 1) = LL m n * Lam (R^[n] m) := by
  show lam (TT m n + tau (R^[n] m)) m ^ sExp = _
  rw [lam_TT_add]
  rfl

theorem LL_nonneg (m n : ℕ) : 0 ≤ LL m n := by
  unfold LL; exact Real.rpow_nonneg (lam_nonneg _ _) _

theorem Lam_nonneg (x : ℕ) : 0 ≤ Lam x := by
  unfold Lam; exact Real.rpow_nonneg (lam_nonneg _ _) _

theorem LL_zero (m : ℕ) : LL m 0 = 1 := by
  simp [LL, TT, lam, oddCount_zero, sExp]

/-- Partition of the time axis `[0, T_N)` into the blocks. -/
theorem block_sum (m N : ℕ) :
    ∑ t ∈ Finset.range (TT m N), lam t m ^ sExp =
      ∑ n ∈ Finset.range N, LL m n * ∑ j ∈ Finset.range (tau (R^[n] m)),
        lam j (R^[n] m) ^ sExp := by
  induction N with
  | zero => simp [TT]
  | succ N ih =>
    rw [TT, Finset.sum_range_add, ih, Finset.sum_range_succ]
    congr 1
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => lam_TT_add m N j

/-- (i), finite horizon. -/
theorem renewal_finite (m : ℕ) (J : ℕ) :
    ∑ t ∈ Finset.range (J + 1), lam t m ^ sExp =
      ∑ n ∈ (Finset.range (J + 1)).filter (fun n => TT m n ≤ J),
        LL m n * ∑ j ∈ Finset.range (min (tau (R^[n] m)) (J - TT m n + 1)),
          lam j (R^[n] m) ^ sExp := by
  have hex : ∃ N, J < TT m (N + 1) := ⟨J, by have := le_TT m (J + 1); omega⟩
  classical
  set N := Nat.find hex with hN
  have hN1 : J < TT m (N + 1) := Nat.find_spec hex
  have hN0 : TT m N ≤ J := by
    rcases Nat.eq_zero_or_pos N with h | h
    · rw [h]; simp [TT]
    · have := Nat.find_min hex (show N - 1 < N by omega)
      have h' : N - 1 + 1 = N := by omega
      rw [h'] at this
      omega
  have hfilt : (Finset.range (J + 1)).filter (fun n => TT m n ≤ J) = Finset.range (N + 1) := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_range]
    constructor
    · rintro ⟨-, hn⟩
      by_contra hc
      have := TT_mono m (show N + 1 ≤ n by omega)
      omega
    · intro hn
      have h1 := TT_mono m (show n ≤ N by omega)
      have h2 := le_TT m n
      have h3 := le_TT m N
      omega
  rw [hfilt]
  have hsplit : J + 1 = TT m N + (J + 1 - TT m N) := by omega
  rw [hsplit, Finset.sum_range_add, block_sum, Finset.sum_range_succ]
  have hsub : J - TT m N + 1 = J + 1 - TT m N := by omega
  congr 1
  · refine Finset.sum_congr rfl fun n hn => ?_
    have hn' := Finset.mem_range.mp hn
    have h1 := TT_mono m (show n + 1 ≤ N by omega)
    have h2 : TT m (n + 1) = TT m n + tau (R^[n] m) := rfl
    rw [min_eq_left (by omega)]
  · have h2 : TT m (N + 1) = TT m N + tau (R^[N] m) := rfl
    have hle : J - TT m N + 1 ≤ tau (R^[N] m) := by omega
    rw [Finset.mul_sum, ← hsub, min_eq_right (by omega)]
    exact Finset.sum_congr rfl fun j _ => (lam_TT_add m N j)

theorem block_sum_ennreal (m N : ℕ) :
    ∑ t ∈ Finset.range (TT m N), ENNReal.ofReal (lam t m ^ sExp) =
      ∑ n ∈ Finset.range N, ENNReal.ofReal (LL m n) *
        ∑ j ∈ Finset.range (tau (R^[n] m)), ENNReal.ofReal (lam j (R^[n] m) ^ sExp) := by
  have h := congrArg ENNReal.ofReal (block_sum m N)
  rw [ENNReal.ofReal_sum_of_nonneg (fun t _ => Real.rpow_nonneg (lam_nonneg _ _) _),
    ENNReal.ofReal_sum_of_nonneg (fun n _ => mul_nonneg (LL_nonneg _ _)
      (Finset.sum_nonneg fun j _ => Real.rpow_nonneg (lam_nonneg _ _) _))] at h
  rw [h]
  refine Finset.sum_congr rfl fun n _ => ?_
  rw [ENNReal.ofReal_mul (LL_nonneg _ _),
    ENNReal.ofReal_sum_of_nonneg (fun j _ => Real.rpow_nonneg (lam_nonneg _ _) _)]

/-- (i), the infinite identity. -/
theorem renewal_infinite (m : ℕ) :
    ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp) =
      ∑' n : ℕ, ENNReal.ofReal (LL m n) *
        ∑ j ∈ Finset.range (tau (R^[n] m)),
          ENNReal.ofReal (lam j (R^[n] m) ^ sExp) := by
  apply le_antisymm
  · refine ENNReal.tsum_le_of_sum_range_le fun J => ?_
    calc ∑ t ∈ Finset.range J, ENNReal.ofReal (lam t m ^ sExp)
        ≤ ∑ t ∈ Finset.range (TT m J), ENNReal.ofReal (lam t m ^ sExp) :=
          Finset.sum_le_sum_of_subset (Finset.range_mono (le_TT m J))
      _ = _ := block_sum_ennreal m J
      _ ≤ _ := ENNReal.sum_le_tsum _
  · refine ENNReal.tsum_le_of_sum_range_le fun N => ?_
    rw [← block_sum_ennreal]
    exact ENNReal.sum_le_tsum _

theorem renewalPartition_proof : renewalPartition := by
  refine ⟨fun m _ J => renewal_finite m J, fun m _ => renewal_infinite m⟩

/-! The power formula -/

theorem P_apply (g : ℕ → ℝ≥0∞) (y : ℕ) :
    P g y = ∑' x : ℕ, if 1 ≤ x ∧ R x = y then ENNReal.ofReal (Lam x) * g x else 0 := rfl

theorem power_formula (n : ℕ) (h : ℕ → ℝ≥0∞) :
    ∀ y : ℕ, 1 ≤ y →
      P^[n] h y =
        ∑' m : ℕ, if 1 ≤ m ∧ R^[n] m = y then h m * ENNReal.ofReal (LL m n) else 0 := by
  induction n with
  | zero =>
    intro y hy
    simp only [Function.iterate_zero, id, LL_zero, ENNReal.ofReal_one, mul_one]
    rw [tsum_eq_single y]
    · simp [hy]
    · intro m hm
      simp [hm]
  | succ n ih =>
    intro y hy
    rw [Function.iterate_succ_apply', P_apply]
    have step : ∀ x : ℕ, (if 1 ≤ x ∧ R x = y then ENNReal.ofReal (Lam x) * P^[n] h x else 0) =
        ∑' m : ℕ, if (1 ≤ x ∧ R x = y) ∧ (1 ≤ m ∧ R^[n] m = x)
          then ENNReal.ofReal (Lam x) * (h m * ENNReal.ofReal (LL m n)) else 0 := by
      intro x
      by_cases hx : 1 ≤ x ∧ R x = y
      · simp only [and_self, ↓reduceIte, hx.1, hx.2]
        rw [ih x hx.1, ← ENNReal.tsum_mul_left]
        refine tsum_congr fun m => ?_
        by_cases hm : 1 ≤ m ∧ R^[n] m = x
        · simp [hm]
        · simp [hm]
      · simp [hx]
    rw [tsum_congr step, ENNReal.tsum_comm]
    refine tsum_congr fun m => ?_
    by_cases hm : 1 ≤ m
    · have hx0 : 1 ≤ R^[n] m := R_iter_pos hm n
      rw [tsum_eq_single (R^[n] m)]
      · rw [LL_succ, ENNReal.ofReal_mul (LL_nonneg _ _), Function.iterate_succ_apply']
        by_cases hR : R (R^[n] m) = y
        · simp only [hm, hx0, hR, and_self, ↓reduceIte]
          ring
        · simp [hR]
      · intro x hx
        simp [Ne.symm hx]
    · simp [hm]

theorem powerFormula_proof : powerFormula := fun n h y hy => power_formula n h y hy

/-! The even tower -/

theorem log_two_pow_mul (j z : ℕ) (hz : 1 ≤ z) :
    Nat.log 2 (2 ^ j * z) = j + Nat.log 2 z := by
  induction j with
  | zero => simp
  | succ j ih =>
    have : 2 ^ (j + 1) * z = 2 ^ j * z * 2 := by ring
    rw [this, Nat.log_mul_base (by norm_num) (by positivity), ih]
    ring

theorem tau_two_pow_mul (j z : ℕ) (hz : 2 ≤ z) : tau (2 ^ j * z) = j + tau z := by
  obtain ⟨hk, h1⟩ := tau_of_two_le hz
  have h2 : 2 ≤ 2 ^ j * z := by
    calc 2 ≤ z := hz
      _ ≤ 2 ^ j * z := Nat.le_mul_of_pos_left z (by positivity)
  rw [(tau_of_two_le h2).1, hk, log_two_pow_mul j z (by omega)]

theorem R_two_pow_mul (j z : ℕ) (hz : 2 ≤ z) : R (2 ^ j * z) = R z := by
  unfold R
  rw [tau_two_pow_mul j z hz, add_comm, Function.iterate_add_apply, iter_halve]

theorem oddCount_two_pow_mul (j t z : ℕ) :
    oddCount (j + t) (2 ^ j * z) = oddCount t z := by
  rw [oddCount_add, iter_halve]
  have : oddCount j (2 ^ j * z) = 0 := by
    apply oddCount_eq_zero
    intro i hi
    have h1 : 2 ^ j * z = 2 ^ i * (2 ^ (j - i) * z) := by
      rw [← mul_assoc, ← pow_add]; congr 2; omega
    rw [h1, iter_halve]
    obtain ⟨d, hd⟩ : ∃ d, j - i = d + 1 := ⟨j - i - 1, by omega⟩
    rw [hd, pow_succ]
    simp [Nat.mul_mod, Nat.mul_assoc]
  rw [this, zero_add]

theorem inv_two_pow_rpow (j : ℕ) : ((2 : ℝ) ^ j)⁻¹ ^ sExp = (2 : ℝ) ^ (-(sExp * (j : ℝ))) := by
  rw [Real.inv_rpow (by positivity), ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
    Real.rpow_neg (by norm_num), mul_comm]

theorem Lam_two_pow_mul (j z : ℕ) (hz : 2 ≤ z) :
    Lam (2 ^ j * z) = (2 : ℝ) ^ (-(sExp * (j : ℝ))) * Lam z := by
  unfold Lam
  rw [tau_two_pow_mul j z hz, lam_add, iter_halve, ← inv_two_pow_rpow,
    ← Real.mul_rpow (by positivity) (lam_nonneg _ _)]
  congr 1
  have : lam j (2 ^ j * z) = ((2 : ℝ) ^ j)⁻¹ := by
    have h0 : oddCount j (2 ^ j * z) = 0 := by
      simpa [oddCount_zero] using oddCount_two_pow_mul j 0 z
    simp [lam, h0]
  rw [this]

/-! Forward stages and reverse recursion -/

/-- `Fwd g z y`: from `z` the stages `g = [g_1, ..., g_o]` lead to `y`; each
stage takes `u` to `w` with `3 u + 1 = 2^g w`. -/
def Fwd : List ℕ → ℕ → ℕ → Prop
  | [], z, y => z = y
  | g :: gs, z, y => ∃ w, 3 * z + 1 = 2 ^ g * w ∧ Fwd gs w y

/-- `Bwd e z y`: the reverse recursion from `y`, stage closest to `y` first;
it follows the fold `uSeq`. -/
def Bwd : List ℕ → ℕ → ℕ → Prop
  | [], z, y => z = y
  | a :: es, z, y => ∃ u, 3 * u + 1 = 2 ^ a * y ∧ Bwd es z u

theorem fwd_append_singleton (l : List ℕ) (a : ℕ) :
    ∀ z y : ℕ, Fwd (l ++ [a]) z y ↔ ∃ u, Fwd l z u ∧ 3 * u + 1 = 2 ^ a * y := by
  induction l with
  | nil =>
    intro z y
    simp only [List.nil_append, Fwd]
    constructor
    · rintro ⟨w, h, rfl⟩; exact ⟨z, rfl, h⟩
    · rintro ⟨u, rfl, h⟩; exact ⟨y, h, rfl⟩
  | cons g gs ih =>
    intro z y
    simp only [List.cons_append, Fwd]
    constructor
    · rintro ⟨w, h, h2⟩
      obtain ⟨u, hu, hu2⟩ := (ih w y).mp h2
      exact ⟨u, ⟨w, h, hu⟩, hu2⟩
    · rintro ⟨u, ⟨w, h, hu⟩, hu2⟩
      exact ⟨w, h, (ih w y).mpr ⟨u, hu, hu2⟩⟩

theorem bwd_iff_fwd (e : List ℕ) : ∀ z y : ℕ, Bwd e z y ↔ Fwd e.reverse z y := by
  induction e with
  | nil => intro z y; simp [Bwd, Fwd]
  | cons a es ih =>
    intro z y
    rw [List.reverse_cons, fwd_append_singleton]
    simp only [Bwd]
    constructor
    · rintro ⟨u, h, h2⟩; exact ⟨u, (ih z u).mp h2, h⟩
    · rintro ⟨u, h2, h⟩; exact ⟨u, h, (ih z u).mpr h2⟩

theorem two_dvd_two_pow_mul {b : ℕ} (hb : 1 ≤ b) (w : ℕ) : 2 ∣ 2 ^ b * w :=
  dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) w

theorem stage {z a w : ℕ} (hz : Odd z) (ha : 1 ≤ a) (h : 3 * z + 1 = 2 ^ a * w) :
    collatzT^[a] z = w ∧ oddCount a z = 1 := by
  obtain ⟨c, rfl⟩ : ∃ c, a = c + 1 := ⟨a - 1, by omega⟩
  have hz1 : z % 2 = 1 := Nat.odd_iff.mp hz
  have h2 : 3 * z + 1 = 2 * (2 ^ c * w) := by rw [h]; ring
  have hT : collatzT z = 2 ^ c * w := by
    rw [collatzT_of_odd hz1]; omega
  refine ⟨?_, ?_⟩
  · rw [Function.iterate_succ_apply, hT, iter_halve]
  · rw [add_comm, oddCount_add]
    have h1 : oddCount 1 z = 1 := by
      rw [show (1 : ℕ) = 0 + 1 from rfl, oddCount_succ, oddCount_zero]
      simp [hz1]
    have h3 : oddCount c (collatzT^[1] z) = 0 := by
      have := oddCount_two_pow_mul c 0 w
      simpa [oddCount_zero, hT] using this
    rw [h1, h3]

theorem fwd_orbit : ∀ (g : List ℕ) (z y : ℕ), (∀ a ∈ g, 1 ≤ a) → Fwd g z y →
    (g ≠ [] → Odd z) → collatzT^[g.sum] z = y ∧ oddCount g.sum z = g.length := by
  intro g
  induction g with
  | nil =>
    intro z y _ h _
    simp only [Fwd] at h
    simp [h, oddCount_zero]
  | cons a gs ih =>
    intro z y hpos h hodd
    obtain ⟨w, hw, hf⟩ := h
    have hz := hodd (by simp)
    have ha : 1 ≤ a := hpos a (by simp)
    obtain ⟨hT, hO⟩ := stage hz ha hw
    have hwodd : gs ≠ [] → Odd w := by
      intro hne
      obtain ⟨b, bs, rfl⟩ := List.exists_cons_of_ne_nil hne
      obtain ⟨w', hw', -⟩ := hf
      have hb : 1 ≤ b := hpos b (by simp)
      have := two_dvd_two_pow_mul hb w'
      rw [← hw'] at this
      rw [Nat.odd_iff]; omega
    obtain ⟨ih1, ih2⟩ := ih w y (fun b hb => hpos b (by simp [hb])) hf hwodd
    have e1 : collatzT^[a + gs.sum] z = y := by
      rw [add_comm, Function.iterate_add_apply, hT, ih1]
    have e2 : oddCount (a + gs.sum) z = gs.length + 1 := by
      rw [oddCount_add, hO, hT, ih2]; ring
    rw [List.sum_cons, List.length_cons]
    exact ⟨e1, e2⟩

theorem decomp : ∀ (t z : ℕ), (t = 0 ∨ Odd z) →
    ∃ g : List ℕ, (∀ a ∈ g, 1 ≤ a) ∧ g.sum = t ∧ g.length = oddCount t z ∧
      Fwd g z (collatzT^[t] z) := by
  intro t
  induction t using Nat.strong_induction_on with
  | _ t ih =>
    intro z hz
    rcases Nat.eq_zero_or_pos t with rfl | ht
    · exact ⟨[], by simp, by simp, by simp [oddCount_zero], by simp [Fwd]⟩
    have hzo : Odd z := hz.resolve_left (by omega)
    have hz1 : z % 2 = 1 := Nat.odd_iff.mp hzo
    obtain ⟨v, w0, hw0, hv⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * z + 1) (by omega)
    have hv1 : 1 ≤ v := by
      by_contra hc
      have : v = 0 := by omega
      subst this
      have := Nat.odd_iff.mp hw0
      simp at hv
      omega
    by_cases htv : t ≤ v
    · obtain ⟨hT, hO⟩ := stage (w := 2 ^ (v - t) * w0) hzo ht (by
        rw [hv, ← mul_assoc, ← pow_add]; congr 2; omega)
      refine ⟨[t], by intro a ha; simp at ha; omega, by simp, by simp [hO], ?_⟩
      exact ⟨2 ^ (v - t) * w0, by rw [hv, ← mul_assoc, ← pow_add]; congr 2; omega,
        by simp [Fwd, hT]⟩
    · push Not at htv
      obtain ⟨hT, hO⟩ := stage hzo hv1 hv
      obtain ⟨g', hg1, hg2, hg3, hg4⟩ := ih (t - v) (by omega) w0 (Or.inr hw0)
      refine ⟨v :: g', ?_, ?_, ?_, ?_⟩
      · intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact hv1
        · exact hg1 a ha
      · simp [hg2]; omega
      · have := oddCount_add v (t - v) z
        rw [show v + (t - v) = t by omega, hO, hT] at this
        simp [hg3, this]; omega
      · refine ⟨w0, hv, ?_⟩
        have : collatzT^[t] z = collatzT^[t - v] (collatzT^[v] z) := by
          rw [← Function.iterate_add_apply, show t - v + v = t by omega]
        rw [this, hT]; exact hg4

/-! Uniqueness of the stages -/

theorem two_pow_mul_odd_inj {a b w w' : ℕ} (hw : Odd w) (hw' : Odd w')
    (h : 2 ^ a * w = 2 ^ b * w') : a = b ∧ w = w' := by
  have h1 : w = w' := by
    have := congrArg oddPart h
    rwa [oddPart_two_pow_mul hw, oddPart_two_pow_mul hw'] at this
  subst h1
  have hw0 : 0 < w := hw.pos
  exact ⟨Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hw0 h), rfl⟩

theorem fwd_cons_odd {c : ℕ} {cs : List ℕ} {v y : ℕ} (hc : 1 ≤ c) (hv : Fwd (c :: cs) v y) :
    Odd v := by
  obtain ⟨v', hv', -⟩ := hv
  have := two_dvd_two_pow_mul hc v'
  rw [← hv'] at this
  rw [Nat.odd_iff]; omega

theorem fwd_unique : ∀ (g g' : List ℕ) (z y : ℕ), (∀ a ∈ g, 1 ≤ a) → (∀ a ∈ g', 1 ≤ a) →
    Fwd g z y → Fwd g' z y → g.length = g'.length → 0 < y → g = g' := by
  intro g
  induction g with
  | nil =>
    intro g' z y _ _ _ _ hl _
    exact (List.length_eq_zero_iff.mp hl.symm).symm
  | cons a gs ih =>
    intro g' z y hp hp' h h' hl hy
    obtain ⟨b, bs, rfl⟩ : ∃ b bs, g' = b :: bs := by
      cases g' with
      | nil => simp at hl
      | cons b bs => exact ⟨b, bs, rfl⟩
    obtain ⟨w, hw, hf⟩ := h
    obtain ⟨w', hw', hf'⟩ := h'
    have hl' : gs.length = bs.length := by simpa using hl
    have hp1 : ∀ c ∈ gs, 1 ≤ c := fun c hc => hp c (by simp [hc])
    have hp2 : ∀ c ∈ bs, 1 ≤ c := fun c hc => hp' c (by simp [hc])
    have hab : a = b ∧ w = w' := by
      rcases gs with _ | ⟨c, cs⟩
      · have : bs = [] := List.length_eq_zero_iff.mp hl'.symm
        subst this
        simp only [Fwd] at hf hf'
        rw [hf] at hw
        rw [hf'] at hw'
        refine ⟨Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hy ?_), ?_⟩
        · rw [← hw, ← hw']
        · rw [hf, hf']
      · obtain ⟨d, ds, rfl⟩ : ∃ d ds, bs = d :: ds := by
          cases bs with
          | nil => simp at hl'
          | cons d ds => exact ⟨d, ds, rfl⟩
        have h1 := fwd_cons_odd (hp1 c (by simp)) hf
        have h2 := fwd_cons_odd (hp2 d (by simp)) hf'
        exact two_pow_mul_odd_inj h1 h2 (by rw [← hw, ← hw'])
    obtain ⟨rfl, rfl⟩ := hab
    rw [ih bs w y hp1 hp2 hf hf' hl' hy]

/-! The reverse recursion `uSeq` -/

/-- `uSeq` from a rational start. -/
def uQ (u : ℚ) (e : List ℕ) : ℚ := e.foldl (fun u ei => (2 ^ ei * u - 1) / 3) u

theorem uSeq_eq (y : ℕ) (e : List ℕ) : uSeq y e = uQ (y : ℚ) e := rfl

theorem uQ_nil (u : ℚ) : uQ u [] = u := rfl

theorem uQ_cons (u : ℚ) (a : ℕ) (es : List ℕ) : uQ u (a :: es) = uQ ((2 ^ a * u - 1) / 3) es :=
  rfl

theorem cast_step {a u y : ℕ} (h : 3 * u + 1 = 2 ^ a * y) :
    ((2 : ℚ) ^ a * y - 1) / 3 = u := by
  have : (3 * (u : ℚ) + 1) = 2 ^ a * y := by exact_mod_cast h
  linarith

theorem step_of_cast {a u y : ℕ} (h : ((2 : ℚ) ^ a * y - 1) / 3 = u) :
    3 * u + 1 = 2 ^ a * y := by
  have : (3 * (u : ℚ) + 1) = 2 ^ a * y := by linarith
  exact_mod_cast this

theorem bwd_intpos : ∀ (e : List ℕ) (z y : ℕ), 0 < y → (∀ a ∈ e, 1 ≤ a) → Bwd e z y →
    uQ y e = z ∧ (∀ i ≤ e.length, ∃ n : ℕ, 0 < n ∧ uQ y (e.take i) = n) ∧
      (∀ i < e.length, ∀ n : ℕ, uQ y (e.take i) = n → ¬ 3 ∣ n) := by
  intro e
  induction e with
  | nil =>
    intro z y hy _ h
    simp only [Bwd] at h
    subst h
    refine ⟨rfl, fun i hi => ?_, by simp⟩
    have : i = 0 := by simpa using hi
    subst this
    exact ⟨_, hy, by simp [uQ_nil]⟩
  | cons a es ih =>
    intro z y hy hp h
    obtain ⟨u, hu, hb⟩ := h
    have ha : 1 ≤ a := hp a (by simp)
    have h2a : 2 ≤ 2 ^ a := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
    have h2 : 2 * 1 ≤ 2 ^ a * y := Nat.mul_le_mul h2a hy
    have hu0 : 0 < u := by omega
    obtain ⟨i1, i2, i3⟩ := ih z u hu0 (fun b hb => hp b (by simp [hb])) hb
    have hc := cast_step hu
    refine ⟨by rw [uQ_cons, hc]; exact i1, ?_, ?_⟩
    · intro i hi
      cases i with
      | zero => exact ⟨y, hy, by simp [uQ_nil]⟩
      | succ j =>
        obtain ⟨n, hn, hn2⟩ := i2 j (by simpa using hi)
        exact ⟨n, hn, by rw [List.take_succ_cons, uQ_cons, hc]; exact hn2⟩
    · intro i hi n hn
      cases i with
      | zero =>
        simp only [List.take_zero, uQ_nil] at hn
        have hny : y = n := by exact_mod_cast hn
        subst hny
        intro h3
        have : 3 ∣ 2 ^ a * y := Dvd.dvd.mul_left h3 _
        rw [← hu] at this
        omega
      | succ j =>
        rw [List.take_succ_cons, uQ_cons, hc] at hn
        exact i3 j (by simpa using hi) n hn

theorem intpos_bwd : ∀ (e : List ℕ) (y : ℕ), 0 < y →
    (∀ i ≤ e.length, ∃ n : ℕ, 0 < n ∧ uQ y (e.take i) = n) → ∃ z, Bwd e z y := by
  intro e
  induction e with
  | nil => intro y _ _; exact ⟨y, rfl⟩
  | cons a es ih =>
    intro y hy h
    obtain ⟨n, hn, hn2⟩ := h 1 (by simp)
    have hc : ((2 : ℚ) ^ a * y - 1) / 3 = n := by
      simpa [List.take_succ_cons, uQ_cons, uQ_nil] using hn2
    have hz := ih n hn (fun j hj => by
      obtain ⟨m, hm, hm2⟩ := h (j + 1) (by simpa using hj)
      exact ⟨m, hm, by rw [List.take_succ_cons, uQ_cons, hc] at hm2; exact hm2⟩)
    obtain ⟨z, hz⟩ := hz
    exact ⟨z, n, step_of_cast hc, hz⟩

theorem seed_of_bwd {e : List ℕ} {z y : ℕ} (hy : 0 < y) (hp : ∀ a ∈ e, 1 ≤ a)
    (h : Bwd e z y) : seed y e = z := by
  obtain ⟨h1, -, -⟩ := bwd_intpos e z y hy hp h
  rw [seed, uSeq_eq, h1, Nat.floor_natCast]

theorem adm_of_bwd {y : ℕ} {e : List ℕ} {z : ℕ} (hy : 0 < y) (hlen : e.length = Nat.log 3 y)
    (hp : ∀ a ∈ e, 1 ≤ a) (h : Bwd e z y) (hz3 : 3 ≤ z) (hodd : Odd z)
    (hlog : Nat.log 2 z = e.sum) : Admissible y e := by
  obtain ⟨-, h2, h3⟩ := bwd_intpos e z y hy hp h
  have hs := seed_of_bwd hy hp h
  exact ⟨hlen, hp, h2, h3, by rw [hs]; exact hz3, by rw [hs]; exact hodd, by rw [hs]; exact hlog⟩

theorem bwd_of_adm {y : ℕ} {e : List ℕ} (hy : 0 < y) (h : Admissible y e) :
    ∃ z, Bwd e z y ∧ seed y e = z := by
  obtain ⟨-, hp, h2, -⟩ := h
  obtain ⟨z, hz⟩ := intpos_bwd e y hy h2
  exact ⟨z, hz, seed_of_bwd hy hp hz⟩

/-- The closed form of `u_o`, by snoc induction. -/
theorem uQ_formula (y : ℕ) (e : List ℕ) :
    (3 : ℚ) ^ e.length * uQ y e / 2 ^ e.sum =
      y - ∑ i ∈ Finset.range e.length, (3 : ℚ) ^ i * ((2 : ℚ) ^ (e.take (i + 1)).sum)⁻¹ := by
  induction e using List.reverseRecOn with
  | nil => simp [uQ_nil]
  | append_singleton l a ih =>
    have hu : uQ y (l ++ [a]) = (2 ^ a * uQ y l - 1) / 3 := by simp [uQ]
    rw [hu, List.length_append, List.sum_append]
    simp only [List.length_singleton, List.sum_singleton]
    rw [Finset.sum_range_succ]
    have hold : ∑ i ∈ Finset.range l.length,
        (3 : ℚ) ^ i * ((2 : ℚ) ^ ((l ++ [a]).take (i + 1)).sum)⁻¹ =
        ∑ i ∈ Finset.range l.length, (3 : ℚ) ^ i * ((2 : ℚ) ^ (l.take (i + 1)).sum)⁻¹ := by
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [List.take_append_of_le_length (by simpa using hi)]
    have hlast : (l ++ [a]).take (l.length + 1) = l ++ [a] :=
      List.take_of_length_le (by simp)
    rw [hold, hlast, List.sum_append, List.sum_singleton]
    have ih' : ∑ i ∈ Finset.range l.length, (3 : ℚ) ^ i * ((2 : ℚ) ^ (l.take (i + 1)).sum)⁻¹ =
        y - 3 ^ l.length * uQ y l / 2 ^ l.sum := by rw [ih]; ring
    rw [ih', pow_add, pow_add, pow_succ]
    field_simp
    ring

/-! Preimages of `y >= 3` -/

theorem R_one : R 1 = 2 := by
  norm_num [R, tau, collatzT]

theorem R_two_pow_le (j : ℕ) : R (2 ^ j) ≤ 2 := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp [R_one]
  · have h1 : tau (2 ^ j) = j := by
      unfold tau
      rw [Nat.log_pow (by norm_num)]
      omega
    have := iter_halve j 1
    rw [mul_one] at this
    unfold R
    rw [h1, this]
    norm_num

/-- The orbit data of an admissible seed. -/
theorem adm_orbit {y : ℕ} {e : List ℕ} (hy : 0 < y) (h : Admissible y e) :
    tau (seed y e) = e.sum ∧ R (seed y e) = y ∧
      oddCount (tau (seed y e)) (seed y e) = e.length := by
  obtain ⟨z, hb, hs⟩ := bwd_of_adm hy h
  obtain ⟨-, hp, -, -, h3, hodd, hlog⟩ := h
  rw [hs] at h3 hodd hlog ⊢
  have hf := (bwd_iff_fwd e z y).mp hb
  obtain ⟨o1, o2⟩ := fwd_orbit e.reverse z y (fun a ha => hp a (List.mem_reverse.mp ha)) hf
    (fun _ => hodd)
  simp only [List.sum_reverse, List.length_reverse] at o1 o2
  have htau : tau z = e.sum := by
    obtain ⟨hk, -⟩ := tau_of_two_le (show 2 ≤ z by omega)
    rw [hk, hlog]
  refine ⟨htau, ?_, ?_⟩
  · unfold R; rw [htau]; exact o1
  · rw [htau]; exact o2

theorem preimage_exists {y x : ℕ} (hy : 3 ≤ y) (hx : 1 ≤ x) (hR : R x = y) :
    ∃ (e : List ℕ) (j : ℕ), Admissible y e ∧ x = 2 ^ j * seed y e := by
  obtain ⟨j, z, hz, rfl⟩ := Nat.exists_eq_two_pow_mul_odd (n := x) (by omega)
  have hz1 : z ≠ 1 := by
    rintro rfl
    have := R_two_pow_le j
    rw [mul_one] at hR
    omega
  have hz3 : 3 ≤ z := by
    rcases hz with ⟨c, hc⟩
    omega
  rw [R_two_pow_mul j z (by omega)] at hR
  obtain ⟨hk, hk1⟩ := tau_of_two_le (show 2 ≤ z by omega)
  obtain ⟨g, hg1, hg2, hg3, hg4⟩ := decomp (tau z) z (Or.inr hz)
  have hRz : collatzT^[tau z] z = y := hR
  rw [hRz] at hg4
  obtain ⟨B, -, hb1, hb2, -⟩ := R_bounds (show 2 ≤ z by omega)
  have hlog : Nat.log 3 y = oddCount (tau z) z :=
    Nat.log_eq_of_pow_le_of_lt_pow (by rw [← hR]; exact hb1) (by rw [← hR]; exact hb2)
  have hb : Bwd g.reverse z y := (bwd_iff_fwd _ _ _).mpr (by simpa using hg4)
  have hA : Admissible y g.reverse := by
    refine adm_of_bwd (by omega) (by rw [List.length_reverse, hg3, hlog]) (fun a ha =>
      hg1 a (List.mem_reverse.mp ha)) hb hz3 hz ?_
    rw [List.sum_reverse, hg2, hk]
  exact ⟨g.reverse, j, hA, by rw [seed_of_bwd (by omega) (fun a ha => hg1 a
    (List.mem_reverse.mp ha)) hb]⟩

theorem adm_inj {y : ℕ} {e e' : List ℕ} {j j' : ℕ} (hy : 0 < y) (h : Admissible y e)
    (h' : Admissible y e') (hx : 2 ^ j * seed y e = 2 ^ j' * seed y e') : e = e' ∧ j = j' := by
  obtain ⟨z, hb, hs⟩ := bwd_of_adm hy h
  obtain ⟨z', hb', hs'⟩ := bwd_of_adm hy h'
  obtain ⟨hjj, hzz⟩ := two_pow_mul_odd_inj h.2.2.2.2.2.1 h'.2.2.2.2.2.1 hx
  rw [hs, hs'] at hzz
  subst hzz
  refine ⟨?_, hjj⟩
  have := fwd_unique e.reverse e'.reverse z y (fun a ha => h.2.1 a (List.mem_reverse.mp ha))
    (fun a ha => h'.2.1 a (List.mem_reverse.mp ha)) ((bwd_iff_fwd _ _ _).mp hb)
    ((bwd_iff_fwd _ _ _).mp hb') (by simp [h.1, h'.1]) hy
  exact List.reverse_injective this

theorem rpow_three_two (o k : ℕ) :
    ((3 : ℝ) ^ o / 2 ^ k) ^ sExp = (3 : ℝ) ^ (sExp * (o : ℝ)) * (2 : ℝ) ^ (-(sExp * (k : ℝ))) := by
  rw [Real.div_rpow (by positivity) (by positivity), ← Real.rpow_natCast,
    ← Real.rpow_natCast (2 : ℝ) k, ← Real.rpow_mul (by norm_num), ← Real.rpow_mul (by norm_num),
    Real.rpow_neg (by norm_num), div_eq_mul_inv, mul_comm (o : ℝ), mul_comm (k : ℝ)]

theorem preimageDescription_proof : preimageDescription := by
  intro y hy
  have hy0 : 0 < y := by omega
  refine ⟨?_, ?_, ?_⟩
  · intro x hx
    constructor
    · intro hR; exact preimage_exists hy hx hR
    · rintro ⟨e, j, hA, rfl⟩
      obtain ⟨-, hR, -⟩ := adm_orbit hy0 hA
      have h3 : 2 ≤ seed y e := by have := hA.2.2.2.2.1; omega
      rw [R_two_pow_mul j _ h3, hR]
  · intro x hx hR
    obtain ⟨e, j, hA, hxe⟩ := preimage_exists hy hx hR
    refine ⟨(e, j), ⟨hA, hxe⟩, ?_⟩
    rintro ⟨e', j'⟩ ⟨hA', hxe'⟩
    obtain ⟨h1, h2⟩ := adm_inj hy0 hA' hA (by rw [← hxe, ← hxe'])
    exact Prod.ext h1 h2
  · intro e hA
    obtain ⟨htau, hR, hodd⟩ := adm_orbit hy0 hA
    obtain ⟨z, hb, hs⟩ := bwd_of_adm hy0 hA
    have h3 : 2 ≤ seed y e := by have := hA.2.2.2.2.1; omega
    have hlen := hA.1
    refine ⟨htau, by rw [hodd, hlen], ?_, ?_, fun j => ⟨by rw [R_two_pow_mul j _ h3, hR],
      Lam_two_pow_mul j _ h3⟩⟩
    · have hodd' := hodd
      rw [htau] at hodd'
      unfold Lam lam
      rw [htau, hodd', hlen]
      exact rpow_three_two _ _
    · obtain ⟨hu, -, -⟩ := bwd_intpos e z y hy0 hA.2.1 hb
      have hf := uQ_formula y e
      rw [hu, hlen] at hf
      rw [hs, ← hf]
      field_simp

/-! The kernel formula -/

theorem tower_real (z j : ℕ) :
    (2 : ℝ) ^ (-(sExp * (j : ℝ))) * (((2 ^ j * z : ℕ) : ℝ) + 1) ^ (-alphaExp) =
      ((z : ℝ) + 1) ^ (-alphaExp) * (2 : ℝ) ^ (-(3 * (j : ℝ) / 2)) *
        ((2 ^ j * ((z : ℝ) + 1)) / (2 ^ j * (z : ℝ) + 1)) ^ alphaExp := by
  have hA : (0 : ℝ) < (z : ℝ) + 1 := by positivity
  have hB : (0 : ℝ) < 2 ^ j * (z : ℝ) + 1 := by positivity
  push_cast
  have hP : ((2 : ℝ) ^ j) ^ alphaExp = (2 : ℝ) ^ ((j : ℝ) * alphaExp) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  rw [Real.div_rpow (by positivity) hB.le, Real.mul_rpow (by positivity) hA.le, hP,
    Real.rpow_neg hB.le, Real.rpow_neg hA.le, div_eq_mul_inv]
  have h1 : ((z : ℝ) + 1) ^ alphaExp * (((z : ℝ) + 1) ^ alphaExp)⁻¹ = 1 :=
    mul_inv_cancel₀ (by positivity)
  have h2 : (2 : ℝ) ^ (-(sExp * (j : ℝ))) =
      (2 : ℝ) ^ (-(3 * (j : ℝ) / 2)) * (2 : ℝ) ^ ((j : ℝ) * alphaExp) := by
    rw [← Real.rpow_add (by norm_num)]
    congr 1
    unfold sExp alphaExp
    ring
  rw [h2]
  have h3 : ((z : ℝ) + 1) ^ alphaExp ≠ 0 := by positivity
  have h4 : (2 ^ j * (z : ℝ) + 1) ^ alphaExp ≠ 0 := by positivity
  field_simp

theorem kernelFormula_proof : kernelFormula := by
  refine ⟨?_, ?_⟩
  · intro h y hy
    have hy0 : 0 < y := by omega
    set S : Set ℕ := {x | 3 ≤ x ∧ R x = y} with hS
    have h1 : D h y = ∑' x : S, ENNReal.ofReal (Lam x) * h x := by
      rw [tsum_subtype S (fun x => ENNReal.ofReal (Lam x) * h x)]
      unfold D
      refine tsum_congr fun x => ?_
      by_cases hx : 3 ≤ x ∧ R x = y
      · have : x ∈ S := hx
        simp [Set.indicator_of_mem this, hx]
      · have : x ∉ S := hx
        simp [Set.indicator_of_notMem this, hx]
    have hmem : ∀ (e : {e : List ℕ // Admissible y e}) (j : ℕ),
        2 ^ j * seed y e.1 ∈ S := by
      intro e j
      obtain ⟨-, hR, -⟩ := adm_orbit hy0 e.2
      have h3 : 3 ≤ seed y e.1 := e.2.2.2.2.2.1
      refine ⟨?_, ?_⟩
      · exact le_trans h3 (Nat.le_mul_of_pos_left _ (by positivity))
      · rw [R_two_pow_mul j _ (by omega), hR]
    let φ : {e : List ℕ // Admissible y e} × ℕ → S := fun p => ⟨2 ^ p.2 * seed y p.1.1, hmem p.1 p.2⟩
    have hφ : Function.Bijective φ := by
      refine ⟨?_, ?_⟩
      · rintro ⟨e, j⟩ ⟨e', j'⟩ hp
        have := adm_inj hy0 e.2 e'.2 (congrArg Subtype.val hp)
        exact Prod.ext (Subtype.ext this.1) this.2
      · rintro ⟨x, hx3, hxR⟩
        obtain ⟨e, j, hA, hxe⟩ := preimage_exists hy (by omega) hxR
        exact ⟨(⟨e, hA⟩, j), Subtype.ext hxe.symm⟩
    rw [h1, ← (Equiv.ofBijective φ hφ).tsum_eq]
    refine Eq.trans (ENNReal.tsum_prod (f := fun (e : {e : List ℕ // Admissible y e}) (j : ℕ) =>
      ENNReal.ofReal (Lam (2 ^ j * seed y e.1)) * h (2 ^ j * seed y e.1))) ?_
    refine tsum_congr fun e => ?_
    have hC := ((preimageDescription_proof y hy).2.2 e.1 e.2).2.2.1
    have h3 : 2 ≤ seed y e.1 := by have := e.2.2.2.2.2.1; omega
    rw [← ENNReal.tsum_mul_left]
    refine tsum_congr fun j => ?_
    show ENNReal.ofReal (Lam (2 ^ j * seed y e.1)) * h (2 ^ j * seed y e.1) = _
    rw [Lam_two_pow_mul j _ h3, hC, ENNReal.ofReal_mul (by positivity), mul_assoc, mul_left_comm]
  · intro h g hh y hy e hA j
    have h3 : 2 ≤ seed y e := by have := hA.2.2.2.2.1; omega
    rw [hh, ← mul_assoc, ← ENNReal.ofReal_mul (by positivity), tower_real]

/-- Claim L8933. -/
theorem claim : statement :=
  ⟨renewalPartition_proof, powerFormula_proof, preimageDescription_proof,
    kernelFormula_proof, carryBound_proof⟩

end Collatz.L8933
