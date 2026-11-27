/-
Collatz/G1Tower/L3924_UniformCompletionComparison/Statement.lean -- the
statement of claim L3924 (uniform completion comparison).

Wiki claim: wiki/theory/g1_tower/L3924_uniform_completion_comparison.
Statement field: For shortcut T, let x_0=u,...,x_L=v be distinct positive integers,
 x_(i+1)=T(x_i), with every x_i>=M>=1. Let S be the number of
 odd inputs, P=2^L/3^S, K=8/(1-2^(-1/40)) and
 C_M=exp((K/3)*M^(-1/40)). Then u/v<=P<=C_M*u/v.
 For a divergent positive orbit from u staying at least M, its
 completion Phi(u)=lim_(t->infinity)(T^t(u)+1)/(3^s_t/2^t)
 exists and satisfies u+1<=Phi(u)<=C_M*u.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`. The path `x_0, ..., x_L` is
  `x : ℕ → ℕ` read at the indices `i ≤ L` only, in the shape of claim L6000
  (`Collatz.L6000.IsDistinctPrefix L x`): every `x i` with `i ≤ L` is
  positive, `x` is injective on `{0, ..., L}`, and `x (i + 1) = collatzT (x i)`
  for `i < L`. `u = x 0` and `v = x L`.
* `M` is a real number with `1 ≤ M` and `M ≤ x i` for every `i ≤ L` (the
  weakest reading: `M` need not be an integer). `M^(-1/40)` is a real power
  (`Real.rpow`); `K` is `Collatz.L6000.reciprocalConst`, and
  `C_M` is `completionConst M`.
* "The number of odd inputs" `S` is `oddInputs L x`: the number of `i < L`
  with `x i` odd, that is, the odd values among the inputs `x_0, ..., x_(L-1)`
  of the `L` steps. `P = 2^L/3^S` and `u/v`, `C_M * u / v` are read in `ℝ`.
* The orbit of `u` is `i ↦ collatzT^[i] u`; "divergent" is
  `Filter.Tendsto (fun t => collatzT^[t] u) atTop atTop`, "staying at least
  `M`" is `M ≤ collatzT^[t] u` for every `t`, with `1 ≤ M` real. Positivity of
  `u` follows (`1 ≤ M ≤ u`). `s_t` is `oddInputs t (fun i => collatzT^[i] u)`,
  the number of odd values among the first `t` orbit points.
* "The completion exists and satisfies ..." is: the sequence
  `completionTerm u t = (T^t(u)+1)/(3^s_t/2^t)` converges in `ℝ` to some
  `Φ` with `u + 1 ≤ Φ ≤ C_M * u`; `Φ` is then `Phi(u)`, the limit being unique.
-/
import Collatz.Core
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement

namespace Collatz.L3924

open Finset Filter

/-- "`S` the number of odd inputs": the number of `i < L` with `x i` odd. -/
def oddInputs (L : ℕ) (x : ℕ → ℕ) : ℕ :=
  ((range L).filter (fun i => x i % 2 = 1)).card

/-- `C_M = exp((K/3) * M^(-1/40))` with `K = 8/(1 - 2^(-1/40))`. -/
noncomputable def completionConst (M : ℝ) : ℝ :=
  Real.exp (L6000.reciprocalConst / 3 * M ^ (-(1 : ℝ) / 40))

/-- `(T^t(u)+1)/(3^s_t/2^t)`, with `s_t` the number of odd values among the
first `t` points of the orbit of `u`. -/
noncomputable def completionTerm (u t : ℕ) : ℝ :=
  ((collatzT^[t] u : ℕ) + 1 : ℝ) /
    ((3 : ℝ) ^ oddInputs t (fun i => collatzT^[i] u) / 2 ^ t)

/-- "`u/v <= P <= C_M * u/v`" for every distinct positive path
`x_0 = u, ..., x_L = v` of `T` with all `x_i >= M >= 1`. -/
def pathComparison : Prop :=
  ∀ L : ℕ, ∀ x : ℕ → ℕ, L6000.IsDistinctPrefix L x → ∀ M : ℝ, 1 ≤ M →
    (∀ i ≤ L, M ≤ x i) →
      (x 0 : ℝ) / x L ≤ (2 : ℝ) ^ L / 3 ^ oddInputs L x ∧
        (2 : ℝ) ^ L / 3 ^ oddInputs L x ≤ completionConst M * x 0 / x L

/-- "For a divergent positive orbit from u staying at least M, its completion
`Phi(u)` exists and satisfies `u+1 <= Phi(u) <= C_M * u`". -/
def completionComparison : Prop :=
  ∀ u : ℕ, ∀ M : ℝ, 1 ≤ M → (∀ t : ℕ, M ≤ collatzT^[t] u) →
    Tendsto (fun t => collatzT^[t] u) atTop atTop →
      ∃ Φ : ℝ, Tendsto (completionTerm u) atTop (nhds Φ) ∧
        (u : ℝ) + 1 ≤ Φ ∧ Φ ≤ completionConst M * u

/-- The full claim: the path comparison and the completion comparison. -/
def statement : Prop :=
  pathComparison ∧ completionComparison

end Collatz.L3924
