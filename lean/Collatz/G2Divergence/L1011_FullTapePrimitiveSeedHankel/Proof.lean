/-
Collatz/G2Divergence/L1011_FullTapePrimitiveSeedHankel/Proof.lean -- proof of
claim L1011.

Wiki claim: wiki/theory/g2_divergence/L1011_full_tape_primitive_seed_hankel.

Proof route:

* Orbit identities: `2 x_(t+1) = 3^omega_t x_t + omega_t` and the
  telescoping identity (1), `h_t(n+1) = 2^t b_t (x_t + 1)` (`h_eq`).
* Determinant and scalar content: the difference matrix `1 - subMat` and
  the scaling `diag(2^(i-1))` conjugate the Hankel matrix to `N_s(Z)`
  (`conj_hankel`, `conj_entry`, `hankel_det`: identity (2)); the
  integer matrix `NInt` of `D_s N_s(z)` gives integral coefficients, and
  linearity in row 0 makes the determinant affine (`exists_coeffs`).
* Primitive form and divisibility: `content_mul_Lval_eq` is the identity
  `g L = D^s 2^(-(s-1)(s-2)) H_s(n+1)`, `gcd_form` the primitivity, and
  `D_pow_H_dvd` expands `D^s H_s` over permutations into integer terms
  divisible by `2^(s(s-1) + min depth)` (`nu_le_val`).
* Nonvanishing: the block identity (5) (`hdet_succ_ne_zero`, via the
  column operation `colOp` and a two-block triangular determinant) gives a
  recurrence for the Hankel sequence if its determinants vanish eventually
  (`hankel_recurrence`); it transfers to a recurrence for `c`
  (`c_recurrence`); the ratio `b_(j+m)/b_(j+k)` turns it into a window
  recurrence on the parity word, hence eventual periodicity
  (`omega_eventually_periodic`); an eventually periodic parity word fixes a
  two-adic affine map and forces a constant subsequence
  (`not_tendsto_of_periodic`).
* The height consumer: `2^nu <= |L| <= n (|a| + |b'|)` (`surplus_le`),
  and `claim` composes all five clauses.
-/
import Collatz.G2Divergence.L1011_FullTapePrimitiveSeedHankel.Statement
import Mathlib.Data.Fintype.Perm
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.LinearCombination

namespace Collatz.L1011

/-! ## Orbit identities -/

theorem x_succ (n t : ℕ) : x n (t + 1) = collatzT (x n t) := by
  simp [x, Function.iterate_succ_apply']

theorem omega_cases (n t : ℕ) : omega n t = 0 ∨ omega n t = 1 := by
  unfold omega; omega

theorem two_mul_x_succ (n t : ℕ) :
    2 * x n (t + 1) = 3 ^ omega n t * x n t + omega n t := by
  rw [x_succ]
  unfold omega collatzT
  rcases Nat.mod_two_eq_zero_or_one (x n t) with hp | hp
  · simp [hp]; omega
  · simp [hp]; omega

theorem oddCount_succ (n t : ℕ) : oddCount n (t + 1) = oddCount n t + omega n t := by
  simp [oddCount, Finset.sum_range_succ]

theorem oddCount_mono (n : ℕ) {s t : ℕ} (hst : s ≤ t) : oddCount n s ≤ oddCount n t := by
  unfold oddCount
  exact Finset.sum_le_sum_of_subset (Finset.range_mono hst)

theorem h_succ (n t : ℕ) (Z : ℚ) : h n (t + 1) Z = h n t Z + 2 ^ t * c n t := by
  simp [h, Finset.sum_range_succ]; ring

/-- Identity (1): `h_t(n+1) = 2^t b_t z_t` with `z_t = x_t + 1`. -/
theorem h_eq (n t : ℕ) : h n t ((n : ℚ) + 1) = 2 ^ t * b n t * ((x n t : ℚ) + 1) := by
  induction t with
  | zero => simp [h, b, oddCount, x]
  | succ t ih =>
    have hx : (2 : ℚ) * x n (t + 1) = 3 ^ omega n t * x n t + omega n t := by
      exact_mod_cast two_mul_x_succ n t
    rw [h_succ, ih]
    have hb : b n (t + 1) * 3 ^ omega n t = b n t := by
      simp only [b, oddCount_succ, pow_add]
      field_simp
    unfold c
    rcases omega_cases n t with hp | hp
    · rw [hp] at hx hb ⊢
      simp at hx hb ⊢
      rw [hb]
      linear_combination (2 : ℚ) ^ t * b n t * (-1 / 1) * hx
    · rw [hp] at hx hb ⊢
      simp at hx hb ⊢
      rw [← hb]
      linear_combination (-1 : ℚ) * 2 ^ t * b n (t + 1) * hx

/-! ## Determinant identity (2) -/

/-- The strict subdiagonal shift matrix. -/
def subMat (s : ℕ) : Matrix (Fin s) (Fin s) ℚ :=
  Matrix.of fun i k => if (i : ℕ) = (k : ℕ) + 1 then 1 else 0

theorem det_one_sub_subMat (s : ℕ) : ((1 : Matrix (Fin s) (Fin s) ℚ) - subMat s).det = 1 := by
  rw [Matrix.det_of_isLowerTriangular]
  · simp [subMat]
  · intro i j hij
    have hij' : (i : ℕ) < (j : ℕ) := hij
    simp [subMat, Matrix.one_apply, Fin.ext_iff]
    have h1 : ¬ (i : ℕ) = j := by omega
    have h2 : ¬ (i : ℕ) = j + 1 := by omega
    simp [h1, h2]

theorem subMat_mul (s : ℕ) (f : ℕ → ℕ → ℚ) :
    subMat s * Matrix.of (fun i j : Fin s => f i j) =
      Matrix.of fun i j : Fin s => if (i : ℕ) = 0 then 0 else f ((i : ℕ) - 1) j := by
  ext i j
  simp only [Matrix.mul_apply, subMat, Matrix.of_apply]
  by_cases hi : (i : ℕ) = 0
  · simp [hi]
  · have hi1 : (i : ℕ) - 1 + 1 = i := by omega
    rw [Finset.sum_eq_single ⟨(i : ℕ) - 1, by omega⟩]
    · simp [hi, hi1]
    · intro k _ hk
      have : (i : ℕ) ≠ (k : ℕ) + 1 := by
        intro h; apply hk; ext; simp; omega
      simp [this]
    · simp

theorem mul_subMat_transpose (s : ℕ) (f : ℕ → ℕ → ℚ) :
    Matrix.of (fun i j : Fin s => f i j) * (subMat s).transpose =
      Matrix.of fun i j : Fin s => if (j : ℕ) = 0 then 0 else f i ((j : ℕ) - 1) := by
  ext i j
  simp only [Matrix.mul_apply, subMat, Matrix.transpose_apply, Matrix.of_apply]
  by_cases hj : (j : ℕ) = 0
  · simp [hj]
  · have hj1 : (j : ℕ) - 1 + 1 = j := by omega
    rw [Finset.sum_eq_single ⟨(j : ℕ) - 1, by omega⟩]
    · simp [hj, hj1]
    · intro k _ hk
      have : (j : ℕ) ≠ (k : ℕ) + 1 := by
        intro h; apply hk; ext; simp; omega
      simp [this]
    · simp

theorem conj_hankel (s : ℕ) (f : ℕ → ℕ → ℚ) :
    ((1 : Matrix (Fin s) (Fin s) ℚ) - subMat s) * Matrix.of (fun i j : Fin s => f i j) *
        ((1 : Matrix (Fin s) (Fin s) ℚ) - subMat s).transpose =
      Matrix.of fun i j : Fin s =>
        f i j - (if (i : ℕ) = 0 then 0 else f ((i : ℕ) - 1) j)
          - (if (j : ℕ) = 0 then 0 else f i ((j : ℕ) - 1))
          + (if (i : ℕ) = 0 then 0 else if (j : ℕ) = 0 then 0
              else f ((i : ℕ) - 1) ((j : ℕ) - 1)) := by
  have h1 := subMat_mul s f
  have h2 := mul_subMat_transpose s f
  have h3 := mul_subMat_transpose s (fun a b => if a = 0 then 0 else f (a - 1) b)
  simp only [Matrix.transpose_sub, Matrix.transpose_one, Matrix.sub_mul, Matrix.mul_sub,
    Matrix.one_mul, Matrix.mul_one]
  rw [h1] at *
  rw [h2, h3]
  ext i j
  simp only [Matrix.sub_apply, Matrix.of_apply]
  split_ifs <;> ring

theorem h_zero (n : ℕ) (Z : ℚ) : h n 0 Z = Z := by simp [h]

theorem conj_entry (n : ℕ) (Z : ℚ) (i j : ℕ) :
    h n (i + j) Z - (if i = 0 then 0 else h n ((i - 1) + j) Z)
        - (if j = 0 then 0 else h n (i + (j - 1)) Z)
        + (if i = 0 then 0 else if j = 0 then 0 else h n ((i - 1) + (j - 1)) Z) =
      2 ^ (i - 1) *
        (if i = 0 then (if j = 0 then Z else c n (j - 1))
          else if j = 0 then c n (i - 1)
          else 2 * c n (i + j - 1) - c n (i + j - 2)) * 2 ^ (j - 1) := by
  rcases i with _ | i <;> rcases j with _ | j
  · simp [h_zero]
  · simp [h_succ, mul_comm]
  · simp [h_succ]
  · have e1 : i + 1 + (j + 1) = (i + j) + 1 + 1 := by omega
    have e2 : i + (j + 1) = (i + j) + 1 := by omega
    have e3 : i + 1 + j = (i + j) + 1 := by omega
    have e4 : i + 1 + (j + 1) - 1 = (i + j) + 1 := by omega
    have e5 : i + 1 + (j + 1) - 2 = i + j := by omega
    simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
    rw [e4, e5, e1, e2, e3]
    simp only [h_succ, pow_add, pow_one]
    ring

/-- The diagonal scaling `diag(2^(i-1))`. -/
def sDiag (s : ℕ) : Matrix (Fin s) (Fin s) ℚ :=
  Matrix.diagonal fun i => (2 : ℚ) ^ ((i : ℕ) - 1)

theorem prod_pow_sq (s : ℕ) :
    (∏ k ∈ Finset.range s, (2 : ℚ) ^ (k - 1)) ^ 2 = 2 ^ ((s - 1) * (s - 2)) := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [Finset.prod_range_succ, mul_pow, ih, ← pow_mul, ← pow_add]
    congr 1
    rcases s with _ | _ | s
    · simp
    · simp
    · simp only [Nat.add_sub_cancel]
      have : s + 1 + 1 - 2 = s := by omega
      rw [this]
      have : s + 1 + 1 + 1 - 2 = s + 1 := by omega
      rw [this]
      ring

theorem det_sDiag_sq (s : ℕ) : (sDiag s).det ^ 2 = 2 ^ ((s - 1) * (s - 2)) := by
  rw [sDiag, Matrix.det_diagonal,
    Fin.prod_univ_eq_prod_range (fun k => (2 : ℚ) ^ (k - 1)) s]
  exact prod_pow_sq s

theorem hankel_det (n s : ℕ) (Z : ℚ) :
    H n s Z = 2 ^ ((s - 1) * (s - 2)) * (Nmat n s Z).det := by
  have key : ((1 : Matrix (Fin s) (Fin s) ℚ) - subMat s) * hankelMat n s Z *
      ((1 : Matrix (Fin s) (Fin s) ℚ) - subMat s).transpose =
        sDiag s * Nmat n s Z * sDiag s := by
    have hc := conj_hankel s (fun a b => h n (a + b) Z)
    have hH : hankelMat n s Z = Matrix.of fun i j : Fin s => (fun a b => h n (a + b) Z) i j := rfl
    rw [hH, hc]
    ext i j
    simp only [sDiag, Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.of_apply, Nmat]
    rw [conj_entry n Z i j]
  have hd := congrArg Matrix.det key
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose,
    det_one_sub_subMat] at hd
  rw [H, ← det_sDiag_sq]
  linear_combination hd

