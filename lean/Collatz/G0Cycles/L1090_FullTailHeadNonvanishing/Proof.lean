/-
Collatz/G0Cycles/L1090_FullTailHeadNonvanishing/Proof.lean -- proof of
claim L1090.

Wiki claim: wiki/theory/g0_cycles/L1090_full_tail_head_nonvanishing (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Parity: from the cyclic equations `2^(q_(i+1)-q_i) y_(i+1) = 3 y_i + 1`
  every `y_i` has 2-adic norm one (`norm_one`: a maximum and a minimum
  argument for `padicNorm 2`), so a power of two relating two entries
  is trivial (`unit_zpow`) and equal entries force equal steps
  (`step_eq`).
* Word coordinates: `(U - 3) v = a` (`Uop_a`); `U` has the explicit
  inverse `Vop`, the characterization of `M` gives `M = 2^u V^h`
  (`M_eq`), and `U` commutes with `M` and `M` is linear, so
  `(U - 3) x = b` for `x = 2S(1-M)v` (`sVec_rec`).
* Heads: the recurrence `2^(C_(i+1)) x_(i+1) = 3 * 2^(C_i) x_i + 2^(C_i) b_i`
  gives the head identity by induction (`head_aux`), closing the cycle
  at `i = K - 1` identifies `x_0` with `Q` (`Qval_eq`), and the heads
  are the transformed tails (`head_identity`).
* Nonvanishing: `x_i = 0` gives `y_i = 2^(u - ell) y_(i-h)` with
  `ell` the number of shortcut steps in the window (`Viter_formula`,
  `ellWin_eq`), hence `ell = u` and `y_i = y_(i-h)`; the orbit is then
  `h`-periodic with a constant window sum (`per_shift`, `ellWin_const`),
  and double counting gives `K ell = h A` (`winding`), contradicting
  `A h - K u = gcd(A, K) > 0` (`sVec_ne_zero`).
-/
import Collatz.G0Cycles.L1090_FullTailHeadNonvanishing.Statement

namespace Collatz.L1090

theorem N2_pow (n : ℕ) : padicNorm 2 ((2:ℚ)^n) = ((2:ℚ)^n)⁻¹ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, padicNorm.mul, ih]
    have : padicNorm 2 (2:ℚ) = (2:ℚ)⁻¹ := by
      exact_mod_cast (padicNorm.padicNorm_p_of_prime (p := 2))
    rw [this]; simp [mul_comm]

theorem N2_zpow (m : ℤ) : padicNorm 2 ((2:ℚ)^m) = ((2:ℚ)^m)⁻¹ := by
  rcases Int.eq_nat_or_neg m with ⟨n, rfl | rfl⟩
  · simpa using N2_pow n
  · have h := padicNorm.mul (p := 2) ((2:ℚ)^n) (((2:ℚ)^n)⁻¹)
    rw [mul_inv_cancel₀ (by positivity), N2_pow] at h
    simp only [padicNorm.one] at h
    have h2 : padicNorm 2 (((2:ℚ)^n)⁻¹) = (2:ℚ)^n := by
      have hp : ((2:ℚ)^n)⁻¹ ≠ 0 := by positivity
      field_simp at h ⊢
      linarith
    rw [zpow_neg, zpow_natCast, h2, inv_inv]

theorem N3 : padicNorm 2 (3:ℚ) = 1 := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  exact_mod_cast padicNorm.padicNorm_of_prime_of_ne (p := 2) (q := 3) (by norm_num)

