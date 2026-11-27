/-
Collatz/G2Divergence/L32_ClassAStatistics/Proof.lean -- proof of claim L32.

Wiki claim: wiki/theory/g2_divergence/b2/L32_class_a_statistics (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Finiteness and density of the size balls from Ax1.
* Fact 2 (few heavy words): the exponential-moment bound
  `#heavy ≤ 2^k exp(-k/200)`.
* Fact 3 (iterated branch geometry): `s(T^k x) ≤ 3^a/2^k s(x) + C1 k (3/2)^k`.
* Heavy-itinerary mass at an Ax3-admissible depth.
* Part (i): the covering claim and the counting pass at fixed depth.
* Part (ii): depth `k = log_8 N`, the dip below `s^0.97` on the shell, the
  small ball and heavy mass.
-/
import Collatz.G2Divergence.L32_ClassAStatistics.Statement

namespace Collatz.L32

open Filter

variable {X : Type} (S : ParitySystem X)

theorem count_finite (N : ℕ) : {x : X | S.s x ≤ N}.Finite := by
  by_contra hinf
  set M : ℕ := max (max N 1) (⌈S.C0 ^ 2⌉₊ + 1) with hM
  have hNM : N ≤ M := le_trans (le_max_left _ _) (le_max_left _ _)
  have hM1 : 1 ≤ M := le_trans (le_max_right _ _) (le_max_left _ _)
  have hMC : S.C0 ^ 2 < M := by
    have h1 : (⌈S.C0 ^ 2⌉₊ + 1 : ℕ) ≤ M := le_max_right _ _
    have h2 := Nat.le_ceil (S.C0 ^ 2)
    have h3 : ((⌈S.C0 ^ 2⌉₊ + 1 : ℕ) : ℝ) ≤ M := by exact_mod_cast h1
    push_cast at h3
    linarith
  have hinf' : {x : X | S.s x ≤ M}.Infinite := by
    intro hfin
    exact hinf (hfin.subset (fun x hx => le_trans hx hNM))
  have h0 : count S.s M = 0 := Set.Infinite.ncard hinf'
  have h := S.ax1 M hM1
  rw [h0] at h
  have hMpos : (0 : ℝ) < M := by exact_mod_cast hM1
  have hsq : Real.sqrt M * Real.sqrt M = M := Real.mul_self_sqrt hMpos.le
  have hsqpos : 0 < Real.sqrt M := Real.sqrt_pos.mpr hMpos
  simp only [Nat.cast_zero, zero_sub, abs_neg, abs_of_pos hMpos] at h
  have : Real.sqrt M ≤ S.C0 := by nlinarith
  nlinarith [Real.sqrt_nonneg (M : ℝ)]

/-- The number of ones of a word. -/
def ones {k : ℕ} (w : Fin k → Fin 2) : ℕ := ∑ i, (w i : ℕ)

/-- The heavy words of length `k`: at least `11/20` ones. -/
def heavy (k : ℕ) : Finset (Fin k → Fin 2) :=
  Finset.univ.filter (fun w => 11 * k ≤ 20 * ones w)

theorem sum_exp_ones (k : ℕ) (t : ℝ) :
    ∑ w : Fin k → Fin 2, Real.exp (t * (2 * (ones w : ℝ) - k)) =
      (Real.exp (-t) + Real.exp t) ^ k := by
  have h1 : ∀ w : Fin k → Fin 2, Real.exp (t * (2 * (ones w : ℝ) - k)) =
      ∏ i, Real.exp (t * (2 * ((w i : ℕ) : ℝ) - 1)) := by
    intro w
    rw [← Real.exp_sum]
    congr 1
    simp only [ones, Nat.cast_sum, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, mul_sub, ← Finset.mul_sum, Finset.sum_sub_distrib, mul_one]
    ring
  simp_rw [h1]
  rw [← Fintype.piFinset_univ, ← Finset.prod_univ_sum (fun _ : Fin k => (Finset.univ : Finset (Fin 2)))
    (fun _ (b : Fin 2) => Real.exp (t * (2 * ((b : ℕ) : ℝ) - 1)))]
  simp [Fin.sum_univ_two]
  ring_nf

theorem card_heavy_le (k : ℕ) :
    ((heavy k).card : ℝ) ≤ 2 ^ k * Real.exp (-(k : ℝ) / 200) := by
  have hbound : ∀ w ∈ heavy k, (1 : ℝ) ≤
      Real.exp (1 / 10 * (2 * (ones w : ℝ) - k)) * Real.exp (-(k : ℝ) / 100) := by
    intro w hw
    have hw' : 11 * k ≤ 20 * ones w := (Finset.mem_filter.mp hw).2
    have : (11 * k : ℝ) ≤ 20 * ones w := by exact_mod_cast hw'
    rw [← Real.exp_add]
    apply Real.one_le_exp
    linarith
  calc ((heavy k).card : ℝ) = ∑ _w ∈ heavy k, (1 : ℝ) := by simp
    _ ≤ ∑ w ∈ heavy k, Real.exp (1 / 10 * (2 * (ones w : ℝ) - k)) * Real.exp (-(k : ℝ) / 100) :=
        Finset.sum_le_sum hbound
    _ ≤ ∑ w : Fin k → Fin 2, Real.exp (1 / 10 * (2 * (ones w : ℝ) - k)) * Real.exp (-(k : ℝ) / 100) :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          (fun _ _ _ => by positivity)
    _ = (Real.exp (-(1 / 10 : ℝ)) + Real.exp (1 / 10)) ^ k * Real.exp (-(k : ℝ) / 100) := by
        rw [← Finset.sum_mul, sum_exp_ones]
    _ ≤ (2 * Real.exp (1 / 200)) ^ k * Real.exp (-(k : ℝ) / 100) := by
        apply mul_le_mul_of_nonneg_right _ (Real.exp_pos _).le
        apply pow_le_pow_left₀ (by positivity)
        have h := Real.cosh_le_exp_half_sq (1 / 10)
        rw [Real.cosh_eq] at h
        norm_num at h ⊢
        linarith
    _ = 2 ^ k * Real.exp (-(k : ℝ) / 200) := by
        rw [mul_pow, mul_assoc, ← Real.exp_nat_mul, ← Real.exp_add]
        congr 2
        ring

theorem fin2_cases (a : Fin 2) : a = 0 ∨ a = 1 := by
  fin_cases a <;> simp

/-- The number of ones among the first `k` itinerary symbols of `x`. -/
def aSum (k : ℕ) (x : X) : ℕ := ∑ i ∈ Finset.range k, (S.pi (S.T^[i] x) : ℕ)

theorem ones_itinerary (k : ℕ) (x : X) : ones (itinerary S.T S.pi k x) = aSum S k x := by
  unfold ones aSum itinerary
  exact Fin.sum_univ_eq_sum_range (fun i => (S.pi (S.T^[i] x) : ℕ)) k

theorem iter_bound (x : X) (k : ℕ) :
    (S.s (S.T^[k] x) : ℝ) ≤ 3 ^ aSum S k x / 2 ^ k * S.s x + S.C1 * k * (3 / 2) ^ k := by
  induction k with
  | zero => simp [aSum]
  | succ k ih =>
    have hC1 : 0 ≤ S.C1 := by linarith [S.C1_ge]
    have hg : (1 : ℝ) ≤ (3 / 2) ^ k := one_le_pow₀ (by norm_num)
    have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    set y := S.T^[k] x with hy
    have hy1 : S.T^[k + 1] x = S.T y := Function.iterate_succ_apply' _ _ _
    have ha : aSum S (k + 1) x = aSum S k x + (S.pi y : ℕ) := by
      unfold aSum
      rw [Finset.sum_range_succ]
    rw [hy1, ha]
    have hpos : (0 : ℝ) ≤ 3 ^ aSum S k x / 2 ^ k * S.s x := by positivity
    have hkey : S.C1 * k * (3 / 2) ^ k / 2 + S.C1 ≤ S.C1 * ((k + 1 : ℕ) : ℝ) * (3 / 2) ^ (k + 1) := by
      push_cast
      rw [pow_succ]
      nlinarith [mul_nonneg hC1 (mul_nonneg hk (by linarith : (0 : ℝ) ≤ (3 / 2) ^ k)),
        mul_nonneg hC1 (by linarith : (0 : ℝ) ≤ (3 / 2) ^ k - 1)]
    have hkey1 : S.C1 * k * (3 / 2) ^ k * (3 / 2) + S.C1 ≤
        S.C1 * ((k + 1 : ℕ) : ℝ) * (3 / 2) ^ (k + 1) := by
      push_cast
      rw [pow_succ]
      nlinarith [mul_nonneg hC1 (mul_nonneg hk (by linarith : (0 : ℝ) ≤ (3 / 2) ^ k)),
        mul_nonneg hC1 (by linarith : (0 : ℝ) ≤ (3 / 2) ^ k - 1)]
    rcases fin2_cases (S.pi y) with h | h
    · have h2 := S.ax2_even y h
      rw [abs_le] at h2
      rw [h]
      simp only [Fin.val_zero, add_zero]
      rw [pow_succ]
      have : (S.s (S.T y) : ℝ) ≤ (S.s y : ℝ) / 2 + S.C1 := by linarith [h2.2]
      have h3 : (S.s y : ℝ) / 2 + S.C1 ≤ (3 ^ aSum S k x / 2 ^ k * S.s x + S.C1 * k * (3 / 2) ^ k) / 2 + S.C1 := by
        linarith
      calc (S.s (S.T y) : ℝ) ≤ _ := le_trans this h3
        _ ≤ _ := by
          have : (3 : ℝ) ^ aSum S k x / 2 ^ k * (S.s x : ℝ) / 2 =
              3 ^ aSum S k x / (2 ^ k * 2) * (S.s x : ℝ) := by
            ring
          linarith
    · have h2 := S.ax2_odd y h
      rw [abs_le] at h2
      rw [h]
      simp only [Fin.val_one]
      rw [pow_succ, pow_succ]
      have : (S.s (S.T y) : ℝ) ≤ 3 * (S.s y : ℝ) / 2 + S.C1 := by linarith [h2.2]
      have h3 : 3 * (S.s y : ℝ) / 2 + S.C1 ≤
          3 * (3 ^ aSum S k x / 2 ^ k * S.s x + S.C1 * k * (3 / 2) ^ k) / 2 + S.C1 := by
        linarith
      calc (S.s (S.T y) : ℝ) ≤ _ := le_trans this h3
        _ ≤ _ := by
          have : 3 * ((3 : ℝ) ^ aSum S k x / 2 ^ k * (S.s x : ℝ)) / 2 =
              3 ^ aSum S k x * 3 / (2 ^ k * 2) * (S.s x : ℝ) := by
            ring
          linarith

theorem contr (a k : ℕ) (h : 20 * a ≤ 11 * k) : (3 : ℝ) ^ a / 2 ^ k ≤ (23 / 25) ^ k := by
  have h1 : (3 : ℝ) ^ a ≤ (46 / 25) ^ k := by
    rw [← pow_le_pow_iff_left₀ (by positivity) (by positivity) (by norm_num : (20 : ℕ) ≠ 0)]
    calc ((3 : ℝ) ^ a) ^ 20 = 3 ^ (20 * a) := by rw [← pow_mul]; ring_nf
      _ ≤ 3 ^ (11 * k) := pow_le_pow_right₀ (by norm_num) h
      _ = (3 ^ 11) ^ k := by rw [pow_mul]
      _ ≤ ((46 / 25) ^ 20) ^ k := by
        apply pow_le_pow_left₀ (by positivity)
        norm_num
      _ = ((46 / 25) ^ k) ^ 20 := by rw [← pow_mul, ← pow_mul, mul_comm]
  rw [div_le_iff₀ (by positivity)]
  calc (3 : ℝ) ^ a ≤ (46 / 25) ^ k := h1
    _ = (23 / 25) ^ k * 2 ^ k := by rw [← mul_pow]; norm_num

theorem depth_ok (N k : ℕ) (hN : 4 ^ k ≤ N) : (k : ℝ) ≤ 1 / 2 * Real.logb 2 N := by
  have hNpos : (0 : ℝ) < N := by
    have : 0 < 4 ^ k := by positivity
    exact_mod_cast lt_of_lt_of_le this hN
  have h : (2 : ℝ) ^ ((2 * k : ℕ) : ℝ) ≤ N := by
    rw [Real.rpow_natCast, pow_mul]
    exact_mod_cast hN
  have := (Real.le_logb_iff_rpow_le (by norm_num : (1 : ℝ) < 2) hNpos).mpr h
  push_cast at this
  linarith

theorem heavy_mass (k N : ℕ) (hk : 1 ≤ k) (hN : 4 ^ k ≤ N) :
    ({x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.ncard : ℝ) ≤
      2 ^ k * Real.exp (-(k : ℝ) / 200) * (N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N) := by
  have hN4 : 4 ≤ N := by
    calc 4 = 4 ^ 1 := by norm_num
      _ ≤ 4 ^ k := Nat.pow_le_pow_right (by norm_num) hk
      _ ≤ N := hN
  have hfin := count_finite S N
  set F := hfin.toFinset with hF
  have hset : {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k} =
      ↑(F.filter (fun x => itinerary S.T S.pi k x ∈ heavy k)) := by
    ext x; simp [hF]
  rw [hset, Set.ncard_coe_finset]
  have hc := Finset.card_eq_sum_card_fiberwise (f := itinerary S.T S.pi k)
    (s := F.filter (fun x => itinerary S.T S.pi k x ∈ heavy k)) (t := heavy k)
    (fun x hx => Finset.mem_coe.mpr (Finset.mem_filter.mp (Finset.mem_coe.mp hx)).2)
  rw [hc]
  push_cast
  have hterm : ∀ w ∈ heavy k,
      (((F.filter (fun x => itinerary S.T S.pi k x ∈ heavy k)).filter
        (fun x => itinerary S.T S.pi k x = w)).card : ℝ) ≤
        N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N := by
    intro w hw
    have h1 : ((F.filter (fun x => itinerary S.T S.pi k x ∈ heavy k)).filter
        (fun x => itinerary S.T S.pi k x = w)).card = countWord S.T S.s S.pi k w N := by
      unfold countWord
      rw [← Set.ncard_coe_finset]
      congr 1
      ext x
      simp only [hF, Finset.mem_coe, Finset.mem_filter, Set.Finite.mem_toFinset]
      constructor
      · rintro ⟨⟨h1, _⟩, h3⟩; exact ⟨h1, h3⟩
      · rintro ⟨h1, h3⟩; exact ⟨⟨h1, h3 ▸ hw⟩, h3⟩
    rw [h1]
    have := S.ax3 N hN4 k hk (depth_ok N k hN) w
    rw [abs_le] at this
    linarith [this.2]
  calc _ ≤ ∑ _w ∈ heavy k, (N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N) := Finset.sum_le_sum hterm
    _ = ((heavy k).card : ℝ) * (N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N) := by
      rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_right (card_heavy_le k)
      have := S.C2_ge
      positivity

/-- The real ratio `#(A ∩ {s ≤ N}) / N`. -/
noncomputable def ratio (A : Set X) (N : ℕ) : ℝ := ((A ∩ {x | S.s x ≤ N}).ncard : ℝ) / N

theorem ratio_nonneg (A : Set X) (N : ℕ) : 0 ≤ ratio S A N := by
  unfold ratio; positivity

theorem ncard_inter_le (A : Set X) (N : ℕ) :
    (A ∩ {x | S.s x ≤ N}).ncard ≤ count S.s N :=
  Set.ncard_le_ncard Set.inter_subset_right (count_finite S N)

theorem ratio_mono {A B : Set X} (h : A ⊆ B) (N : ℕ) : ratio S A N ≤ ratio S B N := by
  unfold ratio
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
  exact_mod_cast Set.ncard_le_ncard (Set.inter_subset_inter_left _ h)
    ((count_finite S N).subset Set.inter_subset_right)

theorem upperDensity_le {A : Set X} {c : ℝ} (hc : 0 ≤ c)
    (h : ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, ratio S A N ≤ c + ε) :
    upperDensity S.s A ≤ ENNReal.ofReal c := by
  apply ENNReal.le_of_forall_pos_le_add
  intro ε hε _
  unfold upperDensity
  have hεr : (0 : ℝ) < ε := by exact_mod_cast hε
  have h1 : ENNReal.ofReal c + ε = ENNReal.ofReal (c + ε) := by
    rw [ENNReal.ofReal_add hc hεr.le]
    simp
  rw [h1]
  refine Filter.limsup_le_of_le (by isBoundedDefault) ?_
  filter_upwards [h ε hεr, eventually_gt_atTop 0] with N hN hN0
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN0
  have : (((A ∩ {x | S.s x ≤ N}).ncard : ENNReal) / (N : ENNReal)) =
      ENNReal.ofReal (ratio S A N) := by
    unfold ratio
    rw [ENNReal.ofReal_div_of_pos hNpos]
    simp
  rw [this]
  exact ENNReal.ofReal_le_ofReal hN

theorem density_zero {A : Set X}
    (h : ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, ratio S A N ≤ ε) :
    HasNaturalDensity S.s A 0 := by
  rw [HasNaturalDensity]
  rw [tendsto_order]
  constructor
  · intro a ha
    exact Eventually.of_forall (fun N => lt_of_lt_of_le ha (ratio_nonneg S A N))
  · intro a ha
    filter_upwards [h (a / 2) (by linarith)] with N hN
    show ratio S A N < a
    linarith

theorem ratio_add_compl (A : Set X) (N : ℕ) :
    ratio S A N + ratio S Aᶜ N = (count S.s N : ℝ) / N := by
  unfold ratio count
  rw [← add_div]
  congr 1
  have := Set.ncard_inter_add_ncard_sdiff_eq_ncard {x : X | S.s x ≤ N} A (count_finite S N)
  have e1 : A ∩ {x | S.s x ≤ N} = {x | S.s x ≤ N} ∩ A := Set.inter_comm _ _
  have e2 : Aᶜ ∩ {x | S.s x ≤ N} = {x | S.s x ≤ N} \ A := by
    rw [Set.inter_comm]; rfl
  rw [e1, e2]
  exact_mod_cast this

theorem count_ratio_tendsto : Tendsto (fun N : ℕ => (count S.s N : ℝ) / N) atTop (nhds 1) := by
  have h : Tendsto (fun N : ℕ => S.C0 / Real.sqrt N) atTop (nhds 0) := by
    apply Tendsto.div_atTop tendsto_const_nhds
    exact Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop
  rw [tendsto_order]
  constructor
  · intro a ha
    have h0 := (tendsto_order.1 h).2 (1 - a) (by linarith)
    filter_upwards [h0, eventually_gt_atTop 0] with N hN hN0
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN0
    have h1 := S.ax1 N hN0
    rw [abs_le] at h1
    have hs : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNpos.le
    have hspos : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNpos
    rw [lt_div_iff₀ hNpos]
    rw [div_lt_iff₀ hspos] at hN
    nlinarith [h1.1]
  · intro a ha
    have h0 := (tendsto_order.1 h).2 (a - 1) (by linarith)
    filter_upwards [h0, eventually_gt_atTop 0] with N hN hN0
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN0
    have h1 := S.ax1 N hN0
    rw [abs_le] at h1
    have hs : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNpos.le
    have hspos : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNpos
    rw [div_lt_iff₀ hNpos]
    rw [div_lt_iff₀ hspos] at hN
    nlinarith [h1.2]

theorem density_one_of_compl {A : Set X} (h : HasNaturalDensity S.s Aᶜ 0) :
    HasNaturalDensity S.s A 1 := by
  have h2 : Tendsto (fun N : ℕ => (count S.s N : ℝ) / N - ratio S Aᶜ N) atTop (nhds (1 - 0)) :=
    (count_ratio_tendsto S).sub h
  rw [sub_zero] at h2
  refine h2.congr (fun N => ?_)
  have := ratio_add_compl S A N
  show _ = ratio S A N
  linarith

theorem sigma_le {x : X} {k : ℕ} (hk : 1 ≤ k) (h : S.s (S.T^[k] x) < S.s x) :
    sigma S x ≤ k :=
  sInf_le ⟨k, hk, h, rfl⟩

theorem cover_i (k : ℕ) (hk : 1 ≤ k) :
    ∃ R : ℕ, {x : X | (k : ℕ∞) < sigma S x} ⊆
      {x | S.s x ≤ R} ∪ {x | itinerary S.T S.pi k x ∈ heavy k} := by
  have hρ : (23 / 25 : ℝ) ^ k < 1 := pow_lt_one₀ (by norm_num) (by norm_num) (by omega)
  refine ⟨⌈S.C1 * k * (3 / 2) ^ k / (1 - (23 / 25 : ℝ) ^ k)⌉₊, ?_⟩
  intro x hx
  by_contra hcon
  simp only [Set.mem_union, Set.mem_ofPred_eq, not_or, not_le] at hcon
  obtain ⟨hR, hheavy⟩ := hcon
  have hl : ¬ 11 * k ≤ 20 * ones (itinerary S.T S.pi k x) := fun h =>
    hheavy (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
  have hl' : 20 * aSum S k x ≤ 11 * k := by
    rw [ones_itinerary] at hl; omega
  have h1 := iter_bound S x k
  have h2 := contr (aSum S k x) k hl'
  have hsx : (0 : ℝ) ≤ S.s x := Nat.cast_nonneg _
  have h3 : 3 ^ aSum S k x / 2 ^ k * (S.s x : ℝ) ≤ (23 / 25 : ℝ) ^ k * S.s x :=
    mul_le_mul_of_nonneg_right h2 hsx
  have hpos : 0 < 1 - (23 / 25 : ℝ) ^ k := by linarith
  have h4 : S.C1 * k * (3 / 2) ^ k / (1 - (23 / 25 : ℝ) ^ k) ≤
      (⌈S.C1 * k * (3 / 2) ^ k / (1 - (23 / 25 : ℝ) ^ k)⌉₊ : ℝ) := Nat.le_ceil _
  have h5 : ((⌈S.C1 * k * (3 / 2) ^ k / (1 - (23 / 25 : ℝ) ^ k)⌉₊ : ℕ) : ℝ) < S.s x := by
    exact_mod_cast hR
  have h6 : S.C1 * k * (3 / 2) ^ k < (1 - (23 / 25 : ℝ) ^ k) * S.s x := by
    rw [div_le_iff₀ hpos] at h4
    nlinarith
  have h7 : (S.s (S.T^[k] x) : ℝ) < S.s x := by nlinarith
  have h8 : S.s (S.T^[k] x) < S.s x := by exact_mod_cast h7
  have := sigma_le S hk h8
  exact absurd hx (not_lt.mpr (by exact_mod_cast this))

theorem part_i_ratio (k : ℕ) (hk : 1 ≤ k) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop,
      ratio S {x | (k : ℕ∞) < sigma S x} N ≤ Real.exp (-(k : ℝ) / 200) + ε := by
  obtain ⟨R, hR⟩ := cover_i S k hk
  -- the error terms vanish
  have hsq : Tendsto (fun N : ℕ => ((count S.s R : ℝ) + 2 ^ k * S.C2 * Real.sqrt N) / N) atTop
      (nhds 0) := by
    have h1 : Tendsto (fun N : ℕ => (count S.s R : ℝ) / N) atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
    have h2 : Tendsto (fun N : ℕ => 2 ^ k * S.C2 / Real.sqrt N) atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop
        (Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop)
    have h3 := h1.add h2
    rw [add_zero] at h3
    refine h3.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with N hN
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have hspos : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNpos
    have hs : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNpos.le
    field_simp
    linear_combination (-(2 ^ k * S.C2)) * hs
  have hev := (tendsto_order.1 hsq).2 ε hε
  filter_upwards [hev, eventually_ge_atTop (4 ^ k), eventually_gt_atTop 0] with N hN hN4 hN0
  have hNpos : (0 : ℝ) < N := by exact_mod_cast hN0
  have hsub : {x : X | (k : ℕ∞) < sigma S x} ∩ {x | S.s x ≤ N} ⊆
      {x | S.s x ≤ R} ∪ {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k} := by
    intro x ⟨hx1, hx2⟩
    rcases hR hx1 with h | h
    · exact Or.inl h
    · exact Or.inr ⟨hx2, h⟩
  have hfin2 : {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.Finite :=
    (count_finite S N).subset (fun x hx => hx.1)
  have hcard : ({x : X | (k : ℕ∞) < sigma S x} ∩ {x | S.s x ≤ N}).ncard ≤
      count S.s R + {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.ncard :=
    le_trans (Set.ncard_le_ncard hsub ((count_finite S R).union hfin2))
      (Set.ncard_union_le _ _)
  have hm := heavy_mass S k N hk hN4
  have hC2 := S.C2_ge
  have hexp : Real.exp (-(k : ℝ) / 200) ≤ 1 := Real.exp_le_one_iff.mpr (by
    have : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    linarith)
  have hexp0 := Real.exp_pos (-(k : ℝ) / 200)
  have h2k : (2 : ℝ) ^ k * (2⁻¹ : ℝ) ^ k = 1 := by
    rw [← mul_pow]; norm_num
  have hreal : (({x : X | (k : ℕ∞) < sigma S x} ∩ {x | S.s x ≤ N}).ncard : ℝ) ≤
      count S.s R + (Real.exp (-(k : ℝ) / 200) * N + 2 ^ k * S.C2 * Real.sqrt N) := by
    have h1 : (({x : X | (k : ℕ∞) < sigma S x} ∩ {x | S.s x ≤ N}).ncard : ℝ) ≤
        count S.s R + ({x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.ncard : ℝ) := by
      exact_mod_cast hcard
    have h3 : (2 : ℝ) ^ k * Real.exp (-(k : ℝ) / 200) * (N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N) =
        Real.exp (-(k : ℝ) / 200) * N * (2 ^ k * (2⁻¹ : ℝ) ^ k) +
          Real.exp (-(k : ℝ) / 200) * (2 ^ k * S.C2 * Real.sqrt N) := by ring
    rw [h3, h2k] at hm
    have h4 : Real.exp (-(k : ℝ) / 200) * (2 ^ k * S.C2 * Real.sqrt N) ≤
        2 ^ k * S.C2 * Real.sqrt N := by
      have : 0 ≤ (2 : ℝ) ^ k * S.C2 * Real.sqrt N := by positivity
      nlinarith
    linarith
  unfold ratio
  rw [div_le_iff₀ hNpos]
  have hN' : (↑(count S.s R) + 2 ^ k * S.C2 * Real.sqrt N) / N < ε := hN
  rw [div_lt_iff₀ hNpos] at hN'
  nlinarith

theorem part_i_density (k : ℕ) (hk : 1 ≤ k) :
    upperDensity S.s {x | (k : ℕ∞) < sigma S x} ≤
      ENNReal.ofReal (Real.exp (-(k : ℝ) / 200)) :=
  upperDensity_le S (Real.exp_pos _).le (fun ε hε => part_i_ratio S k hk ε hε)

theorem exists_exp_small (ε : ℝ) (hε : 0 < ε) :
    ∃ k : ℕ, 1 ≤ k ∧ Real.exp (-(k : ℝ) / 200) ≤ ε / 2 := by
  have h := Real.tendsto_exp_neg_atTop_nhds_zero.comp
    (tendsto_natCast_atTop_atTop.atTop_div_const (by norm_num : (0 : ℝ) < 200))
  have h2 := (tendsto_order.1 h).2 (ε / 2) (by linarith)
  obtain ⟨k, hk1, hk2⟩ := (eventually_ge_atTop 1 |>.and h2).exists
  refine ⟨k, hk1, ?_⟩
  have : Real.exp (-(k : ℝ) / 200) = Real.exp (-((k : ℝ) / 200)) := by rw [neg_div]
  rw [this]
  exact (hk2 : Real.exp (-((k : ℝ) / 200)) < ε / 2).le

theorem part_i_stopping : HasNaturalDensity S.s {x | sigma S x < ⊤} 1 := by
  apply density_one_of_compl
  apply density_zero
  intro ε hε
  obtain ⟨k, hk1, hk2⟩ := exists_exp_small ε hε
  filter_upwards [part_i_ratio S k hk1 (ε / 2) (by linarith)] with N hN
  refine le_trans (ratio_mono S ?_ N) (le_trans hN (by linarith))
  intro x hx
  have : sigma S x = ⊤ := by simpa using hx
  show (k : ℕ∞) < sigma S x
  rw [this]
  exact ENat.natCast_lt_top k

theorem dipA (k : ℕ) (hk : 37 ≤ k) (u : ℝ) (hu0 : 0 < u) (hu : u ^ 100 ≤ 8 ^ (k + 1)) :
    (23 / 25 : ℝ) ^ k * u ^ 100 ≤ 1 / 2 * u ^ 97 := by
  have h : (23 / 25 : ℝ) ^ k * u ^ 3 ≤ 1 / 2 := by
    rw [← pow_le_pow_iff_left₀ (by positivity) (by norm_num) (by norm_num : (100 : ℕ) ≠ 0)]
    have hq : (512 : ℝ) * (23 / 25) ^ 100 ≤ 1 / 8 := by norm_num
    calc ((23 / 25 : ℝ) ^ k * u ^ 3) ^ 100
        = ((23 / 25 : ℝ) ^ 100) ^ k * (u ^ 100) ^ 3 := by
          rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul, ← pow_mul, mul_comm k]
      _ ≤ ((23 / 25 : ℝ) ^ 100) ^ k * (8 ^ (k + 1)) ^ 3 := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          exact pow_le_pow_left₀ (by positivity) hu 3
      _ = (512 * (23 / 25 : ℝ) ^ 100) ^ k * 512 := by
          have e : ((8 : ℝ) ^ (k + 1)) ^ 3 = 512 ^ k * 512 := by
            rw [← pow_mul, show (k + 1) * 3 = 3 * k + 3 by ring, pow_add, pow_mul]; norm_num
          rw [e, mul_pow]; ring
      _ ≤ (1 / 8 : ℝ) ^ k * 512 := by
          apply mul_le_mul_of_nonneg_right _ (by norm_num)
          exact pow_le_pow_left₀ (by positivity) hq k
      _ ≤ (1 / 8 : ℝ) ^ 37 * 512 := by
          apply mul_le_mul_of_nonneg_right _ (by norm_num)
          exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
      _ ≤ (1 / 2 : ℝ) ^ 100 := by norm_num
  calc (23 / 25 : ℝ) ^ k * u ^ 100 = u ^ 97 * ((23 / 25 : ℝ) ^ k * u ^ 3) := by ring
    _ ≤ u ^ 97 * (1 / 2) := mul_le_mul_of_nonneg_left h (by positivity)
    _ = 1 / 2 * u ^ 97 := by ring

theorem dipB (C1 : ℝ) (hC1 : 0 ≤ C1) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∀ u : ℝ, 0 < u → 8 ^ k ≤ u ^ 200 →
      2 * C1 * k * (3 / 2) ^ k < u ^ 97 := by
  have hb : (1 : ℝ) < 8 ^ 97 / (3 / 2) ^ 200 := by
    rw [lt_div_iff₀ (by positivity)]; norm_num
  have h := (tendsto_pow_const_div_const_pow_of_one_lt 200 hb).const_mul ((2 * C1) ^ 200)
  rw [mul_zero] at h
  obtain ⟨K, hK⟩ := (eventually_atTop.1 ((tendsto_order.1 h).2 1 one_pos))
  refine ⟨K, fun k hk u hu0 hu => ?_⟩
  have h1 := hK k hk
  rw [← pow_lt_pow_iff_left₀ (by positivity) (by positivity) (by norm_num : (200 : ℕ) ≠ 0)]
  have h2 : (8 : ℝ) ^ (97 * k) ≤ (u ^ 97) ^ 200 := by
    calc (8 : ℝ) ^ (97 * k) = (8 ^ k) ^ 97 := by rw [mul_comm, pow_mul]
      _ ≤ (u ^ 200) ^ 97 := pow_le_pow_left₀ (by positivity) hu 97
      _ = (u ^ 97) ^ 200 := by rw [← pow_mul, ← pow_mul, mul_comm]
  refine lt_of_lt_of_le ?_ h2
  rw [mul_div_assoc', div_lt_one (by positivity) ] at h1
  have : (2 * C1 * k * (3 / 2) ^ k) ^ 200 = (2 * C1) ^ 200 * (k : ℝ) ^ 200 * ((3 / 2) ^ 200) ^ k := by
    rw [mul_pow, mul_pow, ← pow_mul, ← pow_mul, mul_comm k]
  rw [this]
  have h3 : (8 : ℝ) ^ (97 * k) = ((8 : ℝ) ^ 97) ^ k := by rw [pow_mul]
  rw [h3]
  have h4 : (8 ^ 97 / (3 / 2) ^ 200 : ℝ) ^ k * ((3 / 2) ^ 200) ^ k = (8 ^ 97) ^ k := by
    rw [← mul_pow, div_mul_cancel₀ _ (by positivity)]
  rw [← h4]
  have hpos : (0 : ℝ) < ((3 / 2) ^ 200) ^ k := by positivity
  have := mul_lt_mul_of_pos_right h1 hpos
  linarith

theorem dip (C1 : ℝ) (hC1 : 0 ≤ C1) :
    ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∀ (s : ℝ) (a : ℕ), 1 ≤ s → 20 * a ≤ 11 * k →
      8 ^ k ≤ s ^ 2 → s ≤ 8 ^ (k + 1) →
      3 ^ a / 2 ^ k * s + C1 * k * (3 / 2) ^ k < s ^ ((97 : ℝ) / 100) := by
  obtain ⟨KB, hKB⟩ := dipB C1 hC1
  refine ⟨max 37 KB, fun k hk s a hs ha h8 hs8 => ?_⟩
  have hs0 : 0 < s := by linarith
  set u : ℝ := s ^ ((1 : ℝ) / 100) with hu
  have hu0 : 0 < u := Real.rpow_pos_of_pos hs0 _
  have hu100 : u ^ 100 = s := by
    rw [hu, ← Real.rpow_natCast, ← Real.rpow_mul hs0.le]; norm_num
  have hu97 : s ^ ((97 : ℝ) / 100) = u ^ 97 := by
    rw [hu, ← Real.rpow_natCast, ← Real.rpow_mul hs0.le]; norm_num
  have hu200 : u ^ 200 = s ^ 2 := by
    rw [← hu100, ← pow_mul]
  have hA := dipA k (le_trans (le_max_left _ _) hk) u hu0 (by rw [hu100]; exact hs8)
  have hB := hKB k (le_trans (le_max_right _ _) hk) u hu0 (by rw [hu200]; exact h8)
  have hc := contr a k ha
  rw [hu97, ← hu100]
  have h1 : 3 ^ a / 2 ^ k * u ^ 100 ≤ (23 / 25 : ℝ) ^ k * u ^ 100 :=
    mul_le_mul_of_nonneg_right hc (by positivity)
  linarith

/-- The Korec-type exceptional set `E`. -/
def Eset : Set X :=
  {x | ∀ k : ℕ, 1 ≤ k → (S.s x : ℝ) ^ ((97 : ℝ) / 100) ≤ (S.s (S.T^[k] x) : ℝ)}

theorem E_subset : ∃ K : ℕ, ∀ k N : ℕ, 1 ≤ k → K ≤ k → 8 ^ k ≤ N → N < 8 ^ (k + 1) →
    Eset S ∩ {x | S.s x ≤ N} ⊆
      {x | S.s x ≤ Nat.sqrt N} ∪ {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k} := by
  obtain ⟨K, hK⟩ := dip S.C1 (by linarith [S.C1_ge])
  refine ⟨K, fun k N hk1 hKk hN hN' x ⟨hxE, hxN⟩ => ?_⟩
  by_cases hsm : S.s x ≤ Nat.sqrt N
  · exact Or.inl hsm
  · refine Or.inr ⟨hxN, ?_⟩
    by_contra hnh
    have hl : 20 * aSum S k x ≤ 11 * k := by
      rw [← ones_itinerary]
      have : ¬ 11 * k ≤ 20 * ones (itinerary S.T S.pi k x) := fun h =>
        hnh (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
      omega
    have hsq : N < S.s x * S.s x := by
      have h1 := Nat.lt_succ_sqrt N
      have h2 : Nat.succ (Nat.sqrt N) ≤ S.s x := by omega
      calc N < Nat.succ (Nat.sqrt N) * Nat.succ (Nat.sqrt N) := h1
        _ ≤ S.s x * S.s x := Nat.mul_le_mul h2 h2
    have h8 : (8 : ℝ) ^ k ≤ (S.s x : ℝ) ^ 2 := by
      have : 8 ^ k ≤ S.s x * S.s x := by omega
      rw [pow_two]
      exact_mod_cast this
    have hs8 : (S.s x : ℝ) ≤ 8 ^ (k + 1) := by
      have : S.s x ≤ 8 ^ (k + 1) := le_trans hxN hN'.le
      exact_mod_cast this
    have hs1 : (1 : ℝ) ≤ S.s x := by exact_mod_cast S.s_pos x
    have hd := hK k hKk (S.s x : ℝ) (aSum S k x) hs1 hl h8 hs8
    have hit := iter_bound S x k
    have hE := hxE k hk1
    have hcc := contr (aSum S k x) k hl
    have hsx0 : (0 : ℝ) ≤ S.s x := Nat.cast_nonneg _
    have : 3 ^ aSum S k x / 2 ^ k * (S.s x : ℝ) ≤ (23 / 25 : ℝ) ^ k * S.s x := 
      mul_le_mul_of_nonneg_right hcc hsx0
    linarith

theorem two_pow_le (k N : ℕ) (hN : 8 ^ k ≤ N) :
    (2 : ℝ) ^ k ≤ (3 / 4) ^ k * Real.sqrt N := by
  have h1 : ((8 / 3 : ℝ) ^ k) ^ 2 ≤ N := by
    calc ((8 / 3 : ℝ) ^ k) ^ 2 = (64 / 9 : ℝ) ^ k := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
      _ ≤ 8 ^ k := pow_le_pow_left₀ (by norm_num) (by norm_num) k
      _ ≤ N := by exact_mod_cast hN
  have h2 : (8 / 3 : ℝ) ^ k ≤ Real.sqrt N := by
    calc (8 / 3 : ℝ) ^ k = Real.sqrt (((8 / 3 : ℝ) ^ k) ^ 2) := (Real.sqrt_sq (by positivity)).symm
      _ ≤ Real.sqrt N := Real.sqrt_le_sqrt h1
  calc (2 : ℝ) ^ k = (3 / 4) ^ k * (8 / 3) ^ k := by rw [← mul_pow]; norm_num
    _ ≤ (3 / 4) ^ k * Real.sqrt N := mul_le_mul_of_nonneg_left h2 (by positivity)

theorem E_ratio_aux (k N : ℕ) (hk1 : 1 ≤ k) (hN : 8 ^ k ≤ N)
    (hsub : Eset S ∩ {x | S.s x ≤ N} ⊆
      {x | S.s x ≤ Nat.sqrt N} ∪ {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}) :
    ratio S (Eset S) N ≤
      (1 + S.C0) * Real.sqrt N / N + Real.exp (-(k : ℝ) / 200) + S.C2 * (3 / 4) ^ k := by
  have hN8 : 8 ≤ N := by
    calc 8 = 8 ^ 1 := by norm_num
      _ ≤ 8 ^ k := Nat.pow_le_pow_right (by norm_num) hk1
      _ ≤ N := hN
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  have hN4 : 4 ^ k ≤ N := le_trans (Nat.pow_le_pow_left (by norm_num) k) hN
  have hfin2 : {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.Finite :=
    (count_finite S N).subset (fun x hx => hx.1)
  have hcard : (Eset S ∩ {x | S.s x ≤ N}).ncard ≤
      count S.s (Nat.sqrt N) + {x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.ncard :=
    le_trans (Set.ncard_le_ncard hsub ((count_finite S _).union hfin2))
      (Set.ncard_union_le _ _)
  have hm := heavy_mass S k N hk1 hN4
  have hC2 := S.C2_ge
  have hC0 := S.C0_ge
  have hexp : Real.exp (-(k : ℝ) / 200) ≤ 1 := Real.exp_le_one_iff.mpr (by
    have : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    linarith)
  have hexp0 := Real.exp_pos (-(k : ℝ) / 200)
  have h2k : (2 : ℝ) ^ k * (2⁻¹ : ℝ) ^ k = 1 := by
    rw [← mul_pow]; norm_num
  have hsq : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNpos.le
  have hspos : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNpos
  -- the small ball
  have hM1 : 1 ≤ Nat.sqrt N := Nat.sqrt_pos.mpr (by omega)
  have hMN : (Nat.sqrt N : ℝ) ≤ Real.sqrt N := Real.nat_sqrt_le_real_sqrt
  have hMsq : Real.sqrt (Nat.sqrt N : ℝ) ≤ Real.sqrt N :=
    Real.sqrt_le_sqrt (by exact_mod_cast Nat.sqrt_le_self N)
  have hcM : (count S.s (Nat.sqrt N) : ℝ) ≤ (1 + S.C0) * Real.sqrt N := by
    have := S.ax1 (Nat.sqrt N) hM1
    rw [abs_le] at this
    nlinarith [this.2]
  have h3 : (2 : ℝ) ^ k * Real.exp (-(k : ℝ) / 200) * (N * (2⁻¹ : ℝ) ^ k + S.C2 * Real.sqrt N) =
      Real.exp (-(k : ℝ) / 200) * N * (2 ^ k * (2⁻¹ : ℝ) ^ k) +
        Real.exp (-(k : ℝ) / 200) * (2 ^ k * S.C2 * Real.sqrt N) := by ring
  rw [h3, h2k] at hm
  have h4 : Real.exp (-(k : ℝ) / 200) * (2 ^ k * S.C2 * Real.sqrt N) ≤
      2 ^ k * S.C2 * Real.sqrt N := by
    have : 0 ≤ (2 : ℝ) ^ k * S.C2 * Real.sqrt N := by positivity
    nlinarith
  have h5 : (2 : ℝ) ^ k * S.C2 * Real.sqrt N ≤ S.C2 * (3 / 4) ^ k * N := by
    have := two_pow_le k N hN
    have h6 : (2 : ℝ) ^ k * Real.sqrt N ≤ (3 / 4) ^ k * N := by
      calc (2 : ℝ) ^ k * Real.sqrt N ≤ (3 / 4) ^ k * Real.sqrt N * Real.sqrt N :=
            mul_le_mul_of_nonneg_right this hspos.le
        _ = (3 / 4) ^ k * N := by rw [mul_assoc, hsq]
    nlinarith
  have hreal : ((Eset S ∩ {x | S.s x ≤ N}).ncard : ℝ) ≤
      (1 + S.C0) * Real.sqrt N + (Real.exp (-(k : ℝ) / 200) + S.C2 * (3 / 4) ^ k) * N := by
    have h1 : ((Eset S ∩ {x | S.s x ≤ N}).ncard : ℝ) ≤
        count S.s (Nat.sqrt N) +
          ({x : X | S.s x ≤ N ∧ itinerary S.T S.pi k x ∈ heavy k}.ncard : ℝ) := by
      exact_mod_cast hcard
    nlinarith
  unfold ratio
  rw [div_le_iff₀ hNpos]
  have : ((1 + S.C0) * Real.sqrt N / N + Real.exp (-(k : ℝ) / 200) + S.C2 * (3 / 4) ^ k) * N =
      (1 + S.C0) * Real.sqrt N + (Real.exp (-(k : ℝ) / 200) + S.C2 * (3 / 4) ^ k) * N := by
    field_simp
    ring
  rw [this]
  exact hreal

theorem part_ii_ratio (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, ratio S (Eset S) N ≤ ε := by
  obtain ⟨K, hK⟩ := E_subset S
  -- the depth-dependent terms vanish
  have hF : Tendsto (fun k : ℕ => Real.exp (-(k : ℝ) / 200) + S.C2 * (3 / 4 : ℝ) ^ k) atTop
      (nhds 0) := by
    have h1 : Tendsto (fun k : ℕ => Real.exp (-((k : ℝ) / 200))) atTop (nhds 0) :=
      Real.tendsto_exp_neg_atTop_nhds_zero.comp
        (tendsto_natCast_atTop_atTop.atTop_div_const (by norm_num : (0 : ℝ) < 200))
    have h2 : Tendsto (fun k : ℕ => S.C2 * (3 / 4 : ℝ) ^ k) atTop (nhds 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 3 / 4)
        (by norm_num : (3 / 4 : ℝ) < 1)).const_mul S.C2
    have h3 := h1.add h2
    rw [add_zero] at h3
    refine h3.congr (fun k => ?_)
    rw [neg_div]
  obtain ⟨K', hK'⟩ := eventually_atTop.1 ((tendsto_order.1 hF).2 (ε / 2) (by linarith))
  -- the small-ball term vanishes
  have hG : Tendsto (fun N : ℕ => (1 + S.C0) * Real.sqrt N / N) atTop (nhds 0) := by
    have h1 : Tendsto (fun N : ℕ => (1 + S.C0) / Real.sqrt N) atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop (Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop)
    refine h1.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with N hN
    have hNpos : (0 : ℝ) < N := by exact_mod_cast hN
    have hspos : 0 < Real.sqrt N := Real.sqrt_pos.mpr hNpos
    have hs : Real.sqrt N * Real.sqrt N = N := Real.mul_self_sqrt hNpos.le
    field_simp
    linear_combination (-(1 + S.C0)) * hs
  have hG' := (tendsto_order.1 hG).2 (ε / 2) (by linarith)
  set K2 : ℕ := max (max K K') 1 with hK2
  filter_upwards [hG', eventually_ge_atTop (8 ^ K2)] with N hN hN8
  have hN0 : N ≠ 0 := by
    have : 0 < 8 ^ K2 := by positivity
    omega
  set k := Nat.log 8 N with hk
  have hkK2 : K2 ≤ k := Nat.le_log_of_pow_le (by norm_num) hN8
  have h1 : 8 ^ k ≤ N := Nat.pow_log_le_self 8 hN0
  have h2 : N < 8 ^ (k + 1) := Nat.lt_pow_succ_log_self (by norm_num) N
  have hk1 : 1 ≤ k := le_trans (le_max_right _ _) hkK2
  have hKk : K ≤ k := le_trans (le_trans (le_max_left _ _) (le_max_left _ _)) hkK2
  have hK'k : K' ≤ k := le_trans (le_trans (le_max_right _ _) (le_max_left _ _)) hkK2
  have hsub := hK k N hk1 hKk h1 h2
  have hb := E_ratio_aux S k N hk1 h1 hsub
  have := hK' k hK'k
  linarith

theorem part_ii_density : HasNaturalDensity S.s (Eset S) 0 :=
  density_zero S (fun ε hε => part_ii_ratio S ε hε)

theorem claim : statement :=
  fun _ S => ⟨fun k hk => part_i_density S k hk, part_i_stopping S, part_ii_density S⟩

end Collatz.L32
