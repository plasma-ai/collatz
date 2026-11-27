/-
Collatz/ModelsComputation/L11178_QuadraticSourceOddConductor/Statement.lean
-- the statement of claim L11178 (exact conductor and odd nonzero coset
for a quadratic source).

Wiki claim: wiki/theory/models_computation/L11178_quadratic_source_odd_conductor.
Statement field: Use the binary quadratic source, rectangular kernel Gamma, weights W,
source xi and integers nu,D2,D3 defined in Conventions below. For every
binary tape, n>=1, d>=n+1 and J>=0, Gamma has rank d+1-n,
v2(SU-V)>=nu for every lambda in Gamma, and equality holds exactly
when lambda_n is odd. That odd coset is nonempty. The rational image
lambda -> (27U,35U+(2^11/3^7)V) has rank two and smallest common
denominator 2^D2*3^D3. Its cleared integral image has global content
prime to 6. After dividing that entire content, its index I satisfies
v2(I)=D2+11+nu and v3(I)=D3+3. Over Z_2 the normalized image is
exactly {(a,b):a*xi+b is divisible by 2^(D2+11+nu)}, and its first
coordinate projection contains a unit. Over Z_3 its first coordinates
have minimum valuation D3+3 and its second coordinates include a unit.

Rendering notes:

* A binary tape is `ε : ℕ → Bool`, with `epsilon_k = bit ε k` (1 for
  `true`); `E_k` is `bigE ε k`, the sum of `epsilon_0, ..., epsilon_k`.
  `C(k) = k(k-1)/2` is `triC k` (ℕ division, exact).
* The rational constants and summands `h_k`, `f_k`, `H_j` are `ℚ`
  valued (`hk`, `fk`, `Hj`), the matrix `A_(t,j)` is
  `Amat ε J n d : Matrix (Fin n) (Fin (d+1)) ℚ`. `S` is the `ℚ_[2]`
  value `∑' k, (fk ε k : ℚ_[2])` (`Ssrc`; the series is summable
  2-adically, which the proof shows), `xi` is `xiSrc`.
* `Gamma` is the `ℤ`-submodule of `Fin (d+1) → ℤ` cut out by `A * lambda
  = 0` (`kerGamma`); "rank d+1-n" is `Module.finrank ℤ` of it. The
  coordinates are indexed `0, ..., d` by `Fin (d+1)`; `lambda_n` is the
  coordinate `⟨n, _⟩`, which exists because `n + 1 ≤ d`.
* `W_j = q^(-L_j)` is `(q ^ L j)⁻¹`; `U`, `V` are `Usum`, `Vsum` (`ℚ`
  valued, integer `lambda` cast), `Lambda = S U - V` is `Lam` in `ℚ_[2]`.
  `nu`, `D2`, `D3` are the ℕ-valued `nuI`, `D2I`, `D3I` (the formulas
  are over ℕ; the subtraction `J+d-n-1` is exact since `d >= n+1`).
* `v2(x) >= m` is `‖x‖ ≤ (1/2)^m` in `ℚ_[2]` and `v2(x) = m` is
  `‖x‖ = (1/2)^m`; `v2(0) = infinity` is the norm convention.
* The image `lambda -> (27U, 35U + (2^11/3^7) V)` is `imgMap`, valued in
  `ℚ × ℚ`. "Rank two" is `finrank ℤ` of the image of `Gamma`. "Smallest
  common denominator" is the least positive natural `N` with every
  coordinate of `N * imgMap lambda`, `lambda ∈ Gamma`, an integer.
* The "cleared integral image" is `clearedLat`: the `ℤ`-span in `ℤ × ℤ`
  of the integer vectors `N * imgMap lambda`, `N = 2^D2 * 3^D3` the
  common denominator. Its "global content" `g` is the positive gcd of all
  entries of all its vectors (`IsContent`); the statement asserts that
  the content `g` is prime to 6 and that the normalized lattice
  `normLat g` (the vectors `p` with `g * p` in the cleared lattice)
  has the stated index, i.e. `padicValNat` of the index in `ℤ × ℤ`
  (nonzero) at 2 and 3.
