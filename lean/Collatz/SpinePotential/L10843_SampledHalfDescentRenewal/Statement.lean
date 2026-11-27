/-
Collatz/SpinePotential/L10843_SampledHalfDescentRenewal/Statement.lean
-- the statement of claim L10843 (sampled half-descent renewal).

Wiki claim: wiki/theory/spine_potential/L10843_sampled_half_descent_renewal.
Statement field: Use the positive shortcut T, lambda_t(m)=3^o_t(m)/2^t,
sigma=7/20, w(m)=2^((7/5)v3(m+1))/(m+1)^(7/4),
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and sample times tau_g.
Let gamma(z)=min{g>=1:R^g(z)<=z/2}, allowing infinity,
A(z)=sum_(g<gamma(z))lambda_tau_g(z)^sigma, and L(z)=R^gamma(z)(z)
when gamma is finite. Along the finite chain z_0=m,z_(i+1)=L(z_i),
let Pi_i(m) be the cumulative ordinary lambda from m to z_i and put
b_K(z)=sum_(m in B_K,z_i(m)=z)w(m)Pi_i(m)^sigma, b=sum_K b_K,
where B_K=[2^K,2^(K+1)) intersect positive integers and V_K=sum_(B_K)w.
Then D=sum_m w(m)sum_g lambda_tau_g(m)^sigma=sum_z b(z)A(z)
as nonnegative extended sums, with every terminal head retained.
Moreover b_K(B_H)=0 for H>K, b_K(B_K)=V_K,
b_K(B_H)<=2^(sigma(H+1-K))V_K for H<K, and b(B_H)=O(2^(-3H/4)).
Thus sum_z b(z)(z+1)^kappa is finite for every kappa<3/4,
and sum_z b(z)sum_(0<=g<min(3,gamma(z)))lambda_tau_g(z)^sigma is finite.

Rendering notes:

* The vocabulary of L10835 is imported from its statement module and used
  unchanged: `collatzT` (the shortcut `T`), `lam t m = lambda_t(m)`
  (`3^o_t(m)/2^t` in ℝ), `ell`, `R` and `tau`. `sigma = 7/20` is `sigma`
  and `w` is `ww m`, with real powers (`Real.rpow`); `v3(m+1)` is the
  3-adic valuation `padicValNat 3 (m+1)`, as in L10835.
* `B_K` is the finset `band K`, `V_K` is `VV K`.
* "`R^g(z) <= z/2`" is `2 * R^[g] z <= z` in ℕ (equivalent over ℝ); `IsHalf z g`
  adds `1 <= g`. `gamma z : ℕ∞` is the infimum (`sInf`) of the indices
  satisfying it, so it is `⊤` exactly when there is none. `L z = R^[gamma z] z`
  uses `ENat.toNat`, which is meaningful only when `gamma z` is finite.
* `A z` is the sum in `ℝ≥0∞` of the terms `lam (tau z g) z ^ sigma` over the
  `g` with `(g : ℕ∞) < gamma z` (all `g` when `gamma z = ⊤`, so a terminal
  head with no exit contributes its whole, possibly infinite, sum).
* The finite chain from `m` is `chain m i : Option (ℕ × ℕ)`: `some (z_i, t_i)`
  while `z_i` is defined, where `t_i` is the cumulative ordinary time, i.e.
  `z_i = T^(t_i)(m)` (`step` sends `(z, t)` to `(L z, t + tau z gamma(z))`
  and is `none` when `gamma z = ⊤`, ending the chain). `Pi_i(m)`, the
  cumulative ordinary lambda from `m` to `z_i`, is `lam t_i m`.
* `b_K(z)` is `bK K z`, the `ℝ≥0∞` double sum over `m` and over the index `i`
  with `m ∈ B_K` and `z_i(m) = z` of `w(m) * Pi_i(m)^sigma` (`bTerm`); the
  chain is strictly decreasing, so at most one index `i` contributes for
  each `m`. `b z = ∑' K, bK K z`. `b_K(B_H)` is `bKB K H`, `b(B_H)` is `bB H`
  (finite sums over `z ∈ band H`). All sums over `z` range over `ℕ`; the
  index `z = 0` carries no mass.
* `D` is the `ℝ≥0∞` sum over the positive integers `m` of `w(m)` times the
  `ℝ≥0∞` sum over `g` of `lam (tau m g) m ^ sigma`.
* "`b(B_H) = O(2^(-3H/4))`" is stated uniformly: some real `C` bounds
  `b(B_H)` by `C * 2^(-3H/4)` for every `H`. "`sum_z b(z)(z+1)^kappa` is
  finite for every `kappa < 3/4`" is `≠ ⊤` for every real `kappa < 3/4`
  (real power `(z+1)^kappa`). The last sum is over `g < 3` with `g < gamma z`.
* The remark "no pointwise domination `b <= C w` is used" and the
  discussion after the proof are scope remarks with no formal counterpart.
-/
import Collatz.SpinePotential.L10835_CompleteDiagonalGreenConsumer.Statement
import Mathlib.Data.ENat.Lattice
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Instances.ENNReal.Lemmas

namespace Collatz.L10843

open Collatz.L10835
open scoped ENNReal