/-! ## Integrality and the affine form of `det (D_s N_s(Z))` -/

theorem D_mul_b (n s k : ℕ) (hk : k ≤ 2 * s - 2) :
    (D n s : ℚ) * b n k = 3 ^ (oddCount n (2 * s - 2) - oddCount n k) := by
  have hle := oddCount_mono n hk
  have h3 : (3 : ℚ) ^ oddCount n (2 * s - 2) =
      3 ^ (oddCount n (2 * s - 2) - oddCount n k) * 3 ^ oddCount n k := by
    rw [← pow_add, Nat.sub_add_cancel hle]
  simp only [D, b]
  push_cast
  rw [h3]
  field_simp

theorem D_mul_c (n s k : ℕ) (hk : k ≤ 2 * s - 2) :
    (D n s : ℚ) * c n k = (1 - (omega n k : ℚ)) * 3 ^ (oddCount n (2 * s - 2) - oddCount n k) := by
  rw [c, mul_left_comm, D_mul_b n s k hk]

/-- The integer matrix of `D_s N_s(z)` at an integer `z`. -/
def cInt (n s k : ℕ) : ℤ :=
  (1 - (omega n k : ℤ)) * 3 ^ (oddCount n (2 * s - 2) - oddCount n k)

def NInt (n s : ℕ) (z : ℤ) : Matrix (Fin s) (Fin s) ℤ :=
  Matrix.of fun i j =>
    if (i : ℕ) = 0 then (if (j : ℕ) = 0 then (D n s : ℤ) * z else cInt n s ((j : ℕ) - 1))
    else if (j : ℕ) = 0 then cInt n s ((i : ℕ) - 1)
    else 2 * cInt n s ((i : ℕ) + j - 1) - cInt n s ((i : ℕ) + j - 2)

theorem cInt_cast (n s k : ℕ) (hk : k ≤ 2 * s - 2) :
    ((cInt n s k : ℤ) : ℚ) = (D n s : ℚ) * c n k := by
  rw [D_mul_c n s k hk]; simp [cInt]

theorem NInt_map (n s : ℕ) (z : ℤ) :
    (D n s : ℚ) • Nmat n s (z : ℚ) = (NInt n s z).map (Int.cast : ℤ → ℚ) := by
  ext i j
  have hi := i.2
  have hj := j.2
  simp only [Nmat, NInt, Matrix.smul_apply, Matrix.of_apply, Matrix.map_apply]
  by_cases hi0 : (i : ℕ) = 0
  · by_cases hj0 : (j : ℕ) = 0
    · simp [hi0, hj0]
    · simp only [hi0, hj0, ↓reduceIte]
      rw [cInt_cast n s _ (by omega)]
      simp
  · by_cases hj0 : (j : ℕ) = 0
    · simp only [hi0, hj0, ↓reduceIte]
      rw [cInt_cast n s _ (by omega)]
      simp
    · simp only [hi0, hj0, ↓reduceIte]
      push_cast
      rw [cInt_cast n s _ (by omega), cInt_cast n s _ (by omega)]
      simp only [smul_eq_mul]
      ring

theorem det_affine {s : ℕ} (i0 : Fin s) (A0 : Matrix (Fin s) (Fin s) ℚ) (u : Fin s → ℚ) (Z : ℚ) :
    (A0.updateRow i0 (A0 i0 + Z • u)).det = A0.det + Z * (A0.updateRow i0 u).det := by
  rw [Matrix.det_updateRow_add, Matrix.det_updateRow_smul, Matrix.updateRow_eq_self]

