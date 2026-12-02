/-
Collatz/G0Cycles/L2976_ClosedProductDepthMassHeight/Proof.lean -- proof of
claim L2976.

Wiki claim: wiki/theory/g0_cycles/L2976_closed_product_depth_mass_height (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Normalized labels: `y_i = 2^i x_i / mu^(k_i)` is constant on even rows
  and rises by `c 2^i / mu^(k_i + 1)` on odd rows; summing over one period
  with `m <= x_i` gives the strict product bound (`weight`, `scaled_step`,
  `scaled_mono`, `scaled_strict_step`, `prefix_formula`, `cycle_formula`,
  `product_estimate`).
* Depth bounds: coprimality makes `A t mod K` permute the residues,
  comparing `K`-th powers gives
  `1/2 < 2^(floor(A t / K)) / 3^t < 2^A / 3^K`, and weighting by `2^(-n)`
  and summing gives the mass bounds (`sum_via_image`, `sum_residues`,
  `floor_weight_bounds`, `weight_from_depth`, `sum_depth_bounds`).
* Phase and scaling: `y_i <= y_A` gives the phase bound, and multiplying
  by `q > 0` keeps the row equations and scales every bound by `q`
  (`depth_height`, `cleared_data`, `clearing_estimate`).
-/
import Collatz.G0Cycles.L2976_ClosedProductDepthMassHeight.Statement

namespace Collatz.L2976

private def oddRows (b : ℕ → Bool) (i : ℕ) : Finset ℕ :=
  (Finset.range i).filter fun j => b j = true

private theorem mem_oddRows {b : ℕ → Bool} {i j : ℕ} :
    j ∈ oddRows b i ↔ j < i ∧ b j = true := by
  simp [oddRows]

private theorem oddRows_succ (b : ℕ → Bool) (i : ℕ) :
    oddRows b (i + 1) = if b i = true then insert i (oddRows b i) else oddRows b i := by
  simp only [oddRows, Finset.range_add_one, Finset.filter_insert]

private theorem oddCount_succ (b : ℕ → Bool) (i : ℕ) :
    oddCount b (i + 1) = if b i = true then oddCount b i + 1 else oddCount b i := by
  change (oddRows b (i + 1)).card =
    if b i = true then (oddRows b i).card + 1 else (oddRows b i).card
  have hi : i ∉ oddRows b i := by simp [mem_oddRows]
  by_cases h : b i = true <;> simp [oddRows_succ, h, hi]

private theorem count_mono (b : ℕ → Bool) : Monotone (oddCount b) := by
  apply monotone_nat_of_le_succ
  intro i
  rw [oddCount_succ]
  split <;> omega

private noncomputable def weight (u : ℝ) (b : ℕ → Bool) (i : ℕ) : ℝ :=
  2 ^ i / u ^ oddCount b i

private theorem weight_pos {u : ℝ} (hu : 0 < u) (b : ℕ → Bool) (i : ℕ) :
    0 < weight u b i := by
  unfold weight
  positivity

section Source

variable {mu A K : ℕ} {c : ℝ} {x : ℕ → ℝ} {b : ℕ → Bool}

private theorem multiplier_pos (s : IsClosedSource mu c A K x b) : 0 < (mu : ℝ) := by
  have h := s.2.1
  exact_mod_cast (by omega : 0 < mu)

private theorem end_weight (s : IsClosedSource mu c A K x b) :
    weight mu b A = 2 ^ A / (mu : ℝ) ^ K := by
  obtain ⟨_, _, _, _, _, _, _, hk, _⟩ := s
  rw [weight, hk]

private theorem end_label (s : IsClosedSource mu c A K x b) : x A = x 0 := by
  obtain ⟨_, _, _, _, _, hp, _⟩ := s
  simpa using hp 0

private theorem scaled_step (s : IsClosedSource mu c A K x b) (i : ℕ) :
    weight mu b (i + 1) * x (i + 1) = weight mu b i * x i +
      (if b i = true then c / mu * weight mu b i else 0) := by
  have hu := (multiplier_pos s).ne'
  obtain ⟨_, _, _, _, _, _, _, _, hr⟩ := s
  by_cases hi : b i = true <;>
    simp [weight, oddCount_succ, hr i, hi, pow_succ] <;> field_simp [hu]

private theorem scaled_mono (s : IsClosedSource mu c A K x b) :
    Monotone (fun i => weight mu b i * x i) := by
  apply monotone_nat_of_le_succ
  intro i
  change weight mu b i * x i ≤ weight mu b (i + 1) * x (i + 1)
  rw [scaled_step s]
  apply le_add_of_nonneg_right
  split
  · exact (mul_pos (div_pos s.2.2.1 (multiplier_pos s)) (weight_pos (multiplier_pos s) b i)).le
  · rfl

private theorem scaled_strict_step (s : IsClosedSource mu c A K x b) {i : ℕ}
    (hi : b i = true) : weight mu b i * x i < weight mu b (i + 1) * x (i + 1) := by
  rw [scaled_step s]
  simp only [hi, ↓reduceIte]
  exact lt_add_of_pos_right _ (mul_pos (div_pos s.2.2.1 (multiplier_pos s))
    (weight_pos (multiplier_pos s) b i))

private theorem prefix_formula (s : IsClosedSource mu c A K x b) (i : ℕ) :
    weight mu b i * x i = x 0 + c / mu * ∑ j ∈ oddRows b i, weight mu b j := by
  induction i with
  | zero => simp [weight, oddCount, oddRows]
  | succ i ih =>
    rw [scaled_step s, ih, oddRows_succ]
    have hi : i ∉ oddRows b i := by simp [mem_oddRows]
    by_cases hb : b i = true <;> simp [hb, hi, mul_add]
    ring

private theorem cycle_formula (s : IsClosedSource mu c A K x b) :
    (mu : ℝ) * denom A K mu * x 0 =
      c * (mu : ℝ) ^ K * ∑ j ∈ oddRows b A, weight mu b j := by
  have h := prefix_formula s A
  rw [end_weight s, end_label s] at h
  have hu := (multiplier_pos s).ne'
  field_simp [hu] at h
  unfold denom
  linear_combination h

end Source

private theorem product_estimate : productBoundClaim := by
  intro mu c A K x b m s hm hd
  have hu := multiplier_pos s
  have hc := s.2.2.1
  have hx := s.2.2.2.2.1
  have hk := s.2.2.2.2.2.2.2.1
  have hcycle := cycle_formula s
  have hne : (oddRows b A).Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty.mp h, Finset.sum_empty, mul_zero] at hcycle
    exact (mul_pos (mul_pos hu hd) (hx 0)).ne' hcycle
  have hsum : (∑ j ∈ oddRows b A, weight mu b j) * m <
      (K : ℝ) * (weight mu b A * x 0) := by
    calc
      _ = ∑ j ∈ oddRows b A, weight mu b j * m := Finset.sum_mul _ _ _
      _ < ∑ _j ∈ oddRows b A, weight mu b A * x A := by
        apply Finset.sum_lt_sum_of_nonempty hne
        intro j hj
        obtain ⟨hjA, hbj⟩ := mem_oddRows.mp hj
        calc
          weight mu b j * m ≤ weight mu b j * x j :=
            mul_le_mul_of_nonneg_left (hm.1 j) (weight_pos hu b j).le
          _ < weight mu b (j + 1) * x (j + 1) := scaled_strict_step s hbj
          _ ≤ _ := scaled_mono s (Nat.succ_le_of_lt hjA)
      _ = _ := by
        have hcard : (oddRows b A).card = K := hk.symm
        simp [hcard, end_label s, nsmul_eq_mul]
  unfold productBound
  apply (lt_div_iff₀ (mul_pos hu hd)).2
  apply (mul_lt_mul_iff_left₀ (hx 0)).mp
  calc
    m * (mu * denom A K mu) * x 0 =
        (c * (mu : ℝ) ^ K) * ((∑ j ∈ oddRows b A, weight mu b j) * m) := by
          linear_combination m * hcycle
    _ < (c * (mu : ℝ) ^ K) * (K * (weight mu b A * x 0)) :=
      mul_lt_mul_of_pos_left hsum (mul_pos hc (pow_pos hu K))
    _ = _ := by rw [end_weight s]; field_simp [hu.ne']

private theorem sum_via_image {s t : Finset ℕ} {f : ℕ → ℕ}
    (hmaps : ∀ a ∈ s, f a ∈ t) (hinj : Set.InjOn f s)
    (hcard : t.card = s.card) (g : ℕ → ℝ) :
    ∑ j ∈ t, g j = ∑ i ∈ s, g (f i) := by
  have himage : s.image f = t := by
    apply Finset.eq_of_subset_of_card_le
    · exact Finset.image_subset_iff.mpr hmaps
    · rw [Finset.card_image_of_injOn hinj, hcard]
  calc
    _ = ∑ j ∈ s.image f, g j := by rw [himage]
    _ = _ := Finset.sum_image hinj

private theorem sum_odd_positions {A K : ℕ} {b : ℕ → Bool} {B : ℕ → ℕ}
    (hk : K = oddCount b A)
    (hb : ∀ t, t ≤ K → b (B t) = true ∧ oddCount b (B t) = t) (g : ℕ → ℝ) :
    ∑ j ∈ oddRows b A, g j = ∑ t ∈ Finset.range K, g (B t) := by
  apply sum_via_image (f := B)
  · intro t ht
    have htK := Finset.mem_range.mp ht
    obtain ⟨hodd, hcount⟩ := hb t htK.le
    refine mem_oddRows.mpr ⟨?_, hodd⟩
    by_contra! h
    have hc := count_mono b h
    rw [← hk, hcount] at hc
    omega
  · intro i hi j hj hij
    have hi' := (hb i (Finset.mem_range.mp hi).le).2
    have hj' := (hb j (Finset.mem_range.mp hj).le).2
    rw [hij, hj'] at hi'
    exact hi'.symm
  · rw [Finset.card_range]
    exact hk.symm

private theorem sum_residues {A K : ℕ} (hk : 0 < K) (hg : Nat.gcd A K = 1)
    (g : ℕ → ℝ) :
    ∑ r ∈ Finset.range K, g r = ∑ t ∈ Finset.range K, g (A * t % K) := by
  apply sum_via_image (f := fun t => A * t % K)
  · intro i _
    exact Finset.mem_range.mpr (Nat.mod_lt _ hk)
  · intro i hi j hj he
    have hab : A * i ≡ A * j [MOD K] := he
    have hc := Nat.ModEq.cancel_left_of_coprime (by rwa [Nat.gcd_comm] : Nat.gcd K A = 1) hab
    exact hc.eq_of_lt_of_lt (Finset.mem_range.mp hi) (Finset.mem_range.mp hj)
  · rfl

private theorem floor_weight_bounds {A K t : ℕ} (ht : t < K) (hd : (3 : ℝ) ^ K < 2 ^ A) :
    1 / 2 < (2 : ℝ) ^ (A * t / K) / 3 ^ t ∧
      (2 : ℝ) ^ (A * t / K) / 3 ^ t < 2 ^ A / 3 ^ K := by
  have hk : 0 < K := by omega
  have hlo := Nat.div_mul_le_self (A * t) K
  have hhi : A * t < (A * t / K + 1) * K := by
    have he := Nat.mod_add_div (A * t) K
    have hr := Nat.mod_lt (A * t) hk
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (A * t / K)]
    omega
  constructor
  · have hpow : (3 : ℝ) ^ t < 2 ^ (A * t / K + 1) := by
      apply lt_of_pow_lt_pow_left₀ K (by positivity)
      calc
        ((3 : ℝ) ^ t) ^ K = (3 ^ K) ^ t := by rw [← pow_mul, ← pow_mul, Nat.mul_comm t K]
        _ ≤ (2 ^ A) ^ t := pow_le_pow_left₀ (by positivity) hd.le _
        _ = (2 : ℝ) ^ (A * t) := (pow_mul _ _ _).symm
        _ < 2 ^ ((A * t / K + 1) * K) := pow_lt_pow_right₀ (by norm_num) hhi
        _ = _ := pow_mul _ _ _
    apply (lt_div_iff₀ (by positivity)).2
    rw [pow_succ] at hpow
    linarith
  · have hr : 1 < (2 : ℝ) ^ A / 3 ^ K := (one_lt_div (by positivity)).2 hd
    apply lt_of_pow_lt_pow_left₀ K (by positivity)
    calc
      ((2 : ℝ) ^ (A * t / K) / 3 ^ t) ^ K =
          2 ^ ((A * t / K) * K) / 3 ^ (t * K) := by rw [div_pow, ← pow_mul, ← pow_mul]
      _ ≤ 2 ^ (A * t) / 3 ^ (t * K) :=
        div_le_div_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hlo) (by positivity)
      _ = ((2 : ℝ) ^ A / 3 ^ K) ^ t := by rw [div_pow, ← pow_mul, ← pow_mul, Nat.mul_comm t K]
      _ < _ := pow_lt_pow_right₀ hr ht

