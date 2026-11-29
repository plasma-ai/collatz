/-
Collatz/ModelsComputation/L5449_SpatialEscapeResolvent/Statement.lean -- the
statement of claim L5449 (an exact spatial resolvent for complete ternary
escape masks).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent.
Statement field: For T_c(n)=n/2 on even n and (3n+c)/2 on odd n, c in {-1,1}, let f_H(n) indicate eventual hitting of [H,infinity), H>=3, and let F(x)=sum_{1<=n<=x}f_H(n), Delta(x)=3 sum_{1<=n<=x,n=(3+c)/2 mod 3} f_H(n)-F(x). Set a=floor(x/2), b=floor((3x+1)/2), g(x)=x(x+1). Then F(x)=F(a)+F(b)/3+Delta(b)/3 and 3g(a)+g(b)=3g(x) for 1<=x<H. The auxiliary chain with probabilities g(a)/g(x),g(b)/(3g(x)), stopped at 1 or >=H, has expected duration <=36 log(floor((3(H-1)+1)/2)) and gives F(x)/g(x)=B+U_+-U_-, with B<=1/H and U_+/ - the complete expected sums of +/ -Delta(b)_+/(3g(x)). Hence N(R,H)<=R(R-1)/H+R(R-1)U_+(R-1,H) for 3<=R<=H. On 3x+1, cofinal U_+(R-1,R^3)=o(R^(-43/32)) on dyadic R implies boundedness.

Rendering notes:

* The statement field is copied verbatim except that the two occurrences of
  plus-slash-minus carry a space after the slash ("+/ -"), since the
  character pair slash-minus would open a nested comment here.
* `T_c` is `tern c` on `ℕ`: `n / 2` on even `n` and `(3 n + c) / 2` on odd
  `n`, computed in `ℤ` and returned to `ℕ` (the value is a natural number for
  `n ≥ 1`). `c` is an integer with `c = 1 ∨ c = -1`, and `H : ℕ` with
  `3 ≤ H`; both are quantified at the front of the first four parts. The
  indicator `f_H(n)` is `hitMask c H n`, the real `1` when `H ≤ T_c^t(n)` for
  some `t ≥ 0` (time zero allowed) and `0` otherwise. `F` is `massF`,
  `Delta` is `delta` (the congruence `n ≡ (3+c)/2 (mod 3)` is read in `ℤ`,
  where `(3+c)/2 ∈ {1, 2}`); the sums run over `1 ≤ n ≤ x`.
* `a`, `b`, `g` are `lo`, `hi`, `g`; the floors are `ℕ` division. `g` is
  real valued.
* The first part reads "for `1 ≤ x < H`" for both identities. The auxiliary
  chain on `ℕ` moves from an unstopped `x` to `lo x` with probability
  `pDown x = g(a)/g(x)` and to `hi x` with probability `qUp x = g(b)/(3 g(x))`
  and is stopped on reaching `1` or a value `≥ H`; the probabilities are
  asserted positive with sum one for `2 ≤ x < H`.
* Expectations along the chain are rendered by the first-step recursion
  `chainValue H w ψ t x`, the expectation from the start `x` of
  `∑_{s < τ ∧ t} w(X_s) + ψ(X_τ) 1[τ ≤ t]` (`τ` the stopping time); this is
  the finite-horizon expectation over the chain's path tree. The complete
  expectations are the suprema `chainLimit` over the horizon `t`
  (monotone limits for nonnegative `w`, `ψ`). The expected duration is
  `chainValue H 1 0 t x` for every horizon `t` (bounded by the stated
  constant, which gives the finite mean `E τ ≤ 36 log D` by monotone
  convergence). `B` is `Bterm` (terminal reward `F/g`, no running reward);
  `U_+`, `U_-` are `Uplus`, `Uminus`, with running rewards
  `costPlus = (Delta(b))_+/(3 g)` and `costMinus = (-Delta(b))_+/(3 g)` at the
  state `x`. Because a real supremum of an unbounded family is `0`, the
  parts also assert that the families defining `U_±` are bounded above.
  `F(x)/g(x) = B + U_+ - U_-` and `B ≤ 1/H` are asserted for `1 ≤ x < H`.