theorem det_D_Nmat_affine (n s : ℕ) (hs : 1 ≤ s) (Z : ℚ) :
    ((D n s : ℚ) • Nmat n s Z).det =
      ((D n s : ℚ) • Nmat n s 0).det +
        Z * (((D n s : ℚ) • Nmat n s 1).det - ((D n s : ℚ) • Nmat n s 0).det) := by
  let i0 : Fin s := ⟨0, hs⟩
  set A0 := (D n s : ℚ) • Nmat n s 0 with hA0
  let u : Fin s → ℚ := Pi.single i0 (D n s : ℚ)
  have hA : ∀ W : ℚ, (D n s : ℚ) • Nmat n s W = A0.updateRow i0 (A0 i0 + W • u) := by
    intro W
    ext i j
    simp only [A0, u, i0, Matrix.updateRow_apply, Matrix.smul_apply, Nmat, Matrix.of_apply,
      Pi.add_apply, Pi.smul_apply, Pi.single_apply, smul_eq_mul]
    by_cases hi : i = ⟨0, hs⟩
    · subst hi
      by_cases hj : (j : ℕ) = 0
      · have : j = ⟨0, hs⟩ := Fin.ext hj
        subst this
        simp [mul_comm]
      · have : j ≠ ⟨0, hs⟩ := fun h => hj (by rw [h])
        simp [hj, this]
    · have hi0 : (i : ℕ) ≠ 0 := fun h => hi (Fin.ext h)
      simp [hi, hi0]
  have e1 := congrArg Matrix.det (hA Z)
  have e2 := congrArg Matrix.det (hA 1)
  rw [det_affine] at e1 e2
  rw [e1, e2]
  ring

theorem det_D_Nmat_int (n s : ℕ) (z : ℤ) :
    ((D n s : ℚ) • Nmat n s (z : ℚ)).det = ((NInt n s z).det : ℚ) := by
  rw [NInt_map]
  exact ((Int.castRingHom ℚ).map_det (NInt n s z)).symm

theorem exists_coeffs (n s : ℕ) (hs : 1 ≤ s) : ∃ α β : ℤ, IsCoeffs n s α β := by
  refine ⟨(NInt n s 1).det - (NInt n s 0).det, (NInt n s 0).det, fun Z => ?_⟩
  have h0 := det_D_Nmat_int n s 0
  have h1 := det_D_Nmat_int n s 1
  push_cast at h0 h1
  rw [det_D_Nmat_affine n s hs Z, h0, h1]
  push_cast
  ring

theorem det_D_Nmat_eq (n s : ℕ) (Z : ℚ) :
    ((D n s : ℚ) • Nmat n s Z).det =
      (D n s : ℚ) ^ s * ((2 : ℚ) ^ ((s - 1) * (s - 2)))⁻¹ * H n s Z := by
  rw [Matrix.det_smul, Fintype.card_fin, hankel_det]
  field_simp

/-! ## Two-adic divisibility -/

theorem D_mul_h (n s k : ℕ) (hk : k ≤ 2 * s - 2) :
    (D n s : ℚ) * h n k ((n : ℚ) + 1) =
      2 ^ k * (3 ^ (oddCount n (2 * s - 2) - oddCount n k) * ((x n k : ℚ) + 1)) := by
  rw [h_eq, show (D n s : ℚ) * (2 ^ k * b n k * ((x n k : ℚ) + 1)) =
    2 ^ k * ((D n s : ℚ) * b n k) * ((x n k : ℚ) + 1) by ring, D_mul_b n s k hk]
  ring

theorem sum_perm_add (s : ℕ) (σ : Equiv.Perm (Fin s)) :
    ∑ i : Fin s, ((σ i : ℕ) + (i : ℕ)) = s * (s - 1) := by
  rw [Finset.sum_add_distrib, Equiv.sum_comp σ (fun i : Fin s => (i : ℕ)),
    Fin.sum_univ_eq_sum_range (fun i => i) s, ← two_mul, mul_comm,
    Finset.sum_range_id_mul_two]

/-- The integer numerator of the `σ`-term of `D^s H_s(n+1)`. -/
def termInt (n s : ℕ) (σ : Equiv.Perm (Fin s)) : ℤ :=
  (Equiv.Perm.sign σ : ℤ) * 2 ^ (s * (s - 1)) *
    ∏ i : Fin s, (3 ^ (oddCount n (2 * s - 2) - oddCount n ((σ i : ℕ) + i)) *
      ((x n ((σ i : ℕ) + i) + 1 : ℕ) : ℤ))

theorem term_eq (n s : ℕ) (σ : Equiv.Perm (Fin s)) :
    (D n s : ℚ) ^ s * ((Equiv.Perm.sign σ : ℤ) *
        ∏ i : Fin s, h n ((σ i : ℕ) + i) ((n : ℚ) + 1)) = (termInt n s σ : ℚ) := by
  have hprod : (D n s : ℚ) ^ s * ∏ i : Fin s, h n ((σ i : ℕ) + i) ((n : ℚ) + 1) =
      2 ^ (s * (s - 1)) * ∏ i : Fin s,
        ((3 : ℚ) ^ (oddCount n (2 * s - 2) - oddCount n ((σ i : ℕ) + i)) *
          ((x n ((σ i : ℕ) + i) : ℚ) + 1)) := by
    have h1 : (D n s : ℚ) ^ s = ∏ _i : Fin s, (D n s : ℚ) := by simp
    rw [h1, ← Finset.prod_mul_distrib]
    rw [Finset.prod_congr rfl (fun i _ => D_mul_h n s ((σ i : ℕ) + i)
      (by have := (σ i).2; have := i.2; omega))]
    rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, sum_perm_add]
  unfold termInt
  push_cast
  linear_combination ((Equiv.Perm.sign σ : ℤ) : ℚ) * hprod

theorem two_pow_dvd_termInt (n s : ℕ) (σ : Equiv.Perm (Fin s)) :
    (2 : ℤ) ^ (s * (s - 1) + minDepth n s) ∣ termInt n s σ := by
  have hle : minDepth n s ≤ ∑ i : Fin s, depth n ((σ i : ℕ) + (i : ℕ)) := by
    have h1 : minDepth n s ≤ ∑ i : Fin s, depth n ((i : ℕ) + (σ i : ℕ)) :=
      Finset.inf'_le (fun π : Equiv.Perm (Fin s) =>
        ∑ i : Fin s, depth n ((i : ℕ) + (π i : ℕ))) (Finset.mem_univ σ)
    refine h1.trans (le_of_eq (Finset.sum_congr rfl (fun i _ => ?_)))
    rw [add_comm]
  have hp : (2 : ℤ) ^ minDepth n s ∣ ∏ i : Fin s,
      ((3 : ℤ) ^ (oddCount n (2 * s - 2) - oddCount n ((σ i : ℕ) + i)) *
        ((x n ((σ i : ℕ) + i) + 1 : ℕ) : ℤ)) := by
    refine (pow_dvd_pow 2 hle).trans ?_
    rw [← Finset.prod_pow_eq_pow_sum]
    refine Finset.prod_dvd_prod_of_dvd _ _ (fun i _ => ?_)
    refine Dvd.dvd.mul_left ?_ _
    have := pow_padicValNat_dvd (p := 2) (n := x n ((σ i : ℕ) + i) + 1)
    exact_mod_cast this
  unfold termInt
  rw [pow_add]
  refine (mul_dvd_mul_left _ hp).trans ?_
  exact ⟨(Equiv.Perm.sign σ : ℤ), by ring⟩

theorem D_pow_H_dvd (n s : ℕ) :
    ∃ J : ℤ, (D n s : ℚ) ^ s * H n s ((n : ℚ) + 1) =
      2 ^ (s * (s - 1) + minDepth n s) * J := by
  have hsum : (D n s : ℚ) ^ s * H n s ((n : ℚ) + 1) =
      ((∑ σ : Equiv.Perm (Fin s), termInt n s σ : ℤ) : ℚ) := by
    rw [H, Matrix.det_apply, Finset.mul_sum]
    push_cast
    refine Finset.sum_congr rfl (fun σ _ => ?_)
    rw [← term_eq, Units.smul_def, zsmul_eq_mul]
    rfl
  obtain ⟨J, hJ⟩ := Finset.dvd_sum (fun σ (_ : σ ∈ Finset.univ) => two_pow_dvd_termInt n s σ)
  refine ⟨J, ?_⟩
  rw [hsum, hJ]
  push_cast
  ring

