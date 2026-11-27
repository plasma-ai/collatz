/-
Collatz/G1Tower/L3184_PrimitiveQuotientWidth/Statement.lean -- the
statement of claim L3184 (primitive quotient width).

Wiki claim: wiki/theory/g1_tower/L3184_primitive_quotient_width.
Statement field: Let K_Q be a finite-dimensional rational vector space, put
K=K_Q tensor_Q R, and let K_Z be a full lattice of rational points with
K_Z tensor_Z Q=K_Q. Let pi:K -> R^2 be a rational surjection integral
on K_Z, and let D be a
norm with rational polyhedral unit ball. Fix Y in Z, put ell(a,b)=Ya+b,
and b_Y=max_{D(p)<=1}|ell(pi(p))|. For P in K_Z with ell(pi(P))!=0,
let g(P)>0 be the gcd of the two integer coordinates of pi(P). Then
sup_P 2^{v_2(ell(pi(P)))} odd(g(P))/D(P)=b_Y. For the quotient norm
h(z)=min_{pi(p)=z}D(p), every rational target z has an optimizing
rational lift. Clearing it gives P in K_Z, pi(P)=kz, D(P)/k=h(z).
With eta=1/b_Y and h_0=h(1,-Y), there are primitive nonzero-evaluation
directions whose gain is at least 1/(eta+2^{-j-1}h_0) for each j>=0.

Rendering notes:

* A rational basis of `K_Q` identifies `K_Q = ℚ^n` and `K = ℝ^n`
  (`Fin n → ℝ`); `n` is quantified, so every finite-dimensional rational
  space is covered. The rational points are the vectors with rational
  coordinates.
* `K_Z` is a `ℤ`-submodule `L` of `ℚ^n`, finitely generated and with
  `ℚ`-span all of `ℚ^n` (`K_Z ⊗ ℚ = K_Q`: a full lattice), and `lattice L`
  is its image in `ℝ^n`.
* `π` is the real-linear map `proj M` of a rational `2 × n` matrix `M` (a
  rational map: it sends rational points to rational points), assumed
  surjective onto `ℝ^2` and integral on `K_Z` (`π(P)` has integer
  coordinates for `P ∈ K_Z`).
* `D` is a norm: definite, absolutely homogeneous, subadditive
  (`IsNormFn`). Its unit ball is rational polyhedral: it is cut out by
  finitely many rational linear inequalities `|a_j · p| ≤ 1`
  (`HasRationalPolyhedralBall`); a symmetric rational polyhedron
  bounded around the origin has this form.
* `b_Y` is `widthBY`, the supremum of `|ell(π(p))|` over `D(p) ≤ 1`; the
  first conjunct asserts that this supremum is attained (the `max`).
* `v_2` of a nonzero integer is `padicValInt 2`; `odd(g)` is `oddPart g =
  g / 2 ^ v_2(g)`; `g(P)` is `Int.gcd` of the two integer coordinates,
  which are given as an integer vector `z` with `π(P) = z`. The supremum
  is `IsLUB` of the set of `gain` values over `P ∈ K_Z` with `ell(π(P)) ≠ 0`.
* `h` is `quotNorm`, the infimum of `D` on the fibre; the lift conjunct
  gives a rational point `q` of the fibre with `D(q) = h(z)`, so the
  infimum is a minimum, and a clearing `P ∈ K_Z` with `π(P) = k z`,
  `k` a positive integer, `D(P)/k = h(z)`, for every rational target
  `z ∈ ℚ^2`.
* The last conjunct states, for each `j ≥ 0`, a primitive integer direction
  `z` (`gcd = 1`) with `ell(z) ≠ 0` whose optimal rational lift cleared to
  `P ∈ K_Z` (`π(P) = k z`, `D(P)/k = h(z)`) has
  `gain(P) ≥ 1/(η + 2^{-j-1} h_0)`, with `η = 1/b_Y` and `h_0 = h(1,-Y)`.
-/
import Mathlib

namespace Collatz.L3184

/-- The pairing of a rational linear form with a real vector. -/
def dot {n : ℕ} (a : Fin n → ℚ) (p : Fin n → ℝ) : ℝ :=
  ∑ i, (a i : ℝ) * p i

/-- The real-linear map `ℝ^n → ℝ^2` of a rational matrix. -/
def proj {n : ℕ} (M : Matrix (Fin 2) (Fin n) ℚ) (p : Fin n → ℝ) : Fin 2 → ℝ :=
  fun i => dot (M i) p

/-- `D` is a norm on `ℝ^n`. -/
def IsNormFn {n : ℕ} (D : (Fin n → ℝ) → ℝ) : Prop :=
  (∀ p, D p = 0 → p = 0) ∧ (∀ (c : ℝ) p, D (c • p) = |c| * D p) ∧
    ∀ p q, D (p + q) ≤ D p + D q