private theorem weight_from_depth {b : ℕ → Bool} {j t F : ℕ} {d : ℤ}
    (hj : oddCount b j = t) (hd : (j : ℤ) = (F : ℤ) - d) :
    weight 3 b j = ((2 : ℝ) ^ F / 3 ^ t) * 2 ^ (-d) := by
  have hp : (2 : ℝ) ^ j = 2 ^ F * 2 ^ (-d) := calc
    _ = (2 : ℝ) ^ (j : ℤ) := (zpow_natCast _ _).symm
    _ = _ := by rw [hd, sub_eq_add_neg, zpow_add₀ (by norm_num), zpow_natCast]
  rw [weight, hj, hp]
  ring

section Depth

variable {A K : ℕ} {c m : ℝ} {x : ℕ → ℝ} {b : ℕ → Bool} {B : ℕ → ℕ} {n : ℕ → ℤ}

private theorem sum_depth_bounds (data : IsDepthData c A K x b m B n) :
    (1 / 2 : ℝ) * massSum K n < ∑ j ∈ oddRows b A, weight 3 b j ∧
      (∑ j ∈ oddRows b A, weight 3 b j) < (2 ^ A / 3 ^ K : ℝ) * massSum K n := by
  obtain ⟨s, _, hg, hd, _, hb0, hb, hn, _⟩ := data
  have hk := s.2.2.2.2.2.2.2.1
  have hK : 0 < K := by
    rw [hk]
    change 0 < (oddRows b A).card
    exact Finset.card_pos.mpr ⟨0, mem_oddRows.mpr ⟨s.2.2.2.1, hb0⟩⟩
  have hpow : (3 : ℝ) ^ K < 2 ^ A := sub_pos.mp hd
  let d (t : ℕ) : ℝ := 2 ^ (-n (A * t % K))
  have hmass : massSum K n = ∑ t ∈ Finset.range K, d t :=
    sum_residues hK hg (fun r => (2 : ℝ) ^ (-n r))
  have hodd := sum_odd_positions hk hb (weight 3 b)
  have hfactor (t : ℕ) (ht : t < K) :
      weight 3 b (B t) = ((2 : ℝ) ^ (A * t / K) / 3 ^ t) * d t :=
    weight_from_depth (hb t ht.le).2 (hn t ht.le)
  have hpos (t : ℕ) : 0 < d t := by dsimp [d]; positivity
  have hne := Finset.nonempty_range_iff.mpr hK.ne'
  rw [hmass, hodd, Finset.mul_sum, Finset.mul_sum]
  constructor
  · apply Finset.sum_lt_sum_of_nonempty hne
    intro t ht
    have htK := Finset.mem_range.mp ht
    rw [hfactor t htK]
    exact mul_lt_mul_of_pos_right (floor_weight_bounds htK hpow).1 (hpos t)
  · apply Finset.sum_lt_sum_of_nonempty hne
    intro t ht
    have htK := Finset.mem_range.mp ht
    rw [hfactor t htK]
    exact mul_lt_mul_of_pos_right (floor_weight_bounds htK hpow).2 (hpos t)

