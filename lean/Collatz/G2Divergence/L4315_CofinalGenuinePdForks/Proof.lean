/-
Collatz/G2Divergence/L4315_CofinalGenuinePdForks/Proof.lean -- proof of
claim L4315.

Wiki claim: wiki/theory/g2_divergence/L4315_cofinal_genuine_pd_forks (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit arithmetic: positivity, the growth bound `2^t z_t ≤ 3^t z_0`,
  and the effect of one step on the 2-adic depth.
* Consecutive pd times: `h_t = 3 d_t - 2 t` tends to `-∞`, so every
  suffix has a maximum; for consecutive pd times `t < s`,
  `0 ≤ h_t - h_s ≤ 5` (`≤ 2` when `d_t = 0`), whence a depth drop is
  adjacent and exactly one (`pd_gap`, `pd_gap_drop`).
* Adjacent pairs occur cofinally: the least recurrent pd depth `d`;
  if higher pd depths recur, a crossing is an adjacent pair
  (`exists_crossing`); otherwise the pd depth is eventually constant
  and the orbit is bounded (`false_of_eventually_const`).
* Chronological contact triples: distinct values of a divergent orbit,
  a residue-class pigeonhole and an apex argument give `a < b < c`
  with the stated contacts (`exists_contact_triple`).
* The crossed bank: the 2-adic arithmetic of `delta_E`, `delta_O`,
  `g` (`fork_arith`), the four-value form of L4314 for primitivity,
  zero branch masses and the split value, the runs of even steps after
  a start (`start_facts`), and the last-coefficient parity of the
  integral scaled prefix forms (`shift_pair`) give the odd initial
  multiplier, the odd shifted pairs, the first failure and its
  precision, and the norm bound (`fork_properties`).
-/
import Collatz.G2Divergence.L4315_CofinalGenuinePdForks.Statement
import Collatz.G2Divergence.L4314_BalancedSplitImage.Proof

namespace Collatz.L4315

open Collatz.L4314

/-! Orbit arithmetic -/

theorem orbit_succ (z₀ : ℤ) (t : ℕ) : orbit z₀ (t + 1) = shortcut (orbit z₀ t) := rfl

theorem orbit_pos {z₀ : ℤ} (h : 0 < z₀) (t : ℕ) : 0 < orbit z₀ t := by
  induction t with
  | zero => simpa [orbit] using h
  | succ t ih =>
    rcases Int.even_or_odd (orbit z₀ t) with he | ho
    · have := shortcut_even he
      rw [orbit_succ]; omega
    · have := shortcut_odd ho
      rw [orbit_succ]; omega

theorem two_orbit_succ_le {z₀ : ℤ} (h : 0 < z₀) (t : ℕ) :
    2 * orbit z₀ (t + 1) ≤ 3 * orbit z₀ t := by
  have hp := orbit_pos h t
  rcases Int.even_or_odd (orbit z₀ t) with he | ho
  · have := shortcut_even he
    rw [orbit_succ]; omega
  · have := shortcut_odd ho
    rw [orbit_succ]; omega

theorem orbit_le {z₀ : ℤ} (h : 0 < z₀) (t : ℕ) : 2 ^ t * orbit z₀ t ≤ 3 ^ t * z₀ := by
  induction t with
  | zero => simp [orbit]
  | succ t ih =>
    have h1 := two_orbit_succ_le h t
    have h2 : (0 : ℤ) < 2 ^ t := by positivity
    calc 2 ^ (t + 1) * orbit z₀ (t + 1) = 2 ^ t * (2 * orbit z₀ (t + 1)) := by ring
      _ ≤ 2 ^ t * (3 * orbit z₀ t) := by gcongr
      _ = 3 * (2 ^ t * orbit z₀ t) := by ring
      _ ≤ 3 * (3 ^ t * z₀) := by gcongr
      _ = 3 ^ (t + 1) * z₀ := by ring

theorem v2_mul {x y : ℤ} (hx : x ≠ 0) (hy : y ≠ 0) :
    padicValInt 2 (x * y) = padicValInt 2 x + padicValInt 2 y :=
  padicValInt.mul hx hy

theorem v2_two : padicValInt 2 2 = 1 := by
  simp [padicValInt]

theorem v2_three : padicValInt 2 3 = 0 := by
  simp [padicValInt]

/-! Depth -/

theorem depth_def (z₀ : ℤ) (t : ℕ) : depth z₀ t = padicValInt 2 (orbit z₀ t) := rfl

theorem even_of_depth_pos {z₀ : ℤ} {t : ℕ} (hd : 0 < depth z₀ t) :
    Even (orbit z₀ t) := by
  have h2 : (2 : ℤ) ^ 1 ∣ orbit z₀ t := (two_pow_dvd_iff 1 _).mpr (Or.inr hd)
  simpa [even_iff_two_dvd] using h2

theorem odd_of_depth_zero {z₀ : ℤ} (h : 0 < z₀) {t : ℕ} (hd : depth z₀ t = 0) :
    Odd (orbit z₀ t) := by
  by_contra hne
  have he : Even (orbit z₀ t) := Int.not_odd_iff_even.mp hne
  have h2 : (2 : ℤ) ^ 1 ∣ orbit z₀ t := by simpa [even_iff_two_dvd] using he
  have := (two_pow_dvd_iff 1 _).mp h2
  rcases this with h0 | h1
  · exact absurd h0 (orbit_pos h t).ne'
  · rw [depth_def] at hd; omega

theorem depth_succ_of_pos {z₀ : ℤ} (h : 0 < z₀) {t : ℕ} (hd : 0 < depth z₀ t) :
    2 * orbit z₀ (t + 1) = 3 * orbit z₀ t ∧ depth z₀ (t + 1) + 1 = depth z₀ t := by
  have he := even_of_depth_pos hd
  have h2 : 2 * orbit z₀ (t + 1) = 3 * orbit z₀ t := shortcut_even he
  have hpos := orbit_pos h t
  have hpos' := orbit_pos h (t + 1)
  refine ⟨h2, ?_⟩
  have hv := congrArg (padicValInt 2) h2
  rw [v2_mul (by norm_num) hpos'.ne', v2_mul (by norm_num) hpos.ne', v2_two, v2_three] at hv
  simp only [depth_def]
  omega

theorem depth_succ_of_zero {z₀ : ℤ} (h : 0 < z₀) {t : ℕ} (hd : depth z₀ t = 0) :
    2 * orbit z₀ (t + 1) = orbit z₀ t + 1 :=
  shortcut_odd (odd_of_depth_zero h hd)

theorem orbit_succ_le_self_of_odd {z₀ : ℤ} (h : 0 < z₀) {t : ℕ} (hd : depth z₀ t = 0) :
    orbit z₀ (t + 1) ≤ orbit z₀ t := by
  have := depth_succ_of_zero h hd
  have hp := orbit_pos h t
  omega

theorem two_pow_depth_le {z₀ : ℤ} (h : 0 < z₀) (t : ℕ) :
    (2 : ℤ) ^ depth z₀ t ≤ orbit z₀ t := by
  have hd : (2 : ℤ) ^ depth z₀ t ∣ orbit z₀ t := by
    rw [depth_def]; exact (two_pow_dvd_iff _ _).mpr (Or.inr le_rfl)
  exact Int.le_of_dvd (orbit_pos h t) hd

/-! The height `h_t = 3 d_t - 2 t` -/

/-- `h_t = 3 d_t - 2 t`. -/
def hh (z₀ : ℤ) (t : ℕ) : ℤ :=
  3 * (depth z₀ t : ℤ) - 2 * t

theorem isPd_iff {z₀ : ℤ} {t : ℕ} : IsPd z₀ t ↔ ∀ u, t ≤ u → hh z₀ u ≤ hh z₀ t := by
  constructor
  · intro h u hu
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hu
    have := h k
    unfold hh
    push_cast
    omega
  · intro h k
    have := h (t + k) (by omega)
    unfold hh at this
    push_cast at this
    omega

theorem eventually_pow_lt (C : ℕ) : ∃ N, ∀ u ≥ N, C * 27 ^ u < 32 ^ u := by
  have h := tendsto_pow_atTop_atTop_of_one_lt (show (1 : ℝ) < 32 / 27 by norm_num)
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp (h.eventually_gt_atTop (C : ℝ))
  refine ⟨N, fun u hu => ?_⟩
  have h1 := hN u hu
  have h27 : (0 : ℝ) < 27 ^ u := by positivity
  rw [div_pow, lt_div_iff₀ h27] at h1
  exact_mod_cast h1

theorem hh_eventually_lt {z₀ : ℤ} (h : 0 < z₀) (B : ℤ) : ∃ N, ∀ u ≥ N, hh z₀ u < B := by
  obtain ⟨N, hN⟩ := eventually_pow_lt (2 ^ (-B).toNat * z₀.toNat ^ 3)
  refine ⟨N, fun u hu => ?_⟩
  by_contra hcon
  replace hcon := not_lt.mp hcon
  unfold hh at hcon
  set k := (-B).toNat with hk
  set d := depth z₀ u with hd
  have hkB : -(k : ℤ) ≤ B := by omega
  have h2 : 2 * u ≤ 3 * d + k := by omega
  have hz : ((z₀.toNat : ℕ) : ℤ) = z₀ := Int.toNat_of_nonneg h.le
  have h3 : 2 ^ d * 2 ^ u ≤ 3 ^ u * z₀ := by
    have := orbit_le h u
    have h4 := two_pow_depth_le h u
    calc 2 ^ d * 2 ^ u = 2 ^ u * 2 ^ d := by ring
      _ ≤ 2 ^ u * orbit z₀ u := by gcongr
      _ ≤ _ := this
  have h5 : (2 : ℤ) ^ (3 * d + 3 * u) ≤ 27 ^ u * z₀ ^ 3 := by
    have h6 : ((2 : ℤ) ^ d * 2 ^ u) ^ 3 ≤ (3 ^ u * z₀) ^ 3 := by
      gcongr
    calc (2 : ℤ) ^ (3 * d + 3 * u) = ((2 : ℤ) ^ d * 2 ^ u) ^ 3 := by ring
      _ ≤ (3 ^ u * z₀) ^ 3 := h6
      _ = 27 ^ u * z₀ ^ 3 := by rw [mul_pow, ← pow_mul, mul_comm u 3, pow_mul]; norm_num
  have h7 : (2 : ℤ) ^ (2 * u) ≤ 2 ^ (3 * d + k) := pow_le_pow_right₀ (by norm_num) h2
  have h8 : (32 : ℤ) ^ u ≤ 2 ^ k * z₀ ^ 3 * 27 ^ u := by
    calc (32 : ℤ) ^ u = 2 ^ (2 * u) * 2 ^ (3 * u) := by
          rw [← pow_add, show 2 * u + 3 * u = 5 * u by ring, pow_mul]; norm_num
      _ ≤ 2 ^ (3 * d + k) * 2 ^ (3 * u) := by gcongr
      _ = 2 ^ k * 2 ^ (3 * d + 3 * u) := by ring
      _ ≤ 2 ^ k * (27 ^ u * z₀ ^ 3) := by gcongr
      _ = _ := by ring
  have h9 := hN u hu
  have h10 : (((2 ^ k * z₀.toNat ^ 3) * 27 ^ u : ℕ) : ℤ) < ((32 ^ u : ℕ) : ℤ) := by
    exact_mod_cast h9
  push_cast at h10
  rw [hz] at h10
  linarith

/-! Consecutive pd times -/

theorem exists_suffix_max {z₀ : ℤ} (h : 0 < z₀) (t : ℕ) :
    ∃ m, t ≤ m ∧ ∀ u, t ≤ u → hh z₀ u ≤ hh z₀ m := by
  obtain ⟨N, hN⟩ := hh_eventually_lt h (hh z₀ t)
  obtain ⟨m, hm, hmax⟩ :=
    Finset.exists_max_image (Finset.Icc t (max t N)) (hh z₀) ⟨t, by simp⟩
  refine ⟨m, (Finset.mem_Icc.mp hm).1, fun u hu => ?_⟩
  by_cases hu' : u ≤ max t N
  · exact hmax u (Finset.mem_Icc.mpr ⟨hu, hu'⟩)
  · have h1 := hN u (by omega)
    have h2 := hmax t (by simp)
    omega

theorem hh_succ_of_pos {z₀ : ℤ} (h : 0 < z₀) {t : ℕ} (hd : 0 < depth z₀ t) :
    hh z₀ (t + 1) = hh z₀ t - 5 := by
  have := (depth_succ_of_pos h hd).2
  unfold hh
  push_cast
  omega

theorem hh_succ_of_zero {z₀ : ℤ} {t : ℕ} (ht : IsPd z₀ t) (hd : depth z₀ t = 0) :
    hh z₀ (t + 1) = hh z₀ t - 2 := by
  have := isPd_iff.mp ht (t + 1) (by omega)
  unfold hh at this ⊢
  push_cast at this ⊢
  omega

theorem pd_gap {z₀ : ℤ} (h : 0 < z₀) {t s : ℕ} (ht : IsPd z₀ t) (hs : IsPd z₀ s)
    (hts : t < s) (hbetween : ∀ u, t < u → u < s → ¬ IsPd z₀ u) :
    hh z₀ s ≤ hh z₀ t ∧ hh z₀ t ≤ hh z₀ s + (if depth z₀ t = 0 then 2 else 5) := by
  refine ⟨isPd_iff.mp ht s hts.le, ?_⟩
  obtain ⟨m, hm, hmax⟩ := exists_suffix_max h (t + 1)
  have hmpd : IsPd z₀ m := isPd_iff.mpr fun u hu => hmax u (by omega)
  have hsm : s ≤ m := by
    by_contra hlt
    exact hbetween m (by omega) (by omega) hmpd
  have h1 : hh z₀ m ≤ hh z₀ s := isPd_iff.mp hs m hsm
  have h2 : hh z₀ (t + 1) ≤ hh z₀ m := hmax (t + 1) le_rfl
  by_cases hd : depth z₀ t = 0
  · have := hh_succ_of_zero ht hd
    simp only [hd, ↓reduceIte]
    omega
  · have := hh_succ_of_pos h (Nat.pos_of_ne_zero hd)
    simp only [hd, ↓reduceIte]
    omega

theorem exists_next_pd {z₀ : ℤ} (hinf : {t | IsPd z₀ t}.Infinite) (t : ℕ) :
    ∃ s, t < s ∧ IsPd z₀ s ∧ ∀ u, t < u → u < s → ¬ IsPd z₀ u := by
  have hex : ∃ s, t < s ∧ IsPd z₀ s := by
    obtain ⟨s, hs, hts⟩ := hinf.exists_gt t
    exact ⟨s, hts, hs⟩
  classical
  refine ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, fun u htu hus hpd => ?_⟩
  exact Nat.find_min hex hus ⟨htu, hpd⟩

/-- Consecutive pd times with a depth drop are adjacent, with drop exactly one. -/
theorem pd_gap_drop {z₀ : ℤ} (h : 0 < z₀) {t s : ℕ} (ht : IsPd z₀ t) (hs : IsPd z₀ s)
    (hts : t < s) (hbetween : ∀ u, t < u → u < s → ¬ IsPd z₀ u)
    (hdrop : depth z₀ s < depth z₀ t) : s = t + 1 ∧ depth z₀ s + 1 = depth z₀ t := by
  have hg := pd_gap h ht hs hts hbetween
  have hdt : depth z₀ t ≠ 0 := by omega
  simp only [hdt, ↓reduceIte] at hg
  unfold hh at hg
  omega

/-! The least recurrent pd depth -/

/-- The pd times of depth `k`. -/
def pdAt (z₀ : ℤ) (k : ℕ) : Set ℕ :=
  {t | IsPd z₀ t ∧ depth z₀ t = k}

theorem bounded_of_eventually {z₀ : ℤ} (t₀ : ℕ) (B : ℤ) (h : ∀ t, t₀ ≤ t → orbit z₀ t ≤ B) :
    ∃ B' : ℤ, ∀ t, orbit z₀ t ≤ B' := by
  refine ⟨|B| + ∑ i ∈ Finset.range t₀, |orbit z₀ i|, fun t => ?_⟩
  have hsum : 0 ≤ ∑ i ∈ Finset.range t₀, |orbit z₀ i| :=
    Finset.sum_nonneg fun i _ => abs_nonneg _
  by_cases ht : t₀ ≤ t
  · have := h t ht
    have := le_abs_self B
    omega
  · have h1 : |orbit z₀ t| ≤ ∑ i ∈ Finset.range t₀, |orbit z₀ i| :=
      Finset.single_le_sum (f := fun i => |orbit z₀ i|) (fun i _ => abs_nonneg _)
        (Finset.mem_range.mpr (by omega))
    have := le_abs_self (orbit z₀ t)
    have := abs_nonneg B
    omega

theorem exists_min_pd_depth {z₀ : ℤ} {V : ℕ}
    (hinf : {t | IsPd z₀ t ∧ depth z₀ t ≤ V}.Infinite) :
    ∃ d, d ≤ V ∧ (pdAt z₀ d).Infinite ∧ ∀ k < d, (pdAt z₀ k).Finite := by
  classical
  have hex : ∃ k, (pdAt z₀ k).Infinite ∧ k ≤ V := by
    by_contra hcon
    have hfin : {t | IsPd z₀ t ∧ depth z₀ t ≤ V}.Finite := by
      refine Set.Finite.subset
        (Set.Finite.biUnion (Finset.range (V + 1)).finite_toSet (t := fun k => pdAt z₀ k) ?_) ?_
      · intro k hk
        by_contra hinf'
        exact hcon ⟨k, Set.not_finite.mp hinf', by simpa [Nat.lt_succ_iff] using hk⟩
      · intro t ht
        simp only [Set.mem_iUnion, Finset.coe_range, Set.mem_Iio]
        exact ⟨depth z₀ t, by have := ht.2; omega, ht.1, rfl⟩
    exact hinf hfin
  have hex' : ∃ k, (pdAt z₀ k).Infinite := ⟨hex.choose, hex.choose_spec.1⟩
  refine ⟨Nat.find hex', ?_, Nat.find_spec hex', fun k hk => ?_⟩
  · exact (Nat.find_min' hex' hex.choose_spec.1).trans hex.choose_spec.2
  · have := Nat.find_min hex' hk
    exact Set.not_infinite.mp this

theorem exists_pd_depth_ge {z₀ : ℤ} {d : ℕ} (hfin : ∀ k < d, (pdAt z₀ k).Finite) :
    ∃ T₀, ∀ t, T₀ ≤ t → IsPd z₀ t → d ≤ depth z₀ t := by
  have hF : {t | IsPd z₀ t ∧ depth z₀ t < d}.Finite := by
    refine Set.Finite.subset
      (Set.Finite.biUnion (Finset.range d).finite_toSet (t := fun k => pdAt z₀ k)
        fun k hk => hfin k (by simpa using hk)) ?_
    intro t ht
    simp only [Set.mem_iUnion, Finset.coe_range, Set.mem_Iio]
    exact ⟨depth z₀ t, ht.2, ht.1, rfl⟩
  obtain ⟨T, hT⟩ := hF.bddAbove
  refine ⟨T + 1, fun t ht hpd => ?_⟩
  by_contra hlt
  have := hT ⟨hpd, by omega⟩
  omega

/-! Adjacent depth pairs occur cofinally -/

theorem exists_crossing {z₀ : ℤ} {d T₀ : ℕ} (hpdinf : {t | IsPd z₀ t}.Infinite)
    (hT₀ : ∀ t, T₀ ≤ t → IsPd z₀ t → d ≤ depth z₀ t) :
    ∀ n p q : ℕ, q = p + n → T₀ ≤ p → IsPd z₀ p → d < depth z₀ p → IsPd z₀ q →
      depth z₀ q = d → ∃ t s, p ≤ t ∧ t < s ∧ IsPd z₀ t ∧ IsPd z₀ s ∧
        (∀ u, t < u → u < s → ¬ IsPd z₀ u) ∧ d < depth z₀ t ∧ depth z₀ s = d := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro p q hq hp hpp hdp hpq hdq
    have hpq' : p < q := by
      rcases Nat.eq_zero_or_pos n with h0 | h0
      · subst h0; simp at hq; subst hq; omega
      · omega
    obtain ⟨s, hps, hs, hbetween⟩ := exists_next_pd hpdinf p
    have hsq : s ≤ q := by
      by_contra hlt
      exact hbetween q hpq' (by omega) hpq
    by_cases hds : depth z₀ s = d
    · exact ⟨p, s, le_rfl, hps, hpp, hs, hbetween, hdp, hds⟩
    · have hge := hT₀ s (by omega) hs
      have hgt : d < depth z₀ s := by omega
      have hsq' : s < q := by
        rcases Nat.lt_or_eq_of_le hsq with h | h
        · exact h
        · subst h; exact absurd hdq hds
      obtain ⟨t, s', h1, h2, h3, h4, h5, h6, h7⟩ :=
        ih (q - s) (by omega) s q (by omega) (by omega) hs hgt hpq hdq
      exact ⟨t, s', by omega, h2, h3, h4, h5, h6, h7⟩

theorem pd_const_gap {z₀ : ℤ} (h : 0 < z₀) {d T₂ : ℕ} (hpdinf : {t | IsPd z₀ t}.Infinite)
    (hconst : ∀ t, T₂ ≤ t → IsPd z₀ t → depth z₀ t = d) {t : ℕ} (ht : T₂ ≤ t)
    (hpd : IsPd z₀ t) :
    ∃ s, t < s ∧ IsPd z₀ s ∧ (∀ u, t < u → u < s → ¬ IsPd z₀ u) ∧ depth z₀ s = d ∧
      depth z₀ t = d ∧ 2 * (s - t) ≤ (if d = 0 then 2 else 5) := by
  obtain ⟨s, hts, hs, hbetween⟩ := exists_next_pd hpdinf t
  have hds := hconst s (by omega) hs
  have hdt := hconst t ht hpd
  refine ⟨s, hts, hs, hbetween, hds, hdt, ?_⟩
  have hg := pd_gap h hpd hs hts hbetween
  rw [hdt] at hg
  have := hg.2
  unfold hh at this
  rw [hds] at this
  by_cases hd0 : d = 0
  · simp only [hd0, ↓reduceIte] at this ⊢
    omega
  · simp only [hd0, ↓reduceIte] at this ⊢
    omega

theorem false_of_eventually_const {z₀ : ℤ} (h : 0 < z₀) (hdiv : Diverges z₀) {d T₂ : ℕ}
    (hSinf : (pdAt z₀ d).Infinite) (hconst : ∀ t, T₂ ≤ t → IsPd z₀ t → depth z₀ t = d) :
    False := by
  have hpdinf : {t | IsPd z₀ t}.Infinite := hSinf.mono fun t ht => ht.1
  obtain ⟨t₀, ⟨ht₀pd, ht₀d⟩, ht₀T⟩ := hSinf.exists_gt T₂
  have hbdd : (∃ t₀' B, ∀ t, t₀' ≤ t → orbit z₀ t ≤ B) → False := by
    rintro ⟨t₀', B, hB⟩
    obtain ⟨B', hB'⟩ := bounded_of_eventually t₀' B hB
    obtain ⟨t, ht⟩ := hdiv B'
    exact absurd (hB' t) (not_le.mpr ht)
  by_cases hd0 : d = 0
  · subst hd0
    have hnext : ∀ t, T₂ ≤ t → IsPd z₀ t → IsPd z₀ (t + 1) := by
      intro t ht hpd
      obtain ⟨s, hts, hs, -, -, -, hgap⟩ := pd_const_gap h hpdinf hconst ht hpd
      simp only [↓reduceIte] at hgap
      have : s = t + 1 := by omega
      rwa [this] at hs
    have hall : ∀ k, IsPd z₀ (t₀ + k) := by
      intro k
      induction k with
      | zero => exact ht₀pd
      | succ k ih => exact hnext (t₀ + k) (by omega) ih
    have hle : ∀ k, orbit z₀ (t₀ + k) ≤ orbit z₀ t₀ := by
      intro k
      induction k with
      | zero => exact le_rfl
      | succ k ih =>
        have := orbit_succ_le_self_of_odd h (hconst (t₀ + k) (by omega) (hall k))
        exact (show orbit z₀ (t₀ + (k + 1)) ≤ orbit z₀ (t₀ + k) from this).trans ih
    refine hbdd ⟨t₀, orbit z₀ t₀, fun t ht => ?_⟩
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le ht
    exact hle k
  · have hdpos : 0 < d := Nat.pos_of_ne_zero hd0
    have hstep : ∀ t, T₂ ≤ t → IsPd z₀ t →
        IsPd z₀ (t + 2) ∧ depth z₀ (t + 2) = d ∧ depth z₀ t = d := by
      intro t ht hpd
      obtain ⟨s, hts, hs, -, hds, hdt, hgap⟩ := pd_const_gap h hpdinf hconst ht hpd
      simp only [hd0, ↓reduceIte] at hgap
      have hne : s ≠ t + 1 := by
        rintro rfl
        have := (depth_succ_of_pos h (hdt ▸ hdpos : 0 < depth z₀ t)).2
        omega
      have : s = t + 2 := by omega
      subst this
      exact ⟨hs, hds, hdt⟩
    obtain ⟨hs0, hds0, hdt0⟩ := hstep t₀ (by omega) ht₀pd
    have h1 := depth_succ_of_pos h (hdt0 ▸ hdpos : 0 < depth z₀ t₀)
    by_cases hd1 : d = 1
    · subst hd1
      have hrel : ∀ t, T₂ ≤ t → IsPd z₀ t → IsPd z₀ (t + 2) ∧
          4 * orbit z₀ (t + 2) = 3 * orbit z₀ t + 2 := by
        intro t ht hpd
        obtain ⟨hs, -, hdt⟩ := hstep t ht hpd
        have a1 := depth_succ_of_pos h (hdt ▸ hdpos : 0 < depth z₀ t)
        have a2 : 2 * orbit z₀ (t + 2) = orbit z₀ (t + 1) + 1 :=
          depth_succ_of_zero h (show depth z₀ (t + 1) = 0 by omega)
        exact ⟨hs, by omega⟩
      have hB : ∀ k, IsPd z₀ (t₀ + 2 * k) ∧ orbit z₀ (t₀ + 2 * k) ≤ max (orbit z₀ t₀) 2 := by
        intro k
        induction k with
        | zero => exact ⟨ht₀pd, by simp⟩
        | succ k ih =>
          obtain ⟨hp, hle⟩ := ih
          obtain ⟨hp', hrel'⟩ := hrel (t₀ + 2 * k) (by omega) hp
          refine ⟨by simpa [Nat.mul_succ, ← add_assoc] using hp', ?_⟩
          have := le_max_right (orbit z₀ t₀) 2
          have e : t₀ + 2 * (k + 1) = t₀ + 2 * k + 2 := by ring
          rw [e]
          omega
      refine hbdd ⟨t₀, 3 * max (orbit z₀ t₀) 2, fun t ht => ?_⟩
      obtain ⟨k, hk | hk⟩ : ∃ k, t = t₀ + 2 * k ∨ t = t₀ + 2 * k + 1 :=
        ⟨(t - t₀) / 2, by omega⟩
      · have := (hB k).2
        have := le_max_right (orbit z₀ t₀) 2
        rw [hk]; omega
      · have h2 := two_orbit_succ_le h (t₀ + 2 * k)
        have := (hB k).2
        have := le_max_right (orbit z₀ t₀) 2
        rw [hk]; omega
    · have hd2 : 2 ≤ d := by omega
      have h2 : depth z₀ (t₀ + 2) + 1 = depth z₀ (t₀ + 1) :=
        (depth_succ_of_pos h (show 0 < depth z₀ (t₀ + 1) by omega)).2
      omega

theorem exists_start {z₀ : ℤ} (h : 0 < z₀) (hdiv : Diverges z₀) {d T₀ : ℕ}
    (hSinf : (pdAt z₀ d).Infinite) (hT₀ : ∀ t, T₀ ≤ t → IsPd z₀ t → d ≤ depth z₀ t)
    (T : ℕ) : ∃ a, T ≤ a ∧ IsStart z₀ d a := by
  have hpdinf : {t | IsPd z₀ t}.Infinite := hSinf.mono fun t ht => ht.1
  by_cases hH : {t | IsPd z₀ t ∧ d < depth z₀ t}.Infinite
  · obtain ⟨p, ⟨hpp, hdp⟩, hpT⟩ := hH.exists_gt (max T T₀)
    obtain ⟨q, ⟨hqp, hdq⟩, hqp'⟩ := hSinf.exists_gt p
    obtain ⟨t, s, h1, h2, h3, h4, h5, h6, h7⟩ :=
      exists_crossing hpdinf hT₀ (q - p) p q (by omega) (by omega) hpp hdp hqp hdq
    obtain ⟨hs, hdrop⟩ := pd_gap_drop h h3 h4 h2 h5 (by omega)
    subst hs
    exact ⟨t, by omega, h3, h4, by omega, by omega⟩
  · exfalso
    obtain ⟨T₁, hT₁⟩ := (Set.not_infinite.mp hH).bddAbove
    refine false_of_eventually_const h hdiv (T₂ := max T₀ (T₁ + 1)) hSinf fun t ht hpd => ?_
    have h1 := hT₀ t (by omega) hpd
    by_contra hne
    have := hT₁ ⟨hpd, by omega⟩
    omega

/-! Distinct values of a divergent orbit -/

theorem orbit_periodic {z₀ : ℤ} {s p : ℕ} (hp : orbit z₀ (s + p) = orbit z₀ s) :
    ∀ k, orbit z₀ (s + k + p) = orbit z₀ (s + k) := by
  intro k
  induction k with
  | zero => simpa using hp
  | succ k ih =>
    have e1 : s + (k + 1) + p = (s + k + p) + 1 := by ring
    have e2 : s + (k + 1) = (s + k) + 1 := by ring
    rw [e1, e2, orbit_succ, orbit_succ, ih]

theorem orbit_injective {z₀ : ℤ} (hdiv : Diverges z₀) :
    Function.Injective (orbit z₀) := by
  have key : ∀ s t, s < t → orbit z₀ s ≠ orbit z₀ t := by
    intro s t hst heq
    obtain ⟨p, rfl⟩ := Nat.exists_eq_add_of_lt hst
    have hp : orbit z₀ (s + (p + 1)) = orbit z₀ s := heq.symm
    have hper := orbit_periodic hp
    have hmod : ∀ k, ∃ i < p + 1, orbit z₀ (s + k) = orbit z₀ (s + i) := by
      intro k
      induction k using Nat.strong_induction_on with
      | _ k ih =>
        by_cases hk : k < p + 1
        · exact ⟨k, hk, rfl⟩
        · obtain ⟨i, hi, hik⟩ := ih (k - (p + 1)) (by omega)
          refine ⟨i, hi, ?_⟩
          have := hper (k - (p + 1))
          rw [show s + (k - (p + 1)) + (p + 1) = s + k by omega] at this
          rw [this, hik]
    obtain ⟨B, hB⟩ := bounded_of_eventually (z₀ := z₀) s
      (∑ i ∈ Finset.range (p + 1), |orbit z₀ (s + i)|) (fun t ht => by
        obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le ht
        obtain ⟨i, hi, hik⟩ := hmod k
        rw [hik]
        refine (le_abs_self _).trans ?_
        exact Finset.single_le_sum (f := fun i => |orbit z₀ (s + i)|)
          (fun i _ => abs_nonneg _) (Finset.mem_range.mpr hi))
    obtain ⟨t, ht⟩ := hdiv B
    exact absurd (hB t) (not_le.mpr ht)
  intro s t hst
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h1 | h1
  · exact key s t h1 hst
  · exact key t s h1 hst.symm

/-! Chronological contact triples -/

theorem infinite_fiber {X : Set ℕ} (hX : X.Infinite) {φ : ℕ → ℤ} (S : Finset ℤ)
    (hS : ∀ x ∈ X, φ x ∈ S) : ∃ y ∈ S, {x | x ∈ X ∧ φ x = y}.Infinite := by
  by_contra hcon
  push Not at hcon
  have hfin : X.Finite := by
    refine Set.Finite.subset
      (Set.Finite.biUnion S.finite_toSet (t := fun y => {x | x ∈ X ∧ φ x = y})
        fun y hy => hcon y hy) ?_
    intro x hx
    simp only [Set.mem_iUnion]
    exact ⟨φ x, hS x hx, hx, rfl⟩
  exact hX hfin

theorem v2_eq_of_dvd {x : ℤ} {r : ℕ} (h1 : (2 : ℤ) ^ r ∣ x)
    (h2 : ¬ (2 : ℤ) ^ (r + 1) ∣ x) : padicValInt 2 x = r := by
  have a1 := (two_pow_dvd_iff r x).mp h1
  have a2 := mt (two_pow_dvd_iff (r + 1) x).mpr h2
  push Not at a2
  omega

theorem two_pow_dvd_of_le {x : ℤ} {r : ℕ} (h : r ≤ padicValInt 2 x) :
    (2 : ℤ) ^ r ∣ x :=
  (two_pow_dvd_iff r x).mpr (Or.inr h)

theorem le_v2_of_dvd {x : ℤ} (hx : x ≠ 0) {r : ℕ} (h : (2 : ℤ) ^ r ∣ x) :
    r ≤ padicValInt 2 x := by
  rcases (two_pow_dvd_iff r x).mp h with h0 | h1
  · exact absurd h0 hx
  · exact h1

theorem exists_class {A : Set ℕ} (hA : A.Infinite) (f : ℕ → ℤ) (m : ℕ) :
    ∃ C ⊆ A, C.Infinite ∧ ∀ a ∈ C, ∀ b ∈ C, (2 : ℤ) ^ m ∣ f a - f b := by
  obtain ⟨y, -, hy⟩ := infinite_fiber hA (φ := fun a => f a % 2 ^ m) (Finset.Ico 0 (2 ^ m))
    (fun a _ => by
      simp only [Finset.mem_Ico]
      exact ⟨Int.emod_nonneg _ (by positivity), Int.emod_lt_of_pos _ (by positivity)⟩)
  refine ⟨_, fun a ha => ha.1, hy, fun a ha b hb => ?_⟩
  have : f a % 2 ^ m = f b % 2 ^ m := ha.2.trans hb.2.symm
  exact (show f b ≡ f a [ZMOD 2 ^ m] from this.symm).dvd

theorem exists_apex {C : Set ℕ} (hC : C.Infinite) {f : ℕ → ℤ} (hf : Function.Injective f)
    {m : ℕ} (hcls : ∀ a ∈ C, ∀ b ∈ C, (2 : ℤ) ^ m ∣ f a - f b) :
    ∃ a ∈ C, ∃ r, m ≤ r ∧ {b | b ∈ C ∧ padicValInt 2 (f a - f b) = r}.Infinite := by
  obtain ⟨a₀, ha₀⟩ := hC.nonempty
  obtain ⟨a₁, ha₁, ha₀₁⟩ := hC.exists_gt a₀
  have hne : f a₀ - f a₁ ≠ 0 := sub_ne_zero.mpr (hf.ne ha₀₁.ne)
  set r₁ := padicValInt 2 (f a₀ - f a₁) with hr₁
  have hmr₁ : m ≤ r₁ := le_v2_of_dvd hne (hcls a₀ ha₀ a₁ ha₁)
  by_cases hC' : {b | b ∈ C ∧ r₁ < padicValInt 2 (f a₀ - f b)}.Infinite
  · refine ⟨a₁, ha₁, r₁, hmr₁, hC'.mono fun b hb => ⟨hb.1, ?_⟩⟩
    have hb2 : f a₀ - f b ≠ 0 := by
      intro h0
      have := hb.2
      rw [h0] at this
      simp [padicValInt] at this
    have hd1 : (2 : ℤ) ^ r₁ ∣ f a₀ - f a₁ := two_pow_dvd_of_le le_rfl
    have hd2 : (2 : ℤ) ^ (r₁ + 1) ∣ f a₀ - f b := two_pow_dvd_of_le hb.2
    have hd3 : ¬ (2 : ℤ) ^ (r₁ + 1) ∣ f a₀ - f a₁ := by
      intro h
      have := le_v2_of_dvd hne h
      omega
    have hsum : f a₁ - f b = -(f a₀ - f a₁) + (f a₀ - f b) := by ring
    have hsum0 : f a₁ - f b ≠ 0 := by
      intro h0
      rw [h0] at hsum
      apply hd3
      have : f a₀ - f a₁ = f a₀ - f b := by linarith
      rw [this]; exact hd2
    refine v2_eq_of_dvd ?_ ?_
    · rw [hsum]
      exact dvd_add ((dvd_neg).mpr hd1) ((pow_dvd_pow 2 (Nat.le_succ r₁)).trans hd2)
    · rw [hsum]
      intro h
      apply hd3
      have := (dvd_sub h hd2)
      have e : -(f a₀ - f a₁) + (f a₀ - f b) - (f a₀ - f b) = -(f a₀ - f a₁) := by ring
      rw [e] at this
      exact (dvd_neg).mp this
  · have hC'fin := Set.not_infinite.mp hC'
    have hX : {b | b ∈ C ∧ b ≠ a₀ ∧ padicValInt 2 (f a₀ - f b) ≤ r₁}.Infinite := by
      have h1 := hC.sdiff (hC'fin.union (Set.finite_singleton a₀))
      refine h1.mono fun b hb => ⟨hb.1, ?_, ?_⟩
      · intro h; exact hb.2 (Or.inr h)
      · by_contra hlt
        exact hb.2 (Or.inl ⟨hb.1, by omega⟩)
    obtain ⟨y, hy, hyinf⟩ := infinite_fiber hX
      (φ := fun b => (padicValInt 2 (f a₀ - f b) : ℤ)) (Finset.Icc (m : ℤ) r₁)
      (fun b hb => by
        simp only [Finset.mem_Icc]
        have hb2 : f a₀ - f b ≠ 0 := sub_ne_zero.mpr (hf.ne (Ne.symm hb.2.1))
        have := le_v2_of_dvd hb2 (hcls a₀ ha₀ b hb.1)
        have := hb.2.2
        omega)
    refine ⟨a₀, ha₀, y.toNat, ?_, hyinf.mono fun b hb => ⟨hb.1.1, ?_⟩⟩
    · simp only [Finset.mem_Icc] at hy; omega
    · have : ((padicValInt 2 (f a₀ - f b) : ℕ) : ℤ) = y := hb.2
      omega

theorem exists_contact_triple {A : Set ℕ} (hA : A.Infinite) {f : ℕ → ℤ}
    (hf : Function.Injective f) (m : ℕ) :
    ∃ a b c, a ∈ A ∧ b ∈ A ∧ c ∈ A ∧ a < b ∧ b < c ∧
      padicValInt 2 (f a - f b) = padicValInt 2 (f a - f c) ∧
      m ≤ padicValInt 2 (f a - f b) ∧
      padicValInt 2 (f a - f b) + 2 ≤ padicValInt 2 (f b - f c) := by
  obtain ⟨C, hCA, hC, hcls⟩ := exists_class hA f m
  obtain ⟨a, haC, r, hmr, hY⟩ := exists_apex hC hf hcls
  have hX : {b | (b ∈ C ∧ padicValInt 2 (f a - f b) = r) ∧ a < b}.Infinite :=
    (hY.sdiff (Set.finite_Iic a)).mono fun b hb => ⟨hb.1, by simpa using hb.2⟩
  obtain ⟨y, -, hy⟩ := infinite_fiber hX (φ := fun b => f b % 2 ^ (r + 2))
    (Finset.Ico 0 (2 ^ (r + 2)))
    (fun b _ => by
      simp only [Finset.mem_Ico]
      exact ⟨Int.emod_nonneg _ (by positivity), Int.emod_lt_of_pos _ (by positivity)⟩)
  obtain ⟨b, hb⟩ := hy.nonempty
  obtain ⟨c, hc, hbc⟩ := hy.exists_gt b
  have hbr : padicValInt 2 (f a - f b) = r := hb.1.1.2
  have hcr : padicValInt 2 (f a - f c) = r := hc.1.1.2
  have hdvd : (2 : ℤ) ^ (r + 2) ∣ f b - f c := by
    have : f c % 2 ^ (r + 2) = f b % 2 ^ (r + 2) := hc.2.trans hb.2.symm
    exact (show f c ≡ f b [ZMOD 2 ^ (r + 2)] from this).dvd
  have hne : f b - f c ≠ 0 := sub_ne_zero.mpr (hf.ne hbc.ne)
  exact ⟨a, b, c, hCA haC, hCA hb.1.1.1, hCA hc.1.1.1, hb.1.2, hbc, hbr.trans hcr.symm,
    by omega, by have := le_v2_of_dvd hne hdvd; omega⟩

/-! The arithmetic of the crossed bank -/

theorem v2_zero : padicValInt 2 0 = 0 := by
  simp [padicValInt]

theorem odd_of_v2_eq_zero {x : ℤ} (hx : x ≠ 0) (h : padicValInt 2 x = 0) : Odd x := by
  by_contra hne
  have he : (2 : ℤ) ∣ x := even_iff_two_dvd.mp (Int.not_odd_iff_even.mp hne)
  have := le_v2_of_dvd hx (r := 1) (by simpa using he)
  omega

theorem fork_arith {E O : ℤ} {r s : ℕ} (hE : padicValInt 2 E = r) (hr2 : 2 ≤ r)
    (hO : padicValInt 2 O + 1 = s) (hs : r + 2 ≤ s) :
    E ≠ 0 ∧ O ≠ 0 ∧ ∃ α β : ℤ, (Int.gcd E O : ℤ) ≠ 0 ∧ E = Int.gcd E O * β ∧
      O = Int.gcd E O * α ∧ Odd β ∧ α ≠ 0 ∧ padicValInt 2 α + r + 1 = s ∧
      Int.gcd α β = 1 := by
  have hE0 : E ≠ 0 := by
    rintro rfl
    rw [v2_zero] at hE
    omega
  have hO0 : O ≠ 0 := by
    rintro rfl
    rw [v2_zero] at hO
    omega
  have hgpos : 0 < Int.gcd E O := Int.gcd_pos_of_ne_zero_left _ hE0
  have hg0 : (Int.gcd E O : ℤ) ≠ 0 := by exact_mod_cast hgpos.ne'
  obtain ⟨β, hβ⟩ : (Int.gcd E O : ℤ) ∣ E := Int.gcd_dvd_left _ _
  obtain ⟨α, hα⟩ : (Int.gcd E O : ℤ) ∣ O := Int.gcd_dvd_right _ _
  have hβ0 : β ≠ 0 := by rintro rfl; simp at hβ; exact hE0 hβ
  have hα0 : α ≠ 0 := by rintro rfl; simp at hα; exact hO0 hα
  have hvE := congrArg (padicValInt 2) hβ
  rw [v2_mul hg0 hβ0] at hvE
  have hvO := congrArg (padicValInt 2) hα
  rw [v2_mul hg0 hα0] at hvO
  have hrg : r ≤ padicValInt 2 (Int.gcd E O : ℤ) := by
    apply le_v2_of_dvd hg0
    apply Int.dvd_coe_gcd
    · exact two_pow_dvd_of_le (by omega)
    · exact two_pow_dvd_of_le (by omega)
  refine ⟨hE0, hO0, α, β, hg0, hβ, hα, odd_of_v2_eq_zero hβ0 (by omega), hα0, by omega, ?_⟩
  have := Int.gcd_div_gcd_div_gcd hgpos
  rw [Int.ediv_eq_of_eq_mul_right hg0 hβ, Int.ediv_eq_of_eq_mul_right hg0 hα] at this
  rwa [Int.gcd_comm] at this

/-! The runs of even steps after a start -/

theorem v2_two_pow (d : ℕ) : padicValInt 2 ((2 : ℤ) ^ d) = d := by
  induction d with
  | zero => simp [padicValInt]
  | succ d ih =>
    rw [pow_succ, v2_mul (by positivity) (by norm_num), ih, v2_two]

theorem v2_three_pow (d : ℕ) : padicValInt 2 ((3 : ℤ) ^ d) = 0 := by
  induction d with
  | zero => simp [padicValInt]
  | succ d ih =>
    rw [pow_succ, v2_mul (by positivity) (by norm_num), ih, v2_three]

theorem orbit_add_even {z₀ : ℤ} (t : ℕ) :
    ∀ j, (2 : ℤ) ^ j ∣ orbit z₀ t → 2 ^ j * orbit z₀ (t + j) = 3 ^ j * orbit z₀ t := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hdvd
    have h1 := ih ((pow_dvd_pow 2 (Nat.le_succ j)).trans hdvd)
    have h2 : (2 : ℤ) ^ (j + 1) ∣ 2 ^ j * orbit z₀ (t + j) := by
      rw [h1]
      exact hdvd.trans (dvd_mul_left _ _)
    have h3 : (2 : ℤ) ∣ orbit z₀ (t + j) := by
      rw [pow_succ] at h2
      exact (mul_dvd_mul_iff_left (by positivity)).mp h2
    have h4 : 2 * orbit z₀ (t + j + 1) = 3 * orbit z₀ (t + j) :=
      shortcut_even (even_iff_two_dvd.mpr h3)
    calc 2 ^ (j + 1) * orbit z₀ (t + (j + 1)) = 2 ^ j * (2 * orbit z₀ (t + j + 1)) := by
          rw [← add_assoc]; ring
      _ = 3 * (2 ^ j * orbit z₀ (t + j)) := by rw [h4]; ring
      _ = 3 ^ (j + 1) * orbit z₀ t := by rw [h1]; ring

/-- The run of even steps from the cut of an adjacent pair, and the step
after it. -/
theorem start_facts {z₀ : ℤ} (h : 0 < z₀) {d a : ℕ} (hs : IsStart z₀ d a) :
    2 ^ d * orbit z₀ (a + d) = 3 ^ d * orbit z₀ a ∧
    2 ^ d * orbit z₀ (a + 1 + d) = 3 ^ d * orbit z₀ (a + 1) ∧
    depth z₀ (a + d) = 1 ∧ 2 * orbit z₀ (a + d + 1) = 3 * orbit z₀ (a + d) ∧
    depth z₀ (a + d + 1) = 0 ∧ 2 * orbit z₀ (a + d + 1 + 1) = orbit z₀ (a + d + 1) + 1 := by
  obtain ⟨-, -, hda, hda1⟩ := hs
  have h1 : 2 ^ d * orbit z₀ (a + d) = 3 ^ d * orbit z₀ a :=
    orbit_add_even a d (by rw [depth_def] at hda; exact two_pow_dvd_of_le (by omega))
  refine ⟨h1, orbit_add_even (a + 1) d (by
    rw [depth_def] at hda1; exact two_pow_dvd_of_le (by omega)), ?_⟩
  have hdep : depth z₀ (a + d) = 1 := by
    have hv := congrArg (padicValInt 2) h1
    rw [v2_mul (by positivity) (orbit_pos h _).ne', v2_mul (by positivity) (orbit_pos h _).ne',
      v2_two_pow, v2_three_pow] at hv
    rw [depth_def] at hda ⊢
    omega
  have h2 := depth_succ_of_pos h (show 0 < depth z₀ (a + d) by omega)
  exact ⟨hdep, h2.1, by omega, depth_succ_of_zero h (show depth z₀ (a + d + 1) = 0 by omega)⟩

/-! Integrality of the scaled prefix forms -/

/-- The number of `3z/2` steps among the first `t` steps. -/
def evenCount (z₀ : ℤ) : ℕ → ℕ
  | 0 => 0
  | t + 1 => evenCount z₀ t + if Even (orbit z₀ t) then 1 else 0

theorem prefixForm_spec (z₀ : ℤ) (t : ℕ) :
    (prefixForm z₀ t).1 = 3 ^ evenCount z₀ t / 2 ^ t ∧
      ∃ q : ℤ, (prefixForm z₀ t).2 = q / 2 ^ t := by
  induction t with
  | zero => exact ⟨by simp [prefixForm, evenCount], 0, by simp [prefixForm]⟩
  | succ t ih =>
    obtain ⟨h1, q, h2⟩ := ih
    by_cases he : Even (orbit z₀ t)
    · rw [prefixForm_succ_even he]
      refine ⟨?_, 3 * q, ?_⟩
      · simp only [evenCount, he, ↓reduceIte, h1]
        field_simp
        ring
      · simp only [h2]
        push_cast
        field_simp
        ring
    · have ho : Odd (orbit z₀ t) := Int.not_even_iff_odd.mp he
      rw [prefixForm_succ_odd ho]
      refine ⟨?_, q + 2 ^ t, ?_⟩
      · simp only [evenCount, he, ↓reduceIte, h1]
        field_simp
        ring
      · simp only [h2]
        push_cast
        field_simp
        ring

theorem scaled_sum (z₀ : ℤ) (κ : Fin 4 → ℤ) (τ : Fin 4 → ℕ) (K : ℕ) (hτ : ∀ i, τ i ≤ K) :
    ∃ p q : ℤ, (∑ i, ((2 : ℚ) ^ K * κ i) • prefixForm z₀ (τ i)) = ((p : ℚ), (q : ℚ)) ∧
      p = ∑ i, κ i * 2 ^ (K - τ i) * 3 ^ evenCount z₀ (τ i) := by
  choose q hq using fun t => (prefixForm_spec z₀ t).2
  refine ⟨∑ i, κ i * 2 ^ (K - τ i) * 3 ^ evenCount z₀ (τ i),
    ∑ i, κ i * 2 ^ (K - τ i) * q (τ i), ?_, rfl⟩
  have hpow : ∀ i, (2 : ℚ) ^ K = 2 ^ (K - τ i) * 2 ^ τ i := fun i => by
    rw [← pow_add]; congr 1; have := hτ i; omega
  ext
  · simp only [Prod.fst_sum, Prod.smul_fst, smul_eq_mul]
    push_cast
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [(prefixForm_spec z₀ (τ i)).1, hpow i]
    field_simp
  · simp only [Prod.snd_sum, Prod.smul_snd, smul_eq_mul]
    push_cast
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hq (τ i), hpow i]
    field_simp

theorem formValue_sum (z₀ : ℤ) (c : Fin 4 → ℚ) (H : Fin 4 → ℚ × ℚ) :
    formValue z₀ (∑ i, c i • H i) = ∑ i, c i * formValue z₀ (H i) := by
  simp only [Fin.sum_univ_four, formValue, Prod.fst_add, Prod.snd_add, Prod.smul_fst,
    Prod.smul_snd, smul_eq_mul]
  ring

theorem shift_pair {z₀ : ℤ} {d a b c : ℕ} (hβ : Odd (kappa z₀ d a b c 3)) (hab : a < b)
    (hbc : b < c) (s₀ : ℕ) :
    ∃ p q : ℤ, (∑ i, ((2 : ℚ) ^ (c + 1 + s₀) * kappa z₀ d a b c i) •
        prefixForm z₀ (tau a b c i + s₀)) = ((p : ℚ), (q : ℚ)) ∧ Odd p := by
  obtain ⟨p, q, hpq, hp⟩ := scaled_sum z₀ (kappa z₀ d a b c) (fun i => tau a b c i + s₀)
    (c + 1 + s₀) (fun i => by fin_cases i <;> simp [tau] <;> omega)
  refine ⟨p, q, hpq, ?_⟩
  rw [hp]
  have e0 : c + 1 + s₀ - (a + s₀) = (c - a) + 1 := by omega
  have e1 : c + 1 + s₀ - (b + s₀) = (c - b) + 1 := by omega
  have e2 : c + 1 + s₀ - (b + 1 + s₀) = (c - b - 1) + 1 := by omega
  have e3 : c + 1 + s₀ - (c + 1 + s₀) = 0 := by omega
  simp only [Fin.sum_univ_four, tau, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val, e0, e1, e2, e3]
  have hev : ∀ (x m : ℤ) (n : ℕ), Even (x * 2 ^ (n + 1) * m) := fun x m n =>
    ⟨x * 2 ^ n * m, by ring⟩
  have h3 : Odd (kappa z₀ d a b c 3 * 2 ^ 0 * 3 ^ evenCount z₀ (c + 1 + s₀)) := by
    simpa using hβ.mul (Odd.pow (by decide : Odd (3 : ℤ)))
  exact (((hev _ _ _).add (hev _ _ _)).add (hev _ _ _)).add_odd h3

theorem v2_odd {x : ℤ} (hx : Odd x) : padicValInt 2 x = 0 := by
  apply padicValInt.eq_zero_of_not_dvd
  intro hd
  have : Even x := even_iff_two_dvd.mpr (by exact_mod_cast hd)
  exact (Int.not_even_iff_odd.mpr hx) this

theorem two_pow_v2_le_abs {x : ℤ} (hx : x ≠ 0) : (2 : ℤ) ^ padicValInt 2 x ≤ |x| :=
  Int.le_of_dvd (abs_pos.mpr hx) ((dvd_abs _ _).mpr (two_pow_dvd_of_le le_rfl))

theorem odd_gcd_of_odd {p q : ℤ} (hp : Odd p) : Odd (Int.gcd p q) := by
  have h1 : Int.gcd p q ∣ p.natAbs := Int.gcd_dvd_natAbs_left p q
  exact Odd.of_dvd_nat (Int.natAbs_odd.mpr hp) h1

theorem fork_data {z₀ : ℤ} (h : 0 < z₀) {d a b c r s : ℕ}
    (ha : IsStart z₀ d a) (hb : IsStart z₀ d b) (hc : IsStart z₀ d c)
    (hr : 2 ≤ r) (hrE : r = padicValInt 2 (e z₀ d a - e z₀ d b))
    (hsE : s = padicValInt 2 (e z₀ d b - e z₀ d c)) (hrs : r + 2 ≤ s) :
    ∃ α β : ℤ, kappa z₀ d a b c = ![α, -α, -β, β] ∧ Odd β ∧ α ≠ 0 ∧
      padicValInt 2 α + r + 1 = s ∧ 
      deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c = α * deltaE z₀ d a b ∧
      padicValInt 2 (α * deltaE z₀ d a b) + 1 = s ∧
      deltaO z₀ d b c = orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1) ∧
      deltaE z₀ d a b ≠ 0 ∧ deltaO z₀ d b c ≠ 0 := by
  obtain ⟨-, -, fa3, fa4, fa5, fa6⟩ := start_facts h ha
  obtain ⟨-, -, fb3, fb4, fb5, fb6⟩ := start_facts h hb
  obtain ⟨-, -, fc3, fc4, fc5, fc6⟩ := start_facts h hc
  have hdO : deltaO z₀ d b c = orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1) := by
    unfold deltaO e
    omega
  have h2O : 2 * deltaO z₀ d b c = 3 * (e z₀ d b - e z₀ d c) := by
    unfold e
    omega
  have hbc0 : e z₀ d b - e z₀ d c ≠ 0 := by
    intro h0
    rw [h0, v2_zero] at hsE
    omega
  have hO0' : deltaO z₀ d b c ≠ 0 := by
    intro h0
    rw [h0] at h2O
    omega
  have hvO : padicValInt 2 (deltaO z₀ d b c) + 1 = s := by
    have hv := congrArg (padicValInt 2) h2O
    rw [v2_mul (by norm_num) hO0', v2_mul (by norm_num) hbc0, v2_two, v2_three] at hv
    omega
  obtain ⟨hE0, hO0, α, β, hg0, hβ, hα, hodd, hα0, hvα, hcop⟩ :=
    fork_arith (E := deltaE z₀ d a b) (O := deltaO z₀ d b c) hrE.symm hr hvO hrs
  have hQ : deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c = α * deltaE z₀ d a b := by
    have hG : gStar z₀ d a b c = ((deltaE z₀ d a b).gcd (deltaO z₀ d b c) : ℤ) := rfl
    have h1 : deltaE z₀ d a b * deltaO z₀ d b c =
        ((deltaE z₀ d a b).gcd (deltaO z₀ d b c) : ℤ) * (α * deltaE z₀ d a b) := by
      linear_combination (deltaE z₀ d a b) * hα
    rw [h1, hG]
    exact Int.mul_ediv_cancel_left _ hg0
  have hαq : deltaO z₀ d b c / gStar z₀ d a b c = α := Int.ediv_eq_of_eq_mul_right hg0 hα
  have hβq : deltaE z₀ d a b / gStar z₀ d a b c = β := Int.ediv_eq_of_eq_mul_right hg0 hβ
  refine ⟨α, β, ?_, hodd, hα0, hvα, hQ, ?_, hdO, hE0, hO0⟩
  · unfold kappa
    rw [hαq, hβq]
  · have hvE : padicValInt 2 (deltaE z₀ d a b) = r := hrE.symm
    rw [v2_mul hα0 hE0]
    omega

theorem fork_values {z₀ : ℤ} (h : 0 < z₀) {d a b c r s : ℕ}
    (ha : IsStart z₀ d a) (hb : IsStart z₀ d b) (hc : IsStart z₀ d c)
    (hr : 2 ≤ r) (hrE : r = padicValInt 2 (e z₀ d a - e z₀ d b))
    (hsE : s = padicValInt 2 (e z₀ d b - e z₀ d c)) (hrs : r + 2 ≤ s) :
    Finset.univ.gcd (kappa z₀ d a b c) = 1 ∧
    kappa z₀ d a b c 0 + kappa z₀ d a b c 1 = 0 ∧
    kappa z₀ d a b c 2 + kappa z₀ d a b c 3 = 0 ∧
    ∑ i, kappa z₀ d a b c i * bankValue z₀ d a b c i = 0 ∧
    kappa z₀ d a b c 0 * orbit z₀ (a + (d + 1)) + kappa z₀ d a b c 1 * orbit z₀ (b + (d + 1)) +
      kappa z₀ d a b c 2 * orbit z₀ (b + 1 + (d + 1)) +
      kappa z₀ d a b c 3 * orbit z₀ (c + 1 + (d + 1)) =
        deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c ∧
    kappa z₀ d a b c 0 * orbit z₀ a + kappa z₀ d a b c 1 * orbit z₀ b +
      kappa z₀ d a b c 2 * orbit z₀ (b + 1) + kappa z₀ d a b c 3 * orbit z₀ (c + 1) = 0 := by
  obtain ⟨α, β, hκ, hβodd, hα0, hvα, hQ, hvQ, hdO, hE0, hO0⟩ := fork_data h ha hb hc hr hrE hsE hrs
  obtain ⟨fa1, fa2, fa3, fa4, fa5, fa6⟩ := start_facts h ha
  obtain ⟨fb1, fb2, fb3, fb4, fb5, fb6⟩ := start_facts h hb
  obtain ⟨fc1, fc2, fc3, fc4, fc5, fc6⟩ := start_facts h hc
  have hEa : Even (e z₀ d a) := even_of_depth_pos (t := a + d) (by omega)
  have hEb : Even (e z₀ d b) := even_of_depth_pos (t := b + d) (by omega)
  have hOb : Odd (orbit z₀ (b + d + 1)) := odd_of_depth_zero h fb5
  have hOc : Odd (orbit z₀ (c + d + 1)) := odd_of_depth_zero h fc5
  have hne1 : e z₀ d a ≠ e z₀ d b := sub_ne_zero.mp hE0
  have hne2 : orbit z₀ (b + d + 1) ≠ orbit z₀ (c + d + 1) := by
    intro h0
    apply hO0
    rw [hdO, h0, sub_self]
  obtain ⟨⟨hgcd, hm1, hm2, hval⟩, hS, -, -⟩ :=
    fourValueForm_holds _ _ _ _ hEa hEb hOb hOc hne1 hne2
  have hsv : splitVector (e z₀ d a) (e z₀ d b) (orbit z₀ (b + d + 1)) (orbit z₀ (c + d + 1)) =
      kappa z₀ d a b c := by
    unfold kappa splitVector gStar deltaE
    rw [hdO]
  rw [hsv] at hgcd hm1 hm2 hval hS
  have hbank : bankValue z₀ d a b c =
      ![e z₀ d a, e z₀ d b, orbit z₀ (b + d + 1), orbit z₀ (c + d + 1)] := by
    have e2 : 3 * e z₀ d b / 2 = orbit z₀ (b + d + 1) := by unfold e; omega
    have e3 : 3 * e z₀ d c / 2 = orbit z₀ (c + d + 1) := by unfold e; omega
    unfold bankValue
    rw [e2, e3]
  have i0 : orbit z₀ (a + (d + 1)) = shortcut (e z₀ d a) := rfl
  have i1 : orbit z₀ (b + (d + 1)) = shortcut (e z₀ d b) := rfl
  have i2 : orbit z₀ (b + 1 + (d + 1)) = shortcut (orbit z₀ (b + d + 1)) := by
    rw [show b + 1 + (d + 1) = b + d + 1 + 1 by ring]; rfl
  have i3 : orbit z₀ (c + 1 + (d + 1)) = shortcut (orbit z₀ (c + d + 1)) := by
    rw [show c + 1 + (d + 1) = c + d + 1 + 1 by ring]; rfl
  have hRHS : (e z₀ d a - e z₀ d b) * (orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1)) /
      ((Int.gcd (e z₀ d a - e z₀ d b) (orbit z₀ (b + d + 1) - orbit z₀ (c + d + 1)) : ℕ) : ℤ) =
        deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c := by
    rw [← hdO]; rfl
  refine ⟨hgcd, hm1, hm2, by rw [hbank]; exact hval, ?_, ?_⟩
  · rw [i0, i1, i2, i3, ← hRHS, ← hS]
    simp [splitValue, Fin.sum_univ_four]
  · have hv : kappa z₀ d a b c 0 * orbit z₀ (a + d) + kappa z₀ d a b c 1 * orbit z₀ (b + d) +
        kappa z₀ d a b c 2 * orbit z₀ (b + d + 1) + kappa z₀ d a b c 3 * orbit z₀ (c + d + 1) =
          0 := by
      simpa [Fin.sum_univ_four, e] using hval
    have fb2' : 2 ^ d * orbit z₀ (b + d + 1) = 3 ^ d * orbit z₀ (b + 1) := by
      rw [show b + d + 1 = b + 1 + d by ring]; exact fb2
    have fc2' : 2 ^ d * orbit z₀ (c + d + 1) = 3 ^ d * orbit z₀ (c + 1) := by
      rw [show c + d + 1 = c + 1 + d by ring]; exact fc2
    have key : (3 : ℤ) ^ d * (kappa z₀ d a b c 0 * orbit z₀ a + kappa z₀ d a b c 1 * orbit z₀ b +
        kappa z₀ d a b c 2 * orbit z₀ (b + 1) + kappa z₀ d a b c 3 * orbit z₀ (c + 1)) = 0 := by
      linear_combination (2 : ℤ) ^ d * hv - kappa z₀ d a b c 0 * fa1 - kappa z₀ d a b c 1 * fb1 -
        kappa z₀ d a b c 2 * fb2' - kappa z₀ d a b c 3 * fc2'
    exact (mul_eq_zero.mp key).resolve_left (by positivity)

theorem shift_value {z₀ : ℤ} {d a b c s₀ : ℕ} {p q : ℤ}
    (hpq : (∑ i, ((2 : ℚ) ^ (c + 1 + s₀) * kappa z₀ d a b c i) •
        prefixForm z₀ (tau a b c i + s₀)) = ((p : ℚ), (q : ℚ))) :
    (p : ℚ) * z₀ + q = (2 : ℚ) ^ (c + 1 + s₀) *
      ∑ i, (kappa z₀ d a b c i : ℚ) * (orbit z₀ (tau a b c i + s₀) : ℚ) := by
  have h1 := congrArg (formValue z₀) hpq
  rw [formValue_sum] at h1
  simp only [formValue_prefixForm] at h1
  have h2 : formValue z₀ ((p : ℚ), (q : ℚ)) = (p : ℚ) * z₀ + q := rfl
  rw [h2] at h1
  rw [← h1, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

theorem fork_properties {z₀ : ℤ} (h : 0 < z₀) {d a b c r s : ℕ}
    (ha : IsStart z₀ d a) (hb : IsStart z₀ d b) (hc : IsStart z₀ d c)
    (hab : a < b) (hbc : b < c)
    (hr : 2 ≤ r) (hrE : r = padicValInt 2 (e z₀ d a - e z₀ d b))
    (hsE : s = padicValInt 2 (e z₀ d b - e z₀ d c)) (hrs : r + 2 ≤ s) :
    ForkProperties z₀ d a b c r s := by
  obtain ⟨α, β, hκ, hβodd, hα0, hvα, hQ, hvQ, hdO, hE0, hO0⟩ :=
    fork_data h ha hb hc hr hrE hsE hrs
  obtain ⟨hgcd, hm1, hm2, hval, hS1, hz⟩ := fork_values h ha hb hc hr hrE hsE hrs
  have hβ3 : Odd (kappa z₀ d a b c 3) := by simpa [hκ] using hβodd
  refine ⟨⟨?_, ?_, hgcd, hm1, hm2, hval⟩, ?_, ?_, ?_, ?_⟩
  · intro i
    fin_cases i
    exacts [ha.1, hb.1, hb.2.1, hc.2.1]
  · intro i
    fin_cases i
    exacts [ha.2.2.1, hb.2.2.1, hb.2.2.2, hc.2.2.2]
  · obtain ⟨p, q, hpq, hpodd⟩ := shift_pair hβ3 hab hbc 0
    have hv := shift_value hpq
    have hzq : (kappa z₀ d a b c 0 : ℚ) * orbit z₀ a + kappa z₀ d a b c 1 * orbit z₀ b +
        kappa z₀ d a b c 2 * orbit z₀ (b + 1) + kappa z₀ d a b c 3 * orbit z₀ (c + 1) = 0 := by
      exact_mod_cast hz
    have hpq0 : (p : ℚ) * z₀ + q = 0 := by
      rw [hv]
      simp only [Fin.sum_univ_four, tau, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val, add_zero]
      rw [hzq, mul_zero]
    refine ⟨p, hpodd, fun h0 => by simp [h0] at hpodd, ?_⟩
    have hI : initialForm z₀ d a b c = ((p : ℚ), (q : ℚ)) := by
      simpa [initialForm] using hpq
    rw [hI]
    ext
    · rfl
    · simp only
      linarith
  · intro j
    obtain ⟨p, q, hpq, hpodd⟩ := shift_pair hβ3 hab hbc (d + j)
    refine ⟨p, q, ?_, hpodd, odd_gcd_of_odd hpodd⟩
    simpa [shiftedForm, add_assoc] using hpq
  · obtain ⟨p, q, hpq, hpodd⟩ := shift_pair hβ3 hab hbc (d + 1)
    have hv := shift_value hpq
    have hS1q : (kappa z₀ d a b c 0 : ℚ) * orbit z₀ (a + (d + 1)) +
        kappa z₀ d a b c 1 * orbit z₀ (b + (d + 1)) +
        kappa z₀ d a b c 2 * orbit z₀ (b + 1 + (d + 1)) +
        kappa z₀ d a b c 3 * orbit z₀ (c + 1 + (d + 1)) =
          ((deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c : ℤ) : ℚ) := by
      exact_mod_cast hS1
    have hpqv : (p : ℚ) * z₀ + q =
        (2 : ℚ) ^ (c + 1 + (d + 1)) *
          ((deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c : ℤ) : ℚ) := by
      rw [hv]
      simp only [Fin.sum_univ_four, tau, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val]
      rw [hS1q]
    have hpqZ : p * z₀ + q =
        2 ^ (c + 1 + d + 1) * (deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c) := by
      exact_mod_cast hpqv
    have hQ0 : α * deltaE z₀ d a b ≠ 0 := mul_ne_zero hα0 hE0
    have hne : p * z₀ + q ≠ 0 := by
      rw [hpqZ, hQ]
      exact mul_ne_zero (by positivity) hQ0
    refine ⟨p, q, ?_, hpqZ, hne, ?_⟩
    · simpa [shiftedForm, add_assoc] using hpq
    · have hn : ((Int.gcd p q : ℕ) : ℤ) ∣ p * z₀ + q :=
        dvd_add (dvd_mul_of_dvd_left (Int.gcd_dvd_left p q) _) (Int.gcd_dvd_right p q)
      obtain ⟨w, hw⟩ := hn
      have hn0 : ((Int.gcd p q : ℕ) : ℤ) ≠ 0 := by
        have := (odd_gcd_of_odd (q := q) hpodd).pos
        exact_mod_cast this.ne'
      have hw0 : w ≠ 0 := by
        rintro rfl
        exact hne (by simpa using hw)
      have hdiv : (p * z₀ + q) / ((Int.gcd p q : ℕ) : ℤ) = w := by
        rw [hw]; exact Int.mul_ediv_cancel_left _ hn0
      rw [hdiv]
      have hvw := congrArg (padicValInt 2) hw
      rw [v2_mul hn0 hw0, v2_odd (x := ((Int.gcd p q : ℕ) : ℤ)) (by exact_mod_cast (odd_gcd_of_odd (q := q) hpodd)),
        hpqZ, hQ, v2_mul (by positivity) hQ0, v2_two_pow] at hvw
      omega
  · rw [hκ]
    simp only [Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val,
      abs_neg]
    have h1 := two_pow_v2_le_abs hα0
    have h2 : 1 ≤ |β| := Int.one_le_abs (by rintro rfl; simp at hβodd)
    have h3 : (2 : ℤ) ^ (s - r) = 2 * 2 ^ padicValInt 2 α := by
      rw [show s - r = padicValInt 2 α + 1 by omega, pow_succ]; ring
    omega

theorem claim : statement := by
  intro z₀ hz hdiv V hinf
  have h : 0 < z₀ := by omega
  obtain ⟨d, hdV, hSinf, hfin⟩ := exists_min_pd_depth hinf
  obtain ⟨T₀, hT₀⟩ := exists_pd_depth_ge hfin
  have hstart := exists_start h hdiv hSinf hT₀
  refine ⟨d, hdV, hstart, fun T K => ?_⟩
  have hA : {a | T ≤ a ∧ IsStart z₀ d a}.Infinite :=
    Set.infinite_of_forall_exists_gt fun n => by
      obtain ⟨a, ha1, ha2⟩ := hstart (max T (n + 1))
      exact ⟨a, ⟨by omega, ha2⟩, by omega⟩
  have hf : Function.Injective (e z₀ d) := fun x y hxy => by
    have := orbit_injective hdiv (show orbit z₀ (x + d) = orbit z₀ (y + d) from hxy)
    omega
  obtain ⟨a, b, c, haA, hbA, hcA, hab, hbc, hv1, hm, hv2⟩ :=
    exists_contact_triple hA hf (max K 2)
  exact ⟨a, b, c, _, _, haA.1, hab, hbc, haA.2, hbA.2, hcA.2, rfl, hv1, hm, rfl, hv2,
    fork_properties h haA.2 hbA.2 hcA.2 hab hbc (by omega) rfl rfl hv2⟩

end Collatz.L4315
