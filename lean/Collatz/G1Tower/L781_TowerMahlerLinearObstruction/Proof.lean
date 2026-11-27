/-
Collatz/G1Tower/L781_TowerMahlerLinearObstruction/Proof.lean -- proof of
claim L781.

Wiki claim: wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Dilation calculus: `dil c` acts on coefficients by `dil_coeff`, is
  compatible with composition (`dil_dil`), power series (`dil_ofPS`),
  polynomials and rational functions (`dil_polyL`, `dil_ratL`).
* Support-clustering criterion: for exponents `S` with growing gaps and
  clustered blocks, a relation `sum_a P_a(x) H(x^(b^a)) = Q(x)` is
  cleared of denominators and read at the minimum coefficient valuation
  of the dilated series, which a clustering index makes unique, so all
  `P_a` and `Q` vanish (`main_mahler`, with `supportHyp_imp` reducing
  `SupportHyp` to its gap and ratio form).
* The literal tower: the recursion for the headrooms is bounded above
  and below (`headroom_lower`, `headroom_upper`), giving finite stopping
  (`headroom_exists`), run lengths growing with the block index
  (`windowRun_ge`, `windowRun_le`, `anchor_ge`), the concatenated word
  `towerRun` as block prefixes (`Lw`, `towerRun_block`), and hence the
  hypotheses of the criterion for `Stower` (`Stower_hyps`, `part1`).
* Affine systems: a finite common-base system over `RatFunc ℚ` is
  reduced to a polynomial Mahler relation on the target
  (`part4_gen`, using `dil_ratL`), so no target satisfying
  `NoMahlerRelation` is affinely represented (`part4` for `Hstar`).
* Grouped totals: the coefficients of `groupBlock` telescope over run
  indices (`blockPoly_coeff`, `groupBlock_coeff`, `grouped_coeff`), so
  `groupedTotal q a` equals `Hstar` up to a polynomial
  (`ofPS_eventually`), and `affine_add_poly` transfers the exclusion
  (`part5`).
* The claim composes the five conjuncts: `part1`; the order-4 box is
  `part1` at base 2; the general criterion is `main_mahler` through
  `supportHyp_imp`; `part4`; `part5`.
-/
import Collatz.G1Tower.L781_TowerMahlerLinearObstruction.Statement

open Filter Topology
open scoped RatFunc

namespace Collatz.L781

theorem polyL_eq (P : Polynomial ℚ) :
    polyL P = HahnSeries.ofPowerSeries ℤ ℚ (P : PowerSeries ℚ) := by
  unfold polyL ratL
  rw [RatFunc.coe_coe]
  rfl

theorem dil_coeff (c : ℕ) (hc : 0 < c) (f : LaurentSeries ℚ) (n : ℤ) :
    (dil c f).coeff n = if (c : ℤ) ∣ n then f.coeff (n / c) else 0 := by
  unfold dil
  rw [dif_pos hc]
  split_ifs with h
  · obtain ⟨k, rfl⟩ := h
    have : (c : ℤ) * k / c = k := by
      rw [Int.mul_ediv_cancel_left]; exact_mod_cast hc.ne'
    rw [this]
    exact HahnSeries.embDomain_coeff (a := k)
  · apply HahnSeries.embDomain_of_notMem_range
    rintro ⟨k, hk⟩
    exact h ⟨k, hk.symm⟩

theorem dil_one (f : LaurentSeries ℚ) : dil 1 f = f := by
  ext n
  rw [dil_coeff 1 one_pos]
  simp

theorem dil_dil (c c' : ℕ) (hc : 0 < c) (hc' : 0 < c') (f : LaurentSeries ℚ) :
    dil c (dil c' f) = dil (c * c') f := by
  ext n
  rw [dil_coeff c hc, dil_coeff (c * c') (Nat.mul_pos hc hc')]
  have hc0 : (c : ℤ) ≠ 0 := by exact_mod_cast hc.ne'
  by_cases h1 : (c : ℤ) ∣ n
  · obtain ⟨k, rfl⟩ := h1
    have hc0' : (c' : ℤ) ≠ 0 := by exact_mod_cast hc'.ne'
    rw [if_pos (dvd_mul_right _ _), Int.mul_ediv_cancel_left _ hc0, dil_coeff c' hc', Nat.cast_mul]
    by_cases h : (c' : ℤ) ∣ k
    · obtain ⟨t, rfl⟩ := h
      rw [if_pos (dvd_mul_right _ _), if_pos (by rw [← mul_assoc]; exact dvd_mul_right _ _),
        ← mul_assoc, Int.mul_ediv_cancel_left _ hc0', Int.mul_ediv_cancel_left _ (mul_ne_zero hc0 hc0')]
    · rw [if_neg h, if_neg (fun h' => h ((mul_dvd_mul_iff_left hc0).mp h'))]
  · rw [if_neg h1, if_neg]
    intro h2
    exact h1 (dvd_trans (by rw [Nat.cast_mul]; exact dvd_mul_right _ _) h2)

/-- dilated power series -/
noncomputable def pdil (c : ℕ) (f : PowerSeries ℚ) : PowerSeries ℚ :=
  PowerSeries.mk fun n => if c ∣ n then PowerSeries.coeff (n / c) f else 0

theorem pdil_coeff (c : ℕ) (f : PowerSeries ℚ) (n : ℕ) :
    PowerSeries.coeff n (pdil c f) = if c ∣ n then PowerSeries.coeff (n / c) f else 0 := by
  simp [pdil]

theorem dil_ofPS (c : ℕ) (hc : 0 < c) (f : PowerSeries ℚ) :
    dil c (HahnSeries.ofPowerSeries ℤ ℚ f) = HahnSeries.ofPowerSeries ℤ ℚ (pdil c f) := by
  ext n
  rw [dil_coeff c hc]
  rcases lt_or_ge n 0 with hn | hn
  · rw [PowerSeries.coeff_coe, PowerSeries.coeff_coe, if_pos hn]
    split_ifs with h1 h2
    · rfl
    · exact absurd (Int.ediv_neg_of_neg_of_pos hn (by exact_mod_cast hc)) h2
    · rfl
  · lift n to ℕ using hn
    rw [HahnSeries.ofPowerSeries_apply_coeff, pdil_coeff]
    simp only [Int.natCast_dvd_natCast, ← Int.natCast_div, HahnSeries.ofPowerSeries_apply_coeff]

noncomputable def hc (S : ℕ → ℕ) (n : ℕ) : ℚ := ∑ᶠ i : ℕ, if S i = n then (2 : ℚ) ^ i else 0

theorem hc_S {S : ℕ → ℕ} (hS : StrictMono S) (j : ℕ) : hc S (S j) = 2 ^ j := by
  unfold hc
  rw [finsum_eq_single _ j]
  · simp
  · intro i hi; rw [if_neg]; exact fun h => hi (hS.injective h)

