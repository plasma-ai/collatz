/-
Collatz/SpinePotential/L10844_KilledHeadChargeIdentities/Statement.lean
-- the statement of claim L10844 (killed head charge identities).

Wiki claim: wiki/theory/spine_potential/L10844_killed_head_charge_identities.
Statement field: Use b, gamma, R, sigma and D from L10843. Put r(x)=lambda_ell(x)(x)^sigma,
f_0(z,x)=b(z)1_(x=z), Kf(z,y)=1_(y>z/2)sum_(R(x)=y)r(x)f(z,x),
f_g=K^g f_0, F_N=sum_(g<N)f_g, and U_(H,g)=sum_(z in B_H,x)f_g(z,x).
Then KF_N=F_N-f_0+f_N. For 0<rho<1 and Delta_(H,g)=U_(H,g+1)-rho U_(H,g),
(1-rho)sum_(g<N)U_(H,g)=U_(H,0)-U_(H,N)+sum_(g<N)Delta_(H,g).
Writing C_R(x)=R(x)/(lambda_ell(x)(x)x)>=1, one also has
sum_(g<N,z,x)f_g(z,x)x^(-sigma)[1-C_R(x)^(-sigma)1_(R(x)>z/2)]
=sum_z b(z)z^(-sigma)-sum_(z,x)f_N(z,x)x^(-sigma).
For every fixed rho in (0,1), sum_(H,g)max(Delta_(H,g),0)<infinity
if and only if D<infinity. This identity supplies no bound on that budget.

Rendering notes:

* The vocabulary of L10843 (and, through it, L10835) is imported and
  used unchanged: `b` (`ℝ≥0∞`-valued), `gamma`, `R`, `ell`, `lam`,
  `sigma`, `band` (`B_H`) and `D`. `r(x)` is `rr x` (a real, with the
  real power), `C_R(x)` is `CR x` in ℝ (a division by zero is `0`, which
  only matters at `x = 0`).
* The functions `f(z,x)` are `ℕ → ℕ → ℝ≥0∞` (`z`, `x` range over all of
  ℕ). `1_(y>z/2)` is `z < 2 * y` in ℕ (equivalent over ℝ). `Kop f z y`
  is the `ℝ≥0∞` sum over `x` of the terms with `R x = y`, `f_g` is
  `Kop^[g] f0` (`fg g`), `F_N` is `FF N` and `U_(H,g)` is `UU H g`
  (`ℝ≥0∞`, the sum over `z ∈ band H` and all `x`).
* "`KF_N = F_N - f_0 + f_N`" holds pointwise at every `(z, x)` for every
  `N`. Truncated subtraction in `ℝ≥0∞` would misread it (at `N = 0`), so
  it is stated for the real values `toReal`, together with the finiteness
  of every value involved, which makes the signed expression meaningful.
* The signed-defect identity is stated in ℝ for the (finite, stated)
  values `(UU H g).toReal`; `Delta rho H g` is `U_(H,g+1) - rho U_(H,g)`
  in ℝ. It is stated for every `0 < rho < 1`, `H` and `N`.
* The charge identity: `C_R(x) >= 1` is stated for every positive `x`.
  `charge N` is the `ℝ≥0∞` sum over `z`, `g < N` and `x` of
  `f_g(z,x) x^(-sigma) [1 - C_R(x)^(-sigma) 1_(R(x)>z/2)]` (a real
  factor under `ENNReal.ofReal`, nonnegative by `C_R >= 1`); `initMass`
  is `sum_z b(z) z^(-sigma)` and `termMass N` is
  `sum_(z,x) f_N(z,x) x^(-sigma)`, with real powers. The identity is
  stated as `toReal (charge N) = toReal initMass - toReal (termMass N)`
  together with the finiteness of the three sums, so that no infinite
  quantity is subtracted.
* "`sum_(H,g) max(Delta_(H,g), 0) < infinity`" is `≠ ⊤` of the
  `ℝ≥0∞` sum over pairs `(H, g)` of `ofReal (max (Delta rho H g) 0)`,
  and "`D < infinity`" is `D ≠ ⊤`; the equivalence is for every
  `0 < rho < 1`.
* "This identity supplies no bound on that budget" is a scope remark
  with no formal counterpart.
-/
import Collatz.SpinePotential.L10843_SampledHalfDescentRenewal.Statement
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Instances.ENNReal.Lemmas

namespace Collatz.L10844

open Collatz.L10835
open Collatz.L10843
open scoped ENNReal

