/-
Collatz/G0Cycles/L2976_ClosedProductDepthMassHeight/Proof.lean -- proof of
claim L2976.

Wiki claim: wiki/theory/g0_cycles/L2976_closed_product_depth_mass_height (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Product bound: the logarithm of the label ratios telescopes around the
  closed cycle, which gives `sum over odd rows of log (1 + c/(mu x_i)) =
  log (2^A/mu^K)`; each odd summand is below `c/(mu m)` and the total is
  above `D/2^A`, so `m < c K 2^A/(mu D)` (`productBound_claim`).
* Affine unrolling: for `mu = 3` the normalized label
  `w_i = x_i 2^i/3^(k_i)` is nondecreasing and rises by `c 2^i/3^(k_i+1)`
  at each odd row (`w_succ`), with `w_A = m 2^A/3^K` for a minimum-rooted
  source; summing over odd rows by the position map `t -> B_t` gives
  `3 m (2^A/3^K - 1) = c sum_t 2^(B_t)/3^t` (`sum_odd_eq`).
* Depth mass: `t -> A t mod K` permutes `0..K-1` (`gcd(A,K) = 1`), and the
  odd positions satisfy `2^(B_t)/3^t` between `2^(-n)/2` and
  `(2^A/3^K) 2^(-n)` (`pos_lower`, `pos_upper`), which yields the bounds on
  `m` in terms of `M`.
* Phase bound: `x_i <= (3^k_i/2^i) m 2^A/3^K` from `w_i <= w_A`, and
  `m < 2^A M/(3D)`.
* Clearing: the scaled data are again depth data and every bound is linear
  in the forcing.
-/
import Collatz.G0Cycles.L2976_ClosedProductDepthMassHeight.Statement

namespace Collatz.L2976

/-! Product bound -/

theorem oddCount_succ (b : ℕ → Bool) (i : ℕ) :
    oddCount b (i + 1) = oddCount b i + if b i = true then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : b i = true
  · simp [h]
  · simp [h]

theorem oddCount_eq_sum (b : ℕ → Bool) (i : ℕ) :
    oddCount b i = ∑ j ∈ Finset.range i, if b j = true then 1 else 0 := by
  unfold oddCount
  rw [Finset.card_filter]

theorem log_telescope {mu : ℕ} {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool}
    (h : IsClosedSource mu c A K x b) :
    ∑ i ∈ Finset.range A, (Real.log (x (i + 1)) - Real.log (x i)) = 0 := by
  obtain ⟨_, _, _, _, hpos, hper, _, _, _⟩ := h
  rw [Finset.sum_range_sub (fun i => Real.log (x i))]
  have := hper 0
  simp only [zero_add] at this
  rw [this]; ring

theorem productBound_claim : productBoundClaim := by
  intro mu c A K x b m h hmin hD
  have h' := h
  obtain ⟨hodd, hmu3, hc, hA, hpos, hper, hbper, hK, hrow⟩ := h'
  obtain ⟨hmle, i0, hi0⟩ := hmin
  have hmpos : 0 < m := hi0 ▸ hpos i0
  have hmu : (3 : ℝ) ≤ mu := by exact_mod_cast hmu3
  have hmupos : (0 : ℝ) < mu := by linarith
  -- the summands
  set u : ℕ → ℝ := fun i => c / (mu * x i) with hu
  have hupos : ∀ i, 0 < u i := fun i => by
    have := hpos i
    simp only [hu]; positivity
  have hrowlog : ∀ i, Real.log (x (i + 1)) - Real.log (x i) =
      (if b i = true then Real.log (1 + u i) else 0) +
        (if b i = true then Real.log mu else 0) - Real.log 2 := by
    intro i
    have hxi := hpos i
    by_cases hb : b i = true
    · simp only [hb, ite_true]
      rw [hrow i]
      simp only [hb, ite_true]
      have : ((mu : ℝ) * x i + c) / 2 = x i * (mu * (1 + u i)) / 2 := by
        simp only [hu]; field_simp
      rw [this, Real.log_div (by positivity) (by norm_num),
        Real.log_mul (by positivity) (by positivity),
        Real.log_mul (by positivity) (by have := hupos i; positivity)]
      ring
    · simp only [hb]
      simp only [Bool.not_eq_true] at hb
      rw [hrow i]
      simp only [hb, Bool.false_eq_true, ite_false]
      rw [Real.log_div (by positivity) (by norm_num)]
      ring
  have hsum := log_telescope h
  simp only [hrowlog, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
  have hsumK : ∑ i ∈ Finset.range A, (if b i = true then Real.log mu else 0) =
      K * Real.log mu := by
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, hK]
    rfl
  rw [hsumK] at hsum
  have hS : ∑ i ∈ Finset.range A, (if b i = true then Real.log (1 + u i) else 0) =
      A * Real.log 2 - K * Real.log mu := by linarith
  rw [← Finset.sum_filter] at hS
  -- R > 1
  have hR : (mu : ℝ) ^ K < 2 ^ A := by
    have := hD; unfold denom at this; linarith
  have hlogR : Real.log (2 ^ A / (mu : ℝ) ^ K) = A * Real.log 2 - K * Real.log mu := by
    rw [Real.log_div (by positivity) (by positivity), Real.log_pow, Real.log_pow]
  have hRpos : 0 < (2 : ℝ) ^ A / (mu : ℝ) ^ K := by positivity
  have hR1 : 1 < (2 : ℝ) ^ A / (mu : ℝ) ^ K := by
    rw [lt_div_iff₀ (by positivity)]; linarith
  have hlogRpos : 0 < Real.log ((2 : ℝ) ^ A / (mu : ℝ) ^ K) := Real.log_pos hR1
  have hne : (Finset.filter (fun i => b i = true) (Finset.range A)).Nonempty := by
    by_contra hne
    rw [Finset.not_nonempty_iff_eq_empty] at hne
    rw [hne, Finset.sum_empty] at hS
    linarith
  have hlt : ∑ i ∈ Finset.filter (fun i => b i = true) (Finset.range A),
      Real.log (1 + u i) <
      ∑ _i ∈ Finset.filter (fun i => b i = true) (Finset.range A), c / (mu * m) := by
    apply Finset.sum_lt_sum_of_nonempty hne
    intro i _
    calc Real.log (1 + u i) < u i := by
          have := Real.log_lt_sub_one_of_pos (x := 1 + u i) (by linarith [hupos i])
            (by linarith [hupos i])
          linarith
      _ ≤ c / (mu * m) := by
        simp only [hu]
        apply div_le_div_of_nonneg_left hc.le (by positivity)
        exact mul_le_mul_of_nonneg_left (hmle i) hmupos.le
  rw [Finset.sum_const, nsmul_eq_mul, hS] at hlt
  have hcard : ((Finset.filter (fun i => b i = true) (Finset.range A)).card : ℝ) = K := by
    rw [hK]; rfl
  rw [hcard] at hlt
  have hge := Real.one_sub_inv_le_log_of_pos hRpos
  have hinv : 1 - ((2 : ℝ) ^ A / (mu : ℝ) ^ K)⁻¹ = denom A K mu / 2 ^ A := by
    unfold denom; field_simp
  rw [hinv, hlogR] at hge
  have h2 : denom A K mu / 2 ^ A < K * (c / (mu * m)) := by linarith
  unfold productBound
  have hKpos : (0 : ℝ) < K := by
    have := hne.card_pos
    have h2 : K = (Finset.filter (fun i => b i = true) (Finset.range A)).card := hK
    rw [← h2] at this; exact_mod_cast this
  rw [lt_div_iff₀ (by positivity)]
  rw [div_lt_iff₀ (by positivity)] at h2
  have : K * (c / (mu * m)) * 2 ^ A * (mu * m) = c * K * 2 ^ A := by
    field_simp
  have h3 := mul_lt_mul_of_pos_right h2 (by positivity : (0 : ℝ) < mu * m)
  linarith

/-! Odd positions -/

theorem oddCount_mono (b : ℕ → Bool) {i j : ℕ} (h : i ≤ j) :
    oddCount b i ≤ oddCount b j :=
  Finset.card_le_card (Finset.filter_subset_filter _ (Finset.range_mono h))

theorem oddCount_lt {b : ℕ → Bool} {i j : ℕ} (hb : b i = true) (h : i < j) :
    oddCount b i < oddCount b j := by
  have h1 := oddCount_succ b i
  simp only [hb, ite_true] at h1
  have h2 : i + 1 ≤ j := h
  have := oddCount_mono b h2
  omega

theorem eq_of_oddCount_eq {b : ℕ → Bool} {i j : ℕ} (hi : b i = true) (hj : b j = true)
    (h : oddCount b i = oddCount b j) : i = j := by
  rcases lt_trichotomy i j with hij | hij | hij
  · have := oddCount_lt hi hij; omega
  · exact hij
  · have := oddCount_lt hj hij; omega

theorem sum_odd_eq {A K : ℕ} {b : ℕ → Bool} {B : ℕ → ℕ} (hK : K = oddCount b A)
    (hB : ∀ t, t ≤ K → b (B t) = true ∧ oddCount b (B t) = t) (g : ℕ → ℕ → ℝ) :
    ∑ i ∈ Finset.range A, (if b i = true then g i (oddCount b i) else 0) =
      ∑ t ∈ Finset.range K, g (B t) t := by
  rw [← Finset.sum_filter]
  symm
  refine Finset.sum_bij (fun t _ => B t) ?_ ?_ ?_ ?_
  · intro t ht
    have htK := Finset.mem_range.mp ht
    obtain ⟨h1, h2⟩ := hB t htK.le
    rw [Finset.mem_filter, Finset.mem_range]
    refine ⟨?_, h1⟩
    by_contra hge
    have := oddCount_mono b (not_lt.mp hge)
    omega
  · intro t ht t' ht' h
    have htK := Finset.mem_range.mp ht
    have htK' := Finset.mem_range.mp ht'
    have e := congrArg (oddCount b) h
    rw [(hB t htK.le).2, (hB t' htK'.le).2] at e
    exact e
  · intro i hi
    rw [Finset.mem_filter, Finset.mem_range] at hi
    have hlt := oddCount_lt hi.2 hi.1
    rw [← hK] at hlt
    refine ⟨oddCount b i, Finset.mem_range.mpr hlt, ?_⟩
    obtain ⟨h1, h2⟩ := hB (oddCount b i) hlt.le
    exact eq_of_oddCount_eq h1 hi.2 h2
  · intro t ht
    have htK := Finset.mem_range.mp ht
    rw [(hB t htK.le).2]

/-! Affine unrolling for `mu = 3` -/

/-- The normalized label `x_i 2^i / 3^(k_i)`. -/
noncomputable def wseq (x : ℕ → ℝ) (b : ℕ → Bool) (i : ℕ) : ℝ :=
  x i * 2 ^ i / 3 ^ oddCount b i

theorem wseq_succ {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool}
    (h : IsClosedSource 3 c A K x b) (i : ℕ) :
    wseq x b (i + 1) = wseq x b i +
      if b i = true then c * 2 ^ i / 3 ^ (oddCount b i + 1) else 0 := by
  obtain ⟨_, _, _, _, _, _, _, _, hrow⟩ := h
  unfold wseq
  rw [oddCount_succ, hrow i]
  by_cases hb : b i = true
  · simp only [hb, ite_true]
    push_cast
    field_simp
    ring
  · simp only [Bool.not_eq_true] at hb
    simp only [hb, Bool.false_eq_true, ite_false, add_zero]
    field_simp
    ring

theorem wseq_sum {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool}
    (h : IsClosedSource 3 c A K x b) :
    wseq x b A - wseq x b 0 =
      ∑ i ∈ Finset.range A, (if b i = true then c * 2 ^ i / 3 ^ (oddCount b i + 1) else 0) := by
  rw [← Finset.sum_range_sub (wseq x b)]
  exact Finset.sum_congr rfl fun i _ => by rw [wseq_succ h i]; ring

theorem wseq_mono {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool}
    (h : IsClosedSource 3 c A K x b) : Monotone (wseq x b) := by
  apply monotone_nat_of_le_succ
  intro i
  rw [wseq_succ h i]
  have hc := h.2.2.1
  have : 0 ≤ if b i = true then c * 2 ^ i / 3 ^ (oddCount b i + 1) else 0 := by
    split_ifs
    · positivity
    · exact le_rfl
  linarith

theorem wseq_zero {x : ℕ → ℝ} {b : ℕ → Bool} : wseq x b 0 = x 0 := by
  simp [wseq, oddCount]

theorem wseq_A {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool}
    (h : IsClosedSource 3 c A K x b) : wseq x b A = x 0 * (2 ^ A / 3 ^ K) := by
  have hper := h.2.2.2.2.2.1 0
  have hK := h.2.2.2.2.2.2.2.1
  simp only [zero_add] at hper
  unfold wseq
  rw [hper, ← hK]
  ring

/-! Floor-position bounds -/

theorem pos_lower {A K t : ℕ} (hK : 0 < K) (hD : 3 ^ K < 2 ^ A) :
    3 ^ t < 2 ^ (A * t / K + 1) := by
  by_contra hcon
  rw [not_lt] at hcon
  have hdiv := Nat.div_add_mod (A * t) K
  have hr := Nat.mod_lt (A * t) hK
  have h1 : (2 ^ (A * t / K + 1)) ^ K ≤ (3 ^ t) ^ K := Nat.pow_le_pow_left hcon K
  have h2 : (3 ^ t) ^ K ≤ 2 ^ (A * t) := by
    calc (3 ^ t) ^ K = (3 ^ K) ^ t := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≤ (2 ^ A) ^ t := Nat.pow_le_pow_left hD.le t
      _ = 2 ^ (A * t) := by rw [← pow_mul]
  have h3 : 2 ^ (K * (A * t / K + 1)) ≤ 2 ^ (A * t) := by
    have e : 2 ^ (K * (A * t / K + 1)) = (2 ^ (A * t / K + 1)) ^ K := by
      rw [← pow_mul, mul_comm]
    rw [e]
    exact h1.trans h2
  have h4 := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 2)).mp h3
  nlinarith

