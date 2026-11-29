/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/FiniteRight.lean -- the right-
inverse certificate of the finite `T = 255` leg of claim L11745.

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.

Proof route:

* The table `epsTab` codes `eps255` (`epsOK_true`, by kernel evaluation).
* The packed rows of the contact matrix and packed columns of the right inverse modulo `3`
  satisfy the product check (`cert1_ok`, by kernel evaluation), which `kdot_spec` turns into
  the matrix identity `contactInt * L1m = 1` modulo `3` (`hcert1`).
-/
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Statement
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.Kron
import Collatz.G1Tower.L11745_OneFlipPartnerDefect.FiniteData

namespace Collatz.L11745

/-- The digit code of `epsilon_n`: `1` for `+1`, `2` for `-1`. -/
def epsDig (n : ℕ) : ℕ := (epsTab / 4 ^ (n % 255)) % 4

/-- The digit `k` of `D` in base `3`. -/
def dig3 (D k : ℕ) : ℕ := (D / 3 ^ k) % 3

/-- The table `epsTab` codes `eps255`. -/
def epsOK : Bool := (List.range 255).all fun r =>
  (decide (eps255 r = 1) && epsDig r == 1) || (decide (eps255 r = -1) && epsDig r == 2)

theorem epsOK_true : epsOK = true := by decide +kernel

theorem eps_cases (n : ℕ) :
    (eps255 n = 1 ∧ epsDig n = 1) ∨ (eps255 n = -1 ∧ epsDig n = 2) := by
  have h := epsOK_true
  unfold epsOK at h
  rw [List.all_eq_true] at h
  have hr : n % 255 < 255 := Nat.mod_lt _ (by norm_num)
  have := h (n % 255) (List.mem_range.mpr hr)
  have e1 : eps255 n = eps255 (n % 255) := by simp [eps255, Nat.mod_mod]
  have e2 : epsDig n = epsDig (n % 255) := by simp [epsDig, Nat.mod_mod]
  rw [e1, e2]
  simpa [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] using this

theorem epsDig_le (n : ℕ) : epsDig n ≤ 2 := by
  rcases eps_cases n with ⟨-, h⟩ | ⟨-, h⟩ <;> omega

theorem eps255_zmod (n : ℕ) : ((eps255 n : ℤ) : ZMod 3) = (epsDig n : ℕ) := by
  rcases eps_cases n with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h1, h2]; simp
  · rw [h1, h2]; push_cast; decide

theorem dig3_le (D k : ℕ) : dig3 D k ≤ 2 := by
  have := Nat.mod_lt (D / 3 ^ k) (show 0 < 3 by norm_num)
  unfold dig3; omega

/-- Row check of a product of packed vectors modulo `3` against the expected table `exp`. -/
def chkRow (n : ℕ) (exp : ℕ → ℕ → ℕ) (r i : ℕ) : ℕ → List ℕ → Bool
  | _, [] => true
  | j, c :: cs => (kdot r c n % 3 == exp i j) && chkRow n exp r i (j + 1) cs

/-- Check of all products of packed rows against packed columns. -/
def chkAll (n : ℕ) (exp : ℕ → ℕ → ℕ) (cols : List ℕ) : ℕ → List ℕ → Bool
  | _, [] => true
  | i, r :: rs => chkRow n exp r i 0 cols && chkAll n exp cols (i + 1) rs

theorem chkRow_spec (n : ℕ) (exp : ℕ → ℕ → ℕ) (r i : ℕ) :
    ∀ (cs : List ℕ) (j0 : ℕ), chkRow n exp r i j0 cs = true →
      ∀ j < cs.length, kdot r (cs.getD j 0) n % 3 = exp i (j0 + j)
  | [], _, _, j, hj => by simp at hj
  | c :: cs, j0, h, j, hj => by
    simp only [chkRow, Bool.and_eq_true, beq_iff_eq] at h
    cases j with
    | zero => simpa using h.1
    | succ j =>
      have := chkRow_spec n exp r i cs (j0 + 1) h.2 j (by simpa using hj)
      simpa [Nat.add_assoc, Nat.add_comm 1 j] using this