/-- `r(x) = lambda_ell(x)(x)^sigma`. -/
noncomputable def rr (x : ℕ) : ℝ :=
  lam (ell x) x ^ sigma

/-- `C_R(x) = R(x) / (lambda_ell(x)(x) x)`. -/
noncomputable def CR (x : ℕ) : ℝ :=
  (R x : ℝ) / (lam (ell x) x * x)

/-- `f_0(z,x) = b(z) 1_(x=z)`. -/
noncomputable def f0 (z x : ℕ) : ℝ≥0∞ :=
  if x = z then b z else 0

/-- `Kf(z,y) = 1_(y>z/2) sum_(R(x)=y) r(x) f(z,x)`. -/
noncomputable def Kop (f : ℕ → ℕ → ℝ≥0∞) (z y : ℕ) : ℝ≥0∞ :=
  if z < 2 * y then ∑' x : ℕ, if R x = y then ENNReal.ofReal (rr x) * f z x else 0 else 0

/-- `f_g = K^g f_0`. -/
noncomputable def fg (g : ℕ) : ℕ → ℕ → ℝ≥0∞ :=
  Kop^[g] f0

/-- `F_N = sum_(g<N) f_g`. -/
noncomputable def FF (N z x : ℕ) : ℝ≥0∞ :=
  ∑ g ∈ Finset.range N, fg g z x

/-- `U_(H,g) = sum_(z in B_H, x) f_g(z,x)`. -/
noncomputable def UU (H g : ℕ) : ℝ≥0∞ :=
  ∑ z ∈ band H, ∑' x : ℕ, fg g z x

/-- `Delta_(H,g) = U_(H,g+1) - rho U_(H,g)`. -/
noncomputable def Delta (ρ : ℝ) (H g : ℕ) : ℝ :=
  (UU H (g + 1)).toReal - ρ * (UU H g).toReal

/-- The charge `sum_(g<N,z,x) f_g(z,x) x^(-sigma) [1 - C_R(x)^(-sigma) 1_(R(x)>z/2)]`. -/
noncomputable def charge (N : ℕ) : ℝ≥0∞ :=
  ∑' z : ℕ, ∑ g ∈ Finset.range N, ∑' x : ℕ,
    fg g z x * ENNReal.ofReal (((x : ℝ) ^ (-sigma)) *
      (1 - CR x ^ (-sigma) * (if z < 2 * R x then 1 else 0)))

/-- The initial mass `sum_z b(z) z^(-sigma)`. -/
noncomputable def initMass : ℝ≥0∞ :=
  ∑' z : ℕ, b z * ENNReal.ofReal ((z : ℝ) ^ (-sigma))

/-- The terminal mass `sum_(z,x) f_N(z,x) x^(-sigma)`. -/
noncomputable def termMass (N : ℕ) : ℝ≥0∞ :=
  ∑' z : ℕ, ∑' x : ℕ, fg N z x * ENNReal.ofReal ((x : ℝ) ^ (-sigma))

/-- The exact guarded-transfer identity for finite sums, the signed-defect
telescope, the carry-charge identity, and the equivalence of the finiteness
of the positive defects with that of `D`. -/
def statement : Prop :=
  (∀ N z x : ℕ,
    FF N z x ≠ ⊤ ∧ fg N z x ≠ ⊤ ∧ Kop (FF N) z x ≠ ⊤ ∧ f0 z x ≠ ⊤ ∧
    (Kop (FF N) z x).toReal =
      (FF N z x).toReal - (f0 z x).toReal + (fg N z x).toReal) ∧
  (∀ H g : ℕ, UU H g ≠ ⊤) ∧
  (∀ ρ : ℝ, 0 < ρ → ρ < 1 → ∀ H N : ℕ,
    (1 - ρ) * ∑ g ∈ Finset.range N, (UU H g).toReal =
      (UU H 0).toReal - (UU H N).toReal + ∑ g ∈ Finset.range N, Delta ρ H g) ∧
  (∀ x : ℕ, 1 ≤ x → 1 ≤ CR x) ∧
  (∀ N : ℕ, initMass ≠ ⊤ ∧ termMass N ≠ ⊤ ∧ charge N ≠ ⊤ ∧
    (charge N).toReal = initMass.toReal - (termMass N).toReal) ∧
  (∀ ρ : ℝ, 0 < ρ → ρ < 1 →
    ((∑' p : ℕ × ℕ, ENNReal.ofReal (max (Delta ρ p.1 p.2) 0) ≠ ⊤) ↔ D ≠ ⊤))

end Collatz.L10844
