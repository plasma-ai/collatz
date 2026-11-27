/-
Collatz/G1Tower/L3184_PrimitiveQuotientWidth/Proof.lean -- proof of claim
L3184.

Wiki claim: wiki/theory/g1_tower/L3184_primitive_quotient_width (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Norm calculus: the unit-ball inequalities give `D p = ‖(a_j · p)_j‖`
  (`norm_eq`), so `D` is continuous with compact sublevel sets
  (`norm_continuous`, `sublevel_compact`); `width_attained`,
  `width_isGreatest`, `width_scale`, `width_pos` give the maximum `b_Y`,
  the bound `|ell(π p)| ≤ b_Y D(p)` and `b_Y > 0`.
* Rational optimization: a rational linear system has dense rational
  solutions (`rat_solution_dense`, through a `ℚ`-basis of the span of the
  coordinates). At a real minimizer of `D` on a rational affine space the
  active constraints form a rational system on which the minimum value is
  rigid (`rat_min`), so a rational point near the minimizer is a
  minimizer: `rat_lift` (quotient norm) and `eta_min` (`ell = 1`).
* Clearing: `exists_clear` multiplies a rational vector into the full
  lattice; `lift_clear` is the lift conjunct.
* Upper bound: `gain_le`, from `2^{v_2(m)} odd(g) ≤ |m|` for `g ∣ m`
  (`pow_mul_oddPart_le`).
* Dyadic approximation: `dyadic` rounds `2^j` times the rational
  optimizer of `ell = 1`, divides by the gcd (a power of two), and
  clears an optimal lift of the primitive direction
  (`gain_primitive`, `two_pow_padicValInt`).
* `claim` composes these; the least-upper-bound conjunct uses
  `exists_dyadic_gt` on the dyadic family.
-/
import Collatz.G1Tower.L3184_PrimitiveQuotientWidth.Statement

namespace Collatz.L3184

/-! The unit ball, the norm formula and compactness -/

theorem dot_smul {n : ℕ} (a : Fin n → ℚ) (c : ℝ) (p : Fin n → ℝ) :
    dot a (c • p) = c * dot a p := by
  unfold dot
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Pi.smul_apply, smul_eq_mul]
  ring

theorem dot_add {n : ℕ} (a : Fin n → ℚ) (p q : Fin n → ℝ) :
    dot a (p + q) = dot a p + dot a q := by
  unfold dot
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Pi.add_apply]
  ring

theorem norm_nonneg' {n : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) (p : Fin n → ℝ) :
    0 ≤ D p := by
  obtain ⟨_, h2, h3⟩ := hD
  have h0 : D 0 = 0 := by simpa using h2 0 0
  have hneg : D (-p) = D p := by simpa using h2 (-1) p
  have := h3 p (-p)
  simp only [add_neg_cancel, h0, hneg] at this
  linarith

/-- The linear map `p ↦ (a_j · p)_j`. -/
noncomputable def fmap {n m : ℕ} (a : Fin m → Fin n → ℚ) : (Fin n → ℝ) →ₗ[ℝ] (Fin m → ℝ) :=
  Matrix.mulVecLin (Matrix.of fun j i => (a j i : ℝ))

theorem fmap_apply {n m : ℕ} (a : Fin m → Fin n → ℚ) (p : Fin n → ℝ) (j : Fin m) :
    fmap a p j = dot (a j) p := by
  simp [fmap, Matrix.mulVec, dotProduct, dot]

