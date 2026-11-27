/-
Collatz/G1Tower/L3187_CofinalRankTwoReturns/Statement.lean -- the
statement of claim L3187 (cofinal rank-two returns).

Wiki claim: wiki/theory/g1_tower/L3187_cofinal_rank_two_returns.
Statement field: Let f be a formal power series over Q, theta a nonzero rational, and N_n an increasing
integer sequence with n<N_n and N_(n+1)<2n+3 for all sufficiently large n.
Let E_n consist of pairs (P,B) in Q[q]^2 with both degrees at most n
and Pf-B divisible by q^N_n. If f is not rational, the image of E_n
under (P,B) -> (P(theta),B(theta)) has rank two for cofinally many n.
This applies to N_n=floor((19n+5)/10). It also applies to the carry
series f=sum c_j q^j, c_j=2^E_j-2^E_(j-1), E_(-1)=0, of any infinite
binary word with arbitrarily long finite runs of ones and infinitely
many zeros, where E_j counts zeros before its j-th one, indexed from 0.

Rendering notes:

* Formal power series over Q are `PowerSeries ℚ`, polynomials `ℚ[X]`;
  `f` is rational (`IsRational`) when `Q f = P` for polynomials `P, Q`
  with `Q ≠ 0` (equivalently `f = P/Q` as a rational function, which is
  then regular at zero because `f` is a power series).
* `N_n` is a sequence `N : ℕ → ℕ` (the hypothesis `n < N_n` makes it
  positive). "Increasing" is `StrictMono N`; the two inequalities are
  required for all sufficiently large `n` (`Filter.atTop` eventually);
  all three together are `CutoffHyp N`.
* `E_n` is `pairSet f (N n) n`: both degrees at most `n` (`degree ≤ n`,
  so the zero polynomial is allowed) and `q^(N n)` divides
  `P f - B` in `ℚ⟦q⟧` (`P`, `B` coerced to power series).
* The image of `E_n` is `evalImage f θ (N n) n`, and "has rank two"
  is that the `ℚ`-linear span of the image in `ℚ × ℚ` has finrank 2
  (`HasRankTwo`).
* "For cofinally many `n`" is `∀ n₀, ∃ n, n₀ ≤ n ∧ …`
  (`CofinalRankTwo f θ N`).
* "This applies to `N_n = floor((19n+5)/10)`" is two parts: that this
  sequence satisfies `CutoffHyp` (floor is natural-number division),
  and the cofinal conclusion for every nonrational `f` and nonzero `θ`.
* A binary word is `w : ℕ → Bool` (`true` is the letter 1). "Arbitrarily
  long finite runs of ones" is `LongRuns w`: for every `L` there is a
  position `i` with `w i, …, w (i + L - 1)` all ones; "infinitely many
  zeros" is `InfZeros w`.
* `E_j` is `carryExp w j`, the number of zeros before position
  `Nat.nth (fun i => w i = true) j`, the `j`-th one counted from 0.
  `c_j` is `carryCoeff w j` with `E_(-1) = 0`, so `c_0 = 2^E_0 - 1` and
  `c_(j+1) = 2^E_(j+1) - 2^E_j`; the carry series is `carrySeries w`.
* "It also applies to the carry series" is that the carry series of such
  a word is not rational and hence (with the first part) has the cofinal
  rank-two conclusion for every nonzero `θ` and every `N` with
  `CutoffHyp N`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3187

open Polynomial

/-- `f` is rational: `Q f = P` for polynomials `P, Q` with `Q ≠ 0`. -/
def IsRational (f : PowerSeries ℚ) : Prop :=
  ∃ P Q : ℚ[X], Q ≠ 0 ∧ (Q : PowerSeries ℚ) * f = (P : PowerSeries ℚ)

/-- `E_n`: pairs `(P, B)` with both degrees at most `n` and `q^N ∣ P f - B`. -/
def pairSet (f : PowerSeries ℚ) (N n : ℕ) : Set (ℚ[X] × ℚ[X]) :=
  {p | p.1.degree ≤ n ∧ p.2.degree ≤ n ∧
    (PowerSeries.X : PowerSeries ℚ) ^ N ∣ (p.1 : PowerSeries ℚ) * f - (p.2 : PowerSeries ℚ)}

/-- The image of `E_n` under `(P, B) ↦ (P(θ), B(θ))`. -/
def evalImage (f : PowerSeries ℚ) (θ : ℚ) (N n : ℕ) : Set (ℚ × ℚ) :=
  (fun p : ℚ[X] × ℚ[X] => (p.1.eval θ, p.2.eval θ)) '' pairSet f N n

/-- The image of `E_n` has rank two. -/
def HasRankTwo (f : PowerSeries ℚ) (θ : ℚ) (N n : ℕ) : Prop :=
  Module.finrank ℚ (Submodule.span ℚ (evalImage f θ N n)) = 2

/-- The hypotheses on the cutoffs `N_n`. -/
def CutoffHyp (N : ℕ → ℕ) : Prop :=
  StrictMono N ∧ ∀ᶠ n in Filter.atTop, n < N n ∧ N (n + 1) < 2 * n + 3

/-- The image of `E_n` has rank two for cofinally many `n`. -/
def CofinalRankTwo (f : PowerSeries ℚ) (θ : ℚ) (N : ℕ → ℕ) : Prop :=
  ∀ n₀ : ℕ, ∃ n : ℕ, n₀ ≤ n ∧ HasRankTwo f θ (N n) n

/-- `E_j`: the number of zeros before the `j`-th one of `w`, indexed from 0. -/
noncomputable def carryExp (w : ℕ → Bool) (j : ℕ) : ℕ :=
  ((Finset.range (Nat.nth (fun i => w i = true) j)).filter (fun i => w i = false)).card

/-- `c_j = 2^E_j - 2^E_(j-1)` with `E_(-1) = 0`. -/
noncomputable def carryCoeff (w : ℕ → Bool) : ℕ → ℚ
  | 0 => 2 ^ carryExp w 0 - 1
  | j + 1 => 2 ^ carryExp w (j + 1) - 2 ^ carryExp w j

/-- The carry series `∑ c_j q^j`. -/
noncomputable def carrySeries (w : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk (carryCoeff w)

/-- The word has arbitrarily long finite runs of ones. -/
def LongRuns (w : ℕ → Bool) : Prop :=
  ∀ L : ℕ, ∃ i : ℕ, ∀ t : ℕ, t < L → w (i + t) = true

/-- The word has infinitely many zeros. -/
def InfZeros (w : ℕ → Bool) : Prop :=
  ∀ m : ℕ, ∃ i : ℕ, m ≤ i ∧ w i = false

/-- The statement of claim L3187. -/
def statement : Prop :=
  (∀ (f : PowerSeries ℚ) (θ : ℚ) (N : ℕ → ℕ),
    θ ≠ 0 → CutoffHyp N → ¬ IsRational f → CofinalRankTwo f θ N) ∧
  (CutoffHyp (fun n => (19 * n + 5) / 10) ∧
    ∀ (f : PowerSeries ℚ) (θ : ℚ),
      θ ≠ 0 → ¬ IsRational f → CofinalRankTwo f θ (fun n => (19 * n + 5) / 10)) ∧
  (∀ w : ℕ → Bool, LongRuns w → InfZeros w →
    ¬ IsRational (carrySeries w) ∧
    ∀ (θ : ℚ) (N : ℕ → ℕ),
      θ ≠ 0 → CutoffHyp N → CofinalRankTwo (carrySeries w) θ N)

end Collatz.L3187