theorem unit_zpow {y y' : ℚ} {m : ℤ} (h : y = 2 ^ m * y') (hy : padicNorm 2 y = 1)
    (hy' : padicNorm 2 y' = 1) : m = 0 := by
  rw [h, padicNorm.mul, N2_zpow, hy', mul_one] at hy
  have h2 : (2:ℚ) ^ m = 1 := by simpa using hy
  exact (zpow_eq_one_iff_right₀ (by norm_num) (by norm_num)).1 h2

theorem norm_one {K : ℕ} [NeZero K] (y : Fin K → ℚ) (g : Fin K → ℤ) (hg : ∀ i, 1 ≤ g i)
    (hy : ∀ i, (2:ℚ) ^ (g i) * y (i + 1) = 3 * y i + 1) :
    ∀ i, padicNorm 2 (y i) = 1 := by
  have hstep : ∀ i, padicNorm 2 (y (i + 1)) = ((2:ℚ) ^ g i) * padicNorm 2 (3 * y i + 1) := by
    intro i
    have h := congrArg (padicNorm 2) (hy i)
    rw [padicNorm.mul, N2_zpow] at h
    have hp : (0:ℚ) < (2:ℚ) ^ g i := by positivity
    field_simp at h ⊢
    linarith
  have h2g : ∀ i, (2:ℚ) ≤ (2:ℚ) ^ g i := fun i => by
    calc (2:ℚ) = 2 ^ (1:ℤ) := by norm_num
      _ ≤ 2 ^ g i := zpow_le_zpow_right₀ (by norm_num) (hg i)
  have hN3 : ∀ i, padicNorm 2 (3 * y i) = padicNorm 2 (y i) := fun i => by
    rw [padicNorm.mul, N3, one_mul]
  have hle : ∀ i, padicNorm 2 (y i) ≤ 1 := by
    obtain ⟨i0, -, hi0⟩ := Finset.exists_max_image Finset.univ (fun i => padicNorm 2 (y i))
      Finset.univ_nonempty
    by_contra hcon
    obtain ⟨i1, hi1⟩ := not_forall.1 hcon
    replace hi1 := not_le.1 hi1
    have hbig : 1 < padicNorm 2 (y i0) := lt_of_lt_of_le hi1 (hi0 i1 (Finset.mem_univ _))
    have hmax : padicNorm 2 (3 * y i0 + 1) = padicNorm 2 (y i0) := by
      rw [padicNorm.add_eq_max_of_ne (by rw [hN3, padicNorm.one]; exact ne_of_gt hbig), hN3,
        padicNorm.one]
      exact max_eq_left hbig.le
    have := hstep i0
    rw [hmax] at this
    have h3 := hi0 (i0 + 1) (Finset.mem_univ _)
    have h4 : 2 * padicNorm 2 (y i0) ≤ (2:ℚ) ^ g i0 * padicNorm 2 (y i0) :=
      mul_le_mul_of_nonneg_right (h2g i0) (padicNorm.nonneg _)
    linarith
  have hge : ∀ i, 1 ≤ padicNorm 2 (y i) := by
    obtain ⟨i0, -, hi0⟩ := Finset.exists_min_image Finset.univ (fun i => padicNorm 2 (y i))
      Finset.univ_nonempty
    intro i
    refine le_trans ?_ (hi0 i (Finset.mem_univ _))
    by_contra hcon
    replace hcon := not_le.1 hcon
    have hmax : padicNorm 2 (3 * y i0 + 1) = 1 := by
      rw [padicNorm.add_eq_max_of_ne (by rw [hN3, padicNorm.one]; exact ne_of_lt hcon), hN3,
        padicNorm.one]
      exact max_eq_right hcon.le
    have := hstep i0
    rw [hmax] at this
    have h5 := hle (i0 + 1)
    linarith [h2g i0]
  exact fun i => le_antisymm (hle i) (hge i)

section Basic
variable {K A : ℕ} [NeZero K]

theorem val_succ (i : Fin K) : ((i + 1 : Fin K) : ℕ) = (i.val + 1) % K := by
  rw [Fin.val_add, Fin.val_one', Nat.add_mod_mod]

omit [NeZero K] in
theorem Cw_zero : Cw K A 0 = 0 := by simp [Cw]

theorem Cw_K : Cw K A K = A := by
  have : 0 < K := Nat.pos_of_ne_zero (NeZero.ne K)
  simp [Cw, Nat.mul_div_cancel _ this]

omit [NeZero K] in
theorem Cw_mono (n : ℕ) : Cw K A n ≤ Cw K A (n + 1) :=
  Nat.div_le_div_right (Nat.mul_le_mul_left _ (Nat.le_succ n))

omit [NeZero K] in
theorem qExt_val (q : Fin K → ℕ) (i : Fin K) : qExt K A q i.val = q i := by
  simp [qExt, i.isLt]

omit [NeZero K] in
theorem qExt_K (q : Fin K → ℕ) : qExt K A q K = A := by simp [qExt]

/-- `q_i - C_i` -/
def eFun (K A : ℕ) (q : Fin K → ℕ) (i : Fin K) : ℤ := (q i : ℤ) - (Cw K A i.val : ℤ)

/-- `C_(i+1) - C_i` -/
def cFun (K A : ℕ) (i : Fin K) : ℤ := (Cw K A (i.val + 1) : ℤ) - (Cw K A i.val : ℤ)

/-- `q_(i+1) - q_i` -/
def gapZ (K A : ℕ) (q : Fin K → ℕ) (i : Fin K) : ℤ :=
  (qExt K A q (i.val + 1) : ℤ) - (q i : ℤ)

theorem eFun_succ (q : Fin K → ℕ) (hq0 : q 0 = 0) (i : Fin K) :
    eFun K A q (i + 1) = (qExt K A q (i.val + 1) : ℤ) - (Cw K A (i.val + 1) : ℤ) := by
  unfold eFun
  by_cases hlt : i.val + 1 < K
  · have hv : ((i + 1 : Fin K) : ℕ) = i.val + 1 := by
      rw [val_succ, Nat.mod_eq_of_lt hlt]
    have hfin : (i + 1 : Fin K) = ⟨i.val + 1, hlt⟩ := Fin.ext hv
    rw [hv, hfin]
    simp [qExt, hlt]
  · have hK : i.val + 1 = K := by have := i.isLt; omega
    have hv : ((i + 1 : Fin K) : ℕ) = 0 := by
      rw [val_succ, hK, Nat.mod_self]
    have hfin : (i + 1 : Fin K) = 0 := Fin.ext hv
    rw [hv, hfin, hq0, hK, qExt_K, Cw_K, Cw_zero]
    simp

theorem gapZ_eq (q : Fin K → ℕ) (hq0 : q 0 = 0) (i : Fin K) :
    gapZ K A q i = eFun K A q (i + 1) - eFun K A q i + cFun K A i := by
  rw [eFun_succ q hq0]
  unfold gapZ eFun cFun
  ring

omit [NeZero K] in
theorem gapZ_pos (q : Fin K → ℕ) (hq : StrictMono q) (hA : ∀ i, q i < A) (i : Fin K) :
    1 ≤ gapZ K A q i := by
  unfold gapZ
  by_cases hlt : i.val + 1 < K
  · have h1 : q i < q ⟨i.val + 1, hlt⟩ := hq (by simp [Fin.lt_def])
    have : qExt K A q (i.val + 1) = q ⟨i.val + 1, hlt⟩ := by simp [qExt, hlt]
    rw [this]; omega
  · have : qExt K A q (i.val + 1) = A := by simp [qExt, hlt]
    have := hA i
    rw [‹qExt K A q (i.val + 1) = A›]; omega

theorem sum_gapZ (q : Fin K → ℕ) (hq0 : q 0 = 0) :
    ∑ i : Fin K, gapZ K A q i = A := by
  have h0 : qExt K A q 0 = 0 := by
    have : 0 < K := Nat.pos_of_ne_zero (NeZero.ne K)
    simpa [qExt, this] using hq0
  have := Fin.sum_univ_eq_sum_range
    (fun n => (qExt K A q (n + 1) : ℤ) - (qExt K A q n : ℤ)) K
  have h2 := Finset.sum_range_sub (fun n => (qExt K A q n : ℤ)) K
  simp only [qExt_K, h0] at h2
  unfold gapZ
  simp only [qExt_val] at this ⊢
  rw [this, h2]; simp

theorem cyc_zpow (q : Fin K → ℕ) (hq : StrictMono q) (hA : ∀ i, q i < A) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ (qExt K A q (i.val + 1) - q i) * y (i + 1) = 3 * y i + 1)
    (i : Fin K) : (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1 := by
  have h1 := gapZ_pos q hq hA i
  have h2 : gapZ K A q i = ((qExt K A q (i.val + 1) - q i : ℕ) : ℤ) := by
    unfold gapZ at h1 ⊢; omega
  rw [h2, zpow_natCast]
  exact hy i

end Basic

section Ops
variable {K A : ℕ} [NeZero K]

/-- The inverse `U^(-1)`: `(U^(-1) v)_i = 2^(-(C_i - C_(i-1))) v_(i-1)`. -/
def Vop (K A : ℕ) [NeZero K] (v : Fin K → ℚ) : Fin K → ℚ :=
  fun i => (2 : ℚ) ^ (-(cFun K A (i - 1))) * v (i - 1)

theorem Uop_Vop (v : Fin K → ℚ) : Uop K A (Vop K A v) = v := by
  funext i
  simp only [Uop, Vop, add_sub_cancel_right]
  have : ((Cw K A (i.val + 1) : ℤ) - (Cw K A i.val : ℤ)) = cFun K A i := rfl
  rw [this, ← mul_assoc, ← zpow_add₀ (by norm_num)]
  simp

theorem Vop_Uop (v : Fin K → ℚ) : Vop K A (Uop K A v) = v := by
  funext i
  simp only [Uop, Vop, sub_add_cancel]
  have : ((Cw K A ((i - 1).val + 1) : ℤ) - (Cw K A (i - 1).val : ℤ)) = cFun K A (i - 1) := rfl
  rw [this, ← mul_assoc, ← zpow_add₀ (by norm_num)]
  simp

theorem Uop_add (v w : Fin K → ℚ) : Uop K A (v + w) = Uop K A v + Uop K A w := by
  funext i; simp [Uop, mul_add]

theorem Uop_smul (c : ℚ) (v : Fin K → ℚ) : Uop K A (c • v) = c • Uop K A v := by
  funext i; simp [Uop]; ring

theorem Vop_add (v w : Fin K → ℚ) : Vop K A (v + w) = Vop K A v + Vop K A w := by
  funext i; simp [Vop, mul_add]

theorem Vop_smul (c : ℚ) (v : Fin K → ℚ) : Vop K A (c • v) = c • Vop K A v := by
  funext i; simp [Vop]; ring

theorem Viter_add (t : ℕ) (v w : Fin K → ℚ) :
    (Vop K A)^[t] (v + w) = (Vop K A)^[t] v + (Vop K A)^[t] w := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply',
      Function.iterate_succ_apply', ih, Vop_add]

theorem Viter_smul (t : ℕ) (c : ℚ) (v : Fin K → ℚ) :
    (Vop K A)^[t] (c • v) = c • (Vop K A)^[t] v := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, Vop_smul]

theorem Uiter_Viter (t : ℕ) (w : Fin K → ℚ) : (Uop K A)^[t] ((Vop K A)^[t] w) = w := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply', Uop_Vop, ih]

theorem Uop_Viter (t : ℕ) (w : Fin K → ℚ) :
    Uop K A ((Vop K A)^[t] w) = (Vop K A)^[t] (Uop K A w) := by
  have hc : Function.Commute (Uop K A) (Vop K A) := fun v => by
    rw [Uop_Vop, Vop_Uop]
  exact (hc.iterate_right t) w

theorem M_eq {M : (Fin K → ℚ) → (Fin K → ℚ)} {h : ℕ} {u : ℤ}
    (hM : ∀ w : Fin K → ℚ, M ((Uop K A)^[h] w) = (2 : ℚ) ^ u • w) (w : Fin K → ℚ) :
    M w = (2 : ℚ) ^ u • (Vop K A)^[h] w := by
  have := hM ((Vop K A)^[h] w)
  rwa [Uiter_Viter] at this

theorem sVec_rec {M : (Fin K → ℚ) → (Fin K → ℚ)} {h : ℕ} {u : ℤ}
    (hM : ∀ w : Fin K → ℚ, M ((Uop K A)^[h] w) = (2 : ℚ) ^ u • w) (S : ℚ)
    (v a : Fin K → ℚ) (hUv : ∀ i, Uop K A v i = 3 * v i + a i) (i : Fin K) :
    Uop K A (sVec K S M v) i = 3 * sVec K S M v i + sVec K S M a i := by
  have hUv' : Uop K A v = (3 : ℚ) • v + a := by
    funext j; simp [hUv j]
  have hMU : Uop K A (M v) = M (Uop K A v) := by
    rw [M_eq hM, M_eq hM, Uop_smul, Uop_Viter]
  have hMU' : M (Uop K A v) = (3 : ℚ) • M v + M a := by
    rw [hUv', M_eq hM, M_eq hM, M_eq hM, Viter_add, Viter_smul]
    rw [smul_add, smul_comm]
  have h1 : Uop K A v i - Uop K A (M v) i = 3 * (v i - M v i) + (a i - M a i) := by
    have := congrFun hMU' i
    rw [← hMU] at this
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
    rw [hUv i, this]; ring
  have h2 : Uop K A (sVec K S M v) i = 2 * S * (Uop K A v i - Uop K A (M v) i) := by
    simp only [Uop, sVec]; ring
  rw [h2, h1]
  simp only [sVec]; ring

end Ops

section Heads
variable {K A : ℕ} [NeZero K]

/-- A vector read at the natural index `n`, modulo `K`. -/
def ext (f : Fin K → ℚ) (n : ℕ) : ℚ := f ⟨n % K, Nat.mod_lt _ (Nat.pos_of_ne_zero (NeZero.ne K))⟩

theorem ext_val (f : Fin K → ℚ) (i : Fin K) : ext f i.val = f i := by
  simp [ext, Nat.mod_eq_of_lt i.isLt]

theorem ext_succ (f : Fin K → ℚ) (i : Fin K) : ext f (i.val + 1) = f (i + 1) := by
  unfold ext
  congr 1
  exact Fin.ext (by rw [val_succ])

theorem ext_K (f : Fin K → ℚ) : ext f K = f 0 := by
  unfold ext
  congr 1
  exact Fin.ext (by simp)

/-- The partial head sum `sum_(i<=n) b_i 3^(n-i) 2^C_i`. -/
def HF (K A : ℕ) [NeZero K] (b : Fin K → ℚ) (n : ℕ) : ℚ :=
  ∑ i ∈ Finset.range (n + 1), ext b i * 3 ^ (n - i) * 2 ^ Cw K A i

theorem HF_succ (b : Fin K → ℚ) (n : ℕ) :
    HF K A b (n + 1) = 3 * HF K A b n + ext b (n + 1) * 2 ^ Cw K A (n + 1) := by
  unfold HF
  rw [Finset.sum_range_succ, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun i hi => ?_
    have hi : i ≤ n := Nat.lt_succ_iff.1 (Finset.mem_range.1 hi)
    rw [show n + 1 - i = (n - i) + 1 by omega, pow_succ]; ring
  · simp

omit [NeZero K] in
theorem two_pow_ne_three_pow (hA : 1 ≤ A) : (2 : ℚ) ^ A - 3 ^ K ≠ 0 := by
  intro h
  have h1 : (2 : ℚ) ^ A = 3 ^ K := by linarith
  have h2 : (2 : ℕ) ^ A = 3 ^ K := by exact_mod_cast h1
  have he : Even ((2 : ℕ) ^ A) := (Nat.even_pow.2 ⟨even_two, by omega⟩)
  have ho : Odd ((3 : ℕ) ^ K) := Odd.pow (by decide)
  rw [h2] at he
  exact (Nat.not_even_iff_odd.2 ho) he

theorem head_aux (x b : Fin K → ℚ) (hrec : ∀ i, Uop K A x i = 3 * x i + b i)
    (n : ℕ) (hn : n < K) :
    (2 : ℚ) ^ Cw K A (n + 1) * ext x (n + 1) = 3 ^ (n + 1) * x 0 + HF K A b n := by
  have hr : ∀ n, n < K → (2 : ℚ) ^ Cw K A (n + 1) * ext x (n + 1) =
      2 ^ Cw K A n * (3 * ext x n + ext b n) := by
    intro n hn
    have h := hrec ⟨n, hn⟩
    have e1 : ext x n = x ⟨n, hn⟩ := ext_val x ⟨n, hn⟩
    have e2 : ext b n = b ⟨n, hn⟩ := ext_val b ⟨n, hn⟩
    have e3 : ext x (n + 1) = x (⟨n, hn⟩ + 1) := ext_succ x ⟨n, hn⟩
    rw [e1, e2, e3, ← h]
    simp only [Uop]
    rw [← mul_assoc]
    congr 1
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ (by norm_num)]
    congr 1; ring
  induction n with
  | zero =>
    rw [hr 0 hn]
    have : ext x 0 = x 0 := ext_val x ⟨0, hn⟩
    simp [HF, Cw_zero, this]
  | succ n ih =>
    rw [hr (n + 1) hn, HF_succ]
    have := ih (by omega)
    linear_combination 3 * this



theorem Qval_eq (hA : 1 ≤ A) (x b : Fin K → ℚ) (hrec : ∀ i, Uop K A x i = 3 * x i + b i) :
    Qval K A b = x 0 := by
  have hK : 0 < K := Nat.pos_of_ne_zero (NeZero.ne K)
  have h := head_aux x b hrec (K - 1) (by omega)
  rw [show K - 1 + 1 = K by omega, Cw_K, ext_K] at h
  have hsum : ∑ i : Fin K, b i * 3 ^ (K - 1 - i.val) * 2 ^ Cw K A i.val = HF K A b (K - 1) := by
    have := Fin.sum_univ_eq_sum_range (fun n => ext b n * 3 ^ (K - 1 - n) * 2 ^ Cw K A n) K
    simp only [ext_val] at this
    rw [this, HF, show K - 1 + 1 = K by omega]
  unfold Qval
  rw [hsum, div_eq_iff (two_pow_ne_three_pow (K := K) hA)]
  linear_combination -h

theorem head_eq (b : Fin K → ℚ) (Q : ℚ) (j : Fin K) :
    head K A b Q j = 3 ^ (j.val + 1) * Q + HF K A b j.val := by
  have hj := j.isLt
  have hfilt : ∑ i ∈ Finset.univ.filter (fun i : Fin K => 1 ≤ i.val ∧ i ≤ j),
      b i * 3 ^ (j.val - i.val) * 2 ^ Cw K A i.val =
      ∑ n ∈ Finset.Ico 1 (j.val + 1), ext b n * 3 ^ (j.val - n) * 2 ^ Cw K A n := by
    rw [Finset.sum_filter]
    simp only [Fin.le_def]
    have := Fin.sum_univ_eq_sum_range (fun n => if 1 ≤ n ∧ n ≤ j.val then
      ext b n * 3 ^ (j.val - n) * 2 ^ Cw K A n else 0) K
    simp only [ext_val] at this
    rw [this, ← Finset.sum_filter]
    refine Finset.sum_congr ?_ fun _ _ => rfl
    ext n
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
    omega
  have e0 : ext b 0 = b 0 := ext_val b ⟨0, by omega⟩
  have hsplit : HF K A b j.val = ext b 0 * 3 ^ j.val * 2 ^ Cw K A 0 +
      ∑ n ∈ Finset.Ico 1 (j.val + 1), ext b n * 3 ^ (j.val - n) * 2 ^ Cw K A n := by
    unfold HF
    rw [Finset.range_eq_Ico]
    exact Finset.sum_eq_sum_Ico_succ_bot (by omega) _
  unfold head
  rw [hfilt, hsplit, e0, Cw_zero]
  simp
  ring

theorem head_identity (hA : 1 ≤ A) (x b : Fin K → ℚ) (hrec : ∀ i, Uop K A x i = 3 * x i + b i) :
    Qval K A b = x 0 ∧ ∀ j : Fin K,
      head K A b (Qval K A b) j = 2 ^ Cw K A (j.val + 1) * x (j + 1) := by
  have hQ := Qval_eq hA x b hrec
  refine ⟨hQ, fun j => ?_⟩
  have := ext_succ x j
  rw [head_eq b, hQ, ← this, head_aux x b hrec j.val j.isLt]

end Heads

section Window
open Fin.NatCast
variable {K A : ℕ} [NeZero K]

theorem Viter_formula (t : ℕ) (v : Fin K → ℚ) (i : Fin K) :
    (Vop K A)^[t] v i =
      (2 : ℚ) ^ (-∑ s ∈ Finset.range t, cFun K A (i - (t : Fin K) + (s : Fin K))) *
        v (i - (t : Fin K)) := by
  induction t generalizing i with
  | zero => simp
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    simp only [Vop]
    rw [ih (i - 1), ← mul_assoc, ← zpow_add₀ (by norm_num), Finset.sum_range_succ]
    have hlast : i - ((t + 1 : ℕ) : Fin K) + (t : Fin K) = i - 1 := by
      push_cast; abel
    have hv : i - ((t + 1 : ℕ) : Fin K) = i - 1 - (t : Fin K) := by push_cast; abel
    rw [hlast, hv]
    congr 2
    ring

theorem eFun_tele (q : Fin K → ℕ) (t : ℕ) (j : Fin K) :
    ∑ s ∈ Finset.range t, (eFun K A q (j + (s : Fin K) + 1) - eFun K A q (j + (s : Fin K))) =
      eFun K A q (j + (t : Fin K)) - eFun K A q j := by
  have := Finset.sum_range_sub (fun s : ℕ => eFun K A q (j + (s : Fin K))) t
  simp only [Nat.cast_zero, add_zero] at this
  rw [← this]
  refine Finset.sum_congr rfl fun s _ => ?_
  push_cast
  rw [add_assoc]

/-- The number of shortcut steps in the window of `t` odd-to-odd transitions from `j`. -/
def ellWin (K A : ℕ) [NeZero K] (q : Fin K → ℕ) (t : ℕ) (j : Fin K) : ℤ :=
  ∑ s ∈ Finset.range t, gapZ K A q (j + (s : Fin K))

theorem ellWin_eq (q : Fin K → ℕ) (hq0 : q 0 = 0) (t : ℕ) (j : Fin K) :
    ellWin K A q t j = eFun K A q (j + (t : Fin K)) - eFun K A q j +
      ∑ s ∈ Finset.range t, cFun K A (j + (s : Fin K)) := by
  unfold ellWin
  simp only [gapZ_eq q hq0, Finset.sum_add_distrib]
  rw [eFun_tele]

end Window

section Periodic
open Fin.NatCast
variable {K A : ℕ} [NeZero K]

theorem step_eq (q : Fin K → ℕ) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1)
    (hN : ∀ i, padicNorm 2 (y i)  = 1) {a b : Fin K} (hab : y a = y b) :
    gapZ K A q a = gapZ K A q b ∧ y (a + 1) = y (b + 1) := by
  have h1 := hy a
  have h2 := hy b
  rw [hab] at h1
  have h3 : (2 : ℚ) ^ gapZ K A q a * y (a + 1) = (2 : ℚ) ^ gapZ K A q b * y (b + 1) := by
    rw [h1, h2]
  have h4 : y (a + 1) = (2 : ℚ) ^ (gapZ K A q b - gapZ K A q a) * y (b + 1) := by
    rw [zpow_sub₀ (by norm_num)]
    have : (2 : ℚ) ^ gapZ K A q a ≠ 0 := by positivity
    field_simp
    linarith
  have h5 := unit_zpow h4 (hN _) (hN _)
  have h6 : gapZ K A q a = gapZ K A q b := by omega
  refine ⟨h6, ?_⟩
  rw [h5] at h4
  simpa using h4

theorem per_shift (q : Fin K → ℕ) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1)
    (hN : ∀ i, padicNorm 2 (y i) = 1) (h : ℕ) (j : Fin K)
    (hj : y (j + (h : Fin K)) = y j) :
    ∀ k : Fin K, y (k + (h : Fin K)) = y k := by
  have hP : ∀ t : ℕ, y (j + (t : Fin K) + (h : Fin K)) = y (j + (t : Fin K)) := by
    intro t
    induction t with
    | zero => simpa using hj
    | succ t ih =>
      have := (step_eq (A := A) q y hy hN ih).2
      have e1 : j + ((t + 1 : ℕ) : Fin K) + (h : Fin K) = j + (t : Fin K) + (h : Fin K) + 1 := by
        push_cast; abel
      have e2 : j + ((t + 1 : ℕ) : Fin K) = j + (t : Fin K) + 1 := by push_cast; abel
      rw [e1, e2]; exact this
  intro k
  have := hP (k - j).val
  rwa [Fin.cast_val_eq_self, add_sub_cancel] at this

