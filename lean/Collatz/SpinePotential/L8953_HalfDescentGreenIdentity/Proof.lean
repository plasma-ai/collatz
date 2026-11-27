/-
Collatz/SpinePotential/L8953_HalfDescentGreenIdentity/Proof.lean -- proof of
claim L8953.

Wiki claim: wiki/theory/spine_potential/L8953_half_descent_green_identity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Dynamics: the odd-step count is a cocycle, `3^(o_t(n)) n <= 2^t T^t(n)`
  (positive affine carry), and a completed half descent ends on an even
  step, so `2 D(n) <= n < 4 D(n)`, `lambda_sigma(n)(n) <= D(n)/n <= 1/2`
  and `q(n) <= 2^(-s)` (`D_bounds`, `lam_sigma_le`, `q_le`).
* The source: `sum_(k <= N) 2^(v_3 k) <= 2N` by the recursion over blocks of
  three (`sum_wv_le`), hence dyadic block masses `4 M^(-s)` and the complete
  source tail and moments by geometric dyadic summation (`block_v`,
  `dyadic_sum`, `source_tail`, `source_moment`).
* The transfer: the real operator `Q` on l1 is contracting with norm exactly
  `2^(-s)` (`Q_norm`, the atom `delta_2` for the lower bound), and the
  `ℝ≥0∞` operator `QE` has the adjoint `Phi` (`QE_pair`), through which the
  mass, tail and moment contractions pass (`QE_mass_le`, `TlE_QE_le`,
  `MomE_QE_le`).
* The resolvent `∑_j Q^j v` is built in `ℝ≥0∞` (`BE`), shown finite and a
  solution of `b = v + Qb` (`BE_eq`), transported to the real resolvent
  (`resolvent_ofReal`, `resolvent_eq`); uniqueness is the contraction
  (`unique_solution`); the tail and moment bounds sum the iterated
  contractions (`tail_bound`, `moment_bound`).
* The Green identity: the renewal step `F_s = g + Phi F_s` (`FE_split`),
  iterated with the vanishing `Phi^j` below size `2^j` (`FT_iter`,
  `Phi_iter_vanish`), and dualised through `QE^j` (`Phi_iter_pair`).
-/
import Collatz.SpinePotential.L8953_HalfDescentGreenIdentity.Statement

open scoped ENNReal

namespace Collatz.L8953


/-! ### The odd-step count and the cocycle -/

lemma oddCount_eq_sum (t n : ℕ) :
    oddCount t n = ∑ i ∈ Finset.range t, collatzT^[i] n % 2 := by
  unfold oddCount
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  have := Nat.mod_lt (collatzT^[i] n) (show 0 < 2 by norm_num)
  split_ifs with h <;> omega

lemma oddCount_succ (t n : ℕ) :
    oddCount (t + 1) n = oddCount t n + collatzT^[t] n % 2 := by
  rw [oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_succ]

lemma oddCount_add (a b n : ℕ) :
    oddCount (a + b) n = oddCount a n + oddCount b (collatzT^[a] n) := by
  rw [oddCount_eq_sum, oddCount_eq_sum, oddCount_eq_sum, Finset.sum_range_add]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [add_comm a i, Function.iterate_add_apply]

lemma lam_add (a b n : ℕ) : lam (a + b) n = lam a n * lam b (collatzT^[a] n) := by
  unfold lam
  rw [oddCount_add, pow_add, pow_add]
  field_simp

lemma lam_pos (t n : ℕ) : 0 < lam t n := by
  unfold lam; positivity

lemma lam_zero (n : ℕ) : lam 0 n = 1 := by
  simp [lam, oddCount]

