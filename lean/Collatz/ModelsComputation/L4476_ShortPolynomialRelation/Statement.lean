/-
Collatz/ModelsComputation/L4476_ShortPolynomialRelation/Statement.lean -- the
statement of claim L4476 (a short integral polynomial relation of degree at
most n squared).

Wiki claim: wiki/theory/models_computation/burst_compression/L4476_short_polynomial_relation.
Statement field: For integers n>=1, M>=2n and any binary word on [M-2n,M+n), put
u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k},
1<=i<=n, 0<=k<=2n, where C is any compatible prefix-sum sequence.
There exist R_0,...,R_{2n} in Z[Y], not all zero, satisfying A(Y)R(Y)=0,
deg(R_k)<=n^2 and every coefficient bounded in absolute value by (2n+1)^7.
They may be chosen with (R_0(8/9),...,R_{2n}(8/9)) nonzero.
If K_L is the Q-space of polynomial kernel vectors of degree at most L,
then dim K_L>= (n+1)(L+1)-D_n for L>=0, where
D_n=n*(n+1)*(n+2)/6+(n+1)*max_{integer 0<=t<=n} t*(3n/2-t).
Evaluation at any rational q has rank dim K_L-dim K_{L-1}, with K_{-1}=0.

Rendering notes:

* The binary word is `ε : ℕ → Bool` (`true` is the bit 1), of which only the
  window `[M-2n, M+n)` matters. A "compatible prefix-sum sequence" is
  `C : ℕ → ℤ` with `C (j+1) = C j + ε_j` for `j` in the window
  (`IsCompatible`); `C` is otherwise arbitrary, so `C_{M+h} - C_M` is the
  signed count of bits between `M` and `M+h`.
* `u_h` is `shiftExp M C h`, an integer: `h*(h-1)/2` is ℤ division, exact
  since `h*(h-1)` is even. For `-2n <= h <= n` it is nonnegative, so the
  exponent `(u_h).toNat` of `Y` in `A_ik = relMat` is the exact exponent.
  Row `i-1` of `relMat` is the paper's row `i`, so the entry at
  `(i : Fin n, k : Fin (2n+1))` is `Y^(u_(i+1-k))`. The matrix is taken over
  `R[X]` for `R = ℤ` (the integral relation) and `R = ℚ` (the kernel spaces).
* "`R_0,...,R_{2n}` in `Z[Y]`, not all zero, satisfying `A(Y)R(Y)=0`" is
  `R : Fin (2n+1) → ℤ[X]`, `R ≠ 0`, `(relMat ℤ n M C).mulVec R = 0`.
  `deg(R_k) <= n^2` is `natDegree`; the coefficient bound is stated for every
  coefficient. "They may be chosen with `(R_k(8/9))_k` nonzero" is read as the
  same `R` also satisfying that the vector of values `aeval (8/9) (R k)` in ℚ
  is nonzero; all the properties are asserted of one `R`.
* `K_L` is `kerSpace n M C L`, the ℚ-subspace of vectors `R` in `ℚ[X]^(2n+1)`
  with `A R = 0` and every `R_k` of degree at most `L`; the dimension is
  `Module.finrank ℚ`, and the part also records that `K_L` is finite
  dimensional, so the rank is the dimension. `D_n` is `Dn n`, a rational
  number (`3n/2` is rational), the maximum being over the naturals
  `0 <= t <= n`.
* "Evaluation at any rational `q`" is the ℚ-linear map `evalAt n q` from
  `ℚ[X]^(2n+1)` to `ℚ^(2n+1)` applied to `K_L`; its rank is the finrank of
  the image `(K_L).map (evalAt n q)`. `K_{-1} = 0` is read through `kerPrev`,
  which is `⊥` at `L = 0` and `K_(L-1)` otherwise; the equation is stated in
  ℤ. It is asserted for every `q` and every `L >= 0`.
-/
import Mathlib

namespace Collatz.L4476

open Polynomial

/-- `C` is a prefix-sum sequence compatible with the word `ε` on the window
`[M-2n, M+n)`. -/
def IsCompatible (n M : ℕ) (ε : ℕ → Bool) (C : ℕ → ℤ) : Prop :=
  ∀ j, M - 2 * n ≤ j → j < M + n → C (j + 1) = C j + ((ε j).toNat : ℤ)

