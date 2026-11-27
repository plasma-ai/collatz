/-
Collatz/ModelsComputation/L1202_GuardedNaturalAutomatonGrowth/Corner.lean -- the compact
matrix semigroup of claim L1202 (proof Sections 4-6).

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth
(the card's _proof.md, Sections 4-6).

Proof route:

* The closure of a multiplicative family of nonnegative matrices with
  bounded entries and entry sums bounded below is a compact semigroup.
* A minimal-rank element `A` and the compact semigroup `A Σ A` give a
  minimal-rank idempotent `P` (`exists_idempotent_in_compact_subsemigroup`).
* The corner `{g ∈ Σ : P g = g = g P}` is a group: an idempotent of the
  corner has the rank of `P`, hence equals `P`, and `g · corner` holds one.
* Its elements fix every vector of the cone `{v ≥ 0 : P v = v}` after the
  power `(2^k)!`: minimal-support vectors are extreme rays, the group
  permutes their supports, and bounded powers force the scalars to 1.
* The family `(w β)^h w`, with `D_w` close to `P` and `h = 2 (2^k)!`,
  stays close to `P` uniformly over the free block `β`.
-/
import Mathlib

namespace Collatz.L1202

open Matrix

variable {k : ℕ}

/-! ## The entry-sum norm -/

/-- The entry-sum norm `‖X‖ = Σ_ij |X_ij|`, submultiplicative. -/
def esum (X : Matrix (Fin k) (Fin k) ℝ) : ℝ :=
  ∑ i, ∑ j, |X i j|

theorem esum_nonneg (X : Matrix (Fin k) (Fin k) ℝ) : 0 ≤ esum X := by
  unfold esum; positivity

theorem abs_le_esum (X : Matrix (Fin k) (Fin k) ℝ) (i j : Fin k) : |X i j| ≤ esum X := by
  unfold esum
  calc |X i j| ≤ ∑ j', |X i j'| :=
        Finset.single_le_sum (f := fun j' => |X i j'|) (fun _ _ => abs_nonneg _)
          (Finset.mem_univ j)
    _ ≤ ∑ i', ∑ j', |X i' j'| :=
        Finset.single_le_sum (f := fun i' => ∑ j', |X i' j'|)
          (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (Finset.mem_univ i)

theorem esum_le_of_abs_le {X : Matrix (Fin k) (Fin k) ℝ} {C : ℝ} (h : ∀ i j, |X i j| ≤ C) :
    esum X ≤ k * k * C := by
  unfold esum
  calc ∑ i, ∑ j, |X i j| ≤ ∑ _i : Fin k, ∑ _j : Fin k, C :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => h i j
    _ = k * k * C := by simp [Finset.sum_const, Finset.card_univ]; ring

theorem esum_add_le (X Y : Matrix (Fin k) (Fin k) ℝ) : esum (X + Y) ≤ esum X + esum Y := by
  unfold esum
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun j _ => by rw [Matrix.add_apply]; exact abs_add_le _ _

theorem esum_mul_le (X Y : Matrix (Fin k) (Fin k) ℝ) : esum (X * Y) ≤ esum X * esum Y := by
  unfold esum
  have hrow : ∀ l, ∑ j, |Y l j| ≤ ∑ l', ∑ j, |Y l' j| := fun l =>
    Finset.single_le_sum (f := fun l' => ∑ j, |Y l' j|)
      (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _) (Finset.mem_univ l)
  calc ∑ i, ∑ j, |(X * Y) i j| ≤ ∑ i, ∑ j, ∑ l, |X i l| * |Y l j| := by
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        rw [Matrix.mul_apply]
        refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        simp [abs_mul]
    _ = ∑ i, ∑ l, |X i l| * ∑ j, |Y l j| := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_comm]
        simp [Finset.mul_sum]
    _ ≤ ∑ i, ∑ l, |X i l| * ∑ l', ∑ j, |Y l' j| := by
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun l _ => ?_
        exact mul_le_mul_of_nonneg_left (hrow l) (abs_nonneg _)
    _ = (∑ i, ∑ l, |X i l|) * ∑ l', ∑ j, |Y l' j| := by
        simp [Finset.sum_mul]

theorem esum_pow_mul_le {A B : Matrix (Fin k) (Fin k) ℝ} {M : ℝ} (hM : 1 ≤ M)
    (hA : esum A ≤ M) (hB : esum B ≤ M) (h : ℕ) : esum ((A * B) ^ h * A) ≤ M ^ (2 * h + 1) := by
  induction h with
  | zero => simpa using hA
  | succ h ih =>
    rw [pow_succ', Matrix.mul_assoc]
    have hAB : esum (A * B) ≤ M * M :=
      (esum_mul_le _ _).trans (mul_le_mul hA hB (esum_nonneg _) (by linarith))
    calc esum (A * B * ((A * B) ^ h * A)) ≤ esum (A * B) * esum ((A * B) ^ h * A) :=
          esum_mul_le _ _
      _ ≤ (M * M) * M ^ (2 * h + 1) :=
          mul_le_mul hAB ih (esum_nonneg _) (by positivity)
      _ = M ^ (2 * (h + 1) + 1) := by ring

/-- The error of the family `(A B)^h A` against `(A' B)^h A'` is linear in
`‖A - A'‖`, with a constant independent of `B`. -/
theorem esum_family_sub_le {A A' B : Matrix (Fin k) (Fin k) ℝ} {M : ℝ} (hM : 1 ≤ M)
    (hA : esum A ≤ M) (hA' : esum A' ≤ M) (hB : esum B ≤ M) (h : ℕ) :
    esum ((A * B) ^ h * A - (A' * B) ^ h * A') ≤
      (h + 1) * M ^ (2 * h + 1) * esum (A - A') := by
  induction h with
  | zero =>
    simp only [pow_zero, Nat.cast_zero, zero_add, one_mul, mul_zero, pow_one]
    nlinarith [esum_nonneg (A - A')]
  | succ h ih =>
    have e : (A * B) ^ (h + 1) * A - (A' * B) ^ (h + 1) * A' =
        A * B * ((A * B) ^ h * A - (A' * B) ^ h * A') + (A - A') * B * ((A' * B) ^ h * A') := by
      rw [pow_succ', pow_succ']; noncomm_ring
    rw [e]
    set δ := esum (A - A')
    have hδ : 0 ≤ δ := esum_nonneg _
    have hAB : esum (A * B) ≤ M * M :=
      (esum_mul_le _ _).trans (mul_le_mul hA hB (esum_nonneg _) (by linarith))
    have hDB : esum ((A - A') * B) ≤ δ * M :=
      (esum_mul_le _ _).trans (mul_le_mul_of_nonneg_left hB hδ)
    have h5 := esum_pow_mul_le hM hA' hB h
    have hM0 : 0 ≤ M := by linarith
    have hMp : M ^ (2 * h + 2) ≤ M ^ (2 * h + 3) := pow_le_pow_right₀ hM (by omega)
    calc esum (A * B * ((A * B) ^ h * A - (A' * B) ^ h * A') + (A - A') * B * ((A' * B) ^ h * A'))
        ≤ esum (A * B) * esum ((A * B) ^ h * A - (A' * B) ^ h * A') +
            esum ((A - A') * B) * esum ((A' * B) ^ h * A') :=
          (esum_add_le _ _).trans (add_le_add (esum_mul_le _ _) (esum_mul_le _ _))
      _ ≤ (M * M) * ((h + 1) * M ^ (2 * h + 1) * δ) + (δ * M) * M ^ (2 * h + 1) := by
          gcongr
          · exact esum_nonneg _
          · exact esum_nonneg _
      _ = (h + 1) * M ^ (2 * h + 3) * δ + M ^ (2 * h + 2) * δ := by ring
      _ ≤ (h + 1) * M ^ (2 * h + 3) * δ + M ^ (2 * h + 3) * δ := by gcongr
      _ = ((h + 1 : ℕ) + 1) * M ^ (2 * (h + 1) + 1) * δ := by push_cast; ring

/-! ## A minimal-rank idempotent and its corner (proof Sections 4-5) -/

section Semigroup

variable {Sg : Set (Matrix (Fin k) (Fin k) ℝ)}

/-- A compact matrix semigroup has an idempotent of minimal rank: the
compact semigroup `A Σ A` of a minimal-rank `A` holds an idempotent. -/
theorem exists_minRank_idem (hc : IsCompact Sg) (hne : Sg.Nonempty)
    (hmul : ∀ X ∈ Sg, ∀ Y ∈ Sg, X * Y ∈ Sg) :
    ∃ P ∈ Sg, P * P = P ∧ ∀ X ∈ Sg, P.rank ≤ X.rank := by
  classical
  have hex : ∃ n, ∃ X ∈ Sg, X.rank = n := ⟨_, hne.some, hne.some_mem, rfl⟩
  obtain ⟨A, hA, hAr⟩ := Nat.find_spec hex
  have hmin : ∀ X ∈ Sg, A.rank ≤ X.rank := fun X hX => by
    rw [hAr]; exact Nat.find_min' hex ⟨X, hX, rfl⟩
  set T := (fun X => A * X * A) '' Sg
  have hTc : IsCompact T :=
    hc.image ((continuous_const.mul continuous_id).mul continuous_const)
  have hTne : T.Nonempty := hne.image _
  have hTmul : ∀ x ∈ T, ∀ y ∈ T, x * y ∈ T := by
    rintro _ ⟨X, hX, rfl⟩ _ ⟨Y, hY, rfl⟩
    refine ⟨X * A * A * Y, hmul _ (hmul _ (hmul _ hX _ hA) _ hA) _ hY, ?_⟩
    simp only [Matrix.mul_assoc]
  obtain ⟨P, ⟨X, hX, rfl⟩, hP⟩ := exists_idempotent_in_compact_subsemigroup
    (fun r => continuous_id.mul continuous_const) T hTne hTc hTmul
  refine ⟨A * X * A, hmul _ (hmul _ hA _ hX) _ hA, hP, fun Y hY => ?_⟩
  exact le_trans ((Matrix.rank_mul_le_left _ _).trans (Matrix.rank_mul_le_left _ _)) (hmin Y hY)

/-- The corner of `Σ` at `P`. -/
def corner (Sg : Set (Matrix (Fin k) (Fin k) ℝ)) (P : Matrix (Fin k) (Fin k) ℝ) :
    Set (Matrix (Fin k) (Fin k) ℝ) :=
  {g | g ∈ Sg ∧ P * g = g ∧ g * P = g}

variable {P : Matrix (Fin k) (Fin k) ℝ}

theorem corner_mul (hmul : ∀ X ∈ Sg, ∀ Y ∈ Sg, X * Y ∈ Sg) {g g' : Matrix (Fin k) (Fin k) ℝ}
    (hg : g ∈ corner Sg P) (hg' : g' ∈ corner Sg P) : g * g' ∈ corner Sg P :=
  ⟨hmul _ hg.1 _ hg'.1, by rw [← Matrix.mul_assoc, hg.2.1], by rw [Matrix.mul_assoc, hg'.2.2]⟩

theorem self_mem_corner (hP : P ∈ Sg) (hPP : P * P = P) : P ∈ corner Sg P :=
  ⟨hP, hPP, hPP⟩

theorem isCompact_corner (hc : IsCompact Sg) : IsCompact (corner Sg P) := by
  have : corner Sg P = Sg ∩ ({g | P * g = g} ∩ {g | g * P = g}) := by
    ext g; exact Iff.rfl
  rw [this]
  exact hc.inter_right ((isClosed_eq (continuous_const.mul continuous_id) continuous_id).inter
    (isClosed_eq (continuous_id.mul continuous_const) continuous_id))

/-- An idempotent of the corner equals `P`: its image lies in that of
`P` and has the same (minimal) dimension. -/
theorem idem_eq_of_corner (hmin : ∀ X ∈ Sg, P.rank ≤ X.rank) {e : Matrix (Fin k) (Fin k) ℝ}
    (he : e ∈ corner Sg P) (hee : e * e = e) : e = P := by
  have hle : LinearMap.range e.mulVecLin ≤ LinearMap.range P.mulVecLin := by
    rw [← he.2.1, Matrix.mulVecLin_mul]; exact LinearMap.range_comp_le_range _ _
  have heq : LinearMap.range e.mulVecLin = LinearMap.range P.mulVecLin :=
    Submodule.eq_of_le_of_finrank_le hle (hmin e he.1)
  have hEP : e * P = P := by
    rw [Matrix.ext_iff_mulVec]
    intro v
    have hmem : P *ᵥ v ∈ LinearMap.range e.mulVecLin := by
      rw [heq]; exact ⟨v, rfl⟩
    obtain ⟨y, hy⟩ := hmem
    simp only [Matrix.mulVecLin_apply] at hy
    rw [← Matrix.mulVec_mulVec, ← hy, Matrix.mulVec_mulVec, hee]
  rw [← hEP, he.2.2]

/-- Every element of the corner is invertible in the corner. -/
theorem exists_inv_corner (hc : IsCompact Sg) (hmul : ∀ X ∈ Sg, ∀ Y ∈ Sg, X * Y ∈ Sg)
    (hP : P ∈ Sg) (hPP : P * P = P) (hmin : ∀ X ∈ Sg, P.rank ≤ X.rank)
    {g : Matrix (Fin k) (Fin k) ℝ} (hg : g ∈ corner Sg P) :
    ∃ g' ∈ corner Sg P, g * g' = P ∧ g' * g = P := by
  have hHc := isCompact_corner (P := P) hc
  have hPm := self_mem_corner hP hPP
  obtain ⟨_, ⟨Y, hY, rfl⟩, hYi⟩ := exists_idempotent_in_compact_subsemigroup
    (fun r => continuous_id.mul continuous_const) ((fun Y => g * Y) '' corner Sg P)
    ⟨g * P, P, hPm, rfl⟩ (hHc.image (continuous_const.mul continuous_id)) (by
      rintro _ ⟨X, hX, rfl⟩ _ ⟨X', hX', rfl⟩
      exact ⟨X * g * X', corner_mul hmul (corner_mul hmul hX hg) hX', by
        simp only [Matrix.mul_assoc]⟩)
  obtain ⟨_, ⟨Y', hY', rfl⟩, hY'i⟩ := exists_idempotent_in_compact_subsemigroup
    (fun r => continuous_id.mul continuous_const) ((fun Y => Y * g) '' corner Sg P)
    ⟨P * g, P, hPm, rfl⟩ (hHc.image (continuous_id.mul continuous_const)) (by
      rintro _ ⟨X, hX, rfl⟩ _ ⟨X', hX', rfl⟩
      exact ⟨X * g * X', corner_mul hmul (corner_mul hmul hX hg) hX', by
        simp only [Matrix.mul_assoc]⟩)
  have h1 : g * Y = P := idem_eq_of_corner hmin (corner_mul hmul hg hY) hYi
  have h2 : Y' * g = P := idem_eq_of_corner hmin (corner_mul hmul hY' hg) hY'i
  have h3 : Y' = Y := by
    calc Y' = Y' * P := hY'.2.2.symm
      _ = Y' * g * Y := by rw [Matrix.mul_assoc, h1]
      _ = Y := by rw [h2, hY.2.1]
  exact ⟨Y, hY, h1, by rw [← h3, h2]⟩

end Semigroup

/-! ## The cone of `P` and its extreme rays (proof Section 5) -/

section Cone

variable {P : Matrix (Fin k) (Fin k) ℝ}

/-- The cone `K = {v ≥ 0 : P v = v}`. -/
def InK (P : Matrix (Fin k) (Fin k) ℝ) (v : Fin k → ℝ) : Prop :=
  (∀ i, 0 ≤ v i) ∧ P *ᵥ v = v

/-- The support of a vector. -/
noncomputable def supp (v : Fin k → ℝ) : Finset (Fin k) :=
  Finset.univ.filter fun i => v i ≠ 0

theorem mem_supp {v : Fin k → ℝ} {i : Fin k} : i ∈ supp v ↔ v i ≠ 0 := by
  simp [supp]

/-- A nonzero vector of `K` of minimal support: an extreme ray. -/
def MinS (P : Matrix (Fin k) (Fin k) ℝ) (v : Fin k → ℝ) : Prop :=
  InK P v ∧ v ≠ 0 ∧ ∀ u, InK P u → u ≠ 0 → supp u ⊆ supp v → supp u = supp v

/-- The two matrices `g, g'` of the corner, mutually inverse there. -/
structure Pair (P g g' : Matrix (Fin k) (Fin k) ℝ) : Prop where
  nng : ∀ i j, 0 ≤ g i j
  nng' : ∀ i j, 0 ≤ g' i j
  Pg : P * g = g
  Pg' : P * g' = g'
  gg' : g * g' = P
  g'g : g' * g = P

theorem Pair.symm {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') : Pair P g' g :=
  ⟨hp.nng', hp.nng, hp.Pg', hp.Pg, hp.g'g, hp.gg'⟩

theorem mulVec_nonneg' {X : Matrix (Fin k) (Fin k) ℝ} (hX : ∀ i j, 0 ≤ X i j)
    {v : Fin k → ℝ} (hv : ∀ i, 0 ≤ v i) (i : Fin k) : 0 ≤ (X *ᵥ v) i := by
  simp only [Matrix.mulVec, dotProduct]
  exact Finset.sum_nonneg fun j _ => mul_nonneg (hX i j) (hv j)

theorem InK.map {X : Matrix (Fin k) (Fin k) ℝ} (hX : ∀ i j, 0 ≤ X i j) (hPX : P * X = X)
    {v : Fin k → ℝ} (hv : InK P v) : InK P (X *ᵥ v) :=
  ⟨mulVec_nonneg' hX hv.1, by rw [Matrix.mulVec_mulVec, hPX]⟩

theorem InK.sub {u v : Fin k → ℝ} (hu : InK P u) (hv : InK P v) {l : ℝ}
    (hle : ∀ i, l * v i ≤ u i) : InK P (u - l • v) :=
  ⟨fun i => by simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; linarith [hle i],
    by rw [Matrix.mulVec_sub, Matrix.mulVec_smul, hu.2, hv.2]⟩

/-- The largest multiple of `v` below `u`, and an index where it is
attained. -/
theorem exists_ratio {u v : Fin k → ℝ} (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i) (hv0 : v ≠ 0)
    (hs : supp v ⊆ supp u) :
    ∃ l : ℝ, 0 < l ∧ (∀ i, l * v i ≤ u i) ∧ ∃ i0 ∈ supp v, l * v i0 = u i0 := by
  have hne : (supp v).Nonempty := by
    by_contra h
    apply hv0
    funext i
    by_contra hi
    exact h ⟨i, mem_supp.mpr hi⟩
  obtain ⟨i0, hi0, hmin⟩ := Finset.exists_min_image (supp v) (fun i => u i / v i) hne
  have hv0' : 0 < v i0 := lt_of_le_of_ne (hv i0) (Ne.symm (mem_supp.mp hi0))
  have hu0' : 0 < u i0 := lt_of_le_of_ne (hu i0) (Ne.symm (mem_supp.mp (hs hi0)))
  refine ⟨u i0 / v i0, div_pos hu0' hv0', fun i => ?_, i0, hi0, div_mul_cancel₀ _ hv0'.ne'⟩
  by_cases hi : v i = 0
  · rw [hi, mul_zero]; exact hu i
  · have hvi : 0 < v i := lt_of_le_of_ne (hv i) (Ne.symm hi)
    have := hmin i (mem_supp.mpr hi)
    rwa [le_div_iff₀ hvi] at this

theorem supp_smul {v : Fin k → ℝ} {μ : ℝ} (hμ : μ ≠ 0) : supp (μ • v) = supp v := by
  ext i; simp [mem_supp, hμ]

/-- Two vectors of `K` whose supports sit inside a minimal support are
proportional. -/
theorem MinS.prop {v u : Fin k → ℝ} (hv : MinS P v) (hu : InK P u) (hu0 : u ≠ 0)
    (hs : supp u ⊆ supp v) : ∃ μ : ℝ, 0 < μ ∧ u = μ • v := by
  have hseq := hv.2.2 u hu hu0 hs
  obtain ⟨l, hl, hle, i0, hi0, heq⟩ := exists_ratio hu.1 hv.1.1 hv.2.1 (le_of_eq hseq.symm)
  by_cases hw : u - l • v = 0
  · exact ⟨l, hl, sub_eq_zero.mp hw⟩
  · exfalso
    have hws : supp (u - l • v) ⊆ supp v := by
      intro i hi
      rw [mem_supp] at hi ⊢
      intro hvi
      have hui : u i = 0 := by
        by_contra h
        have : i ∈ supp v := hseq ▸ mem_supp.mpr h
        exact mem_supp.mp this hvi
      apply hi
      simp [hvi, hui]
    have h2 := hv.2.2 _ (InK.sub hu hv.1 hle) hw hws
    have : i0 ∈ supp (u - l • v) := h2 ▸ hi0
    rw [mem_supp] at this
    apply this
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    linarith

theorem Pair.ne_zero {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {v : Fin k → ℝ}
    (hv : InK P v) (hv0 : v ≠ 0) : g *ᵥ v ≠ 0 := by
  intro h0
  apply hv0
  have : g' *ᵥ (g *ᵥ v) = v := by rw [Matrix.mulVec_mulVec, hp.g'g, hv.2]
  rw [← this, h0, Matrix.mulVec_zero]

/-- The corner maps extreme rays to extreme rays. -/
theorem MinS.map {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {v : Fin k → ℝ}
    (hv : MinS P v) : MinS P (g *ᵥ v) := by
  have hgv : InK P (g *ᵥ v) := InK.map hp.nng hp.Pg hv.1
  refine ⟨hgv, hp.ne_zero hv.1 hv.2.1, fun u hu hu0 hs => ?_⟩
  obtain ⟨ε, hε, hle, -⟩ := exists_ratio hgv.1 hu.1 hu0 hs
  have hd := InK.map hp.nng' hp.Pg' (InK.sub hgv hu hle)
  have hd' : g' *ᵥ (g *ᵥ v - ε • u) = v - ε • (g' *ᵥ u) := by
    rw [Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_mulVec, hp.g'g, hv.1.2]
  rw [hd'] at hd
  have hgu : InK P (g' *ᵥ u) := InK.map hp.nng' hp.Pg' hu
  have hgu0 : g' *ᵥ u ≠ 0 := hp.symm.ne_zero hu hu0
  have hs' : supp (g' *ᵥ u) ⊆ supp v := by
    intro i hi
    rw [mem_supp] at hi ⊢
    intro hvi
    have h1 := hd.1 i
    have h2 := hgu.1 i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, hvi] at h1
    apply hi
    nlinarith
  obtain ⟨μ, hμ, hμeq⟩ := hv.prop hgu hgu0 hs'
  have hu' : u = μ • (g *ᵥ v) := by
    calc u = P *ᵥ u := hu.2.symm
      _ = g *ᵥ (g' *ᵥ u) := by rw [Matrix.mulVec_mulVec, hp.gg']
      _ = μ • (g *ᵥ v) := by rw [hμeq, Matrix.mulVec_smul]
  rw [hu', supp_smul hμ.ne']

theorem InK.pow {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {v : Fin k → ℝ}
    (hv : InK P v) (n : ℕ) : InK P (g ^ n *ᵥ v) := by
  induction n with
  | zero => simpa using hv
  | succ n ih =>
    rw [pow_succ', ← Matrix.mulVec_mulVec]
    exact InK.map hp.nng hp.Pg ih

theorem MinS.pow {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {v : Fin k → ℝ}
    (hv : MinS P v) (n : ℕ) : MinS P (g ^ n *ᵥ v) := by
  induction n with
  | zero => simpa using hv
  | succ n ih =>
    rw [pow_succ', ← Matrix.mulVec_mulVec]
    exact ih.map hp

theorem Pair.pow_cancel {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {v : Fin k → ℝ}
    (hv : InK P v) (n : ℕ) : g' ^ n *ᵥ (g ^ n *ᵥ v) = v := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, pow_succ', ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
      Matrix.mulVec_mulVec (g ^ n *ᵥ v) g' g, hp.g'g, (hv.pow hp n).2, ih]

/-- A matrix whose positive powers have bounded entries cannot scale a
nonzero nonnegative vector by more than 1. -/
theorem scale_le_one {X : Matrix (Fin k) (Fin k) ℝ} {C : ℝ}
    (hb : ∀ m, 1 ≤ m → ∀ i j, (X ^ m) i j ≤ C) {v : Fin k → ℝ} (hv : ∀ i, 0 ≤ v i)
    (hv0 : v ≠ 0) {n : ℕ} (hn : 1 ≤ n) {Λ : ℝ} (hΛ : X ^ n *ᵥ v = Λ • v) :
    Λ ≤ 1 := by
  have hpow : ∀ m, X ^ (n * m) *ᵥ v = Λ ^ m • v := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.mul_succ, pow_add, ← Matrix.mulVec_mulVec, hΛ, Matrix.mulVec_smul, ih, smul_smul,
        pow_succ, mul_comm]
  obtain ⟨i, hi⟩ : ∃ i, v i ≠ 0 := by
    by_contra h
    push Not at h
    exact hv0 (funext h)
  have hvi : 0 < v i := lt_of_le_of_ne (hv i) (Ne.symm hi)
  by_contra hgt
  push Not at hgt
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt ((C * ∑ j, v j) / v i) hgt
  have hm1 : 1 ≤ n * (m + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have h1 := congrFun (hpow (m + 1)) i
  have h2 : (X ^ (n * (m + 1)) *ᵥ v) i ≤ C * ∑ j, v j := by
    simp only [Matrix.mulVec, dotProduct]
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_right (hb _ hm1 i j) (hv j)
  rw [h1] at h2
  simp only [Pi.smul_apply, smul_eq_mul] at h2
  have h3 : Λ ^ m ≤ Λ ^ (m + 1) := pow_le_pow_right₀ hgt.le (Nat.le_succ m)
  rw [div_lt_iff₀ hvi] at hm
  nlinarith

/-- The corner fixes every extreme ray after the power `(2^k)!`. -/
theorem MinS.pow_fixed {g g' : Matrix (Fin k) (Fin k) ℝ} (hp : Pair P g g') {C : ℝ}
    (hb : ∀ m, 1 ≤ m → ∀ i j, (g ^ m) i j ≤ C) (hb' : ∀ m, 1 ≤ m → ∀ i j, (g' ^ m) i j ≤ C)
    {v : Fin k → ℝ} (hv : MinS P v) : g ^ (2 ^ k).factorial *ᵥ v = v := by
  -- pigeonhole on the supports of `g^j v`, `j ≤ 2^k`
  have hcard : Fintype.card (Finset (Fin k)) < Fintype.card (Fin (2 ^ k + 1)) := by
    simp [Fintype.card_finset]
  obtain ⟨x, y, hxy, hfxy⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun j : Fin (2 ^ k + 1) => supp (g ^ (j : ℕ) *ᵥ v)) hcard
  -- a period `p ≤ 2^k` up to a positive scalar
  have key : ∀ a b : ℕ, a < b → b ≤ 2 ^ k → supp (g ^ a *ᵥ v) = supp (g ^ b *ᵥ v) →
      ∃ p, 1 ≤ p ∧ p ≤ 2 ^ k ∧ ∃ μ : ℝ, 0 < μ ∧ g ^ p *ᵥ v = μ • v := by
    intro a b hab hb2 hs
    obtain ⟨μ, hμ, hμeq⟩ := (hv.pow hp a).prop (hv.pow hp b).1 (hv.pow hp b).2.1 (le_of_eq hs.symm)
    refine ⟨b - a, by omega, by omega, μ, hμ, ?_⟩
    have e1 : g ^ b *ᵥ v = g ^ a *ᵥ (g ^ (b - a) *ᵥ v) := by
      rw [Matrix.mulVec_mulVec, ← pow_add, Nat.add_sub_cancel' hab.le]
    have e2 := congrArg (fun x => g' ^ a *ᵥ x) hμeq
    rw [e1, hp.pow_cancel ((hv.1).pow hp (b - a)) a, Matrix.mulVec_smul,
      hp.pow_cancel hv.1 a] at e2
    exact e2
  obtain ⟨p, hp1, hp2, μ, hμ, hμeq⟩ : ∃ p, 1 ≤ p ∧ p ≤ 2 ^ k ∧ ∃ μ : ℝ, 0 < μ ∧
      g ^ p *ᵥ v = μ • v := by
    rcases lt_or_gt_of_ne (Fin.val_ne_of_ne hxy) with h | h
    · exact key x y h (Nat.lt_succ_iff.mp y.2) hfxy
    · exact key y x h (Nat.lt_succ_iff.mp x.2) hfxy.symm
  obtain ⟨s, hs⟩ : p ∣ (2 ^ k).factorial := Nat.dvd_factorial (by omega) hp2
  have hpow : ∀ m, g ^ (p * m) *ᵥ v = μ ^ m • v := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.mul_succ, pow_add, ← Matrix.mulVec_mulVec, hμeq, Matrix.mulVec_smul, ih, smul_smul,
        pow_succ, mul_comm]
  have hfac1 : 1 ≤ (2 ^ k).factorial := Nat.one_le_iff_ne_zero.mpr (Nat.factorial_ne_zero _)
  have hΛ : g ^ (2 ^ k).factorial *ᵥ v = μ ^ s • v := by rw [hs, hpow]
  have hΛ0 : 0 < μ ^ s := pow_pos hμ s
  have hle1 := scale_le_one hb hv.1.1 hv.2.1 hfac1 hΛ
  have hinv : g' ^ (2 ^ k).factorial *ᵥ v = (μ ^ s)⁻¹ • v := by
    have := hp.pow_cancel hv.1 (2 ^ k).factorial
    rw [hΛ, Matrix.mulVec_smul] at this
    calc g' ^ (2 ^ k).factorial *ᵥ v
        = (μ ^ s)⁻¹ • (μ ^ s • (g' ^ (2 ^ k).factorial *ᵥ v)) := by
          rw [smul_smul, inv_mul_cancel₀ hΛ0.ne', one_smul]
      _ = (μ ^ s)⁻¹ • v := by rw [this]
  have hle2 := scale_le_one hb' hv.1.1 hv.2.1 hfac1 hinv
  have : μ ^ s = 1 := le_antisymm hle1 (by
    by_contra h
    push Not at h
    have := one_lt_inv_iff₀.mpr ⟨hΛ0, h⟩
    linarith)
  rw [hΛ, this, one_smul]

/-- A matrix fixing every extreme ray fixes the whole cone (strong
induction on the support). -/
theorem InK.fixed {Y : Matrix (Fin k) (Fin k) ℝ} (hY : ∀ v, MinS P v → Y *ᵥ v = v) :
    ∀ v, InK P v → Y *ᵥ v = v := by
  classical
  intro v hv
  induction hn : (supp v).card using Nat.strong_induction_on generalizing v with
  | _ n ih =>
    by_cases hv0 : v = 0
    · rw [hv0, Matrix.mulVec_zero]
    have hex : ∃ n, ∃ u, InK P u ∧ u ≠ 0 ∧ supp u ⊆ supp v ∧ (supp u).card = n :=
      ⟨_, v, hv, hv0, subset_rfl, rfl⟩
    obtain ⟨u, hu, hu0, hus, hucard⟩ := Nat.find_spec hex
    have huMin : MinS P u := ⟨hu, hu0, fun u' hu' hu'0 hs =>
      Finset.eq_of_subset_of_card_le hs (hucard ▸ Nat.find_min' hex
        ⟨u', hu', hu'0, hs.trans hus, rfl⟩)⟩
    obtain ⟨l, hl, hle, i0, hi0, heq⟩ := exists_ratio hv.1 hu.1 hu0 hus
    have hv'K := InK.sub hv hu hle
    have hsub : supp (v - l • u) ⊆ supp v := by
      intro i hi
      rw [mem_supp] at hi ⊢
      intro hvi
      have hui : u i = 0 := by
        by_contra h
        exact mem_supp.mp (hus (mem_supp.mpr h)) hvi
      apply hi
      simp [hvi, hui]
    have hnot : i0 ∉ supp (v - l • u) := by
      rw [mem_supp]
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, ne_eq, not_not]
      linarith
    have hcard : (supp (v - l • u)).card < n := by
      rw [← hn]
      exact Finset.card_lt_card ⟨hsub, fun h => hnot (h (hus hi0))⟩
    have h1 := ih _ hcard (v - l • u) hv'K rfl
    have h2 := hY u huMin
    calc Y *ᵥ v = Y *ᵥ (v - l • u) + l • (Y *ᵥ u) := by
          rw [← Matrix.mulVec_smul, ← Matrix.mulVec_add, sub_add_cancel]
      _ = v := by rw [h1, h2, sub_add_cancel]

/-- A matrix fixing the cone fixes `P`. -/
theorem mul_eq_of_fixed {Y : Matrix (Fin k) (Fin k) ℝ} (hPnn : ∀ i j, 0 ≤ P i j)
    (hPP : P * P = P) (hY : ∀ v, InK P v → Y *ᵥ v = v) : Y * P = P := by
  ext i j
  have hcol : InK P (fun l => P l j) := by
    refine ⟨fun l => hPnn l j, ?_⟩
    funext l
    have := congrFun (congrFun hPP l) j
    simpa [Matrix.mul_apply, Matrix.mulVec, dotProduct] using this
  have := congrFun (hY _ hcol) i
  simpa [Matrix.mul_apply, Matrix.mulVec, dotProduct] using this

end Cone

/-! ## The uniformly heavy family (proof Section 6) -/

section Family

variable (D : List Bool → Matrix (Fin k) (Fin k) ℝ)

theorem family_eq (hmul : ∀ x y, D (x ++ y) = D x * D y) (w β : List Bool) (h : ℕ) :
    D ((List.replicate h (w ++ β)).flatten ++ w) = (D w * D β) ^ h * D w := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [List.replicate_succ, List.flatten_cons, List.append_assoc, hmul, ih, hmul, pow_succ']
    simp only [Matrix.mul_assoc]

theorem corner_pow_eq {P X : Matrix (Fin k) (Fin k) ℝ} (hPP : P * P = P) (h : ℕ) :
    (P * X) ^ h * P = P * (P * X * P) ^ h := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [pow_succ', Matrix.mul_assoc, ih, pow_succ']
    simp only [← Matrix.mul_assoc, hPP]

/-- Sections 4-6 of the proof for an abstract multiplicative family of
nonnegative matrices with bounded entries and entry sums bounded below:
a word `w`, an even exponent `h ≥ 2` and an entry `(i, j)` such that
`D((w β)^h w)_ij ≥ c > 0` for every free block `β`. -/
theorem exists_family (hmul : ∀ x y, D (x ++ y) = D x * D y) {C c0 : ℝ}
    (hbd : ∀ x i j, 0 ≤ D x i j ∧ D x i j ≤ C) (hc0 : 0 < c0)
    (hlow : ∀ x, c0 ≤ ∑ i, ∑ j, D x i j) :
    ∃ (w : List Bool) (h : ℕ) (i j : Fin k) (c : ℝ), 0 < c ∧ 2 ∣ h ∧ h ≠ 0 ∧
      ∀ β, c ≤ D ((List.replicate h (w ++ β)).flatten ++ w) i j := by
  classical
  set Sg := closure (Set.range D)
  have hboxC : IsClosed {X : Matrix (Fin k) (Fin k) ℝ | ∀ i j, 0 ≤ X i j ∧ X i j ≤ C} := by
    simp only [Set.ofPred_forall]
    exact isClosed_iInter fun i => isClosed_iInter fun j =>
      (isClosed_le continuous_const (continuous_id.matrix_elem i j)).inter
        (isClosed_le (continuous_id.matrix_elem i j) continuous_const)
  have hbox : Sg ⊆ {X | ∀ i j, 0 ≤ X i j ∧ X i j ≤ C} :=
    closure_minimal (by rintro _ ⟨x, rfl⟩; exact hbd x) hboxC
  have hlowS : Sg ⊆ {X | c0 ≤ ∑ i, ∑ j, X i j} :=
    closure_minimal (by rintro _ ⟨x, rfl⟩; exact hlow x)
      (isClosed_le continuous_const (continuous_finsetSum _ fun i _ =>
        continuous_finsetSum _ fun j _ => continuous_id.matrix_elem i j))
  have hboxc : IsCompact {X : Matrix (Fin k) (Fin k) ℝ | ∀ i j, 0 ≤ X i j ∧ X i j ≤ C} := by
    have : {X : Matrix (Fin k) (Fin k) ℝ | ∀ i j, 0 ≤ X i j ∧ X i j ≤ C} =
        Set.univ.pi (fun _ : Fin k => Set.univ.pi fun _ : Fin k => Set.Icc (0 : ℝ) C) := by
      ext X
      exact ⟨fun h i _ j _ => h i j, fun h i j => h i (Set.mem_univ _) j (Set.mem_univ _)⟩
    rw [this]
    exact isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_Icc
  have hc : IsCompact Sg := hboxc.of_isClosed_subset isClosed_closure hbox
  have hmulS : ∀ X ∈ Sg, ∀ Y ∈ Sg, X * Y ∈ Sg := fun X hX Y hY =>
    map_mem_closure₂ continuous_mul hX hY (by
      rintro _ ⟨x, rfl⟩ _ ⟨y, rfl⟩; exact ⟨x ++ y, hmul x y⟩)
  have hne : Sg.Nonempty := ⟨D [], subset_closure ⟨[], rfl⟩⟩
  obtain ⟨P, hP, hPP, hmin⟩ := exists_minRank_idem hc hne hmulS
  have hPnn : ∀ i j, 0 ≤ P i j := fun i j => (hbox hP i j).1
  set h0 := (2 ^ k).factorial
  have hh0 : 1 ≤ h0 := Nat.one_le_iff_ne_zero.mpr (Nat.factorial_ne_zero _)
  have hpowS : ∀ g ∈ Sg, ∀ m, 1 ≤ m → g ^ m ∈ Sg := by
    intro g hg m hm
    induction m with
    | zero => omega
    | succ m ih =>
      rcases Nat.eq_zero_or_pos m with h | h
      · rw [h, zero_add, pow_one]; exact hg
      · rw [pow_succ]; exact hmulS _ (ih h) _ hg
  -- the corner is a group of exponent dividing `(2^k)!`
  have hcorner : ∀ g ∈ corner Sg P, g ^ h0 = P := by
    intro g hg
    obtain ⟨g', hg', h1, h2⟩ := exists_inv_corner hc hmulS hP hPP hmin hg
    have hp : Pair P g g' := ⟨fun i j => (hbox hg.1 i j).1, fun i j => (hbox hg'.1 i j).1,
      hg.2.1, hg'.2.1, h1, h2⟩
    have hfix : ∀ v, InK P v → g ^ h0 *ᵥ v = v :=
      InK.fixed fun v hv => hv.pow_fixed hp
        (fun m hm i j => (hbox (hpowS g hg.1 m hm) i j).2)
        (fun m hm i j => (hbox (hpowS g' hg'.1 m hm) i j).2)
    have hfixP := mul_eq_of_fixed hPnn hPP hfix
    have hgP : g ^ h0 * P = g ^ h0 := by
      obtain ⟨m, hm⟩ : ∃ m, h0 = m + 1 := ⟨h0 - 1, by omega⟩
      rw [hm, pow_succ, Matrix.mul_assoc, hg.2.2]
    rw [← hgP, hfixP]
  -- a positive entry of `P`
  obtain ⟨i, j, hij⟩ : ∃ i j, 0 < P i j := by
    by_contra hcon
    push Not at hcon
    have h1 := hlowS hP
    simp only [Set.mem_ofPred_eq] at h1
    have h2 : ∑ i, ∑ j, P i j ≤ 0 :=
      Finset.sum_nonpos fun i _ => Finset.sum_nonpos fun j _ => hcon i j
    linarith
  set h := 2 * h0
  set M := max 1 (k * k * C)
  have hM : 1 ≤ M := le_max_left _ _
  have hMS : ∀ X ∈ Sg, esum X ≤ M := fun X hX =>
    (esum_le_of_abs_le fun a b => by
      rw [abs_of_nonneg (hbox hX a b).1]; exact (hbox hX a b).2).trans (le_max_right _ _)
  set K := ((h : ℝ) + 1) * M ^ (2 * h + 1)
  have hK : 0 ≤ K := by positivity
  set η := P i j / (2 * (K * (k * k) + 1))
  have hη : 0 < η := by positivity
  -- a word with `D_w` close to `P`
  obtain ⟨w, hw⟩ : ∃ w, ∀ a b, |D w a b - P a b| < η := by
    have hopen : IsOpen {X : Matrix (Fin k) (Fin k) ℝ | ∀ a b, |X a b - P a b| < η} := by
      simp only [Set.ofPred_forall]
      exact isOpen_iInter_of_finite fun a => isOpen_iInter_of_finite fun b =>
        isOpen_lt (((continuous_id.matrix_elem a b).sub continuous_const).abs) continuous_const
    have hmemP : P ∈ {X : Matrix (Fin k) (Fin k) ℝ | ∀ a b, |X a b - P a b| < η} := by
      intro a b; simpa using hη
    obtain ⟨_, hX, ⟨w, rfl⟩⟩ := mem_closure_iff.mp hP _ hopen hmemP
    exact ⟨w, hX⟩
  refine ⟨w, h, i, j, P i j / 2, by positivity, dvd_mul_right 2 h0, by positivity, fun β => ?_⟩
  rw [family_eq D hmul]
  have hDβ : D β ∈ Sg := subset_closure ⟨β, rfl⟩
  have hDw : D w ∈ Sg := subset_closure ⟨w, rfl⟩
  have hπ : (P * D β) ^ h * P = P := by
    rw [corner_pow_eq hPP]
    have hg : P * D β * P ∈ corner Sg P :=
      ⟨hmulS _ (hmulS _ hP _ hDβ) _ hP, by simp only [← Matrix.mul_assoc, hPP],
        by simp only [Matrix.mul_assoc, hPP]⟩
    rw [show h = h0 * 2 by ring, pow_mul, hcorner _ hg, sq, hPP, hPP]
  have herr := esum_family_sub_le hM (hMS _ hDw) (hMS _ hP) (hMS _ hDβ) h
  rw [hπ] at herr
  have hδ : esum (D w - P) ≤ k * k * η :=
    esum_le_of_abs_le fun a b => by rw [Matrix.sub_apply]; exact (hw a b).le
  have habs := abs_le_esum ((D w * D β) ^ h * D w - P) i j
  rw [Matrix.sub_apply] at habs
  have hlt : K * (k * k * η) < P i j / 2 := by
    have e : K * (k * k * η) = P i j * (K * (k * k)) / (2 * (K * (k * k) + 1)) := by
      simp only [η]; field_simp
    rw [e, div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  have hfin : |((D w * D β) ^ h * D w) i j - P i j| < P i j / 2 := by
    calc |((D w * D β) ^ h * D w) i j - P i j| ≤ esum ((D w * D β) ^ h * D w - P) := habs
      _ ≤ K * esum (D w - P) := herr
      _ ≤ K * (k * k * η) := mul_le_mul_of_nonneg_left hδ hK
      _ < P i j / 2 := hlt
  have := (abs_lt.mp hfin).1
  linarith

end Family

end Collatz.L1202
