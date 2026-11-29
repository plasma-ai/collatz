/-
Collatz/ModelsComputation/L11433_CompleteScalarGluing/Proof.lean -- proof of
claim L11433.

Wiki claim: wiki/theory/models_computation/burst_compression/L11433_complete_scalar_gluing
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Single pivot (`pivot_lift`): for a kernel vector `r`, the vector
  `det(A_B) r - ext(adj(A_B) A r)` (the adjugate part supported on the
  pivot columns, `extendVec`) lies in `ker A` over `ℤ[Y]`, because
  `A_B adj(A_B) = det(A_B)`; its entries are `r`-combinations of the
  determinant and the one-column replacement minors (`cramer_entry`), so
  dividing by `f` gives an integral kernel vector `T_i(r)` of degree at
  most `L_i` with `s^{L_i} T_i(r)(q) = d_i r`.
* Gluing (`glue`): with Bezout coefficients `b_i` for `gcd_i d_i = g`
  (`Finset.gcd_eq_sum_mul`) and `ℓ` with `s ℓ(q) = 1` (`ell`, `s_mul_ell`),
  `R = sum_i b_i ℓ^(L-L_i) T_i(r)` has degree at most `L` and
  `s^L R(q) = g r`.
* Reverse inclusion (`lifts_integral`, `lifts_subset_kerInt`): an evaluated
  degree-`L` integral kernel vector is an integer vector of `ker A(q)`,
  giving equality for `g = 1`; for odd `g` the coordinates of `g r` and `r`
  have the same parity (`claim`).
-/
import Collatz.ModelsComputation.L11433_CompleteScalarGluing.Statement
import Mathlib

namespace Collatz.L11433

open Polynomial Matrix

/-- extension of a vector on the pivot columns to all columns -/
noncomputable def extendVec {n m : ℕ} (B : Fin n → Fin m) (w : Fin n → ℤ[X]) : Fin m → ℤ[X] :=
  fun k => ∑ j, if B j = k then w j else 0