theorem ellWin_succ (q : Fin K → ℕ) (h : ℕ) (k : Fin K) :
    ellWin K A q h (k + 1) = ellWin K A q h k + gapZ K A q (k + (h : Fin K)) -
      gapZ K A q k := by
  unfold ellWin
  have h1 := Finset.sum_range_succ (fun s : ℕ => gapZ K A q (k + (s : Fin K))) h
  have h2 := Finset.sum_range_succ' (fun s : ℕ => gapZ K A q (k + (s : Fin K))) h
  have h3 : ∑ s ∈ Finset.range h, gapZ K A q (k + 1 + (s : Fin K)) =
      ∑ s ∈ Finset.range h, gapZ K A q (k + ((s + 1 : ℕ) : Fin K)) := by
    refine Finset.sum_congr rfl fun s _ => ?_
    congr 1; push_cast; abel
  rw [h3]
  simp only [Nat.cast_zero, add_zero] at h2
  linarith

end Periodic

section Nonvanishing
open Fin.NatCast
variable {K A : ℕ} [NeZero K]

theorem ellWin_const (q : Fin K → ℕ) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1)
    (hN : ∀ i, padicNorm 2 (y i) = 1) (h : ℕ) (j : Fin K)
    (hj : y (j + (h : Fin K)) = y j) (k : Fin K) :
    ellWin K A q h k = ellWin K A q h j := by
  have hper := per_shift (A := A) q y hy hN h j hj
  have hgap : ∀ k : Fin K, gapZ K A q (k + (h : Fin K)) = gapZ K A q k :=
    fun k => (step_eq (A := A) q y hy hN (hper k)).1
  have hP : ∀ t : ℕ, ellWin K A q h (j + (t : Fin K)) = ellWin K A q h j := by
    intro t
    induction t with
    | zero => simp
    | succ t ih =>
      have e : j + ((t + 1 : ℕ) : Fin K) = j + (t : Fin K) + 1 := by push_cast; abel
      rw [e, ellWin_succ, hgap, ih]; ring
  have := hP (k - j).val
  rwa [Fin.cast_val_eq_self, add_sub_cancel] at this

