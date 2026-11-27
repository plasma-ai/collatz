/-
Collatz/G2Divergence/L790_UnitSkipWallIdentity/Proof.lean -- proof of claim L790.

Wiki claim: wiki/theory/g2_divergence/L790_unit_skip_wall_identity (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Condensation as a weak polynomial identity: for a square matrix `M` of
  size `k + 2` over any commutative ring, the matrix `bordN` (identity
  columns, the first and last replaced by the adjugate's) has
  determinant the two-by-two adjugate minor (`det_bordN`), and
  `M * bordN` is block triangular under the border/centre split
  `borderEquiv` with determinant `det M ^ 2` times the centre minor
  (`det_mul_bordN`). With the adjugate cofactor signs this is
  `det M` times the Desnanot-Jacobi defect equal to zero (`weak_dj`),
  read on contiguous Toeplitz minors as `toeplitz_weak`.
* The universal sequence: over `MvPolynomial ℤ ℤ` with `theta = X`,
  every Toeplitz minor is a nonzero polynomial, since `theta = [t = n]`
  makes its matrix the identity (`wallS_X_ne_zero`); cancelling the pivot
  gives (1) at every row `r ≥ -1` (`dj_univ`, the row `-1` instance being
  `1 - 1 = 0`).
* Eliminating the even-pivot quotient: the five instances (2) of (1)
  give `b_0 (a_(-1) a_1 d - RHS) = 0` by an explicit linear combination,
  and `b_0`, a nonzero polynomial, cancels in the domain
  (`identity_univ`).
* Specialization: evaluation at `θ` maps the universal walls to the walls
  of `θ` (`wallS_map`, `wallS_eval`), giving (1) and the identity over
  every commutative ring (`dj_gen`, `identity_gen`, `wall_identity`).
* Finite-ring use: in `Z/(2^q)` a residue is a unit iff it is odd
  (`odd_iff_isUnit`); inverting a unit solves `u d = num` uniquely
  (`unit_solve`), giving the skip and ordinary branches, their unit
  conditions and the combined local rule (`skip_branch`,
  `ordinary_branch`, `unit_conditions`, `local_rule`); the window
  entries are `frame_01`, ..., `frame_32`.
* Integer decoding: residues of integer walls are walls of residues;
  the capped valuation agrees on integers with equal divisibility by
  `2^j`, `j ≤ q` (`min_val_congr`, `capVal_eq`), and `0`, `2^q` share
  a residue (`integer_decoding`, `zero_undetermined`).
-/
import Collatz.G2Divergence.L790_UnitSkipWallIdentity.Statement

namespace Collatz.L790

universe u

open Matrix

section Condensation

variable {R : Type u} [CommRing R]

/-- The border/centre split `Fin 2 ⊕ Fin k ≃ Fin (k + 2)`: `inl 0` is the
first index, `inl 1` the last, `inr i` the centre index `i + 1`. -/
def borderEquiv (k : ℕ) : Fin 2 ⊕ Fin k ≃ Fin (k + 2) where
  toFun s := match s with
    | Sum.inl a => ⟨if a.val = 0 then 0 else k + 1, by split_ifs <;> omega⟩
    | Sum.inr i => ⟨i.val + 1, by omega⟩
  invFun x :=
    if h0 : x.val = 0 then Sum.inl 0
    else if h1 : x.val = k + 1 then Sum.inl 1
    else Sum.inr ⟨x.val - 1, by omega⟩
  left_inv s := by
    rcases s with a | i
    · fin_cases a <;> simp
    · simp
      omega
  right_inv x := by
    by_cases h0 : x.val = 0
    · simp only [h0, dite_true]
      ext; simp [h0]
    · by_cases h1 : x.val = k + 1
      · simp only [h1, dite_true]
        ext; simp [h1]
      · simp only [h0, h1, dite_false]
        ext; simp; omega

@[simp] theorem borderEquiv_inl_zero (k : ℕ) : borderEquiv k (Sum.inl 0) = 0 := by
  ext; simp [borderEquiv]

@[simp] theorem borderEquiv_inl_one (k : ℕ) :
    borderEquiv k (Sum.inl 1) = Fin.last (k + 1) := by
  ext; simp [borderEquiv]

@[simp] theorem borderEquiv_inr (k : ℕ) (i : Fin k) :
    borderEquiv k (Sum.inr i) = i.castSucc.succ := by
  ext; simp [borderEquiv]

/-- Identity columns except the first and last, which are the adjugate's. -/
def bordN (k : ℕ) (M : Matrix (Fin (k + 2)) (Fin (k + 2)) R) :
    Matrix (Fin (k + 2)) (Fin (k + 2)) R :=
  Matrix.of fun i j => if j.val = 0 ∨ j.val = k + 1 then adjugate M i j
    else (1 : Matrix (Fin (k + 2)) (Fin (k + 2)) R) i j

theorem mul_bordN (k : ℕ) (M : Matrix (Fin (k + 2)) (Fin (k + 2)) R) (i j : Fin (k + 2)) :
    (M * bordN k M) i j = if j.val = 0 ∨ j.val = k + 1 then
      M.det * (1 : Matrix (Fin (k + 2)) (Fin (k + 2)) R) i j else M i j := by
  rw [Matrix.mul_apply]
  by_cases hj : j.val = 0 ∨ j.val = k + 1
  · simp only [bordN, Matrix.of_apply, hj, ite_true]
    rw [← Matrix.mul_apply, mul_adjugate, Matrix.smul_apply, smul_eq_mul]
  · simp only [bordN, Matrix.of_apply, hj, ite_false]
    rw [← Matrix.mul_apply, Matrix.mul_one]

theorem det_bordN (k : ℕ) (M : Matrix (Fin (k + 2)) (Fin (k + 2)) R) :
    (bordN k M).det = adjugate M 0 0 * adjugate M (Fin.last _) (Fin.last _) -
      adjugate M 0 (Fin.last _) * adjugate M (Fin.last _) 0 := by
  rw [← det_submatrix_equiv_self (borderEquiv k) (bordN k M)]
  have hb : (bordN k M).submatrix (borderEquiv k) (borderEquiv k) =
      fromBlocks
        (Matrix.of fun a b => adjugate M (borderEquiv k (Sum.inl a)) (borderEquiv k (Sum.inl b)))
        (0 : Matrix (Fin 2) (Fin k) R)
        (Matrix.of fun i b => adjugate M (borderEquiv k (Sum.inr i)) (borderEquiv k (Sum.inl b)))
        (1 : Matrix (Fin k) (Fin k) R) := by
    refine Matrix.ext fun s t => ?_
    rcases s with a | i <;> rcases t with b | j
    · rw [submatrix_apply, fromBlocks_apply₁₁, of_apply]
      fin_cases b <;> simp only [bordN, of_apply] <;> simp
    · rw [submatrix_apply, fromBlocks_apply₁₂, Matrix.zero_apply]
      have hjk : ¬ (j.val = k) := by omega
      have hkj : ¬ (k = j.val) := by omega
      fin_cases a <;> simp only [bordN, of_apply] <;>
        simp [hjk, hkj, one_apply, Fin.ext_iff]
    · rw [submatrix_apply, fromBlocks_apply₂₁, of_apply]
      fin_cases b <;> simp only [bordN, of_apply] <;> simp
    · rw [submatrix_apply, fromBlocks_apply₂₂]
      have hjk : ¬ (j.val = k) := by omega
      simp only [bordN, of_apply]
      simp [hjk, one_apply, Fin.ext_iff]
  rw [hb, det_fromBlocks_zero₁₂, det_one, mul_one, det_fin_two]
  simp

theorem det_mul_bordN (k : ℕ) (M : Matrix (Fin (k + 2)) (Fin (k + 2)) R) :
    (M * bordN k M).det = M.det ^ 2 * (M.submatrix (fun i : Fin k => i.castSucc.succ)
        (fun i : Fin k => i.castSucc.succ)).det := by
  rw [← det_submatrix_equiv_self (borderEquiv k) (M * bordN k M)]
  have hb : (M * bordN k M).submatrix (borderEquiv k) (borderEquiv k) =
      fromBlocks (M.det • (1 : Matrix (Fin 2) (Fin 2) R))
        (Matrix.of fun a j => M (borderEquiv k (Sum.inl a)) (borderEquiv k (Sum.inr j)))
        (0 : Matrix (Fin k) (Fin 2) R)
        (M.submatrix (fun i : Fin k => i.castSucc.succ) (fun i : Fin k => i.castSucc.succ)) := by
    refine Matrix.ext fun s t => ?_
    rcases s with a | i <;> rcases t with b | j
    · rw [submatrix_apply, fromBlocks_apply₁₁, mul_bordN]
      fin_cases a <;> fin_cases b <;> simp [one_apply, Fin.ext_iff]
    · rw [submatrix_apply, fromBlocks_apply₁₂, of_apply, mul_bordN]
      have hjk : ¬ (j.val = k) := by omega
      simp [hjk]
    · rw [submatrix_apply, fromBlocks_apply₂₁, Matrix.zero_apply, mul_bordN]
      fin_cases b <;> simp [one_apply, Fin.ext_iff]
      omega
    · rw [submatrix_apply, fromBlocks_apply₂₂, submatrix_apply, mul_bordN]
      have hjk : ¬ (j.val = k) := by omega
      simp [hjk]
  rw [hb, det_fromBlocks_zero₂₁, det_smul, det_one]
  simp

/-- The weak Desnanot-Jacobi identity: `det M` times the condensation
defect vanishes, over any commutative ring. -/
theorem weak_dj (k : ℕ) (M : Matrix (Fin (k + 2)) (Fin (k + 2)) R) :
    M.det * ((M.submatrix Fin.succ Fin.succ).det *
        (M.submatrix Fin.castSucc Fin.castSucc).det -
      (M.submatrix Fin.succ Fin.castSucc).det *
        (M.submatrix Fin.castSucc Fin.succ).det) =
      M.det ^ 2 * (M.submatrix (fun i : Fin k => i.castSucc.succ)
        (fun i : Fin k => i.castSucc.succ)).det := by
  have h := det_mul M (bordN k M)
  rw [det_mul_bordN, det_bordN] at h
  simp only [adjugate_fin_succ_eq_det_submatrix, Fin.succAbove_zero, Fin.succAbove_last,
    Fin.val_zero, Fin.val_last, add_zero, zero_add, pow_zero, one_mul] at h
  have hs : ((-1 : R) ^ (k + 1)) * (-1) ^ (k + 1) = 1 := by
    rw [← pow_add, ← two_mul, pow_mul]
    simp
  have hs2 : ((-1 : R) ^ (k + 1 + (k + 1))) = 1 := by
    rw [← two_mul, pow_mul]
    simp
  linear_combination -h + M.det * ((M.submatrix Fin.succ Fin.castSucc).det *
    (M.submatrix Fin.castSucc Fin.succ).det) * hs - M.det * (M.submatrix Fin.succ Fin.succ).det *
    (M.submatrix Fin.castSucc Fin.castSucc).det * hs2

end Condensation

section Wall

variable {R : Type u} [CommRing R]

theorem wallS_nat (θ : ℤ → R) (k : ℕ) (n : ℤ) :
    wallS θ k n = Matrix.det (Matrix.of fun i j : Fin (k + 1) => θ (n + j - i)) := by
  simp [wallS]
  rfl

theorem wallS_neg_one (θ : ℤ → R) (n : ℤ) : wallS θ (-1) n = 1 := by
  simp [wallS]

theorem wallS_lt (θ : ℤ → R) (m n : ℤ) (hm : m < -1) : wallS θ m n = 0 := by
  have h0 : ¬ 0 ≤ m := by omega
  have h1 : m ≠ -1 := by omega
  simp [wallS, h0, h1]

theorem wallS_map {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) (θ : ℤ → A)
    (m n : ℤ) :
    f (wallS θ m n) = wallS (fun t => f (θ t)) m n := by
  unfold wallS
  split_ifs
  · exact RingHom.map_det f _
  · exact map_one f
  · exact map_zero f

/-- The Toeplitz form of `weak_dj` at the block of size `r + 2`. -/
theorem toeplitz_weak (θ : ℤ → R) (r : ℕ) (n : ℤ) :
    wallS θ (r + 1 : ℕ) n *
        (wallS θ r n * wallS θ r n - wallS θ r (n - 1) * wallS θ r (n + 1)) =
      wallS θ (r + 1 : ℕ) n ^ 2 * wallS θ ((r : ℤ) - 1) n := by
  have h := weak_dj r (Matrix.of fun i j : Fin (r + 2) => θ (n + j - i))
  have hc : wallS θ ((r : ℤ) - 1) n =
      ((Matrix.of fun i j : Fin (r + 2) => θ (n + j - i)).submatrix
        (fun i : Fin r => i.castSucc.succ) (fun i : Fin r => i.castSucc.succ)).det := by
    rcases r with _ | r
    · simp [wallS_neg_one]
    · rw [show ((r + 1 : ℕ) : ℤ) - 1 = (r : ℕ) by push_cast; ring, wallS_nat]
      congr 1
      ext i j
      simp only [submatrix_apply, of_apply, Fin.val_succ, Fin.val_castSucc]
      congr 1
      push_cast
      ring
  rw [hc, wallS_nat, wallS_nat, wallS_nat, wallS_nat]
  convert h using 4
  all_goals
    first
    | rfl
    | (congr 1; ext i j
       simp only [submatrix_apply, of_apply, Fin.val_succ, Fin.val_castSucc]
       congr 1; push_cast; ring)

/-- A Toeplitz determinant of indeterminates is a nonzero polynomial: at
`theta = [t = n]` its matrix is the identity. -/
theorem wallS_X_ne_zero (k : ℕ) (n : ℤ) :
    wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) k n ≠ 0 := by
  intro h
  have h1 := congrArg (MvPolynomial.eval (fun t : ℤ => if t = n then (1 : ℤ) else 0)) h
  rw [wallS_map, map_zero, wallS_nat] at h1
  simp only [MvPolynomial.eval_X] at h1
  have hI : (Matrix.of fun i j : Fin (k + 1) =>
      if n + (j : ℤ) - i = n then (1 : ℤ) else 0) = 1 := by
    ext i j
    simp only [of_apply, one_apply, Fin.ext_iff]
    congr 1
    apply propext
    omega
  rw [hI, det_one] at h1
  exact one_ne_zero h1

/-- The Desnanot-Jacobi identity (1) for a sequence of indeterminates,
at every row `r ≥ -1`: the condensation pivot `S_(r+1,n)` is a nonzero
polynomial and cancels. -/
theorem dj_univ (r : ℤ) (hr : -1 ≤ r) (n : ℤ) :
    wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) r n ^ 2 -
        wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) r (n - 1) *
          wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) r (n + 1) =
      wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (r - 1) n *
        wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (r + 1) n := by
  rcases (show r = -1 ∨ 0 ≤ r by omega) with hr1 | hr0
  · subst hr1
    rw [wallS_neg_one, wallS_neg_one, wallS_neg_one, wallS_lt _ _ _ (by norm_num)]
    ring
  · obtain ⟨k, rfl⟩ : ∃ k : ℕ, r = k := ⟨r.toNat, by omega⟩
    have h := toeplitz_weak (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) k n
    have hne := wallS_X_ne_zero (k + 1) n
    rw [show ((k : ℤ) + 1) = ((k + 1 : ℕ) : ℤ) by push_cast; ring]
    apply mul_left_cancel₀ hne
    linear_combination h