theorem hc_cases {S : ℕ → ℕ} (hS : StrictMono S) (n : ℕ) :
    hc S n = 0 ∨ ∃ j, S j = n ∧ hc S n = 2 ^ j := by
  by_cases h : ∃ j, S j = n
  · obtain ⟨j, rfl⟩ := h; exact Or.inr ⟨j, rfl, hc_S hS j⟩
  · left; push Not at h; simp [hc, h]

theorem Hser_eq (S : ℕ → ℕ) : Hser S = HahnSeries.ofPowerSeries ℤ ℚ (PowerSeries.mk (hc S)) := rfl

noncomputable def Ed (S : ℕ → ℕ) (c : ℕ) : PowerSeries ℚ := pdil c (PowerSeries.mk (hc S))

theorem Ed_cases {S : ℕ → ℕ} (hS : StrictMono S) (c : ℕ) (hc0 : 0 < c) (n : ℕ) :
    PowerSeries.coeff n (Ed S c) = 0 ∨
      ∃ j', c * S j' = n ∧ PowerSeries.coeff n (Ed S c) = 2 ^ j' := by
  rw [Ed, pdil_coeff]
  split_ifs with hd
  · obtain ⟨t, rfl⟩ := hd
    rw [Nat.mul_div_cancel_left _ hc0, PowerSeries.coeff_mk]
    rcases hc_cases hS t with h0 | ⟨j', hj', h2⟩
    · exact Or.inl h0
    · exact Or.inr ⟨j', by rw [hj'], h2⟩
  · exact Or.inl rfl

theorem Ed_main {S : ℕ → ℕ} (hS : StrictMono S) (c : ℕ) (hc0 : 0 < c) (j : ℕ) :
    PowerSeries.coeff (c * S j) (Ed S c) = 2 ^ j := by
  rw [Ed, pdil_coeff, if_pos (dvd_mul_right _ _), Nat.mul_div_cancel_left _ hc0,
    PowerSeries.coeff_mk, hc_S hS]

