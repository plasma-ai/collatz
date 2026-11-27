/-
Collatz/G2Divergence/L4506_DepthEnvelopeH2Transfer/Statement.lean -- the
statement of claim L4506 (depth-envelope criterion for H2 transfer).

Wiki claim: wiki/theory/g2_divergence/L4506_depth_envelope_h2_transfer.
Statement field: For an actual positive shortcut Collatz orbit x_k, let d_k=v2(x_k+1)
and D_k=max_{s>=0}(3d_{k+s}-2s). The maximum exists and is finite.
With k called pd when 3d_{k+s}-2s<=3d_k for every s>=0, H2
(cofinal pd times of bounded depth) is equivalent to liminf D_k<infinity.
Consequently, for two actual positive shortcut orbits x,y, if x is H2
and d_y(k)<=d_x(k)+C for all sufficiently large k and a fixed C,
then y is H2.

Rendering notes:

* "An actual positive shortcut Collatz orbit" is the orbit
  `x_k = collatzT^[k] x₀` of the corpus shortcut map `collatzT` from a
  positive natural start `x₀`; the orbit is named by its start.
* `d_k = v2(x_k+1)` is `depth x₀ k = padicValNat 2 (x_k + 1)`
  (`x_k + 1 ≥ 1`, so the valuation is the honest one). The score
  `3d_{k+s}-2s` is `score x₀ k s`, read in ℤ.
* `D_k` is `envelope x₀ k`, the `sSup` in ℤ of the scores over all
  `s ≥ 0`. "The maximum exists and is finite" is `maxExists`: for every
  `k` the score set has a greatest element and it is `envelope x₀ k`
  (`IsGreatest`), so `D_k` is a genuine attained maximum, not a junk
  `sSup`.
* "pd" is `IsPd x₀ k`: `score x₀ k s ≤ 3 * d_k` for every `s : ℕ`.
* H2, "cofinal pd times of bounded depth", is `IsH2 x₀`: one bound
  `B : ℕ` such that every `N` is followed by a pd time `k ≥ N` with
  `d_k ≤ B`.
* "liminf D_k < infinity" is the literal `Filter.liminf` along `atTop`
  of `D_k` coerced to the extended reals `EReal`, compared with `⊤`.
* The transfer part takes the fixed `C` as an integer and "for all
  sufficiently large k" as `∀ᶠ k in atTop`; both orbits are positive.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4506

open Filter

/-- The depth `d_k = v2(x_k + 1)` of the shortcut orbit from `x₀` at
time `k`. -/
def depth (x₀ k : ℕ) : ℕ :=
  padicValNat 2 (collatzT^[k] x₀ + 1)

/-- The score `3 d_{k+s} - 2 s` in ℤ. -/
def score (x₀ k s : ℕ) : ℤ :=
  3 * (depth x₀ (k + s) : ℤ) - 2 * s

/-- The envelope `D_k = max_{s ≥ 0} (3 d_{k+s} - 2 s)`, as the `sSup` in
ℤ of the scores (`maxExists` states that the maximum is attained). -/
noncomputable def envelope (x₀ k : ℕ) : ℤ :=
  sSup (Set.range (score x₀ k))

/-- `k` is a pd time: `3 d_{k+s} - 2 s ≤ 3 d_k` for every `s ≥ 0`. -/
def IsPd (x₀ k : ℕ) : Prop :=
  ∀ s : ℕ, score x₀ k s ≤ 3 * (depth x₀ k : ℤ)

/-- H2: cofinal pd times of bounded depth. -/
def IsH2 (x₀ : ℕ) : Prop :=
  ∃ B : ℕ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ IsPd x₀ k ∧ depth x₀ k ≤ B

/-- "The maximum exists and is finite": the score set at every time has
a greatest element, the envelope. -/
def maxExists : Prop :=
  ∀ x₀ : ℕ, 0 < x₀ → ∀ k : ℕ, IsGreatest (Set.range (score x₀ k)) (envelope x₀ k)

/-- "H2 ... is equivalent to liminf D_k < infinity". -/
def h2Iff : Prop :=
  ∀ x₀ : ℕ, 0 < x₀ →
    (IsH2 x₀ ↔ Filter.liminf (fun k => ((envelope x₀ k : ℝ) : EReal)) atTop < ⊤)

/-- "If x is H2 and d_y(k) <= d_x(k) + C for all sufficiently large k and
a fixed C, then y is H2". -/
def h2Transfer : Prop :=
  ∀ x₀ y₀ : ℕ, 0 < x₀ → 0 < y₀ → IsH2 x₀ →
    (∃ C : ℤ, ∀ᶠ k in atTop, (depth y₀ k : ℤ) ≤ depth x₀ k + C) → IsH2 y₀

/-- The full claim: the envelope maximum is attained, H2 is equivalent to
a finite liminf of the envelope, and H2 transfers along an eventual depth
domination. -/
def statement : Prop :=
  maxExists ∧ h2Iff ∧ h2Transfer

end Collatz.L4506