theorem mulVec_extendVec {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (B : Fin n → Fin m)
    (w : Fin n → ℤ[X]) :
    A *ᵥ extendVec B w = (A.submatrix id B) *ᵥ w := by
  funext a
  simp only [mulVec, dotProduct, extendVec, Matrix.submatrix_apply, id]
  simp_rw [Finset.mul_sum]
  refine Eq.trans Finset.sum_comm ?_
  refine Finset.sum_congr rfl fun j _ => ?_
  simp

theorem cramer_entry {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (B : Fin n → Fin m)
    (r : Fin m → ℤ) (j : Fin n) :
    ((A.submatrix id B).adjugate *ᵥ (A *ᵥ fun k => C (r k))) j =
      ∑ k, C (r k) * ((A.submatrix id B).updateCol j (fun a => A a k)).det := by
  have h : ∀ k, ((A.submatrix id B).updateCol j (fun a => A a k)).det =
      ((A.submatrix id B).adjugate *ᵥ (fun a => A a k)) j := by
    intro k
    rw [← Matrix.cramer_eq_adjugate_mulVec, Matrix.cramer_apply]
  have h2 : (A *ᵥ fun k => C (r k)) = ∑ k, C (r k) • (fun a => A a k) := by
    funext a
    simp [mulVec, dotProduct, Finset.sum_apply, mul_comm]
  simp_rw [h]
  rw [h2, Matrix.mulVec_sum]
  simp [Finset.sum_apply, mulVec_smul]

theorem pivot_lift {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (B : Fin n ↪o Fin m)
    (f : ℤ[X]) (Li : ℕ) (q : ℚ) (hf : aeval q f ≠ 0) (hq : quotients A B f Li)
    (r : Fin m → ℤ) (hr : (A.map (aeval q)) *ᵥ (fun k => (r k : ℚ)) = 0) :
    ∃ Q : Fin m → ℤ[X], A *ᵥ Q = 0 ∧ (∀ k, (Q k).natDegree ≤ Li) ∧
      ∀ k, aeval q f * aeval q (Q k) = aeval q (A.submatrix id B).det * (r k : ℚ) := by
  obtain ⟨⟨PD, hPD, hdD⟩, hP⟩ := hq
  choose P hPe hPd using hP
  have hf0 : f ≠ 0 := fun h => hf (by simp [h])
  set M := A.submatrix id (⇑B) with hM
  set w : Fin n → ℤ[X] := M.adjugate *ᵥ (A *ᵥ fun k => C (r k)) with hw
  let Q : Fin m → ℤ[X] := fun k =>
    PD * C (r k) - extendVec B (fun j => ∑ k', C (r k') * P j k') k
  have hfQ : ∀ k, f * Q k = M.det * C (r k) - extendVec B w k := by
    intro k
    simp only [Q, mul_sub, extendVec, Finset.mul_sum]
    congr 1
    · rw [hPD]; ring
    · refine Finset.sum_congr rfl fun j _ => ?_
      by_cases h : B j = k
      · simp only [h, ite_true]
        rw [hw, cramer_entry, Finset.mul_sum]
        refine Finset.sum_congr rfl fun k' _ => ?_
        have := hPe j k'
        rw [hM] at this
        rw [this]; ring
      · simp [h]
  have hAR : A *ᵥ (fun k => f * Q k) = 0 := by
    have h1 : (fun k => f * Q k) =
        (M.det • fun k => C (r k)) - extendVec B w := by
      funext k; rw [hfQ]; simp
    rw [h1, mulVec_sub, mulVec_extendVec, hw, mulVec_smul]
    have : M *ᵥ (M.adjugate *ᵥ (A *ᵥ fun k => C (r k))) = M.det • (A *ᵥ fun k => C (r k)) := by
      rw [mulVec_mulVec, mul_adjugate, Matrix.smul_mulVec, Matrix.one_mulVec]
    rw [this]
    simp
  have hAQ : A *ᵥ Q = 0 := by
    have : A *ᵥ (fun k => f * Q k) = f • (A *ᵥ Q) := by
      rw [← mulVec_smul]; rfl
    rw [this] at hAR
    funext a
    have := congrFun hAR a
    simpa [hf0] using this
  have hev : ∀ j, aeval q (w j) = 0 := by
    intro j
    have hAv : ∀ a, aeval q ((A *ᵥ fun k => C (r k)) a) = 0 := by
      intro a
      have := congrFun hr a
      simpa [mulVec, dotProduct, map_sum] using this
    change aeval q (∑ a, M.adjugate j a * (A *ᵥ fun k => C (r k)) a) = 0
    rw [map_sum]
    exact Finset.sum_eq_zero fun a _ => by rw [map_mul, hAv a, mul_zero]
  refine ⟨Q, hAQ, ?_, ?_⟩
  · intro k
    refine natDegree_sub_le _ _ |>.trans (max_le ?_ ?_)
    · exact (natDegree_mul_le.trans (by simpa using hdD))
    · refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
      split_ifs
      · refine natDegree_sum_le_of_forall_le _ _ fun k' _ => ?_
        exact (natDegree_mul_le.trans (by simpa using hPd j k'))
      · simp
  · intro k
    have := congrArg (aeval q) (hfQ k)
    simp only [map_mul, map_sub] at this
    rw [this]
    have : aeval q (extendVec B w k) = 0 := by
      simp only [extendVec, map_sum]
      refine Finset.sum_eq_zero fun j _ => ?_
      split_ifs
      · exact hev j
      · simp
    simp [this]

/-- The polynomial `ℓ(Y)` with `s ℓ(8/s) = 1`. -/
noncomputable def ell (s : ℕ) : ℤ[X] := if s = 9 then 1 - X else 1 - C 3 * X

theorem natDegree_ell (s : ℕ) : (ell s).natDegree ≤ 1 := by
  unfold ell
  split_ifs
  · exact (natDegree_sub_le _ _).trans (by simp)
  · exact (natDegree_sub_le _ _).trans (max_le (by simp) (natDegree_C_mul_le _ _ |>.trans (by simp)))

theorem s_mul_ell (s : ℕ) (hs : s = 9 ∨ s = 25) :
    (s : ℚ) * aeval ((8 : ℚ) / s) (ell s) = 1 := by
  unfold ell
  rcases hs with rfl | rfl
  · simp; norm_num
  · simp [map_ofNat]; norm_num

theorem glue {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (s : ℕ) (hs : s = 9 ∨ s = 25)
    {ι : Type} [Fintype ι] (Ls : ι → ℕ) (L : ℕ) (hL : ∀ i, Ls i ≤ L)
    (Q : ι → Fin m → ℤ[X]) (d b : ι → ℤ) (g : ℤ) (hg : ∑ i, b i * d i = g)
    (r : Fin m → ℤ) (hA : ∀ i, A *ᵥ Q i = 0) (hdeg : ∀ i k, (Q i k).natDegree ≤ Ls i)
    (hev : ∀ i k, (s : ℚ) ^ Ls i * aeval ((8 : ℚ) / s) (Q i k) = (d i : ℚ) * (r k : ℚ)) :
    ∃ R : Fin m → ℤ[X], A *ᵥ R = 0 ∧ (∀ k, (R k).natDegree ≤ L) ∧
      ∀ k, (s : ℚ) ^ L * aeval ((8 : ℚ) / s) (R k) = (g : ℚ) * (r k : ℚ) := by
  refine ⟨∑ i, (C (b i) * ell s ^ (L - Ls i)) • Q i, ?_, ?_, ?_⟩
  · rw [mulVec_sum]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [mulVec_smul, hA, smul_zero]
  · intro k
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    refine natDegree_sum_le_of_forall_le _ _ fun i _ => ?_
    refine natDegree_mul_le.trans ?_
    have h1 : (C (b i) * ell s ^ (L - Ls i)).natDegree ≤ L - Ls i :=
      natDegree_mul_le.trans (by
        simp only [natDegree_C, zero_add]
        exact (natDegree_pow_le).trans (by
          have := natDegree_ell s
          nlinarith))
    have := hdeg i k
    have := hL i
    omega
  · intro k
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, map_sum, map_mul, map_pow,
      Finset.mul_sum]
    rw [← hg]
    push_cast
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    have h1 : (s : ℚ) ^ L = (s : ℚ) ^ Ls i * (s : ℚ) ^ (L - Ls i) := by
      rw [← pow_add]; congr 1; have := hL i; omega
    have h2 := hev i k
    have h3 := s_mul_ell s hs
    have : (s : ℚ) ^ (L - Ls i) * aeval ((8 : ℚ) / s) (ell s) ^ (L - Ls i) = 1 := by
      rw [← mul_pow, h3, one_pow]
    simp only [eq_intCast, map_intCast]
    calc (s : ℚ) ^ L * ((b i : ℚ) * aeval ((8:ℚ)/s) (ell s) ^ (L - Ls i) *
          aeval ((8:ℚ)/s) (Q i k))
        = (b i : ℚ) * ((s : ℚ) ^ (L - Ls i) * aeval ((8 : ℚ) / s) (ell s) ^ (L - Ls i)) *
          ((s : ℚ) ^ Ls i * aeval ((8:ℚ)/s) (Q i k)) := by rw [h1]; ring
      _ = _ := by rw [this, h2]; ring

theorem lifts_integral (s : ℕ) (hs0 : s ≠ 0) (L : ℕ) (p : ℤ[X]) (hp : p.natDegree ≤ L) :
    ∃ z : ℤ, (s : ℚ) ^ L * aeval ((8 : ℚ) / s) p = z := by
  refine ⟨∑ i ∈ Finset.range (L + 1), p.coeff i * 8 ^ i * (s : ℤ) ^ (L - i), ?_⟩
  rw [aeval_eq_sum_range' (Nat.lt_succ_of_le hp), Finset.mul_sum]
  push_cast
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : i ≤ L := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  have h1 : (s : ℚ) ^ L = (s : ℚ) ^ i * (s : ℚ) ^ (L - i) := by
    rw [← pow_add]; congr 1; omega
  have hs : (s : ℚ) ≠ 0 := by exact_mod_cast hs0
  rw [h1, zsmul_eq_mul, div_pow]
  field_simp

theorem lifts_subset_kerInt {n m : ℕ} (A : Matrix (Fin n) (Fin m) ℤ[X]) (s : ℕ) (hs0 : s ≠ 0)
    (L : ℕ) : lifts A s L ⊆ kerInt A s := by
  rintro v ⟨R, hRA, hRd, rfl⟩
  choose z hz using fun k => lifts_integral s hs0 L (R k) (hRd k)
  refine ⟨z, ?_, ?_⟩
  · have h1 : (fun k => (z k : ℚ)) = ((s : ℚ) ^ L) • (fun k => aeval ((8 : ℚ) / s) (R k)) := by
      funext k; simp [hz k]
    rw [h1, mulVec_smul]
    have h2 : (A.map (aeval ((8 : ℚ) / s))) *ᵥ (fun k => aeval ((8 : ℚ) / s) (R k)) = 0 := by
      funext a
      have := RingHom.map_mulVec (aeval ((8 : ℚ) / s)).toRingHom A R a
      simp only [hRA, Pi.zero_apply, map_zero] at this
      exact this.symm
    rw [h2, smul_zero]
  · funext k; exact (hz k)

theorem claim : statement := by
  intro n m A s hnm hs ι _ B f Ls hf hq d hd hne g L hg hgpos hL
  have hs0 : s ≠ 0 := by rcases hs with rfl | rfl <;> norm_num
  obtain ⟨b, hb⟩ := Finset.gcd_eq_sum_mul Finset.univ d
  have hbg : ∑ i, b i * d i = g := by
    rw [hg, hb]; exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  have hLs : ∀ i, Ls i ≤ L := fun i => by rw [hL]; exact Finset.le_sup (f := Ls) (Finset.mem_univ i)
  have key : ∀ r : Fin m → ℤ, (A.map (aeval ((8 : ℚ) / s))) *ᵥ (fun k => (r k : ℚ)) = 0 →
      ∃ R : Fin m → ℤ[X], A *ᵥ R = 0 ∧ (∀ k, (R k).natDegree ≤ L) ∧
        ∀ k, (s : ℚ) ^ L * aeval ((8 : ℚ) / s) (R k) = (g : ℚ) * (r k : ℚ) := by
    intro r hr
    have := fun i => pivot_lift A (B i) (f i) (Ls i) ((8 : ℚ) / s) (hf i) (hq i) r hr
    choose Q hQA hQd hQe using this
    refine glue A s hs Ls L hLs Q d b g hbg r hQA hQd fun i k => ?_
    have hfi := hf i
    rw [hd i]
    rw [div_mul_eq_mul_div, eq_div_iff hfi]
    linear_combination ((s : ℚ) ^ Ls i) * hQe i k
  refine ⟨?_, ?_, ?_⟩
  · rintro v ⟨r, hr, rfl⟩
    obtain ⟨R, hRA, hRd, hRe⟩ := key r hr
    refine ⟨R, hRA, hRd, ?_⟩
    funext k
    simp [hRe k]
  · intro hg1
    refine Set.Subset.antisymm (lifts_subset_kerInt A s hs0 L) ?_
    rintro v ⟨r, hr, rfl⟩
    obtain ⟨R, hRA, hRd, hRe⟩ := key r hr
    refine ⟨R, hRA, hRd, ?_⟩
    funext k
    rw [hRe k, hg1]; simp
  · intro hodd r hr
    obtain ⟨R, hRA, hRd, hRe⟩ := key r hr
    refine ⟨R, fun k => g * r k, hRA, hRd, fun k => ?_, fun k => ?_, fun k => ?_⟩
    · rw [hRe k]; push_cast; rfl
    · push_cast; rfl
    · rw [Int.odd_mul]; exact ⟨fun h => h.2, fun h => ⟨hodd, h⟩⟩

end Collatz.L11433
