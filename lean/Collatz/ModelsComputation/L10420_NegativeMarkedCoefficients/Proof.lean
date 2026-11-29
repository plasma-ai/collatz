/-
Collatz/ModelsComputation/L10420_NegativeMarkedCoefficients/Proof.lean --
proof of claim L10420.

Wiki claim: wiki/theory/models_computation/pair_trace/L10420_negative_marked_coefficients
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The binomial tail `tau` is a polynomial in `p` whose derivative
  telescopes to `n binom(n-1,k) t^k (1-t)^(n-1-k)` (`hasDerivAt_tau`).
* Multiplying by the exact formula for `eta` cancels the factor `n-k`
  (`marked_term_eq`), so `marked n h` has an explicit polynomial
  derivative (`hasDerivAt_marked`), the finite form of the card's (10.2).
* The pointwise bound on that derivative: the indicator estimate with
  `z = B(t)/(1-t)` and the binomial theorem for
  `1 - t + 2 t z = (1-t) z^2` (`deriv_marked_le`).
* `base` is monotone on `[0, 1)` (`base_mono`), and the mean value theorem
  with `marked n h 0 = 0` integrates the bound (`marked_le`).
* At `p = 1/7`, `sqrt 37 < 61/10` gives `rho * base(1/7) < gamma`
  (`discounted_le`); the claim composes the two bounds.
-/
import Collatz.ModelsComputation.L10420_NegativeMarkedCoefficients.Statement

namespace Collatz.L10420

/-- The term `binom(m,j) t^j (1-t)^(m-j)`. -/
noncomputable def gg (m j : ℕ) (t : ℝ) : ℝ :=
  (m.choose j : ℝ) * t ^ j * (1 - t) ^ (m - j)

lemma hasDerivAt_term (m i : ℕ) (hi : i ≤ m) (t : ℝ) :
    HasDerivAt
      (fun t : ℝ => ((m + 1).choose (i + 1) : ℝ) * t ^ (i + 1) * (1 - t) ^ (m + 1 - (i + 1)))
      ((m + 1) * (gg m i t - gg m (i + 1) t)) t := by
  rcases hi.eq_or_lt with rfl | hlt
  · have h := (hasDerivAt_pow (i + 1) t).const_mul (((i + 1).choose (i + 1) : ℝ))
    simp only [gg, Nat.choose_self, Nat.sub_self, pow_zero, mul_one, Nat.cast_one, one_mul,
      Nat.choose_succ_self, Nat.cast_zero, zero_mul, sub_zero] at h ⊢
    convert h using 1
    simp
  · obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_lt hlt
    have h1 : (((i + r + 1 : ℕ) : ℝ) + 1) * ((i + r + 1).choose i : ℝ) =
        ((i + r + 1 + 1).choose (i + 1) : ℝ) * ((i : ℝ) + 1) := by
      exact_mod_cast Nat.add_one_mul_choose_eq (i + r + 1) i
    have h2 : (((i + r + 1 : ℕ) : ℝ) + 1) * ((i + r + 1).choose (i + 1) : ℝ) =
        ((i + r + 1 + 1).choose (i + 1) : ℝ) * ((r : ℝ) + 1) := by
      have := Nat.choose_mul_succ_eq (i + r + 1) (i + 1)
      have e : i + r + 1 + 1 - (i + 1) = r + 1 := by omega
      rw [e] at this
      have hn : (i + r + 1 + 1) * (i + r + 1).choose (i + 1) =
          (i + r + 1 + 1).choose (i + 1) * (r + 1) := by rw [mul_comm]; exact this
      exact_mod_cast hn
    have ea : i + r + 1 + 1 - (i + 1) = r + 1 := by omega
    have eb : i + r + 1 - i = r + 1 := by omega
    have ec : i + r + 1 - (i + 1) = r := by omega
    simp only [gg, ea, eb, ec]
    have h3 : HasDerivAt (fun t : ℝ => (1 - t) ^ (r + 1)) (-((r : ℝ) + 1) * (1 - t) ^ r) t := by
      have := (hasDerivAt_pow (r + 1) (1 - t)).comp t ((hasDerivAt_id t).const_sub 1)
      convert this using 1 <;> first | rfl | (push_cast; simp; ring)
    have h4 := (hasDerivAt_pow (i + 1) t)
    have h5 := (h4.mul h3).const_mul (((i + r + 1 + 1).choose (i + 1) : ℝ))
    convert h5 using 1
    · funext x; simp [mul_assoc]
    · simp only [Nat.add_sub_cancel]
      push_cast at h1 h2 ⊢
      have : (((i + r + 1 + 1).choose (i + 1) : ℝ)) * ((i : ℝ) + 1) * t ^ i * (1 - t) ^ (r + 1)
          = ((i : ℝ) + r + 1 + 1) * ((i + r + 1).choose i) * t ^ i * (1 - t) ^ (r + 1) := by
        rw [← h1]
      have h6 : (((i + r + 1 + 1).choose (i + 1) : ℝ)) * ((r : ℝ) + 1) * t ^ (i + 1) * (1 - t) ^ r
          = ((i : ℝ) + r + 1 + 1) * ((i + r + 1).choose (i + 1)) * t ^ (i + 1) * (1 - t) ^ r := by
        rw [← h2]
      linear_combination (-1 : ℝ) * this + h6

