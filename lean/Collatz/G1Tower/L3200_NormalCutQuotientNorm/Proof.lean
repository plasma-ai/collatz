/-
Collatz/G1Tower/L3200_NormalCutQuotientNorm/Proof.lean -- proof of claim L3200.

Wiki claim: wiki/theory/g1_tower/L3200_normal_cut_quotient_norm (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Rows of `M_N` and their cross determinant `detP`: closure under
  combinations, `X^N ∣ detP` for two rows (`inMod_cross`), and Cramer's rule
  turns two rows with `detP = a X^N`, `a ≠ 0`, into a basis
  (`isBasis_of_det`).
* Reduced bases: leading vectors and their determinant (`leadDet`,
  `coeff_detP`, `leadDet_ne_zero`); among all such row pairs one of least
  degree sum has nonsingular leading vectors (`exists_reduce`,
  `exists_good`), so its degrees sum to `N` (`Good.sum_eq`); equal degrees
  can be given distinct leading positions (`exists_distinct`,
  `normalCut_of_good`).
* Cofinality: at a non-normal cut a reduced basis has a row of degree below
  `n` (`small_row`); the cross determinants of these rows at consecutive
  levels vanish by degree, so all share one ratio whose order exceeds every
  `n`, making `f` rational (`cofinal_normalCuts`).
* At a normal cut, a row of degree at most `n` is a constant combination of
  the two basis rows (`NormalData.const`, by Cramer's rule and degrees); `K`
  is thus parametrized by the constants, and the evaluation determinant is
  `3^(2n)` times the evaluation of `detP`, nonzero because the basis
  generates `(q^N, 0)` and `(0, q^N)` (`eval_detP_ne`, `piRow_det`). This
  gives injectivity and surjectivity of `π` (`NormalData.injective`,
  `.surjective`), the dimension, the unique preimage and the least norm
  (`NormalData.isLeast`).
* Integral part: integrality of the truncated product (`int_coeff_mul`),
  homogeneity of `D` (`normD_C_mul`), and `Int.gcd_mul_left`; `claim`
  assembles all parts.
-/
import Mathlib
import Collatz.G1Tower.L3200_NormalCutQuotientNorm.Statement

namespace Collatz.L3200

open Polynomial

/-! ### Rows of `M_N` -/

/-- The cross determinant of two rows. -/
noncomputable def detP (r s : ℚ[X] × ℚ[X]) : ℚ[X] := r.1 * s.2 - r.2 * s.1

lemma inMod_iff (f : PowerSeries ℚ) (N : ℕ) (m : ℚ[X] × ℚ[X]) :
    InMod f N m ↔ ∀ k < N, PowerSeries.coeff k ((m.1 : PowerSeries ℚ) * f - (m.2 : PowerSeries ℚ)) = 0 :=
  PowerSeries.X_pow_dvd_iff

lemma inMod_zero (f : PowerSeries ℚ) (N : ℕ) : InMod f N 0 := by
  simp [InMod]

lemma inMod_add {f : PowerSeries ℚ} {N : ℕ} {m m' : ℚ[X] × ℚ[X]} (h : InMod f N m)
    (h' : InMod f N m') : InMod f N (m + m') := by
  have := dvd_add h h'
  unfold InMod at *
  simpa [add_mul, sub_add_sub_comm] using this

lemma inMod_smul {f : PowerSeries ℚ} {N : ℕ} {m : ℚ[X] × ℚ[X]} (A : ℚ[X]) (h : InMod f N m) :
    InMod f N (A • m) := by
  have := Dvd.dvd.mul_left h (A : PowerSeries ℚ)
  unfold InMod at *
  simpa [mul_sub, mul_assoc] using this

lemma inMod_sub {f : PowerSeries ℚ} {N : ℕ} {m m' : ℚ[X] × ℚ[X]} (h : InMod f N m)
    (h' : InMod f N m') : InMod f N (m - m') := by
  have := inMod_smul (-1 : ℚ[X]) h'
  have h2 := inMod_add h this
  simpa [sub_eq_add_neg] using h2

lemma inMod_mono {f : PowerSeries ℚ} {N N' : ℕ} (hN : N' ≤ N) {m : ℚ[X] × ℚ[X]}
    (h : InMod f N m) : InMod f N' m :=
  (pow_dvd_pow _ hN).trans h

lemma inMod_cross {f : PowerSeries ℚ} {N : ℕ} {m m' : ℚ[X] × ℚ[X]} (h : InMod f N m)
    (h' : InMod f N m') : (X : ℚ[X]) ^ N ∣ detP m m' := by
  have e : ((detP m m' : ℚ[X]) : PowerSeries ℚ) =
      (m.1 : PowerSeries ℚ) * ((m'.1 : PowerSeries ℚ) * f - (m'.2 : PowerSeries ℚ)) * (-1) +
      (m'.1 : PowerSeries ℚ) * ((m.1 : PowerSeries ℚ) * f - (m.2 : PowerSeries ℚ)) * 1 := by
    simp only [detP, Polynomial.coe_sub, Polynomial.coe_mul]
    ring
  have hd : (PowerSeries.X : PowerSeries ℚ) ^ N ∣ ((detP m m' : ℚ[X]) : PowerSeries ℚ) := by
    rw [e]
    exact dvd_add (Dvd.dvd.mul_right (Dvd.dvd.mul_left h' _) _)
      (Dvd.dvd.mul_right (Dvd.dvd.mul_left h _) _)
  rw [Polynomial.X_pow_dvd_iff]
  intro d hd'
  have := PowerSeries.X_pow_dvd_iff.mp hd d hd'
  simpa using this

lemma detP_ne_zero {N : ℕ} {r s : ℚ[X] × ℚ[X]} {a : ℚ} (ha : a ≠ 0)
    (hd : detP r s = C a * X ^ N) : detP r s ≠ 0 := by
  rw [hd]
  exact mul_ne_zero (by simpa using ha) (pow_ne_zero _ X_ne_zero)

lemma isBasis_of_det {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hr : InMod f N r)
    (hs : InMod f N s) {a : ℚ} (ha : a ≠ 0) (hd : detP r s = C a * X ^ N) :
    IsBasis f N r s := by
  have hne : detP r s ≠ 0 := detP_ne_zero ha hd
  have hX : (X : ℚ[X]) ^ N ≠ 0 := pow_ne_zero _ X_ne_zero
  have hC : C a⁻¹ * C a = 1 := by rw [← C_mul, inv_mul_cancel₀ ha, C_1]
  refine ⟨fun m => ⟨fun hm => ?_, ?_⟩, ?_⟩
  · obtain ⟨u, hu⟩ := inMod_cross hm hs
    obtain ⟨v, hv⟩ := inMod_cross hr hm
    refine ⟨C a⁻¹ * u, C a⁻¹ * v, ?_⟩
    simp only [detP] at hu hv hd
    apply Prod.ext
    · apply mul_left_cancel₀ hX
      simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul]
      linear_combination (C a⁻¹ * r.1) * hu + (C a⁻¹ * s.1) * hv - (C a⁻¹ * m.1) * hd
        - (X ^ N * m.1) * hC
    · apply mul_left_cancel₀ hX
      simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul]
      linear_combination (C a⁻¹ * r.2) * hu + (C a⁻¹ * s.2) * hv - (C a⁻¹ * m.2) * hd
        - (X ^ N * m.2) * hC
  · rintro ⟨A, B, rfl⟩
    exact inMod_add (inMod_smul A hr) (inMod_smul B hs)
  · intro A B h
    have h1 : A * r.1 + B * s.1 = 0 := by simpa using congrArg Prod.fst h
    have h2 : A * r.2 + B * s.2 = 0 := by simpa using congrArg Prod.snd h
    constructor
    · have : A * detP r s = 0 := by
        simp only [detP]
        linear_combination s.2 * h1 - s.1 * h2
      exact (mul_eq_zero.mp this).resolve_right hne
    · have : B * detP r s = 0 := by
        simp only [detP]
        linear_combination r.1 * h2 - r.2 * h1
      exact (mul_eq_zero.mp this).resolve_right hne

/-! ### Leading vectors -/

/-- The leading coefficient vector of a row, read at its degree. -/
noncomputable def lead (r : ℚ[X] × ℚ[X]) : ℚ × ℚ := (r.1.coeff (rowDeg r), r.2.coeff (rowDeg r))

/-- The determinant of two leading vectors. -/
noncomputable def leadDet (r s : ℚ[X] × ℚ[X]) : ℚ :=
  (lead r).1 * (lead s).2 - (lead r).2 * (lead s).1

lemma natDegree_fst_le (r : ℚ[X] × ℚ[X]) : r.1.natDegree ≤ rowDeg r := le_max_left _ _

lemma natDegree_snd_le (r : ℚ[X] × ℚ[X]) : r.2.natDegree ≤ rowDeg r := le_max_right _ _

lemma natDegree_detP_le (r s : ℚ[X] × ℚ[X]) : (detP r s).natDegree ≤ rowDeg r + rowDeg s := by
  unfold detP
  refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · exact natDegree_mul_le.trans (add_le_add (natDegree_fst_le r) (natDegree_snd_le s))
  · exact natDegree_mul_le.trans (add_le_add (natDegree_snd_le r) (natDegree_fst_le s))

lemma coeff_detP (r s : ℚ[X] × ℚ[X]) : (detP r s).coeff (rowDeg r + rowDeg s) = leadDet r s := by
  unfold detP leadDet lead
  rw [coeff_sub, coeff_mul_add_eq_of_natDegree_le (natDegree_fst_le r) (natDegree_snd_le s),
    coeff_mul_add_eq_of_natDegree_le (natDegree_snd_le r) (natDegree_fst_le s)]

lemma natDegree_detP_eq {r s : ℚ[X] × ℚ[X]} (h : leadDet r s ≠ 0) :
    (detP r s).natDegree = rowDeg r + rowDeg s := by
  apply le_antisymm (natDegree_detP_le r s)
  apply le_natDegree_of_ne_zero
  rw [coeff_detP]
  exact h

lemma lead_pos_one {r : ℚ[X] × ℚ[X]} (h : r.2.degree < r.1.degree) :
    (lead r).2 = 0 ∧ (lead r).1 ≠ 0 := by
  have h1 : r.1 ≠ 0 := by
    intro h0
    rw [h0, degree_zero] at h
    exact not_lt_bot h
  have hle : r.2.natDegree ≤ r.1.natDegree := natDegree_le_natDegree h.le
  have hrd : rowDeg r = r.1.natDegree := max_eq_left hle
  unfold lead
  rw [hrd]
  refine ⟨?_, ?_⟩
  · apply coeff_eq_zero_of_degree_lt
    rwa [← degree_eq_natDegree h1]
  · simpa using h1

lemma lead_pos_two {r : ℚ[X] × ℚ[X]} (hr : r ≠ 0) (h : ¬ r.2.degree < r.1.degree) :
    (lead r).2 ≠ 0 := by
  have h' : r.1.degree ≤ r.2.degree := not_lt.mp h
  have h2 : r.2 ≠ 0 := by
    intro h0
    rw [h0, degree_zero] at h'
    have h' : r.1.degree = ⊥ := le_bot_iff.mp h'
    rw [degree_eq_bot] at h'
    exact hr (Prod.ext h' h0)
  have hle : r.1.natDegree ≤ r.2.natDegree := natDegree_le_natDegree h'
  have hrd : rowDeg r = r.2.natDegree := max_eq_right hle
  unfold lead
  rw [hrd]
  simpa using h2

lemma leadDet_ne_zero {r s : ℚ[X] × ℚ[X]} (hr : r ≠ 0) (hs : s ≠ 0)
    (hpos : leadPos r ≠ leadPos s) : leadDet r s ≠ 0 := by
  by_cases h1 : r.2.degree < r.1.degree <;> by_cases h2 : s.2.degree < s.1.degree
  · simp [leadPos, h1, h2] at hpos
  · obtain ⟨a, b⟩ := lead_pos_one h1
    have := lead_pos_two hs h2
    unfold leadDet
    rw [a]
    simpa using ⟨b, this⟩
  · obtain ⟨a, b⟩ := lead_pos_one h2
    have := lead_pos_two hr h1
    unfold leadDet
    rw [a]
    simpa using ⟨this, b⟩
  · simp [leadPos, h1, h2] at hpos

/-! ### Existence of a reduced basis -/

/-- Two rows of `M_N` whose cross determinant is a nonzero multiple of `q^N`. -/
def Good (f : PowerSeries ℚ) (N : ℕ) (r s : ℚ[X] × ℚ[X]) : Prop :=
  InMod f N r ∧ InMod f N s ∧ ∃ a : ℚ, a ≠ 0 ∧ detP r s = C a * X ^ N

lemma Good.swap {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (h : Good f N r s) :
    Good f N s r := by
  obtain ⟨hr, hs, a, ha, hd⟩ := h
  refine ⟨hs, hr, -a, neg_ne_zero.mpr ha, ?_⟩
  have : detP s r = -detP r s := by simp only [detP]; ring
  rw [this, hd, C_neg]
  ring

lemma Good.fst_ne {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (h : Good f N r s) : r ≠ 0 := by
  obtain ⟨-, -, a, ha, hd⟩ := h
  rintro rfl
  have := detP_ne_zero ha hd
  simp [detP] at this

lemma Good.snd_ne {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (h : Good f N r s) : s ≠ 0 :=
  h.swap.fst_ne

lemma lead_ne_zero {r : ℚ[X] × ℚ[X]} (hr : r ≠ 0) : lead r ≠ 0 := by
  intro h0
  have h1 : r.1.coeff (rowDeg r) = 0 := congrArg Prod.fst h0
  have h2 : r.2.coeff (rowDeg r) = 0 := congrArg Prod.snd h0
  have key : ∀ p q : ℚ[X], p.natDegree = rowDeg r → q.natDegree ≤ rowDeg r →
      p.coeff (rowDeg r) = 0 → q.coeff (rowDeg r) = 0 → p = 0 ∧ q = 0 := by
    intro p q hp hq hp0 hq0
    have hp' : p = 0 := by
      rw [← hp] at hp0
      exact leadingCoeff_eq_zero.mp hp0
    subst hp'
    have hd : rowDeg r = 0 := by rw [← hp]; simp
    refine ⟨rfl, ?_⟩
    rw [hd] at hq hq0
    rw [eq_C_of_natDegree_le_zero hq, hq0, C_0]
  rcases max_choice r.1.natDegree r.2.natDegree with h | h
  · obtain ⟨a, b⟩ := key r.1 r.2 h.symm (natDegree_snd_le r) h1 h2
    exact hr (Prod.ext a b)
  · obtain ⟨a, b⟩ := key r.2 r.1 h.symm (natDegree_fst_le r) h2 h1
    exact hr (Prod.ext b a)

lemma natDegree_lt_of_coeff_zero {p : ℚ[X]} {d : ℕ} (h1 : p.natDegree ≤ d) (h2 : p.coeff d = 0)
    (h0 : 0 < d) : p.natDegree < d := by
  refine lt_of_le_of_ne h1 fun h => ?_
  rw [← h] at h2 h0
  have := leadingCoeff_eq_zero.mp h2
  rw [this] at h0
  simp at h0

lemma exists_reduce {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (h : Good f N r s)
    (hle : rowDeg r ≤ rowDeg s) (hld : leadDet r s = 0) :
    ∃ s', Good f N r s' ∧ rowDeg s' < rowDeg s := by
  have hr := h.fst_ne
  obtain ⟨hr', hs', a, ha, hd⟩ := h
  have hl := lead_ne_zero hr
  -- the multiplier
  obtain ⟨lam, hlam⟩ : ∃ lam : ℚ, lead s = lam • lead r := by
    unfold leadDet at hld
    by_cases h1 : (lead r).1 = 0
    · have h2 : (lead r).2 ≠ 0 := fun h2 => hl (Prod.ext h1 h2)
      refine ⟨(lead s).2 / (lead r).2, Prod.ext ?_ ?_⟩
      · rw [h1] at hld
        simp only [zero_mul, zero_sub, neg_eq_zero, mul_eq_zero] at hld
        simp [h1, hld.resolve_left h2]
      · simp [h2]
    · refine ⟨(lead s).1 / (lead r).1, Prod.ext ?_ ?_⟩
      · simp [h1]
      · simp only [Prod.smul_snd, smul_eq_mul]
        field_simp
        linarith
  set k := rowDeg s - rowDeg r with hk
  have hk' : k + rowDeg r = rowDeg s := by omega
  set s' : ℚ[X] × ℚ[X] := s - (C lam * X ^ k) • r with hs'def
  have hs1 : s'.1 = s.1 - C lam * X ^ k * r.1 := by simp [hs'def]
  have hs2 : s'.2 = s.2 - C lam * X ^ k * r.2 := by simp [hs'def]
  have hdeg : ∀ p q : ℚ[X], p.natDegree ≤ rowDeg r → q.natDegree ≤ rowDeg s →
      (q - C lam * X ^ k * p).natDegree ≤ rowDeg s := by
    intro p q hp hq
    refine (natDegree_sub_le _ _).trans (max_le hq ?_)
    refine natDegree_mul_le.trans ?_
    have := natDegree_C_mul_X_pow_le lam k
    omega
  have hc : ∀ p q : ℚ[X], p.natDegree ≤ rowDeg r →
      (q - C lam * X ^ k * p).coeff (rowDeg s) = q.coeff (rowDeg s) - lam * p.coeff (rowDeg r) := by
    intro p q hp
    rw [coeff_sub, mul_assoc, coeff_C_mul, ← hk', add_comm k, coeff_X_pow_mul]
  have hc1 : s'.1.coeff (rowDeg s) = 0 := by
    rw [hs1, hc _ _ (natDegree_fst_le r)]
    have := congrArg Prod.fst hlam
    simp only [lead, Prod.smul_mk, smul_eq_mul] at this
    rw [this]; ring
  have hc2 : s'.2.coeff (rowDeg s) = 0 := by
    rw [hs2, hc _ _ (natDegree_snd_le r)]
    have := congrArg Prod.snd hlam
    simp only [lead, Prod.smul_mk, smul_eq_mul] at this
    rw [this]; ring
  have hdet : detP r s' = C a * X ^ N := by
    rw [← hd]
    simp only [detP, hs1, hs2]
    ring
  have hgood : Good f N r s' := ⟨hr', inMod_sub hs' (inMod_smul _ hr'), a, ha, hdet⟩
  refine ⟨s', hgood, ?_⟩
  have hd1 : s'.1.natDegree ≤ rowDeg s := by
    rw [hs1]; exact hdeg _ _ (natDegree_fst_le r) (natDegree_fst_le s)
  have hd2 : s'.2.natDegree ≤ rowDeg s := by
    rw [hs2]; exact hdeg _ _ (natDegree_snd_le r) (natDegree_snd_le s)
  rcases Nat.eq_zero_or_pos (rowDeg s) with h0 | h0
  · exfalso
    rw [h0] at hd1 hd2 hc1 hc2
    have e1 : s'.1 = 0 := by rw [eq_C_of_natDegree_le_zero hd1, hc1, C_0]
    have e2 : s'.2 = 0 := by rw [eq_C_of_natDegree_le_zero hd2, hc2, C_0]
    exact detP_ne_zero ha hdet (by simp [detP, e1, e2])
  · exact max_lt (natDegree_lt_of_coeff_zero hd1 hc1 h0) (natDegree_lt_of_coeff_zero hd2 hc2 h0)

lemma exists_good (f : PowerSeries ℚ) (N : ℕ) :
    ∃ r s : ℚ[X] × ℚ[X], Good f N r s ∧ leadDet r s ≠ 0 := by
  classical
  have h0 : ∃ t, ∃ r s : ℚ[X] × ℚ[X], Good f N r s ∧ rowDeg r + rowDeg s = t := by
    refine ⟨_, (1, PowerSeries.trunc N f), (0, X ^ N), ⟨?_, ?_, 1, one_ne_zero, ?_⟩, rfl⟩
    · rw [inMod_iff]
      intro k hk
      simp [PowerSeries.coeff_trunc, hk]
    · simp [InMod]
    · simp [detP]
  obtain ⟨r, s, hg, hsum⟩ := Nat.find_spec h0
  refine ⟨r, s, hg, fun hld => ?_⟩
  rcases le_total (rowDeg r) (rowDeg s) with hle | hle
  · obtain ⟨s', hg', hlt⟩ := exists_reduce hg hle hld
    exact Nat.find_min h0 (m := rowDeg r + rowDeg s') (by omega) ⟨r, s', hg', rfl⟩
  · have hld' : leadDet s r = 0 := by
      simp only [leadDet] at hld ⊢
      linarith
    obtain ⟨r', hg', hlt⟩ := exists_reduce hg.swap hle hld'
    exact Nat.find_min h0 (m := rowDeg s + rowDeg r') (by omega) ⟨s, r', hg', rfl⟩

lemma Good.sum_eq {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hg : Good f N r s)
    (hl : leadDet r s ≠ 0) : rowDeg r + rowDeg s = N := by
  obtain ⟨-, -, a, ha, hd⟩ := hg
  rw [← natDegree_detP_eq hl, hd, natDegree_C_mul_X_pow N a ha]

lemma exists_distinct {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hg : Good f N r s)
    (hl : leadDet r s ≠ 0) (heq : rowDeg r = rowDeg s) :
    ∃ s', Good f N r s' ∧ rowDeg s' = rowDeg r ∧ leadPos r ≠ leadPos s' := by
  have hr := hg.fst_ne
  obtain ⟨hr', hs', a, ha, hd⟩ := hg
  by_cases h1 : r.2.degree < r.1.degree <;> by_cases h2 : s.2.degree < s.1.degree
  · exfalso
    apply hl
    unfold leadDet
    rw [(lead_pos_one h1).1, (lead_pos_one h2).1]
    ring
  · refine ⟨s, ⟨hr', hs', a, ha, hd⟩, heq.symm, ?_⟩
    simp [leadPos, h1, h2]
  · refine ⟨s, ⟨hr', hs', a, ha, hd⟩, heq.symm, ?_⟩
    simp [leadPos, h1, h2]
  · have hr2 := lead_pos_two hr h1
    set d := rowDeg r with hdd
    set lam : ℚ := (lead s).2 / (lead r).2 with hlam
    set s' : ℚ[X] × ℚ[X] := s - C lam • r with hs'def
    have hs1 : s'.1 = s.1 - C lam * r.1 := by simp [hs'def]
    have hs2 : s'.2 = s.2 - C lam * r.2 := by simp [hs'def]
    have hdeg : ∀ p q : ℚ[X], p.natDegree ≤ d → q.natDegree ≤ d →
        (q - C lam * p).natDegree ≤ d := by
      intro p q hp hq
      refine (natDegree_sub_le _ _).trans (max_le hq ?_)
      exact (natDegree_C_mul_le _ _).trans hp
    have hd1 : s'.1.natDegree ≤ d := by
      rw [hs1]; exact hdeg _ _ (natDegree_fst_le r) (heq ▸ natDegree_fst_le s)
    have hd2 : s'.2.natDegree ≤ d := by
      rw [hs2]; exact hdeg _ _ (natDegree_snd_le r) (heq ▸ natDegree_snd_le s)
    have hc2 : s'.2.coeff d = 0 := by
      rw [hs2, coeff_sub, coeff_C_mul]
      have : (lead s).2 = s.2.coeff d := by simp [lead, heq]
      have h' : (lead r).2 = r.2.coeff d := rfl
      rw [← this, ← h', hlam]
      field_simp
      ring
    have hc1 : s'.1.coeff d ≠ 0 := by
      intro h0
      rw [hs1, coeff_sub, coeff_C_mul] at h0
      apply hl
      have e1 : (lead s).1 = s.1.coeff d := by simp [lead, heq]
      have e2 : (lead s).2 = s.2.coeff d := by simp [lead, heq]
      have e3 : (lead r).1 = r.1.coeff d := rfl
      have e4 : (lead r).2 = r.2.coeff d := rfl
      unfold leadDet
      rw [e1, e2, e3, e4]
      have : s.1.coeff d = lam * r.1.coeff d := by linarith
      rw [this]
      rw [hlam, ← e2, ← e4]
      field_simp
      ring
    have hnd : s'.1.natDegree = d := natDegree_eq_of_le_of_coeff_ne_zero hd1 hc1
    have hne1 : s'.1 ≠ 0 := by
      intro h0; rw [h0] at hc1; simp at hc1
    have hdg1 : s'.1.degree = d := by rw [degree_eq_natDegree hne1, hnd]
    have hdg2 : s'.2.degree < s'.1.degree := by
      rw [hdg1]
      refine lt_of_le_of_ne (degree_le_of_natDegree_le hd2) fun h => ?_
      exact coeff_ne_zero_of_eq_degree h hc2
    have hdet : detP r s' = C a * X ^ N := by
      rw [← hd]
      simp only [detP, hs1, hs2]
      ring
    refine ⟨s', ⟨hr', inMod_sub hs' (inMod_smul _ hr'), a, ha, hdet⟩, ?_, ?_⟩
    · exact (max_eq_left (hd2.trans_eq hnd.symm)).trans hnd |>.trans rfl
    · simp [leadPos, h1, hdg2]

lemma normalCut_of_good {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]} (hg : Good f (2 * n) r s)
    (hl : leadDet r s ≠ 0) (heq : rowDeg r = rowDeg s) : NormalCut f n := by
  have hsum := hg.sum_eq hl
  obtain ⟨s', hg', hdeg, hpos⟩ := exists_distinct hg hl heq
  obtain ⟨hr', hs'', a, ha, hdet⟩ := hg'
  have h1 : rowDeg r = n := by omega
  refine ⟨r, s', ⟨isBasis_of_det hr' hs'' ha hdet, hpos, by omega⟩, h1, by omega⟩

lemma small_row {f : PowerSeries ℚ} {n : ℕ} (hn : ¬ NormalCut f n) :
    ∃ s : ℚ[X] × ℚ[X], InMod f (2 * n) s ∧ s ≠ 0 ∧ rowDeg s < n := by
  obtain ⟨r, s, hg, hl⟩ := exists_good f (2 * n)
  have hsum := hg.sum_eq hl
  rcases lt_trichotomy (rowDeg r) (rowDeg s) with h | h | h
  · exact ⟨r, hg.1, hg.fst_ne, by omega⟩
  · exact absurd (normalCut_of_good hg hl h) hn
  · exact ⟨s, hg.2.1, hg.snd_ne, by omega⟩

lemma poly_dvd_of_ps_dvd {N : ℕ} {p : ℚ[X]}
    (h : (PowerSeries.X : PowerSeries ℚ) ^ N ∣ (p : PowerSeries ℚ)) : (X : ℚ[X]) ^ N ∣ p := by
  rw [Polynomial.X_pow_dvd_iff]
  intro d hd'
  have := PowerSeries.X_pow_dvd_iff.mp h d hd'
  simpa using this

lemma snd_eq_zero_of_fst_zero {f : PowerSeries ℚ} {n : ℕ} {s : ℚ[X] × ℚ[X]}
    (hs : InMod f (2 * n) s) (h1 : s.1 = 0) (h2 : s.2.natDegree < n) : s.2 = 0 := by
  unfold InMod at hs
  rw [h1] at hs
  simp only [Polynomial.coe_zero, zero_mul, zero_sub, dvd_neg] at hs
  have := poly_dvd_of_ps_dvd hs
  refine eq_zero_of_dvd_of_natDegree_lt this ?_
  rw [natDegree_X_pow]
  omega

lemma cofinal_normalCuts {f : PowerSeries ℚ} (hf : ¬ IsRational f) :
    ∀ n₀ : ℕ, ∃ n : ℕ, n₀ ≤ n ∧ 1 ≤ n ∧ NormalCut f n := by
  by_contra hcon
  push Not at hcon
  obtain ⟨n₀, hn₀⟩ := hcon
  set m := max n₀ 1 with hm
  have hex : ∀ n : ℕ, m ≤ n → ∃ s : ℚ[X] × ℚ[X],
      InMod f (2 * n) s ∧ s ≠ 0 ∧ rowDeg s < n := by
    intro n hn
    exact small_row (hn₀ n (le_trans (le_max_left _ _) hn) (le_trans (le_max_right _ _) hn))
  choose! S hS using hex
  have hm1 : 1 ≤ m := le_max_right _ _
  -- the cross determinants of consecutive small rows vanish
  have hdet : ∀ n, m ≤ n → detP (S n) (S (n + 1)) = 0 := by
    intro n hn
    obtain ⟨h1, h2, h3⟩ := hS n hn
    obtain ⟨h1', h2', h3'⟩ := hS (n + 1) (by omega)
    have hd := inMod_cross h1 (inMod_mono (by omega) h1')
    refine eq_zero_of_dvd_of_natDegree_lt hd ?_
    rw [natDegree_X_pow]
    have := natDegree_detP_le (S n) (S (n + 1))
    omega
  have hP : ∀ n, m ≤ n → (S n).1 ≠ 0 := by
    intro n hn h0
    obtain ⟨h1, h2, h3⟩ := hS n hn
    have := snd_eq_zero_of_fst_zero h1 h0 (lt_of_le_of_lt (natDegree_snd_le _) h3)
    exact h2 (Prod.ext h0 this)
  set P0 := (S m).1 with hP0
  set B0 := (S m).2 with hB0
  have hchain : ∀ n, m ≤ n → (S n).2 * P0 = B0 * (S n).1 := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => ring
    | succ n hn ih =>
      have hc := hdet n hn
      simp only [detP] at hc
      have hPn := hP n hn
      apply mul_left_cancel₀ hPn
      linear_combination P0 * hc + (S (n + 1)).1 * ih
  set E : PowerSeries ℚ := (P0 : PowerSeries ℚ) * f - (B0 : PowerSeries ℚ) with hE
  have hdvd : ∀ n, m ≤ n → (PowerSeries.X : PowerSeries ℚ) ^ (2 * n) ∣
      ((S n).1 : PowerSeries ℚ) * E := by
    intro n hn
    have h1 := (hS n hn).1
    unfold InMod at h1
    have := Dvd.dvd.mul_left h1 (P0 : PowerSeries ℚ)
    have e : (P0 : PowerSeries ℚ) * (((S n).1 : PowerSeries ℚ) * f - ((S n).2 : PowerSeries ℚ)) =
        ((S n).1 : PowerSeries ℚ) * E := by
      have hch := congrArg (fun p : ℚ[X] => (p : PowerSeries ℚ)) (hchain n hn)
      simp only [Polynomial.coe_mul] at hch
      rw [hE]
      linear_combination (-1 : PowerSeries ℚ) * hch
    rwa [e] at this
  have hE0 : E = 0 := by
    by_contra hne
    obtain ⟨e, he⟩ := ENat.ne_top_iff_exists.mp (PowerSeries.order_eq_top.not.mpr hne)
    set n := max m e with hn
    have hmn : m ≤ n := le_max_left _ _
    have hen : e ≤ n := le_max_right _ _
    have h1 : ((2 * n : ℕ) : ℕ∞) ≤ ((S n).1 : PowerSeries ℚ).order + E.order := by
      rw [← PowerSeries.order_mul]
      exact PowerSeries.nat_le_order _ _ (fun i hi => PowerSeries.X_pow_dvd_iff.mp (hdvd n hmn) i hi)
    have hPn : ((S n).1 : PowerSeries ℚ).order ≤ (S n).1.natDegree := by
      apply PowerSeries.order_le
      simpa using hP n hmn
    have hlt : (S n).1.natDegree < n := lt_of_le_of_lt (natDegree_fst_le _) (hS n hmn).2.2
    rw [← he] at h1
    have h2 : ((2 * n : ℕ) : ℕ∞) ≤ ((S n).1.natDegree : ℕ∞) + (e : ℕ∞) :=
      h1.trans (add_le_add hPn le_rfl)
    norm_cast at h2
    omega
  apply hf
  refine ⟨B0, P0, hP m le_rfl, ?_⟩
  have := sub_eq_zero.mp hE0
  simpa [mul_comm] using this

/-! ### The kernel `K` at a normal cut -/

/-- The data of a normal cut: a basis of `M_(2n)` with both rows of degree `n`
and nonsingular leading vectors. -/
structure NormalData (f : PowerSeries ℚ) (n : ℕ) (r s : ℚ[X] × ℚ[X]) : Prop where
  hn : 1 ≤ n
  hb : IsBasis f (2 * n) r s
  hr : rowDeg r = n
  hs : rowDeg s = n
  hl : leadDet r s ≠ 0

lemma NormalData.of_normalCut {f : PowerSeries ℚ} {n : ℕ} (hn : 1 ≤ n) (h : NormalCut f n) :
    ∃ r s, NormalData f n r s := by
  obtain ⟨r, s, ⟨hb, hpos, -⟩, hr, hs⟩ := h
  have hr0 : r ≠ 0 := by
    rintro rfl
    have := (hb.2 1 0 (by simp)).1
    exact one_ne_zero this
  have hs0 : s ≠ 0 := by
    rintro rfl
    have := (hb.2 0 1 (by simp)).2
    exact one_ne_zero this
  exact ⟨r, s, ⟨hn, hb, hr, hs, leadDet_ne_zero hr0 hs0 hpos⟩⟩

lemma IsBasis.left_mem {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hb : IsBasis f N r s) :
    InMod f N r := (hb.1 r).2 ⟨1, 0, by simp⟩

lemma IsBasis.right_mem {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hb : IsBasis f N r s) :
    InMod f N s := (hb.1 s).2 ⟨0, 1, by simp⟩

lemma eval_detP_ne {f : PowerSeries ℚ} {N : ℕ} {r s : ℚ[X] × ℚ[X]} (hb : IsBasis f N r s)
    {θ : ℚ} (hθ : θ ≠ 0) : (detP r s).eval θ ≠ 0 := by
  have m1 : InMod f N ((X : ℚ[X]) ^ N, 0) := by
    simp only [InMod, Polynomial.coe_pow, Polynomial.coe_X, Polynomial.coe_zero, sub_zero]
    exact dvd_mul_right _ _
  have m2 : InMod f N (0, (X : ℚ[X]) ^ N) := by
    simp [InMod]
  obtain ⟨a', b', h'⟩ := (hb.1 _).mp m1
  obtain ⟨a, b, h⟩ := (hb.1 _).mp m2
  have h1 : a' * r.1 + b' * s.1 = X ^ N := by simpa using (congrArg Prod.fst h').symm
  have h2 : a' * r.2 + b' * s.2 = 0 := by simpa using (congrArg Prod.snd h').symm
  have h3 : a * r.1 + b * s.1 = 0 := by simpa using (congrArg Prod.fst h).symm
  have h4 : a * r.2 + b * s.2 = X ^ N := by simpa using (congrArg Prod.snd h).symm
  have key : (a' * b - b' * a) * detP r s = X ^ N * X ^ N := by
    simp only [detP]
    linear_combination (a * r.2 + b * s.2) * h1 + X ^ N * h4 - (a * r.1 + b * s.1) * h2
  have := congrArg (Polynomial.eval θ) key
  simp only [eval_mul, eval_pow, eval_X] at this
  intro h0
  rw [h0, mul_zero] at this
  exact (mul_ne_zero (pow_ne_zero _ hθ) (pow_ne_zero _ hθ)) this.symm

lemma NormalData.const {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]} (h : NormalData f n r s)
    {m : ℚ[X] × ℚ[X]} (hm : InMod f (2 * n) m) (h1 : m.1.natDegree ≤ n)
    (h2 : m.2.natDegree ≤ n) : ∃ a b : ℚ, m = C a • r + C b • s := by
  obtain ⟨A, B, hAB⟩ := (h.hb.1 m).mp hm
  have hdne : detP r s ≠ 0 := fun h0 =>
    eval_detP_ne h.hb (θ := 1) one_ne_zero (by rw [h0]; simp)
  have hdeg : (detP r s).natDegree = 2 * n := by
    rw [natDegree_detP_eq h.hl, h.hr, h.hs]; ring
  have eA : A * detP r s = m.1 * s.2 - m.2 * s.1 := by
    rw [hAB]; simp only [detP, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
      smul_eq_mul]; ring
  have eB : B * detP r s = r.1 * m.2 - r.2 * m.1 := by
    rw [hAB]; simp only [detP, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd,
      smul_eq_mul]; ring
  have hs1 : s.1.natDegree ≤ n := h.hs ▸ natDegree_fst_le s
  have hs2 : s.2.natDegree ≤ n := h.hs ▸ natDegree_snd_le s
  have hr1 : r.1.natDegree ≤ n := h.hr ▸ natDegree_fst_le r
  have hr2 : r.2.natDegree ≤ n := h.hr ▸ natDegree_snd_le r
  have bnd : ∀ p q u v : ℚ[X], p.natDegree ≤ n → q.natDegree ≤ n → u.natDegree ≤ n →
      v.natDegree ≤ n → (p * q - u * v).natDegree ≤ 2 * n := by
    intro p q u v hp hq hu hv
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact natDegree_mul_le.trans (by omega)
    · exact natDegree_mul_le.trans (by omega)
  have const : ∀ A : ℚ[X], (A * detP r s).natDegree ≤ 2 * n → ∃ a : ℚ, A = C a := by
    intro A hA
    by_cases hA0 : A = 0
    · exact ⟨0, by simp [hA0]⟩
    · rw [natDegree_mul hA0 hdne, hdeg] at hA
      exact ⟨A.coeff 0, eq_C_of_natDegree_eq_zero (by omega)⟩
  obtain ⟨a, rfl⟩ := const A (by rw [eA]; exact bnd _ _ _ _ h1 hs2 h2 hs1)
  obtain ⟨b, rfl⟩ := const B (by rw [eB]; exact bnd _ _ _ _ hr1 h2 hr2 h1)
  exact ⟨a, b, hAB⟩

lemma rowOf_mem {f : PowerSeries ℚ} {n : ℕ} {P : ℚ[X]} (hP : P ∈ kernelK f n) :
    InMod f (2 * n) (P, PowerSeries.trunc (n + 1) ((P : PowerSeries ℚ) * f)) ∧
      (PowerSeries.trunc (n + 1) ((P : PowerSeries ℚ) * f)).natDegree ≤ n := by
  have hP' : P.natDegree ≤ n ∧ ∀ k : ℕ, n < k → k < 2 * n →
      PowerSeries.coeff k ((P : PowerSeries ℚ) * f) = 0 := hP
  refine ⟨?_, Nat.lt_succ_iff.mp (PowerSeries.natDegree_trunc_lt _ _)⟩
  rw [inMod_iff]
  intro k hk
  simp only [map_sub, Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  by_cases h : k < n + 1
  · simp [h]
  · simp only [h, ↓reduceIte]
    rw [hP'.2 k (by omega) hk]
    simp

lemma mem_of_row {f : PowerSeries ℚ} {n : ℕ} (hn : 1 ≤ n) {m : ℚ[X] × ℚ[X]}
    (hm : InMod f (2 * n) m) (h1 : m.1.natDegree ≤ n) (h2 : m.2.natDegree ≤ n) :
    m.1 ∈ kernelK f n ∧ m.2 = PowerSeries.trunc (n + 1) ((m.1 : PowerSeries ℚ) * f) := by
  rw [inMod_iff] at hm
  have hc : ∀ k < 2 * n, PowerSeries.coeff k ((m.1 : PowerSeries ℚ) * f) = m.2.coeff k := by
    intro k hk
    have := hm k hk
    simp only [map_sub, Polynomial.coeff_coe] at this
    linarith
  refine ⟨?_, ?_⟩
  · show m.1.natDegree ≤ n ∧ ∀ k : ℕ, n < k → k < 2 * n →
      PowerSeries.coeff k ((m.1 : PowerSeries ℚ) * f) = 0
    refine ⟨h1, fun k hk1 hk2 => ?_⟩
    rw [hc k hk2]
    exact coeff_eq_zero_of_natDegree_lt (by omega)
  · ext k
    rw [PowerSeries.coeff_trunc]
    by_cases hk : k < n + 1
    · simp only [hk, ↓reduceIte]
      rw [hc k (by omega)]
    · simp only [hk, ↓reduceIte]
      exact coeff_eq_zero_of_natDegree_lt (by omega)

/-- The row-level form of `π`. -/
noncomputable def piRow (n : ℕ) (m : ℚ[X] × ℚ[X]) : ℚ × ℚ :=
  (3 ^ n * m.1.eval (2 / 3), 3 ^ n * (m.1.eval (2 / 3) + m.2.eval (2 / 3)))

lemma piMap_eq (f : PowerSeries ℚ) (n : ℕ) (P : ℚ[X]) :
    piMap f n P = piRow n (P, PowerSeries.trunc (n + 1) ((P : PowerSeries ℚ) * f)) := rfl

lemma piRow_comb (n : ℕ) (a b : ℚ) (r s : ℚ[X] × ℚ[X]) :
    piRow n (C a • r + C b • s) = a • piRow n r + b • piRow n s := by
  simp only [piRow, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
    eval_add, eval_mul, eval_C, Prod.smul_mk, Prod.mk_add_mk]
  ext <;> simp <;> ring

lemma piRow_det (n : ℕ) (r s : ℚ[X] × ℚ[X]) :
    (piRow n r).1 * (piRow n s).2 - (piRow n r).2 * (piRow n s).1 =
      3 ^ (2 * n) * (detP r s).eval (2 / 3) := by
  simp only [piRow, detP, eval_sub, eval_mul, pow_mul']
  ring

lemma NormalData.piDet_ne {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]}
    (h : NormalData f n r s) :
    (piRow n r).1 * (piRow n s).2 - (piRow n r).2 * (piRow n s).1 ≠ 0 := by
  rw [piRow_det]
  exact mul_ne_zero (pow_ne_zero _ (by norm_num)) (eval_detP_ne h.hb (by norm_num))

lemma NormalData.injective {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]}
    (h : NormalData f n r s) {P Q : ℚ[X]} (hP : P ∈ kernelK f n) (hQ : Q ∈ kernelK f n)
    (hPQ : piMap f n P = piMap f n Q) : P = Q := by
  have hP' : P.natDegree ≤ n := (show P.natDegree ≤ n ∧ _ from hP).1
  have hQ' : Q.natDegree ≤ n := (show Q.natDegree ≤ n ∧ _ from hQ).1
  obtain ⟨hmP, hdP⟩ := rowOf_mem hP
  obtain ⟨hmQ, hdQ⟩ := rowOf_mem hQ
  obtain ⟨a, b, hab⟩ := h.const hmP hP' hdP
  obtain ⟨a', b', hab'⟩ := h.const hmQ hQ' hdQ
  rw [piMap_eq, piMap_eq, hab, hab', piRow_comb, piRow_comb] at hPQ
  have e1 := congrArg Prod.fst hPQ
  have e2 := congrArg Prod.snd hPQ
  simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] at e1 e2
  have hΔ := h.piDet_ne
  have ha : a = a' := by
    have : (a - a') * ((piRow n r).1 * (piRow n s).2 - (piRow n r).2 * (piRow n s).1) = 0 := by
      linear_combination (piRow n s).2 * e1 - (piRow n s).1 * e2
    have := (mul_eq_zero.mp this).resolve_right hΔ
    linarith
  have hb : b = b' := by
    have : (b - b') * ((piRow n r).1 * (piRow n s).2 - (piRow n r).2 * (piRow n s).1) = 0 := by
      linear_combination (piRow n r).1 * e2 - (piRow n r).2 * e1
    have := (mul_eq_zero.mp this).resolve_right hΔ
    linarith
  subst ha hb
  have := congrArg Prod.fst (hab.trans hab'.symm)
  simpa using this

lemma NormalData.surjective {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]}
    (h : NormalData f n r s) (z : ℚ × ℚ) :
    ∃ P : ℚ[X], P ∈ kernelK f n ∧ piMap f n P = z := by
  have hΔ := h.piDet_ne
  set Δ := (piRow n r).1 * (piRow n s).2 - (piRow n r).2 * (piRow n s).1 with hΔdef
  set a : ℚ := (z.1 * (piRow n s).2 - z.2 * (piRow n s).1) / Δ with ha
  set b : ℚ := ((piRow n r).1 * z.2 - (piRow n r).2 * z.1) / Δ with hb
  set m : ℚ[X] × ℚ[X] := C a • r + C b • s with hm
  have hr1 : r.1.natDegree ≤ n := h.hr ▸ natDegree_fst_le r
  have hr2 : r.2.natDegree ≤ n := h.hr ▸ natDegree_snd_le r
  have hs1 : s.1.natDegree ≤ n := h.hs ▸ natDegree_fst_le s
  have hs2 : s.2.natDegree ≤ n := h.hs ▸ natDegree_snd_le s
  have hmm : InMod f (2 * n) m :=
    inMod_add (inMod_smul _ h.hb.left_mem) (inMod_smul _ h.hb.right_mem)
  have hd : ∀ p q : ℚ[X], p.natDegree ≤ n → q.natDegree ≤ n →
      (C a * p + C b * q).natDegree ≤ n := by
    intro p q hp hq
    exact (natDegree_add_le _ _).trans (max_le ((natDegree_C_mul_le _ _).trans hp)
      ((natDegree_C_mul_le _ _).trans hq))
  have hd1 : m.1.natDegree ≤ n := by
    simp only [hm, Prod.fst_add, Prod.smul_fst, smul_eq_mul]; exact hd _ _ hr1 hs1
  have hd2 : m.2.natDegree ≤ n := by
    simp only [hm, Prod.snd_add, Prod.smul_snd, smul_eq_mul]; exact hd _ _ hr2 hs2
  obtain ⟨hK, hm2⟩ := mem_of_row h.hn hmm hd1 hd2
  refine ⟨m.1, hK, ?_⟩
  rw [piMap_eq, ← hm2, show (m.1, m.2) = m from rfl, hm, piRow_comb]
  ext
  · simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul, ha, hb]
    field_simp
    rw [hΔdef]; ring
  · simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul, ha, hb]
    field_simp
    rw [hΔdef]; ring

lemma NormalData.bijective {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]}
    (h : NormalData f n r s) : Function.Bijective ((piMap f n).domRestrict (kernelK f n)) := by
  refine ⟨fun P Q hPQ => Subtype.ext (h.injective P.2 Q.2 hPQ), fun z => ?_⟩
  obtain ⟨P, hP, hz⟩ := h.surjective z
  exact ⟨⟨P, hP⟩, hz⟩

lemma NormalData.isLeast {f : PowerSeries ℚ} {n : ℕ} {r s : ℚ[X] × ℚ[X]}
    (h : NormalData f n r s) {z : ℚ × ℚ} {Pz : ℚ[X]} (hK : Pz ∈ kernelK f n)
    (hz : piMap f n Pz = z) :
    IsLeast {r : ℚ | ∃ P : ℚ[X], P ∈ kernelK f n ∧ piMap f n P = z ∧ normD n P = r}
      (normD n Pz) := by
  refine ⟨⟨Pz, hK, hz, rfl⟩, ?_⟩
  rintro _ ⟨P, hP, hPz, rfl⟩
  rw [h.injective hP hK (hPz.trans hz.symm)]

lemma normD_C_mul (n : ℕ) {c : ℚ} (hc : 0 ≤ c) (P : ℚ[X]) :
    normD n (C c * P) = c * normD n P := by
  unfold normD
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [coeff_C_mul, abs_mul, abs_of_nonneg hc]
  ring

lemma int_coeff_mul {f : PowerSeries ℚ} (hf : ∀ k : ℕ, ∃ m : ℤ, PowerSeries.coeff k f = (m : ℚ))
    {Q : ℚ[X]} (hQ : ∀ i : ℕ, ∃ m : ℤ, Q.coeff i = (m : ℚ)) (i : ℕ) :
    ∃ m : ℤ, PowerSeries.coeff i ((Q : PowerSeries ℚ) * f) = (m : ℚ) := by
  choose q hq using hQ
  choose g hg using hf
  refine ⟨∑ p ∈ Finset.HasAntidiagonal.antidiagonal i, q p.1 * g p.2, ?_⟩
  rw [PowerSeries.coeff_mul]
  push_cast
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Polynomial.coeff_coe, hq, hg]

theorem claim : statement := by
  intro f hf
  refine ⟨cofinal_normalCuts hf, fun n hn hnc => ?_⟩
  obtain ⟨r, s, h⟩ := NormalData.of_normalCut hn hnc
  refine ⟨⟨?_, h.bijective, fun z => ?_⟩, ?_⟩
  · rw [(LinearEquiv.ofBijective _ h.bijective).finrank_eq, Module.finrank_prod]
    simp
  · obtain ⟨Pz, hK, hz⟩ := h.surjective z
    exact ⟨Pz, hK, hz, fun P hP hPz => h.injective hP hK (hPz.trans hz.symm), h.isLeast hK hz⟩
  · intro hfint z hz Pz hPzK hpi L hL hcl
    have hQK : C (L : ℚ) * Pz ∈ kernelK f n := by
      rw [C_mul']
      exact Submodule.smul_mem _ _ hPzK
    have hQint : ∀ i : ℕ, ∃ m : ℤ, (C (L : ℚ) * Pz).coeff i = (m : ℚ) := by
      intro i
      simpa [coeff_C_mul] using hcl i
    have hpiQ : piMap f n (C (L : ℚ) * Pz) = (((L * z.1 : ℤ) : ℚ), ((L * z.2 : ℤ) : ℚ)) := by
      rw [C_mul', map_smul, hpi]
      ext <;> simp
    refine ⟨hQK, hQint, ?_, hpiQ, ⟨(L * z.1, L * z.2), by simpa using hpiQ, ?_⟩, ?_⟩
    · intro i
      rw [PowerSeries.coeff_trunc]
      by_cases hi : i < n + 1
      · simp only [hi, ↓reduceIte]
        exact int_coeff_mul hfint hQint i
      · simp only [hi, ↓reduceIte]
        exact ⟨0, by simp⟩
    · simp only
      rw [Int.gcd_mul_left, hz]
      simp
    · have := h.isLeast hPzK hpi
      rw [normD_C_mul n (Nat.cast_nonneg L), mul_div_cancel_left₀ _ (by exact_mod_cast hL.ne')]
      exact this

end Collatz.L3200