/-- The unit ball of `D` is cut out by finitely many rational linear
inequalities. -/
def HasRationalPolyhedralBall {n : ℕ} (D : (Fin n → ℝ) → ℝ) : Prop :=
  ∃ m, ∃ a : Fin m → Fin n → ℚ, ∀ p, D p ≤ 1 ↔ ∀ j, |dot (a j) p| ≤ 1

/-- The lattice `K_Z` inside `ℝ^n`. -/
def lattice {n : ℕ} (L : Submodule ℤ (Fin n → ℚ)) : Set (Fin n → ℝ) :=
  {P | ∃ x ∈ L, P = fun i => (x i : ℝ)}

/-- `ell(a, b) = Y a + b`. -/
def ell (Y : ℤ) (z : Fin 2 → ℝ) : ℝ :=
  Y * z 0 + z 1

/-- `b_Y = max_{D(p) ≤ 1} |ell(π(p))|`, as a supremum. -/
noncomputable def widthBY {n : ℕ} (D : (Fin n → ℝ) → ℝ)
    (M : Matrix (Fin 2) (Fin n) ℚ) (Y : ℤ) : ℝ :=
  sSup {t | ∃ p, D p ≤ 1 ∧ t = |ell Y (proj M p)|}

/-- The quotient norm `h(z) = min_{π(p) = z} D(p)`, as an infimum. -/
noncomputable def quotNorm {n : ℕ} (D : (Fin n → ℝ) → ℝ)
    (M : Matrix (Fin 2) (Fin n) ℚ) (z : Fin 2 → ℝ) : ℝ :=
  sInf {t | ∃ p, proj M p = z ∧ t = D p}

/-- The odd part `odd(g) = g / 2^{v_2(g)}` of a natural number. -/
def oddPart (g : ℕ) : ℕ :=
  g / 2 ^ padicValNat 2 g

/-- The gain `2^{v_2(ell(π(P)))} odd(g(P)) / D(P)` of `P` whose image is
the integer vector `z`. -/
noncomputable def gain {n : ℕ} (D : (Fin n → ℝ) → ℝ) (Y : ℤ)
    (P : Fin n → ℝ) (z : Fin 2 → ℤ) : ℝ :=
  (2 : ℝ) ^ padicValInt 2 (Y * z 0 + z 1) * oddPart (Int.gcd (z 0) (z 1)) / D P

/-- Claim L3184. -/
def statement : Prop :=
  ∀ (n : ℕ) (L : Submodule ℤ (Fin n → ℚ)), L.FG →
    Submodule.span ℚ (L : Set (Fin n → ℚ)) = ⊤ →
    ∀ M : Matrix (Fin 2) (Fin n) ℚ,
      (∀ z : Fin 2 → ℝ, ∃ p, proj M p = z) →
      (∀ P ∈ lattice L, ∀ i, ∃ c : ℤ, proj M P i = c) →
      ∀ D : (Fin n → ℝ) → ℝ, IsNormFn D → HasRationalPolyhedralBall D →
        ∀ Y : ℤ,
          IsGreatest {t | ∃ p, D p ≤ 1 ∧ t = |ell Y (proj M p)|} (widthBY D M Y) ∧
          IsLUB {t | ∃ P ∈ lattice L, ∃ z : Fin 2 → ℤ,
            proj M P = (fun i => (z i : ℝ)) ∧ Y * z 0 + z 1 ≠ 0 ∧
              t = gain D Y P z} (widthBY D M Y) ∧
          (∀ z : Fin 2 → ℚ, ∃ q : Fin n → ℚ,
            proj M (fun i => (q i : ℝ)) = (fun i => (z i : ℝ)) ∧
            D (fun i => (q i : ℝ)) = quotNorm D M (fun i => (z i : ℝ)) ∧
            ∃ k : ℕ, 0 < k ∧ ∃ P ∈ lattice L,
              proj M P = (fun i => (k : ℝ) * z i) ∧
              D P / k = quotNorm D M (fun i => (z i : ℝ))) ∧
          (∀ j : ℕ, ∃ z : Fin 2 → ℤ, Int.gcd (z 0) (z 1) = 1 ∧ Y * z 0 + z 1 ≠ 0 ∧
            ∃ k : ℕ, 0 < k ∧ ∃ P ∈ lattice L,
              proj M P = (fun i => (k : ℝ) * z i) ∧
              D P / k = quotNorm D M (fun i => (z i : ℝ)) ∧
              1 / (1 / widthBY D M Y + (2 : ℝ) ^ (-(j : ℤ) - 1) *
                quotNorm D M ![1, -(Y : ℝ)]) ≤
                gain D Y P (fun i => (k : ℤ) * z i))

end Collatz.L3184
