/-
Collatz/ModelsComputation/L10696_PositiveSourceDensityCompletion/Statement.lean --
the statement of claim L10696 (positive-source density completion).

Wiki claim: wiki/theory/models_computation/pair_trace/L10696_positive_source_density_completion.
Statement field: For shortcut 3x+1 let s=1/4, a=(3/2)^s, b=2^(-s), kappa=(a+b)/2,
lambda_n(j)=3^o_n(j)/2^n, theta_n(j)=T^n(j)/lambda_n(j), w_n(j)=lambda_n(j)^s.
Define A_n^(r,q)(z)=sum_(j>=1,j=r modq,theta_n(j)<=z)w_n(j) and
F_n^(r,q)(z)=sum_(j>=1,j=r modq)w_n(j)/max(z,theta_n(j))^2, for odd q and z>0.
With e=(2^(-1)r modq,q), o=(2^(-1)(3r+1) mod3q,3q),
A_(n+1)=b A_n^e(z/2)+a A_n^o(3z/2), and
F_(n+1)=(b/4)F_n^e(z/2)+(9a/4)F_n^o(3z/2).
The errors Delta=A-kappa^n z/q and G=z^2(F-2kappa^n/(qz)) obey the same
signed b,a recursion at these scales. For the root (2,3) and the born
first sources i<=M in the finite canonical law, W_n=sum_i w_n(i),
delta_n=W_n kappa^n/2^(n+1), the actual cut energy satisfies
E_n^[M]=(9/2)sum_i w_n(i)F_n(theta_n(i))-delta_n-epsilon_n,
where 0<=epsilon_n<=2delta_n. Moreover sup_z A_n(z)/z<=sup_z zF_n(z)
<=2sup_z A_n(z)/z. A finite uniform bound in either root norm implies L529;
a bound only at each fixed canonical source's actual centers, with a
source-dependent constant, also suffices for the direct orbit consumer.

Rendering notes:

* Everything of L10427, L10429 and L10432 is imported as vocabulary: the
  orbit data `orbit`, `oddCount`, `lam`, `theta` (`x_n(j)`, `o_n(j)`,
  `lambda_n(j)`, `theta_n(j)`), `wt` (`w_n(j) = lambda_n(j)^(1/4)`), `kappa`,
  the canonical sources `M n = {2, 5, ..., 3 * 2^n - 1}`, and the cut energy
  `ECut n B` (`E_n^[M]`, with the cut parameter called `B`, the prose's `M`).
  `T` is the corpus shortcut map `collatzT`. Sources `j` and residues `r` are
  natural numbers; the modulus `q` is a natural number with `q % 2 = 1` (odd,
  hence positive), `z` a real with `0 < z`, and `n : ℕ`.
* `a` is `aC = (3/2)^(1/4)` and `b` is `bC = 2^(-1/4)`, real powers. The
  identity `kappa = (a + b)/2` (the prose's definition of `kappa`) is asserted
  as the first conjunct, since `kappa` is imported from L10429.
* `A_n^(r,q)(z)` is `Asum n r q z`, and `F_n^(r,q)(z)` is `Fsum n r q z`: the
  sums over `j >= 1` with `j ≡ r (mod q)` are `tsum`s over `j : ℕ` of the term
  that is zero outside the index set (`Aterm`, `Fterm`; the congruence is
  `j % q = r % q`). "The first sum is finite and the second converges
  absolutely" (the card's proof) is asserted: both families are `Summable`
  (for the nonnegative terms this is absolute convergence), so the `tsum`s are
  the sums; a bare `tsum` is not trusted otherwise.
* "With e = (2^(-1) r mod q, q), o = (2^(-1)(3r+1) mod 3q, 3q)": the inverse
  of `2` modulo the odd `q` is `(q + 1)/2` and modulo `3q` is `(3q + 1)/2`,
  so the residues are `eRes q r = (r * ((q + 1)/2)) % q` and
  `oRes q r = ((3r + 1) * ((3q + 1)/2)) % (3q)`, as in L7778. The recursions
  are asserted for every `n`, `r`, odd `q` and `z > 0`, with the scales
  `z/2` for `e` and `3z/2` for `o`.
* `Delta = A - kappa^n z/q` is `Delta n r q z` and `G = z^2 (F - 2 kappa^n/(q z))`
  is `Gerr n r q z`; "the same signed b,a recursion at these scales" is the
  pair of identities `Delta_(n+1)^(r,q)(z) = b Delta_n^e(z/2) + a Delta_n^o(3z/2)`
  and `G_(n+1)^(r,q)(z) = b G_n^e(z/2) + a G_n^o(3z/2)`, the same coefficients
  `b`, `a` and the same scales as for `A` (both with `kappa^n` literal).
* "The root (2,3)" is `(r, q) = (2, 3)`; the unadorned `A_n`, `F_n` are
  `Asum n 2 3`, `Fsum n 2 3`. "The born first sources i <= M in the finite
  canonical law" is the index set `i ∈ M n` with `i ≤ B` (the sources of the
  cut `mu_n^[M]` of L10432); `W_n` is `Wsum n B = sum_i w_n(i)` and `delta_n`
  is `deltaN n B = W_n kappa^n / 2^(n+1)`. The identity is stated with
  `epsilon_n` as an existentially quantified real satisfying
  `0 <= epsilon_n <= 2 delta_n` (it is determined by the identity). It is
  asserted for every cut `B : ℕ`, not only `B >= 2`, and every `n`.
* The suprema are taken over `z > 0` in `ℝ≥0∞` (`ENNReal.ofReal` of the
  nonnegative quantities `A_n(z)/z` and `z F_n(z)`), so "including possibly
  infinite suprema" is covered: the two inequalities
  `sup A/z <= sup zF <= 2 sup A/z` hold in `ℝ≥0∞` at every depth `n`.
* "A finite uniform bound in either root norm implies L529" is read as two
  implications into `Collatz.L529.statement` (no positive `T`-orbit diverges):
  from `∃ C, ∀ n, ∀ z > 0, A_n(z)/z <= C` and from
  `∃ C, ∀ n, ∀ z > 0, z F_n(z) <= C`. "A bound only at each fixed canonical
  source's actual centers, with a source-dependent constant" is read, for
  both norms, as: for every canonical source `m` (`m % 3 = 2`; every `m` of
  every `M n` is of this form) there is a constant `C` with
  `A_n(theta_n(m))/theta_n(m) <= C` (respectively
  `theta_n(m) F_n(theta_n(m)) <= C`) for every `n`; these imply L529 as well.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L10427_IntegerEnergyConsumer.Statement
import Collatz.ModelsComputation.L10429_OrderedPairEnergy.Statement
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Statement
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement

namespace Collatz.L10696

open Collatz.L10427 Collatz.L10429 Collatz.L10432

/-- `a = (3/2)^s` with `s = 1/4`. -/
noncomputable def aC : ℝ :=
  (3 / 2 : ℝ) ^ ((1 : ℝ) / 4)

/-- `b = 2^(-s)` with `s = 1/4`. -/
noncomputable def bC : ℝ :=
  (2 : ℝ) ^ (-((1 : ℝ) / 4))

/-- The summand of `A_n^(r,q)(z)`: `w_n(j)` when `j >= 1`, `j ≡ r (q)` and
`theta_n(j) <= z`, else `0`. -/
noncomputable def Aterm (n r q : ℕ) (z : ℝ) (j : ℕ) : ℝ :=
  if 1 ≤ j ∧ j % q = r % q ∧ theta j n ≤ z then wt j n else 0

/-- `A_n^(r,q)(z) = sum_{j >= 1, j ≡ r (q), theta_n(j) <= z} w_n(j)`. -/
noncomputable def Asum (n r q : ℕ) (z : ℝ) : ℝ :=
  ∑' j : ℕ, Aterm n r q z j

/-- The summand of `F_n^(r,q)(z)`: `w_n(j) / max(z, theta_n(j))^2` when
`j >= 1` and `j ≡ r (q)`, else `0`. -/
noncomputable def Fterm (n r q : ℕ) (z : ℝ) (j : ℕ) : ℝ :=
  if 1 ≤ j ∧ j % q = r % q then wt j n / (max z (theta j n)) ^ 2 else 0

/-- `F_n^(r,q)(z) = sum_{j >= 1, j ≡ r (q)} w_n(j) / max(z, theta_n(j))^2`. -/
noncomputable def Fsum (n r q : ℕ) (z : ℝ) : ℝ :=
  ∑' j : ℕ, Fterm n r q z j

/-- `e(r,q) = (2^(-1) r mod q, q)`: the residue part. -/
def eRes (q r : ℕ) : ℕ :=
  (r * ((q + 1) / 2)) % q

/-- `o(r,q) = (2^(-1)(3r+1) mod 3q, 3q)`: the residue part. -/
def oRes (q r : ℕ) : ℕ :=
  ((3 * r + 1) * ((3 * q + 1) / 2)) % (3 * q)

/-- `Delta_n^(r,q)(z) = A_n^(r,q)(z) - kappa^n z / q`. -/
noncomputable def Delta (n r q : ℕ) (z : ℝ) : ℝ :=
  Asum n r q z - kappa ^ n * z / q

/-- `G_n^(r,q)(z) = z^2 (F_n^(r,q)(z) - 2 kappa^n / (q z))`. -/
noncomputable def Gerr (n r q : ℕ) (z : ℝ) : ℝ :=
  z ^ 2 * (Fsum n r q z - 2 * kappa ^ n / (q * z))

/-- `W_n = sum_i w_n(i)` over the born first sources `i ∈ M_n`, `i <= B`. -/
noncomputable def Wsum (n B : ℕ) : ℝ :=
  ∑ i ∈ (M n).filter (fun i => i ≤ B), wt i n

/-- `delta_n = W_n kappa^n / 2^(n+1)`. -/
noncomputable def deltaN (n B : ℕ) : ℝ :=
  Wsum n B * kappa ^ n / 2 ^ (n + 1)

/-- The full claim: `kappa = (a+b)/2`; for every depth, residue, odd modulus
and scale the summability, the exact recursions for `A` and `F`, and the same
recursion for the errors `Delta`, `G`; the cut-energy identity with its two
corrections; the sandwich of the root norms; and the consumers of a uniform
bound and of a bound at the actual centers. -/
def statement : Prop :=
  kappa = (aC + bC) / 2 ∧
  (∀ (n r q : ℕ) (z : ℝ), q % 2 = 1 → 0 < z →
    Summable (Aterm n r q z) ∧ Summable (Fterm n r q z) ∧
    Asum (n + 1) r q z =
      bC * Asum n (eRes q r) q (z / 2) + aC * Asum n (oRes q r) (3 * q) (3 * z / 2) ∧
    Fsum (n + 1) r q z =
      bC / 4 * Fsum n (eRes q r) q (z / 2) + 9 * aC / 4 * Fsum n (oRes q r) (3 * q) (3 * z / 2) ∧
    Delta (n + 1) r q z =
      bC * Delta n (eRes q r) q (z / 2) + aC * Delta n (oRes q r) (3 * q) (3 * z / 2) ∧
    Gerr (n + 1) r q z =
      bC * Gerr n (eRes q r) q (z / 2) + aC * Gerr n (oRes q r) (3 * q) (3 * z / 2)) ∧
  (∀ B n : ℕ, ∃ ε : ℝ,
    ECut n B =
      9 / 2 * ∑ i ∈ (M n).filter (fun i => i ≤ B), wt i n * Fsum n 2 3 (theta i n) -
        deltaN n B - ε ∧
    0 ≤ ε ∧ ε ≤ 2 * deltaN n B) ∧
  (∀ n : ℕ,
    (⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z)) ≤
        ⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (z * Fsum n 2 3 z) ∧
      (⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (z * Fsum n 2 3 z)) ≤
        2 * ⨆ z : {z : ℝ // 0 < z}, ENNReal.ofReal (Asum n 2 3 z / z)) ∧
  ((∃ C : ℝ, ∀ n : ℕ, ∀ z : ℝ, 0 < z → Asum n 2 3 z / z ≤ C) → Collatz.L529.statement) ∧
  ((∃ C : ℝ, ∀ n : ℕ, ∀ z : ℝ, 0 < z → z * Fsum n 2 3 z ≤ C) → Collatz.L529.statement) ∧
  ((∀ m : ℕ, m % 3 = 2 → ∃ C : ℝ, ∀ n : ℕ,
      Asum n 2 3 (theta m n) / theta m n ≤ C) → Collatz.L529.statement) ∧
  ((∀ m : ℕ, m % 3 = 2 → ∃ C : ℝ, ∀ n : ℕ,
      theta m n * Fsum n 2 3 (theta m n) ≤ C) → Collatz.L529.statement)

end Collatz.L10696