/-- Positive affine carry: `3^(o_t(n)) * n <= 2^t * T^t(n)`. -/
lemma three_pow_mul_le (t n : ℕ) : 3 ^ oddCount t n * n ≤ 2 ^ t * collatzT^[t] n := by
  induction t with
  | zero => simp [oddCount]
  | succ t ih =>
    rw [oddCount_succ, Function.iterate_succ_apply']
    set x := collatzT^[t] n with hx
    by_cases hp : x % 2 = 0
    · rw [collatzT_of_even hp, hp, add_zero, pow_succ]
      have : 2 * (x / 2) = x := by omega
      calc 3 ^ oddCount t n * n ≤ 2 ^ t * x := ih
        _ = 2 ^ t * 2 * (x / 2) := by rw [mul_assoc, this]
    · have hp1 : x % 2 = 1 := by omega
      rw [collatzT_of_odd hp1, hp1, pow_succ, pow_succ]
      have h2 : 2 * ((3 * x + 1) / 2) = 3 * x + 1 := by omega
      calc 3 ^ oddCount t n * 3 * n = 3 * (3 ^ oddCount t n * n) := by ring
        _ ≤ 3 * (2 ^ t * x) := Nat.mul_le_mul_left _ ih
        _ ≤ 2 ^ t * (3 * x + 1) := by nlinarith [Nat.one_le_two_pow (n := t)]
        _ = 2 ^ t * 2 * ((3 * x + 1) / 2) := by rw [mul_assoc, h2]

/-! ### The half-descent time -/

lemma sigma_eq_top_iff (n : ℕ) :
    sigma n = ⊤ ↔ ¬ ∃ t : ℕ, 1 ≤ t ∧ 2 * collatzT^[t] n ≤ n := by
  constructor
  · intro h ⟨t, ht1, ht2⟩
    have : sigma n ≤ (t : ℕ∞) := iInf₂_le t ⟨ht1, ht2⟩
    rw [h] at this
    exact absurd this (by simp)
  · intro h
    unfold sigma
    have : {t : ℕ | 1 ≤ t ∧ 2 * collatzT^[t] n ≤ n} = ∅ :=
      Set.eq_empty_iff_forall_notMem.2 fun t ht => h ⟨t, ht⟩
    simp [this]

lemma sigma_spec {n : ℕ} (h : sigma n ≠ ⊤) :
    1 ≤ (sigma n).toNat ∧ 2 * collatzT^[(sigma n).toNat] n ≤ n ∧
      ∀ t : ℕ, 1 ≤ t → t < (sigma n).toNat → n < 2 * collatzT^[t] n := by
  have hex : ∃ t : ℕ, 1 ≤ t ∧ 2 * collatzT^[t] n ≤ n := by
    by_contra hc; exact h ((sigma_eq_top_iff n).2 hc)
  classical
  have hk : sigma n = (Nat.find hex : ℕ∞) := by
    apply le_antisymm
    · exact iInf₂_le (Nat.find hex) (Nat.find_spec hex)
    · refine le_iInf₂ fun t ht => ?_
      exact_mod_cast Nat.find_min' hex ht
  have hk' : (sigma n).toNat = Nat.find hex := by rw [hk]; rfl
  rw [hk']
  refine ⟨(Nat.find_spec hex).1, (Nat.find_spec hex).2, fun t ht1 htk => ?_⟩
  have := Nat.find_min hex htk
  by_contra hc
  exact this ⟨ht1, by omega⟩

lemma lt_sigma_iff {n : ℕ} (h : sigma n ≠ ⊤) (t : ℕ) :
    (t : ℕ∞) < sigma n ↔ t < (sigma n).toNat := by
  obtain ⟨k, hk⟩ := ENat.ne_top_iff_exists.1 h
  rw [← hk]; simp

lemma sigma_toNat_eq {n : ℕ} (h : sigma n ≠ ⊤) : ((sigma n).toNat : ℕ∞) = sigma n :=
  ENat.natCast_toNat h

/-- A completed descent satisfies `2 D(n) <= n < 4 D(n)` and its step is even. -/
lemma D_bounds {n : ℕ} (hn : 1 ≤ n) (h : sigma n ≠ ⊤) : 2 * D n ≤ n ∧ n < 4 * D n := by
  obtain ⟨h1, h2, h3⟩ := sigma_spec h
  set k := (sigma n).toNat with hk
  obtain ⟨j, hj⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hD : D n = collatzT (collatzT^[j] n) := by
    unfold D; rw [← hk, hj, Function.iterate_succ_apply']
  have hnx : n < 2 * collatzT^[j] n := by
    rcases Nat.eq_zero_or_pos j with h0 | h0
    · simp [h0]; omega
    · exact h3 j h0 (by omega)
  have hle : 2 * D n ≤ n := by rw [hD]; rw [hj, Function.iterate_succ_apply'] at h2; exact h2
  refine ⟨hle, ?_⟩
  set x := collatzT^[j] n
  by_cases hp : x % 2 = 0
  · rw [hD, collatzT_of_even hp]; omega
  · have hp1 : x % 2 = 1 := by omega
    rw [hD, collatzT_of_odd hp1] at hle
    omega

lemma D_pos {n : ℕ} (hn : 1 ≤ n) (h : sigma n ≠ ⊤) : 1 ≤ D n := by
  have := (D_bounds hn h).2; omega

lemma lam_sigma_le {n : ℕ} (hn : 1 ≤ n) :
    lam (sigma n).toNat n ≤ (D n : ℝ) / n := by
  have h1 := three_pow_mul_le (sigma n).toNat n
  have h1' : (3 : ℝ) ^ oddCount (sigma n).toNat n * n ≤ 2 ^ (sigma n).toNat * D n := by
    exact_mod_cast h1
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  unfold lam
  rw [div_le_div_iff₀ (by positivity) hn']
  rw [mul_comm ((D n : ℝ))]; exact h1'

lemma completedDescent_proof : completedDescent := by
  intro n hn h
  obtain ⟨h1, h2⟩ := D_bounds hn h
  refine ⟨h1, h2, lam_sigma_le hn, ?_⟩
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [div_le_div_iff₀ hn' (by norm_num)]
  have : (2 : ℝ) * D n ≤ n := by exact_mod_cast h1
  linarith


/-! ### The source `v`: divisor sums and dyadic blocks -/

/-- `2^(v_3(k+1))`, the numerator of `v k`. -/
def wv (k : ℕ) : ℕ := 2 ^ padicValNat 3 (k + 1)

lemma wv_three_mul_add_zero (N : ℕ) : wv (3 * N) = 1 := by
  unfold wv
  have : padicValNat 3 (3 * N + 1) = 0 :=
    padicValNat.eq_zero_of_not_dvd (by omega)
  simp [this]

lemma wv_three_mul_add_one (N : ℕ) : wv (3 * N + 1) = 1 := by
  unfold wv
  have : padicValNat 3 (3 * N + 1 + 1) = 0 :=
    padicValNat.eq_zero_of_not_dvd (by omega)
  simp [this]

lemma wv_three_mul_add_two (N : ℕ) : wv (3 * N + 2) = 2 * wv N := by
  unfold wv
  have h3 : 3 * N + 2 + 1 = 3 * (N + 1) := by ring
  have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
  rw [h3, padicValNat.mul (by norm_num) (by omega), padicValNat_self, pow_add]
  ring

lemma sum_wv_three_mul (N : ℕ) :
    ∑ k ∈ Finset.range (3 * N), wv k = 2 * N + 2 * ∑ k ∈ Finset.range N, wv k := by
  induction N with
  | zero => simp
  | succ N ih =>
    have : 3 * (N + 1) = 3 * N + 1 + 1 + 1 := by ring
    rw [this, Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, wv_three_mul_add_zero, wv_three_mul_add_one,
      wv_three_mul_add_two]
    ring

lemma sum_wv_le (N : ℕ) : ∑ k ∈ Finset.range N, wv k ≤ 2 * N := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    rcases Nat.eq_zero_or_pos N with h0 | hpos
    · simp [h0]
    obtain ⟨q, r, hr, hN⟩ : ∃ q r, r < 3 ∧ N = 3 * q + r :=
      ⟨N / 3, N % 3, Nat.mod_lt _ (by norm_num), by omega⟩
    have hq : q < N := by omega
    have hqq := ih q hq
    have h3 := sum_wv_three_mul q
    interval_cases r
    · simp only [add_zero] at hN
      rw [hN, h3]; omega
    · rw [hN, Finset.sum_range_succ, h3, wv_three_mul_add_zero]; omega
    · rw [hN, Finset.sum_range_succ, Finset.sum_range_succ, h3, wv_three_mul_add_zero,
        wv_three_mul_add_one]; omega

lemma v_eq_of_pos {m : ℕ} (hm : 1 ≤ m) : v m = (wv m : ℝ) / ((m : ℝ) + 1) ^ alphaExp := by
  unfold v wv; simp [hm]

lemma v_nonneg (m : ℕ) : 0 ≤ v m := by
  unfold v
  split_ifs
  · positivity
  · exact le_rfl

lemma v_zero : v 0 = 0 := by simp [v]

lemma alpha_eq : alphaExp = 1 + sExp := by unfold alphaExp sExp; norm_num

lemma sExp_pos : 0 < sExp := by unfold sExp; norm_num

/-- Mass of `m^θ v m` on a dyadic block `[M, 2M)`. -/
lemma block_v (θ : ℝ) (hθ : 0 ≤ θ) (M : ℕ) (hM : 1 ≤ M) :
    ∑ m ∈ Finset.Ico M (2 * M), (m : ℝ) ^ θ * v m ≤ 4 * 2 ^ θ * (M : ℝ) ^ (θ - sExp) := by
  have hM' : (0 : ℝ) < M := by exact_mod_cast hM
  have hK : 0 < (M : ℝ) ^ sExp := Real.rpow_pos_of_pos hM' _
  have hα : (M : ℝ) ^ alphaExp = M * (M : ℝ) ^ sExp := by
    rw [alpha_eq, Real.rpow_add hM', Real.rpow_one]
  have hterm : ∀ m ∈ Finset.Ico M (2 * M),
      (m : ℝ) ^ θ * v m ≤ (2 * (M : ℝ)) ^ θ * (wv m : ℝ) / ((M : ℝ) * (M : ℝ) ^ sExp) := by
    intro m hm
    rw [Finset.mem_Ico] at hm
    have hm1 : 1 ≤ m := by omega
    rw [v_eq_of_pos hm1, ← hα]
    have h1 : (m : ℝ) ^ θ ≤ (2 * (M : ℝ)) ^ θ := by
      apply Real.rpow_le_rpow (by positivity) _ hθ
      have : (m : ℝ) ≤ 2 * M := by exact_mod_cast hm.2.le
      exact this
    have h2 : (M : ℝ) ^ alphaExp ≤ ((m : ℝ) + 1) ^ alphaExp := by
      apply Real.rpow_le_rpow hM'.le _ (by unfold alphaExp; norm_num)
      have : (M : ℝ) ≤ m := by exact_mod_cast hm.1
      linarith
    have hw : (0 : ℝ) ≤ wv m := by positivity
    rw [mul_div_assoc ((2 * (M : ℝ)) ^ θ)]
    apply mul_le_mul h1 _ (by positivity) (by positivity)
    exact div_le_div_of_nonneg_left hw (by positivity) h2
  calc ∑ m ∈ Finset.Ico M (2 * M), (m : ℝ) ^ θ * v m
      ≤ ∑ m ∈ Finset.Ico M (2 * M),
          (2 * (M : ℝ)) ^ θ * (wv m : ℝ) / ((M : ℝ) * (M : ℝ) ^ sExp) :=
        Finset.sum_le_sum hterm
    _ = (2 * (M : ℝ)) ^ θ / ((M : ℝ) * (M : ℝ) ^ sExp) *
          ∑ m ∈ Finset.Ico M (2 * M), (wv m : ℝ) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun m _ => ?_
        ring
    _ ≤ (2 * (M : ℝ)) ^ θ / ((M : ℝ) * (M : ℝ) ^ sExp) * (4 * M) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        have h1 : ∑ m ∈ Finset.Ico M (2 * M), (wv m : ℝ) ≤ ∑ m ∈ Finset.range (2 * M), (wv m : ℝ) :=
          Finset.sum_le_sum_of_subset_of_nonneg
            (fun m hm => by rw [Finset.mem_Ico] at hm; rw [Finset.mem_range]; exact hm.2)
            (fun _ _ _ => by positivity)
        have h2 : ∑ m ∈ Finset.range (2 * M), (wv m : ℝ) ≤ 4 * M := by
          have := sum_wv_le (2 * M)
          have : ((∑ k ∈ Finset.range (2 * M), wv k : ℕ) : ℝ) ≤ ((2 * (2 * M) : ℕ) : ℝ) := by
            exact_mod_cast this
          push_cast at this
          linarith
        linarith
    _ = 4 * 2 ^ θ * (M : ℝ) ^ (θ - sExp) := by
        rw [Real.rpow_sub hM', Real.mul_rpow (by norm_num) hM'.le]
        field_simp


/-! ### Dyadic summation, the source tail and the source moments -/

lemma dyadic_sum (h : ℕ → ℝ) (hnn : ∀ m, 0 ≤ h m) (r : ℕ) (hr : 1 ≤ r) (c ρ : ℝ)
    (hc : 0 ≤ c) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hb : ∀ i : ℕ, ∑ m ∈ Finset.Ico (2 ^ i * r) (2 ^ (i + 1) * r), h m ≤ c * ρ ^ i) :
    Summable (fun m : ℕ => if r ≤ m then h m else 0) ∧
      ∑' m : ℕ, (if r ≤ m then h m else 0) ≤ c / (1 - ρ) := by
  set f : ℕ → ℝ := fun m => if r ≤ m then h m else 0 with hf
  have hf0 : ∀ m, 0 ≤ f m := fun m => by
    simp only [hf]; split_ifs
    · exact hnn m
    · exact le_rfl
  have h1ρ : 0 < 1 - ρ := by linarith
  have hpart : ∀ N : ℕ, ∑ m ∈ Finset.range (2 ^ N * r), f m ≤ c * (1 - ρ ^ N) / (1 - ρ) := by
    intro N
    induction N with
    | zero =>
      simp only [pow_zero, one_mul, sub_self, mul_zero, zero_div]
      apply le_of_eq
      apply Finset.sum_eq_zero
      intro m hm
      rw [Finset.mem_range] at hm
      simp [hf, not_le.2 hm]
    | succ N ih =>
      have hle : 2 ^ N * r ≤ 2 ^ (N + 1) * r :=
        Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
      rw [← Finset.sum_range_add_sum_Ico f hle]
      have hblock : ∑ m ∈ Finset.Ico (2 ^ N * r) (2 ^ (N + 1) * r), f m =
          ∑ m ∈ Finset.Ico (2 ^ N * r) (2 ^ (N + 1) * r), h m := by
        refine Finset.sum_congr rfl fun m hm => ?_
        rw [Finset.mem_Ico] at hm
        have : r ≤ m := le_trans (Nat.le_mul_of_pos_left r (Nat.two_pow_pos N)) hm.1
        simp [hf, this]
      rw [hblock]
      calc _ ≤ c * (1 - ρ ^ N) / (1 - ρ) + c * ρ ^ N := add_le_add ih (hb N)
        _ = c * (1 - ρ ^ (N + 1)) / (1 - ρ) := by field_simp; ring
  have hbound : ∀ n, ∑ m ∈ Finset.range n, f m ≤ c / (1 - ρ) := by
    intro n
    have hn : n ≤ 2 ^ n * r :=
      le_trans Nat.lt_two_pow_self.le (Nat.le_mul_of_pos_right _ hr)
    calc ∑ m ∈ Finset.range n, f m ≤ ∑ m ∈ Finset.range (2 ^ n * r), f m :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hn) (fun _ _ _ => hf0 _)
      _ ≤ c * (1 - ρ ^ n) / (1 - ρ) := hpart n
      _ ≤ c / (1 - ρ) := by
          apply div_le_div_of_nonneg_right _ h1ρ.le
          nlinarith [pow_nonneg hρ0 n]
  exact ⟨summable_of_sum_range_le hf0 hbound, Real.tsum_le_of_sum_range_le hf0 hbound⟩

lemma two_pow_rpow (i : ℕ) (x : ℝ) : (((2 : ℝ) ^ i) ^ x) = ((2 : ℝ) ^ x) ^ i := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num),
    Real.rpow_natCast]

lemma two_rpow_neg_lt_one : (2 : ℝ) ^ (-sExp) < 1 :=
  Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (neg_neg_of_pos sExp_pos)

lemma two_rpow_pos (x : ℝ) : 0 < (2 : ℝ) ^ x := Real.rpow_pos_of_pos (by norm_num) x

/-- The complete source tail: `V(R) <= C_0 R^(-s)`. -/
lemma source_tail (R : ℝ) (hR : 1 ≤ R) :
    Summable (fun m : ℕ => if R ≤ (m : ℝ) then v m else 0) ∧
      ∑' m : ℕ, (if R ≤ (m : ℝ) then v m else 0) ≤
        4 / (1 - (2 : ℝ) ^ (-sExp)) * R ^ (-sExp) := by
  set r : ℕ := ⌈R⌉₊ with hr
  have hr1 : 1 ≤ r := by
    rw [hr]; exact Nat.one_le_iff_ne_zero.2 (by simp; linarith)
  have hRr : R ≤ (r : ℝ) := Nat.le_ceil R
  have hfun : (fun m : ℕ => if R ≤ (m : ℝ) then v m else 0) =
      fun m : ℕ => if r ≤ m then v m else 0 := by
    funext m
    have : R ≤ (m : ℝ) ↔ r ≤ m := (Nat.ceil_le).symm
    simp only [this]
  rw [hfun]
  have hr' : (0 : ℝ) < r := by exact_mod_cast hr1
  have hρ1 := two_rpow_neg_lt_one
  have hρ0 : (0 : ℝ) ≤ (2 : ℝ) ^ (-sExp) := (two_rpow_pos _).le
  obtain ⟨hs, ht⟩ := dyadic_sum v v_nonneg r hr1 (4 * (r : ℝ) ^ (-sExp)) ((2 : ℝ) ^ (-sExp))
    (by positivity) hρ0 hρ1 (by
      intro i
      have hM : 1 ≤ 2 ^ i * r := Nat.one_le_iff_ne_zero.2 (by positivity)
      have := block_v 0 le_rfl (2 ^ i * r) hM
      have e : 2 * (2 ^ i * r) = 2 ^ (i + 1) * r := by ring
      rw [e] at this
      simp only [Real.rpow_zero, one_mul, zero_sub] at this
      refine this.trans (le_of_eq ?_)
      push_cast
      rw [Real.mul_rpow (by positivity) hr'.le, two_pow_rpow]
      ring)
  refine ⟨hs, ht.trans ?_⟩
  have h1ρ : 0 < 1 - (2 : ℝ) ^ (-sExp) := by linarith
  have e : 4 * (r : ℝ) ^ (-sExp) / (1 - (2 : ℝ) ^ (-sExp)) =
      4 / (1 - (2 : ℝ) ^ (-sExp)) * (r : ℝ) ^ (-sExp) := by ring
  rw [e]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  exact Real.rpow_le_rpow_of_nonpos (by linarith) hRr (by linarith [sExp_pos])

/-- The source moments: `n^θ v n` is summable for `0 <= θ < 1/4`. -/
lemma source_moment (θ : ℝ) (hθ : 0 ≤ θ) (hθs : θ < sExp) :
    Summable (fun m : ℕ => (m : ℝ) ^ θ * v m) := by
  have hρ1 : (2 : ℝ) ^ (θ - sExp) < 1 :=
    Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith)
  have hnn : ∀ m : ℕ, 0 ≤ (m : ℝ) ^ θ * v m := fun m => mul_nonneg (by positivity) (v_nonneg m)
  obtain ⟨hs, -⟩ := dyadic_sum (fun m : ℕ => (m : ℝ) ^ θ * v m) hnn 1 le_rfl
    (4 * 2 ^ θ) ((2 : ℝ) ^ (θ - sExp)) (by positivity) (two_rpow_pos _).le hρ1 (by
      intro i
      have hM : 1 ≤ 2 ^ i * 1 := Nat.one_le_iff_ne_zero.2 (by positivity)
      have := block_v θ hθ (2 ^ i * 1) hM
      have e : 2 * (2 ^ i * 1) = 2 ^ (i + 1) * 1 := by ring
      rw [e] at this
      refine this.trans (le_of_eq ?_)
      push_cast
      rw [mul_one, two_pow_rpow])
  have hfun : (fun m : ℕ => if 1 ≤ m then (m : ℝ) ^ θ * v m else 0) =
      fun m : ℕ => (m : ℝ) ^ θ * v m := by
    funext m
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · simp [h0, v_zero]
    · have h1 : 1 ≤ m := h0
      simp [h1]
  rwa [hfun] at hs


/-! ### The nonnegative transfer operator -/

lemma q_nonneg (n : ℕ) : 0 ≤ q n := by
  unfold q; exact Real.rpow_nonneg (lam_pos _ _).le _

lemma q_le {n : ℕ} (hn : 1 ≤ n) (h : sigma n ≠ ⊤) : q n ≤ (2 : ℝ) ^ (-sExp) := by
  have h1 : lam (sigma n).toNat n ≤ 1 / 2 := by
    refine (lam_sigma_le hn).trans ?_
    have hn' : (0 : ℝ) < n := by exact_mod_cast hn
    rw [div_le_div_iff₀ hn' (by norm_num)]
    have : (2 : ℝ) * D n ≤ n := by exact_mod_cast (D_bounds hn h).1
    linarith
  unfold q
  calc lam (sigma n).toNat n ^ sExp ≤ (1 / 2 : ℝ) ^ sExp :=
        Real.rpow_le_rpow (lam_pos _ _).le h1 sExp_pos.le
    _ = (2 : ℝ) ^ (-sExp) := by
        rw [one_div, Real.inv_rpow (by norm_num), Real.rpow_neg (by norm_num)]

lemma two_rpow_neg_le_one : (2 : ℝ) ^ (-sExp) ≤ 1 := two_rpow_neg_lt_one.le

/-- The `ℝ≥0∞`-valued transfer operator. -/
noncomputable def QE (A : ℕ → ℝ≥0∞) (y : ℕ) : ℝ≥0∞ :=
  ∑' n : ℕ, if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then A n * ENNReal.ofReal (q n) else 0

/-- The adjoint: `Phi ψ n = [n completes] q(n) ψ(D n)`. -/
noncomputable def Phi (ψ : ℕ → ℝ≥0∞) (n : ℕ) : ℝ≥0∞ :=
  if 1 ≤ n ∧ sigma n ≠ ⊤ then ENNReal.ofReal (q n) * ψ (D n) else 0

lemma tsum_fiber (c : Prop) [Decidable c] (X : ℝ≥0∞) (d : ℕ) (ψ : ℕ → ℝ≥0∞) :
    ∑' y : ℕ, (if c ∧ d = y then X else 0) * ψ y = if c then X * ψ d else 0 := by
  by_cases hc : c
  · simp only [hc, true_and, ite_true]
    have : ∀ y : ℕ, (if d = y then X else 0) * ψ y = if y = d then X * ψ y else 0 := by
      intro y
      by_cases h : y = d
      · subst h; simp
      · have : d ≠ y := fun e => h e.symm
        simp [h, this]
    simp_rw [this]
    exact tsum_ite_eq d (fun y => X * ψ y)
  · simp [hc]

/-- Pairing: `⟨QE A, ψ⟩ = ⟨A, Phi ψ⟩`. -/
lemma QE_pair (A ψ : ℕ → ℝ≥0∞) : ∑' y : ℕ, QE A y * ψ y = ∑' n : ℕ, A n * Phi ψ n := by
  unfold QE
  simp_rw [← ENNReal.tsum_mul_right]
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun n => ?_
  have := tsum_fiber (1 ≤ n ∧ sigma n ≠ ⊤) (A n * ENNReal.ofReal (q n)) (D n) ψ
  simp only [and_assoc] at this ⊢
  rw [this]
  unfold Phi
  by_cases hc : 1 ≤ n ∧ sigma n ≠ ⊤
  · have h1 := hc.1
    have h2 := hc.2
    simp [h1, h2, mul_assoc]
  · simp [hc]

lemma Phi_one_le (n : ℕ) : Phi (fun _ => 1) n ≤ ENNReal.ofReal ((2 : ℝ) ^ (-sExp)) := by
  unfold Phi
  split_ifs with h
  · rw [mul_one]; exact ENNReal.ofReal_le_ofReal (q_le h.1 h.2)
  · exact bot_le

/-- Mass bound: `∑ QE A <= 2^(-s) ∑ A`. -/
lemma QE_mass_le (A : ℕ → ℝ≥0∞) :
    ∑' y : ℕ, QE A y ≤ ENNReal.ofReal ((2 : ℝ) ^ (-sExp)) * ∑' n : ℕ, A n := by
  have := QE_pair A (fun _ => 1)
  simp only [mul_one] at this
  rw [this, ← ENNReal.tsum_mul_left]
  refine ENNReal.tsum_le_tsum fun n => ?_
  rw [mul_comm]
  exact mul_le_mul' (Phi_one_le n) le_rfl


/-! ### The real transfer operator on l1 -/

lemma Q_summand_bound (a : ℕ → ℝ) (y n : ℕ) :
    |(if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then a n * q n else 0)| ≤ |a n| := by
  split_ifs with h
  · rw [abs_mul, abs_of_nonneg (q_nonneg n)]
    have := q_le h.1 h.2.1
    calc |a n| * q n ≤ |a n| * 1 :=
          mul_le_mul_of_nonneg_left (this.trans two_rpow_neg_le_one) (abs_nonneg _)
      _ = |a n| := mul_one _
  · simp

lemma Q_summand_summable (a : ℕ → ℝ) (ha : Summable a) (y : ℕ) :
    Summable fun n : ℕ => if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then a n * q n else 0 :=
  Summable.of_norm_bounded ha.abs fun n => by
    rw [Real.norm_eq_abs]; exact Q_summand_bound a y n

lemma Q_abs_le (a : ℕ → ℝ) (ha : Summable a) (y : ℕ) :
    |Q a y| ≤ Q (fun n => |a n|) y := by
  unfold Q
  have hs := Q_summand_summable a ha y
  have h1 : |∑' n : ℕ, if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then a n * q n else 0| ≤
      ∑' n : ℕ, |if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then a n * q n else 0| := by
    have := norm_tsum_le_tsum_norm hs.norm
    simpa [Real.norm_eq_abs] using this
  refine h1.trans (le_of_eq (tsum_congr fun n => ?_))
  split_ifs
  · rw [abs_mul, abs_of_nonneg (q_nonneg n)]
  · simp

lemma Q_nonneg {a : ℕ → ℝ} (ha : ∀ n, 0 ≤ a n) (y : ℕ) : 0 ≤ Q a y := by
  unfold Q
  refine tsum_nonneg fun n => ?_
  split_ifs
  · exact mul_nonneg (ha n) (q_nonneg n)
  · exact le_rfl

lemma Q_bridge {a : ℕ → ℝ} (ha0 : ∀ n, 0 ≤ a n) (ha : Summable a) (y : ℕ) :
    ENNReal.ofReal (Q a y) = QE (fun n => ENNReal.ofReal (a n)) y := by
  unfold Q QE
  rw [ENNReal.ofReal_tsum_of_nonneg (fun n => by
    split_ifs
    · exact mul_nonneg (ha0 n) (q_nonneg n)
    · exact le_rfl) (Q_summand_summable a ha y)]
  refine tsum_congr fun n => ?_
  split_ifs
  · rw [ENNReal.ofReal_mul (ha0 n)]
  · simp

lemma summable_of_tsum_ofReal_ne_top {f : ℕ → ℝ} (hf : ∀ j, 0 ≤ f j)
    (h : ∑' j, ENNReal.ofReal (f j) ≠ ⊤) :
    Summable f ∧ ENNReal.ofReal (∑' j, f j) = ∑' j, ENNReal.ofReal (f j) := by
  have hs : Summable f := by
    have := ENNReal.summable_toReal h
    refine this.congr fun j => ?_
    exact ENNReal.toReal_ofReal (hf j)
  exact ⟨hs, ENNReal.ofReal_tsum_of_nonneg hf hs⟩

lemma tsum_ofReal_le {f : ℕ → ℝ} (hf : ∀ j, 0 ≤ f j) {C : ℝ} (hC : 0 ≤ C)
    (h : ∑' j, ENNReal.ofReal (f j) ≤ ENNReal.ofReal C) : Summable f ∧ ∑' j, f j ≤ C := by
  have hne : ∑' j, ENNReal.ofReal (f j) ≠ ⊤ := ne_top_of_le_ne_top ENNReal.ofReal_ne_top h
  obtain ⟨hs, he⟩ := summable_of_tsum_ofReal_ne_top hf hne
  refine ⟨hs, ?_⟩
  rw [← he] at h
  exact (ENNReal.ofReal_le_ofReal_iff hC).1 h

lemma Q_norm (a : ℕ → ℝ) (ha : Summable a) :
    Summable (Q a) ∧ l1Norm (Q a) ≤ (2 : ℝ) ^ (-sExp) * l1Norm a := by
  have hc : (0 : ℝ) ≤ (2 : ℝ) ^ (-sExp) := (two_rpow_pos _).le
  have hQabs : Summable (Q fun n => |a n|) ∧
      ∑' y, Q (fun n => |a n|) y ≤ (2 : ℝ) ^ (-sExp) * l1Norm a := by
    refine tsum_ofReal_le (fun y => Q_nonneg (fun n => abs_nonneg _) y)
      (mul_nonneg hc (tsum_nonneg fun n => abs_nonneg _)) ?_
    have h1 : ∀ y, ENNReal.ofReal (Q (fun n => |a n|) y) =
        QE (fun n => ENNReal.ofReal |a n|) y :=
      Q_bridge (fun n => abs_nonneg _) ha.abs
    simp_rw [h1]
    refine (QE_mass_le _).trans ?_
    rw [← ENNReal.ofReal_tsum_of_nonneg (fun n => abs_nonneg _) ha.abs, ← ENNReal.ofReal_mul hc]
    exact le_rfl
  have hsum : Summable (Q a) :=
    Summable.of_norm_bounded hQabs.1 fun y => by
      simpa [Real.norm_eq_abs] using Q_abs_le a ha y
  refine ⟨hsum, ?_⟩
  unfold l1Norm
  exact (hsum.abs.tsum_le_tsum (fun y => Q_abs_le a ha y) hQabs.1).trans hQabs.2

lemma Q_sub {a a' : ℕ → ℝ} (ha : Summable a) (ha' : Summable a') :
    Q (fun n => a n - a' n) = fun y => Q a y - Q a' y := by
  funext y
  unfold Q
  rw [← Summable.tsum_sub (Q_summand_summable a ha y) (Q_summand_summable a' ha' y)]
  refine tsum_congr fun n => ?_
  split_ifs
  · ring
  · simp


/-! ### The operator norm and uniqueness -/

lemma T_two : collatzT 2 = 1 := by simp [collatzT]

lemma sigma_two_ne : sigma 2 ≠ ⊤ := by
  rw [Ne, sigma_eq_top_iff]
  intro h
  exact h ⟨1, le_rfl, by simp [T_two]⟩

lemma sigma_two_toNat : (sigma 2).toNat = 1 := by
  obtain ⟨h1, h2, h3⟩ := sigma_spec sigma_two_ne
  by_contra hne
  have := h3 1 le_rfl (by omega)
  simp [T_two] at this

lemma D_two : D 2 = 1 := by
  unfold D; rw [sigma_two_toNat]; simp [T_two]

lemma q_two : q 2 = (2 : ℝ) ^ (-sExp) := by
  unfold q lam
  rw [sigma_two_toNat]
  have : oddCount 1 2 = 0 := by simp [oddCount]
  have h2 : (3 : ℝ) ^ 0 / 2 ^ 1 = (2 : ℝ)⁻¹ := by norm_num
  rw [this, h2, Real.inv_rpow (by norm_num), Real.rpow_neg (by norm_num)]

lemma Q_delta (y : ℕ) :
    Q (fun n => if n = 2 then 1 else 0) y = if y = 1 then (2 : ℝ) ^ (-sExp) else 0 := by
  unfold Q
  have : (fun n : ℕ => if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then
        (if n = 2 then (1 : ℝ) else 0) * q n else 0) =
      fun n : ℕ => if n = 2 then (if y = 1 then (2 : ℝ) ^ (-sExp) else 0) else 0 := by
    funext n
    by_cases hn : n = 2
    · subst hn
      by_cases hy : y = 1
      · simp [hy, sigma_two_ne, D_two, q_two]
      · have : ¬ D 2 = y := by rw [D_two]; exact fun h => hy h.symm
        simp [hy, this]
    · simp [hn]
  rw [this]
  exact tsum_ite_eq 2 (fun _ => if y = 1 then (2 : ℝ) ^ (-sExp) else 0)

lemma transferNorm_proof : transferNorm := by
  refine ⟨Q_norm, ?_⟩
  intro c hc
  have hs : Summable (fun n : ℕ => if n = 2 then (1 : ℝ) else 0) :=
    (hasSum_ite_eq 2 (1 : ℝ)).summable
  have h := hc _ hs
  have h1 : l1Norm (fun n : ℕ => if n = 2 then (1 : ℝ) else 0) = 1 := by
    unfold l1Norm
    have : (fun n : ℕ => |if n = 2 then (1 : ℝ) else 0|) = fun n : ℕ => if n = 2 then (1 : ℝ) else 0 := by
      funext n; split_ifs <;> simp
    rw [this]
    exact tsum_ite_eq 2 (fun _ => (1 : ℝ))
  have h2 : l1Norm (Q fun n : ℕ => if n = 2 then (1 : ℝ) else 0) = (2 : ℝ) ^ (-sExp) := by
    unfold l1Norm
    have : (fun y : ℕ => |Q (fun n : ℕ => if n = 2 then (1 : ℝ) else 0) y|) =
        fun y : ℕ => if y = 1 then (2 : ℝ) ^ (-sExp) else 0 := by
      funext y
      rw [Q_delta]
      split_ifs
      · exact abs_of_nonneg (two_rpow_pos _).le
      · simp
    rw [this]
    exact tsum_ite_eq 1 (fun _ => (2 : ℝ) ^ (-sExp))
  rw [h1, h2] at h
  linarith

lemma unique_solution {b₁ b₂ : ℕ → ℝ} (h₁ : Summable b₁) (h₂ : Summable b₂)
    (e₁ : ∀ n, b₁ n = v n + Q b₁ n) (e₂ : ∀ n, b₂ n = v n + Q b₂ n) : b₁ = b₂ := by
  set d : ℕ → ℝ := fun n => b₁ n - b₂ n with hd
  have hds : Summable d := h₁.sub h₂
  have hQ : Q d = d := by
    rw [hd, Q_sub h₁ h₂]
    funext y
    rw [e₁ y, e₂ y]; ring
  have hn := (Q_norm d hds).2
  rw [hQ] at hn
  have h0 : 0 ≤ l1Norm d := tsum_nonneg fun n => abs_nonneg _
  have hlt := two_rpow_neg_lt_one
  have hz : l1Norm d = 0 := by nlinarith
  have : HasSum (fun n => |d n|) 0 := by
    have hs := hds.abs.hasSum
    unfold l1Norm at hz
    rwa [hz] at hs
  have hf := (hasSum_zero_iff_of_nonneg (fun n => abs_nonneg (d n))).1 this
  funext n
  have := congrFun hf n
  simp only [Pi.zero_apply, abs_eq_zero, hd] at this
  linarith


/-! ### The resolvent -/

lemma v_summable : Summable v := by
  have := source_moment 0 le_rfl sExp_pos
  simpa using this

/-- The source `v` as an extended nonnegative sequence. -/
noncomputable def VE (n : ℕ) : ℝ≥0∞ := ENNReal.ofReal (v n)

/-- The contraction factor `2^(-s)` in `ℝ≥0∞`. -/
noncomputable def cE : ℝ≥0∞ := ENNReal.ofReal ((2 : ℝ) ^ (-sExp))

lemma cE_lt_one : cE < 1 := by
  unfold cE
  rw [← ENNReal.ofReal_one]
  exact (ENNReal.ofReal_lt_ofReal_iff one_pos).2 two_rpow_neg_lt_one

lemma VE_tsum_ne_top : ∑' n, VE n ≠ ⊤ := by
  unfold VE
  rw [← ENNReal.ofReal_tsum_of_nonneg v_nonneg v_summable]
  exact ENNReal.ofReal_ne_top

lemma QE_iter_mass (j : ℕ) : ∑' n, (QE^[j] VE) n ≤ cE ^ j * ∑' n, VE n := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    calc ∑' n, QE (QE^[j] VE) n ≤ cE * ∑' n, (QE^[j] VE) n := QE_mass_le _
      _ ≤ cE * (cE ^ j * ∑' n, VE n) := mul_le_mul' le_rfl ih
      _ = cE ^ (j + 1) * ∑' n, VE n := by ring

/-- The resolvent in `ℝ≥0∞`: `∑_j QE^j VE`. -/
noncomputable def BE (n : ℕ) : ℝ≥0∞ := ∑' j : ℕ, (QE^[j] VE) n

lemma BE_mass : ∑' n, BE n ≤ (1 - cE)⁻¹ * ∑' n, VE n := by
  unfold BE
  rw [ENNReal.tsum_comm]
  calc ∑' j, ∑' n, (QE^[j] VE) n ≤ ∑' j : ℕ, cE ^ j * ∑' n, VE n :=
        ENNReal.tsum_le_tsum QE_iter_mass
    _ = (1 - cE)⁻¹ * ∑' n, VE n := by
        rw [ENNReal.tsum_mul_right, ENNReal.tsum_geometric]

lemma BE_mass_ne_top : ∑' n, BE n ≠ ⊤ := by
  refine ne_top_of_le_ne_top ?_ BE_mass
  refine ENNReal.mul_ne_top ?_ VE_tsum_ne_top
  rw [Ne, ENNReal.inv_eq_top, tsub_eq_zero_iff_le, not_le]
  exact cE_lt_one

lemma BE_ne_top (n : ℕ) : BE n ≠ ⊤ :=
  ne_top_of_le_ne_top BE_mass_ne_top (ENNReal.le_tsum n)

lemma QE_tsum (F : ℕ → ℕ → ℝ≥0∞) (y : ℕ) :
    QE (fun n => ∑' j, F j n) y = ∑' j, QE (F j) y := by
  unfold QE
  have : ∀ n : ℕ, (if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then
      (∑' j, F j n) * ENNReal.ofReal (q n) else 0) =
      ∑' j, if 1 ≤ n ∧ sigma n ≠ ⊤ ∧ D n = y then F j n * ENNReal.ofReal (q n) else 0 := by
    intro n
    split_ifs
    · exact ENNReal.tsum_mul_right.symm
    · simp
  simp_rw [this]
  exact ENNReal.tsum_comm

lemma BE_eq (n : ℕ) : BE n = VE n + QE BE n := by
  have h1 : BE n = VE n + ∑' j, (QE^[j + 1] VE) n := by
    have h := tsum_eq_zero_add' (f := fun j => (QE^[j] VE) n) ENNReal.summable
    simp only [Function.iterate_zero, id_eq] at h
    exact h
  have h2 : QE BE n = ∑' j, (QE^[j + 1] VE) n := by
    have := QE_tsum (fun j n => (QE^[j] VE) n) n
    refine this.trans (tsum_congr fun j => ?_)
    rw [Function.iterate_succ_apply']
  rw [h2, h1]

lemma Q_iter (j : ℕ) : (∀ n, 0 ≤ (Q^[j] v) n) ∧ Summable (Q^[j] v) ∧
    ∀ n, ENNReal.ofReal ((Q^[j] v) n) = (QE^[j] VE) n := by
  induction j with
  | zero => exact ⟨v_nonneg, v_summable, fun n => rfl⟩
  | succ j ih =>
    obtain ⟨h0, hs, he⟩ := ih
    rw [Function.iterate_succ_apply']
    refine ⟨Q_nonneg h0, (Q_norm _ hs).1, fun n => ?_⟩
    rw [Q_bridge h0 hs, Function.iterate_succ_apply']
    congr 1
    funext m
    exact he m

lemma resolvent_ofReal (n : ℕ) :
    Summable (fun j : ℕ => (Q^[j] v) n) ∧ ENNReal.ofReal (resolvent n) = BE n := by
  have hf : ∀ j, 0 ≤ (Q^[j] v) n := fun j => (Q_iter j).1 n
  have hne : ∑' j, ENNReal.ofReal ((Q^[j] v) n) ≠ ⊤ := by
    have : ∑' j, ENNReal.ofReal ((Q^[j] v) n) = BE n := by
      unfold BE
      exact tsum_congr fun j => (Q_iter j).2.2 n
    rw [this]; exact BE_ne_top n
  obtain ⟨hs, he⟩ := summable_of_tsum_ofReal_ne_top hf hne
  refine ⟨hs, ?_⟩
  unfold resolvent
  rw [he]
  unfold BE
  exact tsum_congr fun j => (Q_iter j).2.2 n

lemma resolvent_nonneg (n : ℕ) : 0 ≤ resolvent n :=
  tsum_nonneg fun j => (Q_iter j).1 n

lemma resolvent_summable : Summable resolvent := by
  have : ∑' n, ENNReal.ofReal (resolvent n) ≠ ⊤ := by
    simp_rw [fun n => (resolvent_ofReal n).2]
    exact BE_mass_ne_top
  exact (summable_of_tsum_ofReal_ne_top resolvent_nonneg this).1

lemma resolvent_eq (n : ℕ) : resolvent n = v n + Q resolvent n := by
  have h1 : ENNReal.ofReal (resolvent n) = ENNReal.ofReal (v n + Q resolvent n) := by
    rw [ENNReal.ofReal_add (v_nonneg n) (Q_nonneg resolvent_nonneg n),
      Q_bridge resolvent_nonneg resolvent_summable n, (resolvent_ofReal n).2, BE_eq n]
    unfold VE
    congr 2
    funext m
    exact (resolvent_ofReal m).2.symm
  exact (ENNReal.ofReal_eq_ofReal_iff (resolvent_nonneg n)
    (add_nonneg (v_nonneg n) (Q_nonneg resolvent_nonneg n))).1 h1


/-! ### Tail and moment bounds for the resolvent -/

/-- Tail sum `∑_{n >= R} A n` in `ℝ≥0∞`. -/
noncomputable def TlE (R : ℝ) (A : ℕ → ℝ≥0∞) : ℝ≥0∞ :=
  ∑' n : ℕ, if R ≤ (n : ℝ) then A n else 0

lemma Phi_tail_le (R : ℝ) (n : ℕ) :
    Phi (fun y => if R ≤ (y : ℝ) then 1 else 0) n ≤ cE * (if 2 * R ≤ (n : ℝ) then 1 else 0) := by
  unfold Phi
  dsimp only
  by_cases hc : 1 ≤ n ∧ sigma n ≠ ⊤
  · by_cases h1 : R ≤ (D n : ℝ)
    · have h2 : 2 * R ≤ (n : ℝ) := by
        have h3 : (2 : ℝ) * D n ≤ n := by exact_mod_cast (D_bounds hc.1 hc.2).1
        linarith
      have hc1 := hc.1
      have hc2 := hc.2
      simp only [ne_eq, hc1, hc2, h1, h2, not_false_eq_true, and_self, ite_true, mul_one]
      exact ENNReal.ofReal_le_ofReal (q_le hc1 hc2)
    · simp [hc.1, hc.2, h1]
  · simp [hc]

lemma TlE_QE_le (R : ℝ) (A : ℕ → ℝ≥0∞) : TlE R (QE A) ≤ cE * TlE (2 * R) A := by
  have h1 := QE_pair A (fun y => if R ≤ (y : ℝ) then 1 else 0)
  have h2 : TlE R (QE A) = ∑' y : ℕ, QE A y * if R ≤ (y : ℝ) then 1 else 0 := by
    unfold TlE
    refine tsum_congr fun y => ?_
    split_ifs <;> simp
  rw [h2, h1]
  unfold TlE
  rw [← ENNReal.tsum_mul_left]
  refine ENNReal.tsum_le_tsum fun n => ?_
  calc A n * Phi (fun y => if R ≤ (y : ℝ) then 1 else 0) n
      ≤ A n * (cE * if 2 * R ≤ (n : ℝ) then 1 else 0) := mul_le_mul' le_rfl (Phi_tail_le R n)
    _ = cE * if 2 * R ≤ (n : ℝ) then A n else 0 := by
        split_ifs <;> simp [mul_comm]

lemma TlE_iter_le (j : ℕ) (R : ℝ) : TlE R (QE^[j] VE) ≤ cE ^ j * TlE (2 ^ j * R) VE := by
  induction j generalizing R with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    calc TlE R (QE (QE^[j] VE)) ≤ cE * TlE (2 * R) (QE^[j] VE) := TlE_QE_le _ _
      _ ≤ cE * (cE ^ j * TlE (2 ^ j * (2 * R)) VE) := mul_le_mul' le_rfl (ih _)
      _ = cE ^ (j + 1) * TlE (2 ^ (j + 1) * R) VE := by
        rw [show (2 : ℝ) ^ (j + 1) * R = 2 ^ j * (2 * R) by ring]; ring

lemma TlE_VE_le (R : ℝ) (hR : 1 ≤ R) :
    TlE R VE ≤ ENNReal.ofReal (4 / (1 - (2 : ℝ) ^ (-sExp)) * R ^ (-sExp)) := by
  obtain ⟨hs, ht⟩ := source_tail R hR
  have : TlE R VE = ENNReal.ofReal (∑' m : ℕ, if R ≤ (m : ℝ) then v m else 0) := by
    rw [ENNReal.ofReal_tsum_of_nonneg (fun m => by
      split_ifs
      · exact v_nonneg m
      · exact le_rfl) hs]
    unfold TlE VE
    refine tsum_congr fun m => ?_
    split_ifs <;> simp
  rw [this]
  exact ENNReal.ofReal_le_ofReal ht

lemma two_rpow_neg_two_mul : (2 : ℝ) ^ (-(2 * sExp)) = ((2 : ℝ) ^ (-sExp)) ^ 2 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  congr 1; push_cast; ring

lemma tail_bound (R : ℝ) (hR : 1 ≤ R) :
    ∑' n : ℕ, (if R ≤ (n : ℝ) then resolvent n else 0) ≤ CB * R ^ (-sExp) := by
  set a : ℝ := (2 : ℝ) ^ (-sExp) with ha
  have ha0 : 0 < a := two_rpow_pos _
  have ha1 : a < 1 := two_rpow_neg_lt_one
  set K : ℝ := 4 / (1 - a) * R ^ (-sExp) with hK
  have hR0 : 0 < R := by linarith
  have hK0 : 0 ≤ K := by
    have : 0 < 1 - a := by linarith
    positivity
  have hρ1 : a ^ 2 < 1 := by nlinarith
  -- termwise
  have hterm : ∀ j : ℕ, TlE R (QE^[j] VE) ≤ ENNReal.ofReal (K * (a ^ 2) ^ j) := by
    intro j
    refine (TlE_iter_le j R).trans ?_
    have hR2 : 1 ≤ 2 ^ j * R := by
      have : (1 : ℝ) ≤ 2 ^ j := one_le_pow₀ (by norm_num)
      nlinarith
    refine (mul_le_mul' le_rfl (TlE_VE_le _ hR2)).trans (le_of_eq ?_)
    unfold cE
    rw [← ha, ← ENNReal.ofReal_pow ha0.le, ← ENNReal.ofReal_mul (pow_nonneg ha0.le _)]
    congr 1
    rw [Real.mul_rpow (by positivity) hR0.le, two_pow_rpow, ← ha, hK]
    have e2 : (a ^ 2) ^ j = a ^ j * a ^ j := by ring
    rw [e2]
    ring
  have hsumm : Summable fun j : ℕ => K * (a ^ 2) ^ j :=
    (summable_geometric_of_lt_one (by positivity) hρ1).mul_left K
  have hge : ∑' j : ℕ, K * (a ^ 2) ^ j = K / (1 - a ^ 2) := by
    rw [tsum_mul_left, tsum_geometric_of_lt_one (by positivity) hρ1]; ring
  have hTl : TlE R BE ≤ ENNReal.ofReal (K / (1 - a ^ 2)) := by
    unfold TlE BE
    have : ∀ n : ℕ, (if R ≤ (n : ℝ) then ∑' j : ℕ, (QE^[j] VE) n else 0) =
        ∑' j : ℕ, if R ≤ (n : ℝ) then (QE^[j] VE) n else 0 := by
      intro n; split_ifs
      · rfl
      · simp
    simp_rw [this]
    rw [ENNReal.tsum_comm]
    calc ∑' j : ℕ, ∑' n : ℕ, (if R ≤ (n : ℝ) then (QE^[j] VE) n else 0)
        ≤ ∑' j : ℕ, ENNReal.ofReal (K * (a ^ 2) ^ j) := ENNReal.tsum_le_tsum hterm
      _ = ENNReal.ofReal (K / (1 - a ^ 2)) := by
        rw [← ENNReal.ofReal_tsum_of_nonneg (fun j => by positivity) hsumm, hge]
  have hC : CB * R ^ (-sExp) = K / (1 - a ^ 2) := by
    unfold CB
    rw [two_rpow_neg_two_mul, ← ha, hK]
    have : 0 < 1 - a := by linarith
    have : 0 < 1 - a ^ 2 := by linarith
    field_simp
  rw [hC]
  have hden : 0 < 1 - a ^ 2 := by linarith
  refine (tsum_ofReal_le (fun n => ?_) (div_nonneg hK0 hden.le) ?_).2
  · split_ifs
    · exact resolvent_nonneg n
    · exact le_rfl
  · refine le_trans (le_of_eq ?_) hTl
    unfold TlE
    refine tsum_congr fun n => ?_
    split_ifs
    · exact (resolvent_ofReal n).2
    · simp


/-! ### Subcritical moments -/

/-- The `θ`-moment `∑_n A n * n^θ` in `ℝ≥0∞`. -/
noncomputable def MomE (θ : ℝ) (A : ℕ → ℝ≥0∞) : ℝ≥0∞ :=
  ∑' n : ℕ, A n * ENNReal.ofReal ((n : ℝ) ^ θ)

lemma Phi_mom_le (θ : ℝ) (hθ : 0 ≤ θ) (n : ℕ) :
    Phi (fun y => ENNReal.ofReal ((y : ℝ) ^ θ)) n ≤
      ENNReal.ofReal ((2 : ℝ) ^ (-(sExp + θ))) * ENNReal.ofReal ((n : ℝ) ^ θ) := by
  unfold Phi
  dsimp only
  by_cases hc : 1 ≤ n ∧ sigma n ≠ ⊤
  · have hc1 := hc.1
    have hc2 := hc.2
    simp only [ne_eq, hc1, hc2, not_false_eq_true, and_self, ite_true]
    rw [← ENNReal.ofReal_mul (q_nonneg n), ← ENNReal.ofReal_mul (two_rpow_pos _).le]
    apply ENNReal.ofReal_le_ofReal
    have hn : (0 : ℝ) < n := by exact_mod_cast hc1
    have h3 : (2 : ℝ) * D n ≤ n := by exact_mod_cast (D_bounds hc1 hc2).1
    have hD : (D n : ℝ) ≤ n / 2 := by linarith
    calc q n * (D n : ℝ) ^ θ ≤ (2 : ℝ) ^ (-sExp) * ((n : ℝ) / 2) ^ θ :=
          mul_le_mul (q_le hc1 hc2) (Real.rpow_le_rpow (by positivity) hD hθ)
            (Real.rpow_nonneg (by positivity) _) (two_rpow_pos _).le
      _ = (2 : ℝ) ^ (-(sExp + θ)) * (n : ℝ) ^ θ := by
          rw [Real.div_rpow hn.le (by norm_num), neg_add, Real.rpow_add (by norm_num),
            Real.rpow_neg (by norm_num) θ]
          field_simp
  · simp [hc]

/-- The moment contraction factor. -/
noncomputable def cM (θ : ℝ) : ℝ≥0∞ := ENNReal.ofReal ((2 : ℝ) ^ (-(sExp + θ)))

lemma MomE_QE_le (θ : ℝ) (hθ : 0 ≤ θ) (A : ℕ → ℝ≥0∞) : MomE θ (QE A) ≤ cM θ * MomE θ A := by
  have h1 := QE_pair A (fun y => ENNReal.ofReal ((y : ℝ) ^ θ))
  unfold MomE
  rw [h1, ← ENNReal.tsum_mul_left]
  refine ENNReal.tsum_le_tsum fun n => ?_
  calc A n * Phi (fun y => ENNReal.ofReal ((y : ℝ) ^ θ)) n
      ≤ A n * (cM θ * ENNReal.ofReal ((n : ℝ) ^ θ)) := mul_le_mul' le_rfl (Phi_mom_le θ hθ n)
    _ = cM θ * (A n * ENNReal.ofReal ((n : ℝ) ^ θ)) := by ring

lemma MomE_iter_le (θ : ℝ) (hθ : 0 ≤ θ) (j : ℕ) :
    MomE θ (QE^[j] VE) ≤ cM θ ^ j * MomE θ VE := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    calc MomE θ (QE (QE^[j] VE)) ≤ cM θ * MomE θ (QE^[j] VE) := MomE_QE_le θ hθ _
      _ ≤ cM θ * (cM θ ^ j * MomE θ VE) := mul_le_mul' le_rfl ih
      _ = cM θ ^ (j + 1) * MomE θ VE := by ring

lemma moment_bound (θ : ℝ) (hθ : 0 ≤ θ) (hθ' : θ < 1 / 4) :
    Summable (fun n : ℕ => (n : ℝ) ^ θ * |v n|) ∧
    Summable (fun n : ℕ => (n : ℝ) ^ θ * |resolvent n|) ∧
    momentNorm θ resolvent ≤ momentNorm θ v / (1 - (2 : ℝ) ^ (-(sExp + θ))) := by
  have hθs : θ < sExp := by unfold sExp; exact hθ'
  have hsv : Summable (fun n : ℕ => (n : ℝ) ^ θ * v n) := source_moment θ hθ hθs
  have habs : ∀ n : ℕ, |v n| = v n := fun n => abs_of_nonneg (v_nonneg n)
  have hvabs : Summable (fun n : ℕ => (n : ℝ) ^ θ * |v n|) := by simpa [habs] using hsv
  set N : ℝ := ∑' n : ℕ, (n : ℝ) ^ θ * v n with hN
  have hN0 : 0 ≤ N := tsum_nonneg fun n => mul_nonneg (by positivity) (v_nonneg n)
  set ρ : ℝ := (2 : ℝ) ^ (-(sExp + θ)) with hρ
  have hρ0 : 0 < ρ := two_rpow_pos _
  have hρ1 : ρ < 1 :=
    Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by linarith [sExp_pos])
  have hden : 0 < 1 - ρ := by linarith
  have hMV : MomE θ VE = ENNReal.ofReal N := by
    rw [hN, ENNReal.ofReal_tsum_of_nonneg (fun n => mul_nonneg (by positivity) (v_nonneg n)) hsv]
    unfold MomE VE
    refine tsum_congr fun n => ?_
    rw [← ENNReal.ofReal_mul (v_nonneg n), mul_comm]
  have hsumm : Summable fun j : ℕ => ρ ^ j * N :=
    (summable_geometric_of_lt_one hρ0.le hρ1).mul_right N
  have hge : ∑' j : ℕ, ρ ^ j * N = N / (1 - ρ) := by
    rw [tsum_mul_right, tsum_geometric_of_lt_one hρ0.le hρ1]; ring
  have hMB : MomE θ BE ≤ ENNReal.ofReal (N / (1 - ρ)) := by
    unfold MomE BE
    simp_rw [← ENNReal.tsum_mul_right]
    rw [ENNReal.tsum_comm]
    calc ∑' j : ℕ, ∑' n : ℕ, (QE^[j] VE) n * ENNReal.ofReal ((n : ℝ) ^ θ)
        ≤ ∑' j : ℕ, ENNReal.ofReal (ρ ^ j * N) := by
          refine ENNReal.tsum_le_tsum fun j => ?_
          refine (MomE_iter_le θ hθ j).trans (le_of_eq ?_)
          rw [hMV]
          unfold cM
          rw [← hρ, ← ENNReal.ofReal_pow hρ0.le, ← ENNReal.ofReal_mul (pow_nonneg hρ0.le _)]
      _ = ENNReal.ofReal (N / (1 - ρ)) := by
          rw [← ENNReal.ofReal_tsum_of_nonneg (fun j => mul_nonneg (pow_nonneg hρ0.le _) hN0)
            hsumm, hge]
  have hnn : ∀ n : ℕ, 0 ≤ (n : ℝ) ^ θ * |resolvent n| := fun n =>
    mul_nonneg (by positivity) (abs_nonneg _)
  obtain ⟨hs, hb⟩ := tsum_ofReal_le hnn (div_nonneg hN0 hden.le) (by
    refine le_trans (le_of_eq ?_) hMB
    unfold MomE
    refine tsum_congr fun n => ?_
    rw [abs_of_nonneg (resolvent_nonneg n), ENNReal.ofReal_mul (by positivity),
      (resolvent_ofReal n).2, mul_comm])
  refine ⟨hvabs, hs, ?_⟩
  unfold momentNorm
  have hNv : ∑' n : ℕ, (n : ℝ) ^ θ * |v n| = N := by simp [habs, hN]
  rw [hNv]
  exact hb


/-! ### The Green identity -/

/-- The full ordinary-time Green sum `F_s(m) = ∑_t λ_t(m)^s` in `ℝ≥0∞`. -/
noncomputable def FE (m : ℕ) : ℝ≥0∞ := ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp)

/-- One step of the renewal: `F_s(m) = g(m) + [m completes] q(m) F_s(D m)`. -/
lemma FE_split {m : ℕ} (hm : 1 ≤ m) : FE m = g m + Phi FE m := by
  by_cases h : sigma m = ⊤
  · have hg : g m = FE m := by
      unfold g FE
      refine tsum_congr fun t => ?_
      have ht : (t : ℕ∞) < sigma m := by rw [h]; exact ENat.natCast_lt_top t
      simp [ht]
    have hP : Phi FE m = 0 := by
      unfold Phi; simp [h]
    rw [hg, hP, add_zero]
  · set k := (sigma m).toNat with hk
    have hlt : ∀ t : ℕ, (t : ℕ∞) < sigma m ↔ t < k := lt_sigma_iff h
    have hP : Phi FE m = ENNReal.ofReal (q m) * FE (D m) := by
      unfold Phi; simp [hm, h]
    have hg : g m = ∑ t ∈ Finset.range k, ENNReal.ofReal (lam t m ^ sExp) := by
      unfold g
      simp_rw [hlt]
      rw [tsum_eq_sum (s := Finset.range k)]
      · refine Finset.sum_congr rfl fun t ht => ?_
        simp [Finset.mem_range.1 ht]
      · intro t ht
        have ht' : k ≤ t := by simpa using ht
        simp [not_lt.2 ht']
    have htail : ∑' u : ℕ, ENNReal.ofReal (lam (u + k) m ^ sExp) =
        ENNReal.ofReal (q m) * FE (D m) := by
      unfold FE
      rw [← ENNReal.tsum_mul_left]
      refine tsum_congr fun u => ?_
      rw [add_comm u k, lam_add, Real.mul_rpow (lam_pos _ _).le (lam_pos _ _).le,
        ENNReal.ofReal_mul (Real.rpow_nonneg (lam_pos _ _).le _)]
      rfl
    have hsplit := Summable.sum_add_tsum_nat_add' (k := k)
      (f := fun t => ENNReal.ofReal (lam t m ^ sExp)) ENNReal.summable
    rw [hP, hg, ← htail]
    exact hsplit.symm

/-- Truncation of `FE` to the positive integers. -/
noncomputable def FT (n : ℕ) : ℝ≥0∞ := if 1 ≤ n then FE n else 0

/-- Truncation of `g` to the positive integers. -/
noncomputable def gT (n : ℕ) : ℝ≥0∞ := if 1 ≤ n then g n else 0

lemma FT_eq (n : ℕ) : FT n = gT n + Phi FT n := by
  by_cases hn : 1 ≤ n
  · have h1 : FT n = FE n := by unfold FT; simp [hn]
    have h2 : gT n = g n := by unfold gT; simp [hn]
    rw [h1, h2, FE_split hn]
    congr 1
    unfold Phi
    split_ifs with hc
    · have : FT (D n) = FE (D n) := by have := D_pos hc.1 hc.2; simp [FT, this]
      rw [this]
    · rfl
  · have h1 : FT n = 0 := by unfold FT; simp [hn]
    have h2 : gT n = 0 := by unfold gT; simp [hn]
    have h3 : Phi FT n = 0 := by simp [Phi, hn]
    rw [h1, h2, h3, add_zero]

lemma Phi_add (a b : ℕ → ℝ≥0∞) : Phi (fun n => a n + b n) = fun n => Phi a n + Phi b n := by
  funext n
  unfold Phi
  split_ifs
  · exact mul_add _ _ _
  · simp

lemma Phi_iter_add (j : ℕ) : ∀ a b : ℕ → ℝ≥0∞,
    Phi^[j] (fun n => a n + b n) = fun n => Phi^[j] a n + Phi^[j] b n := by
  induction j with
  | zero => intro a b; rfl
  | succ j ih =>
    intro a b
    rw [Function.iterate_succ_apply, Phi_add, ih]
    rfl

lemma FT_iter (J : ℕ) (n : ℕ) :
    FT n = ∑ j ∈ Finset.range J, (Phi^[j] gT) n + (Phi^[J] FT) n := by
  induction J with
  | zero => simp
  | succ J ih =>
    rw [Finset.sum_range_succ, add_assoc, ih]
    congr 1
    have hF : FT = fun n => gT n + Phi FT n := funext FT_eq
    have : (Phi^[J] FT) n = (Phi^[J] (fun n => gT n + Phi FT n)) n := by rw [← hF]
    rw [this, Phi_iter_add, ← Function.iterate_succ_apply]

lemma Phi_apply (ψ : ℕ → ℝ≥0∞) (n : ℕ) :
    Phi ψ n = if 1 ≤ n ∧ sigma n ≠ ⊤ then ENNReal.ofReal (q n) * ψ (D n) else 0 := rfl

lemma Phi_iter_vanish (j : ℕ) (ψ : ℕ → ℝ≥0∞) : ∀ n : ℕ, 1 ≤ n → n < 2 ^ j → (Phi^[j] ψ) n = 0 := by
  induction j with
  | zero => intro n h1 h2; simp at h2; omega
  | succ j ih =>
    intro n h1 h2
    rw [Function.iterate_succ_apply', Phi_apply]
    split_ifs with hc
    · have hb := D_bounds hc.1 hc.2
      have hp := D_pos hc.1 hc.2
      have : D n < 2 ^ j := by
        have : 2 ^ (j + 1) = 2 * 2 ^ j := by ring
        omega
      rw [ih (D n) hp this, mul_zero]
    · rfl

lemma FT_tsum (n : ℕ) (hn : 1 ≤ n) : FT n = ∑' j : ℕ, (Phi^[j] gT) n := by
  have hv : ∀ j ∈ Finset.range (n + 1), True := fun _ _ => trivial
  have hnJ : n < 2 ^ (n + 1) := lt_trans (Nat.lt_two_pow_self) (Nat.pow_lt_pow_right (by norm_num) (by omega))
  have h1 := FT_iter (n + 1) n
  rw [Phi_iter_vanish (n + 1) FT n hn hnJ, add_zero] at h1
  rw [h1, tsum_eq_sum (s := Finset.range (n + 1))]
  intro j hj
  have hj' : n + 1 ≤ j := by simpa using hj
  refine Phi_iter_vanish j gT n hn (lt_of_lt_of_le hnJ ?_)
  exact Nat.pow_le_pow_right (by norm_num) hj'

lemma Phi_iter_pair (j : ℕ) : ∀ (A ψ : ℕ → ℝ≥0∞),
    ∑' m : ℕ, A m * (Phi^[j] ψ) m = ∑' n : ℕ, (QE^[j] A) n * ψ n := by
  induction j with
  | zero => intro A ψ; rfl
  | succ j ih =>
    intro A ψ
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply]
    rw [← QE_pair]
    exact ih (QE A) ψ


lemma QE_zero (A : ℕ → ℝ≥0∞) : QE A 0 = 0 := by
  unfold QE
  refine ENNReal.tsum_eq_zero.2 fun n => ?_
  split_ifs with h
  · exact absurd h.2.2 (by have := D_pos h.1 h.2.1; omega)
  · rfl

lemma BE_zero : BE 0 = 0 := by
  rw [BE_eq 0, QE_zero]
  simp [VE, v_zero]

lemma greenIdentity_proof : greenIdentity := by
  unfold greenIdentity
  have step1 : ∑' m : ℕ, ENNReal.ofReal (v m) * ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp) =
      ∑' m : ℕ, ∑' j : ℕ, VE m * (Phi^[j] gT) m := by
    refine tsum_congr fun m => ?_
    rw [ENNReal.tsum_mul_left]
    by_cases hm : 1 ≤ m
    · have : FE m = FT m := by unfold FT; simp [hm]
      change VE m * FE m = _
      rw [this, FT_tsum m hm]
    · have hm0 : m = 0 := by omega
      subst hm0
      simp [VE, v_zero]
  rw [step1, ENNReal.tsum_comm]
  have step2 : ∀ j : ℕ, ∑' m : ℕ, VE m * (Phi^[j] gT) m = ∑' n : ℕ, (QE^[j] VE) n * gT n :=
    fun j => Phi_iter_pair j VE gT
  simp_rw [step2]
  rw [ENNReal.tsum_comm]
  refine tsum_congr fun n => ?_
  rw [ENNReal.tsum_mul_right]
  change BE n * gT n = _
  by_cases hn : 1 ≤ n
  · have : gT n = g n := by unfold gT; simp [hn]
    rw [this, (resolvent_ofReal n).2]
  · have hn0 : n = 0 := by omega
    subst hn0
    have : gT 0 = 0 := by unfold gT; simp
    have h0 : ENNReal.ofReal (resolvent 0) = 0 := by rw [(resolvent_ofReal 0).2, BE_zero]
    rw [this, BE_zero, h0]; simp

theorem claim : statement :=
  ⟨completedDescent_proof, transferNorm_proof,
    ⟨fun n => (resolvent_ofReal n).1, resolvent_summable, resolvent_eq,
      fun _ hb he => unique_solution hb resolvent_summable he resolvent_eq,
      fun R hR => tail_bound R hR, fun θ h0 h1 => moment_bound θ h0 h1⟩,
    greenIdentity_proof⟩

end Collatz.L8953
