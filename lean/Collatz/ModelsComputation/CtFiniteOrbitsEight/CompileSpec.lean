import Collatz.ModelsComputation.CtFiniteOrbitsEight.CompileStep

/-!
# The class-transposition compiler

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits`, no claim surface: the compiler of Section 11
of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators`, for any
number `K` of counters.

`compile R k` lists the letters of the rows of `R` followed by the
`m = k - |R|` bridge pieces `τ_{(2j)(2m), (2j + 1)(2m)}`, whose union is the
parity bridge `2x ↔ 2x + 1`. `compile_spec`: for rows satisfying `RowsOK` and
`|R| < k`, the list is a valid instance of length `k`, and it has only finite
orbits exactly when every component of the counter graph is finite.

The proof follows the page. Contracting bridge pairs, a generator step keeps
the payload `⌊y / 2⌋` or performs a `RowMove`. On payload zero every move stays
at zero, so the orbit lies in `{0, 1}`. On a nonzero payload `p₀` every orbit
point `y` has a nonzero payload whose decoded configuration lies in the
counter component of the decoded `p₀`, with `⌊y / 2⌋ · E(c₀) = p₀ · E(c)`
for `E = ctPow` (the residual label is preserved); the payload is determined by
the configuration, so a finite component bounds the orbit
(`onlyFiniteOrbits_compile`). Conversely the residual-one points `2 E(c)` carry
the whole counter graph: each edge is a row letter followed or preceded by a
bridge piece (`allComponentsFinite_of_compile`). Distinct translation vectors
give distinct multipliers, and the clock counter makes every multiplier differ
from one, which separates the letters (`distinctMaps_compile`).
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

variable {K : ℕ}

/-- The compiler: the letters of the rows, followed by `k - |R|` bridge
pieces. -/
def compile {K : ℕ} (R : List (Row K)) (k : ℕ) : List Letter :=
  R.map rowLetter ++ (List.range (k - R.length)).map (bridgeLetter (k - R.length))

lemma rowLetter_mem_compile {R : List (Row K)} {ρ : Row K} (hρ : ρ ∈ R) (k : ℕ) :
    rowLetter ρ ∈ compile R k :=
  List.mem_append_left _ (List.mem_map_of_mem hρ)

lemma bridgeLetter_mem_compile (R : List (Row K)) {k j : ℕ} (hj : j < k - R.length) :
    bridgeLetter (k - R.length) j ∈ compile R k :=
  List.mem_append_right _ (List.mem_map_of_mem (List.mem_range.mpr hj))

lemma mem_compile {R : List (Row K)} {k : ℕ} {l : Letter} (hl : l ∈ compile R k) :
    (∃ ρ ∈ R, l = rowLetter ρ) ∨ ∃ j < k - R.length, l = bridgeLetter (k - R.length) j := by
  simp only [compile, List.mem_append, List.mem_map, List.mem_range] at hl
  rcases hl with ⟨ρ, hρ, rfl⟩ | ⟨j, hj, rfl⟩
  · exact Or.inl ⟨ρ, hρ, rfl⟩
  · exact Or.inr ⟨j, hj, rfl⟩

/-- A generator step keeps the payload or performs a row move, forward or
backward. -/
lemma payload_step {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) {k : ℕ} {l : Letter}
    (hl : l ∈ compile R k) (x : ℤ) :
    apply1 l x / 2 = x / 2 ∨ ∃ ρ ∈ R, RowMove ρ (x / 2) (apply1 l x / 2) ∨
      RowMove ρ (apply1 l x / 2) (x / 2) := by
  rcases mem_compile hl with ⟨ρ, hρ, rfl⟩ | ⟨j, hj, rfl⟩
  · rcases rowLetter_step (hS ρ hρ) x with h | ⟨p, q, hx, hz, hm⟩ | ⟨p, q, hx, hz, hm⟩
    · exact Or.inl (by rw [h])
    · refine Or.inr ⟨ρ, hρ, Or.inl ?_⟩
      rwa [hz, hx, show 2 * p / 2 = p by omega, show (2 * q + 1) / 2 = q by omega]
    · refine Or.inr ⟨ρ, hρ, Or.inr ?_⟩
      rwa [hz, hx, show 2 * p / 2 = p by omega, show (2 * q + 1) / 2 = q by omega]
  · exact Or.inl (bridgeLetter_payload hj x)

/-! ### Finite components give finite orbits -/