/-- `sigma = 7/20`. -/
noncomputable def sigma : ℝ :=
  (7 : ℝ) / 20

/-- `w(m) = 2^((7/5) v3(m+1)) / (m+1)^(7/4)`. -/
noncomputable def ww (m : ℕ) : ℝ :=
  (2 : ℝ) ^ ((7 / 5 : ℝ) * padicValNat 3 (m + 1)) / ((m : ℝ) + 1) ^ ((7 : ℝ) / 4)

/-- `B_K = [2^K, 2^(K+1))` (a set of positive integers). -/
def band (K : ℕ) : Finset ℕ :=
  Finset.Ico (2 ^ K) (2 ^ (K + 1))

/-- `V_K = sum_(B_K) w`. -/
noncomputable def VV (K : ℕ) : ℝ :=
  ∑ m ∈ band K, ww m

/-- `g` is a sampled half descent of `z`: `g >= 1` and `R^g(z) <= z/2`. -/
def IsHalf (z g : ℕ) : Prop :=
  1 ≤ g ∧ 2 * R^[g] z ≤ z

/-- `gamma(z) = min{g >= 1 : R^g(z) <= z/2}`, `⊤` if there is none. -/
noncomputable def gamma (z : ℕ) : ℕ∞ :=
  sInf {n : ℕ∞ | ∃ g : ℕ, IsHalf z g ∧ (g : ℕ∞) = n}

/-- `A(z) = sum_(g < gamma(z)) lambda_tau_g(z)^sigma`. -/
noncomputable def A (z : ℕ) : ℝ≥0∞ :=
  ∑' g : ℕ, if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0

/-- `L(z) = R^gamma(z)(z)`, meaningful when `gamma z` is finite. -/
noncomputable def L (z : ℕ) : ℕ :=
  R^[(gamma z).toNat] z

/-- One link of the chain: the state `(z, t)` (the value `z = T^t(m)` at
cumulative time `t`) goes to `(L z, t + tau_gamma(z)(z))`; the chain ends
when `gamma z = ⊤`. -/
noncomputable def step (s : ℕ × ℕ) : Option (ℕ × ℕ) :=
  if gamma s.1 = ⊤ then none else some (L s.1, s.2 + tau s.1 (gamma s.1).toNat)

/-- The chain `z_0 = m, z_(i+1) = L(z_i)` with cumulative times `t_i`. -/
noncomputable def chain (m : ℕ) : ℕ → Option (ℕ × ℕ)
  | 0 => some (m, 0)
  | i + 1 => (chain m i).bind step

/-- The contribution of the index `i` of the chain of `m` to `b_K(z)`:
`w(m) Pi_i(m)^sigma` when `m ∈ B_K` and `z_i(m) = z`. -/
noncomputable def bTerm (K z m i : ℕ) : ℝ≥0∞ :=
  match chain m i with
  | some (z', t) =>
    if m ∈ band K ∧ z' = z then ENNReal.ofReal (ww m * lam t m ^ sigma) else 0
  | none => 0

/-- `b_K(z)`. -/
noncomputable def bK (K z : ℕ) : ℝ≥0∞ :=
  ∑' m : ℕ, ∑' i : ℕ, bTerm K z m i

/-- `b(z) = sum_K b_K(z)`. -/
noncomputable def b (z : ℕ) : ℝ≥0∞ :=
  ∑' K : ℕ, bK K z

/-- `b_K(B_H)`. -/
noncomputable def bKB (K H : ℕ) : ℝ≥0∞ :=
  ∑ z ∈ band H, bK K z

/-- `b(B_H)`. -/
noncomputable def bB (H : ℕ) : ℝ≥0∞ :=
  ∑ z ∈ band H, b z

/-- `D = sum_m w(m) sum_g lambda_tau_g(m)^sigma` over the positive
integers `m`. -/
noncomputable def D : ℝ≥0∞ :=
  ∑' m : ℕ, if 1 ≤ m then
    ENNReal.ofReal (ww m) * ∑' g : ℕ, ENNReal.ofReal (lam (tau m g) m ^ sigma) else 0

/-- The exact renewal identity, the band payments of the incoming mass
`b`, its decay, and the finiteness of its moments and of the first three
paid sampled ages. -/
def statement : Prop :=
  D = ∑' z : ℕ, b z * A z ∧
  (∀ K H : ℕ, K < H → bKB K H = 0) ∧
  (∀ K : ℕ, bKB K K = ENNReal.ofReal (VV K)) ∧
  (∀ K H : ℕ, H < K →
    bKB K H ≤ ENNReal.ofReal ((2 : ℝ) ^ (sigma * ((H : ℝ) + 1 - K)) * VV K)) ∧
  (∃ C : ℝ, ∀ H : ℕ, bB H ≤ ENNReal.ofReal (C * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H))) ∧
  (∀ κ : ℝ, κ < 3 / 4 →
    ∑' z : ℕ, b z * ENNReal.ofReal (((z : ℝ) + 1) ^ κ) ≠ ⊤) ∧
  ∑' z : ℕ, b z * ∑ g ∈ Finset.range 3,
    (if (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0) ≠ ⊤

end Collatz.L10843