* `N(R, H)` is `climbCount c R H`, the `ncard` of the `u` with `1 ≤ u < R`
  whose `T_c` orbit reaches `[H, ∞)`; here `R : ℕ` with `3 ≤ R ≤ H`, so
  `R - 1` is the natural start `x` of the chain and `R(R-1)` is read in `ℝ`.
* Last part: `T_c` for `c = 1` is the shortcut map `3x+1`. "Dyadic `R`" is
  `R = 2^j`; the cofinal little-o in its weakest form (a subsequence): for
  every `ε > 0` there are arbitrarily large `j` with
  `U_+(2^j - 1, (2^j)^3) ≤ ε (2^j)^(-43/32)` (the real power `Real.rpow`), where
  the height is `H = R^3` for `R = 2^j`. "Boundedness" is every orbit of
  every `n ≥ 1` bounded.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Set.Card

namespace Collatz.L5449

/-- The ternary map `T_c`: `n / 2` on even `n`, `(3 n + c) / 2` on odd `n`
(computed in `ℤ`; a natural number for `n ≥ 1`). -/
def tern (c : ℤ) (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else ((3 * (n : ℤ) + c) / 2).toNat

open Classical in
/-- The eventual-hit indicator `f_H(n)`: `1` if some iterate `T_c^t(n)`, `t ≥ 0`,
reaches `[H, ∞)`, else `0`. -/
noncomputable def hitMask (c : ℤ) (H n : ℕ) : ℝ :=
  if ∃ t : ℕ, H ≤ (tern c)^[t] n then 1 else 0

/-- `F(x) = ∑_{1 ≤ n ≤ x} f_H(n)`. -/
noncomputable def massF (c : ℤ) (H x : ℕ) : ℝ :=
  ∑ n ∈ Finset.Icc 1 x, hitMask c H n

/-- `Delta(x) = 3 ∑_{1 ≤ n ≤ x, n ≡ (3+c)/2 (mod 3)} f_H(n) - F(x)`. -/
noncomputable def delta (c : ℤ) (H x : ℕ) : ℝ :=
  3 * ∑ n ∈ (Finset.Icc 1 x).filter (fun n : ℕ => (n : ℤ) % 3 = ((3 + c) / 2) % 3),
    hitMask c H n - massF c H x

/-- `a = floor(x / 2)`. -/
def lo (x : ℕ) : ℕ := x / 2

/-- `b = floor((3 x + 1) / 2)`. -/
def hi (x : ℕ) : ℕ := (3 * x + 1) / 2

/-- `g(x) = x (x + 1)`. -/
def g (x : ℕ) : ℝ := (x : ℝ) * ((x : ℝ) + 1)

/-- The chain's probability `g(a) / g(x)` of moving to `a`. -/
noncomputable def pDown (x : ℕ) : ℝ := g (lo x) / g x

/-- The chain's probability `g(b) / (3 g(x))` of moving to `b`. -/
noncomputable def qUp (x : ℕ) : ℝ := g (hi x) / (3 * g x)

/-- The expectation, from the start `x`, of `∑_{s < τ ∧ t} w(X_s) + ψ(X_τ) 1[τ ≤ t]`
for the auxiliary chain stopped at `1` or at a value `≥ H`, by the first-step
recursion. -/
noncomputable def chainValue (H : ℕ) (w ψ : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, x => if x = 1 ∨ H ≤ x then ψ x else 0
  | t + 1, x =>
      if x = 1 ∨ H ≤ x then ψ x
      else w x + pDown x * chainValue H w ψ t (lo x) + qUp x * chainValue H w ψ t (hi x)

/-- The complete expectation: the supremum over the horizon `t`. -/
noncomputable def chainLimit (H : ℕ) (w ψ : ℕ → ℝ) (x : ℕ) : ℝ :=
  ⨆ t : ℕ, chainValue H w ψ t x

/-- The running cost `(Delta(b))_+ / (3 g(x))` at the state `x`. -/
noncomputable def costPlus (c : ℤ) (H x : ℕ) : ℝ :=
  max (delta c H (hi x)) 0 / (3 * g x)

/-- The running cost `(-Delta(b))_+ / (3 g(x))` at the state `x`. -/
noncomputable def costMinus (c : ℤ) (H x : ℕ) : ℝ :=
  max (-delta c H (hi x)) 0 / (3 * g x)

/-- The boundary term `B = E_x F(X_τ) / g(X_τ)`. -/
noncomputable def Bterm (c : ℤ) (H x : ℕ) : ℝ :=
  chainLimit H (fun _ => 0) (fun y => massF c H y / g y) x

/-- The positive cost `U_+(x, H)`. -/
noncomputable def Uplus (c : ℤ) (H x : ℕ) : ℝ :=
  chainLimit H (costPlus c H) (fun _ => 0) x

/-- The negative cost `U_-(x, H)`. -/
noncomputable def Uminus (c : ℤ) (H x : ℕ) : ℝ :=
  chainLimit H (costMinus c H) (fun _ => 0) x

/-- `N(R, H)`: the number of `u` with `1 ≤ u < R` whose `T_c` orbit reaches
`[H, ∞)`. -/
noncomputable def climbCount (c : ℤ) (R H : ℕ) : ℕ :=
  {u : ℕ | 1 ≤ u ∧ u < R ∧ ∃ t : ℕ, H ≤ (tern c)^[t] u}.ncard

/-- The full claim: the exact spatial identities, the auxiliary chain's
duration bound and decomposition of `F / g`, the count bound, and the
boundedness implication for `3x + 1`. -/
def statement : Prop :=
  (∀ c : ℤ, (c = 1 ∨ c = -1) → ∀ H : ℕ, 3 ≤ H →
    (∀ x : ℕ, 1 ≤ x → x < H →
      massF c H x = massF c H (lo x) + massF c H (hi x) / 3 + delta c H (hi x) / 3 ∧
      3 * g (lo x) + g (hi x) = 3 * g x) ∧
    (∀ x : ℕ, 2 ≤ x → x < H → 0 < pDown x ∧ 0 < qUp x ∧ pDown x + qUp x = 1) ∧
    (∀ x : ℕ, 1 ≤ x → x < H →
      (∀ t : ℕ, chainValue H (fun _ => 1) (fun _ => 0) t x ≤ 36 * Real.log (hi (H - 1) : ℕ)) ∧
      BddAbove (Set.range fun t : ℕ => chainValue H (costPlus c H) (fun _ => 0) t x) ∧
      BddAbove (Set.range fun t : ℕ => chainValue H (costMinus c H) (fun _ => 0) t x) ∧
      massF c H x / g x = Bterm c H x + Uplus c H x - Uminus c H x ∧
      Bterm c H x ≤ 1 / H) ∧
    (∀ R : ℕ, 3 ≤ R → R ≤ H →
      (climbCount c R H : ℝ) ≤
        (R : ℝ) * ((R : ℝ) - 1) / H + (R : ℝ) * ((R : ℝ) - 1) * Uplus c H (R - 1))) ∧
  ((∀ ε : ℝ, 0 < ε → ∀ J : ℕ, ∃ j : ℕ, J ≤ j ∧
      Uplus 1 ((2 ^ j) ^ 3) (2 ^ j - 1) ≤ ε * ((2 : ℝ) ^ j) ^ (-(43 / 32 : ℝ))) →
    ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ t : ℕ, (tern 1)^[t] n ≤ B)

end Collatz.L5449