theorem pos_upper {A K t : ℕ} (hD : 3 ^ K < 2 ^ A) (ht : t < K) :
    2 ^ (A * t / K) * 3 ^ K < 2 ^ A * 3 ^ t := by
  by_contra hcon
  rw [not_lt] at hcon
  obtain ⟨s, hs⟩ : ∃ s, K = t + s := ⟨K - t, by omega⟩
  have hs1 : s ≠ 0 := by omega
  have h1 : (2 ^ A * 3 ^ t) ^ K ≤ (2 ^ (A * t / K) * 3 ^ K) ^ K := Nat.pow_le_pow_left hcon K
  have hq : A * t / K * K ≤ A * t := Nat.div_mul_le_self _ _
  have h2 : 2 ^ (A * t / K * K) ≤ 2 ^ (A * t) := Nat.pow_le_pow_right (by norm_num) hq
  have h3 : 2 ^ (A * t) * 2 ^ (A * s) * 3 ^ (t * K) ≤ 2 ^ (A * t) * 3 ^ (t * K) * 3 ^ (s * K) := by
    have e1 : (2 ^ A * 3 ^ t) ^ K = 2 ^ (A * t) * 2 ^ (A * s) * 3 ^ (t * K) := by
      rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_add]
      congr 2
      rw [hs]; ring
    have e2 : (2 ^ (A * t / K) * 3 ^ K) ^ K = 2 ^ (A * t / K * K) * 3 ^ (t * K) * 3 ^ (s * K) := by
      have e3 : K * K = t * K + s * K := by rw [← add_mul, ← hs]
      rw [mul_pow, ← pow_mul, ← pow_mul, e3, pow_add, mul_assoc]
    rw [e1, e2] at h1
    calc _ ≤ _ := h1
      _ ≤ _ := by gcongr
  have h4 : 2 ^ (A * s) ≤ 3 ^ (s * K) := by
    have hp : 0 < 2 ^ (A * t) * 3 ^ (t * K) := by positivity
    have : (2 ^ (A * t) * 3 ^ (t * K)) * 2 ^ (A * s) ≤ (2 ^ (A * t) * 3 ^ (t * K)) * 3 ^ (s * K) := by
      calc _ = 2 ^ (A * t) * 2 ^ (A * s) * 3 ^ (t * K) := by ring
        _ ≤ _ := h3
        _ = _ := by ring
    exact Nat.le_of_mul_le_mul_left this hp
  have h5 : 3 ^ (s * K) < 2 ^ (A * s) := by
    rw [mul_comm s K, pow_mul, pow_mul]
    exact Nat.pow_lt_pow_left hD hs1
  omega