/-- `u_h = h*(h-1)/2 + C_(M+h) - C_M`. -/
def shiftExp (M : ℕ) (C : ℕ → ℤ) (h : ℤ) : ℤ :=
  h * (h - 1) / 2 + C ((M : ℤ) + h).toNat - C M

/-- `A_ik(Y) = Y^(u_(i-k))` for `1 <= i <= n` (row `i-1`) and `0 <= k <= 2n`. -/
noncomputable def relMat (R : Type) [CommRing R] (n M : ℕ) (C : ℕ → ℤ) :
    Matrix (Fin n) (Fin (2 * n + 1)) R[X] :=
  fun i k => X ^ (shiftExp M C ((i : ℤ) + 1 - (k : ℤ))).toNat

/-- `D_n = n(n+1)(n+2)/6 + (n+1) max_(0 <= t <= n) t(3n/2 - t)`. -/
noncomputable def Dn (n : ℕ) : ℚ :=
  (n : ℚ) * (n + 1) * (n + 2) / 6 + (n + 1) *
    (Finset.range (n + 1)).sup' (Finset.nonempty_range_iff.mpr (Nat.succ_ne_zero n))
      (fun t : ℕ => (t : ℚ) * (3 * (n : ℚ) / 2 - t))

/-- `K_L`: polynomial kernel vectors of `A` of degree at most `L`, a ℚ-space. -/
noncomputable def kerSpace (n M : ℕ) (C : ℕ → ℤ) (L : ℕ) :
    Submodule ℚ (Fin (2 * n + 1) → ℚ[X]) :=
  (LinearMap.ker (Matrix.mulVecLin (relMat ℚ n M C))).restrictScalars ℚ ⊓
    ⨅ k, Submodule.comap (LinearMap.proj (R := ℚ) k) (Polynomial.degreeLE ℚ (L : WithBot ℕ))

/-- `K_(L-1)`, with `K_(-1) = 0`. -/
noncomputable def kerPrev (n M : ℕ) (C : ℕ → ℤ) : ℕ → Submodule ℚ (Fin (2 * n + 1) → ℚ[X])
  | 0 => ⊥
  | L + 1 => kerSpace n M C L

/-- Evaluation of a polynomial vector at the rational `q`. -/
noncomputable def evalAt (n : ℕ) (q : ℚ) :
    (Fin (2 * n + 1) → ℚ[X]) →ₗ[ℚ] (Fin (2 * n + 1) → ℚ) :=
  LinearMap.pi fun k => (Polynomial.leval q).comp (LinearMap.proj (R := ℚ) k)

/-- One integral relation of degree at most `n^2`, coefficients at most
`(2n+1)^7`, with nonzero evaluation at `8/9`. -/
def shortRelation (n M : ℕ) (C : ℕ → ℤ) : Prop :=
  ∃ R : Fin (2 * n + 1) → ℤ[X], R ≠ 0 ∧ (relMat ℤ n M C).mulVec R = 0 ∧
    (∀ k, (R k).natDegree ≤ n ^ 2) ∧
    (∀ k j, |(R k).coeff j| ≤ (((2 * n + 1) ^ 7 : ℕ) : ℤ)) ∧
    (fun k => Polynomial.aeval (8 / 9 : ℚ) (R k)) ≠ 0

/-- The dimension bound `dim K_L >= (n+1)(L+1) - D_n`. -/
def kernelDimBound (n M : ℕ) (C : ℕ → ℤ) : Prop :=
  ∀ L : ℕ, Module.Finite ℚ (kerSpace n M C L) ∧
    ((n : ℚ) + 1) * (L + 1) - Dn n ≤ Module.finrank ℚ (kerSpace n M C L)

/-- Evaluation at `q` has rank `dim K_L - dim K_(L-1)`. -/
def evalRank (n M : ℕ) (C : ℕ → ℤ) : Prop :=
  ∀ (q : ℚ) (L : ℕ),
    (Module.finrank ℚ ((kerSpace n M C L).map (evalAt n q)) : ℤ) =
      Module.finrank ℚ (kerSpace n M C L) - Module.finrank ℚ (kerPrev n M C L)

/-- The full claim. -/
def statement : Prop :=
  ∀ n M : ℕ, 1 ≤ n → 2 * n ≤ M → ∀ (ε : ℕ → Bool) (C : ℕ → ℤ), IsCompatible n M ε C →
    shortRelation n M C ∧ kernelDimBound n M C ∧ evalRank n M C

end Collatz.L4476
