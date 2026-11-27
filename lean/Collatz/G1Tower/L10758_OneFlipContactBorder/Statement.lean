/-
Collatz/G1Tower/L10758_OneFlipContactBorder/Statement.lean -- the
statement of claim L10758 (one-flip contact border).

Wiki claim: wiki/theory/g1_tower/L10758_one_flip_contact_border.
Statement field: Let r>=4, T=2^r-1, c=(T-1)/2, and alpha generate F_(2^r)^*.
Let epsilon_j=(-1)^(Tr(alpha^j)+1_(j=c)), 0<=j<T, and G=sum epsilon_j X^j.
For n=c+1+b<T with b>=r+1 let K be the integer Q-coefficient kernel
of QG-R=0 mod X^T, deg Q<=n, deg R<n. Set ell(Q)=sum_(j=1..n)q_j epsilon_(T-j)
and psi(Q)=(q_0,(q_0+ell(Q))/2). The contact matrix has rank T-n,
rank K=2b+2, and psi(K tensor Z_2)=Z_2^2. The least nonzero rational
contact grade max(deg Q,deg R+1) is at least c-r. For any two integer
contact pairs their cross is even and its X^T coefficient is minus twice
their psi determinant. If that determinant is odd, the complete primitive
residual cross has odd constant and is nonzero at every nonzero rational
clock of positive two-adic valuation.

Rendering notes:

* `F_(2^r)` is `GaloisField 2 r` and `Tr` is `Algebra.trace (ZMod 2)`,
  a `ZMod 2` value whose `.val` is the exponent bit; "alpha generates
  F_(2^r)^*" is that every nonzero element is a natural power of `alpha`.
  `T`, `c` are `T r`, `c r`; `epsilon_j` is `eps r alpha j` and `G` is
  `G r alpha`.
* `n = c+1+b` with `r+1 <= b` and `n < T` are the hypotheses of
  `statement`; `n` is carried as `c r + 1 + b`.
* A contact vector is its coefficient vector `q : Fin (n+1) -> Z`
  (the polynomial `Q` is `qpoly n q`, of degree `<= n`); `K` is
  `contactModule`, the integer vectors for which some integer `R` of
  degree `< n` has `X^T ∣ Q G - R`. "Integer contact pairs" are such a
  `q` with an integer `R`, `deg R < n`, and the residual `S`
  determined by `Q G - R = X^T S`; the cross is `Q_0 R_1 - Q_1 R_0`.
* The contact matrix is `contactMatrix`, rows `i = n, ..., T-1` (as
  `n + i`, `i : Fin (T-n)`) and columns `j = 0, ..., n` with entries
  `epsilon_(i-j)`; its rank is the rank over `Q`.
* `ell` is `ell`, `psi q = (q_0, (q_0 + ell q)/2)` is `psi` with integer
  division; `psiIntegral` records that `q_0 + ell q` is even on `K`, so
  that the division is exact. `psi(K tensor Z_2) = Z_2^2` is stated as
  the `Z_2`-span of the image `psi(K) ⊆ Z_2^2` being everything (the
  image of `K tensor Z_2` is exactly that span).
* "rank K" is `Module.finrank Z K`.
* The least nonzero rational contact grade: every rational pair
  `(Q, R) ≠ (0, 0)` with `deg Q <= n`, `deg R < n` and `X^T ∣ Q G - R`
  has `max(deg Q, deg R + 1) >= c - r` (in `WithBot ℕ`).
* The "determinant" of two pairs is `psi_0 q_0 psi_1 q_1 - ...`, that is
  `det q₀ q₁ = (psi q₀).1 (psi q₁).2 - (psi q₀).2 (psi q₁).1`;
  "even" cross is every coefficient divisible by 2; "the X^T
  coefficient" is `coeff (T r)`.
* The complete primitive residual cross is `primPart` of the residual
  cross `Q_1 S_0 - Q_0 S_1 = (Q_0 R_1 - Q_1 R_0) / X^T`; "odd constant"
  is `Odd (coeff 0)`, and a "nonzero rational clock of positive
  two-adic valuation" is `w : Q`, `w ≠ 0`, `0 < padicValRat 2 w`, at
  which the primitive residual polynomial is evaluated in `Q`.