theorem main_mahler (S : ℕ → ℕ) (hS : StrictMono S)
    (hgap : ∀ D, ∃ J, ∀ j ≥ J, S j + D < S (j + 1))
    (hclus : ∀ G D N, ∃ k ≥ N, S (k + G) + D < 2 * S k) :
    NoMahlerRelation (Hser S) := by
  intro b hb m P Q hrel
  classical
  have hb0 : ∀ a : ℕ, 0 < b ^ a := fun a => pow_pos (by omega) a
  have hps : ∑ a : Fin (m + 1), (P a : PowerSeries ℚ) * Ed S (b ^ (a : ℕ)) =
      (Q : PowerSeries ℚ) := by
    apply HahnSeries.ofPowerSeries_injective (Γ := ℤ)
    rw [map_sum, ← polyL_eq, ← hrel]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [map_mul, ← polyL_eq, Ed, ← dil_ofPS _ (hb0 _)]
    rfl
  by_cases hP : ∀ a, P a = 0
  · refine ⟨hP, ?_⟩
    simp only [hP, Polynomial.coe_zero, zero_mul, Finset.sum_const_zero] at hps
    exact Polynomial.coe_eq_zero_iff.mp hps.symm
  exfalso
  push Not at hP
  obtain ⟨a0, hPa0, ha0min⟩ : ∃ a0, P a0 ≠ 0 ∧ ∀ a, P a ≠ 0 → a0 ≤ a := by
    obtain ⟨a1, ha1⟩ := hP
    have hZne : (Finset.univ.filter (fun a => P a ≠ 0)).Nonempty :=
      ⟨a1, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha1⟩⟩
    refine ⟨(Finset.univ.filter (fun a => P a ≠ 0)).min' hZne, ?_, fun a ha => Finset.min'_le _ a (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ha⟩)⟩
    have := Finset.min'_mem _ hZne
    simpa using this
  obtain ⟨D, hdegD⟩ : ∃ D, ∀ a, (P a).natDegree ≤ D :=
    ⟨∑ a, (P a).natDegree, fun a => Finset.single_le_sum (f := fun a => (P a).natDegree)
      (fun _ _ => Nat.zero_le _) (Finset.mem_univ a)⟩
  obtain ⟨v0, hv0⟩ : ∃ v0, (P a0).natDegree = v0 := ⟨_, rfl⟩
  have hc0 : (P a0).coeff v0 ≠ 0 := by
    rw [← hv0, Polynomial.coeff_natDegree]; exact Polynomial.leadingCoeff_ne_zero.mpr hPa0
  have hc0pos : 0 < |(P a0).coeff v0| := abs_pos.mpr hc0
  obtain ⟨M, hM⟩ : ∃ M : ℚ, ∑ a, ∑ u ∈ Finset.range (D + 1), |(P a).coeff u| ≤ M := ⟨_, le_rfl⟩
  obtain ⟨G, hG⟩ := pow_unbounded_of_one_lt (M / |(P a0).coeff v0|) (one_lt_two : (1:ℚ) < 2)
  have hG' : M < |(P a0).coeff v0| * 2 ^ G := by rwa [div_lt_iff₀ hc0pos, mul_comm] at hG
  obtain ⟨J, hJ⟩ := hgap D
  obtain ⟨k, hkN, hk⟩ := hclus G D (J + Q.natDegree + D + 1)
  obtain ⟨B0, hB0⟩ : ∃ B0, b ^ (a0 : ℕ) = B0 := ⟨_, rfl⟩
  have hB0pos : 0 < B0 := hB0 ▸ hb0 _
  obtain ⟨e, he⟩ : ∃ e, e = B0 * S (k + G) + v0 := ⟨_, rfl⟩
  have hjS : k + G ≤ S (k + G) := hS.id_le _
  have hBS : S (k + G) ≤ B0 * S (k + G) := Nat.le_mul_of_pos_left _ hB0pos
  have hv0D : v0 ≤ D := hv0 ▸ hdegD a0
  have heQ : Q.natDegree < e := by omega
  have hcoe : (∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1),
      (P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ)))) = 0 := by
    have h1 := congrArg (PowerSeries.coeff e) hps
    rw [map_sum, Polynomial.coeff_coe, Polynomial.coeff_eq_zero_of_natDegree_lt heQ] at h1
    rw [← h1]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
    simp only [Polynomial.coeff_coe]
  have hsplit : (∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1),
      (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0)) =
        (P a0).coeff v0 * 2 ^ (k + G) := by
    rw [Finset.sum_eq_single_of_mem a0 (Finset.mem_univ _) (fun a _ ha => by simp [ha])]
    rw [Finset.sum_eq_single_of_mem v0 (by simp; omega) (fun u _ hu => by simp [hu])]
    simp
  have hgsum : (∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1),
      ((P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ))) -
        (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0))) =
          -((P a0).coeff v0 * 2 ^ (k + G)) := by
    simp only [Finset.sum_sub_distrib]
    rw [hcoe, hsplit]; ring
  have hbound : ∀ a : Fin (m + 1), ∀ u ∈ Finset.range (e + 1),
      |(P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ))) -
        (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0)| ≤
          |(P a).coeff u| * 2 ^ k := by
    intro a u hu
    rw [Finset.mem_range] at hu
    by_cases hmain : a = a0 ∧ u = v0
    · obtain ⟨h1, h2⟩ := hmain
      subst h1 h2
      rw [if_pos rfl, if_pos rfl, hB0, show e - u = B0 * S (k + G) by omega, Ed_main hS _ hB0pos]
      simp only [sub_self, abs_zero]
      positivity
    · have hite : (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0) =
          (0:ℚ) := by
        by_cases h1 : a = a0
        · rw [if_pos h1, if_neg (fun h2 => hmain ⟨h1, h2⟩)]
        · rw [if_neg h1]
      rw [hite, sub_zero]
      by_cases hcu : (P a).coeff u = 0
      · rw [hcu]; simp
      have hPa : P a ≠ 0 := fun h => hcu (by rw [h]; simp)
      have hu_deg : u ≤ (P a).natDegree := Polynomial.le_natDegree_of_ne_zero hcu
      have ha0a : a0 ≤ a := ha0min a hPa
      rcases Ed_cases hS _ (hb0 (a : ℕ)) (e - u) with h0 | ⟨j', hj'1, hj'2⟩
      · rw [h0]; simp
      rw [hj'2, abs_mul, abs_of_pos (by positivity : (0:ℚ) < 2 ^ j')]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      apply pow_le_pow_right₀ (by norm_num)
      by_cases haa : a = a0
      · subst haa
        exfalso
        have hune : u ≠ v0 := fun h => hmain ⟨rfl, h⟩
        have huv : u < v0 := lt_of_le_of_ne (hv0 ▸ hu_deg) hune
        rw [hB0] at hj'1
        rcases le_or_gt (S j') (S (k + G)) with hxy | hxy
        · have : B0 * S j' ≤ B0 * S (k + G) := Nat.mul_le_mul_left _ hxy
          omega
        · have hj'gt : k + G < j' := hS.lt_iff_lt.mp hxy
          have h1 : S (k + G + 1) ≤ S j' := hS.monotone (by omega)
          have h2 := hJ (k + G) (by omega)
          have h3 : B0 * (S (k + G) + D + 1) ≤ B0 * S j' := Nat.mul_le_mul_left _ (by omega)
          have h4 : B0 * (S (k + G) + D + 1) = B0 * S (k + G) + B0 * (D + 1) := by ring
          have h5 : D + 1 ≤ B0 * (D + 1) := Nat.le_mul_of_pos_left _ hB0pos
          omega
      · have hlt : (a0 : ℕ) < a := lt_of_le_of_ne ha0a (fun h => haa (Fin.ext h).symm)
        have hBa : 2 * B0 ≤ b ^ (a : ℕ) := by
          rw [← hB0]
          calc 2 * b ^ (a0 : ℕ) ≤ b * b ^ (a0 : ℕ) := Nat.mul_le_mul_right _ hb
            _ = b ^ ((a0 : ℕ) + 1) := by ring
            _ ≤ b ^ (a : ℕ) := Nat.pow_le_pow_right (by omega) hlt
        have h1 : 2 * B0 * S j' ≤ b ^ (a : ℕ) * S j' := Nat.mul_le_mul_right _ hBa
        have h2 : D ≤ B0 * D := Nat.le_mul_of_pos_left _ hB0pos
        have h3 : B0 * (2 * S j') ≤ B0 * (S (k + G) + D) := by
          have : B0 * (2 * S j') = 2 * B0 * S j' := by ring
          have : B0 * (S (k + G) + D) = B0 * S (k + G) + B0 * D := by ring
          omega
        have h4 := Nat.le_of_mul_le_mul_left h3 hB0pos
        have h5 : S j' < S k := by omega
        exact (hS.lt_iff_lt.mp h5).le
  have habs : |∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1),
      ((P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ))) -
        (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0))| ≤
          M * 2 ^ k := by
    calc _ ≤ ∑ a : Fin (m + 1), |∑ u ∈ Finset.range (e + 1),
          ((P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ))) -
            (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0))| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1),
          |(P a).coeff u * PowerSeries.coeff (e - u) (Ed S (b ^ (a : ℕ))) -
            (if a = a0 then if u = v0 then (P a0).coeff v0 * 2 ^ (k + G) else 0 else 0)| :=
          Finset.sum_le_sum fun a _ => Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ a : Fin (m + 1), ∑ u ∈ Finset.range (e + 1), |(P a).coeff u| * 2 ^ k :=
          Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun u hu => hbound a u hu
      _ = (∑ a : Fin (m + 1), ∑ u ∈ Finset.range (D + 1), |(P a).coeff u|) * 2 ^ k := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_mul]
          refine (Finset.sum_subset (Finset.range_mono (by omega)) ?_).symm
          intro u _ hu'
          rw [Finset.mem_range, not_lt] at hu'
          rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by have := hdegD a; omega)]
          simp
      _ ≤ M * 2 ^ k := mul_le_mul_of_nonneg_right hM (by positivity)
  rw [hgsum, abs_neg, abs_mul, abs_of_pos (by positivity : (0:ℚ) < 2 ^ (k + G)), pow_add] at habs
  have h2k : (0:ℚ) < 2 ^ k := by positivity
  have := mul_lt_mul_of_pos_right hG' h2k
  nlinarith

