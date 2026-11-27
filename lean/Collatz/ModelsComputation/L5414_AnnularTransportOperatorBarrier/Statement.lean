/-
Collatz/ModelsComputation/L5414_AnnularTransportOperatorBarrier/Statement.lean --
the statement of claim L5414 (the annular transport needs its actual input).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier.
Statement field: Use w_A and ell_(2A) from L5413. Let I_A={b<A/2:w_A(b)>0,
ell_(2A)(b)>=2A}, and let P_A send a real vector z on I_A to the upper-exit
vector (P_A z)(a)=sum_(b in I_A, ell_(2A)(b)=a) z(b). Put G(A)=||P_A||_(2 to
2)^2, theta=41/64, sigma=log_3 2 and nu=theta(1-sigma). There are c>0 and
dyadic heights A_t tending to infinity such that max(G(A_t),G(2A_t))>=c
A_t^nu/log A_t. Consequently G(A)<=C A^delta eventually at all dyadic heights
is false for every delta<nu and finite C. In particular no such
arbitrary-input bound can supply the energy-loss exponent delta<41/32-log_3 4
required by the annular estimate.

Rendering notes:

* `w_A` is `Collatz.L5413.w A` and `ell_(2A)` is read off `Collatz.L5413.piA A`:
  for `b < A/2 < 2A` the value `piA A b` is the first orbit value `>= 2A`
  of `b` (the `ell_(2A)(b)` of L5413) when the orbit reaches `2A`, and a
  negative label otherwise, so "`ell_(2A)(b) >= 2A`" is `2 * A <= piA A b`
  in `ℤ` and "`ell_(2A)(b) = a`" is `piA A b = a`. "Dyadic" is `IsDyadic`
  of L5405.
* `I_A` is the finset `IA A` of `b ∈ Finset.range (A / 2)` (`b < A/2`; the
  natural-number division is exact for dyadic `A >= 4`) with `0 < w A b`
  and `2 * A <= piA A b`.
* The vectors `z` on `I_A` are the elements of the Euclidean space
  `EuclideanSpace ℝ (IA A)`. The upper exits form the finset `EA A`, the
  image of `IA A` under `b ↦ (piA A b).toNat` (the natural numbers `a` that
  occur as `ell_(2A)(b) >= 2A`), and the upper-exit vectors are the
  elements of `EuclideanSpace ℝ (EA A)`. `P_A` is `PA A`, the linear map
  with `(P_A z)(a) = sum_(b in I_A, piA A b = a) z(b)`; coordinates of
  `a` outside `EA A` vanish, so they are omitted.
* `||P_A||_(2 to 2)` is the operator norm of `PA A` as a continuous linear
  map between the two Euclidean spaces (`LinearMap.toContinuousLinearMap`,
  automatic in finite dimension), and `G A` is its square; `G A = 0` when
  `IA A` is empty.
* `theta = 41/64` is written as the literal `(41 : ℝ) / 64`, `sigma` is
  `Real.logb 3 2` and `nu` is `nu`, the real number `theta * (1 - sigma)`.
  `A^nu`, `A^delta` are real powers of `(A : ℝ)` and `log A` is the natural
  logarithm (a different base changes only `c`).
* "There are `c > 0` and dyadic heights `A_t` tending to infinity" is the
  existence of a real `c > 0` and a sequence `At : ℕ → ℕ` of dyadic
  numbers with `At t → ∞`, and the displayed lower bound holds for every
  index `t` (a sequence satisfying it for large `t` is reindexed). `G(2A_t)`
  is `G (2 * At t)`.
* "`G(A) <= C A^delta` eventually at all dyadic heights" is
  `∃ A0, ∀ A, IsDyadic A → A0 ≤ A → G A ≤ C * A ^ delta`; its negation is
  asserted for every real `delta < nu` and every real `C`. The last part
  is the same negation for every real `delta < 41/32 - log_3 4`,
  `Real.logb 3 4` (the energy-loss exponents `delta` of the annular
  estimate, which are all below `nu`).
* The statement is the conjunction of the three parts: the existence of
  `c` and the heights, the failure for `delta < nu`, and the failure for
  `delta < 41/32 - log_3 4`.
-/
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Statement

namespace Collatz.L5414

open Collatz Collatz.L5405 Collatz.L5413 Filter

open Classical in
/-- `I_A = {b < A/2 : w_A(b) > 0, ell_(2A)(b) >= 2A}`. -/
noncomputable def IA (A : ℕ) : Finset ℕ :=
  (Finset.range (A / 2)).filter (fun b => 0 < w A b ∧ (2 * A : ℤ) ≤ piA A b)

open Classical in
/-- The upper exits `ell_(2A)(b)`, `b ∈ I_A`. -/
noncomputable def EA (A : ℕ) : Finset ℕ :=
  (IA A).image (fun b => (piA A b).toNat)

open Classical in
/-- `P_A`: the upper-exit vector `(P_A z)(a) = ∑_{b ∈ I_A, ell_(2A)(b) = a} z(b)`. -/
noncomputable def PA (A : ℕ) : EuclideanSpace ℝ (IA A) →ₗ[ℝ] EuclideanSpace ℝ (EA A) where
  toFun z := WithLp.toLp 2 (fun a : EA A =>
    ∑ b : IA A, if piA A b = ((a : ℕ) : ℤ) then z b else 0)
  map_add' z z' := by
    ext a
    simp [← Finset.sum_add_distrib, ite_add_ite]
  map_smul' c z := by
    ext a
    simp [Finset.mul_sum]

/-- `G(A) = ||P_A||_(2 to 2)^2`. -/
noncomputable def G (A : ℕ) : ℝ :=
  ‖LinearMap.toContinuousLinearMap (PA A)‖ ^ 2

/-- `nu = theta (1 - sigma)` with `theta = 41/64`, `sigma = log_3 2`. -/
noncomputable def nu : ℝ :=
  ((41 : ℝ) / 64) * (1 - Real.logb 3 2)

/-- The full claim: the lower bound at dyadic heights `A_t`, and the
failure of every eventual power bound `G(A) <= C A^delta` with
`delta < nu`, in particular with `delta < 41/32 - log_3 4`. -/
def statement : Prop :=
  (∃ c : ℝ, 0 < c ∧ ∃ At : ℕ → ℕ, (∀ t, IsDyadic (At t)) ∧
    Tendsto At atTop atTop ∧
    ∀ t, c * (At t : ℝ) ^ nu / Real.log (At t) ≤ max (G (At t)) (G (2 * At t))) ∧
  (∀ δ : ℝ, δ < nu → ∀ C : ℝ,
    ¬ ∃ A0 : ℕ, ∀ A : ℕ, IsDyadic A → A0 ≤ A → G A ≤ C * (A : ℝ) ^ δ) ∧
  (∀ δ : ℝ, δ < 41 / 32 - Real.logb 3 4 → ∀ C : ℝ,
    ¬ ∃ A0 : ℕ, ∀ A : ℕ, IsDyadic A → A0 ≤ A → G A ≤ C * (A : ℝ) ^ δ)

end Collatz.L5414