* Over `Z_2` "the normalized image" is the `ℤ_[2]`-span `normLat2 g` of
  the normalized integer vectors; it equals the set of `(a, b)` with
  `‖a * xi + b‖ ≤ (1/2)^(D2+11+nu)` (divisibility by `2^(D2+11+nu)` in
  `ℤ_[2]`), and some element has a unit first coordinate. Over `Z_3`
  the `ℤ_[3]`-span of the normalized vectors has the same set of
  valuations as the normalized lattice itself up to the units, so
  "first coordinates have minimum valuation `D3+3`" is stated as: every
  first coordinate of `normLat g` is divisible by `3^(D3+3)` and some
  is not divisible by `3^(D3+4)`; "second coordinates include a unit"
  is: some second coordinate of `normLat g` is not divisible by 3.
-/
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Matrix.Mul
import Mathlib.Topology.Algebra.InfiniteSum.Basic
import Mathlib.NumberTheory.Padics.PadicNumbers
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.GroupTheory.Index

namespace Collatz.L11178

open scoped BigOperators

/-- `epsilon_k` of a binary tape, as a natural number. -/
def bit (ε : ℕ → Bool) (k : ℕ) : ℕ := if ε k then 1 else 0

/-- `E_k = epsilon_0 + ... + epsilon_k`. -/
def bigE (ε : ℕ → Bool) (k : ℕ) : ℕ := ∑ i ∈ Finset.range (k + 1), bit ε i

/-- `C(k) = k(k-1)/2`. -/
def triC (k : ℕ) : ℕ := k * (k - 1) / 2

/-- `q = 2^10/3^8`. -/
def qR : ℚ := 2 ^ 10 / 3 ^ 8

/-- `z0 = 2^38/3^27`. -/
def z0 : ℚ := 2 ^ 38 / 3 ^ 27

/-- `z1 = (32/27) z0`. -/
def z1 : ℚ := 32 / 27 * z0

/-- `c0 = -51/5`. -/
def c0 : ℚ := -51 / 5

/-- `c1 = (56/5)(32/27)^5`. -/
def c1 : ℚ := 56 / 5 * (32 / 27) ^ 5

/-- `c = 2^11/3^7`. -/
def cR : ℚ := 2 ^ 11 / 3 ^ 7

/-- `h_k = (2/3)^E_k (c0 z0^k + c1 z1^k)`. -/
def hk (ε : ℕ → Bool) (k : ℕ) : ℚ :=
  (2 / 3 : ℚ) ^ bigE ε k * (c0 * z0 ^ k + c1 * z1 ^ k)

/-- `f_k = q^C(k) h_k`. -/
def fk (ε : ℕ → Bool) (k : ℕ) : ℚ := qR ^ triC k * hk ε k

/-- `H_j = sum_(k<j) f_k`. -/
def Hj (ε : ℕ → Bool) (j : ℕ) : ℚ := ∑ k ∈ Finset.range j, fk ε k

/-- `S = sum_(k>=0) f_k` in `Q_2`. -/
noncomputable def Ssrc (ε : ℕ → Bool) : ℚ_[2] := ∑' k, ((fk ε k : ℚ) : ℚ_[2])

/-- `xi = -(35 + c S)/27` in `Q_2`. -/
noncomputable def xiSrc (ε : ℕ → Bool) : ℚ_[2] :=
  -(35 + ((cR : ℚ) : ℚ_[2]) * Ssrc ε) / 27

/-- The rectangular matrix `A_(t,j) = q^(tj) h_(J+t+j)`, `0 <= t < n`,
`0 <= j <= d`. -/
def Amat (ε : ℕ → Bool) (J n d : ℕ) : Matrix (Fin n) (Fin (d + 1)) ℚ :=
  fun t j => qR ^ ((t : ℕ) * (j : ℕ)) * hk ε (J + (t : ℕ) + (j : ℕ))

