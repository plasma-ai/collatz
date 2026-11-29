/-
Collatz/G1Tower/L12290_NativeImageJetCokernel/Statement.lean -- the
statement of claim L12290 (the complete native image as a contact-jet
cokernel).

Wiki claim: wiki/theory/g1_tower/L12290_native_image_jet_cokernel.
Statement field: Let F be an integral formal series, n>=3 and N>=n. Let U_m consist
of integral tuples (Q_0,...,Q_4) with deg Q_0<=m-1 and
deg Q_j<=m-2 for j=1,...,4. Put T_N(Q)=sum Q_j F^j mod z^N,
K_(m,N)=ker(T_N on U_m), and E_n(Q)=(3^(n-1)Q_j(2/3))_(j=0)^4.
With B=Z x (3Z)^4, the complete original image satisfies
B/E_n(K_(n,N)) is isomorphic to
T_N(U_n)/((3z-2)T_N(U_(n-1))). The rank of E_n(K_(n,N)) is
5+rank T_N(U_(n-1))-rank T_N(U_n), and equals five exactly when
T_N(U_(n-1)) has rank N. In that case, writing
b_(m,N)=[Z^N:T_N(U_m)], its determinant in Z^5 is
3^4*2^N*b_(n-1,N)/b_(n,N).
The zero-image kernel is (3z-2)K_(n-1,N), at this same N.
At n=8,N=14 the positive shortcut source x_0=109630790,
C=x_0+1, has a complete original image of relative index 75 in
{v in B: sum_j (-1)^j v_j C^j is divisible by 786432}.
Thus even the exact original-value gcd and the four ternary factors
need not specify the full image lattice. No coefficient-price or
fixed-source eventual obstruction is asserted.

Rendering notes:

* An integral formal series is `F : PowerSeries ℤ`; tuples are
  `Fin 5 → ℤ[X]` (index `j = 0, …, 4`) and `U m` is the submodule of
  tuples with `Q 0 ∈ degreeLT ℤ m` and `Q j ∈ degreeLT ℤ (m - 1)` for
  `j ≠ 0`; "deg ≤ m-1" and "deg ≤ m-2" are `degree < m` and
  `degree < m - 1` (every use has `m ≥ 2`).
* `jet F N` is `T_N`: the jet of `∑ Q_j F^j` below `z^N`, valued in
  `Fin N → ℤ`; `TU m` is `T_N(U_m)` and `K m` is `K_(m,N)`, the kernel of
  `jet F N` inside `U m`.
* `evalMap n` is `E_n`; it reads `3^(n-1) Q_j(2/3)` as the integer
  `∑_{k<n} q_k 2^k 3^(n-1-k)`, which equals `3^(n-1) Q_j(2/3)` for every
  `Q_j` of degree below `n`, in particular on all of `U_n`.
  `bTarget` is `B = ℤ × (3ℤ)^4`, as a submodule of `Fin 5 → ℤ`;
  `EK` is the complete original image `E_n(K_(n,N))`.
* The isomorphism of the first clause is an additive (equivalently
  `ℤ`-linear) equivalence of quotient groups; `(3z-2)T_N(U_(n-1))` is
  the image of `TU (n-1)` under `mulJet N`, multiplication of jets by
  `3z-2` modulo `z^N`.
* "Rank" is `Module.finrank ℤ` of the lattice; the rank clause is the
  equation in `ℤ`, and "equals five exactly when the rank of
  `T_N(U_(n-1))` is `N`" is the biconditional.
* `b_(m,N)` is the subgroup index `bIdx F N m` of `TU m` in `ℤ^N`. The
  determinant of the rank-five lattice `E_n(K_(n,N))` in `ℤ^5` is its
  covolume, the index in `ℤ^5`, read as a rational number equal to
  `3^4 2^N b_(n-1,N) / b_(n,N)` (the index of a full-rank lattice is the
  absolute value of the determinant of a basis).
* "The zero-image kernel" is `K ⊓ ker E_n` inside `U_n`; `(3z-2)K_(n-1,N)`
  is its image under `mulC`, multiplication of every component by `3z-2`.
* The shortcut orbit series of a positive source `x`: write the
  value as `2^a m` with `m` odd; the `a` even steps at odd-step number `l`,
  with `e` even steps before them, contribute `2^e + … + 2^(e+a-1) =
  2^e (2^a - 1)` to the coefficient of `z^l`; then `m ↦ (3m+1)/2` is the
  next odd step. This is `orbitSeries x`, with `a` the 2-adic valuation
  (`orbitState` tracks the value and the number `e` of even steps).