/-! ## The primitive form -/

theorem content_pos {α β : ℤ} (h : nontrivial α β) : 0 < content α β := by
  unfold content
  exact_mod_cast Int.gcd_pos_iff.mpr (by unfold nontrivial at h; tauto)

theorem content_dvd_left (α β : ℤ) : content α β ∣ α := Int.gcd_dvd_left α β

theorem content_dvd_add (α β : ℤ) : content α β ∣ α + β :=
  dvd_add (Int.gcd_dvd_left α β) (Int.gcd_dvd_right α β)

theorem content_mul_formA (α β : ℤ) : content α β * formA α β = α :=
  Int.mul_ediv_cancel' (content_dvd_left α β)

theorem content_mul_formB (α β : ℤ) : content α β * formB α β = α + β :=
  Int.mul_ediv_cancel' (content_dvd_add α β)

theorem content_mul_Lval (n : ℕ) (α β : ℤ) :
    content α β * Lval n α β = α * ((n : ℤ) + 1) + β := by
  have hA := content_mul_formA α β
  have hB := content_mul_formB α β
  unfold Lval
  linear_combination (n : ℤ) * hA + hB

theorem gcd_form {α β : ℤ} (h : nontrivial α β) : Int.gcd (formA α β) (formB α β) = 1 := by
  have hg := content_pos h
  have e : Int.gcd (content α β * formA α β) (content α β * formB α β) =
      (content α β).natAbs * Int.gcd (formA α β) (formB α β) := Int.gcd_mul_left _ _ _
  rw [content_mul_formA, content_mul_formB] at e
  have e2 : Int.gcd α (α + β) = Int.gcd α β := by
    simp
  have e3 : (content α β).natAbs = Int.gcd α β := by
    unfold content; simp
  rw [e2, e3] at e
  have hpos : 0 < Int.gcd α β := by
    rw [← e3]; exact Int.natAbs_pos.mpr hg.ne'
  nlinarith [e]