theorem ellWin_total (q : Fin K → ℕ) (hq0 : q 0 = 0) (h : ℕ) :
    ∑ k : Fin K, ellWin K A q h k = (h : ℤ) * A := by
  unfold ellWin
  rw [Finset.sum_comm]
  have : ∀ s ∈ Finset.range h, ∑ k : Fin K, gapZ K A q (k + (s : Fin K)) = (A : ℤ) := by
    intro s _
    exact (Equiv.sum_comp (Equiv.addRight (s : Fin K)) (gapZ K A q)).trans (sum_gapZ q hq0)
  rw [Finset.sum_congr rfl this]
  simp

theorem winding (q : Fin K → ℕ) (hq0 : q 0 = 0) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1)
    (hN : ∀ i, padicNorm 2 (y i) = 1) (h : ℕ) (j : Fin K)
    (hj : y (j + (h : Fin K)) = y j) :
    (K : ℤ) * ellWin K A q h j = (h : ℤ) * A := by
  have := ellWin_total (A := A) q hq0 h
  rw [Finset.sum_congr rfl fun k _ => ellWin_const q y hy hN h j hj k] at this
  simpa using this

end Nonvanishing

section Final
open Fin.NatCast
variable {K A : ℕ} [NeZero K]

theorem sVec_ne_zero (hKA : K < A) (q : Fin K → ℕ) (hq0 : q 0 = 0) (hq : StrictMono q)
    (hA : ∀ i, q i < A) (y : Fin K → ℚ)
    (hy : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1)
    (h : ℕ) (u : ℤ) (hg : (A : ℤ) * h - K * u = (Nat.gcd A K : ℤ))
    {M : (Fin K → ℚ) → (Fin K → ℚ)}
    (hM : ∀ w : Fin K → ℚ, M ((Uop K A)^[h] w) = (2 : ℚ) ^ u • w)
    (S : ℚ) (hS : S ≠ 0) (i : Fin K) :
    sVec K S M (fun i => aVec K A q i * y i) i ≠ 0 := by
  have hN : ∀ i, padicNorm 2 (y i) = 1 :=
    norm_one y (gapZ K A q) (gapZ_pos q hq hA) hy
  intro hz
  simp only [sVec] at hz
  have hv : aVec K A q i * y i = M (fun i => aVec K A q i * y i) i := by
    have : 2 * S ≠ 0 := mul_ne_zero two_ne_zero hS
    have := (mul_eq_zero.1 hz).resolve_left this
    linarith
  rw [M_eq hM, Pi.smul_apply, smul_eq_mul, Viter_formula] at hv
  set j : Fin K := i - (h : Fin K) with hjdef
  have hji : j + (h : Fin K) = i := by rw [hjdef]; abel
  have hell := ellWin_eq (A := A) q hq0 h j
  rw [hji] at hell
  have hE : (2 : ℚ) ^ eFun K A q i * y i = 2 ^ u * (2 ^ (-∑ s ∈ Finset.range h,
      cFun K A (j + (s : Fin K))) * ((2 : ℚ) ^ eFun K A q j * y j)) := by
    simpa [aVec, eFun, hjdef] using hv
  have hy2 : y i = (2 : ℚ) ^ (u - ellWin K A q h j) * y j := by
    have hexp : u - ellWin K A q h j = u + (-∑ s ∈ Finset.range h, cFun K A (j + (s : Fin K)))
        + eFun K A q j - eFun K A q i := by
      rw [hell]; ring
    rw [hexp, zpow_sub₀ (by norm_num), zpow_add₀ (by norm_num), zpow_add₀ (by norm_num)]
    have : (2 : ℚ) ^ eFun K A q i ≠ 0 := by positivity
    field_simp
    linear_combination hE
  have h0 := unit_zpow hy2 (hN _) (hN _)
  rw [h0, zpow_zero, one_mul] at hy2
  have hj : y (j + (h : Fin K)) = y j := by rw [hji]; exact hy2
  have hw := winding (A := A) q hq0 y hy hN h j hj
  have hu : u = ellWin K A q h j := by omega
  have hgpos : 0 < (Nat.gcd A K : ℤ) := by
    exact_mod_cast Nat.gcd_pos_of_pos_left K (by
      have := Nat.pos_of_ne_zero (NeZero.ne K); omega)
  rw [hu] at hg
  nlinarith