lemma tau_eq_sum_Ico (m k : ℕ) (p : ℝ) :
    tau (m + 1) k p = ∑ i ∈ Finset.Ico k (m + 1),
      ((m + 1).choose (i + 1) : ℝ) * p ^ (i + 1) * (1 - p) ^ (m + 1 - (i + 1)) := by
  unfold tau
  rw [Finset.sum_Ico_add' (fun j => ((m + 1).choose j : ℝ) * p ^ j * (1 - p) ^ (m + 1 - j)) k
    (m + 1) 1]
  refine Finset.sum_congr ?_ (fun _ _ => rfl)
  ext j
  simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
  omega

lemma hasDerivAt_partial (m k : ℕ) (t : ℝ) :
    ∀ N : ℕ, k ≤ N → N ≤ m + 1 → HasDerivAt
      (fun t : ℝ => ∑ i ∈ Finset.Ico k N,
        ((m + 1).choose (i + 1) : ℝ) * t ^ (i + 1) * (1 - t) ^ (m + 1 - (i + 1)))
      ((m + 1) * (gg m k t - gg m N t)) t := by
  intro N hkN
  induction N, hkN using Nat.le_induction with
  | base =>
    intro _
    simpa using hasDerivAt_const t (0 : ℝ)
  | succ N hkN ih =>
    intro hN
    have h1 := ih (by omega)
    have h2 := hasDerivAt_term m N (by omega) t
    have h3 := h1.add h2
    simp only [Finset.sum_Ico_succ_top hkN]
    convert h3 using 1
    ring

lemma hasDerivAt_tau (m k : ℕ) (hk : k ≤ m) (t : ℝ) :
    HasDerivAt (tau (m + 1) k) ((m + 1) * gg m k t) t := by
  have h := hasDerivAt_partial m k t (m + 1) (by omega) le_rfl
  have hz : gg m (m + 1) t = 0 := by simp [gg]
  rw [hz, sub_zero] at h
  have e : tau (m + 1) k = fun t : ℝ => ∑ i ∈ Finset.Ico k (m + 1),
      ((m + 1).choose (i + 1) : ℝ) * t ^ (i + 1) * (1 - t) ^ (m + 1 - (i + 1)) := by
    funext p; exact tau_eq_sum_Ico m k p
  rw [e]
  exact h