/-- The four-row identity for a sequence of indeterminates. -/
theorem identity_univ (m n : ℤ) (hm : 2 ≤ m) :
    wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 3) (n - 1) *
        wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 3) (n + 1) *
        wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) m n =
      skipRHS (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 4) n)
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 1) n)
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 3) n)
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 2) (n - 2))
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 2) (n - 1))
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 2) n)
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 2) (n + 1))
        (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) (m - 2) (n + 2)) := by
  set W := wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) with hW
  have e1 := dj_univ (m - 1) (by omega) n
  have e2 := dj_univ (m - 2) (by omega) (n - 1)
  have e3 := dj_univ (m - 2) (by omega) (n + 1)
  have e4 := dj_univ (m - 2) (by omega) n
  have e5 := dj_univ (m - 3) (by omega) n
  rw [show m - 1 - 1 = m - 2 by ring, show m - 1 + 1 = m by ring] at e1
  rw [show m - 2 - 1 = m - 3 by ring, show m - 2 + 1 = m - 1 by ring,
    show n - 1 - 1 = n - 2 by ring, show n - 1 + 1 = n by ring] at e2
  rw [show m - 2 - 1 = m - 3 by ring, show m - 2 + 1 = m - 1 by ring,
    show n + 1 - 1 = n by ring, show n + 1 + 1 = n + 2 by ring] at e3
  rw [show m - 2 - 1 = m - 3 by ring, show m - 2 + 1 = m - 1 by ring] at e4
  rw [show m - 3 - 1 = m - 4 by ring, show m - 3 + 1 = m - 2 by ring] at e5
  have hb : W (m - 2) n ≠ 0 := by
    obtain ⟨k, hk⟩ : ∃ k : ℕ, m - 2 = k := ⟨(m - 2).toNat, by omega⟩
    rw [hk]
    exact wallS_X_ne_zero k n
  apply mul_left_cancel₀ hb
  unfold skipRHS
  linear_combination (-(W (m - 3) (n - 1) * W (m - 3) (n + 1))) * e1 +
    (W (m - 3) (n + 1) * W (m - 1) (n + 1)) * e2 +
    (W (m - 2) (n - 1) ^ 2 - W (m - 2) (n - 2) * W (m - 2) n) * e3 +
    (2 * W (m - 2) n ^ 2 - W (m - 3) n * W (m - 1) n -
      (W (m - 2) n ^ 2 - W (m - 2) (n - 1) * W (m - 2) (n + 1))) * e4 -
    W (m - 1) n ^ 2 * e5