theorem chkAll_spec (n : ℕ) (exp : ℕ → ℕ → ℕ) (cols : List ℕ) :
    ∀ (rs : List ℕ) (i0 : ℕ), chkAll n exp cols i0 rs = true →
      ∀ i < rs.length, ∀ j < cols.length,
        kdot (rs.getD i 0) (cols.getD j 0) n % 3 = exp (i0 + i) j
  | [], _, _, i, hi => by simp at hi
  | r :: rs, i0, h, i, hi => by
    simp only [chkAll, Bool.and_eq_true] at h
    intro j hj
    cases i with
    | zero =>
      have := chkRow_spec n exp r i0 cols 0 h.1 j hj
      simpa using this
    | succ i =>
      have := chkAll_spec n exp cols rs (i0 + 1) h.2 i (by simpa using hi) j hj
      simpa [Nat.add_assoc, Nat.add_comm 1 i] using this

/-- The packed rows of the contact matrix. -/
def rowsA : List ℕ := (List.range 99).map fun i => packN (fun t => epsDig (156 + i - t)) 157

/-- The packed reversed columns of the right inverse. -/
def colsL1 : List ℕ :=
  (List.range 99).map fun j => packRev (fun t => dig3 bigL1 (t * 99 + j)) 157

theorem cert1_ok : chkAll 157 (fun i j => if i = j then 1 else 0) colsL1 0 rowsA = true := by
  decide +kernel

theorem getD_map_range (m : ℕ) (f : ℕ → ℕ) (i : ℕ) (hi : i < m) :
    ((List.range m).map f).getD i 0 = f i := by
  simp [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi]

theorem cert1_sum (i j : ℕ) (hi : i < 99) (hj : j < 99) :
    (∑ t ∈ Finset.range 157, epsDig (156 + i - t) * dig3 bigL1 (t * 99 + j)) % 3 =
      if i = j then 1 else 0 := by
  have h := chkAll_spec 157 (fun i j => if i = j then 1 else 0) colsL1 rowsA 0 cert1_ok i
    (by simpa [rowsA] using hi) j (by simpa [colsL1] using hj)
  rw [rowsA, colsL1, getD_map_range 99 _ i hi, getD_map_range 99 _ j hj,
    kdot_spec _ _ 157 (by norm_num) (fun t => epsDig_le _) (fun t => dig3_le _ _)
      (by unfold bs; norm_num)] at h
  simpa using h

/-- The contact matrix at `T = 255`, `h = 156`, over `Z`. -/
def contactInt : Matrix (Fin 99) (Fin 157) ℤ := Matrix.of fun a j => eps255 (156 + a - j)

/-- The right inverse modulo `3`, over `Z`. -/
def L1m : Matrix (Fin 157) (Fin 99) ℤ := Matrix.of fun t j => (dig3 bigL1 (t * 99 + j) : ℤ)

theorem hcert1 : (contactInt * L1m).map (Int.castRingHom (ZMod 3)) = 1 := by
  ext i j
  rw [Matrix.map_apply, Matrix.mul_apply, map_sum, Matrix.one_apply]
  have e : ∀ t : Fin 157, (Int.castRingHom (ZMod 3)) (contactInt i t * L1m t j) =
      ((epsDig (156 + i - t) * dig3 bigL1 (t * 99 + j) : ℕ) : ZMod 3) := by
    intro t
    simp only [contactInt, L1m, Matrix.of_apply, map_mul, eq_intCast, eps255_zmod]
    push_cast
    rfl
  simp_rw [e]
  rw [Fin.sum_univ_eq_sum_range (fun t => ((epsDig (156 + i - t) * dig3 bigL1 (t * 99 + j) : ℕ) :
    ZMod 3)) 157, ← Nat.cast_sum]
  have h := cert1_sum i j i.2 j.2
  rw [← ZMod.natCast_mod, h]
  by_cases hij : (i : ℕ) = j
  · have : i = j := Fin.ext hij
    simp [this]
  · have : i ≠ j := fun e => hij (by rw [e])
    simp [hij, this]

end Collatz.L11745