lemma marked_term_eq (m h k : ℕ) (hk : k ≤ m) (t : ℝ) :
    (m + 1) * gg m k t * max (-eta (m + 1) k h) 0 =
      t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) * (2 ^ (m + 1 - k))⁻¹ *
        max ((m : ℝ) + 1 + k - 2 * h) 0 := by
  have hB : (0 : ℝ) < ((m + 1).choose k : ℝ) := by
    exact_mod_cast Nat.choose_pos (by omega)
  have hN : (0 : ℝ) < ((m : ℝ) + 1 - k) := by
    have : (k : ℝ) ≤ m := by exact_mod_cast hk
    linarith
  have h1 : ((m : ℝ) + 1) * (m.choose k : ℝ) = ((m + 1).choose k : ℝ) * ((m : ℝ) + 1 - k) := by
    have := Nat.choose_mul_succ_eq m k
    have e : (m + 1 - k : ℕ) = (m : ℝ) + 1 - k := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have h' : (m.choose k : ℝ) * ((m : ℝ) + 1) =
        ((m + 1).choose k : ℝ) * ((m + 1 - k : ℕ) : ℝ) := by exact_mod_cast this
    rw [e] at h'; linarith
  have hD : (0 : ℝ) < ((m : ℝ) + 1 - k) * ((m + 1).choose k : ℝ) * 2 ^ (m + 1 - k) := by positivity
  have hC : (0 : ℝ) ≤ (h.choose k : ℝ) := Nat.cast_nonneg _
  have hneg : -eta (m + 1) k h = (h.choose k : ℝ) * ((m : ℝ) + 1 + k - 2 * h) /
      (((m : ℝ) + 1 - k) * ((m + 1).choose k : ℝ) * 2 ^ (m + 1 - k)) := by
    unfold eta
    push_cast
    rw [← neg_div]
    congr 1
    ring
  rw [hneg]
  by_cases hx : 0 ≤ (m : ℝ) + 1 + k - 2 * h
  · rw [max_eq_left (by positivity), max_eq_left hx]
    unfold gg
    field_simp
    linear_combination (t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) *
      ((m : ℝ) + 1 + k - 2 * h)) * h1
  · have hx' := not_le.mp hx
    rw [max_eq_right (div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos hC hx'.le) hD.le), max_eq_right hx'.le]
    simp

/-- The derivative of `marked (m + 1) h`: the sum of the cancelled terms. -/
noncomputable def dmark (m h : ℕ) (t : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (m + 1), t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) *
    (2 ^ (m + 1 - k))⁻¹ * max ((m : ℝ) + 1 + k - 2 * h) 0

lemma hasDerivAt_marked (m h : ℕ) (t : ℝ) :
    HasDerivAt (marked (m + 1) h) (dmark m h t) t := by
  have e : marked (m + 1) h = fun p : ℝ => ∑ k ∈ Finset.range (m + 1),
      tau (m + 1) k p * max (-eta (m + 1) k h) 0 := by
    funext p; rfl
  rw [e]
  unfold dmark
  refine HasDerivAt.fun_sum (fun k hk => ?_)
  have hk' : k ≤ m := by simpa [Nat.lt_succ_iff] using hk
  have := (hasDerivAt_tau m k hk' t).mul_const (max (-eta (m + 1) k h) 0)
  rw [marked_term_eq m h k hk' t] at this
  exact this

lemma sum_range_le (G : ℕ → ℝ) (n h : ℕ) (hG0 : ∀ k, 0 ≤ G k) (hz : ∀ k, h < k → G k = 0) :
    ∑ k ∈ Finset.range n, G k ≤ ∑ k ∈ Finset.range (h + 1), G k := by
  by_cases hn : n ≤ h + 1
  · exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hn) (fun k _ _ => hG0 k)
  · push Not at hn
    refine le_of_eq (Finset.sum_subset (Finset.range_mono hn.le) (fun k hk hk' => hz k ?_)).symm
    simpa using hk'

lemma indicator_le (n h k : ℕ) (hh : h ≤ n) (z : ℝ) (hz : 1 ≤ z) :
    (h.choose k : ℝ) * max ((n : ℝ) + k - 2 * h) 0 * z ^ (2 * h) ≤
      n * (h.choose k : ℝ) * z ^ (n + k) := by
  have hz0 : 0 < z := by linarith
  by_cases hk : h < k
  · simp [Nat.choose_eq_zero_of_lt hk]
  · push Not at hk
    have hC : (0 : ℝ) ≤ (h.choose k : ℝ) := Nat.cast_nonneg _
    by_cases hx : (n : ℝ) + k - 2 * h ≤ 0
    · rw [max_eq_right hx]
      simp only [mul_zero, zero_mul]
      positivity
    · have hx' := not_le.mp hx
      rw [max_eq_left hx'.le]
      have h2 : 2 * h ≤ n + k := by
        have : (2 * h : ℝ) < n + k := by linarith
        exact_mod_cast this.le
      have hpow : z ^ (2 * h) ≤ z ^ (n + k) := pow_le_pow_right₀ hz h2
      have hkh : (k : ℝ) ≤ h := by exact_mod_cast hk
      have hhn : (h : ℝ) ≤ n := by exact_mod_cast hh
      have hxn : (n : ℝ) + k - 2 * h ≤ n := by linarith
      calc (h.choose k : ℝ) * ((n : ℝ) + k - 2 * h) * z ^ (2 * h)
          ≤ (h.choose k : ℝ) * n * z ^ (n + k) := by
            apply mul_le_mul (mul_le_mul_of_nonneg_left hxn hC) hpow (by positivity) (by positivity)
        _ = n * (h.choose k : ℝ) * z ^ (n + k) := by ring

lemma sqrt_sq_add (t : ℝ) : Real.sqrt (t ^ 2 + (1 - t) ^ 2) ^ 2 = t ^ 2 + (1 - t) ^ 2 :=
  Real.sq_sqrt (by positivity)

lemma base_sq (t : ℝ) : base t ^ 2 = (1 - t) ^ 2 + 2 * t * base t := by
  unfold base
  have := sqrt_sq_add t
  nlinarith

lemma one_sub_lt_base (t : ℝ) (ht : 0 < t) : 1 - t < base t := by
  unfold base
  have hS := sqrt_sq_add t
  have hS0 := Real.sqrt_nonneg (t ^ 2 + (1 - t) ^ 2)
  by_contra hcon
  push Not at hcon
  nlinarith

lemma term_rw (m k : ℕ) (hk : k ≤ m) (t : ℝ) (ht : 1 - t ≠ 0) :
    t ^ k * (1 - t) ^ (m - k) * (2 ^ (m + 1 - k))⁻¹ =
      (2 ^ (m + 1))⁻¹ * (1 - t)⁻¹ * ((2 * t) ^ k * (1 - t) ^ (m + 1 - k)) := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le hk
  have e1 : k + r - k = r := by omega
  have e2 : k + r + 1 - k = r + 1 := by omega
  rw [e1, e2, mul_pow, show k + r + 1 = k + (r + 1) by ring, pow_add]
  field_simp
  ring

lemma dmark_le (m h : ℕ) (hh : h ≤ m + 1) (t : ℝ) (ht0 : 0 < t) (ht1 : t < 1) :
    dmark m h t ≤ ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base t ^ (m + 1) / (1 - t) := by
  have h1t : 0 < 1 - t := by linarith
  have hbase := one_sub_lt_base t ht0
  have hz1 : 1 ≤ base t / (1 - t) := by
    rw [le_div_iff₀ h1t]
    linarith
  set z := base t / (1 - t) with hzdef
  have hz0 : 0 < z := by linarith
  have hBz : (1 - t) * z = base t := by rw [hzdef]; field_simp
  have hkey : 2 * t * z + (1 - t) = (1 - t) * z ^ 2 := by
    have h2 := base_sq t
    rw [← hBz] at h2
    have : (1 - t) * (2 * t * z + (1 - t)) = (1 - t) * ((1 - t) * z ^ 2) := by
      nlinarith
    exact mul_left_cancel₀ h1t.ne' this
  -- the binomial sum `sum_k C(h,k) (2t)^k (1-t)^(n-k) z^(n+k) = B^n z^(2h)`
  have hbin : ∑ k ∈ Finset.range (h + 1), (h.choose k : ℝ) * (2 * t) ^ k *
      (1 - t) ^ (m + 1 - k) * z ^ (m + 1 + k) = base t ^ (m + 1) * z ^ (2 * h) := by
    have hadd := add_pow (2 * t * z) (1 - t) h
    have hstep : ∑ k ∈ Finset.range (h + 1), (h.choose k : ℝ) * (2 * t) ^ k *
        (1 - t) ^ (m + 1 - k) * z ^ (m + 1 + k) =
        (1 - t) ^ (m + 1 - h) * z ^ (m + 1) * (2 * t * z + (1 - t)) ^ h := by
      rw [hadd, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun k hk => ?_)
      have hk' : k ≤ h := by simpa [Nat.lt_succ_iff] using hk
      have e : m + 1 - k = (m + 1 - h) + (h - k) := by omega
      rw [e, pow_add, pow_add, mul_pow]
      ring
    rw [hstep, hkey, mul_pow, ← pow_mul, show 2 * h = 2 * h from rfl]
    have e2 : (1 - t) ^ (m + 1 - h) * z ^ (m + 1) * ((1 - t) ^ h * z ^ (2 * h)) =
        ((1 - t) ^ (m + 1 - h) * (1 - t) ^ h) * z ^ (m + 1) * z ^ (2 * h) := by ring
    rw [e2, ← pow_add, Nat.sub_add_cancel hh, ← hBz, mul_pow]
  have hG0 : ∀ k : ℕ, 0 ≤ (h.choose k : ℝ) * (2 * t) ^ k * (1 - t) ^ (m + 1 - k) *
      z ^ (m + 1 + k) := fun k => by positivity
  have hGz : ∀ k : ℕ, h < k → (h.choose k : ℝ) * (2 * t) ^ k * (1 - t) ^ (m + 1 - k) *
      z ^ (m + 1 + k) = 0 := fun k hk => by simp [Nat.choose_eq_zero_of_lt hk]
  have hc : 0 ≤ (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ := by positivity
  have hterm : ∀ k ∈ Finset.range (m + 1),
      t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) * (2 ^ (m + 1 - k))⁻¹ *
        max ((m : ℝ) + 1 + k - 2 * h) 0 * z ^ (2 * h) ≤
      (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * (((m : ℝ) + 1) * ((h.choose k : ℝ) * (2 * t) ^ k *
        (1 - t) ^ (m + 1 - k) * z ^ (m + 1 + k))) := by
    intro k hk
    have hk' : k ≤ m := by simpa [Nat.lt_succ_iff] using hk
    have hi := indicator_le (m + 1) h k hh z hz1
    push_cast at hi
    have hr := term_rw m k hk' t h1t.ne'
    calc t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) * (2 ^ (m + 1 - k))⁻¹ *
          max ((m : ℝ) + 1 + k - 2 * h) 0 * z ^ (2 * h)
        = (t ^ k * (1 - t) ^ (m - k) * (2 ^ (m + 1 - k))⁻¹) *
          ((h.choose k : ℝ) * max ((m : ℝ) + 1 + k - 2 * h) 0 * z ^ (2 * h)) := by ring
      _ = ((2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * ((2 * t) ^ k * (1 - t) ^ (m + 1 - k))) *
          ((h.choose k : ℝ) * max ((m : ℝ) + 1 + k - 2 * h) 0 * z ^ (2 * h)) := by rw [hr]
      _ ≤ ((2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * ((2 * t) ^ k * (1 - t) ^ (m + 1 - k))) *
          (((m : ℝ) + 1) * (h.choose k : ℝ) * z ^ (m + 1 + k)) :=
        mul_le_mul_of_nonneg_left hi (by positivity)
      _ = _ := by ring
  have hmul : dmark m h t * z ^ (2 * h) ≤
      (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * (((m : ℝ) + 1) * (base t ^ (m + 1) * z ^ (2 * h))) := by
    unfold dmark
    rw [Finset.sum_mul]
    calc ∑ k ∈ Finset.range (m + 1), t ^ k * (1 - t) ^ (m - k) * (h.choose k : ℝ) *
            (2 ^ (m + 1 - k))⁻¹ * max ((m : ℝ) + 1 + k - 2 * h) 0 * z ^ (2 * h)
        ≤ ∑ k ∈ Finset.range (m + 1), (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ *
            (((m : ℝ) + 1) * ((h.choose k : ℝ) * (2 * t) ^ k * (1 - t) ^ (m + 1 - k) *
              z ^ (m + 1 + k))) := Finset.sum_le_sum hterm
      _ = (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * (((m : ℝ) + 1) * ∑ k ∈ Finset.range (m + 1),
            ((h.choose k : ℝ) * (2 * t) ^ k * (1 - t) ^ (m + 1 - k) * z ^ (m + 1 + k))) := by
          rw [← Finset.mul_sum, ← Finset.mul_sum]
      _ ≤ (2 ^ (m + 1) : ℝ)⁻¹ * (1 - t)⁻¹ * (((m : ℝ) + 1) * ∑ k ∈ Finset.range (h + 1),
            ((h.choose k : ℝ) * (2 * t) ^ k * (1 - t) ^ (m + 1 - k) * z ^ (m + 1 + k))) := by
          refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ (by positivity)) hc
          exact sum_range_le _ (m + 1) h hG0 hGz
      _ = _ := by rw [hbin]
  have hzpos : 0 < z ^ (2 * h) := by positivity
  refine le_of_mul_le_mul_right ?_ hzpos
  refine hmul.trans (le_of_eq ?_)
  rw [div_eq_mul_inv]
  ring

lemma base_mono (c p : ℝ) (hc : 0 ≤ c) (hcp : c ≤ p) : base c ≤ base p := by
  unfold base
  have hSp := sqrt_sq_add p
  have hSp0 := Real.sqrt_nonneg (p ^ 2 + (1 - p) ^ 2)
  have hp0 : 0 ≤ p := hc.trans hcp
  have h1p : 1 - p ≤ Real.sqrt (p ^ 2 + (1 - p) ^ 2) := by
    by_contra hcon
    push Not at hcon
    nlinarith
  have hpc : 0 ≤ p - c := by linarith
  have key : Real.sqrt (c ^ 2 + (1 - c) ^ 2) ≤
      Real.sqrt (p ^ 2 + (1 - p) ^ 2) + (p - c) := by
    rw [Real.sqrt_le_iff]
    refine ⟨by linarith, ?_⟩
    nlinarith [mul_nonneg hpc (by linarith : (0 : ℝ) ≤ 2 * Real.sqrt (p ^ 2 + (1 - p) ^ 2) -
      (2 - c - 3 * p))]
  linarith

lemma tau_zero (n k : ℕ) : tau n k 0 = 0 := by
  unfold tau
  refine Finset.sum_eq_zero (fun j hj => ?_)
  have : j ≠ 0 := by
    have := (Finset.mem_filter.mp hj).2
    omega
  simp [this]

lemma marked_zero (n h : ℕ) : marked n h 0 = 0 := by
  unfold marked
  simp [tau_zero]

lemma marked_le_succ (m h : ℕ) (hh : h ≤ m + 1) (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) :
    marked (m + 1) h p ≤ (((m + 1 : ℕ) : ℝ) * p / (1 - p)) * (2 ^ (m + 1))⁻¹ *
      base p ^ (m + 1) := by
  have hcont : ContinuousOn (marked (m + 1) h) (Set.Icc 0 p) :=
    fun x _ => (hasDerivAt_marked m h x).continuousAt.continuousWithinAt
  obtain ⟨c, hc, hcd⟩ := exists_hasDerivAt_eq_slope (marked (m + 1) h) (dmark m h) hp0 hcont
    (fun x _ => hasDerivAt_marked m h x)
  rw [marked_zero, sub_zero, sub_zero] at hcd
  have hmarked : marked (m + 1) h p = p * dmark m h c := by
    rw [hcd]; field_simp
  have hc0 : 0 < c := hc.1
  have hcp : c < p := hc.2
  have hb := dmark_le m h hh c hc0 (by linarith)
  have hbm := base_mono c p hc0.le hcp.le
  have hb0 : 0 ≤ base c := by unfold base; positivity
  have h1 : base c ^ (m + 1) ≤ base p ^ (m + 1) := pow_le_pow_left₀ hb0 hbm _
  have h2 : ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base c ^ (m + 1) / (1 - c) ≤
      ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base p ^ (m + 1) / (1 - p) := by
    have h1p : 0 < 1 - p := by linarith
    have h1c : 0 < 1 - c := by linarith
    have hbp0 : 0 ≤ base p := hb0.trans hbm
    calc ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base c ^ (m + 1) / (1 - c)
        ≤ ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base p ^ (m + 1) / (1 - c) := by
          gcongr
      _ ≤ ((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base p ^ (m + 1) / (1 - p) := by
          apply div_le_div_of_nonneg_left (mul_nonneg (mul_nonneg (by positivity) (by positivity))
            (pow_nonneg hbp0 _)) h1p (by linarith)
  rw [hmarked]
  calc p * dmark m h c ≤ p * (((m : ℝ) + 1) * (2 ^ (m + 1))⁻¹ * base p ^ (m + 1) / (1 - p)) :=
        mul_le_mul_of_nonneg_left (hb.trans h2) hp0.le
    _ = _ := by push_cast; ring

lemma marked_le (n : ℕ) (hn : 1 ≤ n) (h : ℕ) (hh : h ≤ n) (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) :
    marked n h p ≤ (n * p / (1 - p)) * (2 ^ n)⁻¹ * base p ^ n := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n ≠ 0)
  exact marked_le_succ m h hh p hp0 hp1

lemma discounted_le (n : ℕ) (hn : 1 ≤ n) (h : ℕ) (hh : h ≤ n) :
    (487 / 500 : ℝ) ^ n * marked n h (1 / 7) ≤ n * (99 / 100 : ℝ) ^ n / (6 * 2 ^ n) := by
  have hm := marked_le n hn h hh (1 / 7) (by norm_num) (by norm_num)
  have hS : Real.sqrt ((1 / 7 : ℝ) ^ 2 + (1 - 1 / 7) ^ 2) ≤ 61 / 70 := by
    rw [Real.sqrt_le_iff]
    constructor <;> norm_num
  have hB : base (1 / 7) ≤ 71 / 70 := by unfold base; linarith
  have hB0 : 0 ≤ base (1 / 7) := by unfold base; positivity
  have hrB : (487 / 500 : ℝ) * base (1 / 7) ≤ 99 / 100 := by nlinarith
  have hpow : ((487 / 500 : ℝ) * base (1 / 7)) ^ n ≤ (99 / 100 : ℝ) ^ n :=
    pow_le_pow_left₀ (by positivity) hrB n
  have h2n : (0 : ℝ) < 2 ^ n := by positivity
  calc (487 / 500 : ℝ) ^ n * marked n h (1 / 7)
      ≤ (487 / 500 : ℝ) ^ n * ((n * (1 / 7) / (1 - 1 / 7)) * (2 ^ n)⁻¹ * base (1 / 7) ^ n) :=
        mul_le_mul_of_nonneg_left hm (by positivity)
    _ = (n / 6) * (2 ^ n)⁻¹ * ((487 / 500 : ℝ) * base (1 / 7)) ^ n := by
        rw [mul_pow]; norm_num; ring
    _ ≤ (n / 6) * (2 ^ n)⁻¹ * (99 / 100 : ℝ) ^ n := by gcongr
    _ = n * (99 / 100 : ℝ) ^ n / (6 * 2 ^ n) := by field_simp

theorem claim : statement :=
  ⟨fun n hn h hh p hp0 hp1 => marked_le n hn h hh p hp0 hp1, discounted_le⟩

end Collatz.L10420