theorem content_mul_Lval_eq (n s : ℕ) (α β : ℤ) (hc : IsCoeffs n s α β) :
    (content α β : ℚ) * (Lval n α β : ℚ) =
      (D n s : ℚ) ^ s * ((2 : ℚ) ^ ((s - 1) * (s - 2)))⁻¹ * H n s ((n : ℚ) + 1) := by
  have h1 := content_mul_Lval n α β
  have h2 := hc ((n : ℚ) + 1)
  rw [det_D_Nmat_eq] at h2
  have h1' : (content α β : ℚ) * (Lval n α β : ℚ) = α * ((n : ℚ) + 1) + β := by
    exact_mod_cast h1
  rw [h1']
  exact h2.symm

theorem nu_le_val (n s : ℕ) (hs : 2 ≤ s) (α β : ℤ) (hc : IsCoeffs n s α β)
    (hnt : nontrivial α β) (hL : Lval n α β ≠ 0) :
    nu n s α β ≤ (padicValInt 2 (Lval n α β) : ℤ) := by
  obtain ⟨J, hJ⟩ := D_pow_H_dvd n s
  have hid := content_mul_Lval_eq n s α β hc
  have hE : s * (s - 1) + minDepth n s =
      (s - 1) * (s - 2) + (2 * s - 2 + minDepth n s) := by
    obtain ⟨t, rfl⟩ : ∃ t, s = t + 2 := ⟨s - 2, by omega⟩
    have e1 : t + 2 - 1 = t + 1 := by omega
    have e2 : t + 2 - 2 = t := by omega
    have e3 : 2 * (t + 2) - 2 = 2 * t + 2 := by omega
    rw [e1, e2, e3]
    ring
  have hq : ((content α β * Lval n α β : ℤ) : ℚ) =
      ((2 ^ (2 * s - 2 + minDepth n s) * J : ℤ) : ℚ) := by
    push_cast
    rw [hid, mul_right_comm, hJ, hE, pow_add]
    field_simp
  have hz : content α β * Lval n α β = 2 ^ (2 * s - 2 + minDepth n s) * J := by
    exact_mod_cast hq
  have hdvd : ((2 : ℕ) : ℤ) ^ (2 * s - 2 + minDepth n s) ∣ content α β * Lval n α β := by
    rw [hz]
    exact ⟨J, by push_cast; ring⟩
  have hg := content_pos hnt
  rw [padicValInt_dvd_iff] at hdvd
  rcases hdvd with h0 | hle
  · exact absurd h0 (mul_ne_zero hg.ne' hL)
  · rw [padicValInt.mul hg.ne' hL] at hle
    have hv : padicValInt 2 (content α β) = padicValNat 2 (Int.gcd α β) := by
      unfold content
      exact padicValInt.of_nat
    rw [hv] at hle
    unfold nu
    omega

/-! ## Hankel determinants of a sequence with a recurrence defect -/

/-- The leading `m × m` Hankel determinant of a sequence. -/
def hdet (u : ℕ → ℚ) (m : ℕ) : ℚ := (Matrix.of fun i j : Fin m => u (i + j)).det

/-- The residual `e_j = u_(j+m) - sum_(k<m) q_k u_(j+k)`. -/
def resid (u : ℕ → ℚ) (m : ℕ) (q : ℕ → ℚ) (j : ℕ) : ℚ :=
  u (j + m) - ∑ k ∈ Finset.range m, q k * u (j + k)

theorem of_mul_of {N : ℕ} (f g : ℕ → ℕ → ℚ) :
    (Matrix.of fun i j : Fin N => f i j) * (Matrix.of fun i j : Fin N => g i j) =
      Matrix.of fun i j : Fin N => ∑ a ∈ Finset.range N, f i a * g a j := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.of_apply]
  exact Fin.sum_univ_eq_sum_range (fun a => f i a * g a j) N

/-- The unipotent column operation matrix. -/
def colOp (m : ℕ) (q : ℕ → ℚ) (a j : ℕ) : ℚ :=
  (if a = j then 1 else 0) + (if m ≤ j ∧ j - m ≤ a ∧ a < j then -q (a - (j - m)) else 0)

theorem det_colOp (N m : ℕ) (q : ℕ → ℚ) :
    (Matrix.of fun a j : Fin N => colOp m q a j).det = 1 := by
  rw [Matrix.det_of_isUpperTriangular]
  · simp [colOp]
  · intro i j hij
    have hij' : (j : ℕ) < (i : ℕ) := hij
    have h1 : ¬ (i : ℕ) = j := by omega
    have h2 : ¬ i < j := by rw [Fin.lt_def]; omega
    simp [colOp, h1, h2]

theorem hankel_mul_colOp (u : ℕ → ℚ) (N m : ℕ) (q : ℕ → ℚ) :
    (Matrix.of fun i j : Fin N => u (i + j)) * (Matrix.of fun a j : Fin N => colOp m q a j) =
      Matrix.of fun i j : Fin N =>
        if (j : ℕ) < m then u (i + j) else resid u m q ((i : ℕ) + j - m) := by
  refine (of_mul_of (fun a b => u (a + b)) (fun a b => colOp m q a b)).trans ?_
  ext i j
  simp only [Matrix.of_apply]
  have hj := j.2
  simp only [colOp, mul_add, Finset.sum_add_distrib]
  have h1 : ∑ x ∈ Finset.range N, u (i + x) * (if x = (j : ℕ) then 1 else 0) = u (i + j) := by
    simp [hj]
  have h2 : ∑ x ∈ Finset.range N, u (i + x) *
      (if m ≤ (j : ℕ) ∧ (j : ℕ) - m ≤ x ∧ x < (j : ℕ) then -q (x - ((j : ℕ) - m)) else 0) =
        if (j : ℕ) < m then 0
        else -∑ k ∈ Finset.range m, q k * u (i + ((j : ℕ) - m) + k) := by
    by_cases hjm : (j : ℕ) < m
    · have hnm : ¬ m ≤ (j : ℕ) := by omega
      simp [hjm, hnm]
    · simp only [hjm, ↓reduceIte]
      have hfil : (Finset.range N).filter
          (fun x => m ≤ (j : ℕ) ∧ (j : ℕ) - m ≤ x ∧ x < (j : ℕ)) =
            Finset.Ico ((j : ℕ) - m) j := by
        ext x
        simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
        omega
      calc _ = ∑ x ∈ (Finset.range N).filter
              (fun x => m ≤ (j : ℕ) ∧ (j : ℕ) - m ≤ x ∧ x < (j : ℕ)),
              -(q (x - ((j : ℕ) - m)) * u (i + x)) := by
            rw [Finset.sum_filter]
            refine Finset.sum_congr rfl (fun x _ => ?_)
            split_ifs <;> ring
        _ = _ := by
            rw [hfil, Finset.sum_neg_distrib, Finset.sum_Ico_eq_sum_range]
            congr 1
            have hjm' : (j : ℕ) - ((j : ℕ) - m) = m := by omega
            rw [hjm']
            refine Finset.sum_congr rfl (fun k _ => ?_)
            have a1 : (j : ℕ) - m + k - ((j : ℕ) - m) = k := by omega
            have a2 : (i : ℕ) + ((j : ℕ) - m + k) = i + ((j : ℕ) - m) + k := by omega
            rw [a1, a2]
  rw [h1, h2]
  by_cases hjm : (j : ℕ) < m
  · simp [hjm]
  · simp only [hjm, ↓reduceIte, resid]
    have e1 : (i : ℕ) + j - m + m = i + j := by omega
    rw [e1]
    have e2 : ∀ k, (i : ℕ) + ((j : ℕ) - m) + k = (i : ℕ) + j - m + k := by
      intro k; omega
    simp only [e2]
    ring

theorem det_antitriangular (v : ℕ) (c : ℕ → ℚ) (hz : ∀ k, k < v → c k = 0) (hne : c v ≠ 0) :
    (Matrix.of fun r l : Fin (v + 1) => c (r + l)).det ≠ 0 := by
  intro h0
  have hp := Matrix.det_permute' (Fin.revPerm : Equiv.Perm (Fin (v + 1)))
    (Matrix.of fun r l : Fin (v + 1) => c (r + l))
  rw [h0, mul_zero] at hp
  rw [Matrix.det_of_isLowerTriangular] at hp
  · simp [Fin.revPerm] at hp
    rw [Finset.prod_eq_zero_iff] at hp
    obtain ⟨i, _, hi⟩ := hp
    have hi2 : (i : ℕ) + (v - i) = v := by have := i.2; omega
    rw [hi2] at hi
    exact hne hi
  · intro i j hij
    have hij' : (i : ℕ) < (j : ℕ) := hij
    simp only [Matrix.submatrix_apply, Matrix.of_apply, id, Fin.revPerm_apply, Fin.val_rev]
    exact hz _ (by omega)

theorem hdet_succ_ne_zero (u : ℕ → ℚ) (m v : ℕ) (q : ℕ → ℚ) (hm : hdet u m ≠ 0)
    (he : ∀ j, j < m + v → resid u m q j = 0) (hne : resid u m q (m + v) ≠ 0) :
    hdet u (m + (v + 1)) ≠ 0 := by
  have h1 : hdet u (m + (v + 1)) = (Matrix.of fun i j : Fin (m + (v + 1)) =>
      if (j : ℕ) < m then u (i + j) else resid u m q ((i : ℕ) + j - m)).det := by
    rw [← hankel_mul_colOp u (m + (v + 1)) m q, Matrix.det_mul, det_colOp, mul_one]
    rfl
  rw [h1, ← Matrix.det_submatrix_equiv_self (finSumFinEquiv : Fin m ⊕ Fin (v + 1) ≃ _)]
  have hb : (Matrix.of fun i j : Fin (m + (v + 1)) =>
      if (j : ℕ) < m then u (i + j) else resid u m q ((i : ℕ) + j - m)).submatrix
        (finSumFinEquiv : Fin m ⊕ Fin (v + 1) ≃ _) finSumFinEquiv =
      Matrix.fromBlocks (Matrix.of fun i j : Fin m => u (i + j)) 0
        (Matrix.of fun (r : Fin (v + 1)) (j : Fin m) => u ((m + r) + j))
        (Matrix.of fun r l : Fin (v + 1) => resid u m q (m + (r + l))) := by
    ext (i | i) (j | j)
    · simp
    · simp only [Matrix.submatrix_apply, finSumFinEquiv_apply_left, finSumFinEquiv_apply_right,
        Matrix.of_apply, Fin.val_castAdd, Fin.val_natAdd, Matrix.fromBlocks_apply₁₂,
        Matrix.zero_apply]
      have : ¬ (m + (j : ℕ) < m) := by omega
      simp only [this, ↓reduceIte]
      have e : (i : ℕ) + (m + j) - m = i + j := by omega
      rw [e]
      exact he _ (by have := i.2; omega)
    · simp
    · simp only [Matrix.submatrix_apply, finSumFinEquiv_apply_right,
        Matrix.of_apply, Fin.val_natAdd, Matrix.fromBlocks_apply₂₂]
      have : ¬ (m + (j : ℕ) < m) := by omega
      simp only [this, ↓reduceIte]
      have e : m + (i : ℕ) + (m + j) - m = m + (i + j) := by omega
      rw [e]
  rw [hb, Matrix.det_fromBlocks_zero₁₂]
  refine mul_ne_zero hm ?_
  refine det_antitriangular v (fun k => resid u m q (m + k)) (fun k hk => he _ (by omega)) hne

theorem hankel_recurrence (u : ℕ → ℚ) (M : ℕ) (h0 : u 0 ≠ 0)
    (hz : ∀ m, M ≤ m → hdet u m = 0) :
    ∃ (m : ℕ) (q : ℕ → ℚ), 1 ≤ m ∧ ∀ j, resid u m q j = 0 := by
  have h1 : hdet u 1 ≠ 0 := by simpa [hdet] using h0
  set m := Nat.findGreatest (fun m => hdet u m ≠ 0) (M + 1) with hmdef
  have hm1 : 1 ≤ m := Nat.le_findGreatest (by omega) h1
  have hm : hdet u m ≠ 0 := Nat.findGreatest_spec (P := fun m => hdet u m ≠ 0) (by omega) h1
  have hgt : ∀ m', m < m' → hdet u m' = 0 := by
    intro m' hm'
    by_cases hle : m' ≤ M + 1
    · have := Nat.findGreatest_is_greatest (P := fun m => hdet u m ≠ 0) hm' hle
      simpa using this
    · exact hz m' (by omega)
  -- solve for the coefficients
  set A : Matrix (Fin m) (Fin m) ℚ := Matrix.of fun i j : Fin m => u (i + j) with hA
  have hAdet : IsUnit A.det := isUnit_iff_ne_zero.mpr hm
  let q' : Fin m → ℚ := A⁻¹.mulVec (fun i : Fin m => u (i + m))
  have hAq : A.mulVec q' = fun i : Fin m => u (i + m) := by
    simp only [q', Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv A hAdet, Matrix.one_mulVec]
  let q : ℕ → ℚ := fun k => if h : k < m then q' ⟨k, h⟩ else 0
  refine ⟨m, q, hm1, ?_⟩
  have hlow : ∀ j, j < m → resid u m q j = 0 := by
    intro j hj
    have := congrFun hAq ⟨j, hj⟩
    simp only [Matrix.mulVec, dotProduct, hA, Matrix.of_apply] at this
    unfold resid
    rw [← this, sub_eq_zero]
    rw [Finset.sum_range (fun k => q k * u (j + k))]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    simp [q, mul_comm]
  by_contra hall
  push Not at hall
  classical
  let j0 := Nat.find hall
  have hj0 : resid u m q j0 ≠ 0 := Nat.find_spec hall
  have hjmin : ∀ j, j < j0 → resid u m q j = 0 := by
    intro j hj
    have := Nat.find_min hall hj
    push Not at this
    exact this
  have hmj : m ≤ j0 := by
    by_contra h
    exact hj0 (hlow j0 (by omega))
  have key := hdet_succ_ne_zero u m (j0 - m) q hm
    (fun j hj => hjmin j (by omega)) (by rw [show m + (j0 - m) = j0 by omega]; exact hj0)
  exact key (hgt _ (by omega))

/-! ## A window recurrence over a finite alphabet is eventually periodic -/

theorem eventually_periodic_of_window (ω : ℕ → ℕ) (hω : ∀ t, ω t < 2) (m : ℕ)
    (G : (ℕ → ℕ) → ℕ) (hG : ∀ w w' : ℕ → ℕ, (∀ i, i < m → w i = w' i) → G w = G w')
    (hrec : ∀ j, ω (j + m) = G (fun i => ω (j + i))) :
    ∃ t0 L : ℕ, 0 < L ∧ ∀ t, t0 ≤ t → ω (t + L) = ω t := by
  let f : ℕ → (Fin m → Fin 2) := fun j i => ⟨ω (j + i), hω _⟩
  obtain ⟨x, y, hxy, hf⟩ := Finite.exists_ne_map_eq_of_infinite f
  -- order the two indices
  have key : ∀ x y : ℕ, x < y → f x = f y → ∃ t0 L : ℕ, 0 < L ∧ ∀ t, t0 ≤ t → ω (t + L) = ω t := by
    intro x y hlt hf
    have hwin : ∀ i, i < m → ω (x + i) = ω (y + i) := by
      intro i hi
      have := congrFun hf ⟨i, hi⟩
      simpa [f] using this
    have hall : ∀ k, ω (x + k) = ω (y + k) := by
      intro k
      induction k using Nat.strong_induction_on with
      | _ k ih =>
        by_cases hk : k < m
        · exact hwin k hk
        · obtain ⟨k', rfl⟩ : ∃ k', k = k' + m := ⟨k - m, by omega⟩
          have e1 : x + (k' + m) = (x + k') + m := by ring
          have e2 : y + (k' + m) = (y + k') + m := by ring
          rw [e1, e2, hrec (x + k'), hrec (y + k')]
          apply hG
          intro i hi
          have := ih (k' + i) (by omega)
          simpa [add_assoc] using this
    refine ⟨x, y - x, by omega, fun t ht => ?_⟩
    have := hall (t - x)
    have e1 : x + (t - x) = t := by omega
    have e2 : y + (t - x) = t + (y - x) := by omega
    rw [e1, e2] at this
    exact this.symm
  rcases Nat.lt_or_gt_of_ne hxy with h | h
  · exact key x y h hf
  · exact key y x h hf.symm

/-! ## A recurrence for `c` forces the parity word to be eventually periodic -/

theorem b_ne_zero (n t : ℕ) : b n t ≠ 0 := by
  unfold b; positivity

theorem oddCount_Ico (n j k m : ℕ) (hk : k ≤ m) :
    oddCount n (j + m) = oddCount n (j + k) + ∑ l ∈ Finset.Ico k m, omega n (j + l) := by
  have h := Finset.sum_Ico_consecutive (fun l => omega n l) (Nat.zero_le (j + k))
    (show j + k ≤ j + m by omega)
  have hs : ∑ l ∈ Finset.Ico k m, omega n (j + l) =
      ∑ i ∈ Finset.Ico (j + k) (j + m), omega n i := by
    rw [Finset.sum_Ico_add (fun l => omega n l) k m j, add_comm k j, add_comm m j]
  rw [hs]
  unfold oddCount
  rw [Finset.range_eq_Ico, Finset.range_eq_Ico]
  exact h.symm

theorem c_ratio (n j k m : ℕ) (hk : k ≤ m) :
    c n (j + k) = (1 - (omega n (j + k) : ℚ)) *
      (3 ^ (∑ l ∈ Finset.Ico k m, omega n (j + l)) * b n (j + m)) := by
  have h := oddCount_Ico n j k m hk
  unfold c b
  rw [h, pow_add]
  field_simp

/-- The window functional of the `c`-recurrence. -/
def Psi (m : ℕ) (a : ℕ → ℚ) (w : ℕ → ℕ) : ℚ :=
  ∑ k ∈ Finset.range m, a k * (1 - (w k : ℚ)) * (3 : ℚ) ^ (∑ l ∈ Finset.Ico k m, w l)

/-- The next parity read off a window. -/
def Gfun (m : ℕ) (a : ℕ → ℚ) (w : ℕ → ℕ) : ℕ :=
  if -(Psi m a w) / a m = 1 then 0 else 1

theorem Gfun_congr (m : ℕ) (a : ℕ → ℚ) (w w' : ℕ → ℕ) (h : ∀ i, i < m → w i = w' i) :
    Gfun m a w = Gfun m a w' := by
  have : Psi m a w = Psi m a w' := by
    unfold Psi
    refine Finset.sum_congr rfl (fun k hk => ?_)
    have hk' := Finset.mem_range.mp hk
    rw [h k hk', Finset.sum_congr rfl (fun l hl => h l (by simp at hl; omega))]
  unfold Gfun
  rw [this]

theorem omega_window_rec (n m : ℕ) (a : ℕ → ℚ) (ha : a m ≠ 0)
    (hrec : ∀ j, ∑ k ∈ Finset.range (m + 1), a k * c n (j + k) = 0) (j : ℕ) :
    omega n (j + m) = Gfun m a (fun i => omega n (j + i)) := by
  have h1 := hrec j
  rw [Finset.sum_range_succ] at h1
  have h2 : (Psi m a (fun i => omega n (j + i)) + a m * (1 - (omega n (j + m) : ℚ))) *
      b n (j + m) = 0 := by
    rw [← h1, Psi, add_mul, Finset.sum_mul]
    congr 1
    · refine Finset.sum_congr rfl (fun k hk => ?_)
      have hk' := Finset.mem_range.mp hk
      rw [c_ratio n j k m (by omega)]
      ring
    · rw [c_ratio n j m m le_rfl]
      simp
      ring
  have h3 : Psi m a (fun i => omega n (j + i)) + a m * (1 - (omega n (j + m) : ℚ)) = 0 := by
    rcases mul_eq_zero.mp h2 with h | h
    · exact h
    · exact absurd h (b_ne_zero n _)
  unfold Gfun
  rcases omega_cases n (j + m) with hp | hp
  · rw [hp] at h3 ⊢
    have : -(Psi m a fun i => omega n (j + i)) / a m = 1 := by
      field_simp
      simp at h3
      linarith
    simp [this]
  · rw [hp] at h3 ⊢
    have : -(Psi m a fun i => omega n (j + i)) / a m ≠ 1 := by
      intro h
      field_simp at h
      simp at h3
      rw [h3] at h
      simp at h
      exact ha (by linarith)
    simp [this]

theorem omega_eventually_periodic (n m : ℕ) (a : ℕ → ℚ) (ha : a m ≠ 0)
    (hrec : ∀ j, ∑ k ∈ Finset.range (m + 1), a k * c n (j + k) = 0) :
    ∃ t0 L : ℕ, 0 < L ∧ ∀ t, t0 ≤ t → omega n (t + L) = omega n t :=
  eventually_periodic_of_window (omega n)
    (fun t => by rcases omega_cases n t with h | h <;> omega) m (Gfun m a)
    (Gfun_congr m a) (omega_window_rec n m a ha hrec)

/-! ## From vanishing Hankel determinants to a recurrence for `c` -/

theorem c_recurrence (n M : ℕ) (hz : ∀ m, M ≤ m → H n m ((n : ℚ) + 1) = 0) :
    ∃ (m : ℕ) (a : ℕ → ℚ), a m ≠ 0 ∧
      ∀ j, ∑ k ∈ Finset.range (m + 1), a k * c n (j + k) = 0 := by
  set u : ℕ → ℚ := fun t => h n t ((n : ℚ) + 1) with hu
  have hu0 : u 0 ≠ 0 := by
    simp only [hu, h_zero]; positivity
  obtain ⟨m, q, hm, hres⟩ := hankel_recurrence u M hu0 hz
  have hd : ∀ t, u (t + 1) - u t = 2 ^ t * c n t := by
    intro t; simp only [hu, h_succ]; ring
  refine ⟨m, fun k => if k < m then -(q k * 2 ^ k) else 2 ^ m, by simp, fun j => ?_⟩
  have hdiff : resid u m q (j + 1) - resid u m q j =
      2 ^ (j + m) * c n (j + m) - ∑ k ∈ Finset.range m, q k * (2 ^ (j + k) * c n (j + k)) := by
    have hs : ∑ k ∈ Finset.range m, q k * u (j + 1 + k) - ∑ k ∈ Finset.range m, q k * u (j + k) =
        ∑ k ∈ Finset.range m, q k * (2 ^ (j + k) * c n (j + k)) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl (fun k _ => ?_)
      rw [← hd (j + k), show j + 1 + k = (j + k) + 1 by ring]
      ring
    have h1 : u (j + 1 + m) - u (j + m) = 2 ^ (j + m) * c n (j + m) := by
      rw [← hd (j + m), show j + 1 + m = (j + m) + 1 by ring]
    unfold resid
    linear_combination h1 - hs
  rw [hres (j + 1), hres j] at hdiff
  rw [Finset.sum_range_succ]
  have hsum : ∑ k ∈ Finset.range m, (if k < m then -(q k * 2 ^ k) else 2 ^ m) * c n (j + k) =
      ∑ k ∈ Finset.range m, -(q k * 2 ^ k * c n (j + k)) := by
    refine Finset.sum_congr rfl (fun k hk => ?_)
    simp only [Finset.mem_range.mp hk, ↓reduceIte]
    ring
  rw [hsum]
  simp only [lt_irrefl, ↓reduceIte]
  have h2 : (2 : ℚ) ^ j * (∑ k ∈ Finset.range m, -(q k * 2 ^ k * c n (j + k)) +
      2 ^ m * c n (j + m)) = 0 := by
    rw [Finset.sum_neg_distrib, mul_add, mul_neg, Finset.mul_sum]
    have : ∀ k ∈ Finset.range m, (2 : ℚ) ^ j * (q k * 2 ^ k * c n (j + k)) =
        q k * (2 ^ (j + k) * c n (j + k)) := by
      intro k _; ring
    rw [Finset.sum_congr rfl this]
    linear_combination -hdiff
  rcases mul_eq_zero.mp h2 with h | h
  · exact absurd h (by positivity)
  · exact h

/-! ## A divergent orbit has no eventually periodic parity word -/

/-- The multiplier of the affine map of the next `k` parity steps from time `t`. -/
def Aw (n t : ℕ) : ℕ → ℕ
  | 0 => 1
  | k + 1 => 3 ^ omega n (t + k) * Aw n t k

/-- The additive constant of the affine map of the next `k` parity steps from time `t`. -/
def Cw (n t : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => 3 ^ omega n (t + k) * Cw n t k + 2 ^ k * omega n (t + k)

theorem x_formula (n t k : ℕ) : 2 ^ k * x n (t + k) = Aw n t k * x n t + Cw n t k := by
  induction k with
  | zero => simp [Aw, Cw]
  | succ k ih =>
    have h := two_mul_x_succ n (t + k)
    rw [← add_assoc, pow_succ, Aw, Cw]
    calc 2 ^ k * 2 * x n (t + k + 1) = 2 ^ k * (2 * x n (t + k + 1)) := by ring
      _ = 2 ^ k * (3 ^ omega n (t + k) * x n (t + k) + omega n (t + k)) := by rw [h]
      _ = 3 ^ omega n (t + k) * (2 ^ k * x n (t + k)) + 2 ^ k * omega n (t + k) := by ring
      _ = _ := by rw [ih]; ring

theorem Aw_odd (n t k : ℕ) : Odd (Aw n t k) := by
  induction k with
  | zero => simp [Aw]
  | succ k ih => exact (Odd.pow (by decide : Odd 3)).mul ih

theorem Aw_Cw_shift (n t0 L : ℕ) (hper : ∀ t, t0 ≤ t → omega n (t + L) = omega n t)
    (t : ℕ) (ht : t0 ≤ t) (k : ℕ) :
    Aw n (t + L) k = Aw n t k ∧ Cw n (t + L) k = Cw n t k := by
  induction k with
  | zero => simp [Aw, Cw]
  | succ k ih =>
    have h1 : omega n (t + L + k) = omega n (t + k) := by
      rw [show t + L + k = (t + k) + L by ring]
      exact hper _ (by omega)
    simp only [Aw, Cw, h1, ih.1, ih.2, and_self]

theorem not_tendsto_of_periodic (n t0 L : ℕ) (hL : 0 < L)
    (hper : ∀ t, t0 ≤ t → omega n (t + L) = omega n t) :
    ¬ Filter.Tendsto (x n) Filter.atTop Filter.atTop := by
  intro htend
  set A : ℕ := Aw n t0 L with hA
  set C : ℕ := Cw n t0 L with hC
  -- the affine map along the periodic blocks
  have hblock : ∀ i : ℕ, Aw n (t0 + i * L) L = A ∧ Cw n (t0 + i * L) L = C := by
    intro i
    induction i with
    | zero => simp [hA, hC]
    | succ i ih =>
      have := Aw_Cw_shift n t0 L hper (t0 + i * L) (by omega) L
      rw [show t0 + (i + 1) * L = t0 + i * L + L by ring, this.1, this.2]
      exact ih
  have hstep : ∀ i : ℕ, 2 ^ L * x n (t0 + (i + 1) * L) = A * x n (t0 + i * L) + C := by
    intro i
    have := x_formula n (t0 + i * L) L
    rw [(hblock i).1, (hblock i).2] at this
    rw [show t0 + (i + 1) * L = t0 + i * L + L by ring]
    exact this
  have hAodd : Odd A := Aw_odd n t0 L
  -- the integer invariant
  set e : ℤ := 2 ^ L - A with he
  set mm : ℕ → ℤ := fun i => e * x n (t0 + i * L) - C with hmm
  have hmstep : ∀ i, 2 ^ L * mm (i + 1) = A * mm i := by
    intro i
    have h := hstep i
    have h' : (2 : ℤ) ^ L * x n (t0 + (i + 1) * L) = A * x n (t0 + i * L) + C := by
      exact_mod_cast h
    simp only [hmm, he]
    linear_combination ((2 : ℤ) ^ L - A) * h'
  have hmpow : ∀ i, (2 : ℤ) ^ (L * i) * mm i = (A : ℤ) ^ i * mm 0 := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      rw [mul_add, mul_one, pow_add, mul_assoc, hmstep, ← mul_assoc, mul_comm ((2 : ℤ) ^ (L * i)),
        mul_assoc, ih, pow_succ]
      ring
  have hcop : IsCoprime ((2 : ℤ) ^ (L * (mm 0).natAbs)) ((A : ℤ) ^ (mm 0).natAbs) := by
    refine IsCoprime.pow ?_
    have : IsCoprime (2 : ℤ) (A : ℤ) := by
      have h2 : Nat.Coprime 2 A := Nat.coprime_two_left.mpr hAodd
      exact_mod_cast Nat.isCoprime_iff_coprime.mpr h2
    exact this
  have hdvd : (2 : ℤ) ^ (L * (mm 0).natAbs) ∣ mm 0 := by
    have h1 : (2 : ℤ) ^ (L * (mm 0).natAbs) ∣ (A : ℤ) ^ (mm 0).natAbs * mm 0 :=
      ⟨mm (mm 0).natAbs, (hmpow _).symm⟩
    exact hcop.dvd_of_dvd_mul_left h1
  have hm0 : mm 0 = 0 := by
    apply Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hdvd
    rw [Int.natAbs_pow]
    have h2 : (2 : ℤ).natAbs = 2 := rfl
    rw [h2]
    calc (mm 0).natAbs < 2 ^ (mm 0).natAbs := Nat.lt_two_pow_self
      _ ≤ 2 ^ (L * (mm 0).natAbs) := Nat.pow_le_pow_right (by norm_num) (Nat.le_mul_of_pos_left _ hL)
  have hmall : ∀ i, mm i = 0 := by
    intro i
    induction i with
    | zero => exact hm0
    | succ i ih =>
      have := hmstep i
      rw [ih, mul_zero] at this
      exact (mul_eq_zero.mp this).resolve_left (by positivity)
  have heodd : e ≠ 0 := by
    intro h0
    have h1 : (2 : ℤ) ^ L = A := by linarith
    have h2 : 2 ^ L = A := by exact_mod_cast h1
    have h3 : Even A := by
      rw [← h2]; exact Nat.even_pow.mpr ⟨even_two, hL.ne'⟩
    exact (Nat.not_even_iff_odd.mpr hAodd) h3
  have hconst : ∀ i, x n (t0 + i * L) = x n t0 := by
    intro i
    have h1 := hmall i
    have h2 := hmall 0
    simp only [hmm] at h1 h2
    have : e * (x n (t0 + i * L) : ℤ) = e * x n (t0 + 0 * L) := by linarith
    have := mul_left_cancel₀ heodd this
    simpa using this
  obtain ⟨T, hT⟩ := Filter.tendsto_atTop_atTop.mp htend (x n t0 + 1)
  have := hT (t0 + T * L) (by nlinarith)
  rw [hconst T] at this
  omega

/-! ## Nonvanishing along a divergent orbit -/

theorem H_nonvanishing (n : ℕ) (htend : Filter.Tendsto (x n) Filter.atTop Filter.atTop)
    (M : ℕ) : ∃ m, M ≤ m ∧ H n m ((n : ℚ) + 1) ≠ 0 := by
  by_contra hcon
  have hz : ∀ m, M ≤ m → H n m ((n : ℚ) + 1) = 0 := by
    intro m hm
    by_contra hne
    exact hcon ⟨m, hm, hne⟩
  obtain ⟨m, a, ha, hrec⟩ := c_recurrence n M hz
  obtain ⟨t0, L, hL, hper⟩ := omega_eventually_periodic n m a ha hrec
  exact not_tendsto_of_periodic n t0 L hL hper htend

theorem D_pos (n s : ℕ) : (D n s : ℚ) ≠ 0 := by
  unfold D; positivity

theorem unbounded_nonvanishing (n : ℕ) (htend : Filter.Tendsto (x n) Filter.atTop Filter.atTop)
    (S : ℕ) : ∃ s : ℕ, S ≤ s ∧ 2 ≤ s ∧ ∃ α β : ℤ, IsCoeffs n s α β ∧ nontrivial α β ∧
      Lval n α β ≠ 0 := by
  obtain ⟨s, hs, hH⟩ := H_nonvanishing n htend (max S 2)
  refine ⟨s, le_trans (le_max_left _ _) hs, le_trans (le_max_right _ _) hs, ?_⟩
  obtain ⟨α, β, hc⟩ := exists_coeffs n s (by omega)
  have hid := content_mul_Lval_eq n s α β hc
  have hne : (content α β : ℚ) * (Lval n α β : ℚ) ≠ 0 := by
    rw [hid]
    exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (D_pos n s)) (by positivity)) hH
  refine ⟨α, β, hc, ?_, ?_⟩
  · by_contra hnt
    unfold nontrivial at hnt
    push Not at hnt
    apply hne
    have : content α β = 0 := by
      unfold content; rw [hnt.1, hnt.2]; simp
    rw [this]; simp
  · intro hL
    apply hne
    rw [hL]; simp

/-! ## The height consumer -/

theorem surplus_le (n : ℕ) (hn : 0 < n) (s : ℕ) (hs : 2 ≤ s) (α β : ℤ)
    (hc : IsCoeffs n s α β) (hnt : nontrivial α β) (hL : Lval n α β ≠ 0) :
    surplus n s α β ≤ Real.logb 2 n := by
  have hnu := nu_le_val n s hs α β hc hnt hL
  set Lv := Lval n α β with hLv
  set v := padicValInt 2 Lv with hv
  have hLpos : (0 : ℝ) < |(Lv : ℝ)| := by
    rw [abs_pos]; exact_mod_cast hL
  -- 2^v <= |L|
  have h2v : (2 : ℝ) ^ v ≤ |(Lv : ℝ)| := by
    have hd : ((2 : ℕ) : ℤ) ^ v ∣ Lv := padicValInt_dvd Lv
    have hd' : (2 : ℤ) ^ v ∣ |Lv| := by
      rw [dvd_abs]; exact_mod_cast hd
    have := Int.le_of_dvd (abs_pos.mpr hL) hd'
    have h3 : ((2 : ℤ) ^ v : ℤ) ≤ |Lv| := this
    have h4 : (((2 : ℤ) ^ v : ℤ) : ℝ) ≤ ((|Lv| : ℤ) : ℝ) := by exact_mod_cast h3
    push_cast at h4
    exact h4
  have hvlog : (v : ℝ) ≤ Real.logb 2 |(Lv : ℝ)| := by
    rw [Real.le_logb_iff_rpow_le (by norm_num) hLpos, Real.rpow_natCast]
    exact h2v
  -- |L| <= n (|a| + |b'|)
  set P : ℝ := ((|formA α β| : ℤ) : ℝ) + ((|formB α β| : ℤ) : ℝ) with hP
  have hLle : |(Lv : ℝ)| ≤ n * P := by
    have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
    have e : (Lv : ℝ) = (formA α β : ℝ) * n + (formB α β : ℝ) := by
      rw [hLv]; unfold Lval; push_cast; ring
    rw [e, hP]
    push_cast
    calc |(formA α β : ℝ) * n + (formB α β : ℝ)|
        ≤ |(formA α β : ℝ) * n| + |(formB α β : ℝ)| := abs_add_le _ _
      _ = |(formA α β : ℝ)| * n + |(formB α β : ℝ)| := by
          rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ n)]
      _ ≤ n * (|(formA α β : ℝ)| + |(formB α β : ℝ)|) := by
          nlinarith [abs_nonneg (formB α β : ℝ), abs_nonneg (formA α β : ℝ)]
  have hPpos : 0 < P := by
    have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
    by_contra hP0
    push Not at hP0
    have : (n : ℝ) * P ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hn0.le hP0
    linarith
  have hlog1 : Real.logb 2 |(Lv : ℝ)| ≤ Real.logb 2 ((n : ℝ) * P) :=
    Real.logb_le_logb_of_le (by norm_num) hLpos hLle
  rw [Real.logb_mul (by exact_mod_cast hn.ne') hPpos.ne'] at hlog1
  have hnuR : (nu n s α β : ℝ) ≤ v := by exact_mod_cast hnu
  unfold surplus
  linarith

/-! ## The claim -/

theorem claim : statement := by
  unfold statement
  intro n hn
  refine ⟨fun s hs => exists_coeffs n s (by omega), ?_, unbounded_nonvanishing n, ?_, ?_⟩
  · intro s hs α β hc hnt
    exact ⟨gcd_form hnt, content_mul_Lval_eq n s α β hc,
      fun hL => nu_le_val n s hs α β hc hnt hL⟩
  · intro hbound htend
    obtain ⟨S, hS⟩ := hbound (Real.logb 2 n + 1)
    obtain ⟨s, hsS, hs2, α, β, hc, hnt, hL⟩ := unbounded_nonvanishing n htend S
    have h1 := hS s hsS hs2 α β hc hnt
    have h2 := surplus_le n hn s hs2 α β hc hnt hL
    linarith
  · intro σ α β _ hall htend
    obtain ⟨K, hK⟩ := Filter.tendsto_atTop_atTop.mp htend (Real.logb 2 n + 1)
    obtain ⟨h2, hc, hnt, hL⟩ := hall K
    have h1 := hK K le_rfl
    have h3 := surplus_le n hn (σ K) h2 (α K) (β K) hc hnt hL
    linarith

end Collatz.L1011