theorem supportHyp_imp (S : ℕ → ℕ) (h : SupportHyp S) :
    StrictMono S ∧ (∀ D, ∃ J, ∀ j ≥ J, S j + D < S (j + 1)) ∧
      (∀ G D N, ∃ k ≥ N, S (k + G) + D < 2 * S k) := by
  obtain ⟨hS, hpos, hgap, k, hk, hclus⟩ := h
  refine ⟨hS, ?_, ?_⟩
  · intro D
    obtain ⟨J, hJ⟩ := eventually_atTop.mp (tendsto_atTop.mp hgap (D + 1))
    refine ⟨J, fun j hj => ?_⟩
    have h1 := hJ j hj
    have h2 := hS (Nat.lt_succ_self j)
    omega
  · intro G D N
    have h1 : ∀ᶠ i in atTop, (S (k i + G) : ℝ) / S (k i) < 3 / 2 :=
      (hclus G).eventually (gt_mem_nhds (by norm_num))
    have h2 : ∀ᶠ i in atTop, N + 2 * D + 1 ≤ k i := hk.eventually_ge_atTop _
    obtain ⟨i, hi1, hi2⟩ := (h1.and h2).exists
    refine ⟨k i, by omega, ?_⟩
    have hSk : k i ≤ S (k i) := hS.id_le _
    have hpos' : (0 : ℝ) < S (k i) := by exact_mod_cast hpos _
    rw [div_lt_iff₀ hpos'] at hi1
    have : (S (k i + G) : ℝ) + D < 2 * S (k i) := by
      have : (2 * D + 1 : ℝ) ≤ S (k i) := by exact_mod_cast (by omega : 2 * D + 1 ≤ S (k i))
      linarith
    exact_mod_cast this

/-! ### Tower combinatorics -/

theorem headroom_succ_of_gt (i h : ℕ) (hh : kap i < headroom i h) :
    headroom i (h + 1) = headroom i h - 2 * ((headroom i h - 3) / 5) - 2 := by
  simp only [headroom, if_pos hh]

theorem kap_ge (i : ℕ) : 25 ≤ kap i := by unfold kap; omega

theorem headroom_exists (i : ℕ) : ∃ h, headroom i h ≤ kap i := by
  by_contra hne
  push Not at hne
  have : ∀ h, headroom i h + h ≤ headroom i 0 := by
    intro h
    induction h with
    | zero => simp
    | succ h ih =>
      rw [headroom_succ_of_gt i h (hne h)]
      have := hne h
      have := kap_ge i
      omega
  have h1 := this (headroom i 0 + 1)
  omega

theorem numRuns_spec (i : ℕ) : headroom i (numRuns i) ≤ kap i :=
  Nat.sInf_mem (headroom_exists i)

theorem lt_numRuns (i h : ℕ) (hh : h < numRuns i) : kap i < headroom i h := by
  have := Nat.notMem_of_lt_sInf hh
  simp only [Set.mem_setOf_eq, not_le] at this
  exact this

theorem headroom_lower (i : ℕ) : ∀ h ≤ numRuns i, headroom i 0 ≤ 2 ^ h * headroom i h := by
  intro h
  induction h with
  | zero => intro _; simp
  | succ h ih =>
    intro hh
    have hlt : h < numRuns i := by omega
    have h1 := ih hlt.le
    have h2 := lt_numRuns i h hlt
    have h3 := kap_ge i
    have h4 : headroom i h ≤ 2 * headroom i (h + 1) := by
      rw [headroom_succ_of_gt i h h2]; omega
    calc headroom i 0 ≤ 2 ^ h * headroom i h := h1
      _ ≤ 2 ^ h * (2 * headroom i (h + 1)) := Nat.mul_le_mul_left _ h4
      _ = 2 ^ (h + 1) * headroom i (h + 1) := by ring

theorem headroom_upper (i : ℕ) : ∀ t ≤ numRuns i,
    headroom i (numRuns i - t) + 2 ≤ 2 ^ t * (kap i + 2) := by
  intro t
  induction t with
  | zero => intro _; rw [Nat.sub_zero, pow_zero, one_mul]; have := numRuns_spec i; omega
  | succ t ih =>
    intro ht
    have h1 := ih (by omega)
    have hlt : numRuns i - (t + 1) < numRuns i := by omega
    have h2 := lt_numRuns i _ hlt
    have h3 : numRuns i - t = numRuns i - (t + 1) + 1 := by omega
    rw [h3, headroom_succ_of_gt i _ h2] at h1
    have h4 := kap_ge i
    calc headroom i (numRuns i - (t + 1)) + 2 ≤
          2 * (headroom i (numRuns i - (t + 1)) -
            2 * ((headroom i (numRuns i - (t + 1)) - 3) / 5) - 2 + 2) := by omega
      _ ≤ 2 * (2 ^ t * (kap i + 2)) := Nat.mul_le_mul_left _ h1
      _ = 2 ^ (t + 1) * (kap i + 2) := by ring

theorem numRuns_ge (i G : ℕ) (h : 2 ^ G * kap i < headroom i 0) : G ≤ numRuns i := by
  by_contra hlt
  push Not at hlt
  have h1 := headroom_lower i (numRuns i) le_rfl
  have h2 := numRuns_spec i
  have h3 : 2 ^ numRuns i ≤ 2 ^ G := Nat.pow_le_pow_right (by norm_num) hlt.le
  have : 2 ^ numRuns i * headroom i (numRuns i) ≤ 2 ^ G * kap i := Nat.mul_le_mul h3 h2
  omega

theorem windowRun_ge (i h : ℕ) (h1 : 1 ≤ h) (h2 : h ≤ numRuns i) : 5 * i + 4 ≤ windowRun i h := by
  have := lt_numRuns i (h - 1) (by omega)
  unfold windowRun
  unfold kap at this
  omega

theorem windowRun_le (i s G : ℕ) (h1 : s < numRuns i) (h2 : s + 1 ≤ G) :
    windowRun i (numRuns i - s) ≤ 2 ^ G * (kap i + 2) := by
  have := headroom_upper i (s + 1) (by omega)
  have h3 : numRuns i - s - 1 = numRuns i - (s + 1) := by omega
  have h4 : 2 ^ (s + 1) ≤ 2 ^ G := Nat.pow_le_pow_right (by norm_num) h2
  have h5 : 2 ^ (s + 1) * (kap i + 2) ≤ 2 ^ G * (kap i + 2) := Nat.mul_le_mul_right _ h4
  unfold windowRun
  rw [h3]
  have : (headroom i (numRuns i - (s + 1)) - 3) / 5 ≤ headroom i (numRuns i - (s + 1)) :=
    le_trans (Nat.div_le_self _ _) (Nat.sub_le _ _)
  omega

noncomputable def Lw (n : ℕ) : List ℕ := (List.range n).flatMap (fun i => blockWord (i + 1))

theorem blockWord_length (i : ℕ) : (blockWord i).length = numRuns i + 1 := by simp [blockWord]

theorem Lw_succ (n : ℕ) : Lw (n + 1) = Lw n ++ blockWord (n + 1) := by
  simp [Lw, List.range_succ, List.flatMap_append]

theorem blockStart_succ (i : ℕ) (hi : 1 ≤ i) :
    blockStart (i + 1) = blockStart i + (numRuns i + 1) := by
  unfold blockStart; rw [Finset.sum_Ico_succ_top hi]

theorem blockStart_one : blockStart 1 = 0 := by simp [blockStart]

theorem blockStart_mono {i i' : ℕ} (h : i ≤ i') : blockStart i ≤ blockStart i' := by
  unfold blockStart
  exact Finset.sum_le_sum_of_subset (Finset.Ico_subset_Ico_right h)

theorem blockStart_ge (i : ℕ) : i ≤ blockStart (i + 1) := by
  induction i with
  | zero => simp
  | succ i ih => rw [blockStart_succ (i + 1) (by omega)]; omega

theorem Lw_length (n : ℕ) : (Lw n).length = blockStart (n + 1) := by
  induction n with
  | zero => simp [Lw, blockStart]
  | succ n ih =>
    rw [Lw_succ, List.length_append, ih, blockWord_length, blockStart_succ (n + 1) (by omega)]

theorem Lw_append (n p : ℕ) : ∃ X, Lw (n + p) = Lw n ++ X := by
  induction p with
  | zero => exact ⟨[], by simp⟩
  | succ p ih =>
    obtain ⟨X, hX⟩ := ih
    exact ⟨X ++ blockWord (n + p + 1), by rw [← add_assoc, Lw_succ, hX, List.append_assoc]⟩

theorem towerRun_eq (j n : ℕ) (h : j < (Lw n).length) : towerRun j = (Lw n).getD j 0 := by
  show (Lw (j + 1)).getD j 0 = _
  rcases le_total n (j + 1) with hn | hn
  · obtain ⟨X, hX⟩ := Lw_append n (j + 1 - n)
    rw [show n + (j + 1 - n) = j + 1 by omega] at hX
    rw [hX, List.getD_append _ _ _ _ h]
  · obtain ⟨X, hX⟩ := Lw_append (j + 1) (n - (j + 1))
    rw [show j + 1 + (n - (j + 1)) = n by omega] at hX
    have : j < (Lw (j + 1)).length := by
      rw [Lw_length]; have := blockStart_ge (j + 1); omega
    rw [hX, List.getD_append _ _ _ _ this]

theorem towerRun_block (i s : ℕ) (hi : 1 ≤ i) (hs : s ≤ numRuns i) :
    towerRun (blockStart i + s) = (blockWord i).getD s 0 := by
  obtain ⟨n, rfl⟩ : ∃ n, i = n + 1 := ⟨i - 1, by omega⟩
  have hlen : blockStart (n + 1) + s < (Lw (n + 1)).length := by
    rw [Lw_length, blockStart_succ (n + 1) hi]; omega
  rw [towerRun_eq _ _ hlen, Lw_succ, List.getD_append_right _ _ _ _ (by rw [Lw_length]; omega),
    Lw_length, Nat.add_sub_cancel_left]

theorem blockWord_getD_lt (i s : ℕ) (hs : s < numRuns i) :
    (blockWord i).getD s 0 = windowRun i (numRuns i - s) := by
  unfold blockWord
  rw [List.getD_append _ _ _ _ (by simp; exact hs)]
  simp [hs]

theorem blockWord_getD_last (i : ℕ) : (blockWord i).getD (numRuns i) 0 = anchor i := by
  unfold blockWord
  rw [List.getD_append_right _ _ _ _ (by simp)]
  simp

theorem exists_block (j : ℕ) : ∃ i, 1 ≤ i ∧ ∃ s ≤ numRuns i, blockStart i + s = j := by
  classical
  have hex : ∃ n, j < blockStart (n + 2) :=
    ⟨j, by have : j + 1 ≤ blockStart (j + 2) := blockStart_ge (j + 1); omega⟩
  obtain ⟨n, hn, hmin⟩ : ∃ n, j < blockStart (n + 2) ∧ ∀ m < n, ¬ j < blockStart (m + 2) :=
    ⟨Nat.find hex, Nat.find_spec hex, fun m hm => Nat.find_min hex hm⟩
  have hlow : blockStart (n + 1) ≤ j := by
    cases n with
    | zero => rw [blockStart_one]; omega
    | succ m => have : ¬ j < blockStart (m + 1 + 1) := hmin m (by omega); omega
  refine ⟨n + 1, by omega, j - blockStart (n + 1), ?_, by omega⟩
  rw [blockStart_succ (n + 1) (by omega)] at hn
  omega

theorem anchor_ge (i : ℕ) : 5 * i + 4 ≤ anchor i := by
  unfold anchor
  have : i < 2 ^ i := Nat.lt_two_pow_self
  rw [pow_add]
  omega

theorem towerRun_ge_block (i s : ℕ) (hi : 1 ≤ i) (hs : s ≤ numRuns i) :
    5 * i + 4 ≤ towerRun (blockStart i + s) := by
  rw [towerRun_block i s hi hs]
  rcases lt_or_eq_of_le hs with hs | rfl
  · rw [blockWord_getD_lt i s hs]
    exact windowRun_ge i _ (by omega) (by omega)
  · rw [blockWord_getD_last]; exact anchor_ge i

theorem towerRun_pos (j : ℕ) : 1 ≤ towerRun j := by
  obtain ⟨i, hi, s, hs, rfl⟩ := exists_block j
  have := towerRun_ge_block i s hi hs
  omega

theorem Stower_succ (j : ℕ) : Stower (j + 1) = Stower j + towerRun (j + 1) := by
  unfold Stower Spre
  rw [Finset.sum_range_succ]

theorem Stower_strictMono : StrictMono Stower := by
  apply strictMono_nat_of_lt_succ
  intro j
  rw [Stower_succ]
  have := towerRun_pos (j + 1)
  omega

theorem Stower_gap (D : ℕ) : ∃ J, ∀ j ≥ J, Stower j + D < Stower (j + 1) := by
  refine ⟨blockStart (D + 1), fun j hj => ?_⟩
  rw [Stower_succ]
  obtain ⟨i, hi, s, hs, hjs⟩ := exists_block (j + 1)
  have hiD : D + 1 ≤ i := by
    by_contra hlt
    push Not at hlt
    have h1 : blockStart (i + 1) ≤ blockStart (D + 1) := blockStart_mono (by omega)
    rw [blockStart_succ i hi] at h1
    omega
  have := towerRun_ge_block i s hi hs
  rw [hjs] at this
  omega

theorem exp_beats (C N : ℕ) : ∃ i ≥ N, C * (i + 1) < 2 ^ i := by
  refine ⟨2 * (2 * C + 2 + N), by omega, ?_⟩
  obtain ⟨t, ht⟩ : ∃ t, t = 2 * C + 2 + N := ⟨_, rfl⟩
  rw [← ht]
  have h1 : t < 2 ^ t := Nat.lt_two_pow_self
  have h2 : 2 ^ (2 * t) = 2 ^ t * 2 ^ t := by rw [two_mul, pow_add]
  rw [h2]
  have h3 : (t + 1) * (t + 1) ≤ 2 ^ t * 2 ^ t := Nat.mul_le_mul h1 h1
  nlinarith

theorem Stower_sum (k G : ℕ) :
    Stower (k + G) = Stower k + ∑ t ∈ Finset.range G, towerRun (k + 1 + t) := by
  unfold Stower Spre
  rw [show k + G + 1 = (k + 1) + G by omega, Finset.sum_range_add]

theorem Stower_clus (G D N : ℕ) : ∃ k ≥ N, Stower (k + G) + D < 2 * Stower k := by
  obtain ⟨i, hiN, hi⟩ := exp_beats (52 * G * 2 ^ G + D + 50 * 2 ^ G) (N + 2)
  have hi1 : 1 ≤ i := by omega
  have hA : G * 2 ^ G * (kap (i + 1) + 2) + D < 2 ^ (i + 4) := by
    have e1 : kap (i + 1) + 2 ≤ 52 * (i + 1) := by unfold kap; omega
    have e2 : G * 2 ^ G * (kap (i + 1) + 2) ≤ G * 2 ^ G * (52 * (i + 1)) :=
      Nat.mul_le_mul_left _ e1
    have e3 : 2 ^ i ≤ 2 ^ (i + 4) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have e4 : D ≤ D * (i + 1) := Nat.le_mul_of_pos_right _ (by omega)
    linarith [Nat.zero_le (50 * 2 ^ G * (i + 1))]
  have hB : G ≤ numRuns (i + 1) := by
    apply numRuns_ge
    have e1 : kap (i + 1) ≤ 50 * (i + 1) := by unfold kap; omega
    have e2 : 2 ^ G * kap (i + 1) ≤ 2 ^ G * (50 * (i + 1)) := Nat.mul_le_mul_left _ e1
    have e3 : 2 ^ i ≤ 2 ^ (i + 1 + 4) := Nat.pow_le_pow_right (by norm_num) (by omega)
    show 2 ^ G * kap (i + 1) < 3 * 2 ^ (i + 1 + 4)
    linarith [Nat.zero_le (52 * G * 2 ^ G * (i + 1)), Nat.zero_le (D * (i + 1)), Nat.zero_le (2 ^ (i + 1 + 4))]
  refine ⟨blockStart i + numRuns i, ?_, ?_⟩
  · have := blockStart_ge (i - 1)
    rw [show i - 1 + 1 = i by omega] at this
    omega
  · have hanc : towerRun (blockStart i + numRuns i) = 2 ^ (i + 4) := by
      rw [towerRun_block i _ hi1 le_rfl, blockWord_getD_last]; rfl
    have hSk : 2 ^ (i + 4) ≤ Stower (blockStart i + numRuns i) := by
      rw [← hanc]
      unfold Stower Spre
      exact Finset.single_le_sum (f := towerRun) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.mpr (by omega))
    have hsum : ∑ t ∈ Finset.range G, towerRun (blockStart i + numRuns i + 1 + t) ≤
        G * (2 ^ G * (kap (i + 1) + 2)) := by
      have : ∀ t ∈ Finset.range G, towerRun (blockStart i + numRuns i + 1 + t) ≤
          2 ^ G * (kap (i + 1) + 2) := by
        intro t ht
        rw [Finset.mem_range] at ht
        have h1 : blockStart i + numRuns i + 1 + t = blockStart (i + 1) + t := by
          rw [blockStart_succ i hi1]; omega
        rw [h1, towerRun_block (i + 1) t (by omega) (by omega),
          blockWord_getD_lt (i + 1) t (by omega)]
        exact windowRun_le (i + 1) t G (by omega) (by omega)
      calc _ ≤ ∑ t ∈ Finset.range G, 2 ^ G * (kap (i + 1) + 2) := Finset.sum_le_sum this
        _ = G * (2 ^ G * (kap (i + 1) + 2)) := by rw [Finset.sum_const, Finset.card_range, smul_eq_mul]
    rw [Stower_sum]
    have : G * (2 ^ G * (kap (i + 1) + 2)) = G * 2 ^ G * (kap (i + 1) + 2) := by ring
    omega

