/-
Collatz/G1Tower/L3662_ResidueEscapeHeight/Proof.lean -- proof of claim
L3662.

Wiki claim: wiki/theory/g1_tower/L3662_residue_escape_height (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Residue escape of an integer combination: reduction modulo `p`
  commutes with evaluation at an integer (`evalModP_intCast`), so a
  combination escaping the residue `r` is nonzero at every `M ≡ r`;
  span induction carries the degree bound and the lower value bound `K`
  to every combination (`span_natDegree_le`, `span_v2Ge`).
* The height bound (1): for `M = rho` a nonzero integer value divisible
  by `2 ^ K` has absolute value at least `2 ^ K`, and
  `|Q(M)| <= max(1,|M|)^n ||Q||_1` (`abs_eval_le`, `two_zpow_le`,
  `residueEscapeBound_holds`).
* The escaping combination: the coefficient norm is a seminorm
  (`norm1_add_le`, `norm1_smul`, `norm1_sum_le`); one polynomial per
  residue gives at most `p` generators; over `F_p` a kernel of a nonzero
  functional on `d` coordinates has at most `p ^ (d - 1)` vectors
  (`card_kernel_le`), so the nonzero vectors outnumber the union of at
  most `p` kernels (`exists_escaping_vector`); centered lifts of the
  coordinates bound the norm by `p (p - 1) B / 2`
  (`escapingCombination_holds`).
* Primitive division: `Q = C content * primPart` preserves the residue
  escape, and the odd part of the content is a 2-adic unit, so the lower
  value bound drops by exactly the 2-adic order of the content
  (`v2Ge_div_content`, `primitiveDivision_holds`).
-/
import Collatz.G1Tower.L3662_ResidueEscapeHeight.Statement

namespace Collatz.L3662

open Polynomial

/-! The evaluation and 2-adic value of an integer polynomial at an integer -/

theorem evalModP_intCast (p : ℕ) (Q : ℤ[X]) (M : ℤ) :
    evalModP p Q (M : ZMod p) = ((Q.eval M : ℤ) : ZMod p) := by
  unfold evalModP
  exact eval_intCast_map (Int.castRingHom (ZMod p)) Q M

theorem aeval_intCast (Q : ℤ[X]) (M : ℤ) :
    aeval (M : ℤ_[2]) Q = ((Q.eval M : ℤ) : ℤ_[2]) := by
  have := Polynomial.eval₂_at_apply (algebraMap ℤ ℤ_[2]) (p := Q) M
  simp [aeval_def] at this ⊢

theorem v2Ge_intCast_iff (K : ℤ) (z : ℤ) :
    v2Ge K (z : ℤ_[2]) ↔ (2 : ℤ) ^ K.toNat ∣ z := by
  unfold v2Ge
  have := PadicInt.pow_p_dvd_int_iff (p := 2) K.toNat z
  simp at this
  exact this

/-! Integer combinations preserve the degree and the lower bound -/

theorem span_natDegree_le {ι : Type} (P : ι → ℤ[X]) (n : ℕ)
    (h : ∀ i, (P i).natDegree ≤ n) {Q : ℤ[X]}
    (hQ : Q ∈ Submodule.span ℤ (Set.range P)) : Q.natDegree ≤ n := by
  induction hQ using Submodule.span_induction with
  | mem x hx => obtain ⟨i, rfl⟩ := hx; exact h i
  | zero => simp
  | add x y _ _ hx hy => exact (natDegree_add_le x y).trans (max_le hx hy)
  | smul a x _ hx => exact (natDegree_smul_le a x).trans hx

theorem span_v2Ge {ι : Type} (P : ι → ℤ[X]) (ρ : ℤ_[2]) (K : ℤ)
    (h : ∀ i, v2Ge K (aeval ρ (P i))) {Q : ℤ[X]}
    (hQ : Q ∈ Submodule.span ℤ (Set.range P)) : v2Ge K (aeval ρ Q) := by
  induction hQ using Submodule.span_induction with
  | mem x hx => obtain ⟨i, rfl⟩ := hx; exact h i
  | zero => simp [v2Ge]
  | add x y _ _ hx hy => rw [map_add]; exact dvd_add hx hy
  | smul a x _ hx =>
    rw [map_smul, zsmul_eq_mul]
    exact hx.mul_left _

/-! The conditional height bound (1) -/

theorem abs_eval_le (Q : ℤ[X]) (n : ℕ) (hn : Q.natDegree ≤ n) (M : ℤ) :
    |((Q.eval M : ℤ) : ℝ)| ≤ (max 1 |(M : ℝ)|) ^ n * (norm1 Q : ℝ) := by
  have h1 : ((Q.eval M : ℤ) : ℝ) = ∑ j ∈ Q.support, (Q.coeff j : ℝ) * (M : ℝ) ^ j := by
    rw [eval_eq_sum, Polynomial.sum_def]
    push_cast
    rfl
  rw [h1, norm1, Int.cast_sum, Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j hj => ?_)
  have hj' : j ≤ n := (le_natDegree_of_mem_supp j hj).trans hn
  rw [abs_mul, abs_pow, Int.cast_abs, mul_comm]
  gcongr
  calc |(M : ℝ)| ^ j ≤ (max 1 |(M : ℝ)|) ^ j :=
        pow_le_pow_left₀ (abs_nonneg _) (le_max_right _ _) j
    _ ≤ (max 1 |(M : ℝ)|) ^ n := pow_le_pow_right₀ (le_max_left _ _) hj'

theorem two_zpow_le (K : ℤ) (M : ℤ) (Q : ℤ[X]) (n : ℕ) (hn : Q.natDegree ≤ n)
    (hv : v2Ge K ((Q.eval M : ℤ) : ℤ_[2])) (hne : Q.eval M ≠ 0) :
    (2 : ℝ) ^ K ≤ (max 1 |(M : ℝ)|) ^ n * (norm1 Q : ℝ) := by
  rw [v2Ge_intCast_iff] at hv
  have h1 : ((2 : ℤ) ^ K.toNat).natAbs ≤ (Q.eval M).natAbs :=
    Nat.le_of_dvd (Int.natAbs_pos.mpr hne) (Int.natAbs_dvd_natAbs.mpr hv)
  have h2 : (2 : ℝ) ^ K.toNat ≤ |((Q.eval M : ℤ) : ℝ)| := by
    have : ((2 : ℤ) ^ K.toNat).natAbs = 2 ^ K.toNat := by simp
    rw [this] at h1
    have h3 : ((2 ^ K.toNat : ℕ) : ℝ) ≤ ((Q.eval M).natAbs : ℝ) := by exact_mod_cast h1
    rw [Nat.cast_natAbs] at h3
    simpa using h3
  have h4 : (2 : ℝ) ^ K ≤ (2 : ℝ) ^ K.toNat := by
    rw [← zpow_natCast]
    exact zpow_le_zpow_right₀ (by norm_num) (Int.self_le_toNat K)
  exact h4.trans (h2.trans (abs_eval_le Q n hn M))

theorem residueEscapeBound_holds : residueEscapeBound := by
  intro ρ p hp hp2 n K r ι P hdeg hv Q hQ hQr
  have hdQ := span_natDegree_le P n hdeg hQ
  have hvQ := span_v2Ge P ρ K hv hQ
  have hne : ∀ M : ℤ, (M : ZMod p) = r → Q.eval M ≠ 0 := by
    intro M hM h0
    apply hQr
    rw [← hM, evalModP_intCast, h0]
    simp
  refine ⟨hne, fun M hM hMρ => ?_⟩
  subst hMρ
  rw [aeval_intCast] at hvQ
  exact two_zpow_le K M Q n hdQ hvQ (hne M hM)

/-! Primitive division -/

theorem evalModP_C_mul (p : ℕ) (c : ℤ) (R : ℤ[X]) (x : ZMod p) :
    evalModP p (C c * R) x = (c : ZMod p) * evalModP p R x := by
  simp [evalModP]

theorem isUnit_odd_intCast (u : ℤ) (hu : ¬ (2 : ℤ) ∣ u) : IsUnit (u : ℤ_[2]) := by
  rw [PadicInt.isUnit_iff, PadicInt.norm_intCast_eq_one_iff]
  exact (Int.prime_two.irreducible.coprime_iff_not_dvd.mpr hu).symm

theorem v2Ge_div_aux (K : ℤ) (v : ℕ) (u : ℤ) (hodd : ¬ (2 : ℤ) ∣ u) (y : ℤ_[2])
    (h : v2Ge K (((2 ^ v * u : ℤ) : ℤ_[2]) * y)) : v2Ge (K - (v : ℤ)) y := by
  have hU := isUnit_odd_intCast u hodd
  unfold v2Ge at h ⊢
  by_cases hK : K ≤ v
  · have : (K - (v : ℤ)).toNat = 0 := by omega
    rw [this]; simp
  · have hsplit : K.toNat = (K - (v : ℤ)).toNat + v := by omega
    rw [hsplit, pow_add] at h
    have hc' : ((2 ^ v * u : ℤ) : ℤ_[2]) = (2 : ℤ_[2]) ^ v * (u : ℤ_[2]) := by push_cast; ring
    rw [hc', mul_assoc, mul_comm ((2 : ℤ_[2]) ^ v) _ ] at h
    have h2 : (2 : ℤ_[2]) ^ (K - (v : ℤ)).toNat ∣ (u : ℤ_[2]) * y := by
      refine (mul_dvd_mul_iff_right (pow_ne_zero v (two_ne_zero : (2 : ℤ_[2]) ≠ 0))).mp ?_
      simpa [mul_assoc] using h
    exact (hU.dvd_mul_left).mp h2

theorem v2Ge_div_content (K : ℤ) (c : ℤ) (hc : c ≠ 0) (y : ℤ_[2])
    (h : v2Ge K ((c : ℤ_[2]) * y)) : v2Ge (K - (padicValInt 2 c : ℤ)) y := by
  obtain ⟨u, hu⟩ := padicValInt_dvd (p := 2) c
  generalize hv : padicValInt 2 c = v at hu
  have hodd : ¬ (2 : ℤ) ∣ u := by
    rintro ⟨w, rfl⟩
    have h1 : ((2 : ℕ) : ℤ) ^ (v + 1) ∣ c := ⟨w, by rw [hu]; push_cast; ring⟩
    rw [padicValInt_dvd_iff (p := 2)] at h1
    rcases h1 with h0 | h0
    · exact hc h0
    · omega
  apply v2Ge_div_aux K v u hodd y
  have : (c : ℤ_[2]) = ((2 ^ v * u : ℤ) : ℤ_[2]) := by
    rw [hu]; push_cast; rfl
  rwa [this] at h

theorem primitiveDivision_holds : primitiveDivision := by
  intro p hp hp2 Q r hQr
  have hQ0 : Q ≠ 0 := by
    rintro rfl
    exact hQr (by simp [evalModP])
  have hc : Q.content ≠ 0 := fun h => hQ0 (content_eq_zero_iff.mp h)
  have hdecomp := eq_C_content_mul_primPart Q
  refine ⟨?_, fun ρ K hv => ?_⟩
  · intro h0
    apply hQr
    rw [hdecomp, evalModP_C_mul, h0, mul_zero]
  · rw [hdecomp, map_mul, aeval_C] at hv
    exact v2Ge_div_content K Q.content hc _ hv

/-! The coefficient norm is a seminorm -/

theorem norm1_nonneg (Q : ℤ[X]) : 0 ≤ norm1 Q :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem norm1_eq_sum_range (Q : ℤ[X]) (N : ℕ) (hN : Q.natDegree ≤ N) :
    norm1 Q = ∑ j ∈ Finset.range (N + 1), |Q.coeff j| := by
  unfold norm1
  refine Finset.sum_subset (fun j hj => ?_) (fun j _ hj => ?_)
  · exact Finset.mem_range.mpr (Nat.lt_succ_of_le ((le_natDegree_of_mem_supp j hj).trans hN))
  · simp [notMem_support_iff.mp hj]

theorem norm1_add_le (Q R : ℤ[X]) : norm1 (Q + R) ≤ norm1 Q + norm1 R := by
  set N := max Q.natDegree R.natDegree
  rw [norm1_eq_sum_range (Q + R) N ((natDegree_add_le Q R)),
    norm1_eq_sum_range Q N (le_max_left _ _), norm1_eq_sum_range R N (le_max_right _ _),
    ← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun j _ => by rw [coeff_add]; exact abs_add_le _ _

theorem norm1_smul (c : ℤ) (Q : ℤ[X]) : norm1 (c • Q) = |c| * norm1 Q := by
  rw [norm1_eq_sum_range (c • Q) Q.natDegree (natDegree_smul_le c Q),
    norm1_eq_sum_range Q Q.natDegree le_rfl, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [coeff_smul, smul_eq_mul, abs_mul]

theorem norm1_zero : norm1 (0 : ℤ[X]) = 0 := by simp [norm1]

theorem norm1_sum_le {ι : Type} (s : Finset ι) (Q : ι → ℤ[X]) :
    norm1 (∑ i ∈ s, Q i) ≤ ∑ i ∈ s, norm1 (Q i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [norm1_zero]
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (norm1_add_le _ _).trans (by linarith)


/-! A vector escaping a union of at most `p` hyperplanes -/

theorem card_kernel_le {p : ℕ} [Fact p.Prime] {κ : Type} [Fintype κ] [DecidableEq κ]
    (g : κ → ZMod p) (i0 : κ) (hg : g i0 ≠ 0) :
    (Finset.univ.filter fun c : κ → ZMod p => ∑ i, c i * g i = 0).card
      ≤ p ^ (Fintype.card κ - 1) := by
  classical
  calc (Finset.univ.filter fun c : κ → ZMod p => ∑ i, c i * g i = 0).card
      ≤ (Finset.univ : Finset ({j : κ // j ≠ i0} → ZMod p)).card := by
        refine Finset.card_le_card_of_injOn (fun c j => c j.1) (fun _ _ => Finset.mem_univ _) ?_
        intro c hc c' hc' hcc
        simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq] at hc hc'
        have hagree : ∀ j, j ≠ i0 → c j = c' j := fun j hj => congrFun hcc ⟨j, hj⟩
        have h1 : ∑ i, (c i - c' i) * g i = 0 := by
          simp only [sub_mul, Finset.sum_sub_distrib, hc, hc', sub_self]
        rw [Finset.sum_eq_single i0 (fun j _ hj => by rw [hagree j hj, sub_self, zero_mul])
          (fun h => absurd (Finset.mem_univ _) h)] at h1
        have h2 : c i0 - c' i0 = 0 := (mul_eq_zero.mp h1).resolve_right hg
        funext j
        by_cases hj : j = i0
        · subst hj; exact sub_eq_zero.mp h2
        · exact hagree j hj
    _ = p ^ (Fintype.card κ - 1) := by
        rw [Finset.card_univ, Fintype.card_fun, ZMod.card]
        congr 1
        exact Set.card_ne_eq i0


theorem exists_escaping_vector {p : ℕ} [hp : Fact p.Prime] {κ : Type} [Fintype κ] [DecidableEq κ]
    (f : κ → ZMod p → ZMod p) (hcov : ∀ x, ∃ i, f i x ≠ 0) :
    ∃ c : κ → ZMod p, ∀ x, ∑ i, c i * f i x ≠ 0 := by
  by_contra hno
  push Not at hno
  choose i0 hi0 using hcov
  set B : ZMod p → Finset (κ → ZMod p) :=
    fun x => Finset.univ.filter fun c => ∑ i, c i * f i x = 0 with hB
  have hBcard : ∀ x, (B x).card ≤ p ^ (Fintype.card κ - 1) :=
    fun x => card_kernel_le (fun i => f i x) (i0 x) (hi0 x)
  have h0mem : ∀ x, (0 : κ → ZMod p) ∈ B x := fun x => by simp [hB]
  have hsub : (Finset.univ.erase (0 : κ → ZMod p)) ⊆ Finset.univ.biUnion fun x => (B x).erase 0 := by
    intro c hc
    obtain ⟨x, hx⟩ := hno c
    rw [Finset.mem_biUnion]
    exact ⟨x, Finset.mem_univ _, Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hc).1, by simp [hB, hx]⟩⟩
  have hle := (Finset.card_le_card hsub).trans Finset.card_biUnion_le
  have hd : 1 ≤ Fintype.card κ := by
    exact Fintype.card_pos_iff.mpr ⟨i0 0⟩
  obtain ⟨e, he⟩ : ∃ e, Fintype.card κ = e + 1 := ⟨Fintype.card κ - 1, by omega⟩
  have hp2 : 2 ≤ p := hp.out.two_le
  have hpe : 1 ≤ p ^ e := Nat.one_le_pow _ _ hp.out.pos
  have hl : (Finset.univ.erase (0 : κ → ZMod p)).card = p ^ (e + 1) - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fun,
      ZMod.card, he]
  have hr : ∑ x : ZMod p, ((B x).erase 0).card ≤ p * (p ^ e - 1) := by
    calc ∑ x : ZMod p, ((B x).erase 0).card ≤ ∑ _x : ZMod p, (p ^ e - 1) := by
          refine Finset.sum_le_sum fun x _ => ?_
          rw [Finset.card_erase_of_mem (h0mem x)]
          have := hBcard x
          rw [he] at this
          simp only [Nat.add_sub_cancel] at this
          omega
      _ = p * (p ^ e - 1) := by rw [Finset.sum_const, Finset.card_univ, ZMod.card, smul_eq_mul]
  rw [hl] at hle
  have hmul : p * (p ^ e - 1) + p = p ^ (e + 1) := by
    rw [pow_succ, Nat.mul_sub, mul_comm (p ^ e) p, Nat.mul_one]
    have : p ≤ p * p ^ e := Nat.le_mul_of_pos_right _ hpe
    omega
  omega


/-! The escaping combination of bounded norm -/

theorem evalModP_sum_smul {p : ℕ} {ι : Type} (s : Finset ι) (c : ι → ℤ) (P : ι → ℤ[X])
    (x : ZMod p) :
    evalModP p (∑ i ∈ s, c i • P i) x = ∑ i ∈ s, (c i : ZMod p) * evalModP p (P i) x := by
  simp [evalModP, Polynomial.eval_finsetSum, Polynomial.map_sum]

theorem escapingCombination_holds : escapingCombination := by
  classical
  intro p hp hp2 ι _ P B hcov hB
  have : Fact p.Prime := ⟨hp⟩
  choose g hg using hcov
  set S : Finset ι := Finset.univ.image g with hS
  have hScard : S.card ≤ p := by
    have := Finset.card_image_le (s := (Finset.univ : Finset (ZMod p))) (f := g)
    simpa [ZMod.card] using this
  obtain ⟨c, hc⟩ := exists_escaping_vector (κ := S) (fun i x => evalModP p (P i.1) x)
    (fun x => ⟨⟨g x, Finset.mem_image_of_mem g (Finset.mem_univ x)⟩, hg x⟩)
  set c0 : ι → ZMod p := fun i => if h : i ∈ S then c ⟨i, h⟩ else 0 with hc0
  have hc0out : ∀ i, i ∉ S → c0 i = 0 := fun i hi => by simp [hc0, hi]
  refine ⟨fun i => (c0 i).valMinAbs, fun x => ?_, ?_⟩
  · rw [evalModP_sum_smul]
    simp only [ZMod.coe_valMinAbs]
    rw [← Finset.sum_subset (Finset.subset_univ S) (fun i _ hi => by rw [hc0out i hi, zero_mul]),
      ← Finset.sum_coe_sort S]
    simpa [hc0] using hc x
  · obtain ⟨k, hk⟩ := hp.odd_of_ne_two hp2
    have hbd : ∀ i, (|((c0 i).valMinAbs : ℤ)| : ℝ) ≤ ((p : ℝ) - 1) / 2 := by
      intro i
      have h1 := ZMod.natAbs_valMinAbs_le (c0 i)
      have h2 : ((c0 i).valMinAbs.natAbs : ℝ) ≤ ((p / 2 : ℕ) : ℝ) := by exact_mod_cast h1
      have h3 : ((p / 2 : ℕ) : ℝ) = (p - 1) / 2 := by
        have : p / 2 = k := by omega
        rw [this]
        have : (p : ℝ) = 2 * k + 1 := by exact_mod_cast hk
        linarith
      rw [Nat.cast_natAbs] at h2
      simpa [h3] using h2
    have hB0 : 0 ≤ B := le_trans (by exact_mod_cast norm1_nonneg (P (g 0))) (hB (g 0))
    have hp1 : (1 : ℝ) ≤ p := by exact_mod_cast hp.one_lt.le
    have hterm : ∀ i, ((norm1 ((c0 i).valMinAbs • P i) : ℤ) : ℝ)
        ≤ if i ∈ S then ((p : ℝ) - 1) / 2 * B else 0 := by
      intro i
      split_ifs with hi
      · rw [norm1_smul]
        push_cast
        exact mul_le_mul (hbd i) (hB i) (by exact_mod_cast norm1_nonneg (P i))
          (by linarith)
      · rw [hc0out i hi]
        simp [norm1_zero]
    calc ((norm1 (∑ i, (c0 i).valMinAbs • P i) : ℤ) : ℝ)
        ≤ ((∑ i, norm1 ((c0 i).valMinAbs • P i) : ℤ) : ℝ) := by
          exact_mod_cast norm1_sum_le Finset.univ _
      _ ≤ ∑ i, (if i ∈ S then ((p : ℝ) - 1) / 2 * B else 0) := by
          push_cast
          exact Finset.sum_le_sum fun i _ => hterm i
      _ = S.card * (((p : ℝ) - 1) / 2 * B) := by
          rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.univ_inter,
            Finset.sum_const, nsmul_eq_mul]
      _ ≤ p * (((p : ℝ) - 1) / 2 * B) := by
          have : (0 : ℝ) ≤ ((p : ℝ) - 1) / 2 * B := by
            apply mul_nonneg _ hB0; linarith
          exact mul_le_mul_of_nonneg_right (by exact_mod_cast hScard) this
      _ = (p : ℝ) * ((p : ℝ) - 1) * B / 2 := by ring


theorem claim : statement :=
  ⟨residueEscapeBound_holds, escapingCombination_holds, primitiveDivision_holds⟩

end Collatz.L3662