/-- An orbit with payload zero stays in `{0, 1}`. -/
lemma orbit_subset_of_payload_zero {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) (k : ℕ)
    {x : ℤ} (h0 : x / 2 = 0) : orbit (compile R k) x ⊆ Set.Icc 0 1 := by
  intro y hy
  have hy0 : y / 2 = 0 := by
    induction hy with
    | refl => exact h0
    | tail _ hst ih =>
      obtain ⟨l, hl, rfl⟩ := hst
      rcases payload_step hS hl _ with h | ⟨ρ, _, h | h⟩
      · rw [h]; exact ih
      · exact h.eq_zero_iff.mp ih
      · exact h.eq_zero_iff.mpr ih
  simp only [Set.mem_Icc]
  omega

/-- Along an orbit with nonzero payload `p₀`, the payload stays nonzero, its
configuration stays in the component of the configuration `c₀` of `p₀`, and
the residual label is kept: `⌊y / 2⌋ · E(c₀) = p₀ · E(c)`. -/
lemma orbit_invariant {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) (k : ℕ) {x : ℤ}
    (h0 : x / 2 ≠ 0) {y : ℤ} (hy : y ∈ orbit (compile R k) x) :
    y / 2 ≠ 0 ∧ Relation.ReflTransGen (Linked R) (decode K (x / 2)) (decode K (y / 2)) ∧
      y / 2 * (ctPow (decode K (x / 2)) : ℤ) = x / 2 * (ctPow (decode K (y / 2)) : ℤ) := by
  induction hy with
  | refl => exact ⟨h0, Relation.ReflTransGen.refl, by ring⟩
  | @tail b _ _ hst ih =>
    obtain ⟨l, hl, rfl⟩ := hst
    obtain ⟨hne, hlink, heq⟩ := ih
    rcases payload_step hS hl _ with h | ⟨ρ, hρ, h | h⟩
    · rw [h]; exact ⟨hne, hlink, heq⟩
    · -- a forward move
      have hf := h.fires (hS ρ hρ) hne
      have hD : (rowDen ρ : ℤ) ≠ 0 := by exact_mod_cast (rowDen_pos ρ).ne'
      have hE : (ctPow (decode K (apply1 l b / 2)) : ℤ) * rowDen ρ
          = ctPow (decode K (b / 2)) * rowNum ρ := by exact_mod_cast hf.ctPow_mul
      refine ⟨fun hz => hne (h.eq_zero_iff.mpr hz),
        hlink.tail (Or.inl ⟨ρ, hρ, hf⟩), mul_right_cancel₀ hD ?_⟩
      linear_combination (-(ctPow (decode K (x / 2)) : ℤ)) * h.2 + (rowNum ρ : ℤ) * heq -
        (x / 2) * hE
    · -- a backward move
      have hz : apply1 l b / 2 ≠ 0 := fun hz => hne (h.eq_zero_iff.mp hz)
      have hf := h.fires (hS ρ hρ) hz
      have hN : (rowNum ρ : ℤ) ≠ 0 := by exact_mod_cast (rowNum_pos ρ).ne'
      have hE : (ctPow (decode K (b / 2)) : ℤ) * rowDen ρ
          = ctPow (decode K (apply1 l b / 2)) * rowNum ρ := by exact_mod_cast hf.ctPow_mul
      refine ⟨hz, hlink.tail (Or.inr ⟨ρ, hρ, hf⟩), mul_right_cancel₀ hN ?_⟩
      linear_combination (ctPow (decode K (x / 2)) : ℤ) * h.2 + (rowDen ρ : ℤ) * heq +
        (x / 2) * hE

/-- Finite counter components give finite orbits. -/
theorem onlyFiniteOrbits_compile {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) (k : ℕ)
    (hfin : AllComponentsFinite R) : OnlyFiniteOrbits (compile R k) := by
  intro x
  by_cases h0 : x / 2 = 0
  · exact (Set.finite_Icc 0 1).subset (orbit_subset_of_payload_zero hS k h0)
  · set c₀ := decode K (x / 2)
    have hE₀ : (ctPow c₀ : ℤ) ≠ 0 := by exact_mod_cast (ctPow_pos c₀).ne'
    -- each configuration determines the payload, hence at most two orbit points
    have hpiece : ∀ c : Fin K → ℕ, {y : ℤ | y / 2 * (ctPow c₀ : ℤ) = x / 2 * ctPow c}.Finite :=
      fun c => by
        refine (Set.finite_Icc (2 * (x / 2 * ctPow c / ctPow c₀))
          (2 * (x / 2 * ctPow c / ctPow c₀) + 1)).subset fun y hy => ?_
        have h1 : y / 2 = x / 2 * ctPow c / ctPow c₀ :=
          Int.eq_ediv_of_mul_eq_right hE₀ (by rw [mul_comm]; exact hy)
        simp only [Set.mem_Icc]
        omega
    refine ((hfin c₀).biUnion fun c _ => hpiece c).subset fun y hy => ?_
    obtain ⟨-, hlink, heq⟩ := orbit_invariant hS k h0 hy
    exact Set.mem_biUnion (x := decode K (y / 2)) hlink heq

