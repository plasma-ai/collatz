/-
Collatz/SpinePotential/L10836_DiagonalSourceChargeIdentities/Statement.lean
-- the statement of claim L10836 (diagonal source-charge identities).

Wiki claim: wiki/theory/spine_potential/L10836_diagonal_source_charge_identities.
Statement field: Use the original source and windows of L10835, w=v^p and sigma=7/20.
Let B_K=[2^K,2^(K+1)) intersect the positive integers,
H_sigma a(y)=sum_(R(x)=y)lambda_ell(x)(x)^sigma a(x),
e_(K,g)=H_sigma^g(w 1_BK), E_(K,g)=||e_(K,g)||_1 and V_K=E_(K,0).
For A_(K,n)=sum_(g<n)e_(K,g), H_sigma A_(K,n)=A_(K,n)-w 1_BK+e_(K,n).
Let phi=[2^(-sigma)+(3/2)^sigma]/2<1 and
delta_(K,g)=sum_(x>=2^H0)e_(K,g)(x)[lambda_ell(x)(x)^sigma-phi^ell(x)].
If some fixed H0>=1 and C bound sup_n sum_(g<n)delta_(K,g)<=C V_K
for every K, then D_K=sum_g E_(K,g)=O(2^(-3K/4)) and L529 follows.
Alternatively set c=(3/4)^sigma and Delta_(K,g)=E_(K,g+2)-c E_(K,g).
For every finite n, (1-c)sum_(g<n)E_(K,g)=E_(K,0)+E_(K,1)
-E_(K,n)-E_(K,n+1)+sum_(g<n)Delta_(K,g).
If Q_K=sum_g max(Delta_(K,g),0)<=C V_K uniformly in K, then
D_K=O(2^(-eta K)), eta=3/4-(7/20)log_2(3/2)>0, and L529 follows.
Both source-charge hypotheses remain open; all actual cycle futures are retained.

Rendering notes:

* The vocabulary of L10835 is imported from its statement module and used
  unchanged: `collatzT`, `lam t m = lambda_t(m)`, `vv m = v(m)`, `ell`, `R`
  and `tau`. With `p = 7/5` and `sigma = 7/20`, `w = v^p` is `ww m =
  vv m ^ (7/5)` and `lambda_ell(x)(x)^sigma` is `rr x`, both real powers
  (`Real.rpow`); `phi` is `phi` and `c = (3/4)^sigma` is `cc`.
* A function on the positive integers is read as a function `ℕ → ℝ`; the
  sources `B_K = [2^K, 2^(K+1))` are the finset `band K`, so `w 1_BK` is
  `seed K`, and the index `0` carries no mass. `H_sigma` is `Hop`, with
  the `ℝ`-valued `tsum` over the predecessors `x` of `y`; it is applied
  only to finitely supported functions (every `e_(K,g)` and `A_(K,n)` is
  one), where the `tsum` is the finite sum of the card.
* `e_(K,g) = H_sigma^g(w 1_BK)` is `ee K g` (the iterate `Hop^[g]`),
  `E_(K,g) = ||e_(K,g)||_1` is `EE K g`, the `tsum` of `|e_(K,g)(x)|`,
  `V_K = E_(K,0)` is `VV K` and `D_K = sum_g E_(K,g)` is `DD K`;
  `A_(K,n)` is `AA K n`. Finiteness of every `E_(K,g)` is automatic
  (finite support).
* `delta_(K,g)` is `deltaS K H0 g`, a `tsum` over the points `x >= 2^H0`
  of a finitely supported function. `Delta_(K,g)` is `Del K g`, and
  `Q_K` is `QQ K`.
* "If some fixed `H0 >= 1` and `C` bound `sup_n sum_(g<n) delta_(K,g) <=
  C V_K` for every `K`" is, for all `H0 >= 1` and `C`, the hypothesis that
  `sum_(g<n) delta_(K,g) <= C * V_K` for all `K` and `n`.
* "`D_K = O(2^(-3K/4))`" is stated uniformly in `K`: some `C'` bounds
  `D_K` by `C' 2^(-3K/4)` for every `K >= 0` (which implies the
  asymptotic form), together with the summability of `g ↦ E_(K,g)` for each
  `K`, so that `D_K` is the true sum and not a junk `tsum` value.
* "`Q_K = sum_g max(Delta_(K,g),0) <= C V_K` uniformly in `K`" is, for a
  constant `C`, the summability of `g ↦ max(Delta_(K,g), 0)` and
  `QQ K <= C * V_K` for every `K`; `eta = 3/4 - (7/20) log_2(3/2)` is
  `eta`, and "`eta > 0`" is a conjunct of the second implication.
  `D_K = O(2^(-eta K))` is read as the first one (uniform in `K`, with
  summability).
* "`phi < 1`" is a conjunct of the statement; the card's identities for
  `H_sigma A_(K,n)` and for `(1-c) sum_(g<n) E_(K,g)` hold for every `K`
  and every `n >= 0`.
* "L529 follows" is `Collatz.L529.statement`, the corpus statement of
  L529 (no positive `T`-orbit tends to infinity), as in L8973.