-/
import Mathlib

namespace Collatz.L10758

open Polynomial

/-- `T = 2^r - 1`. -/
def T (r : ℕ) : ℕ := 2 ^ r - 1

/-- `c = (T-1)/2`. -/
def c (r : ℕ) : ℕ := (T r - 1) / 2

/-- `epsilon_j = (-1)^(Tr(alpha^j) + 1_(j=c))`. -/
noncomputable def eps (r : ℕ) (α : GaloisField 2 r) (j : ℕ) : ℤ :=
  (-1) ^ ((Algebra.trace (ZMod 2) (GaloisField 2 r) (α ^ j)).val + if j = c r then 1 else 0)

/-- `G = sum_(0<=j<T) epsilon_j X^j`. -/
noncomputable def G (r : ℕ) (α : GaloisField 2 r) : ℤ[X] :=
  ∑ j ∈ Finset.range (T r), C (eps r α j) * X ^ j

/-- The polynomial `Q = sum_(j<=n) q_j X^j` of a coefficient vector. -/
noncomputable def qpoly (n : ℕ) (q : Fin (n + 1) → ℤ) : ℤ[X] :=
  ∑ j : Fin (n + 1), C (q j) * X ^ (j : ℕ)

/-- The integer kernel `K`: coefficient vectors `q` with some integer `R`,
`deg R < n`, and `QG - R = 0 mod X^T`. -/
noncomputable def contactModule (r : ℕ) (α : GaloisField 2 r) (n : ℕ) :
    Submodule ℤ (Fin (n + 1) → ℤ) where
  carrier := {q | ∃ R : ℤ[X], R.degree < n ∧ (X ^ T r : ℤ[X]) ∣ qpoly n q * G r α - R}
  zero_mem' := ⟨0, by simp, by simp [qpoly]⟩
  add_mem' := by
    rintro q₁ q₂ ⟨R₁, h₁, d₁⟩ ⟨R₂, h₂, d₂⟩
    refine ⟨R₁ + R₂, (degree_add_le _ _).trans_lt (max_lt h₁ h₂), ?_⟩
    have : qpoly n (q₁ + q₂) * G r α - (R₁ + R₂)
        = (qpoly n q₁ * G r α - R₁) + (qpoly n q₂ * G r α - R₂) := by
      simp only [qpoly, Pi.add_apply, C_add, add_mul, Finset.sum_add_distrib]; ring
    rw [this]
    exact dvd_add d₁ d₂
  smul_mem' := by
    rintro a q ⟨R, h, d⟩
    have hd : (C a * R).degree < n := by
      have h1 : (C a * R).degree ≤ (C a).degree + R.degree := degree_mul_le _ _
      have h2 : (C a).degree + R.degree ≤ 0 + R.degree := add_le_add_left degree_C_le _
      rw [zero_add] at h2
      exact lt_of_le_of_lt (h1.trans h2) h
    refine ⟨C a * R, hd, ?_⟩
    have e : qpoly n (a • q) = C a * qpoly n q := by
      simp [qpoly, Finset.mul_sum, mul_assoc]
    have : qpoly n (a • q) * G r α - C a * R = C a * (qpoly n q * G r α - R) := by
      rw [e]; ring
    rw [this]
    exact Dvd.dvd.mul_left d _

/-- The contact matrix: rows `i = n, ..., T-1` (row `n + i`), columns
`j = 0, ..., n`, entries `epsilon_(i-j)`, over `Q`. -/
noncomputable def contactMatrix (r : ℕ) (α : GaloisField 2 r) (n : ℕ) :
    Matrix (Fin (T r - n)) (Fin (n + 1)) ℚ :=
  fun i j => (eps r α (n + i - j) : ℚ)

