/-
Collatz/G1Tower/L12222_PrimitiveOriginalImagePrice/Statement.lean -- the
statement of claim L12222 (primitive original-image price).

Wiki claim: wiki/theory/g1_tower/L12222_primitive_original_image_price.
Statement field: Let K be an integral coefficient lattice, J:K->Z[X]_(<=4) an
integral linear map, C>=1 an integer, and N>=0 an integer. Suppose J(v)(C) is
not identically zero. Put Lambda=J(K), Lambda^odd={P in Z[X]_(<=4):
mP in Lambda for some positive odd m}, and mu_C=min{sum_j |P_j| C^j:
P in Lambda^odd, P(C)!=0}. If g(v) is the gcd of all five coefficients
of J(v), the supremum of N+log2(odd(g(v)))-log2(sum_j |J(v)_j|C^j)
over J(v)(C)!=0 is attained and equals N-log2(mu_C).
If Lambda has full rank and e=v2([Z^5:Lambda]), then
Lambda^odd=Lambda+2^e Z^5. If every J(v)(C) is divisible by 2^N,
a strictly positive margin is impossible.

Rendering notes:

* `Z[X]_(<=4)` is the coefficient space `Fin 5 → ℤ` (`P j` is the
  coefficient of `X^j`); `P(C)` is `evalC C P` and `sum_j |P_j| C^j` is
  `normC C P`, a natural number.
* "An integral coefficient lattice K" is a free `ℤ`-module of finite rank
  in `Type` (`Module.Free ℤ K`, `Module.Finite ℤ K`); `J` is a `ℤ`-linear
  map `K →ₗ[ℤ] Fin 5 → ℤ`, and `Lambda = J(K)` is `LinearMap.range J`.
* `C` is a natural number with `1 ≤ C`, `N` a natural number; "J(v)(C) is
  not identically zero" is `∃ v, evalC C (J v) ≠ 0`.
* `Lambda^odd` is `oddSat`, with `m` a natural number and `m • P` the
  scalar multiple.
* "`mu_C = min ...`" is `mu C Lambda`, the infimum of the norm set
  `normSet C Lambda`; the minimum existing is the conjunct
  `IsLeast (normSet ..) (mu ..)`.
* `g(v)` is `coeffGcd (J v)`, the gcd of the absolute values of all five
  coefficients; `odd(g)` is `oddPart g = g / 2 ^ v2(g)`. The margin
  `N + log2 odd(g) - log2 norm` is `margin N C (J v)` in `ℝ`, and "the
  supremum over `J(v)(C) != 0` is attained and equals `N - log2 mu_C`" is
  `IsGreatest (marginSet J C N) (N - logb 2 mu)`.
* "`Lambda` has full rank" is `Module.finrank ℤ Lambda = 5`; the index
  `[Z^5 : Lambda]` is `AddSubgroup.index` of `Lambda`, `e` is its `2`-adic
  valuation `padicValNat 2`, and `Lambda + 2^e Z^5` is the set of
  `Q + 2^e • R` with `Q ∈ Lambda`, `R : Fin 5 → ℤ`.
* "Every `J(v)(C)` is divisible by `2^N`" is `(2 : ℤ) ^ N ∣ evalC C (J v)`
  for all `v`; "a strictly positive margin is impossible" is that no `v`
  with `J(v)(C) != 0` has `0 < margin N C (J v)`.
* All three parts are stated under the common hypotheses, and the full-rank
  and divisibility hypotheses only on their own parts.
-/
import Mathlib

namespace Collatz.L12222

/-- `P(C)`, the evaluation at `C` of the polynomial with coefficient
vector `P`. -/
def evalC (C : ℕ) (P : Fin 5 → ℤ) : ℤ := ∑ j, P j * (C : ℤ) ^ (j : ℕ)

/-- `sum_j |P_j| C^j`, the source-weighted norm. -/
def normC (C : ℕ) (P : Fin 5 → ℤ) : ℕ := ∑ j, (P j).natAbs * C ^ (j : ℕ)

/-- The gcd of all five coefficients. -/
def coeffGcd (P : Fin 5 → ℤ) : ℕ := Finset.univ.gcd fun j => (P j).natAbs

/-- The odd part `n / 2 ^ v2(n)`. -/
def oddPart (n : ℕ) : ℕ := n / 2 ^ padicValNat 2 n

/-- `Lambda^odd`: the vectors with a positive odd multiple in `Lambda`. -/
def oddSat (Lam : Submodule ℤ (Fin 5 → ℤ)) : Set (Fin 5 → ℤ) :=
  {P | ∃ m : ℕ, 0 < m ∧ Odd m ∧ m • P ∈ Lam}

/-- The norms of the vectors of `Lambda^odd` not vanishing at `C`. -/
def normSet (C : ℕ) (Lam : Submodule ℤ (Fin 5 → ℤ)) : Set ℕ :=
  {n | ∃ P ∈ oddSat Lam, evalC C P ≠ 0 ∧ normC C P = n}

/-- `mu_C`, the least norm. -/
noncomputable def mu (C : ℕ) (Lam : Submodule ℤ (Fin 5 → ℤ)) : ℕ :=
  sInf (normSet C Lam)

/-- The margin `N + log2 odd(g) - log2 norm` of a coefficient vector. -/
noncomputable def margin (N C : ℕ) (P : Fin 5 → ℤ) : ℝ :=
  N + Real.logb 2 (oddPart (coeffGcd P)) - Real.logb 2 (normC C P)

/-- The margins of the vectors `J(v)` not vanishing at `C`. -/
def marginSet {K : Type} [AddCommGroup K] (J : K →ₗ[ℤ] (Fin 5 → ℤ))
    (N C : ℕ) : Set ℝ :=
  {t | ∃ v, evalC C (J v) ≠ 0 ∧ t = margin N C (J v)}

/-- The claim `L12222`. -/
def statement : Prop :=
  ∀ (K : Type) [AddCommGroup K] [Module.Free ℤ K] [Module.Finite ℤ K]
    (J : K →ₗ[ℤ] (Fin 5 → ℤ)) (C : ℕ), 1 ≤ C → ∀ N : ℕ,
    (∃ v, evalC C (J v) ≠ 0) →
      (IsLeast (normSet C (LinearMap.range J)) (mu C (LinearMap.range J)) ∧
        IsGreatest (marginSet J N C)
          (N - Real.logb 2 (mu C (LinearMap.range J)))) ∧
      (Module.finrank ℤ (LinearMap.range J) = 5 →
        oddSat (LinearMap.range J) =
          {P | ∃ Q ∈ LinearMap.range J, ∃ R : Fin 5 → ℤ,
            P = Q + 2 ^ padicValNat 2
              (LinearMap.range J).toAddSubgroup.index • R}) ∧
      ((∀ v, (2 : ℤ) ^ N ∣ evalC C (J v)) →
        ∀ v, evalC C (J v) ≠ 0 → ¬ 0 < margin N C (J v))

end Collatz.L12222