/-- `Gamma = ker(A) ∩ Z^(d+1)`. -/
def kerGamma (ε : ℕ → Bool) (J n d : ℕ) : Submodule ℤ (Fin (d + 1) → ℤ) where
  carrier := {l | ∀ t : Fin n, ∑ j, Amat ε J n d t j * (l j : ℚ) = 0}
  add_mem' := by
    intro a b ha hb t
    have := congrArg₂ (· + ·) (ha t) (hb t)
    simp only [Pi.add_apply, Int.cast_add, mul_add, Finset.sum_add_distrib]
    simpa using this
  zero_mem' := by intro t; simp
  smul_mem' := by
    intro m a ha t
    have := congrArg (fun x => (m : ℚ) * x) (ha t)
    simp only [Pi.smul_apply, smul_eq_mul, Int.cast_mul]
    simpa [Finset.mul_sum, mul_left_comm] using this

/-- `L_j = C(j) + J j`. -/
def Lj (J j : ℕ) : ℕ := triC j + J * j

/-- `W_j = q^(-L_j)`. -/
def Wj (J j : ℕ) : ℚ := (qR ^ Lj J j)⁻¹

/-- `U = sum_j W_j lambda_j`. -/
def Usum (J d : ℕ) (l : Fin (d + 1) → ℤ) : ℚ :=
  ∑ j : Fin (d + 1), Wj J j * (l j : ℚ)

/-- `V = sum_j W_j lambda_j H_(J+j)`. -/
def Vsum (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) : ℚ :=
  ∑ j : Fin (d + 1), Wj J j * (l j : ℚ) * Hj ε (J + j)

/-- `Lambda = S U - V` in `Q_2`. -/
noncomputable def Lam (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) : ℚ_[2] :=
  Ssrc ε * ((Usum J d l : ℚ) : ℚ_[2]) - ((Vsum ε J d l : ℚ) : ℚ_[2])

/-- `nu = 10(C(J+n)+C(n)) + 38(J+2n) + E_(J+n) + n epsilon_(J+n)`. -/
def nuI (ε : ℕ → Bool) (J n : ℕ) : ℕ :=
  10 * (triC (J + n) + triC n) + 38 * (J + 2 * n) + bigE ε (J + n)
    + n * bit ε (J + n)

/-- `D2 = 10 L_d`. -/
def D2I (J d : ℕ) : ℕ := 10 * Lj J d

/-- `D3 = 8C(J) + 22(J+d-n-1) + E_(J+d-n-1) + 22`. -/
def D3I (ε : ℕ → Bool) (J n d : ℕ) : ℕ :=
  8 * triC J + 22 * (J + d - n - 1) + bigE ε (J + d - n - 1) + 22

/-- The rational image map `lambda -> (27U, 35U + (2^11/3^7) V)`. -/
def imgMap (ε : ℕ → Bool) (J d : ℕ) (l : Fin (d + 1) → ℤ) : ℚ × ℚ :=
  (27 * Usum J d l, 35 * Usum J d l + cR * Vsum ε J d l)

/-- `imgMap` as a `Z`-linear map. -/
def imgLin (ε : ℕ → Bool) (J d : ℕ) : (Fin (d + 1) → ℤ) →ₗ[ℤ] ℚ × ℚ where
  toFun := imgMap ε J d
  map_add' := by
    intro a b
    simp only [imgMap, Usum, Vsum, Pi.add_apply, Int.cast_add, mul_add, add_mul,
      Finset.sum_add_distrib, Prod.mk_add_mk]
    ext <;> simp only <;> ring
  map_smul' := by
    intro m a
    simp only [imgMap, Usum, Vsum, Prod.smul_mk, RingHom.id_apply, Pi.smul_apply,
      smul_eq_mul, Int.cast_mul, zsmul_eq_mul, Finset.mul_sum, mul_add]
    rw [Prod.mk.injEq]
    refine ⟨?_, ?_⟩
    · exact Finset.sum_congr rfl fun j _ => by ring
    · rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun j _ => by ring

/-- `N` is a positive common denominator of the image of `Gamma`. -/
def IsCommonDenom (ε : ℕ → Bool) (J n d N : ℕ) : Prop :=
  0 < N ∧ ∀ l ∈ kerGamma ε J n d,
    (∃ a : ℤ, (a : ℚ) = N * (imgMap ε J d l).1) ∧
      ∃ b : ℤ, (b : ℚ) = N * (imgMap ε J d l).2