/-! The permutation `t -> A t mod K` -/

theorem sum_perm {A K : ℕ} (hg : Nat.gcd A K = 1) (hK : 0 < K) (f : ℕ → ℝ) :
    ∑ t ∈ Finset.range K, f (A * t % K) = ∑ r ∈ Finset.range K, f r := by
  have hinj : Set.InjOn (fun t => A * t % K) (Finset.range K : Set ℕ) := by
    intro t ht t' ht' h
    have ht1 := Finset.mem_range.mp (Finset.mem_coe.mp ht)
    have ht2 := Finset.mem_range.mp (Finset.mem_coe.mp ht')
    have h1 : A * t ≡ A * t' [MOD K] := h
    have h2 : t ≡ t' [MOD K] := Nat.ModEq.cancel_left_of_coprime (by rwa [Nat.gcd_comm]) h1
    have h3 : t % K = t' % K := h2
    rwa [Nat.mod_eq_of_lt ht1, Nat.mod_eq_of_lt ht2] at h3
  have himg : (Finset.range K).image (fun t => A * t % K) = Finset.range K := by
    apply Finset.eq_of_subset_of_card_le
    · intro r hr
      obtain ⟨t, _, rfl⟩ := Finset.mem_image.mp hr
      exact Finset.mem_range.mpr (Nat.mod_lt _ hK)
    · rw [Finset.card_image_of_injOn hinj]
  rw [← Finset.sum_image (f := f) hinj, himg]

/-! Depth-mass bounds -/

theorem massSum_le {K : ℕ} {n : ℕ → ℤ} (hn : ∀ r, r < K → 0 ≤ n r) :
    massSum K n ≤ K := by
  unfold massSum
  calc ∑ r ∈ Finset.range K, (2 : ℝ) ^ (-n r) ≤ ∑ _r ∈ Finset.range K, (1 : ℝ) :=
        Finset.sum_le_sum fun r hr =>
          zpow_le_one_of_nonpos₀ (by norm_num) (by linarith [hn r (Finset.mem_range.mp hr)])
    _ = K := by simp

theorem depth_bounds {c : ℝ} {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool} {m : ℝ}
    {B : ℕ → ℕ} {n : ℕ → ℤ} (h : IsDepthData c A K x b m B n) :
    heightBounds c A K x b m (massSum K n) := by
  obtain ⟨hS, hmin, hg, hD, hx0, hb0, hB, hBn, hn⟩ := h
  have hS' := hS
  obtain ⟨_, _, hc, hA, hpos, hper, hbper, hK, hrow⟩ := hS'
  have hDN : 3 ^ K < 2 ^ A := by
    have : (3 : ℝ) ^ K < 2 ^ A := by unfold denom at hD; push_cast at hD; linarith
    exact_mod_cast this
  have hK0 : 0 < K := by
    have := oddCount_lt (b := b) hb0 hA
    have h0 : oddCount b 0 = 0 := by simp [oddCount]
    omega
  have hP : (0 : ℝ) < 3 ^ K := by positivity
  have hQ : (0 : ℝ) < 2 ^ A := by positivity
  have hDeq : denom A K 3 = 2 ^ A - 3 ^ K := by unfold denom; push_cast; ring
  rw [hDeq] at hD
  set M := massSum K n with hM
  -- the sum identity
  have hsumT : m * (2 ^ A - 3 ^ K) = 3 ^ K * ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) := by
    have h1 := wseq_sum hS
    rw [wseq_A hS, wseq_zero, hx0] at h1
    have h2 := sum_odd_eq hK hB (fun i k => c * 2 ^ i / 3 ^ (k + 1))
    rw [h2] at h1
    have : m * (2 ^ A - 3 ^ K) = 3 ^ K * (m * (2 ^ A / 3 ^ K) - m) := by
      field_simp
    rw [this, h1]
  -- the per-term estimates
  set e : ℕ → ℝ := fun t => (2 : ℝ) ^ (-n (A * t % K)) with he
  have hepos : ∀ t, 0 < e t := fun t => by simp only [he]; positivity
  have hele : ∀ t, t < K → e t ≤ 1 := fun t ht => by
    have hr : A * t % K < K := Nat.mod_lt _ hK0
    exact zpow_le_one_of_nonpos₀ (by norm_num) (by linarith [hn _ hr])
  have hterm : ∀ t, t < K → c * 2 ^ B t / 3 ^ (t + 1) =
      c / 3 * ((2 : ℝ) ^ (A * t / K) / 3 ^ t) * e t := by
    intro t ht
    have h1 := hBn t ht.le
    have h2 : (2 : ℝ) ^ B t = 2 ^ (A * t / K) * e t := by
      have : (2 : ℝ) ^ (B t : ℤ) = 2 ^ (((A * t / K : ℕ) : ℤ) - n (A * t % K)) := by rw [h1]
      rw [zpow_natCast, sub_eq_add_neg, zpow_add₀ (by norm_num), zpow_natCast] at this
      exact this
    rw [h2]
    field_simp
    ring
  have hlow : ∀ t, t < K → (1 / 2 : ℝ) < (2 : ℝ) ^ (A * t / K) / 3 ^ t := by
    intro t ht
    have := pos_lower (t := t) hK0 hDN
    have h : (3 : ℝ) ^ t < 2 ^ (A * t / K + 1) := by exact_mod_cast this
    rw [lt_div_iff₀ (by positivity)]
    rw [pow_succ] at h
    linarith
  have hup : ∀ t, t < K → (2 : ℝ) ^ (A * t / K) / 3 ^ t < 2 ^ A / 3 ^ K := by
    intro t ht
    have := pos_upper hDN ht
    have h : (2 : ℝ) ^ (A * t / K) * 3 ^ K < 2 ^ A * 3 ^ t := by exact_mod_cast this
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    exact h
  have hne : (Finset.range K).Nonempty := Finset.nonempty_range_iff.mpr hK0.ne'
  have hMe : ∑ t ∈ Finset.range K, e t = M := sum_perm hg hK0 (fun r => (2 : ℝ) ^ (-n r))
  have hSlow : c / 6 * M < ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) := by
    have : ∑ t ∈ Finset.range K, (c / 3 * (1 / 2) * e t) <
        ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) := by
      apply Finset.sum_lt_sum_of_nonempty hne
      intro t ht
      have ht' := Finset.mem_range.mp ht
      rw [hterm t ht']
      have h5 := mul_lt_mul_of_pos_left (hlow t ht')
        (mul_pos (by positivity : 0 < c / 3) (hepos t))
      linarith
    rw [← Finset.mul_sum, hMe] at this
    linarith
  have hSup : ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) < c / 3 * (2 ^ A / 3 ^ K) * M := by
    have : ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) <
        ∑ t ∈ Finset.range K, (c / 3 * (2 ^ A / 3 ^ K) * e t) := by
      apply Finset.sum_lt_sum_of_nonempty hne
      intro t ht
      have ht' := Finset.mem_range.mp ht
      rw [hterm t ht']
      have h5 := mul_lt_mul_of_pos_left (hup t ht')
        (mul_pos (by positivity : 0 < c / 3) (hepos t))
      linarith
    rw [← Finset.mul_sum, hMe] at this
    exact this
  have hDpos : 0 < denom A K 3 := by rw [hDeq]; exact hD
  have hlowm : lowerBound c A K M < m := by
    unfold lowerBound
    rw [hDeq, div_lt_iff₀ (by linarith)]
    have : 3 ^ K * (c / 6 * M) < 3 ^ K * ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) :=
      mul_lt_mul_of_pos_left hSlow hP
    nlinarith
  have hupm : m < upperBound c A K M := by
    unfold upperBound
    rw [hDeq, lt_div_iff₀ (by linarith)]
    have : 3 ^ K * ∑ t ∈ Finset.range K, c * 2 ^ B t / 3 ^ (t + 1) <
        3 ^ K * (c / 3 * (2 ^ A / 3 ^ K) * M) := mul_lt_mul_of_pos_left hSup hP
    have e2 : (3 : ℝ) ^ K * (c / 3 * (2 ^ A / 3 ^ K) * M) = c * 2 ^ A * M / 3 := by
      field_simp
    nlinarith
  refine ⟨hlowm, hupm, ?_, ?_⟩
  · unfold upperBound coarseBound
    apply div_le_div_of_nonneg_right _ (by positivity)
    have := massSum_le (K := K) hn
    have : 0 < c * 2 ^ A := by positivity
    nlinarith
  · intro i hi
    have hwi : wseq x b i ≤ wseq x b A := wseq_mono hS hi.le
    rw [wseq_A hS, hx0] at hwi
    have hxi : x i = wseq x b i * (3 ^ oddCount b i / 2 ^ i) := by
      unfold wseq; field_simp
    unfold phaseBound
    rw [hxi]
    have hf : 0 < (3 : ℝ) ^ oddCount b i / 2 ^ i := by positivity
    have : m * (2 ^ A / 3 ^ K) < upperBound c A K M * (2 ^ A / 3 ^ K) :=
      mul_lt_mul_of_pos_right hupm (by positivity)
    have h3 := mul_le_mul_of_nonneg_right hwi hf.le
    have h4 := mul_lt_mul_of_pos_right this hf
    nlinarith

/-! Literal clearing and the claim -/

theorem depthData_clear {A K : ℕ} {x : ℕ → ℝ} {b : ℕ → Bool} {m : ℝ} {B : ℕ → ℕ}
    {n : ℕ → ℤ} (h : IsDepthData 1 A K x b m B n) {q : ℝ} (hq : 0 < q) :
    IsDepthData (q * 1) A K (fun i => q * x i) b (q * m) B n := by
  obtain ⟨hS, hmin, hg, hD, hx0, hb0, hB, hBn, hn⟩ := h
  obtain ⟨hodd, hmu3, hc, hA, hpos, hper, hbper, hK, hrow⟩ := hS
  obtain ⟨hmle, i0, hi0⟩ := hmin
  refine ⟨⟨hodd, hmu3, by positivity, hA, fun i => by have := hpos i; positivity,
    fun i => by simp only [hper i], hbper, hK, fun i => ?_⟩, ⟨fun i => ?_, i0, ?_⟩, hg, hD,
    ?_, hb0, hB, hBn, hn⟩
  · simp only [hrow i]
    split_ifs <;> ring
  · exact mul_le_mul_of_nonneg_left (hmle i) hq.le
  · simp only [hi0]
  · simp only [hx0]

theorem claim : statement := by
  refine ⟨productBound_claim, fun A K x b m B n h => depth_bounds h, ?_⟩
  intro A K x b m B n h q hq
  have hc := depthData_clear h hq
  refine ⟨hc, ?_, depth_bounds hc, ?_, ?_, ?_, ?_, ?_⟩
  · obtain ⟨hS, hmin, hg, hD, _⟩ := hc
    exact productBound_claim 3 (q * 1) A K _ b _ hS hmin hD
  · unfold productBound; ring
  · unfold lowerBound; ring
  · unfold upperBound; ring
  · unfold coarseBound; ring
  · intro i; unfold phaseBound upperBound; ring

end Collatz.L2976