theorem norm_eq {n m : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {a : Fin m → Fin n → ℚ}
    (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1) (p : Fin n → ℝ) :
    D p = ‖fmap a p‖ := by
  obtain ⟨h1, h2, h3⟩ := hD
  have hD0 := norm_nonneg' ⟨h1, h2, h3⟩ p
  have hN0 : 0 ≤ ‖fmap a p‖ := norm_nonneg _
  have hle : ∀ c : ℝ, 0 < c → c * ‖fmap a p‖ ≤ 1 → c * D p ≤ 1 := by
    intro c hc hcN
    have : D (c • p) ≤ 1 := by
      rw [hb]
      intro j
      rw [dot_smul, abs_mul, abs_of_pos hc]
      refine le_trans ?_ hcN
      gcongr
      rw [← fmap_apply]
      exact norm_le_pi_norm (fmap a p) j
    rw [h2, abs_of_pos hc] at this
    exact this
  apply le_antisymm
  · by_contra hlt
    rw [not_le] at hlt
    set s := (‖fmap a p‖ + D p) / 2 with hs
    have hs0 : 0 < s := by rw [hs]; linarith
    have := hle s⁻¹ (inv_pos.2 hs0) (by
      rw [inv_mul_le_iff₀ hs0]; linarith)
    rw [inv_mul_le_iff₀ hs0] at this
    linarith
  · rcases hD0.eq_or_lt with h0 | hpos
    · have : p = 0 := h1 p h0.symm
      subst this
      simp [h0]
    · have h1' : D ((D p)⁻¹ • p) ≤ 1 := by
        rw [h2, abs_of_pos (inv_pos.2 hpos), inv_mul_cancel₀ hpos.ne']
      rw [hb] at h1'
      rw [pi_norm_le_iff_of_nonneg hpos.le]
      intro j
      have := h1' j
      rw [dot_smul, abs_mul, abs_of_pos (inv_pos.2 hpos), inv_mul_le_iff₀ hpos, mul_one] at this
      rw [Real.norm_eq_abs, fmap_apply]
      exact this

theorem fmap_injective {n m : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {a : Fin m → Fin n → ℚ}
    (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1) : Function.Injective (fmap a) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro p hp
  have := norm_eq hD hb p
  rw [hp, norm_zero] at this
  exact hD.1 p this

theorem norm_continuous {n m : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {a : Fin m → Fin n → ℚ}
    (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1) : Continuous D := by
  have : D = fun p => ‖fmap a p‖ := funext (norm_eq hD hb)
  rw [this]
  exact (LinearMap.continuous_of_finiteDimensional _).norm

theorem sublevel_compact {n m : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D)
    {a : Fin m → Fin n → ℚ} (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1) (c : ℝ) :
    IsCompact {p | D p ≤ c} := by
  have hemb := LinearMap.isClosedEmbedding_of_injective (𝕜 := ℝ) (f := fmap a)
    (LinearMap.ker_eq_bot.2 (fmap_injective hD hb))
  have : {p | D p ≤ c} = fmap a ⁻¹' Metric.closedBall 0 c := by
    ext p; simp [norm_eq hD hb p]
  rw [this]
  exact hemb.isCompact_preimage (isCompact_closedBall _ _)

/-! Rational points of a rational affine space are dense -/

theorem rat_solution_dense {N : ℕ} {ι : Type} [Fintype ι] (A : ι → Fin N → ℚ) (c : ι → ℚ)
    (x : Fin N → ℝ) (hx : ∀ l, ∑ i, (A l i : ℝ) * x i = c l)
    (V : Set (Fin N → ℝ)) (hV : IsOpen V) (hxV : x ∈ V) :
    ∃ y : Fin N → ℚ, (∀ l, ∑ i, A l i * y i = c l) ∧ (fun i => (y i : ℝ)) ∈ V := by
  -- the rational span of the coordinates of `x` and of `1`
  set S : Submodule ℚ ℝ := Submodule.span ℚ (insert 1 (Set.range x)) with hS
  have : FiniteDimensional ℚ S :=
    FiniteDimensional.span_of_finite ℚ ((Set.finite_range x).insert 1)
  set b := Module.finBasis ℚ S with hb
  have hxS : ∀ i, x i ∈ S := fun i =>
    Submodule.subset_span (Set.mem_insert_of_mem _ (Set.mem_range_self i))
  have h1S : (1 : ℝ) ∈ S := Submodule.subset_span (Set.mem_insert _ _)
  set cx : Fin N → Fin (Module.finrank ℚ S) → ℚ := fun i k => b.repr ⟨x i, hxS i⟩ k with hcx
  set c1 : Fin (Module.finrank ℚ S) → ℚ := fun k => b.repr ⟨1, h1S⟩ k with hc1
  have hxi : ∀ i, x i = ∑ k, (cx i k : ℝ) * (b k : ℝ) := by
    intro i
    calc x i = ((⟨x i, hxS i⟩ : S) : ℝ) := rfl
      _ = ((∑ k, b.repr ⟨x i, hxS i⟩ k • b k : S) : ℝ) := by rw [b.sum_repr]
      _ = _ := by simp only [hcx, Submodule.coe_sum, Submodule.coe_smul, Rat.smul_def]
  have h1i : (1 : ℝ) = ∑ k, (c1 k : ℝ) * (b k : ℝ) := by
    calc (1 : ℝ) = ((⟨1, h1S⟩ : S) : ℝ) := rfl
      _ = ((∑ k, b.repr ⟨1, h1S⟩ k • b k : S) : ℝ) := by rw [b.sum_repr]
      _ = _ := by simp only [hc1, Submodule.coe_sum, Submodule.coe_smul, Rat.smul_def]
  -- rational relations between the coefficient vectors
  have hrel : ∀ l k, ∑ i, A l i * cx i k = c l * c1 k := by
    intro l k
    have hv : (∑ i, A l i • (⟨x i, hxS i⟩ : S)) - c l • (⟨1, h1S⟩ : S) = 0 := by
      apply Subtype.ext
      simp only [Submodule.coe_sub, Submodule.coe_sum, Submodule.coe_smul, Rat.smul_def,
        ZeroMemClass.coe_zero]
      rw [sub_eq_zero]
      rw [← hx l]
      simp
    have := congrArg (fun v : S => b.repr v k) hv
    simp only [map_sub, map_sum, map_smul, Finsupp.coe_sub, Finsupp.coe_finsetSum,
      Finsupp.coe_smul, Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
      map_zero, Finsupp.coe_zero, Pi.zero_apply] at this
    simpa [hcx, hc1] using sub_eq_zero.1 this
  -- the real map `r ↦ (∑_k r_k cx i k)/(∑_k r_k c1 k)`
  set den : (Fin (Module.finrank ℚ S) → ℝ) → ℝ := fun r => ∑ k, r k * (c1 k : ℝ) with hden
  set G : (Fin (Module.finrank ℚ S) → ℝ) → (Fin N → ℝ) :=
    fun r i => (∑ k, r k * (cx i k : ℝ)) / den r with hG
  set r0 : Fin (Module.finrank ℚ S) → ℝ := fun k => (b k : ℝ) with hr0
  have hden0 : den r0 = 1 := by
    simp only [hden, hr0]
    rw [h1i]
    exact Finset.sum_congr rfl fun k _ => by ring
  have hG0 : G r0 = x := by
    funext i
    show (∑ k, r0 k * (cx i k : ℝ)) / den r0 = x i
    rw [hden0, div_one, hxi i]
    exact Finset.sum_congr rfl fun k _ => by simp only [hr0]; ring
  have hdenc : Continuous den := by
    simp only [hden]; fun_prop
  set W := {r | den r ≠ 0} with hW
  have hWo : IsOpen W := isOpen_ne_fun hdenc continuous_const
  have hGc : ContinuousOn G W := by
    refine continuousOn_pi.2 fun i => ?_
    refine ContinuousOn.div (by fun_prop) hdenc.continuousOn fun r hr => hr
  have hopen : IsOpen (W ∩ G ⁻¹' V) := hGc.isOpen_inter_preimage hWo hV
  have hne : (W ∩ G ⁻¹' V).Nonempty := ⟨r0, by simp [hW, hden0], by simpa [hG0] using hxV⟩
  have hdense : DenseRange (Pi.map fun _ : Fin (Module.finrank ℚ S) => ((↑) : ℚ → ℝ)) :=
    DenseRange.piMap fun _ => Rat.denseRange_cast
  obtain ⟨r, hr⟩ := hdense.exists_mem_open hopen hne
  have hrW : den (Pi.map (fun _ : Fin (Module.finrank ℚ S) => ((↑) : ℚ → ℝ)) r) ≠ 0 := hr.1
  have hrV : G (Pi.map (fun _ : Fin (Module.finrank ℚ S) => ((↑) : ℚ → ℝ)) r) ∈ V := hr.2
  set dq : ℚ := ∑ k, r k * c1 k with hdq
  have hdq0 : dq ≠ 0 := by
    intro h
    apply hrW
    simp only [hden, Pi.map_apply]
    rw [← Rat.cast_zero, ← h, hdq]
    push_cast
    rfl
  refine ⟨fun i => (∑ k, r k * cx i k) / dq, ?_, ?_⟩
  · intro l
    rw [show ∑ i, A l i * ((∑ k, r k * cx i k) / dq) =
        (∑ i, ∑ k, r k * (A l i * cx i k)) / dq by
      rw [Finset.sum_div]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← mul_div_assoc, Finset.mul_sum]
      congr 1
      exact Finset.sum_congr rfl fun k _ => by ring]
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum, hrel]
    rw [div_eq_iff hdq0, hdq, Finset.mul_sum]
    exact Finset.sum_congr rfl fun k _ => by ring
  · have : (fun i => (((∑ k, r k * cx i k) / dq : ℚ) : ℝ)) =
        G (Pi.map (fun _ : Fin (Module.finrank ℚ S) => ((↑) : ℚ → ℝ)) r) := by
      funext i
      simp only [hG, hden, Pi.map_apply, hdq]
      push_cast
      rfl
    rw [this]
    exact hrV


/-! Minimizers of the rational polyhedral norm on rational affine spaces -/

theorem dot_sub {n : ℕ} (a : Fin n → ℚ) (p q : Fin n → ℝ) :
    dot a (p - q) = dot a p - dot a q := by
  unfold dot
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Pi.sub_apply]
  ring

theorem dot_continuous {n : ℕ} (a : Fin n → ℚ) : Continuous (dot a) := by
  unfold dot
  fun_prop

theorem dot_zero {n : ℕ} (a : Fin n → ℚ) : dot a 0 = 0 := by
  simp [dot]

/-- A row `(α, β)` of the system in the variables `(t, p)`. -/
def sysRow {n : ℕ} (α : ℚ) (β : Fin n → ℚ) : Fin (n + 1) → ℚ :=
  Fin.cons α β

theorem sum_sysRow {n : ℕ} (α : ℚ) (β : Fin n → ℚ) (y : Fin (n + 1) → ℝ) :
    ∑ i, ((sysRow α β i : ℚ) : ℝ) * y i = α * y 0 + dot β (Fin.tail y) := by
  simp [sysRow, Fin.sum_univ_succ, dot, Fin.tail]

theorem sum_sysRow_rat {n : ℕ} (α : ℚ) (β : Fin n → ℚ) (y : Fin (n + 1) → ℚ) :
    ∑ i, sysRow α β i * y i = α * y 0 + ∑ i, β i * y i.succ := by
  simp [sysRow, Fin.sum_univ_succ]

theorem exists_min {n m : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {a : Fin m → Fin n → ℚ}
    (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1) {s : ℕ}
    (R : Fin s → Fin n → ℚ) (r : Fin s → ℚ) (hfeas : ∃ p : Fin n → ℝ, ∀ l, dot (R l) p = r l) :
    ∃ p : Fin n → ℝ, (∀ l, dot (R l) p = r l) ∧
      ∀ p' : Fin n → ℝ, (∀ l, dot (R l) p' = r l) → D p ≤ D p' := by
  obtain ⟨p0, hp0⟩ := hfeas
  have hclosed : IsClosed {p : Fin n → ℝ | ∀ l, dot (R l) p = r l} := by
    have : {p : Fin n → ℝ | ∀ l, dot (R l) p = r l} = ⋂ l, {p | dot (R l) p = r l} := by
      ext p; simp
    rw [this]
    exact isClosed_iInter fun l => isClosed_eq (dot_continuous _) continuous_const
  have hK : IsCompact ({p | D p ≤ D p0} ∩ {p : Fin n → ℝ | ∀ l, dot (R l) p = r l}) :=
    (sublevel_compact hD hb _).inter_right hclosed
  obtain ⟨p, ⟨hpD, hpF⟩, hpmin⟩ :=
    hK.exists_isMinOn ⟨p0, le_refl (D p0), hp0⟩ (norm_continuous hD hb).continuousOn
  refine ⟨p, hpF, fun p' hp' => ?_⟩
  by_cases h : D p' ≤ D p0
  · exact hpmin ⟨h, hp'⟩
  · exact le_trans hpD (not_le.1 h).le

open Filter Topology in
theorem rat_min {n m s : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {a : Fin m → Fin n → ℚ}
    (hb : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1)
    (R : Fin s → Fin n → ℚ) (r : Fin s → ℚ) (hfeas : ∃ p : Fin n → ℝ, ∀ l, dot (R l) p = r l) :
    ∃ q : Fin n → ℚ, (∀ l, dot (R l) (fun i => (q i : ℝ)) = r l) ∧
      ∀ p : Fin n → ℝ, (∀ l, dot (R l) p = r l) → D (fun i => (q i : ℝ)) ≤ D p := by
  classical
  obtain ⟨ps, hpsF, hpsmin⟩ := exists_min hD hb R r hfeas
  set t := D ps with ht
  rcases (norm_nonneg' hD ps).eq_or_lt with h0 | tpos
  · have hps0 : ps = 0 := hD.1 ps h0.symm
    have hz : (fun i : Fin n => (((0 : Fin n → ℚ) i : ℚ) : ℝ)) = 0 := by
      funext i; simp
    refine ⟨0, fun l => ?_, fun p hp => ?_⟩
    · rw [hz, ← hps0]; exact hpsF l
    · rw [hz, ← hps0]; exact hpsmin p hp
  have hle : ∀ j, |dot (a j) ps| ≤ t := by
    intro j
    rw [ht, norm_eq hD hb ps, ← fmap_apply, ← Real.norm_eq_abs]
    exact norm_le_pi_norm (fmap a ps) j
  set sg : Fin m → ℚ := fun j => if (0 : ℝ) ≤ dot (a j) ps then 1 else -1 with hsg
  have hsgabs : ∀ j, |((sg j : ℚ) : ℝ)| = 1 := by
    intro j; simp only [hsg]; split_ifs <;> simp
  have htight : ∀ j, |dot (a j) ps| = t → dot (a j) ps = ((sg j : ℚ) : ℝ) * t := by
    intro j hj
    simp only [hsg]
    split_ifs with hnn
    · rw [abs_of_nonneg hnn] at hj; simp [hj]
    · rw [abs_of_neg (not_le.1 hnn)] at hj; push_cast; linarith
  set A : Fin s ⊕ Fin m → Fin (n + 1) → ℚ := Sum.elim (fun l => sysRow 0 (R l))
    (fun j => if |dot (a j) ps| = t then sysRow (-(sg j)) (a j) else 0) with hA
  set c : Fin s ⊕ Fin m → ℚ := Sum.elim r (fun _ => 0) with hc
  have hsys : ∀ y : Fin (n + 1) → ℝ, (∀ l, ∑ i, (A l i : ℝ) * y i = c l) ↔
      (∀ l, dot (R l) (Fin.tail y) = r l) ∧
      ∀ j, |dot (a j) ps| = t → dot (a j) (Fin.tail y) = ((sg j : ℚ) : ℝ) * y 0 := by
    intro y
    rw [Sum.forall]
    simp only [hA, hc, Sum.elim_inl, Sum.elim_inr, sum_sysRow]
    refine and_congr (by simp) (forall_congr' fun j => ?_)
    by_cases hj : |dot (a j) ps| = t
    · simp only [hj, ite_true, sum_sysRow]
      push_cast
      constructor
      · intro h _; linarith
      · intro h; linarith [h trivial]
    · simp [hj]
  have rigid : ∀ y : Fin (n + 1) → ℝ, (∀ l, ∑ i, (A l i : ℝ) * y i = c l) → y 0 = t := by
    intro y hy
    obtain ⟨hyR, hyT⟩ := (hsys y).1 hy
    set p' := Fin.tail y with hp'
    set t' := y 0 with ht'
    set pe : ℝ → Fin n → ℝ := fun e => (1 - e) • ps + e • p' with hpe
    set te : ℝ → ℝ := fun e => (1 - e) * t + e * t' with hte
    have hdot : ∀ (v : Fin n → ℚ) e, dot v (pe e) = (1 - e) * dot v ps + e * dot v p' := by
      intro v e; simp only [hpe]; rw [dot_add, dot_smul, dot_smul]
    have hF : ∀ e, ∀ l, dot (R l) (pe e) = r l := by
      intro e l; rw [hdot, hpsF l, hyR l]; ring
    have hev : ∀ᶠ e in 𝓝 (0 : ℝ), D (pe e) ≤ te e := by
      have h1 : ∀ᶠ e in 𝓝 (0 : ℝ), 0 < te e := by
        have hcont : Continuous te := by simp only [hte]; fun_prop
        have h0' : 0 < te 0 := by simp [hte]; exact tpos
        exact hcont.continuousAt.eventually (lt_mem_nhds h0')
      have h2 : ∀ᶠ e in 𝓝 (0 : ℝ), ∀ j, |dot (a j) ps| ≠ t → |dot (a j) (pe e)| < te e := by
        rw [Filter.eventually_all]
        intro j
        by_cases hj : |dot (a j) ps| = t
        · exact Filter.Eventually.of_forall fun e h => absurd hj h
        · have hcont : Continuous fun e => te e - |dot (a j) (pe e)| := by
            simp only [hte, hdot]; fun_prop
          have h0' : 0 < te 0 - |dot (a j) (pe 0)| := by
            simp only [hte, hdot]
            have := lt_of_le_of_ne (hle j) hj
            simp only [sub_zero, one_mul, zero_mul, add_zero]
            linarith
          filter_upwards [hcont.continuousAt.eventually (lt_mem_nhds h0')] with e he _
          linarith
      filter_upwards [h1, h2] with e he1 he2
      rw [norm_eq hD hb, pi_norm_le_iff_of_nonneg he1.le]
      intro j
      rw [Real.norm_eq_abs, fmap_apply]
      by_cases hj : |dot (a j) ps| = t
      · have : dot (a j) (pe e) = ((sg j : ℚ) : ℝ) * te e := by
          rw [hdot, htight j hj, hyT j hj]; simp only [hte]; ring
        rw [this, abs_mul, hsgabs, one_mul, abs_of_pos he1]
      · exact (he2 j hj).le
    obtain ⟨e1, he1, he1'⟩ : ∃ e : ℝ, 0 < e ∧ D (pe e) ≤ te e := by
      obtain ⟨e, h1, h2⟩ := ((hev.filter_mono (nhdsWithin_le_nhds (s := Set.Ioi (0 : ℝ)))).and
        (self_mem_nhdsWithin (s := Set.Ioi (0 : ℝ)))).exists
      exact ⟨e, h2, h1⟩
    obtain ⟨e2, he2, he2'⟩ : ∃ e : ℝ, e < 0 ∧ D (pe e) ≤ te e := by
      obtain ⟨e, h1, h2⟩ := ((hev.filter_mono (nhdsWithin_le_nhds (s := Set.Iio (0 : ℝ)))).and
        (self_mem_nhdsWithin (s := Set.Iio (0 : ℝ)))).exists
      exact ⟨e, h2, h1⟩
    have g1 := hpsmin _ (hF e1)
    have g2 := hpsmin _ (hF e2)
    simp only [hte] at he1' he2'
    have k1 : t ≤ t' := by nlinarith
    have k2 : t' ≤ t := by nlinarith
    exact le_antisymm k2 k1
  have hxsol : ∀ l, ∑ i, (A l i : ℝ) * (Fin.cons t ps : Fin (n + 1) → ℝ) i = c l := by
    intro l
    apply (hsys _).2
    refine ⟨?_, ?_⟩
    · intro l; simpa using hpsF l
    · intro j hj; simpa using htight j hj
  set V : Set (Fin (n + 1) → ℝ) :=
    {y | ∀ j, |dot (a j) ps| ≠ t → |dot (a j) (Fin.tail y)| < y 0} with hV
  have hVopen : IsOpen V := by
    have : V = ⋂ j, {y : Fin (n + 1) → ℝ | |dot (a j) ps| ≠ t → |dot (a j) (Fin.tail y)| < y 0} := by
      ext y; simp [hV]
    rw [this]
    refine isOpen_iInter_of_finite fun j => ?_
    by_cases hj : |dot (a j) ps| = t
    · simp [hj]
    · simp only [hj, ne_eq, not_false_eq_true, forall_const]
      refine isOpen_lt ?_ (continuous_apply 0)
      exact ((dot_continuous _).comp (continuous_pi fun i => continuous_apply i.succ)).abs
  have hxV : (Fin.cons t ps : Fin (n + 1) → ℝ) ∈ V := by
    intro j hj
    simpa using lt_of_le_of_ne (hle j) hj
  obtain ⟨y, hyA, hyV⟩ := rat_solution_dense A c _ hxsol V hVopen hxV
  have hyreal : ∀ l, ∑ i, (A l i : ℝ) * (y i : ℝ) = c l := by
    intro l
    have := congrArg (Rat.cast : ℚ → ℝ) (hyA l)
    push_cast at this
    exact this
  have hy0 : (y 0 : ℝ) = t := rigid _ hyreal
  obtain ⟨hqR, hqT⟩ := (hsys _).1 hyreal
  have hqD : D (fun i => (y i.succ : ℝ)) ≤ t := by
    rw [norm_eq hD hb, pi_norm_le_iff_of_nonneg tpos.le]
    intro j
    rw [Real.norm_eq_abs, fmap_apply]
    by_cases hj : |dot (a j) ps| = t
    · have := hqT j hj
      have h' : dot (a j) (fun i => (y i.succ : ℝ)) = ((sg j : ℚ) : ℝ) * t := by
        rw [← hy0]; exact this
      rw [h', abs_mul, hsgabs, one_mul, abs_of_pos tpos]
    · have := hyV j hj
      simp only [Fin.tail] at this
      rw [hy0] at this
      exact this.le
  exact ⟨fun i => y i.succ, hqR, fun p hp => le_trans hqD (hpsmin p hp)⟩

/-! The setting: hypotheses on the norm and the projection -/

/-- The standing hypotheses on `M` and `D`, with the unit-ball inequalities
`a`. -/
structure Setup {n m : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (D : (Fin n → ℝ) → ℝ)
    (a : Fin m → Fin n → ℚ) : Prop where
  surj : ∀ z : Fin 2 → ℝ, ∃ p, proj M p = z
  norm : IsNormFn D
  ball : ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1

theorem proj_smul {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (c : ℝ) (p : Fin n → ℝ) :
    proj M (c • p) = c • proj M p := by
  funext i
  simp [proj, dot_smul]

theorem proj_add {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (p q : Fin n → ℝ) :
    proj M (p + q) = proj M p + proj M q := by
  funext i
  simp [proj, dot_add]

theorem proj_zero {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) : proj M 0 = 0 := by
  funext i
  simp [proj, dot_zero]

theorem proj_neg {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (p : Fin n → ℝ) :
    proj M (-p) = -proj M p := by
  have := proj_smul M (-1) p
  simpa using this

theorem proj_cast {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (q : Fin n → ℚ) :
    proj M (fun i => (q i : ℝ)) = fun i => ((∑ k, M i k * q k : ℚ) : ℝ) := by
  funext i
  simp [proj, dot]

theorem ell_proj {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (Y : ℤ) (p : Fin n → ℝ) :
    ell Y (proj M p) = dot (fun k => (Y : ℚ) * M 0 k + M 1 k) p := by
  simp only [ell, proj, dot]
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  push_cast
  ring

theorem ell_smul {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (Y : ℤ) (c : ℝ) (p : Fin n → ℝ) :
    ell Y (proj M (c • p)) = c * ell Y (proj M p) := by
  rw [ell_proj, ell_proj, dot_smul]

theorem norm_zero' {n : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) : D 0 = 0 := by
  simpa using hD.2.1 0 0

theorem norm_neg' {n : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) (p : Fin n → ℝ) :
    D (-p) = D p := by
  simpa using hD.2.1 (-1) p

theorem norm_pos' {n : ℕ} {D : (Fin n → ℝ) → ℝ} (hD : IsNormFn D) {p : Fin n → ℝ}
    (hp : p ≠ 0) : 0 < D p :=
  lt_of_le_of_ne (norm_nonneg' hD p) fun h => hp (hD.1 p h.symm)

/-! The width `b_Y` -/

theorem width_attained {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) :
    ∃ p, D p ≤ 1 ∧ ∀ p', D p' ≤ 1 → |ell Y (proj M p')| ≤ |ell Y (proj M p)| := by
  have hK := sublevel_compact h.norm h.ball 1
  have hcont : Continuous fun p => |ell Y (proj M p)| := by
    simp only [ell_proj]
    exact (dot_continuous _).abs
  obtain ⟨p, hp, hmax⟩ := hK.exists_isMaxOn ⟨0, by simp [norm_zero' h.norm]⟩ hcont.continuousOn
  exact ⟨p, hp, fun p' hp' => hmax hp'⟩

theorem width_isGreatest {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) :
    IsGreatest {t | ∃ p, D p ≤ 1 ∧ t = |ell Y (proj M p)|} (widthBY D M Y) := by
  obtain ⟨p, hp, hmax⟩ := width_attained h Y
  have hG : IsGreatest {t | ∃ p, D p ≤ 1 ∧ t = |ell Y (proj M p)|} |ell Y (proj M p)| := by
    refine ⟨⟨p, hp, rfl⟩, ?_⟩
    rintro t ⟨p', hp', rfl⟩
    exact hmax p' hp'
  have : widthBY D M Y = |ell Y (proj M p)| := hG.csSup_eq
  rw [this]
  exact hG

theorem width_scale {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) (p : Fin n → ℝ) :
    |ell Y (proj M p)| ≤ widthBY D M Y * D p := by
  by_cases hp : p = 0
  · subst hp
    simp [proj_zero, ell, norm_zero' h.norm]
  have hpos := norm_pos' h.norm hp
  have h1 : D ((D p)⁻¹ • p) ≤ 1 := by
    rw [h.norm.2.1, abs_of_pos (inv_pos.2 hpos), inv_mul_cancel₀ hpos.ne']
  have h2 := (width_isGreatest h Y).2 ⟨_, h1, rfl⟩
  rw [ell_smul, abs_mul, abs_of_pos (inv_pos.2 hpos), inv_mul_le_iff₀ hpos] at h2
  linarith

theorem width_pos {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) : 0 < widthBY D M Y := by
  obtain ⟨p, hp⟩ := h.surj ![0, 1]
  have hne : p ≠ 0 := by
    rintro rfl
    have := congrFun hp 1
    simp [proj_zero] at this
  have hDp := norm_pos' h.norm hne
  have h1 := width_scale h Y p
  have : ell Y (proj M p) = 1 := by simp [ell, hp]
  rw [this, abs_one] at h1
  by_contra hneg
  rw [not_lt] at hneg
  nlinarith

/-! Rational optimizers and clearing denominators -/

theorem eta_min {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) :
    ∃ q : Fin n → ℚ, ell Y (proj M (fun i => (q i : ℝ))) = 1 ∧
      D (fun i => (q i : ℝ)) = 1 / widthBY D M Y := by
  have hbpos := width_pos h Y
  obtain ⟨pm, hpm, hbY⟩ := (width_isGreatest h Y).1
  obtain ⟨p1, hp1D, hp1⟩ : ∃ p1, D p1 ≤ 1 ∧ ell Y (proj M p1) = widthBY D M Y := by
    by_cases hs : 0 ≤ ell Y (proj M pm)
    · exact ⟨pm, hpm, by rw [hbY, abs_of_nonneg hs]⟩
    · refine ⟨-pm, by rw [norm_neg' h.norm]; exact hpm, ?_⟩
      rw [proj_neg, hbY, abs_of_neg (not_le.1 hs)]
      simp only [ell, Pi.neg_apply]
      ring
  obtain ⟨p0, hp0⟩ := h.surj ![0, 1]
  have hfeas : ∃ p : Fin n → ℝ, ∀ l : Fin 1,
      dot ((fun _ => fun k => (Y : ℚ) * M 0 k + M 1 k) l) p = (((fun _ => (1 : ℚ)) l : ℚ) : ℝ) := by
    refine ⟨p0, fun l => ?_⟩
    rw [← ell_proj]
    simp [ell, hp0]
  obtain ⟨q, hq1, hqmin⟩ := rat_min h.norm h.ball _ _ hfeas
  have hq : ell Y (proj M (fun i => (q i : ℝ))) = 1 := by
    rw [ell_proj]
    simpa using hq1 0
  refine ⟨q, hq, le_antisymm ?_ ?_⟩
  · have hp2 : ∀ l : Fin 1, dot ((fun _ => fun k => (Y : ℚ) * M 0 k + M 1 k) l)
        ((widthBY D M Y)⁻¹ • p1) = (((fun _ => (1 : ℚ)) l : ℚ) : ℝ) := by
      intro l
      rw [← ell_proj, ell_smul, hp1]
      simp [hbpos.ne']
    have := hqmin _ hp2
    rw [h.norm.2.1, abs_of_pos (inv_pos.2 hbpos)] at this
    calc D (fun i => (q i : ℝ)) ≤ (widthBY D M Y)⁻¹ * D p1 := this
      _ ≤ (widthBY D M Y)⁻¹ * 1 := by gcongr
      _ = 1 / widthBY D M Y := by rw [mul_one, one_div]
  · have := width_scale h Y (fun i => (q i : ℝ))
    rw [hq, abs_one] at this
    rw [div_le_iff₀ hbpos]
    linarith

theorem rat_lift {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (z : Fin 2 → ℚ) :
    ∃ q : Fin n → ℚ, proj M (fun i => (q i : ℝ)) = (fun i => (z i : ℝ)) ∧
      ∀ p, proj M p = (fun i => (z i : ℝ)) → D (fun i => (q i : ℝ)) ≤ D p := by
  obtain ⟨p0, hp0⟩ := h.surj fun i => (z i : ℝ)
  obtain ⟨q, hq, hqmin⟩ := rat_min h.norm h.ball (fun i : Fin 2 => M i) z
    ⟨p0, fun l => congrFun hp0 l⟩
  exact ⟨q, funext hq, fun p hp => hqmin p fun l => congrFun hp l⟩

theorem quotNorm_eq {n : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    (z : Fin 2 → ℝ) (q : Fin n → ℝ) (hq : proj M q = z) (hmin : ∀ p, proj M p = z → D q ≤ D p) :
    quotNorm D M z = D q := by
  have : IsLeast {t | ∃ p, proj M p = z ∧ t = D p} (D q) :=
    ⟨⟨q, hq, rfl⟩, by rintro t ⟨p, hp, rfl⟩; exact hmin p hp⟩
  exact this.csInf_eq

theorem exists_clear {n : ℕ} {L : Submodule ℤ (Fin n → ℚ)}
    (hL : Submodule.span ℚ (L : Set (Fin n → ℚ)) = ⊤) (q : Fin n → ℚ) :
    ∃ k : ℕ, 0 < k ∧ k • q ∈ L := by
  let S : Submodule ℚ (Fin n → ℚ) :=
    { carrier := {q | ∃ k : ℕ, 0 < k ∧ k • q ∈ L}
      add_mem' := by
        rintro x y ⟨k1, hk1, hx⟩ ⟨k2, hk2, hy⟩
        refine ⟨k1 * k2, Nat.mul_pos hk1 hk2, ?_⟩
        have : (k1 * k2) • (x + y) = k2 • (k1 • x) + k1 • (k2 • y) := by
          ext i
          simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, nsmul_eq_mul, Pi.mul_apply,
            Pi.natCast_apply]
          push_cast
          ring
        rw [this]
        exact L.add_mem (nsmul_mem hx k2) (nsmul_mem hy k1)
      zero_mem' := ⟨1, one_pos, by simp⟩
      smul_mem' := by
        rintro r x ⟨k, hk, hx⟩
        refine ⟨k * r.den, Nat.mul_pos hk r.den_pos, ?_⟩
        have : (k * r.den) • (r • x) = r.num • (k • x) := by
          ext i
          simp only [Pi.smul_apply, smul_eq_mul, nsmul_eq_mul, zsmul_eq_mul, Pi.mul_apply,
            Pi.natCast_apply, Pi.intCast_apply]
          push_cast
          have hr : r * r.den = r.num := Rat.mul_den_eq_num r
          linear_combination (k * x i) * hr
        rw [this]
        exact L.smul_mem _ hx }
  have hS : (⊤ : Submodule ℚ (Fin n → ℚ)) ≤ S := by
    rw [← hL]
    exact Submodule.span_le.2 fun x hx => ⟨1, one_pos, by simpa using hx⟩
  exact hS (Submodule.mem_top (x := q))

/-! Two-adic bookkeeping and the upper bound -/

theorem pow_mul_oddPart (g : ℕ) : 2 ^ padicValNat 2 g * oddPart g = g := by
  unfold oddPart
  exact Nat.mul_div_cancel' pow_padicValNat_dvd

theorem coprime_oddPart {g : ℕ} (hg : g ≠ 0) : Nat.Coprime 2 (oddPart g) := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_two]
  rintro ⟨c, hc⟩
  have h1 : 2 ^ (padicValNat 2 g + 1) ∣ g := by
    have h0 := pow_mul_oddPart g
    rw [hc] at h0
    exact ⟨c, h0.symm.trans (by ring)⟩
  exact pow_succ_padicValNat_not_dvd hg h1

theorem oddPart_pos {g : ℕ} (hg : g ≠ 0) : 0 < oddPart g := by
  rcases Nat.eq_zero_or_pos (oddPart g) with h0 | h0
  · have := pow_mul_oddPart g
    rw [h0, mul_zero] at this
    exact absurd this.symm hg
  · exact h0

theorem pow_mul_oddPart_le {m : ℤ} (hm : m ≠ 0) {g : ℕ} (hg : (g : ℤ) ∣ m) :
    2 ^ padicValInt 2 m * oddPart g ≤ m.natAbs := by
  have hm' : m.natAbs ≠ 0 := Int.natAbs_ne_zero.2 hm
  have hgd : g ∣ m.natAbs := Int.natCast_dvd.1 hg
  have hg0 : g ≠ 0 := by
    rintro rfl
    exact hm' (zero_dvd_iff.1 hgd)
  have hv : padicValInt 2 m = padicValNat 2 m.natAbs := rfl
  rw [hv]
  have h1 : oddPart g ∣ oddPart m.natAbs := by
    have h2 : oddPart g ∣ 2 ^ padicValNat 2 m.natAbs * oddPart m.natAbs := by
      have hodd : oddPart g ∣ g := ⟨2 ^ padicValNat 2 g, by
        rw [mul_comm]; exact (pow_mul_oddPart g).symm⟩
      have := hodd.trans hgd
      rwa [← pow_mul_oddPart m.natAbs] at this
    exact ((coprime_oddPart hg0).symm.pow_right (padicValNat 2 m.natAbs)).dvd_of_dvd_mul_left h2
  have h3 : oddPart g ≤ oddPart m.natAbs := Nat.le_of_dvd (oddPart_pos hm') h1
  calc 2 ^ padicValNat 2 m.natAbs * oddPart g
      ≤ 2 ^ padicValNat 2 m.natAbs * oddPart m.natAbs := Nat.mul_le_mul_left _ h3
    _ = m.natAbs := pow_mul_oddPart _

theorem gain_le {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} (h : Setup M D a) (Y : ℤ) (P : Fin n → ℝ) (z : Fin 2 → ℤ)
    (hz : proj M P = fun i => (z i : ℝ)) (hm : Y * z 0 + z 1 ≠ 0) :
    gain D Y P z ≤ widthBY D M Y := by
  have hP : P ≠ 0 := by
    rintro rfl
    have h0 := congrFun hz 0
    have h1 := congrFun hz 1
    simp only [proj_zero, Pi.zero_apply] at h0 h1
    have h0' : z 0 = 0 := by exact_mod_cast h0.symm
    have h1' : z 1 = 0 := by exact_mod_cast h1.symm
    exact hm (by rw [h0', h1']; simp)
  have hDP := norm_pos' h.norm hP
  have hell : ell Y (proj M P) = ((Y * z 0 + z 1 : ℤ) : ℝ) := by
    simp [ell, hz]
  have h1 := width_scale h Y P
  rw [hell] at h1
  have hg : ((Int.gcd (z 0) (z 1) : ℕ) : ℤ) ∣ Y * z 0 + z 1 :=
    dvd_add (dvd_mul_of_dvd_right (Int.gcd_dvd_left _ _) _) (Int.gcd_dvd_right _ _)
  have h2 := pow_mul_oddPart_le hm hg
  have h3 : (2 : ℝ) ^ padicValInt 2 (Y * z 0 + z 1) * oddPart (Int.gcd (z 0) (z 1)) ≤
      |((Y * z 0 + z 1 : ℤ) : ℝ)| := by
    rw [← Int.cast_abs, ← Int.natCast_natAbs]
    exact_mod_cast h2
  unfold gain
  rw [div_le_iff₀ hDP]
  exact h3.trans h1

theorem two_pow_padicValInt {e : ℤ} {j : ℕ} (he : 0 < e) (hd : e ∣ 2 ^ j) :
    (2 : ℝ) ^ padicValInt 2 e = e := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have h1 : e.natAbs ∣ 2 ^ j := by
    have := Int.natAbs_dvd_natAbs.2 hd
    simpa [Int.natAbs_pow] using this
  obtain ⟨s, -, hs⟩ := (Nat.dvd_prime_pow Nat.prime_two).1 h1
  have hv : padicValInt 2 e = s := by
    show padicValNat 2 e.natAbs = s
    rw [hs, padicValNat.prime_pow]
  rw [hv]
  have : (e : ℤ) = ((2 ^ s : ℕ) : ℤ) := by
    rw [← hs]; exact (Int.natAbs_of_nonneg he.le).symm
  rw [this]
  push_cast
  norm_cast

theorem gain_primitive {n : ℕ} (D : (Fin n → ℝ) → ℝ) (Y : ℤ) (P : Fin n → ℝ) (w : Fin 2 → ℤ)
    (k : ℕ) (hk : 0 < k) (hw : Int.gcd (w 0) (w 1) = 1) (he : Y * w 0 + w 1 ≠ 0)
    (hpow : (2 : ℝ) ^ padicValInt 2 (Y * w 0 + w 1) = ((Y * w 0 + w 1 : ℤ) : ℝ)) :
    gain D Y P (fun i => (k : ℤ) * w i) = (k : ℝ) * ((Y * w 0 + w 1 : ℤ) : ℝ) / D P := by
  unfold gain
  have h1 : Y * ((k : ℤ) * w 0) + (k : ℤ) * w 1 = (k : ℤ) * (Y * w 0 + w 1) := by ring
  have h2 : Int.gcd ((k : ℤ) * w 0) ((k : ℤ) * w 1) = k := by
    rw [Int.gcd_mul_left, hw]; simp
  have hk' : ((k : ℤ)) ≠ 0 := by exact_mod_cast hk.ne'
  simp only [h1, h2]
  rw [padicValInt.mul hk' he, padicValInt.of_nat, pow_add]
  congr 1
  rw [hpow]
  have h3 : (2 : ℝ) ^ padicValNat 2 k * (oddPart k : ℝ) = k := by
    exact_mod_cast pow_mul_oddPart k
  push_cast at h3 ⊢
  linear_combination ((Y : ℝ) * w 0 + w 1) * h3

theorem lift_clear {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} {L : Submodule ℤ (Fin n → ℚ)} (h : Setup M D a)
    (hL : Submodule.span ℚ (L : Set (Fin n → ℚ)) = ⊤) (z : Fin 2 → ℚ) :
    ∃ q : Fin n → ℚ, proj M (fun i => (q i : ℝ)) = (fun i => (z i : ℝ)) ∧
      (∀ p, proj M p = (fun i => (z i : ℝ)) → D (fun i => (q i : ℝ)) ≤ D p) ∧
      D (fun i => (q i : ℝ)) = quotNorm D M (fun i => (z i : ℝ)) ∧
      ∃ k : ℕ, 0 < k ∧ ∃ P ∈ lattice L,
        proj M P = (fun i => (k : ℝ) * z i) ∧
        D P / k = quotNorm D M (fun i => (z i : ℝ)) := by
  obtain ⟨q, hq, hmin⟩ := rat_lift h z
  have hqn := quotNorm_eq (D := D) _ _ hq hmin
  obtain ⟨k, hk, hkq⟩ := exists_clear hL q
  have hP : (fun i => (((k • q) i : ℚ) : ℝ)) = (k : ℝ) • (fun i => (q i : ℝ)) := by
    funext i; simp [nsmul_eq_mul]
  refine ⟨q, hq, hmin, hqn.symm, k, hk, fun i => (((k • q) i : ℚ) : ℝ), ⟨k • q, hkq, rfl⟩, ?_, ?_⟩
  · rw [hP, proj_smul, hq]
    funext i; simp
  · rw [hP, h.norm.2.1, hqn]
    have : (0 : ℝ) < k := by exact_mod_cast hk
    rw [abs_of_pos this]
    field_simp

/-! The dyadic approximation -/

theorem dyadic {n m : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    {a : Fin m → Fin n → ℚ} {L : Submodule ℤ (Fin n → ℚ)} (h : Setup M D a)
    (hL : Submodule.span ℚ (L : Set (Fin n → ℚ)) = ⊤) (Y : ℤ) (j : ℕ) :
    ∃ z : Fin 2 → ℤ, Int.gcd (z 0) (z 1) = 1 ∧ Y * z 0 + z 1 ≠ 0 ∧
      ∃ k : ℕ, 0 < k ∧ ∃ P ∈ lattice L,
        proj M P = (fun i => (k : ℝ) * z i) ∧
        D P / k = quotNorm D M (fun i => (z i : ℝ)) ∧
        1 / (1 / widthBY D M Y + (2 : ℝ) ^ (-(j : ℤ) - 1) * quotNorm D M ![1, -(Y : ℝ)]) ≤
          gain D Y P (fun i => (k : ℤ) * z i) := by
  have hbpos := width_pos h Y
  -- the rational optimizer of `ell = 1`
  obtain ⟨qs, hqs1, hqsD⟩ := eta_min h Y
  set zs : Fin 2 → ℚ := fun i => ∑ k, M i k * qs k with hzs
  have hps : proj M (fun i => (qs i : ℝ)) = fun i => (zs i : ℝ) := proj_cast M qs
  have hzs1 : (Y : ℝ) * zs 0 + zs 1 = 1 := by
    have := hqs1
    rw [hps] at this
    simpa [ell] using this
  -- the rational optimal lift of `(1, -Y)`
  obtain ⟨q0, hq0, hq0min⟩ := rat_lift h ![1, -(Y : ℚ)]
  have hz0eq : (fun i => ((![1, -(Y : ℚ)] i : ℚ) : ℝ)) = ![1, -(Y : ℝ)] := by
    funext i; fin_cases i <;> simp
  have hh0 : quotNorm D M ![1, -(Y : ℝ)] = D (fun i => (q0 i : ℝ)) := by
    rw [← hz0eq]; exact quotNorm_eq _ _ hq0 hq0min
  -- the dyadic row
  set aj : ℤ := round ((2 : ℚ) ^ j * zs 0) with haj
  set δ : ℚ := aj - 2 ^ j * zs 0 with hδ
  have hδabs : |δ| ≤ 1 / 2 := by
    rw [hδ, abs_sub_comm]; exact abs_sub_round _
  set zj : Fin 2 → ℤ := ![aj, 2 ^ j - Y * aj] with hzj
  set pj : Fin n → ℝ := (2 : ℝ) ^ j • (fun i => (qs i : ℝ)) + (δ : ℝ) • (fun i => (q0 i : ℝ))
    with hpj
  have hprojpj : proj M pj = fun i => (zj i : ℝ) := by
    rw [hpj, proj_add, proj_smul, proj_smul, hps, hq0]
    funext i
    fin_cases i
    · simp only [hzj, hδ]
      push_cast
      simp
    · simp only [hzj, hδ]
      push_cast
      simp
      linear_combination (2 ^ j : ℝ) * hzs1
  have hDpj : D pj ≤ 2 ^ j * (1 / widthBY D M Y) + 1 / 2 * quotNorm D M ![1, -(Y : ℝ)] := by
    calc D pj ≤ D ((2 : ℝ) ^ j • (fun i => (qs i : ℝ))) + D ((δ : ℝ) • (fun i => (q0 i : ℝ))) :=
          h.norm.2.2 _ _
      _ = 2 ^ j * D (fun i => (qs i : ℝ)) + |(δ : ℝ)| * D (fun i => (q0 i : ℝ)) := by
          rw [h.norm.2.1, h.norm.2.1, abs_of_pos (by positivity)]
      _ ≤ 2 ^ j * (1 / widthBY D M Y) + 1 / 2 * quotNorm D M ![1, -(Y : ℝ)] := by
          rw [hqsD, hh0]
          have : |(δ : ℝ)| ≤ 1 / 2 := by
            rw [← Rat.cast_abs]
            exact (Rat.cast_le.2 hδabs).trans_eq (by norm_num)
          gcongr
          exact norm_nonneg' h.norm _
  -- the primitive direction
  have hell : Y * zj 0 + zj 1 = 2 ^ j := by
    simp only [hzj, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring
  have hg0 : 0 < Int.gcd (zj 0) (zj 1) := by
    rw [Nat.pos_iff_ne_zero]
    intro h0
    rw [Int.gcd_eq_zero_iff] at h0
    rw [h0.1, h0.2] at hell
    simp only [mul_zero, add_zero] at hell
    exact (pow_pos (by norm_num : (0 : ℤ) < 2) j).ne hell
  set g := Int.gcd (zj 0) (zj 1) with hg
  have hgz : ∀ i, (g : ℤ) ∣ zj i := by
    intro i; fin_cases i
    · exact Int.gcd_dvd_left _ _
    · exact Int.gcd_dvd_right _ _
  set w : Fin 2 → ℤ := fun i => zj i / g with hw
  have hzw : ∀ i, zj i = g * w i := fun i => (Int.mul_ediv_cancel' (hgz i)).symm
  have hwgcd : Int.gcd (w 0) (w 1) = 1 := Int.gcd_div_gcd_div_gcd hg0
  have hge : (g : ℤ) * (Y * w 0 + w 1) = 2 ^ j := by
    rw [← hell, hzw 0, hzw 1]; ring
  have hgZ : (0 : ℤ) < g := by exact_mod_cast hg0
  have hepos : 0 < Y * w 0 + w 1 := by
    have : 0 < (g : ℤ) * (Y * w 0 + w 1) := by rw [hge]; positivity
    exact (pos_iff_pos_of_mul_pos this).1 hgZ
  have hed : (Y * w 0 + w 1) ∣ 2 ^ j := ⟨g, by rw [← hge]; ring⟩
  have hpow := two_pow_padicValInt hepos hed
  -- the cleared optimal lift of `w`
  obtain ⟨qw, hqw, hqwmin, hqwD, k, hk, P, hPL, hPproj, hPD⟩ := lift_clear h hL (fun i => (w i : ℚ))
  simp only [Rat.cast_intCast] at hqw hqwmin hqwD hPproj hPD
  have hgR : (0 : ℝ) < g := by exact_mod_cast hg0
  have hwfib : proj M ((g : ℝ)⁻¹ • pj) = fun i => (w i : ℝ) := by
    rw [proj_smul, hprojpj]
    funext i
    have := congrArg (Int.cast : ℤ → ℝ) (hzw i)
    push_cast at this
    simp only [Pi.smul_apply, smul_eq_mul, this]
    field_simp
  have hDqw : D (fun i => (qw i : ℝ)) ≤ (g : ℝ)⁻¹ * D pj := by
    refine le_trans (hqwmin _ hwfib) ?_
    rw [h.norm.2.1, abs_of_pos (inv_pos.2 hgR)]
  have hwne : (fun i => (qw i : ℝ)) ≠ 0 := by
    intro h0
    have h1 := hqw
    rw [h0, proj_zero] at h1
    have a0 : ((w 0 : ℤ) : ℝ) = 0 := (congrFun h1 0).symm
    have a1 : ((w 1 : ℤ) : ℝ) = 0 := (congrFun h1 1).symm
    have a0' : w 0 = 0 := by exact_mod_cast a0
    have a1' : w 1 = 0 := by exact_mod_cast a1
    rw [a0', a1'] at hepos
    simp at hepos
  have hu := norm_pos' h.norm hwne
  refine ⟨w, hwgcd, hepos.ne', k, hk, P, hPL, hPproj, hPD, ?_⟩
  rw [gain_primitive D Y P w k hk hwgcd hepos.ne' hpow]
  have hk0 : (0 : ℝ) < k := by exact_mod_cast hk
  have hPD' : D P = k * D (fun i => (qw i : ℝ)) := by
    rw [← hqwD] at hPD
    field_simp at hPD
    linarith
  set X : ℝ := 2 ^ j * (1 / widthBY D M Y) + 1 / 2 * quotNorm D M ![1, -(Y : ℝ)] with hX
  have hh0nn : 0 ≤ quotNorm D M ![1, -(Y : ℝ)] := by
    rw [hh0]; exact norm_nonneg' h.norm _
  have hXpos : 0 < X := by
    rw [hX]; positivity
  have hgu : (g : ℝ) * D (fun i => (qw i : ℝ)) ≤ X := by
    calc (g : ℝ) * D (fun i => (qw i : ℝ)) ≤ g * ((g : ℝ)⁻¹ * D pj) := mul_le_mul_of_nonneg_left hDqw hgR.le
      _ = D pj := by field_simp
      _ ≤ X := hDpj
  have hge' : (g : ℝ) * ((Y * w 0 + w 1 : ℤ) : ℝ) = 2 ^ j := by exact_mod_cast hge
  have hLHS : 1 / (1 / widthBY D M Y + (2 : ℝ) ^ (-(j : ℤ) - 1) * quotNorm D M ![1, -(Y : ℝ)])
      = 2 ^ j / X := by
    rw [hX, zpow_sub₀ (by norm_num), zpow_neg, zpow_natCast, zpow_one]
    field_simp
  rw [hLHS, hPD', mul_div_mul_left _ _ hk0.ne', div_le_div_iff₀ hXpos hu]
  have hepos' : (0 : ℝ) < ((Y * w 0 + w 1 : ℤ) : ℝ) := by exact_mod_cast hepos
  nlinarith [mul_le_mul_of_nonneg_left hgu hepos'.le]

/-! The claim -/

theorem quotNorm_nonneg {n : ℕ} {M : Matrix (Fin 2) (Fin n) ℚ} {D : (Fin n → ℝ) → ℝ}
    (hD : IsNormFn D) (z : Fin 2 → ℝ) : 0 ≤ quotNorm D M z :=
  Real.sInf_nonneg (by rintro t ⟨p, _, rfl⟩; exact norm_nonneg' hD p)

theorem exists_dyadic_gt {η h0 u : ℝ} (hη : 0 < η) (hh0 : 0 ≤ h0) (hu : 0 < u) (hlt : η < 1 / u) :
    ∃ j : ℕ, u < 1 / (η + (2 : ℝ) ^ (-(j : ℤ) - 1) * h0) := by
  have hδ : 0 < (1 / u - η) / (h0 + 1) := div_pos (by linarith) (by linarith)
  obtain ⟨N, hN⟩ := exists_pow_lt_of_lt_one hδ (by norm_num : (1 / 2 : ℝ) < 1)
  refine ⟨N, ?_⟩
  have h2 : (2 : ℝ) ^ (-(N : ℤ) - 1) = (1 / 2) ^ N / 2 := by
    rw [zpow_sub₀ (by norm_num), zpow_neg, zpow_natCast, zpow_one, one_div_pow]
    field_simp
  have hpos : 0 < (1 / 2 : ℝ) ^ N := by positivity
  have h3 : (2 : ℝ) ^ (-(N : ℤ) - 1) * h0 < 1 / u - η := by
    rw [h2]
    rw [lt_div_iff₀ (by linarith)] at hN
    nlinarith
  have hpos2 : 0 < η + (2 : ℝ) ^ (-(N : ℤ) - 1) * h0 := by
    have : 0 ≤ (2 : ℝ) ^ (-(N : ℤ) - 1) * h0 := by positivity
    linarith
  rw [lt_div_iff₀ hpos2]
  have : η + (2 : ℝ) ^ (-(N : ℤ) - 1) * h0 < 1 / u := by linarith
  rw [lt_div_iff₀ hu] at this
  nlinarith

theorem claim : statement := by
  intro n L _ hL M hsurj _ D hD hball Y
  obtain ⟨m, a, hb⟩ := hball
  have h : Setup M D a := ⟨hsurj, hD, hb⟩
  refine ⟨width_isGreatest h Y, ⟨?_, ?_⟩, ?_, ?_⟩
  · rintro t ⟨P, _, z, hz, hm, rfl⟩
    exact gain_le h Y P z hz hm
  · intro u hu
    by_contra hlt
    rw [not_le] at hlt
    have hbpos := width_pos h Y
    have key : ∀ j : ℕ, 1 / (1 / widthBY D M Y + (2 : ℝ) ^ (-(j : ℤ) - 1) *
        quotNorm D M ![1, -(Y : ℝ)]) ≤ u := by
      intro j
      obtain ⟨z, _, hm, k, hk, P, hPL, hPproj, _, hineq⟩ := dyadic h hL Y j
      refine hineq.trans (hu ⟨P, hPL, fun i => (k : ℤ) * z i, ?_, ?_, rfl⟩)
      · rw [hPproj]
        funext i
        push_cast
        rfl
      · have : Y * ((k : ℤ) * z 0) + (k : ℤ) * z 1 = (k : ℤ) * (Y * z 0 + z 1) := by ring
        rw [this]
        exact mul_ne_zero (by exact_mod_cast hk.ne') hm
    have hh0 := quotNorm_nonneg (M := M) hD ![1, -(Y : ℝ)]
    have hη : 0 < 1 / widthBY D M Y := by positivity
    have hu0 : 0 < u := by
      refine lt_of_lt_of_le ?_ (key 0)
      have : 0 ≤ (2 : ℝ) ^ (-((0 : ℕ) : ℤ) - 1) * quotNorm D M ![1, -(Y : ℝ)] := by positivity
      positivity
    have hlt' : 1 / widthBY D M Y < 1 / u := by
      rw [div_lt_div_iff₀ hbpos hu0]
      linarith
    obtain ⟨j, hj⟩ := exists_dyadic_gt hη hh0 hu0 hlt'
    exact absurd (key j) (not_le.2 hj)
  · intro z
    obtain ⟨q, hq, _, hqD, k, hk, P, hPL, hPproj, hPD⟩ := lift_clear h hL z
    exact ⟨q, hq, hqD, k, hk, P, hPL, hPproj, hPD⟩
  · intro j
    exact dyadic h hL Y j

end Collatz.L3184