/-- `ell(Q) = sum_(j=1..n) q_j epsilon_(T-j)`. -/
noncomputable def ell (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (q : Fin (n + 1) → ℤ) : ℤ :=
  ∑ j : Fin n, q j.succ * eps r α (T r - (j + 1))

/-- `psi(Q) = (q_0, (q_0 + ell(Q))/2)`, with integer division. -/
noncomputable def psi (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (q : Fin (n + 1) → ℤ) : ℤ × ℤ :=
  (q 0, (q 0 + ell r α n q) / 2)

/-- The determinant of the `psi` values of two contact vectors. -/
noncomputable def psiDet (r : ℕ) (α : GaloisField 2 r) (n : ℕ) (q₀ q₁ : Fin (n + 1) → ℤ) : ℤ :=
  (psi r α n q₀).1 * (psi r α n q₁).2 - (psi r α n q₀).2 * (psi r α n q₁).1

/-- The contact matrix has rank `T - n`. -/
def contactRank (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Prop :=
  (contactMatrix r α n).rank = T r - n

/-- `rank K = 2b + 2`. -/
def kernelRank (r : ℕ) (α : GaloisField 2 r) (n b : ℕ) : Prop :=
  Module.finrank ℤ (contactModule r α n) = 2 * b + 2

/-- `q_0 + ell(Q)` is even on `K`, so `psi` has exact halves. -/
def psiIntegral (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Prop :=
  ∀ q ∈ contactModule r α n, 2 ∣ q 0 + ell r α n q

/-- `psi(K ⊗ Z_2) = Z_2^2`: the `Z_2`-span of `psi(K)` is everything. -/
def psiSurjective (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Prop :=
  Submodule.span ℤ_[2]
    ((fun q : Fin (n + 1) → ℤ => (((psi r α n q).1 : ℤ_[2]), ((psi r α n q).2 : ℤ_[2]))) ''
      (contactModule r α n : Set (Fin (n + 1) → ℤ))) = ⊤

/-- The least nonzero rational contact grade `max(deg Q, deg R + 1)` is at
least `c - r`. -/
def gradeBound (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Prop :=
  ∀ Q R : ℚ[X], (Q ≠ 0 ∨ R ≠ 0) → Q.degree ≤ n → R.degree < n →
    (X ^ T r : ℚ[X]) ∣ Q * (G r α).map (Int.castRingHom ℚ) - R →
      ((c r - r : ℕ) : WithBot ℕ) ≤ max Q.degree (R.degree + 1)

/-- The cross of two integer contact pairs is even, its `X^T` coefficient is
`-2` times the `psi` determinant, and for odd determinant the complete
primitive residual cross has odd constant and no zero at a nonzero rational
of positive two-adic valuation. -/
def crossPart (r : ℕ) (α : GaloisField 2 r) (n : ℕ) : Prop :=
  ∀ q₀ ∈ contactModule r α n, ∀ q₁ ∈ contactModule r α n, ∀ R₀ R₁ S₀ S₁ : ℤ[X],
    R₀.degree < n → R₁.degree < n →
    qpoly n q₀ * G r α - R₀ = X ^ T r * S₀ → qpoly n q₁ * G r α - R₁ = X ^ T r * S₁ →
      (∀ k, 2 ∣ (qpoly n q₀ * R₁ - qpoly n q₁ * R₀).coeff k) ∧
      (qpoly n q₀ * R₁ - qpoly n q₁ * R₀).coeff (T r) = -2 * psiDet r α n q₀ q₁ ∧
      (Odd (psiDet r α n q₀ q₁) →
        Odd ((qpoly n q₁ * S₀ - qpoly n q₀ * S₁).primPart.coeff 0) ∧
        ∀ w : ℚ, w ≠ 0 → 0 < padicValRat 2 w →
          aeval w (qpoly n q₁ * S₀ - qpoly n q₀ * S₁).primPart ≠ 0)

/-- The full claim of L10758. -/
def statement : Prop :=
  ∀ r : ℕ, 4 ≤ r → ∀ α : GaloisField 2 r, (∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) →
    ∀ b : ℕ, r + 1 ≤ b → c r + 1 + b < T r →
      contactRank r α (c r + 1 + b) ∧ kernelRank r α (c r + 1 + b) b ∧
      psiIntegral r α (c r + 1 + b) ∧ psiSurjective r α (c r + 1 + b) ∧
      gradeBound r α (c r + 1 + b) ∧ crossPart r α (c r + 1 + b)

end Collatz.L10758
