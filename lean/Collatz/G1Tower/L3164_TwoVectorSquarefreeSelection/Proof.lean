/-
Collatz/G1Tower/L3164_TwoVectorSquarefreeSelection/Proof.lean -- proof of
claim L3164.

Wiki claim: wiki/theory/g1_tower/L3164_two_vector_squarefree_selection (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Lattice part: pigeonhole on the cosets of the box `{0,...,B}^N`; a
  fiber with more than `B + 1` points whose differences all lie on one
  line is injective in a coordinate, which bounds it by `B + 1`
  (`lattice_part`).
* Pencil part: with `g` the gcd and `p = g p0`, `q = g q0`, a pencil
  member `p + t q = g (p0 + t q0)` is squarefree when `g` and `p0 + t q0`
  are relatively prime and `p0 + t q0` is squarefree. Each irreducible
  factor of `g`, and each irreducible factor of the Wronskian
  `W = p0' q0 - p0 q0'` (degree at most `2r - 2`, `r = n - deg g`), rules
  out at most one `t` (`exists_good_t`, `wr_deg`), so at most `2n - 2` of
  the `2n - 1` integers are bad (`pencil_part`); the 1-norm is
  subadditive.
* Repeated factor part: a square dividing the gcd divides every pencil
  member (`repeated_factor_part`).
* The lattice alone is not enough: the index-`400^2` lattice of `Z^4`
  cut out by two congruences mod `400` has, among its vectors of sup
  norm at most `64`, only coefficient vectors of `(a + b X) (X - 1)^2`
  (`not_enough_part`).
-/
import Collatz.G1Tower.L3164_TwoVectorSquarefreeSelection.Statement

namespace Collatz.L3164

/-! ### The lattice part -/

theorem lattice_part : latticePart := by
  intro N Lam d B hN hd hidx hB hlt
  classical
  have hfi : Lam.FiniteIndex := ⟨by omega⟩
  let _ : Fintype ((Fin N → ℤ) ⧸ Lam) := Fintype.ofFinite _
  have hcard : Fintype.card ((Fin N → ℤ) ⧸ Lam) = d := by
    rw [← hidx, AddSubgroup.index, Nat.card_eq_fintype_card]
  let S : Finset (Fin N → ℤ) := Fintype.piFinset fun _ => Finset.Icc (0 : ℤ) B
  have hS : S.card = (B + 1) ^ N := by
    simp [S, Fintype.card_piFinset]
  have hmul : (Finset.univ : Finset ((Fin N → ℤ) ⧸ Lam)).card * (B + 1) < S.card := by
    rw [Finset.card_univ, hcard, hS]
    obtain ⟨k, hk⟩ : ∃ k, N = k + 1 := ⟨N - 1, by omega⟩
    subst hk
    rw [pow_succ]
    simp only [Nat.add_sub_cancel] at hlt
    exact Nat.mul_lt_mul_of_pos_right hlt (by omega)
  obtain ⟨y, -, hy⟩ := Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (s := S) (t := Finset.univ) (f := fun x => (x : (Fin N → ℤ) ⧸ Lam))
    (fun _ _ => Finset.mem_univ _) hmul
  set F := S.filter (fun x : Fin N → ℤ => (x : (Fin N → ℤ) ⧸ Lam) = y) with hF
  have hFS : ∀ x ∈ F, x ∈ S := fun x hx => (Finset.mem_filter.mp hx).1
  have hcoord : ∀ x ∈ F, ∀ j, 0 ≤ x j ∧ x j ≤ B := by
    intro x hx j
    have := Fintype.mem_piFinset.mp (hFS x hx) j
    simpa using this
  have hdiff : ∀ x ∈ F, ∀ x' ∈ F, x - x' ∈ Lam := by
    intro x hx x' hx'
    have h1 : (x : (Fin N → ℤ) ⧸ Lam) = y := (Finset.mem_filter.mp hx).2
    have h2 : (x' : (Fin N → ℤ) ⧸ Lam) = y := (Finset.mem_filter.mp hx').2
    have := QuotientAddGroup.eq.mp (h2.trans h1.symm)
    simpa [sub_eq_neg_add] using this
  have hnorm : ∀ x ∈ F, ∀ x' ∈ F, ∀ j, |(x - x') j| ≤ (B : ℤ) := by
    intro x hx x' hx' j
    have h1 := hcoord x hx j
    have h2 := hcoord x' hx' j
    rw [Pi.sub_apply, abs_le]
    omega
  by_contra hno
  have hFpos : 0 < F.card := by omega
  obtain ⟨x0, hx0⟩ := Finset.card_pos.mp hFpos
  have hF1 : 1 < (F.erase x0).card := by
    rw [Finset.card_erase_of_mem hx0]; omega
  obtain ⟨x1, hx1⟩ := Finset.card_pos.mp (by omega : 0 < (F.erase x0).card)
  have hx1ne : x1 ≠ x0 := (Finset.mem_erase.mp hx1).1
  have hx1F : x1 ∈ F := (Finset.mem_erase.mp hx1).2
  set u := x1 - x0 with hu
  have hu0 : u ≠ 0 := sub_ne_zero.mpr hx1ne
  obtain ⟨i, hi⟩ : ∃ i, u i ≠ 0 := by
    by_contra h
    push Not at h
    exact hu0 (funext h)
  have hcross : ∀ x ∈ F, ∀ j, (x j - x0 j) * u i = u j * (x i - x0 i) := by
    intro x hx j
    have hnl : ¬ LinearIndependent ℤ ![u, x - x0] := by
      intro hli
      exact hno ⟨u, hdiff x1 hx1F x0 hx0, x - x0, hdiff x hx x0 hx0, hli,
        hnorm x1 hx1F x0 hx0, hnorm x hx x0 hx0⟩
    rw [LinearIndependent.pair_iff] at hnl
    push Not at hnl
    obtain ⟨s, t, hst, hne⟩ := hnl
    have hj : ∀ k, s * u k + t * (x k - x0 k) = 0 := by
      intro k
      have := congrFun hst k
      simpa using this
    have ht : t ≠ 0 := by
      intro ht0
      have hsi := hj i
      rw [ht0] at hsi
      have : s = 0 := by
        have : s * u i = 0 := by simpa using hsi
        rcases mul_eq_zero.mp this with h | h
        · exact h
        · exact absurd h hi
      exact hne this ht0
    have h1 := hj j
    have h2 := hj i
    have : t * ((x j - x0 j) * u i - u j * (x i - x0 i)) = 0 := by
      linear_combination u i * h1 - u j * h2
    rcases mul_eq_zero.mp this with h | h
    · exact absurd h ht
    · linarith
  have hinj : Set.InjOn (fun x : Fin N → ℤ => x i) (F : Set (Fin N → ℤ)) := by
    intro x hx x' hx' hxx
    simp only at hxx
    funext j
    have h1 := hcross x hx j
    have h2 := hcross x' hx' j
    rw [hxx] at h1
    have : (x j - x' j) * u i = 0 := by linarith
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · exact absurd h hi
  have hle : F.card ≤ (Finset.Icc (0 : ℤ) B).card :=
    Finset.card_le_card_of_injOn (fun x : Fin N → ℤ => x i)
      (fun x hx => by
        have := hcoord x hx i
        simpa using this) hinj
  simp at hle
  omega

/-! ### The repeated-factor part and the lattice-is-not-enough part -/

theorem ratMap_pencil (p q : Polynomial ℤ) (t : ℤ) :
    ratMap (p + Polynomial.C t * q) = ratMap p + Polynomial.C (t : ℚ) * ratMap q := by
  simp [ratMap]

theorem not_squarefree_pencil {p q : Polynomial ℤ} {f : Polynomial ℚ}
    (hf : ¬ IsUnit f) (hp : f * f ∣ ratMap p) (hq : f * f ∣ ratMap q) (t : ℤ) :
    ¬ Squarefree (ratMap (p + Polynomial.C t * q)) := by
  intro hsq
  rw [ratMap_pencil] at hsq
  exact hf (hsq f (dvd_add hp (Dvd.dvd.mul_left hq _)))

theorem not_squarefree_gcd {p q : Polynomial ℤ} {f : Polynomial ℚ}
    (hf : ¬ IsUnit f) (hp : f * f ∣ ratMap p) (hq : f * f ∣ ratMap q) :
    ¬ Squarefree (gcdQ p q) := by
  intro hsq
  exact hf (hsq f (EuclideanDomain.dvd_gcd hp hq))

theorem repeated_factor_part : repeatedFactorPart := by
  intro n p q _ _ _ _ hns t
  unfold Squarefree at hns
  push Not at hns
  obtain ⟨f, hff, hf⟩ := hns
  have hp : f * f ∣ ratMap p := hff.trans (EuclideanDomain.gcd_dvd_left _ _)
  have hq : f * f ∣ ratMap q := hff.trans (EuclideanDomain.gcd_dvd_right _ _)
  exact not_squarefree_pencil hf hp hq t


/-! ### Degree of the Wronskian and counting bad parameters -/

section Pencil

open Polynomial


theorem wr_deg_aux (A B : ℚ[X]) (r : ℕ) (hr : 1 ≤ r) (hA : A.natDegree ≤ r)
    (hB : B.natDegree ≤ r - 1) :
    (derivative A * B - A * derivative B).natDegree ≤ 2 * r - 2 := by
  have h1 : (derivative A * B).natDegree ≤ 2 * r - 2 := by
    refine (natDegree_mul_le).trans ?_
    have := natDegree_derivative_le A
    omega
  have h2 : (A * derivative B).natDegree ≤ 2 * r - 2 := by
    by_cases hB0 : B.natDegree = 0
    · rw [eq_C_of_natDegree_eq_zero hB0, derivative_C, mul_zero, natDegree_zero]
      exact Nat.zero_le _
    refine (natDegree_mul_le).trans ?_
    have := natDegree_derivative_le B
    omega
  exact (natDegree_sub_le _ _).trans (max_le h1 h2)

theorem wr_deg (A B : ℚ[X]) (r : ℕ) (hr : 1 ≤ r) (hA : A.natDegree ≤ r)
    (hB : B.natDegree ≤ r) :
    (derivative A * B - A * derivative B).natDegree ≤ 2 * r - 2 := by
  by_cases ha : A.coeff r = 0
  · have hA' := natDegree_le_pred hA ha
    have := wr_deg_aux B A r hr hB hA'
    have e : derivative A * B - A * derivative B =
        -(derivative B * A - B * derivative A) := by ring
    rw [e, natDegree_neg]
    exact this
  · set B1 := B - C (B.coeff r / A.coeff r) * A with hB1
    have hB1c : B1.coeff r = 0 := by
      simp [hB1, coeff_C_mul]
      field_simp
      ring
    have hB1d : B1.natDegree ≤ r := by
      refine (natDegree_sub_le _ _).trans (max_le hB ?_)
      exact (natDegree_C_mul_le _ _).trans hA
    have h := wr_deg_aux A B1 r hr hA (natDegree_le_pred hB1d hB1c)
    have e : derivative A * B - A * derivative B = derivative A * B1 - A * derivative B1 := by
      simp only [hB1, derivative_sub, derivative_mul, derivative_C, zero_mul, zero_add]
      ring
    rw [e]
    exact h

open UniqueFactorizationMonoid in
theorem card_normalizedFactors_le (f : ℚ[X]) (hf : f ≠ 0) :
    Multiset.card (normalizedFactors f) ≤ f.natDegree := by
  have hprod := prod_normalizedFactors hf
  have h0 : (0 : ℚ[X]) ∉ normalizedFactors f := zero_notMem_normalizedFactors f
  have hdeg : f.natDegree = ((normalizedFactors f).map natDegree).sum := by
    rw [← natDegree_multiset_prod _ h0]
    exact (natDegree_eq_of_degree_eq (degree_eq_degree_of_associated hprod)).symm
  have h1 : ∀ x ∈ (normalizedFactors f).map natDegree, 1 ≤ x := by
    simp only [Multiset.mem_map]
    rintro _ ⟨a, ha, rfl⟩
    exact natDegree_pos_iff_degree_pos.mpr
      (degree_pos_of_irreducible (irreducible_of_normalized_factor a ha))
  have := Multiset.card_nsmul_le_sum h1
  simpa [hdeg] using this

open UniqueFactorizationMonoid in
theorem card_le_natDegree_of_inj {ι : Type} (s : Finset ι) (f : ℚ[X]) (hf : f ≠ 0)
    (π : ι → ℚ[X]) (hirr : ∀ t ∈ s, Irreducible (π t)) (hdvd : ∀ t ∈ s, π t ∣ f)
    (hinj : ∀ t ∈ s, ∀ t' ∈ s, Associated (π t) (π t') → t = t') :
    s.card ≤ f.natDegree := by
  classical
  have hex : ∀ t ∈ s, ∃ q ∈ normalizedFactors f, Associated (π t) q :=
    fun t ht => exists_mem_normalizedFactors_of_dvd hf (hirr t ht) (hdvd t ht)
  choose! φ hφ using hex
  have hmaps : ∀ t ∈ s, φ t ∈ (normalizedFactors f).toFinset := fun t ht =>
    Multiset.mem_toFinset.mpr (hφ t ht).1
  have hi : Set.InjOn φ (s : Set ι) := by
    intro t ht t' ht' h
    refine hinj t ht t' ht' ?_
    exact (hφ t ht).2.trans (h ▸ (hφ t' ht').2.symm)
  have := Finset.card_le_card_of_injOn φ hmaps hi
  exact this.trans ((Multiset.toFinset_card_le _).trans (card_normalizedFactors_le f hf))

theorem exists_good_t (g P0 Q0 : ℚ[X]) (hg : Squarefree g) (hrel : IsRelPrime P0 Q0)
    (hW : derivative P0 * Q0 - P0 * derivative Q0 ≠ 0) (K : ℕ)
    (hK : g.natDegree + (derivative P0 * Q0 - P0 * derivative Q0).natDegree < K) :
    ∃ t : ℕ, t < K ∧ Squarefree (g * (P0 + C (t : ℚ) * Q0)) := by
  classical
  set W := derivative P0 * Q0 - P0 * derivative Q0 with hWdef
  set h : ℕ → ℚ[X] := fun t => P0 + C (t : ℚ) * Q0 with hh
  have two : ∀ (π : ℚ[X]) (t t' : ℕ), Irreducible π → π ∣ h t → π ∣ h t' → t = t' := by
    intro π t t' hπ h1 h2
    by_contra hne
    have hsub : π ∣ C ((t : ℚ) - t') * Q0 := by
      have := dvd_sub h1 h2
      have e : h t - h t' = C ((t : ℚ) - t') * Q0 := by
        simp only [hh, C_sub]; ring
      rwa [e] at this
    have hunit : IsUnit (C ((t : ℚ) - t')) := by
      rw [isUnit_C]
      exact isUnit_iff_ne_zero.mpr (sub_ne_zero.mpr (by exact_mod_cast hne))
    have hQ : π ∣ Q0 := (hunit.dvd_mul_left).mp hsub
    have hP : π ∣ P0 := by
      have : π ∣ h t - C (t : ℚ) * Q0 := dvd_sub h1 (dvd_mul_of_dvd_right hQ _)
      simpa [hh] using this
    exact hπ.not_isUnit (hrel hP hQ)
  have hg0 : g ≠ 0 := hg.ne_zero
  by_contra hall
  push Not at hall
  set A := (Finset.range K).filter (fun t => ¬ IsRelPrime g (h t)) with hAdef
  set Bs := (Finset.range K).filter (fun t => ¬ Squarefree (h t)) with hBdef
  have hA : A.card ≤ g.natDegree := by
    have hex : ∀ t ∈ A, ∃ π, Irreducible π ∧ π ∣ g ∧ π ∣ h t := by
      intro t ht
      have hn := (Finset.mem_filter.mp ht).2
      unfold IsRelPrime at hn
      push Not at hn
      obtain ⟨d, hd1, hd2, hdn⟩ := hn
      have hd0 : d ≠ 0 := by
        rintro rfl
        exact hg0 (zero_dvd_iff.mp hd1)
      obtain ⟨π, hπ, hπd⟩ := WfDvdMonoid.exists_irreducible_factor hdn hd0
      exact ⟨π, hπ, hπd.trans hd1, hπd.trans hd2⟩
    choose! π hπ using hex
    refine card_le_natDegree_of_inj A g hg0 π (fun t ht => (hπ t ht).1)
      (fun t ht => (hπ t ht).2.1) (fun t ht t' ht' hass => ?_)
    exact two (π t') t t' (hπ t' ht').1 (hass.symm.dvd.trans (hπ t ht).2.2) (hπ t' ht').2.2
  have hB : Bs.card ≤ W.natDegree := by
    have hex : ∀ t ∈ Bs, ∃ π, Irreducible π ∧ π ∣ W ∧ π ∣ h t := by
      intro t ht
      have hn := (Finset.mem_filter.mp ht).2
      have hne : h t ≠ 0 := by
        intro h0
        apply hW
        have hP : P0 = -(C (t : ℚ) * Q0) := by
          have : P0 + C (t : ℚ) * Q0 = 0 := h0
          exact eq_neg_of_add_eq_zero_left this
        rw [hWdef, hP]
        simp only [derivative_neg, derivative_mul, derivative_C, zero_mul, zero_add]
        ring
      rw [squarefree_iff_irreducible_sq_not_dvd_of_ne_zero hne] at hn
      push Not at hn
      obtain ⟨π, hπ, hsq⟩ := hn
      obtain ⟨c, hc⟩ := hsq
      have hder : π ∣ derivative (h t) := by
        refine ⟨(derivative π + derivative π) * c + π * derivative c, ?_⟩
        rw [hc]
        simp only [derivative_mul]
        ring
      have hdt : π ∣ h t := ⟨π * c, by rw [hc]; ring⟩
      have eW : W = derivative (h t) * Q0 - h t * derivative Q0 := by
        simp only [hWdef, hh, derivative_add, derivative_mul, derivative_C, zero_mul, zero_add]
        ring
      refine ⟨π, hπ, ?_, hdt⟩
      rw [eW]
      exact dvd_sub (dvd_mul_of_dvd_left hder _) (dvd_mul_of_dvd_left hdt _)
    choose! π hπ using hex
    refine card_le_natDegree_of_inj Bs W hW π (fun t ht => (hπ t ht).1)
      (fun t ht => (hπ t ht).2.1) (fun t ht t' ht' hass => ?_)
    exact two (π t') t t' (hπ t' ht').1 (hass.symm.dvd.trans (hπ t ht).2.2) (hπ t' ht').2.2
  have hcover : Finset.range K ⊆ A ∪ Bs := by
    intro t ht
    have hsq := hall t (Finset.mem_range.mp ht)
    by_contra hnot
    rw [Finset.mem_union, not_or] at hnot
    simp only [hAdef, hBdef, Finset.mem_filter, not_and, not_not] at hnot
    exact hsq (squarefree_mul_iff.mpr ⟨hnot.1 ht, hg, hnot.2 ht⟩)
  have := (Finset.card_le_card hcover).trans (Finset.card_union_le A Bs)
  simp only [Finset.card_range] at this
  omega

theorem natDegree_zero_of_dvd_derivative (A : ℚ[X]) (h : A ∣ derivative A) :
    A.natDegree = 0 ∨ A = 0 := by
  by_cases hA : A = 0
  · exact Or.inr hA
  left
  by_cases h0 : derivative A = 0
  · exact derivative_eq_zero.mp h0
  · have h1 := natDegree_le_of_dvd h h0
    have h2 := natDegree_derivative_le A
    omega

theorem wr_ne_zero (P0 Q0 : ℚ[X]) (hrel : IsRelPrime P0 Q0) (hP : P0 ≠ 0) (hQ : Q0 ≠ 0)
    (hnc : ¬ (P0.natDegree = 0 ∧ Q0.natDegree = 0)) :
    derivative P0 * Q0 - P0 * derivative Q0 ≠ 0 := by
  intro hW
  have he : derivative P0 * Q0 = P0 * derivative Q0 := sub_eq_zero.mp hW
  have hc := hrel.isCoprime
  have h1 : P0 ∣ derivative P0 :=
    hc.dvd_of_dvd_mul_right (he ▸ dvd_mul_right P0 _)
  have h2 : Q0 ∣ derivative Q0 :=
    hc.symm.dvd_of_dvd_mul_left (he ▸ dvd_mul_left Q0 _)
  apply hnc
  exact ⟨(natDegree_zero_of_dvd_derivative _ h1).resolve_right hP,
    (natDegree_zero_of_dvd_derivative _ h2).resolve_right hQ⟩

/-! ### The pencil part -/

theorem ratMap_injective : Function.Injective ratMap :=
  Polynomial.map_injective _ Int.cast_injective

theorem indep_rat {p q : Polynomial ℤ} (h : LinearIndependent ℤ ![p, q]) (a b : ℚ)
    (hab : C a * ratMap p = C b * ratMap q) : a = 0 ∧ b = 0 := by
  rw [LinearIndependent.pair_iff] at h
  set s : ℤ := a.num * b.den with hs
  set t : ℤ := -(b.num * a.den) with ht
  have hs' : (s : ℚ) = a * (a.den * b.den) := by
    rw [hs]
    push_cast
    rw [← Rat.mul_den_eq_num a]
    ring
  have ht' : (t : ℚ) = -(b * (a.den * b.den)) := by
    rw [ht]
    push_cast
    rw [← Rat.mul_den_eq_num b]
    ring
  have e1 : ∀ (u : ℤ) (r : Polynomial ℤ), ratMap (u • r) = C (u : ℚ) * ratMap r := by
    intro u r
    rw [zsmul_eq_mul, ratMap, Polynomial.map_mul]
    congr 1
    simp
  have hrel : s • p + t • q = 0 := by
    apply ratMap_injective
    have e : ratMap (s • p + t • q) = C (a.den * b.den : ℚ) * (C a * ratMap p - C b * ratMap q) := by
      have e2 : ratMap (s • p + t • q) = C (s : ℚ) * ratMap p + C (t : ℚ) * ratMap q := by
        rw [show ratMap (s • p + t • q) = ratMap (s • p) + ratMap (t • q) by simp [ratMap], e1, e1]
      rw [e2, hs', ht']
      simp only [C_mul, C_neg]
      ring
    rw [e, hab, sub_self, mul_zero]
    simp [ratMap]
  obtain ⟨h1, h2⟩ := h s t hrel
  have hbd : (b.den : ℤ) ≠ 0 := by exact_mod_cast b.den_nz
  have had : (a.den : ℤ) ≠ 0 := by exact_mod_cast a.den_nz
  constructor
  · have : a.num = 0 := by
      rcases mul_eq_zero.mp h1 with h | h
      · exact h
      · exact absurd h hbd
    exact Rat.num_eq_zero.mp this
  · have h2' : b.num * a.den = 0 := by linarith
    have : b.num = 0 := by
      rcases mul_eq_zero.mp h2' with h | h
      · exact h
      · exact absurd h had
    exact Rat.num_eq_zero.mp this

theorem l1Norm_eq_sum (p : Polynomial ℤ) (s : Finset ℕ) (hs : p.support ⊆ s) :
    l1Norm p = ∑ i ∈ s, |p.coeff i| := by
  unfold l1Norm
  refine Finset.sum_subset hs (fun i _ hi => ?_)
  rw [Polynomial.notMem_support_iff] at hi
  simp [hi]

theorem l1Norm_nonneg (p : Polynomial ℤ) : 0 ≤ l1Norm p :=
  Finset.sum_nonneg (fun _ _ => abs_nonneg _)

theorem l1Norm_add_le (p q : Polynomial ℤ) : l1Norm (p + q) ≤ l1Norm p + l1Norm q := by
  rw [l1Norm_eq_sum (p + q) (p.support ∪ q.support) Polynomial.support_add,
    l1Norm_eq_sum p (p.support ∪ q.support) Finset.subset_union_left,
    l1Norm_eq_sum q (p.support ∪ q.support) Finset.subset_union_right,
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun i _ => by rw [Polynomial.coeff_add]; exact abs_add_le _ _

theorem l1Norm_C_mul (t : ℤ) (q : Polynomial ℤ) : l1Norm (Polynomial.C t * q) = |t| * l1Norm q := by
  rw [l1Norm_eq_sum (Polynomial.C t * q) q.support (fun i hi => by
    rw [Polynomial.mem_support_iff, Polynomial.coeff_C_mul] at hi
    exact Polynomial.mem_support_iff.mpr (right_ne_zero_of_mul hi))]
  unfold l1Norm
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [Polynomial.coeff_C_mul, abs_mul]

theorem pencil_part : pencilPart := by
  intro n p q hn hli hp hq hsq
  have hp0 : p ≠ 0 := by simpa using hli.ne_zero 0
  have hq0 : q ≠ 0 := by simpa using hli.ne_zero 1
  have hR0 : ∀ r : Polynomial ℤ, r ≠ 0 → ratMap r ≠ 0 := by
    intro r hr h
    apply hr
    apply ratMap_injective
    rw [h]
    simp [ratMap]
  set P := ratMap p with hPdef
  set Q := ratMap q with hQdef
  set g := gcdQ p q with hgdef
  have hP0 : P ≠ 0 := hR0 p hp0
  have hQ0 : Q ≠ 0 := hR0 q hq0
  have hg0 : g ≠ 0 := hsq.ne_zero
  have hgP : g ∣ P := EuclideanDomain.gcd_dvd_left P Q
  have hgQ : g ∣ Q := EuclideanDomain.gcd_dvd_right P Q
  obtain ⟨P0, hP⟩ := hgP
  obtain ⟨Q0, hQ⟩ := hgQ
  have hP00 : P0 ≠ 0 := by
    rintro rfl
    exact hP0 (by rw [hP, mul_zero])
  have hQ00 : Q0 ≠ 0 := by
    rintro rfl
    exact hQ0 (by rw [hQ, mul_zero])
  have hrel : IsRelPrime P0 Q0 := by
    intro d hd1 hd2
    have h1 : g * d ∣ g := by
      have := EuclideanDomain.dvd_gcd (mul_dvd_mul_left g hd1) (mul_dvd_mul_left g hd2)
      rw [← hP, ← hQ] at this
      exact this
    have h2 : g * d ∣ g * 1 := by rwa [mul_one]
    exact isUnit_of_dvd_one ((mul_dvd_mul_iff_left hg0).mp h2)
  have hdegP : P.natDegree ≤ n := (Polynomial.natDegree_map_le).trans hp
  have hdegQ : Q.natDegree ≤ n := (Polynomial.natDegree_map_le).trans hq
  have hsumP : P.natDegree = g.natDegree + P0.natDegree := by
    rw [hP]
    exact Polynomial.natDegree_mul hg0 hP00
  have hsumQ : Q.natDegree = g.natDegree + Q0.natDegree := by
    rw [hQ]
    exact Polynomial.natDegree_mul hg0 hQ00
  have hnc : ¬ (P0.natDegree = 0 ∧ Q0.natDegree = 0) := by
    rintro ⟨h1, h2⟩
    rw [eq_C_of_natDegree_eq_zero h1] at hP hP00
    rw [eq_C_of_natDegree_eq_zero h2] at hQ
    have := indep_rat hli (Q0.coeff 0) (P0.coeff 0) (by
      rw [← hPdef, ← hQdef, hP, hQ]
      ring)
    apply hP00
    rw [this.2, map_zero]
  have hW := wr_ne_zero P0 Q0 hrel hP00 hQ00 hnc
  have hr1 : 1 ≤ n - g.natDegree := by
    by_contra h
    apply hnc
    omega
  have hWdeg := wr_deg P0 Q0 (n - g.natDegree) hr1 (by omega) (by omega)
  obtain ⟨t, htK, hsqf⟩ := exists_good_t g P0 Q0 hsq hrel hW (2 * n - 1) (by omega)
  refine ⟨t, by positivity, by omega, ?_, ?_⟩
  · rw [ratMap_pencil, ← hPdef, ← hQdef, hP, hQ]
    have : g * P0 + C ((t : ℤ) : ℚ) * (g * Q0) = g * (P0 + C (t : ℚ) * Q0) := by
      push_cast
      ring
    rw [this]
    exact hsqf
  · have h1 := l1Norm_add_le p (Polynomial.C (t : ℤ) * q)
    rw [l1Norm_C_mul] at h1
    have h2 : |(t : ℤ)| = t := abs_of_nonneg (by positivity)
    rw [h2] at h1
    have h3 := le_max_left (l1Norm p) (l1Norm q)
    have h4 := le_max_right (l1Norm p) (l1Norm q)
    have h5 : (t : ℤ) ≤ 2 * (n : ℤ) - 2 := by omega
    have h6 := l1Norm_nonneg q
    have h7 : (0 : ℤ) ≤ t := by positivity
    nlinarith [mul_le_mul_of_nonneg_left h4 h7, l1Norm_nonneg p,
      mul_le_mul_of_nonneg_right h5 (le_trans h6 h4)]

end Pencil

/-- The index-`400^2` lattice of `Z^4` cut out by two congruences mod `400`. -/
def notEnoughHom : (Fin 4 → ℤ) →+ ZMod 400 × ZMod 400 where
  toFun v := (((v 2 + 3 * v 0 + 2 * v 1 : ℤ) : ZMod 400),
    ((v 3 - 2 * v 0 - v 1 : ℤ) : ZMod 400))
  map_zero' := by simp
  map_add' v w := by
    ext <;> simp <;> ring

theorem notEnoughHom_surjective : Function.Surjective notEnoughHom := by
  rintro ⟨a, b⟩
  refine ⟨![0, 0, (a.val : ℤ), (b.val : ℤ)], ?_⟩
  simp [notEnoughHom]

theorem notEnoughHom_index : notEnoughHom.ker.index = 160000 := by
  rw [AddSubgroup.index_ker, AddMonoidHom.range_eq_top_of_surjective _ notEnoughHom_surjective]
  rw [Nat.card_congr (AddSubgroup.topEquiv).toEquiv, Nat.card_prod]
  simp

theorem not_enough_short {v : Fin 4 → ℤ} (hv : v ∈ notEnoughHom.ker)
    (hb : ∀ i, |v i| ≤ 64) :
    coeffPoly v = (Polynomial.C (v 0) + Polynomial.C (v 1 + 2 * v 0) * Polynomial.X) *
      (Polynomial.X - 1) ^ 2 := by
  have h0 := hb 0
  have h1 := hb 1
  have h2 := hb 2
  have h3 := hb 3
  rw [abs_le] at h0 h1 h2 h3
  have hk := (AddMonoidHom.mem_ker.mp hv)
  simp only [notEnoughHom, AddMonoidHom.coe_mk, ZeroHom.coe_mk, Prod.mk_eq_zero] at hk
  obtain ⟨hk1, hk2⟩ := hk
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at hk1 hk2
  have e2 : v 2 = -3 * v 0 - 2 * v 1 := by omega
  have e3 : v 3 = 2 * v 0 + v 1 := by omega
  simp only [coeffPoly, Fin.sum_univ_four]
  have h33 : ((3 : Fin 4) : ℕ) = 3 := rfl
  simp only [Fin.val_zero, Fin.val_one, Fin.val_two, h33]
  rw [e2, e3]
  simp only [← Polynomial.C_mul_X_pow_eq_monomial]
  simp only [map_sub, map_add, map_mul, map_neg, map_ofNat]
  ring

theorem not_enough_part : latticeNotEnoughPart := by
  refine ⟨4, notEnoughHom.ker, 160000, 64, by norm_num, by norm_num, notEnoughHom_index,
    by norm_num, by norm_num, ?_, ?_⟩
  · exact lattice_part 4 notEnoughHom.ker 160000 64 (by norm_num) (by norm_num)
      notEnoughHom_index (by norm_num) (by norm_num)
  · intro v hv w hw _ hbv hbw
    have hpv := not_enough_short hv hbv
    have hpw := not_enough_short hw hbw
    have hf : ¬ IsUnit (Polynomial.X - Polynomial.C (1 : ℚ)) :=
      Polynomial.not_isUnit_X_sub_C _
    have key : ∀ (a b : ℤ),
        (Polynomial.X - Polynomial.C (1 : ℚ)) * (Polynomial.X - Polynomial.C (1 : ℚ)) ∣
          ratMap ((Polynomial.C a + Polynomial.C b * Polynomial.X) * (Polynomial.X - 1) ^ 2) := by
      intro a b
      refine ⟨Polynomial.C (a : ℚ) + Polynomial.C (b : ℚ) * Polynomial.X, ?_⟩
      simp [ratMap]
      ring
    rw [hpv, hpw]
    exact ⟨not_squarefree_gcd hf (key _ _) (key _ _),
      fun t => not_squarefree_pencil hf (key _ _) (key _ _) t⟩

/-! ### The claim -/

theorem claim : statement :=
  ⟨lattice_part, pencil_part, repeated_factor_part, not_enough_part⟩

end Collatz.L3164
