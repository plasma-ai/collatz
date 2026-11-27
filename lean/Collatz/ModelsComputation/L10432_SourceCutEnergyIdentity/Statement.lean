/-
Collatz/ModelsComputation/L10432_SourceCutEnergyIdentity/Statement.lean --
the statement of claim L10432 (source-cut energy identity).

Wiki claim: wiki/theory/models_computation/pair_trace/L10432_source_cut_energy_identity.
Statement field: Use L10429 and L10430. For a fixed integer M>=2 let mu_n^[M] be
mu_n restricted to original sources m<=M, without normalization, and
E_n^[M]=kappa^{2n} integral F_mu_n^[M] F_mu_n dt/t^3 over (0,1).
Put nu_n^[M]=J_p^2 mu_n^[M]-mu_{n+2}^[M],
L_n^[M]=kappa^{2n+4} integral F_nu_n^[M] F_mu_{n+2} dt/t^3,
g_n^[M]=kappa^{2n+4} integral F_{J^2 mu_n^[M]} F_{J^2 mu_n}dt/t^3
-kappa^4 E_n^[M], and R_n^[M]=sum_{m in M_n,m<=M}R_n(m).
Then nu_n^[M] is positive and
E_{n+2}^[M]-E_n^[M]=R_n^[M]+g_n^[M]-L_n^[M].
For every n, g_n^[M]<=(15/2)kappa^{2n+4} and
0<=L_n^[M]<=(15/2)kappa^{2n+4}.
Each m in the cut contributes the lower bound
E_n^[M]>=(9/2)h_n(m)^2-kappa^{2n}/2.

Rendering notes:

* Everything of L10429 and L10430 is imported as vocabulary: `M n`, `muWt`,
  `tn`, `kappa`, `energy`, the state data `stateOf`, `phase`, `muState`,
  the operators `Ev`, `Od`, `J`, `Jp`, `cc`, and the cumulative function
  `stateCdf` of a measure on states. The cut parameter is called `B`
  (the prose's `M`, which clashes with the set `M n`). The claim is
  asserted for every `B` with `2 ≤ B` and every `n : ℕ`; each of `E`, `L`,
  `g`, `R` carries its `B` and `n` as arguments.
* `mu_n^[M]` is `muCut n B`, the finite sum of Dirac masses
  `mu_n(m) delta_{z_n(m)}` over the sources `m ∈ M n` with `m ≤ B`, as a
  measure on states with the weights `ENNReal.ofReal (muWt n m)` (no
  normalization), so that every `F` below is `stateCdf` of a measure on
  states, as in L10430. `F_{mu_n}` is `stateCdf (muState n)` and
  `F_{mu_{n+2}}` is `stateCdf (muState (n + 2))`; the phase image of the
  latter is L10429's `mu_{n+2}`. The integrals over `(0,1)` are interval
  integrals `∫ t in 0..1`.
* `nu_n^[M]` is `nuCut n B`, the Mathlib subtraction `Jp (Jp (muCut n B)) -
  muCut (n + 2) B` of finite measures (`J_p` acts by pushforward, `J_p^2` is
  the composition `Jp ∘ Jp`, and `J^2` is `J ∘ J`). "Positive" is rendered
  as: `nuCut` is a measure and `muCut (n + 2) B + nuCut n B =
  Jp (Jp (muCut n B))`, that is `mu_{n+2}^[M] <= J_p^2 mu_n^[M]` and `nuCut`
  is the exact difference. Positive means nonnegative: `nuCut` is the zero
  measure once `B` is at least the top source of `M (n + 2)`.
* `R_n(m)` is the row of L10430's proof, rendered as `RRow n m`:
  `Gamma_n(i) = sum_v [alpha_iv U_alpha(t_iv) - beta_iv U_beta(t_iv)]` and
  `R_n(i) = Gamma_n(i) - (1 - kappa^4) E_n(i)`. A two-letter suffix `v` is
  `v : Bool × Bool` (`true` is an odd step `Od`, `false` an even step `Ev`;
  `v.1` is applied first); the actual child state of `i` for `v` is
  `childState n i v` and its phase is `t_iv`, `childPhase n i v`;
  `o(v)` is `oddLetters v`; `alpha_iv = kappa^(n+2) mu_n(i) c^o(v)/(1+c)^2`
  is `alphaW n i v` with `c = cc`, and `beta_iv = kappa^(n+2) mu_n(i)/4` is
  `betaW n i v`. `P(t,u) = (max(t,u)^(-2) - 1)/2` is `pairKer t u`, and
  `U_z(t) = sum_{(j,w)} z_jw P(t, t_jw)` is `Uf n z t` with `j` over all of
  `M n` (the second copy is complete) and `w` over the four suffixes. With
  `a_i = kappa^n mu_n(i)`, `E_n(i) = a_i sum_j a_j P(t_i, t_j)` is
  `EnRow n i`. `R_n^[M]` is `RCut n B`, the sum of `RRow n m` over `m ∈ M n`
  with `m ≤ B`.
* `g_n^[M]` is `gCut n B`, `E_n^[M]` is `ECut n B` and `L_n^[M]` is `LCut n B`
  as displayed, with `kappa^(2n+4)` and `kappa^4` literally.
* The lower bound is asserted for every `m ∈ M n` with `m ≤ B`, in terms of
  `h_n(m) = energy m n`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L10429_OrderedPairEnergy.Statement
import Collatz.ModelsComputation.L10430_QuadraticBlockTransport.Statement

namespace Collatz.L10432

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10430

/-- `mu_n^[M]`: `mu_n` restricted to the original sources `m <= B`, as a
measure on states without normalization. -/
noncomputable def muCut (n B : ℕ) : Measure (ℕ × ℕ) :=
  ∑ m ∈ (M n).filter (fun m => m ≤ B),
    ENNReal.ofReal (muWt n m) • Measure.dirac (stateOf n m)

/-- `E_n^[M] = kappa^{2n} integral F_{mu_n^[M]} F_{mu_n} dt / t^3`. -/
noncomputable def ECut (n B : ℕ) : ℝ :=
  kappa ^ (2 * n) *
    ∫ t in (0 : ℝ)..1, stateCdf (muCut n B) t * stateCdf (muState n) t / t ^ 3

/-- `nu_n^[M] = J_p^2 mu_n^[M] - mu_{n+2}^[M]`. -/
noncomputable def nuCut (n B : ℕ) : Measure (ℕ × ℕ) :=
  Jp (Jp (muCut n B)) - muCut (n + 2) B

/-- `L_n^[M] = kappa^{2n+4} integral F_{nu_n^[M]} F_{mu_{n+2}} dt / t^3`. -/
noncomputable def LCut (n B : ℕ) : ℝ :=
  kappa ^ (2 * n + 4) *
    ∫ t in (0 : ℝ)..1, stateCdf (nuCut n B) t * stateCdf (muState (n + 2)) t / t ^ 3

/-- `g_n^[M] = kappa^{2n+4} integral F_{J^2 mu_n^[M]} F_{J^2 mu_n} dt / t^3
- kappa^4 E_n^[M]`. -/
noncomputable def gCut (n B : ℕ) : ℝ :=
  kappa ^ (2 * n + 4) *
      (∫ t in (0 : ℝ)..1,
        stateCdf (J (J (muCut n B))) t * stateCdf (J (J (muState n))) t / t ^ 3) -
    kappa ^ 4 * ECut n B

/-- The step on states: `true` is the odd step `Od`, `false` the even step `Ev`. -/
def step (b : Bool) (z : ℕ × ℕ) : ℕ × ℕ :=
  if b then Od z else Ev z

/-- The actual child state of the source `i` for the two-letter suffix `v`
(`v.1` applied first). -/
def childState (n i : ℕ) (v : Bool × Bool) : ℕ × ℕ :=
  step v.2 (step v.1 (stateOf n i))

/-- The phase `t_iv` of the child state. -/
noncomputable def childPhase (n i : ℕ) (v : Bool × Bool) : ℝ :=
  phase (childState n i v)

/-- `o(v)`: the number of odd letters of the suffix `v`. -/
def oddLetters (v : Bool × Bool) : ℕ :=
  (if v.1 then 1 else 0) + (if v.2 then 1 else 0)

/-- `alpha_iv = kappa^(n+2) mu_n(i) c^o(v) / (1 + c)^2`. -/
noncomputable def alphaW (n i : ℕ) (v : Bool × Bool) : ℝ :=
  kappa ^ (n + 2) * muWt n i * cc ^ oddLetters v / (1 + cc) ^ 2

/-- `beta_iv = kappa^(n+2) mu_n(i) / 4`. -/
noncomputable def betaW (n i : ℕ) (_ : Bool × Bool) : ℝ :=
  kappa ^ (n + 2) * muWt n i / 4

/-- The pair kernel `P(t, u) = (max(t, u)^(-2) - 1) / 2`. -/
noncomputable def pairKer (t u : ℝ) : ℝ :=
  ((max t u)⁻¹ ^ 2 - 1) / 2

/-- `U_z(t) = sum_{(j,w)} z_jw P(t, t_jw)`, over all sources `j` of `M n` and
all four suffixes `w`. -/
noncomputable def Uf (n : ℕ) (z : ℕ → Bool × Bool → ℝ) (t : ℝ) : ℝ :=
  ∑ j ∈ M n, ∑ w : Bool × Bool, z j w * pairKer t (childPhase n j w)

/-- `Gamma_n(i) = sum_v [alpha_iv U_alpha(t_iv) - beta_iv U_beta(t_iv)]`. -/
noncomputable def GamRow (n i : ℕ) : ℝ :=
  ∑ v : Bool × Bool,
    (alphaW n i v * Uf n (alphaW n) (childPhase n i v) -
      betaW n i v * Uf n (betaW n) (childPhase n i v))

/-- `E_n(i) = a_i sum_j a_j P(t_i, t_j)` with `a_i = kappa^n mu_n(i)`. -/
noncomputable def EnRow (n i : ℕ) : ℝ :=
  (kappa ^ n * muWt n i) *
    ∑ j ∈ M n, (kappa ^ n * muWt n j) * pairKer (tn n i) (tn n j)

/-- `R_n(i) = Gamma_n(i) - (1 - kappa^4) E_n(i)`. -/
noncomputable def RRow (n i : ℕ) : ℝ :=
  GamRow n i - (1 - kappa ^ 4) * EnRow n i

/-- `R_n^[M] = sum_{m in M_n, m <= M} R_n(m)`. -/
noncomputable def RCut (n B : ℕ) : ℝ :=
  ∑ m ∈ (M n).filter (fun m => m ≤ B), RRow n m

/-- The full claim: for every cut `B >= 2` and every `n`, `nu` is the exact
positive difference, the exact quadratic recurrence, the bounds on `g` and
`L`, and the diagonal lower bound for every source of the cut. -/
def statement : Prop :=
  ∀ B : ℕ, 2 ≤ B → ∀ n : ℕ,
    muCut (n + 2) B + nuCut n B = Jp (Jp (muCut n B)) ∧
    ECut (n + 2) B - ECut n B = RCut n B + gCut n B - LCut n B ∧
    gCut n B ≤ 15 / 2 * kappa ^ (2 * n + 4) ∧
    0 ≤ LCut n B ∧ LCut n B ≤ 15 / 2 * kappa ^ (2 * n + 4) ∧
    ∀ m ∈ M n, m ≤ B → 9 / 2 * energy m n ^ 2 - kappa ^ (2 * n) / 2 ≤ ECut n B

end Collatz.L10432