theorem Stower_hyps : StrictMono Stower ∧ (∀ D, ∃ J, ∀ j ≥ J, Stower j + D < Stower (j + 1)) ∧
    (∀ G D N, ∃ k ≥ N, Stower (k + G) + D < 2 * Stower k) :=
  ⟨Stower_strictMono, Stower_gap, Stower_clus⟩

theorem part1 : NoMahlerRelation Hstar :=
  main_mahler Stower Stower_strictMono Stower_gap Stower_clus

/-! ### Affine systems -/

theorem dil_polyL (c : ℕ) (hc : 0 < c) (p : Polynomial ℚ) :
    dil c (polyL p) = polyL (Polynomial.expand ℚ c p) := by
  rw [polyL_eq, polyL_eq, dil_ofPS c hc]
  congr 1
  ext n
  rw [pdil_coeff, Polynomial.coeff_coe, Polynomial.coeff_coe, Polynomial.coeff_expand hc]

theorem dil_ratL (c : ℕ) (hc : 0 < c) (f : RatFunc ℚ) : ∃ g, dil c (ratL f) = ratL g := by
  refine ⟨algebraMap _ _ (Polynomial.expand ℚ c f.num) /
    algebraMap _ _ (Polynomial.expand ℚ c f.denom), ?_⟩
  conv_lhs => rw [← RatFunc.num_div_denom f]
  unfold ratL
  simp only [map_div₀]
  exact congrArg₂ (· / ·) (dil_polyL c hc _) (dil_polyL c hc _)