private theorem depth_height (data : IsDepthData c A K x b m B n) :
    heightBounds c A K x b m (massSum K n) := by
  have hs := sum_depth_bounds data
  obtain ⟨s, _, _, hd, hx0, _, _, _, hn⟩ := data
  have hc := s.2.2.1
  have hcycle := cycle_formula s
  rw [hx0] at hcycle
  change 3 * denom A K 3 * m =
    c * (3 : ℝ) ^ K * ∑ j ∈ oddRows b A, weight 3 b j at hcycle
  have hcf : 0 < c * (3 : ℝ) ^ K := mul_pos hc (by positivity)
  have hlow : lowerBound c A K (massSum K n) < m := by
    unfold lowerBound
    apply (div_lt_iff₀ (mul_pos (by norm_num) hd)).2
    have hh := mul_lt_mul_of_pos_left hs.1 hcf
    rw [← hcycle] at hh
    linarith only [hh]
  have hupp : m < upperBound c A K (massSum K n) := by
    unfold upperBound
    apply (lt_div_iff₀ (mul_pos (by norm_num) hd)).2
    calc
      m * (3 * denom A K 3) = c * (3 : ℝ) ^ K * ∑ j ∈ oddRows b A, weight 3 b j := by
        rw [← hcycle, mul_comm m]
      _ < (c * 3 ^ K) * ((2 ^ A / 3 ^ K) * massSum K n) := mul_lt_mul_of_pos_left hs.2 hcf
      _ = _ := by field_simp
  refine ⟨hlow, hupp, ?_, ?_⟩
  · have hmle : massSum K n ≤ (K : ℝ) := calc
      _ ≤ ∑ _r ∈ Finset.range K, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro r hr
        exact zpow_le_one_of_nonpos₀ (by norm_num) (neg_nonpos.mpr (hn r (Finset.mem_range.mp hr)))
      _ = _ := by simp
    unfold upperBound coarseBound
    apply div_le_div_of_nonneg_right _ (by positivity)
    calc
      c * 2 ^ A * massSum K n ≤ c * 2 ^ A * (K : ℝ) := mul_le_mul_of_nonneg_left hmle (by positivity)
      _ = _ := by ring
  · intro i hi
    have hmon := scaled_mono s hi.le
    change weight 3 b i * x i ≤ weight 3 b A * x A at hmon
    rw [end_label s, hx0] at hmon
    have hlt := hmon.trans_lt (mul_lt_mul_of_pos_left hupp (weight_pos (by norm_num) b A))
    calc
      x i < (weight 3 b A * upperBound c A K (massSum K n)) / weight 3 b i := by
        apply (lt_div_iff₀ (weight_pos (by norm_num) b i)).2
        rwa [mul_comm (x i)]
      _ = _ := by
        unfold phaseBound weight
        rw [← s.2.2.2.2.2.2.2.1]
        field_simp

