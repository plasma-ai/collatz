/-
Collatz/SpinePotential/L12965_BoundedOffsetExpansion/Statement.lean -- the
statement of claim L12965 (bounded offsets and uniform coefficient
expansion).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion.
Statement field: For a finite binary path with lambda_0=1, lambda'=3lambda/2 or
lambda/2, and positive offsets t'=3t/2 or (t-1)/2 respectively,
lambda_(u+k)/lambda_u equals
(t_(u+k)+3/4)/(t_u+3/4) times the product, for u<=v<u+k,
of (t_v+3/4)/(t_v+1/2). If all these offsets are at most T, this
ratio is at least [(3/4)/(T+3/4)] [1+1/(4T+2)]^k.
For an infinite word with canonical finite even tails
t_u=lambda_u sum_(v>=u, letter 0)1/lambda_v>0, bounded t_u are
equivalent to the existence of C>0,rho>1 with
lambda_(u+k)/lambda_u>=C rho^k for all u,k>=0.

Rendering notes:

* A binary word is `w : ℕ → Bool` (`true` is the letter 1, the step
  `lambda' = 3 lambda / 2`; `false` is the letter 0, the step
  `lambda' = lambda / 2`); `lam w` is the coefficient sequence with
  `lam w 0 = 1`. A finite path of length `n` is the first `n` letters
  of `w`; letters from index `n` on are never used by the finite parts.
* The offsets `t : ℕ → ℝ` are prescribed reals, positive at every
  index `v ≤ n` and following `t' = 3t/2` after a letter 1 and
  `t' = (t-1)/2` after a letter 0 (`OffsetPath`).
* The identity is stated for all `u + k ≤ n`, with the product over
  `u ≤ v < u + k` (`Finset.Ico u (u + k)`).
* "All these offsets are at most T" is `t v ≤ T` for every
  `u ≤ v ≤ u + k`, the offsets that occur in the identity; the bound
  is then stated for every real `T`.
* The canonical even tail is `tailOffset w u`, the real `tsum` of
  `1 / lam w v` over `v ≥ u` with letter 0, times `lam w u`. The
  tails are finite and positive exactly when `0 < tailOffset w u`
  (the `tsum` of a non-summable series is `0`), so the hypothesis
  of the equivalence is `∀ u, 0 < tailOffset w u`. "Bounded t_u" is
  `∃ B, ∀ u, tailOffset w u ≤ B`.
-/
import Mathlib

namespace Collatz.L12965

/-- The coefficients `lambda_u` of a binary word: `lambda_0 = 1`,
`lambda' = 3 lambda / 2` after a letter 1 and `lambda / 2` after a
letter 0. -/
noncomputable def lam (w : ℕ → Bool) : ℕ → ℝ
  | 0 => 1
  | n + 1 => if w n then 3 / 2 * lam w n else lam w n / 2

/-- `t` is a positive offset sequence along the first `n` letters of
`w`: `t' = 3t/2` after a letter 1 and `t' = (t-1)/2` after a letter 0,
with `t_v > 0` for `v ≤ n`. -/
def OffsetPath (w : ℕ → Bool) (n : ℕ) (t : ℕ → ℝ) : Prop :=
  (∀ v < n, t (v + 1) = if w v then 3 / 2 * t v else (t v - 1) / 2) ∧
    ∀ v ≤ n, 0 < t v

/-- The canonical even tail `t_u = lambda_u sum_(v>=u, letter 0) 1/lambda_v`. -/
noncomputable def tailOffset (w : ℕ → Bool) (u : ℕ) : ℝ :=
  lam w u * ∑' v : ℕ, if u ≤ v ∧ w v = false then 1 / lam w v else 0

/-- The exact coefficient-ratio identity for a finite path. -/
def ratioIdentity : Prop :=
  ∀ (w : ℕ → Bool) (n : ℕ) (t : ℕ → ℝ), OffsetPath w n t →
    ∀ u k : ℕ, u + k ≤ n →
      lam w (u + k) / lam w u =
        (t (u + k) + 3 / 4) / (t u + 3 / 4) *
          ∏ v ∈ Finset.Ico u (u + k), (t v + 3 / 4) / (t v + 1 / 2)

/-- The forward bound under offsets at most `T`. -/
def ratioBound : Prop :=
  ∀ (w : ℕ → Bool) (n : ℕ) (t : ℕ → ℝ), OffsetPath w n t →
    ∀ (u k : ℕ), u + k ≤ n → ∀ T : ℝ, (∀ v, u ≤ v → v ≤ u + k → t v ≤ T) →
      (3 / 4) / (T + 3 / 4) * (1 + 1 / (4 * T + 2)) ^ k ≤ lam w (u + k) / lam w u

/-- The equivalence of bounded canonical tails and uniform expansion. -/
def boundedIffExpansion : Prop :=
  ∀ w : ℕ → Bool, (∀ u, 0 < tailOffset w u) →
    ((∃ B : ℝ, ∀ u, tailOffset w u ≤ B) ↔
      ∃ C ρ : ℝ, 0 < C ∧ 1 < ρ ∧ ∀ u k : ℕ, C * ρ ^ k ≤ lam w (u + k) / lam w u)

/-- The full claim: the identity, the forward bound, and the
equivalence for canonical even tails. -/
def statement : Prop :=
  ratioIdentity ∧ ratioBound ∧ boundedIffExpansion

end Collatz.L12965