* The closing sentence ("Both source-charge hypotheses remain open; all
  actual cycle futures are retained") is a scope remark and has no formal
  counterpart.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Collatz.SpinePotential.L10835_CompleteDiagonalGreenConsumer.Statement
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement

namespace Collatz.L10836

open Collatz.L10835

/-- `w(m) = v(m)^p` with `p = 7/5`. -/
noncomputable def ww (m : ℕ) : ℝ :=
  vv m ^ ((7 : ℝ) / 5)

/-- `r_sigma(x) = lambda_ell(x)(x)^sigma` with `sigma = 7/20`. -/
noncomputable def rr (x : ℕ) : ℝ :=
  lam (ell x) x ^ ((7 : ℝ) / 20)

/-- `B_K = [2^K, 2^(K+1))` (a set of positive integers). -/
def band (K : ℕ) : Finset ℕ :=
  Finset.Ico (2 ^ K) (2 ^ (K + 1))

/-- `(H_sigma a)(y) = sum_(R(x)=y) r_sigma(x) a(x)`. -/
noncomputable def Hop (a : ℕ → ℝ) (y : ℕ) : ℝ :=
  ∑' x : ℕ, if R x = y then rr x * a x else 0

/-- The seed `w 1_BK`. -/
noncomputable def seed (K : ℕ) (x : ℕ) : ℝ :=
  if x ∈ band K then ww x else 0

/-- `e_(K,g) = H_sigma^g (w 1_BK)`. -/
noncomputable def ee (K g : ℕ) : ℕ → ℝ :=
  Hop^[g] (seed K)

/-- `E_(K,g) = ||e_(K,g)||_1`. -/
noncomputable def EE (K g : ℕ) : ℝ :=
  ∑' x : ℕ, |ee K g x|

/-- `V_K = E_(K,0)`. -/
noncomputable def VV (K : ℕ) : ℝ :=
  EE K 0

/-- `D_K = sum_g E_(K,g)`. -/
noncomputable def DD (K : ℕ) : ℝ :=
  ∑' g : ℕ, EE K g

/-- `A_(K,n) = sum_(g<n) e_(K,g)`. -/
noncomputable def AA (K n : ℕ) (x : ℕ) : ℝ :=
  ∑ g ∈ Finset.range n, ee K g x

/-- `phi = [2^(-sigma) + (3/2)^sigma] / 2`. -/
noncomputable def phi : ℝ :=
  ((2 : ℝ) ^ (-((7 : ℝ) / 20)) + (3 / 2 : ℝ) ^ ((7 : ℝ) / 20)) / 2

/-- `delta_(K,g) = sum_(x >= 2^H0) e_(K,g)(x) [r_sigma(x) - phi^ell(x)]`. -/
noncomputable def deltaS (K H0 g : ℕ) : ℝ :=
  ∑' x : ℕ, if 2 ^ H0 ≤ x then ee K g x * (rr x - phi ^ ell x) else 0

/-- `c = (3/4)^sigma`. -/
noncomputable def cc : ℝ :=
  (3 / 4 : ℝ) ^ ((7 : ℝ) / 20)

/-- `Delta_(K,g) = E_(K,g+2) - c E_(K,g)`. -/
noncomputable def Del (K g : ℕ) : ℝ :=
  EE K (g + 2) - cc * EE K g

/-- `Q_K = sum_g max(Delta_(K,g), 0)`. -/
noncomputable def QQ (K : ℕ) : ℝ :=
  ∑' g : ℕ, max (Del K g) 0

/-- `eta = 3/4 - (7/20) log_2 (3/2)`. -/
noncomputable def eta : ℝ :=
  (3 : ℝ) / 4 - (7 / 20) * Real.logb 2 (3 / 2)

/-- The exact finite-boundary identities and the two source-charge
consumers. -/
def statement : Prop :=
  (∀ K n : ℕ, Hop (AA K n) = fun x => AA K n x - seed K x + ee K n x) ∧
  phi < 1 ∧
  (∀ (H0 : ℕ) (C : ℝ), 1 ≤ H0 →
    (∀ K n : ℕ, ∑ g ∈ Finset.range n, deltaS K H0 g ≤ C * VV K) →
      (∃ C' : ℝ, ∀ K : ℕ, Summable (EE K) ∧
        DD K ≤ C' * (2 : ℝ) ^ (-((3 : ℝ) / 4) * K)) ∧
      Collatz.L529.statement) ∧
  (∀ K n : ℕ, (1 - cc) * ∑ g ∈ Finset.range n, EE K g =
    EE K 0 + EE K 1 - EE K n - EE K (n + 1) + ∑ g ∈ Finset.range n, Del K g) ∧
  (∀ C : ℝ, (∀ K : ℕ, Summable (fun g => max (Del K g) 0) ∧ QQ K ≤ C * VV K) →
    ((∃ C' : ℝ, ∀ K : ℕ, Summable (EE K) ∧
        DD K ≤ C' * (2 : ℝ) ^ (-eta * K)) ∧ 0 < eta) ∧
      Collatz.L529.statement)

end Collatz.L10836