private theorem cleared_data (data : IsDepthData 1 A K x b m B n) {q : ℝ} (hq : 0 < q) :
    IsDepthData (q * 1) A K (fun i => q * x i) b (q * m) B n := by
  obtain ⟨s, ⟨hmin, i, hi⟩, hg, hd, h0, hb0, hb, he, hn⟩ := data
  obtain ⟨ho, hmu, hc, hA, hx, hxp, hbp, hk, hrow⟩ := s
  refine ⟨⟨ho, hmu, mul_pos hq hc, hA, fun j => mul_pos hq (hx j),
    fun j => congrArg (q * ·) (hxp j), hbp, hk, ?_⟩,
    ⟨fun j => mul_le_mul_of_nonneg_left (hmin j) hq.le, ⟨i, congrArg (q * ·) hi⟩⟩,
    hg, hd, congrArg (q * ·) h0, hb0, hb, he, hn⟩
  intro j
  change q * x (j + 1) = _
  rw [hrow j]
  split <;> ring

end Depth

private theorem clearing_estimate : clearingScales := by
  intro A K x b m B n data q hq
  have sq := cleared_data data hq
  refine ⟨sq, product_estimate 3 (q * 1) A K _ b (q * m) sq.1 sq.2.1 sq.2.2.2.1,
    depth_height sq, ?_, ?_, ?_, ?_, ?_⟩
  · unfold productBound
    ring
  · unfold lowerBound
    ring
  · unfold upperBound
    ring
  · unfold coarseBound
    ring
  · intro i
    unfold phaseBound upperBound
    ring

open Collatz.L2976 in
/-- Claim L2976. -/
theorem claim : statement :=
  ⟨product_estimate, fun _ _ _ _ _ _ _ data => depth_height data, clearing_estimate⟩

end Collatz.L2976