end Final

theorem Uop_a (K A : ℕ) [NeZero K] (q : Fin K → ℕ) (hq0 : q 0 = 0) (y : Fin K → ℚ)
    (cyc : ∀ i : Fin K, (2 : ℚ) ^ gapZ K A q i * y (i + 1) = 3 * y i + 1) (i : Fin K) :
    Uop K A (fun i => aVec K A q i * y i) i = 3 * (aVec K A q i * y i) + aVec K A q i := by
  have ha : aVec K A q (i + 1) =
      (2 : ℚ) ^ ((qExt K A q (i.val + 1) : ℤ) - (Cw K A (i.val + 1) : ℤ)) := by
    have := eFun_succ (A := A) q hq0 i
    unfold eFun at this
    exact congrArg (fun e => (2 : ℚ) ^ e) this
  have hai : aVec K A q i = (2 : ℚ) ^ ((q i : ℤ) - (Cw K A i.val : ℤ)) := rfl
  have hrhs : 3 * (aVec K A q i * y i) + aVec K A q i =
      aVec K A q i * ((2 : ℚ) ^ gapZ K A q i * y (i + 1)) := by
    rw [cyc i]; ring
  rw [hrhs]
  simp only [Uop, ha, hai]
  rw [← mul_assoc, ← mul_assoc, ← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
  congr 2
  unfold gapZ
  ring

theorem claim : statement := by
  intro K _ A hK hKA q hq0 hq hA y hy h u h1 hhK hg M hM m S hm hS
  have cyc := cyc_zpow q hq hA y hy
  have hSne : S ≠ 0 := by rw [hS]; positivity
  have hA1 : 1 ≤ A := by omega
  have hrec := sVec_rec hM S (fun i => aVec K A q i * y i) (aVec K A q)
    (Uop_a K A q hq0 y cyc)
  have hid := head_identity hA1 _ _ hrec
  refine ⟨hid.1, fun j => ⟨hid.2 j, ?_⟩⟩
  rw [hid.2 j]
  exact mul_ne_zero (by positivity) (sVec_ne_zero hKA q hq0 hq hA y cyc h u hg hM S hSne _)

end Collatz.L1090