/-! ### Finite orbits give finite components -/

/-- The residual-one points `2 E(c)` carry the counter graph. -/
lemma mem_orbit_of_component {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) {k : ℕ}
    (hk : R.length < k) {c₀ c : Fin K → ℕ} (hc : c ∈ component R c₀) :
    2 * (ctPow c : ℤ) ∈ orbit (compile R k) (2 * ctPow c₀) := by
  have hm : 0 < k - R.length := by omega
  induction hc with
  | refl => exact Relation.ReflTransGen.refl
  | @tail c c' _ hlink ih =>
    rcases hlink with ⟨ρ, hρ, hf⟩ | ⟨ρ, hρ, hf⟩
    · -- the row letter, then a bridge piece
      have h1 := ((rowMove_ctPow hf).apply (hS ρ hρ)).1
      obtain ⟨j, hj, _, h2⟩ := exists_bridgeLetter hm (ctPow c')
      exact (ih.tail ⟨_, rowLetter_mem_compile hρ k, h1⟩).tail
        ⟨_, bridgeLetter_mem_compile R hj, h2⟩
    · -- a bridge piece, then the row letter backward
      have h1 := ((rowMove_ctPow hf).apply (hS ρ hρ)).2
      obtain ⟨j, hj, h2, _⟩ := exists_bridgeLetter hm (ctPow c)
      exact (ih.tail ⟨_, bridgeLetter_mem_compile R hj, h2⟩).tail
        ⟨_, rowLetter_mem_compile hρ k, h1⟩

/-- Finite orbits give finite counter components. -/
theorem allComponentsFinite_of_compile {R : List (Row K)} (hS : ∀ ρ ∈ R, ρ.Sound) {k : ℕ}
    (hk : R.length < k) (hfin : OnlyFiniteOrbits (compile R k)) : AllComponentsFinite R := by
  intro c₀
  have hinj : Set.InjOn (fun c : Fin K → ℕ => 2 * (ctPow c : ℤ))
      ((fun c : Fin K → ℕ => 2 * (ctPow c : ℤ)) ⁻¹' orbit (compile R k) (2 * ctPow c₀)) :=
    fun c _ c' _ h => ctPow_injective (by simpa using h)
  exact ((hfin _).preimage hinj).subset fun c hc => mem_orbit_of_component hS hk hc

/-! ### Validity and distinctness -/

/-- Rows with distinct translation vectors have distinct letters: their
multipliers differ. -/
lemma rowLetter_ne {ρ σ : Row K} (hρ : ρ.Sound) (hσ : σ.Sound) (hδ : ρ.delta ≠ σ.delta) :
    apply1 (rowLetter ρ) ≠ apply1 (rowLetter σ) := by
  intro h
  obtain ⟨p, q, hp, hm⟩ := exists_rowMove hρ
  have h1 := (hm.apply hρ).1
  rw [h] at h1
  -- the even point `2p` must move forward under `σ` as well
  have hm' : RowMove σ p q := by
    rcases rowLetter_step hσ (2 * p) with h2 | ⟨p', q', hx, hz, hm'⟩ | ⟨p', q', hx, _, _⟩
    · omega
    · rwa [show p = p' by omega, show q = q' by omega]
    · omega
  have h2 : (rowNum ρ : ℤ) * rowDen σ = rowNum σ * rowDen ρ := by
    refine mul_left_cancel₀ hp.ne' ?_
    linear_combination (rowDen σ : ℤ) * hm.2 - (rowDen ρ : ℤ) * hm'.2
  have h3 : rowNum ρ * rowDen σ = rowNum σ * rowDen ρ := by exact_mod_cast h2
  rw [rowNum, rowDen, rowNum, rowDen, ← ctPow_add, ← ctPow_add] at h3
  refine hδ (funext fun i => ?_)
  have h4 := congrFun (ctPow_injective h3) i
  simp only [Pi.add_apply] at h4
  omega

/-- A row letter differs from every bridge piece: by the clock counter its
multiplier is not one. -/
lemma rowLetter_ne_bridgeLetter {ρ : Row K} (hρ : ρ.Sound) {i : Fin K} (hi : ρ.delta i = 1)
    {m j : ℕ} (hj : j < m) : apply1 (rowLetter ρ) ≠ apply1 (bridgeLetter m j) := by
  intro h
  obtain ⟨p, q, hp, hm⟩ := exists_rowMove hρ
  have h1 := (hm.apply hρ).1
  rw [h] at h1
  have hpq : q = p := by
    rcases bridgeLetter_step hj (2 * p) with h2 | ⟨_, h2⟩ | ⟨h3, _⟩ <;> omega
  rw [hpq] at hm
  have h2 : (rowNum ρ : ℤ) = rowDen ρ := mul_left_cancel₀ hp.ne' hm.2
  have h3 : rowNum ρ = rowDen ρ := by exact_mod_cast h2
  have h4 := congrFun (ctPow_injective h3) i
  simp only [hi] at h4
  omega

/-- Distinct bridge pieces differ at `2j`. -/
lemma bridgeLetter_ne {m j j' : ℕ} (hj : j < m) (hne : j ≠ j') :
    apply1 (bridgeLetter m j) ≠ apply1 (bridgeLetter m j') := by
  intro h
  have h1 : apply1 (bridgeLetter m j) (2 * j) = 2 * j + 1 := by
    have h1 := apply1_add_mul₁ (bridgeLetter_valid hj) 0
    simp only [bridgeLetter, mul_zero, add_zero] at h1
    push_cast at h1
    exact h1
  have hmod : 2 * (j : ℤ) % (2 * m) = 2 * j := Int.emod_eq_of_lt (by omega) (by omega)
  have h2 : apply1 (bridgeLetter m j') (2 * j) = 2 * j := by
    refine apply1_of_not_supp ?_
    simp only [Letter.Supp, bridgeLetter, InClass]
    push_cast
    rw [hmod]
    omega
  rw [h, h2] at h1
  omega

lemma distinctMaps_compile {R : List (Row K)} (hR : RowsOK R) (k : ℕ) :
    DistinctMaps (compile R k) := by
  obtain ⟨hS, hδ, i, hi⟩ := hR
  unfold DistinctMaps compile
  refine List.pairwise_append.mpr ⟨?_, ?_, ?_⟩
  · exact List.pairwise_map.mpr (hδ.imp_of_mem fun hρ hσ hne => rowLetter_ne (hS _ hρ) (hS _ hσ) hne)
  · exact List.pairwise_map.mpr (List.pairwise_lt_range.imp_of_mem fun hj _ hlt =>
      bridgeLetter_ne (List.mem_range.mp hj) hlt.ne)
  · intro a ha b hb
    obtain ⟨ρ, hρ, rfl⟩ := List.mem_map.mp ha
    obtain ⟨j, hj, rfl⟩ := List.mem_map.mp hb
    exact rowLetter_ne_bridgeLetter (hS ρ hρ) (hi ρ hρ) (List.mem_range.mp hj)

lemma validInstance_compile {R : List (Row K)} (hR : RowsOK R) {k : ℕ} (hk : R.length < k) :
    ValidInstance k (compile R k) := by
  refine ⟨?_, fun l hl => ?_, distinctMaps_compile hR k⟩
  · simp only [compile, List.length_append, List.length_map, List.length_range]
    omega
  · rcases mem_compile hl with ⟨ρ, hρ, rfl⟩ | ⟨j, hj, rfl⟩
    · exact rowLetter_valid (hR.1 ρ hρ)
    · exact bridgeLetter_valid hj

/-- The compiler of Section 11: for rows satisfying `RowsOK` and `|R| < k`,
`compile R k` is `k` distinct canonical class transpositions, with only finite
orbits exactly when every component of the counter graph is finite. -/
theorem compile_spec {K : ℕ} {R : List (Row K)} (hR : RowsOK R) {k : ℕ} (hk : R.length < k) :
    ValidInstance k (compile R k) ∧ (OnlyFiniteOrbits (compile R k) ↔ AllComponentsFinite R) :=
  ⟨validInstance_compile hR hk,
    ⟨allComponentsFinite_of_compile hR.1 hk, onlyFiniteOrbits_compile hR.1 k⟩⟩

end Collatz.CtFiniteOrbits
