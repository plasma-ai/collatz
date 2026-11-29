/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/FiniteLeft.lean -- the left-inverse
certificate of the finite `T = 255` leg of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The table `F2big` is the product of the two windows of `epsilon` modulo `3` (`F2_ok`, by
  kernel evaluation); the stack `Smat` of the contact matrix over twice the forbidden-row map
  has the left inverse `L2m` modulo `3` (`cert2_ok`, `hcert2`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.FiniteRight

namespace Collatz.L11745

/-- The packed rows `epsilon_(156+a+255-t)`, `t < 156`. -/
def rowsF : List ℕ := (List.range 99).map fun a => packN (fun t => epsDig (156 + a + 255 - t)) 156

/-- The packed reversed columns `epsilon_(155-t+255-j)`, `t < 156`. -/
def colsF : List ℕ :=
  (List.range 157).map fun j => packRev (fun t => epsDig (155 - t + 255 - j)) 156

theorem F2_ok : chkAll 156 (fun a j => dig3 F2big (a * 157 + j)) colsF 0 rowsF = true := by
  decide +kernel

theorem F2_sum (a j : ℕ) (ha : a < 99) (hj : j < 157) :
    (∑ t ∈ Finset.range 156, epsDig (156 + a + 255 - t) * epsDig (155 - t + 255 - j)) % 3 =
      dig3 F2big (a * 157 + j) := by
  have h := chkAll_spec 156 (fun a j => dig3 F2big (a * 157 + j)) colsF rowsF 0 F2_ok a
    (by simpa [rowsF] using ha) j (by simpa [colsF] using hj)
  rw [rowsF, colsF, getD_map_range 99 _ a ha, getD_map_range 157 _ j hj,
    kdot_spec _ _ 156 (by norm_num) (fun t => epsDig_le _) (fun t => epsDig_le _)
      (by unfold bs; norm_num)] at h
  simpa using h

/-- Twice the forbidden-row map: the product of the two windows of `epsilon`, over `Z`. -/
def F2int (a j : ℕ) : ℤ :=
  ∑ t : Fin 157, eps255 (156 + a + 255 - t) * (if t.val < 156 then eps255 (155 - t + 255 - j) else 0)

theorem F2int_zmod (a j : ℕ) (ha : a < 99) (hj : j < 157) :
    ((F2int a j : ℤ) : ZMod 3) = (dig3 F2big (a * 157 + j) : ℕ) := by
  rw [← F2_sum a j ha hj, ZMod.natCast_mod]
  unfold F2int
  push_cast
  have key : ∀ t : Fin 157, ((eps255 (156 + a + 255 - t) : ℤ) : ZMod 3) *
      (if t.val < 156 then ((eps255 (155 - t + 255 - j) : ℤ) : ZMod 3) else 0) =
      (fun n : ℕ => if n < 156 then ((epsDig (156 + a + 255 - n) : ℕ) : ZMod 3) *
        ((epsDig (155 - n + 255 - j) : ℕ) : ZMod 3) else 0) t.val := by
    intro t
    by_cases ht : t.val < 156
    · simp only [ht, if_true, eps255_zmod]
    · simp only [ht, if_false, mul_zero]
  simp_rw [key]
  rw [Fin.sum_univ_eq_sum_range (fun n : ℕ => if n < 156 then ((epsDig (156 + a + 255 - n) : ℕ) :
    ZMod 3) * ((epsDig (155 - n + 255 - j) : ℕ) : ZMod 3) else 0) 157, Finset.sum_range_succ]
  have h156 : ¬ ((156 : ℕ) < 156) := lt_irrefl _
  simp only [h156, if_false, add_zero]
  refine Finset.sum_congr rfl fun n hn => ?_
  rw [if_pos (Finset.mem_range.mp hn)]

/-- The digit of the stack of the contact matrix over `F2`, row `c < 198`, column `j`. -/
def sdig (c j : ℕ) : ℕ :=
  if c < 99 then epsDig (156 + c - j) else dig3 F2big ((c - 99) * 157 + j)

theorem sdig_le (c j : ℕ) : sdig c j ≤ 2 := by
  unfold sdig
  split_ifs
  · exact epsDig_le _
  · exact dig3_le _ _

/-- The stack of the contact matrix over twice the forbidden-row map, over `Z`. -/
def Smat : Matrix (Fin 198) (Fin 157) ℤ :=
  Matrix.of fun c j => if c.val < 99 then eps255 (156 + c - j) else F2int (c.val - 99) j

/-- The packed reversed columns of the stack. -/
def colsS : List ℕ := (List.range 157).map fun j => packRev (fun c => sdig c j) 198

/-- The packed rows of the left inverse. -/
def rowsL2 : List ℕ :=
  (List.range 157).map fun i => packN (fun c => dig3 bigL2 (i * 198 + c)) 198

theorem cert2_ok : chkAll 198 (fun i j => if i = j then 1 else 0) colsS 0 rowsL2 = true := by
  decide +kernel

theorem cert2_sum (i j : ℕ) (hi : i < 157) (hj : j < 157) :
    (∑ c ∈ Finset.range 198, dig3 bigL2 (i * 198 + c) * sdig c j) % 3 =
      if i = j then 1 else 0 := by
  have h := chkAll_spec 198 (fun i j => if i = j then 1 else 0) colsS rowsL2 0 cert2_ok i
    (by simpa [rowsL2] using hi) j (by simpa [colsS] using hj)
  rw [rowsL2, colsS, getD_map_range 157 _ i hi, getD_map_range 157 _ j hj,
    kdot_spec _ _ 198 (by norm_num) (fun t => dig3_le _ _) (fun t => sdig_le _ _)
      (by unfold bs; norm_num)] at h
  simpa using h

/-- The left inverse modulo `3`, over `Z`. -/
def L2m : Matrix (Fin 157) (Fin 198) ℤ := Matrix.of fun i c => (dig3 bigL2 (i * 198 + c) : ℤ)

theorem Smat_zmod (c : Fin 198) (j : Fin 157) : ((Smat c j : ℤ) : ZMod 3) = (sdig c j : ℕ) := by
  unfold Smat sdig
  simp only [Matrix.of_apply]
  by_cases hc : c.val < 99
  · simp only [hc, if_true, eps255_zmod]
  · simp only [hc, if_false]
    have : c.val - 99 < 99 := by have := c.2; omega
    exact F2int_zmod _ _ this j.2

theorem hcert2 : (L2m * Smat).map (Int.castRingHom (ZMod 3)) = 1 := by
  ext i j
  rw [Matrix.map_apply, Matrix.mul_apply, map_sum, Matrix.one_apply]
  have e : ∀ c : Fin 198, (Int.castRingHom (ZMod 3)) (L2m i c * Smat c j) =
      ((dig3 bigL2 (i * 198 + c) * sdig c j : ℕ) : ZMod 3) := by
    intro c
    simp only [L2m, Matrix.of_apply, map_mul, eq_intCast, Smat_zmod]
    push_cast
    rfl
  simp_rw [e]
  rw [Fin.sum_univ_eq_sum_range (fun c => ((dig3 bigL2 (i * 198 + c) * sdig c j : ℕ) : ZMod 3))
    198, ← Nat.cast_sum]
  have h := cert2_sum i j i.2 j.2
  rw [← ZMod.natCast_mod, h]
  by_cases hij : (i : ℕ) = j
  · have : i = j := Fin.ext hij
    simp [this]
  · have : i ≠ j := fun e => hij (by rw [e])
    simp [hij, this]

end Collatz.L11745
