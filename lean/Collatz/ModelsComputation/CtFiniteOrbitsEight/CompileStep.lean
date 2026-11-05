import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileGuard

/-!
# The class-transposition compiler: one generator step

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface: the action of the
compiled letters on payloads, for Section 11 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`.

An integer `y` carries the payload `⌊y / 2⌋`. A bridge piece keeps the payload
(`bridgeLetter_step`). A row's letter either fixes `y` or moves it between the
even and the odd sheet, relating payloads `p` and `q` by `RowMove`: `p` lies in
the guard class and `p · num = q · den`, that is `q = λ p`
(`rowLetter_step`). Such a move between nonzero payloads is an edge of the
counter graph on the decoded configurations (`RowMove.fires`), and every edge
of the counter graph between residual-one payloads is such a move
(`rowMove_ctPow`), which the letter performs (`RowMove.apply`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

variable {K : ℕ}

/-- A class transposition fixes an integer or carries it from one class to the
other, keeping the progression parameter. -/
lemma apply1_cases {l : Letter} (hl : l.Valid) (x : ℤ) :
    apply1 l x = x ∨ (∃ t : ℤ, x = l.1 + l.2.1 * t ∧ apply1 l x = l.2.2.1 + l.2.2.2 * t) ∨
      (∃ t : ℤ, x = l.2.2.1 + l.2.2.2 * t ∧ apply1 l x = l.1 + l.2.1 * t) := by
  by_cases h1 : InClass l.1 l.2.1 x
  · exact Or.inr (Or.inl ⟨(x - l.1) / l.2.1, eq_add_mul_div h1, apply1_of_inClass₁ h1⟩)
  · by_cases h2 : InClass l.2.2.1 l.2.2.2 x
    · exact Or.inr (Or.inr ⟨(x - l.2.2.1) / l.2.2.2, eq_add_mul_div h2, apply1_of_inClass₂ hl h2⟩)
    · exact Or.inl (apply1_of_not_supp (by unfold Letter.Supp; tauto))

/-! ### Bridge pieces -/

/-- A bridge piece fixes an integer, or moves it to the other member of its
parity pair. -/
lemma bridgeLetter_step {m j : ℕ} (hj : j < m) (x : ℤ) :
    apply1 (bridgeLetter m j) x = x ∨ (x % 2 = 0 ∧ apply1 (bridgeLetter m j) x = x + 1) ∨
      (x % 2 = 1 ∧ apply1 (bridgeLetter m j) x = x - 1) := by
  rcases apply1_cases (bridgeLetter_valid hj) x with h | ⟨t, hx, hz⟩ | ⟨t, hx, hz⟩
  · exact Or.inl h
  · simp only [bridgeLetter] at hx
    have h1 : x = 2 * (j + m * t) := by rw [hx]; push_cast; ring
    refine Or.inr (Or.inl ⟨by omega, ?_⟩)
    rw [hz]; simp only [bridgeLetter]; rw [hx]; push_cast; ring
  · simp only [bridgeLetter] at hx
    have h1 : x = 2 * (j + m * t) + 1 := by rw [hx]; push_cast; ring
    refine Or.inr (Or.inr ⟨by omega, ?_⟩)
    rw [hz]; simp only [bridgeLetter]; rw [hx]; push_cast; ring

/-- A bridge piece keeps the payload. -/
lemma bridgeLetter_payload {m j : ℕ} (hj : j < m) (x : ℤ) :
    apply1 (bridgeLetter m j) x / 2 = x / 2 := by
  rcases bridgeLetter_step hj x with h | ⟨h1, h⟩ | ⟨h1, h⟩ <;> rw [h] <;> omega

/-- Some bridge piece swaps `2q` and `2q + 1`. -/
lemma exists_bridgeLetter {m : ℕ} (hm : 0 < m) (q : ℤ) : ∃ j < m,
    apply1 (bridgeLetter m j) (2 * q) = 2 * q + 1 ∧ apply1 (bridgeLetter m j) (2 * q + 1) = 2 * q := by
  have hm' : (0 : ℤ) < m := by exact_mod_cast hm
  have h0 := Int.emod_nonneg q hm'.ne'
  have h1 := Int.emod_lt_of_pos q hm'
  have h2 := Int.emod_add_mul_ediv q m
  refine ⟨(q % m).toNat, by omega, ?_, ?_⟩
  · have hv := apply1_add_mul₁ (bridgeLetter_valid (m := m) (j := (q % m).toNat) (by omega)) (q / m)
    simp only [bridgeLetter] at hv
    push_cast at hv
    rw [Int.toNat_of_nonneg h0] at hv
    have e1 : 2 * (q % m) + 2 * m * (q / m) = 2 * q := by linear_combination 2 * h2
    rw [e1] at hv
    unfold bridgeLetter; rw [hv]; linear_combination 2 * h2
  · have hv := apply1_add_mul₂ (bridgeLetter_valid (m := m) (j := (q % m).toNat) (by omega)) (q / m)
    simp only [bridgeLetter] at hv
    push_cast at hv
    rw [Int.toNat_of_nonneg h0] at hv
    have e1 : 2 * (q % m) + 1 + 2 * m * (q / m) = 2 * q + 1 := by linear_combination 2 * h2
    rw [e1] at hv
    unfold bridgeLetter; rw [hv]; linear_combination 2 * h2

/-! ### Row letters -/

/-- The row's letter relates payload `p`, on the even sheet, to payload `q`,
on the odd sheet: `p` lies in the guard class and `q = λ p`. -/
def RowMove (ρ : Row K) (p q : ℤ) : Prop :=
  (guardModulus ρ : ℤ) ∣ p - guardResidue ρ ∧ p * rowNum ρ = q * rowDen ρ

/-- The row's letter with the denominator `den` cleared from its parameters. -/
lemma rowLetter_eq {ρ : Row K} (hS : ρ.Sound) : ∃ a b : ℕ,
    guardResidue ρ = rowDen ρ * a ∧ guardModulus ρ = rowDen ρ * b ∧
      rowLetter ρ = (2 * (rowDen ρ * a), 2 * (rowDen ρ * b), 2 * (rowNum ρ * a) + 1,
        2 * (rowNum ρ * b)) := by
  obtain ⟨a, ha⟩ := rowDen_dvd_guardResidue hS
  obtain ⟨b, hb⟩ := rowDen_dvd_guardModulus hS
  refine ⟨a, b, ha, hb, ?_⟩
  simp only [rowLetter, ha, hb, Nat.mul_div_cancel_left _ (rowDen_pos ρ)]

/-- A row's letter fixes an integer, or carries it between the sheets along a
`RowMove`. -/
lemma rowLetter_step {ρ : Row K} (hS : ρ.Sound) (x : ℤ) :
    apply1 (rowLetter ρ) x = x ∨
      (∃ p q, x = 2 * p ∧ apply1 (rowLetter ρ) x = 2 * q + 1 ∧ RowMove ρ p q) ∨
      (∃ p q, x = 2 * q + 1 ∧ apply1 (rowLetter ρ) x = 2 * p ∧ RowMove ρ p q) := by
  obtain ⟨a, b, ha, hb, hl⟩ := rowLetter_eq hS
  have hmove : ∀ t : ℤ, RowMove ρ (rowDen ρ * a + rowDen ρ * b * t)
      (rowNum ρ * a + rowNum ρ * b * t) := fun t => by
    refine ⟨⟨t, ?_⟩, by ring⟩
    rw [ha, hb]; push_cast; ring
  have hv := rowLetter_valid hS
  rw [hl] at hv ⊢
  rcases apply1_cases hv x with h | ⟨t, hx, hz⟩ | ⟨t, hx, hz⟩
  · exact Or.inl h
  · push_cast at hx hz
    refine Or.inr (Or.inl ⟨_, _, ?_, ?_, hmove t⟩)
    · rw [hx]; ring
    · rw [hz]; ring
  · push_cast at hx hz
    refine Or.inr (Or.inr ⟨_, _, ?_, ?_, hmove t⟩)
    · rw [hx]; ring
    · rw [hz]; ring

/-- Some positive payload makes a move. -/
lemma exists_rowMove {ρ : Row K} (hS : ρ.Sound) : ∃ p q : ℤ, 0 < p ∧ RowMove ρ p q := by
  obtain ⟨a, b, ha, hb, -⟩ := rowLetter_eq hS
  have hM := guardModulus_pos ρ
  refine ⟨guardResidue ρ + guardModulus ρ, rowNum ρ * a + rowNum ρ * b, by omega,
    ⟨1, by ring⟩, ?_⟩
  rw [ha, hb]; push_cast; ring

/-- The letter performs every move, in both directions. -/
lemma RowMove.apply {ρ : Row K} (hS : ρ.Sound) {p q : ℤ} (h : RowMove ρ p q) :
    apply1 (rowLetter ρ) (2 * p) = 2 * q + 1 ∧ apply1 (rowLetter ρ) (2 * q + 1) = 2 * p := by
  obtain ⟨a, b, ha, hb, hl⟩ := rowLetter_eq hS
  obtain ⟨⟨t, ht⟩, hpq⟩ := h
  have hD : (rowDen ρ : ℤ) ≠ 0 := by exact_mod_cast (rowDen_pos ρ).ne'
  rw [ha, hb] at ht
  push_cast at ht
  -- `p = den (a + b t)`, hence `q = num (a + b t)`
  have hp : p = rowDen ρ * a + rowDen ρ * b * t := by linear_combination ht
  have hq : q = rowNum ρ * a + rowNum ρ * b * t := by
    refine mul_right_cancel₀ hD ?_
    linear_combination -hpq + (rowNum ρ : ℤ) * hp
  have hv := rowLetter_valid hS
  rw [hl] at hv ⊢
  constructor
  · have h1 := apply1_add_mul₁ hv t
    push_cast at h1
    rw [hp, hq, show (2 : ℤ) * (rowDen ρ * a + rowDen ρ * b * t)
      = 2 * (rowDen ρ * a) + 2 * (rowDen ρ * b) * t by ring, h1]
    ring
  · have h1 := apply1_add_mul₂ hv t
    push_cast at h1
    rw [hp, hq, show (2 : ℤ) * (rowNum ρ * a + rowNum ρ * b * t) + 1
      = 2 * (rowNum ρ * a) + 1 + 2 * (rowNum ρ * b) * t by ring, h1]
    ring

/-- A move keeps payload zero, and only payload zero, at zero. -/
lemma RowMove.eq_zero_iff {ρ : Row K} {p q : ℤ} (h : RowMove ρ p q) : p = 0 ↔ q = 0 := by
  have hN : (rowNum ρ : ℤ) ≠ 0 := by exact_mod_cast (rowNum_pos ρ).ne'
  have hD : (rowDen ρ : ℤ) ≠ 0 := by exact_mod_cast (rowDen_pos ρ).ne'
  have h2 := h.2
  constructor
  · rintro rfl
    rw [zero_mul, eq_comm, mul_eq_zero] at h2
    exact h2.resolve_right hD
  · rintro rfl
    rw [zero_mul, mul_eq_zero] at h2
    exact h2.resolve_right hN

/-- Soundness: a move between nonzero payloads is an edge of the counter graph
on the decoded configurations. -/
lemma RowMove.fires {ρ : Row K} (hS : ρ.Sound) {p q : ℤ} (hp : p ≠ 0) (h : RowMove ρ p q) :
    ρ.Fires (decode K p) (decode K q) := by
  have hq : q ≠ 0 := fun hq => hp (h.eq_zero_iff.mpr hq)
  refine ⟨enabled_of_guardOK hS hp ((dvd_sub_guardResidue_iff ρ p).mp h.1), fun i => ?_⟩
  have h1 := decode_of_mul_eq hp hq h.2 i
  omega

/-- A row firing multiplies the residual-one payload by `λ`. -/
lemma Row.Fires.ctPow_mul {ρ : Row K} {c c' : Fin K → ℕ} (h : ρ.Fires c c') :
    ctPow c' * rowDen ρ = ctPow c * rowNum ρ := by
  rw [rowDen, rowNum, ← ctPow_add, ← ctPow_add]
  congr 1
  funext i
  have h1 := h.2 i
  simp only [Pi.add_apply]
  omega

/-- Completeness: an edge of the counter graph is a move between the
residual-one payloads. -/
lemma rowMove_ctPow {ρ : Row K} {c c' : Fin K → ℕ} (h : ρ.Fires c c') :
    RowMove ρ (ctPow c) (ctPow c') := by
  refine ⟨(dvd_sub_guardResidue_iff ρ _).mpr (guardOK_ctPow h.1), ?_⟩
  exact_mod_cast h.ctPow_mul.symm

end Collatz.CtFiniteOrbits