/-- The cleared integral image: the `Z`-span in `Z × Z` of
`N * imgMap lambda`, `lambda ∈ Gamma`. -/
def clearedLat (ε : ℕ → Bool) (J n d N : ℕ) : Submodule ℤ (ℤ × ℤ) :=
  Submodule.span ℤ {p | ∃ l ∈ kerGamma ε J n d,
    ((p.1 : ℚ) = N * (imgMap ε J d l).1) ∧ ((p.2 : ℚ) = N * (imgMap ε J d l).2)}

/-- `g` is the positive gcd of all entries of all vectors of `M`. -/
def IsContent (M : Submodule ℤ (ℤ × ℤ)) (g : ℕ) : Prop :=
  0 < g ∧ (∀ p ∈ M, (g : ℤ) ∣ p.1 ∧ (g : ℤ) ∣ p.2) ∧
    ∀ m : ℕ, (∀ p ∈ M, (m : ℤ) ∣ p.1 ∧ (m : ℤ) ∣ p.2) → m ∣ g

/-- The lattice `M` after dividing its content `g`. -/
def normLat (M : Submodule ℤ (ℤ × ℤ)) (g : ℕ) : Submodule ℤ (ℤ × ℤ) :=
  M.comap ((g : ℤ) • (LinearMap.id : (ℤ × ℤ) →ₗ[ℤ] ℤ × ℤ))

/-- The `Z_2`-span in `Z_2 × Z_2` of the normalized lattice. -/
noncomputable def normLat2 (M : Submodule ℤ (ℤ × ℤ)) (g : ℕ) : Submodule ℤ_[2] (ℤ_[2] × ℤ_[2]) :=
  Submodule.span ℤ_[2]
    {p | ∃ a ∈ normLat M g, p = (((a.1 : ℤ) : ℤ_[2]), ((a.2 : ℤ) : ℤ_[2]))}

/-- The statement of claim L11178. -/
def statement : Prop :=
  ∀ (ε : ℕ → Bool) (n : ℕ) (hn : 1 ≤ n) (d : ℕ) (hd : n + 1 ≤ d) (J : ℕ),
    Module.finrank ℤ (kerGamma ε J n d) = d + 1 - n ∧
    (∀ l ∈ kerGamma ε J n d,
      ‖Lam ε J d l‖ ≤ (1 / 2 : ℝ) ^ nuI ε J n ∧
      (‖Lam ε J d l‖ = (1 / 2 : ℝ) ^ nuI ε J n ↔ Odd (l ⟨n, by omega⟩))) ∧
    (∃ l ∈ kerGamma ε J n d, Odd (l ⟨n, by omega⟩)) ∧
    Module.finrank ℤ ((kerGamma ε J n d).map (imgLin ε J d)) = 2 ∧
    IsLeast {N | IsCommonDenom ε J n d N} (2 ^ D2I J d * 3 ^ D3I ε J n d) ∧
    ∃ g : ℕ, IsContent (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g ∧
      Nat.Coprime g 6 ∧
      (normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g).toAddSubgroup.index
        ≠ 0 ∧
      padicValNat 2
        (normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g).toAddSubgroup.index
        = D2I J d + 11 + nuI ε J n ∧
      padicValNat 3
        (normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g).toAddSubgroup.index
        = D3I ε J n d + 3 ∧
      (∀ p : ℤ_[2] × ℤ_[2],
        p ∈ normLat2 (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g ↔
          ‖(p.1 : ℚ_[2]) * xiSrc ε + (p.2 : ℚ_[2])‖
            ≤ (1 / 2 : ℝ) ^ (D2I J d + 11 + nuI ε J n)) ∧
      (∃ p ∈ normLat2 (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g,
        IsUnit p.1) ∧
      (∀ p ∈ normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g,
        (3 : ℤ) ^ (D3I ε J n d + 3) ∣ p.1) ∧
      (∃ p ∈ normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g,
        ¬ (3 : ℤ) ^ (D3I ε J n d + 4) ∣ p.1) ∧
      (∃ p ∈ normLat (clearedLat ε J n d (2 ^ D2I J d * 3 ^ D3I ε J n d)) g,
        ¬ (3 : ℤ) ∣ p.2)

end Collatz.L11178