theorem part4_gen (T : LaurentSeries ℚ) (hT : NoMahlerRelation T) : ¬ AffineRepr T := by
  rintro ⟨d, G, b, hb, A, P, R, r, hG, hTe⟩
  classical
  have hb0 : ∀ n : ℕ, 0 < b ^ n := fun n => pow_pos (by omega) n
  let vec : ℕ → Option (Fin d) → LaurentSeries ℚ := fun n o =>
    match o with
    | none => 1
    | some k => dil (b ^ n) (G k)
  let V : ℕ → Submodule (RatFunc ℚ) (LaurentSeries ℚ) := fun n =>
    Submodule.span (RatFunc ℚ) (Set.range (vec n))
  have hrat : ∀ (n : ℕ) (f : RatFunc ℚ), ratL f ∈ V n := by
    intro n f
    have : ratL f = f • (1 : LaurentSeries ℚ) := by rw [Algebra.smul_def, mul_one]; rfl
    rw [this]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨none, rfl⟩)
  have hvec : ∀ n k, dil (b ^ n) (G k) ∈ V n := fun n k => Submodule.subset_span ⟨some k, rfl⟩
  have hmul : ∀ n (f : RatFunc ℚ) x, x ∈ V n → ratL f * x ∈ V n := by
    intro n f x hx
    have : ratL f * x = f • x := by rw [Algebra.smul_def]; rfl
    rw [this]; exact Submodule.smul_mem _ _ hx
  have hmono : ∀ n, V n ≤ V (n + 1) := by
    intro n
    apply Submodule.span_le.mpr
    rintro _ ⟨o, rfl⟩
    cases o with
    | none => exact Submodule.subset_span ⟨none, rfl⟩
    | some k =>
      show dil (b ^ n) (G k) ∈ V (n + 1)
      rw [hG k, map_add, map_sum]
      obtain ⟨p', hp'⟩ := dil_ratL _ (hb0 n) (P k)
      rw [hp']
      refine add_mem (hrat _ _) (sum_mem fun l _ => ?_)
      rw [map_mul]
      obtain ⟨a', ha'⟩ := dil_ratL _ (hb0 n) (A k l)
      rw [ha', dil_dil (b ^ n) b (hb0 n) (by omega), ← pow_succ]
      exact hmul _ _ _ (hvec _ _)
  have hstep : ∀ n x, x ∈ V n → dil b x ∈ V (n + 1) := by
    intro n x hx
    induction hx using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨o, rfl⟩ := hy
      cases o with
      | none =>
        show dil b 1 ∈ V (n + 1)
        rw [map_one]; exact Submodule.subset_span ⟨none, rfl⟩
      | some k =>
        show dil b (dil (b ^ n) (G k)) ∈ V (n + 1)
        rw [dil_dil b (b ^ n) (by omega) (hb0 n), ← pow_succ']
        exact hvec _ _
    | zero => rw [map_zero]; exact zero_mem _
    | add x y _ _ hx hy => rw [map_add]; exact add_mem hx hy
    | smul f x _ hx =>
      rw [Algebra.smul_def, map_mul]
      obtain ⟨g, hg⟩ := dil_ratL b (by omega) f
      have : dil b (algebraMap (RatFunc ℚ) (LaurentSeries ℚ) f) = ratL g := hg
      rw [this]
      exact hmul _ _ _ hx
  have hT0 : T ∈ V 0 := by
    rw [hTe]
    refine add_mem (hrat _ _) (sum_mem fun i _ => hmul _ _ _ ?_)
    have := hvec 0 i
    rwa [pow_zero, dil_one] at this
  have hTn : ∀ n, dil (b ^ n) T ∈ V n := by
    intro n
    induction n with
    | zero => rw [pow_zero, dil_one]; exact hT0
    | succ n ih =>
      have := hstep n _ ih
      rwa [dil_dil b (b ^ n) (by omega) (hb0 n), ← pow_succ'] at this
  have hVmono : Monotone V := monotone_nat_of_le_succ hmono
  obtain ⟨w, hw⟩ : ∃ w : Fin (d + 2) → LaurentSeries ℚ, ∀ a, w a = dil (b ^ (a : ℕ)) T :=
    ⟨_, fun a => rfl⟩
  have hwV : ∀ a, w a ∈ V (d + 1) := fun a => by
    rw [hw]; exact hVmono (by omega : (a : ℕ) ≤ d + 1) (hTn a)
  have hnotli : ¬ LinearIndependent (RatFunc ℚ) w := by
    intro hli
    have h1 := finrank_span_eq_card hli
    have h2 : Submodule.span (RatFunc ℚ) (Set.range w) ≤ V (d + 1) :=
      Submodule.span_le.mpr (by rintro _ ⟨a, rfl⟩; exact hwV a)
    have : Module.Finite (RatFunc ℚ) (V (d + 1)) :=
      Module.Finite.span_of_finite _ (Set.finite_range _)
    have h3 := Submodule.finrank_mono h2
    have h4 : Module.finrank (RatFunc ℚ) (V (d + 1)) ≤ d + 1 :=
      (finrank_range_le_card (R := RatFunc ℚ) (vec (d + 1))).trans (by simp)
    simp only [Fintype.card_fin] at h1
    omega
  rw [Fintype.not_linearIndependent_iff] at hnotli
  obtain ⟨g, hg, a1, ha1⟩ := hnotli
  obtain ⟨den, hint⟩ :=
    IsLocalization.exist_integer_multiples_of_finite (nonZeroDivisors (Polynomial ℚ)) g
  choose p hp using fun a => RingHom.mem_rangeS.mp (hint a)
  have hrel : ∑ a : Fin (d + 2), polyL (p a) * dil (b ^ (a : ℕ)) T = polyL 0 := by
    have : ∀ a, polyL (p a) * dil (b ^ (a : ℕ)) T =
        ratL (algebraMap _ _ (den : Polynomial ℚ)) * (g a • w a) := by
      intro a
      simp only [polyL, hp a, Algebra.smul_def, map_mul, ratL, hw]
      ring
    rw [Finset.sum_congr rfl (fun a _ => this a), ← Finset.mul_sum, hg, mul_zero, polyL, map_zero,
      ratL, map_zero]
  obtain ⟨hp0, -⟩ := hT b hb (d + 1) p 0 hrel
  apply ha1
  have := hp a1
  rw [hp0 a1, map_zero, Algebra.smul_def] at this
  have hden0 : algebraMap (Polynomial ℚ) (RatFunc ℚ) (den : Polynomial ℚ) ≠ 0 :=
    IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors den.2
  exact (mul_eq_zero.mp this.symm).resolve_left hden0

/-! ### Grouped totals -/

noncomputable def cj (n j : ℕ) : ℚ :=
  2 ^ j * ((if n = Spre j then 1 else 0) - (if n = Stower j then 1 else 0))

theorem blockPoly_coeff (i n : ℕ) :
    (blockPoly i).coeff n = ∑ j ∈ Finset.Ico (blockStart i) (blockStart (i + 1)), cj n j := by
  unfold blockPoly
  rw [Polynomial.finset_sum_coeff]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Polynomial.coeff_C_mul, Polynomial.coeff_sub, Polynomial.coeff_X_pow, Polynomial.coeff_X_pow]
  rfl

theorem sum_Ico_blocks (f : ℕ → ℚ) (u v : ℕ) (huv : u ≤ v) :
    ∑ i ∈ Finset.Ico u v, ∑ j ∈ Finset.Ico (blockStart i) (blockStart (i + 1)), f j =
      ∑ j ∈ Finset.Ico (blockStart u) (blockStart v), f j := by
  induction v, huv using Nat.le_induction with
  | base => simp
  | succ v hv ih =>
    rw [Finset.sum_Ico_succ_top hv, ih,
      Finset.sum_Ico_consecutive _ (blockStart_mono hv) (blockStart_mono (Nat.le_succ v))]

theorem sum_range_tele (t : ℕ → ℕ) (ht : Monotone t) (f : ℕ → ℚ) (M : ℕ) :
    ∑ m ∈ Finset.range M, ∑ j ∈ Finset.Ico (t m) (t (m + 1)), f j =
      ∑ j ∈ Finset.Ico (t 0) (t M), f j := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Finset.sum_range_succ, ih,
      Finset.sum_Ico_consecutive _ (ht (Nat.zero_le _)) (ht (Nat.le_succ _))]

theorem groupBlock_coeff (q a m n : ℕ) :
    (groupBlock q a m).coeff n =
      ∑ j ∈ Finset.Ico (blockStart (a + m * q)) (blockStart (a + (m + 1) * q)), cj n j := by
  unfold groupBlock
  rw [Polynomial.finset_sum_coeff]
  simp only [blockPoly_coeff]
  exact sum_Ico_blocks _ _ _ (Nat.add_le_add_left (Nat.mul_le_mul_right _ (Nat.le_succ m)) a)

theorem Spre_succ (j : ℕ) : Spre (j + 1) = Spre j + towerRun j := Finset.sum_range_succ _ _

theorem Spre_strictMono : StrictMono Spre :=
  strictMono_nat_of_lt_succ fun j => by rw [Spre_succ]; have := towerRun_pos j; omega

theorem Stower_eq (j : ℕ) : Stower j = Spre (j + 1) := rfl

theorem grouped_coeff (q a : ℕ) (hq : 1 ≤ q) (ha : 1 ≤ a) (n : ℕ)
    (hn : Spre (blockStart a) < n) :
    (∑ᶠ m : ℕ, (groupBlock q a m).coeff n) = hc Stower n := by
  simp only [groupBlock_coeff]
  have ht : Monotone (fun m => blockStart (a + m * q)) := fun x y hxy =>
    blockStart_mono (Nat.add_le_add_left (Nat.mul_le_mul_right _ hxy) a)
  have htge : ∀ m, m ≤ blockStart (a + m * q) := by
    intro m
    have h1 := blockStart_ge (a + m * q - 1)
    rw [show a + m * q - 1 + 1 = a + m * q by omega] at h1
    have h2 : m ≤ m * q := Nat.le_mul_of_pos_right m hq
    omega
  by_cases hex : ∃ j0, Spre j0 = n
  · obtain ⟨j0, rfl⟩ := hex
    have hj0 : blockStart a < j0 := Spre_strictMono.lt_iff_lt.mp hn
    obtain ⟨j1, rfl⟩ : ∃ j1, j0 = j1 + 1 := ⟨j0 - 1, by omega⟩
    have hzero : ∀ j, j ≠ j1 → j ≠ j1 + 1 → cj (Spre (j1 + 1)) j = 0 := by
      intro j h1 h2
      unfold cj
      rw [if_neg, if_neg, sub_zero, mul_zero]
      · rw [Stower_eq]; intro h; exact h1 (by have := Spre_strictMono.injective h; omega)
      · intro h; exact h2 (Spre_strictMono.injective h).symm
    have hv1 : cj (Spre (j1 + 1)) j1 = -2 ^ j1 := by
      unfold cj
      have h1 : Spre (j1 + 1) ≠ Spre j1 := (Spre_strictMono (Nat.lt_succ_self j1)).ne'
      rw [if_neg h1, if_pos (Stower_eq j1).symm]; ring
    have hv2 : cj (Spre (j1 + 1)) (j1 + 1) = 2 ^ (j1 + 1) := by
      unfold cj
      have h2 : Spre (j1 + 1) ≠ Stower (j1 + 1) := by
        rw [Stower_eq]; exact (Spre_strictMono (Nat.lt_succ_self _)).ne
      rw [if_pos rfl, if_neg h2]; ring
    rw [finsum_eq_sum_of_support_subset _ (s := Finset.range (j1 + 2)) ?_]
    · rw [sum_range_tele _ ht]
      have hT := htge (j1 + 2)
      simp only [zero_mul, add_zero]
      rw [Finset.sum_eq_add j1 (j1 + 1) (by omega) (fun c _ hc => hzero c hc.1 hc.2)
        (fun h => absurd (Finset.mem_Ico.mpr ⟨by omega, by omega⟩) h)
        (fun h => absurd (Finset.mem_Ico.mpr ⟨by omega, by omega⟩) h)]
      rw [hv1, hv2, show Spre (j1 + 1) = Stower j1 from rfl, hc_S Stower_strictMono]
      ring
    · intro m hm
      rw [Function.mem_support] at hm
      rw [Finset.coe_range, Set.mem_Iio]
      by_contra hm'
      apply hm
      apply Finset.sum_eq_zero
      intro j hj
      rw [Finset.mem_Ico] at hj
      have := htge m
      exact hzero j (by omega) (by omega)
  · push Not at hex
    have hz : ∀ j, cj n j = 0 := by
      intro j; unfold cj
      rw [if_neg (fun h => hex j h.symm), if_neg (fun h => hex (j + 1) h.symm)]; ring
    have hz2 : hc Stower n = 0 := by
      unfold hc
      apply finsum_eq_zero_of_forall_eq_zero
      intro j; rw [if_neg]; intro h; exact hex (j + 1) h
    simp only [hz, Finset.sum_const_zero, finsum_zero, hz2]

theorem ofPS_eventually (f g : ℕ → ℚ) (N : ℕ) (h : ∀ n, N < n → f n = g n) :
    ∃ p : Polynomial ℚ, HahnSeries.ofPowerSeries ℤ ℚ (PowerSeries.mk f) =
      HahnSeries.ofPowerSeries ℤ ℚ (PowerSeries.mk g) + polyL p := by
  refine ⟨∑ n ∈ Finset.range (N + 1), Polynomial.C (f n - g n) * Polynomial.X ^ n, ?_⟩
  rw [polyL_eq, ← map_add]
  congr 1
  ext n
  rw [PowerSeries.coeff_mk, map_add, PowerSeries.coeff_mk, Polynomial.coeff_coe,
    Polynomial.finset_sum_coeff]
  simp only [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, mul_ite, mul_one, mul_zero,
    Finset.sum_ite_eq, Finset.mem_range]
  split_ifs with hn
  · ring
  · rw [h n (by omega)]; ring

theorem affine_add_poly (T : LaurentSeries ℚ) (p : Polynomial ℚ) (h : AffineRepr (T + polyL p)) :
    AffineRepr T := by
  obtain ⟨d, G, b, hb, A, P, R, r, hG, hT⟩ := h
  refine ⟨d, G, b, hb, A, P, R, r - algebraMap _ _ p, hG, ?_⟩
  have : T = (T + polyL p) - polyL p := by ring
  rw [this, hT]
  simp only [polyL, ratL, map_sub]
  ring

theorem part4 : ¬ AffineRepr Hstar := part4_gen Hstar part1

theorem part5 (q a : ℕ) (hq : 1 ≤ q) (ha : 1 ≤ a) : ¬ AffineRepr (groupedTotal q a) := by
  obtain ⟨p, hp⟩ := ofPS_eventually _ (hc Stower) (Spre (blockStart a))
    (fun n hn => grouped_coeff q a hq ha n hn)
  have : groupedTotal q a = Hstar + polyL p := hp
  rw [this]
  exact fun h => part4 (affine_add_poly _ _ h)

theorem claim : statement := by
  refine ⟨part1, ?_, ?_, part4, ?_⟩
  · intro P Q _ h
    exact part1 2 le_rfl 4 P Q h
  · intro S hS
    obtain ⟨h1, h2, h3⟩ := supportHyp_imp S hS
    exact main_mahler S h1 h2 h3
  · intro q a hq ha _
    exact part5 q a hq ha

end Collatz.L781