* "Relative index 75 in `M`" is `EK ≤ M` with
  `AddSubgroup.relIndex` of `EK` in `M` equal to `75`, where `M` is the
  sublattice of `B` cut out by `786432 ∣ ∑_j (-1)^j v_j C^j`.
  "Thus even the exact original-value gcd and the four ternary factors
  need not specify the full image lattice" is read as the consequence
  that the value gcd of `EK` is exactly `786432` (the values `J(v)` over
  `EK` generate `786432 ℤ`) while `EK ≠ M`; both are stated.
* The final sentence ("No coefficient-price or fixed-source eventual
  obstruction is asserted") asserts nothing and has no formal content.
-/
import Mathlib

open Polynomial

namespace Collatz.L12290

noncomputable section

/-- `U m`: tuples `(Q_0, …, Q_4)` with `deg Q_0 ≤ m-1` and `deg Q_j ≤ m-2`
for `j ≥ 1`. -/
def U (m : ℕ) : Submodule ℤ (Fin 5 → ℤ[X]) :=
  Submodule.pi Set.univ fun j => Polynomial.degreeLT ℤ (if j = 0 then m else m - 1)

/-- `T_N`: the jet below `z^N` of `∑ Q_j F^j`. -/
def jet (F : PowerSeries ℤ) (N : ℕ) : (Fin 5 → ℤ[X]) →ₗ[ℤ] (Fin N → ℤ) :=
  LinearMap.pi fun a : Fin N => ∑ j : Fin 5,
    (PowerSeries.coeff (a : ℕ)) ∘ₗ (LinearMap.mulRight ℤ (F ^ (j : ℕ))) ∘ₗ
      (Polynomial.coeToPowerSeries.algHom ℤ).toLinearMap ∘ₗ LinearMap.proj j

/-- `T_N(U_m)`. -/
def TU (F : PowerSeries ℤ) (N m : ℕ) : Submodule ℤ (Fin N → ℤ) :=
  Submodule.map (jet F N) (U m)

/-- `K_(m,N)`: the kernel of `T_N` on `U_m`. -/
def K (F : PowerSeries ℤ) (N m : ℕ) : Submodule ℤ (Fin 5 → ℤ[X]) :=
  U m ⊓ LinearMap.ker (jet F N)

/-- `E_n`: `Q ↦ (3^(n-1) Q_j(2/3))_j`, as `∑_{k<n} q_k 2^k 3^(n-1-k)`. -/
def evalMap (n : ℕ) : (Fin 5 → ℤ[X]) →ₗ[ℤ] (Fin 5 → ℤ) :=
  LinearMap.pi fun j : Fin 5 => ∑ k ∈ Finset.range n,
    ((2 : ℤ) ^ k * 3 ^ (n - 1 - k)) • (Polynomial.lcoeff ℤ k ∘ₗ LinearMap.proj j)

/-- `B = ℤ × (3ℤ)^4`. -/
def bTarget : Submodule ℤ (Fin 5 → ℤ) :=
  Submodule.pi Set.univ fun j => if j = 0 then ⊤ else Submodule.span ℤ {(3 : ℤ)}

/-- The complete original image `E_n(K_(n,N))`. -/
def EK (F : PowerSeries ℤ) (N n : ℕ) : Submodule ℤ (Fin 5 → ℤ) :=
  Submodule.map (evalMap n) (K F N n)

/-- Multiplication of jets by `3z-2` modulo `z^N`. -/
def mulJet (N : ℕ) : (Fin N → ℤ) →ₗ[ℤ] (Fin N → ℤ) :=
  LinearMap.pi fun a : Fin N =>
    (if h : 1 ≤ (a : ℕ) then (3 : ℤ) • LinearMap.proj (⟨(a : ℕ) - 1, by omega⟩ : Fin N)
      else 0) - (2 : ℤ) • LinearMap.proj a

/-- Multiplication of every component of a tuple by `3z-2`. -/
def mulC : (Fin 5 → ℤ[X]) →ₗ[ℤ] (Fin 5 → ℤ[X]) :=
  LinearMap.pi fun j : Fin 5 => (LinearMap.mulLeft ℤ ((3 : ℤ[X]) * X - 2)) ∘ₗ LinearMap.proj j

/-- `b_(m,N) = [ℤ^N : T_N(U_m)]`. -/
def bIdx (F : PowerSeries ℤ) (N m : ℕ) : ℕ :=
  (TU F N m).toAddSubgroup.index

/-- The orbit data of the shortcut map: after `l` odd steps, the current
value and the number of even steps taken so far. -/
def orbitState (x : ℕ) : ℕ → ℕ × ℕ
  | 0 => (x, 0)
  | l + 1 =>
    ((3 * ((orbitState x l).1 / 2 ^ padicValNat 2 (orbitState x l).1) + 1) / 2,
      (orbitState x l).2 + padicValNat 2 (orbitState x l).1)

/-- The literal series of the shortcut orbit of `x`: the `a` even steps
before the `l`-th odd step, the first having `e` earlier even steps,
contribute `2^e (2^a - 1)` to the coefficient of `z^l`. -/
def orbitSeries (x : ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun l =>
    (2 : ℤ) ^ (orbitState x l).2 * (2 ^ padicValNat 2 (orbitState x l).1 - 1)

/-- The linear form `v ↦ ∑_j (-1)^j v_j C^j`. -/
def valueForm (C : ℤ) : (Fin 5 → ℤ) →ₗ[ℤ] ℤ :=
  ∑ j : Fin 5, ((-C) ^ (j : ℕ)) • LinearMap.proj j

/-- The sublattice of `B` cut out by `D ∣ ∑_j (-1)^j v_j C^j`. -/
def valueLattice (C D : ℤ) : Submodule ℤ (Fin 5 → ℤ) :=
  bTarget ⊓ Submodule.comap (valueForm C) (Submodule.span ℤ {D})

/-- `B/E_n(K_(n,N)) ≅ T_N(U_n)/((3z-2)T_N(U_(n-1)))`. -/
def nativeIso (F : PowerSeries ℤ) (N n : ℕ) : Prop :=
  Nonempty ((↥bTarget ⧸ (EK F N n).submoduleOf bTarget) ≃+
    (↥(TU F N n) ⧸ (Submodule.map (mulJet N) (TU F N (n - 1))).submoduleOf (TU F N n)))

/-- The rank of `E_n(K_(n,N))` is `5 + rank T_N(U_(n-1)) - rank T_N(U_n)`,
and equals five exactly when `T_N(U_(n-1))` has rank `N`. -/
def nativeRank (F : PowerSeries ℤ) (N n : ℕ) : Prop :=
  (Module.finrank ℤ (EK F N n) : ℤ) =
      5 + Module.finrank ℤ (TU F N (n - 1)) - Module.finrank ℤ (TU F N n) ∧
    (Module.finrank ℤ (EK F N n) = 5 ↔ Module.finrank ℤ (TU F N (n - 1)) = N)

/-- When `T_N(U_(n-1))` has rank `N`, the determinant (covolume) of
`E_n(K_(n,N))` in `ℤ^5` is `3^4 2^N b_(n-1,N) / b_(n,N)`. -/
def nativeDet (F : PowerSeries ℤ) (N n : ℕ) : Prop :=
  Module.finrank ℤ (TU F N (n - 1)) = N →
    (((EK F N n).toAddSubgroup.index : ℕ) : ℚ) =
      3 ^ 4 * 2 ^ N * (bIdx F N (n - 1) : ℚ) / (bIdx F N n : ℚ)

/-- The zero-image kernel is `(3z-2) K_(n-1,N)`, at the same `N`. -/
def nativeKernel (F : PowerSeries ℤ) (N n : ℕ) : Prop :=
  K F N n ⊓ LinearMap.ker (evalMap n) = Submodule.map mulC (K F N (n - 1))

/-- The literal example at `n = 8`, `N = 14`, `x_0 = 109630790`,
`C = x_0 + 1`: the complete original image has relative index 75 in the
lattice cut out by the divisibility by `786432`; the value gcd on the
image is exactly `786432` and the image is not that lattice. -/
def literalExample : Prop :=
  EK (orbitSeries 109630790) 14 8 ≤ valueLattice 109630791 786432 ∧
    (EK (orbitSeries 109630790) 14 8).toAddSubgroup.relIndex
      (valueLattice 109630791 786432).toAddSubgroup = 75 ∧
    Submodule.map (valueForm 109630791) (EK (orbitSeries 109630790) 14 8) =
      Submodule.span ℤ {786432} ∧
    EK (orbitSeries 109630790) 14 8 ≠ valueLattice 109630791 786432

/-- The full claim. -/
def statement : Prop :=
  (∀ (F : PowerSeries ℤ) (n N : ℕ), 3 ≤ n → n ≤ N →
      nativeIso F N n ∧ nativeRank F N n ∧ nativeDet F N n ∧ nativeKernel F N n) ∧
    literalExample

end

end Collatz.L12290