end Wall

section Specialize

variable {R : Type u} [CommRing R]

/-- Evaluating the indeterminates at `θ` carries the universal wall to the
wall of `θ`. -/
theorem wallS_eval (θ : ℤ → R) (m n : ℤ) :
    MvPolynomial.eval₂Hom (Int.castRingHom R) θ
      (wallS (MvPolynomial.X : ℤ → MvPolynomial ℤ ℤ) m n) = wallS θ m n := by
  rw [wallS_map]
  simp only [MvPolynomial.coe_eval₂Hom, MvPolynomial.eval₂_X]

/-- The Desnanot-Jacobi identity (1) over any commutative ring, at every
row `r ≥ -1`. -/
theorem dj_gen (θ : ℤ → R) (r : ℤ) (hr : -1 ≤ r) (n : ℤ) :
    wallS θ r n ^ 2 - wallS θ r (n - 1) * wallS θ r (n + 1) =
      wallS θ (r - 1) n * wallS θ (r + 1) n := by
  have h := congrArg (MvPolynomial.eval₂Hom (Int.castRingHom R) θ) (dj_univ r hr n)
  simpa only [map_sub, map_mul, map_pow, wallS_eval] using h

/-- The four-row identity over any commutative ring. -/
theorem identity_gen (θ : ℤ → R) (m n : ℤ) (hm : 2 ≤ m) :
    wallS θ (m - 3) (n - 1) * wallS θ (m - 3) (n + 1) * wallS θ m n =
      skipRHS (wallS θ (m - 4) n) (wallS θ (m - 1) n) (wallS θ (m - 3) n)
        (wallS θ (m - 2) (n - 2)) (wallS θ (m - 2) (n - 1)) (wallS θ (m - 2) n)
        (wallS θ (m - 2) (n + 1)) (wallS θ (m - 2) (n + 2)) := by
  have h := congrArg (MvPolynomial.eval₂Hom (Int.castRingHom R) θ) (identity_univ m n hm)
  simpa only [skipRHS, map_sub, map_mul, map_pow, map_add, map_neg, map_ofNat, wallS_eval]
    using h

theorem wall_identity : wallIdentity.{u} := by
  intro R _ θ m n hm
  simp only [add_zero, ← sub_eq_add_neg]
  exact identity_gen θ m n hm

/-! The window entries `frame θ m n k l = S_(m-1-k, n-2+l)`. -/

theorem frame_01 (θ : ℤ → R) (m n : ℤ) : frame θ m n 0 1 = wallS θ (m - 1) (n - 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_02 (θ : ℤ → R) (m n : ℤ) : frame θ m n 0 2 = wallS θ (m - 1) n := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_03 (θ : ℤ → R) (m n : ℤ) : frame θ m n 0 3 = wallS θ (m - 1) (n + 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_10 (θ : ℤ → R) (m n : ℤ) : frame θ m n 1 0 = wallS θ (m - 2) (n - 2) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_11 (θ : ℤ → R) (m n : ℤ) : frame θ m n 1 1 = wallS θ (m - 2) (n - 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_12 (θ : ℤ → R) (m n : ℤ) : frame θ m n 1 2 = wallS θ (m - 2) n := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_13 (θ : ℤ → R) (m n : ℤ) : frame θ m n 1 3 = wallS θ (m - 2) (n + 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_14 (θ : ℤ → R) (m n : ℤ) : frame θ m n 1 4 = wallS θ (m - 2) (n + 2) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_21 (θ : ℤ → R) (m n : ℤ) : frame θ m n 2 1 = wallS θ (m - 3) (n - 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_22 (θ : ℤ → R) (m n : ℤ) : frame θ m n 2 2 = wallS θ (m - 3) n := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_23 (θ : ℤ → R) (m n : ℤ) : frame θ m n 2 3 = wallS θ (m - 3) (n + 1) := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

theorem frame_32 (θ : ℤ → R) (m n : ℤ) : frame θ m n 3 2 = wallS θ (m - 4) n := by
  unfold frame
  congr 1 <;> (norm_num; try ring)

end Specialize

section Residues

/-- In `Z/(2^q)`, `q ≥ 1`, a residue is a unit iff it is odd. -/
theorem odd_iff_isUnit (q : ℕ) (hq : 1 ≤ q) (x : ZMod (2 ^ q)) : IsUnit x ↔ Odd x.val := by
  have : NeZero (2 ^ q) := ⟨by positivity⟩
  conv_lhs => rw [← ZMod.natCast_zmod_val x]
  rw [ZMod.isUnit_iff_coprime, Nat.coprime_pow_right_iff (by omega), Nat.coprime_two_right]

/-- Solving `u * d = num` for a unit `u`: the unit inversion returns `d`,
and `d` is the only solution. -/
theorem unit_solve {q : ℕ} {u num d : ZMod (2 ^ q)} (hu : IsUnit u) (h : u * d = num) :
    u⁻¹ * num = d ∧ ∀ x : ZMod (2 ^ q), u * x = num → x = d := by
  refine ⟨?_, fun x hx => hu.mul_left_cancel (hx.trans h.symm)⟩
  rw [← h, ← mul_assoc, ZMod.inv_mul_of_unit u hu, one_mul]

theorem skip_branch : skipBranch := by
  intro q hq θ m n hm ham hap
  have hu : IsUnit (skipDen (frame θ m n)) := by
    rw [skipDen, frame_21, frame_23]
    exact ((odd_iff_isUnit q hq _).2 ham).mul ((odd_iff_isUnit q hq _).2 hap)
  have hid : skipDen (frame θ m n) * wallS θ m n = skipNum (frame θ m n) := by
    rw [skipDen, skipNum, frame_21, frame_23, frame_32, frame_02, frame_22, frame_10, frame_11,
      frame_12, frame_13, frame_14]
    exact identity_gen θ m n hm
  obtain ⟨h1, h2⟩ := unit_solve hu hid
  exact ⟨hu, h1, h2⟩

theorem ordinary_branch : ordinaryBranch := by
  intro q hq θ m n hm hb
  have hu : IsUnit (frame θ m n 1 2) := by
    rw [frame_12]
    exact (odd_iff_isUnit q hq _).2 hb
  have hid : frame θ m n 1 2 * wallS θ m n = ordinaryNum (frame θ m n) := by
    have h := dj_gen θ (m - 1) (by omega) n
    rw [show m - 1 - 1 = m - 2 by ring, show m - 1 + 1 = m by ring] at h
    rw [ordinaryNum, frame_12, frame_02, frame_01, frame_03, h]
  obtain ⟨h1, h2⟩ := unit_solve hu hid
  exact ⟨hu, h1, h2⟩

theorem unit_conditions : unitConditions := by
  intro q hq x y
  exact ⟨odd_iff_isUnit q hq x, by
    rw [IsUnit.mul_iff, odd_iff_isUnit q hq x, odd_iff_isUnit q hq y]⟩

theorem local_rule : localRule := by
  intro q hq θ m n hm
  have ho := ordinary_branch q hq θ m n hm
  have hs := skip_branch q hq θ m n hm
  unfold frameRule
  rw [frame_12, frame_21, frame_23]
  by_cases h1 : Odd (wallS θ (m - 2) n).val
  · simp only [h1, ite_true, Option.isSome_some, true_or, Option.some.injEq, true_and]
    rintro x rfl
    exact (ho h1).2.1
  · by_cases h2 : Odd (wallS θ (m - 3) (n - 1)).val ∧ Odd (wallS θ (m - 3) (n + 1)).val
    · simp only [h1, h2, and_self, ite_true, ite_false, Option.isSome_some, or_true,
        Option.some.injEq, true_and]
      rintro x rfl
      exact (hs h2.1 h2.2).2.1
    · simp only [h1, h2, ite_false, Option.isSome_none, false_or]
      simp

/-- Two nonzero integers with the same divisibility by `2^j` for every
`j ≤ q` have the same capped valuation. -/
theorem min_val_congr (q : ℕ) (a b : ℤ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : ∀ j ≤ q, (2 : ℤ) ^ j ∣ a ↔ (2 : ℤ) ^ j ∣ b) :
    min (padicValInt 2 a) q = min (padicValInt 2 b) q := by
  have key : ∀ a b : ℤ, b ≠ 0 →
      (∀ j ≤ q, (2 : ℤ) ^ j ∣ a → (2 : ℤ) ^ j ∣ b) →
      min (padicValInt 2 a) q ≤ min (padicValInt 2 b) q := by
    intro a b hb h
    have hd : (2 : ℤ) ^ (min (padicValInt 2 a) q) ∣ a :=
      (pow_dvd_pow 2 (min_le_left _ _)).trans (padicValInt_dvd (p := 2) a)
    rcases (padicValInt_dvd_iff (p := 2) _ b).1 (h _ (min_le_right _ _) hd) with h0 | hle
    · exact absurd h0 hb
    · exact le_min hle (min_le_right _ _)
  exact le_antisymm (key a b hb fun j hj => (h j hj).1) (key b a ha fun j hj => (h j hj).2)

/-- The capped valuation of an integer is read from its residue mod `2^q`. -/
theorem capVal_eq (q : ℕ) (d : ℤ) : capVal q d = resVal q (d : ZMod (2 ^ q)) := by
  have : NeZero (2 ^ q) := ⟨by positivity⟩
  unfold capVal resVal
  by_cases hd : d = 0
  · subst hd
    simp
  by_cases hx : (d : ZMod (2 ^ q)) = 0
  · simp only [hd, hx, ite_true, ite_false]
    have hdvd : ((2 ^ q : ℕ) : ℤ) ∣ d := (ZMod.intCast_zmod_eq_zero_iff_dvd d (2 ^ q)).1 hx
    rcases (padicValInt_dvd_iff (p := 2) q d).1 (by exact_mod_cast hdvd) with h0 | hle
    · exact absurd h0 hd
    · exact min_eq_right hle
  · simp only [hd, hx, ite_false]
    have hv : ((d : ZMod (2 ^ q)).val : ℤ) = d % ((2 ^ q : ℕ) : ℤ) := ZMod.val_intCast d
    have hv0 : (d : ZMod (2 ^ q)).val ≠ 0 := by rwa [ne_eq, ZMod.val_eq_zero]
    rw [← padicValInt.of_nat]
    apply min_val_congr q d _ hd (by exact_mod_cast hv0)
    intro j hj
    rw [hv]
    have h2 : (2 : ℤ) ^ j ∣ ((2 ^ q : ℕ) : ℤ) := by
      push_cast
      exact pow_dvd_pow 2 hj
    constructor
    · intro h
      rw [Int.emod_def]
      exact dvd_sub h (dvd_mul_of_dvd_left h2 _)
    · intro h
      rw [← Int.emod_add_mul_ediv d ((2 ^ q : ℕ) : ℤ)]
      exact dvd_add h (dvd_mul_of_dvd_left h2 _)

theorem integer_decoding : integerDecoding := by
  intro q hq θ m n hm x hx
  have hcast : ∀ a b : ℤ,
      ((wallS θ a b : ℤ) : ZMod (2 ^ q)) = wallS (fun t => (θ t : ZMod (2 ^ q))) a b := by
    intro a b
    simpa using wallS_map (Int.castRingHom (ZMod (2 ^ q))) θ a b
  have hfr : (fun k l => ((frame θ m n k l : ℤ) : ZMod (2 ^ q))) =
      frame (fun t => (θ t : ZMod (2 ^ q))) m n := by
    funext k l
    exact hcast _ _
  rw [hfr] at hx
  have hc : ((wallS θ m n : ℤ) : ZMod (2 ^ q)) = x := by
    rw [hcast, (local_rule q hq _ m n hm).2 x hx]
  exact ⟨hc, by rw [← hc]; exact capVal_eq q _⟩

theorem zero_undetermined : zeroUndetermined := by
  rintro q _ ⟨f, hf⟩
  have h0 := hf 0
  have h2 := hf (2 ^ q)
  have hc : ((2 ^ q : ℤ) : ZMod (2 ^ q)) = 0 := by
    have := ZMod.natCast_self (2 ^ q)
    exact_mod_cast this
  have hne : (2 : ℤ) ^ q ≠ 0 := by positivity
  rw [hc] at h2
  rw [Int.cast_zero] at h0
  rw [h0] at h2
  simp [hne] at h2

end Residues

/-- The claim: the universal identity, the two branches, their unit
conditions, the combined local rule, the integer decoding and the
undetermined exact-zero flag. -/
theorem claim : statement :=
  ⟨wall_identity, skip_branch, ordinary_branch, unit_conditions, local_rule, integer_decoding,
    zero_undetermined⟩

end Collatz.L790
