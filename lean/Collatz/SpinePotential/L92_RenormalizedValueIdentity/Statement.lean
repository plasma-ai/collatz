/-
Collatz/SpinePotential/L92_RenormalizedValueIdentity/Statement.lean --
the statement of claim L92 (renormalized value identity).

Wiki claim: collatz/theory/spine_potential/L92_renormalized_value_identity.
Statement field: let Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, a and
b odd, v(n) = v2(an + b). Along an orbit x_0, x_1, ... write v_j for
the j-th block valuation, e_p = v_0 + ... + v_{p-1} (e_0 = 0), and
R_j = a^j/2^{e_j} (exact rational; R_0 = 1). Then: (i) the
renormalized value y_j = x_j/R_j = x_j 2^{e_j}/a^j satisfies exactly
y_p = x_0 + (b/a) sum_{j<p} R_j^{-1}; (i') exactly 2^{e_p} x_p =
a^p x_0 prod_{j<p} (1 + b/(a x_j)). For (a,b) = (3,1) and x_0 > 0,
call a prefix of p blocks level-W marginal when R_j lies in
[6^{-W}, 6^{W}] for every j <= p (W a nonnegative real; comparisons
are rational for integer W, and the half-integer band is decided
exactly by comparing squares, both sides positive). Then: (ii)
x_0 + p 6^{-W}/3 <= y_p <= x_0 + p 6^{W}/3, and hence
6^{-W}(x_0 + p 6^{-W}/3) <= x_p <= 6^{W}(x_0 + p 6^{W}/3); (iii)
sum_{j<p} 1/x_j <= sum_{j<p} 1/(6^{-W}(x_0 + j 6^{-W}/3)).
Consequently an orbit that is level-W marginal forever diverges, at
exactly linear rate; and no cycle stays in any fixed band [map: Syr]

Rendering notes (the fidelity file pins these):

* Orbits are universal witnesses: `x : ℕ → ℤ` (the odd iterates) and
  `v : ℕ → ℕ` (the block valuations) with `SyrOrbit a b x v` -- every
  `x j` odd and the block recurrence `2^(v j) * x (j+1) = a * x j + b`.
  The setup's "v(n) = v2(an + b)" is the statement part
  `valuationPinned`: under these hypotheses each `v j` is forced to be
  the 2-adic valuation -- `2^(v j)` divides `a * x j + b` and
  `2^(v j + 1)` does not.
* `eSum`, `ratio`, `renorm` are the statement's `e_p` (with
  `e_0 = 0`), `R_j` (exact rational, `R_0 = 1`), and `y_j`; the
  statement's alternate spelling `y_j = x_j 2^{e_j}/a^j` is a fidelity
  pin (they coincide for odd `a`).
* The level-W band is real: `W : ℝ` with `0 ≤ W`, edges
  `(6 : ℝ) ^ (-W)` and `(6 : ℝ) ^ W` (`Real.rpow`), membership read on
  the cast `(ratio 3 v j : ℝ)`; "for every j <= p" is `∀ j ≤ p`,
  inclusive as written. The statement's parenthetical -- integer-W
  comparisons are exact rational comparisons, and the half-integer
  band is decided exactly by comparing squares, both sides positive --
  is the parts `integerBandRational` and `halfIntegerBandSquares`
  (the positive side the orbit supplies is `0 < r`; the band edges are
  positive unconditionally).
* "diverges, at exactly linear rate" is rendered two-sided:
  `Filter.Tendsto (fun p => (x p : ℝ)) atTop atTop` together with the
  (ii) display at every `p` -- the explicit linear lower and upper
  ramps in `(W, x_0)`.
* "no cycle stays in any fixed band": a periodic orbit (period
  `P ≥ 1`, `x (j + P) = x j` for all `j`) is not level-W marginal at
  every prefix, for any nonnegative real `W`.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Collatz.L92

/-- Orbit witnesses for the odd block map `Syr_{a,b}`: the iterates
`x j` are odd and each block satisfies `2^(v j) * x (j+1) = a * x j + b`
(the statement part `valuationPinned` certifies that this forces
`v j = v2(a * x j + b)`). -/
def SyrOrbit (a b : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) : Prop :=
  (∀ j, Odd (x j)) ∧ ∀ j, 2 ^ v j * x (j + 1) = a * x j + b

/-- `e_p = v_0 + ... + v_{p-1}` (`e_0 = 0`). -/
def eSum (v : ℕ → ℕ) (p : ℕ) : ℕ := ∑ j ∈ Finset.range p, v j

/-- `R_j = a^j / 2^{e_j}`, an exact rational (`R_0 = 1`). -/
def ratio (a : ℤ) (v : ℕ → ℕ) (j : ℕ) : ℚ := (a : ℚ) ^ j / 2 ^ eSum v j

/-- The renormalized value `y_j = x_j / R_j` (equivalently
`x_j 2^{e_j} / a^j`; the fidelity file pins the second spelling). -/
def renorm (a : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) (j : ℕ) : ℚ :=
  (x j : ℚ) / ratio a v j

/-- A prefix of `p` blocks is level-`W` marginal when `R_j` lies in
`[6^{-W}, 6^{W}]` for every `j ≤ p` (`W` a nonnegative real; the band
is read in `ℝ`, and the statement's exact-comparison parenthetical is
the parts `integerBandRational` and `halfIntegerBandSquares`). -/
def MarginalPrefix (W : ℝ) (v : ℕ → ℕ) (p : ℕ) : Prop :=
  ∀ j ≤ p, (6 : ℝ) ^ (-W) ≤ (ratio 3 v j : ℝ) ∧ (ratio 3 v j : ℝ) ≤ (6 : ℝ) ^ W

/-- **(i) Additive identity.** Along any `Syr_{a,b}` orbit (`a`, `b`
odd), `y_p = x_0 + (b/a) * sum_{j<p} R_j^{-1}`, exactly. -/
def additiveIdentity : Prop :=
  ∀ (a b : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ), Odd a → Odd b → SyrOrbit a b x v →
    ∀ p : ℕ, renorm a x v p =
      (x 0 : ℚ) + (b : ℚ) / (a : ℚ) * ∑ j ∈ Finset.range p, (ratio a v j)⁻¹

/-- **(i') Product identity.** Along any `Syr_{a,b}` orbit (`a`, `b`
odd), `2^{e_p} x_p = a^p x_0 * prod_{j<p} (1 + b/(a x_j))`, exactly. -/
def productIdentity : Prop :=
  ∀ (a b : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ), Odd a → Odd b → SyrOrbit a b x v →
    ∀ p : ℕ, (2 : ℚ) ^ eSum v p * (x p : ℚ) =
      (a : ℚ) ^ p * (x 0 : ℚ) *
        ∏ j ∈ Finset.range p, (1 + (b : ℚ) / ((a : ℚ) * (x j : ℚ)))

/-- **Setup fidelity.** Along an orbit the witness `v j` is the
2-adic valuation `v2(a x_j + b)` of the statement's setup: `2^(v j)`
divides `a * x j + b` and `2^(v j + 1)` does not. -/
def valuationPinned : Prop :=
  ∀ (a b : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ), Odd a → Odd b → SyrOrbit a b x v →
    ∀ j : ℕ, (2 : ℤ) ^ v j ∣ (a * x j + b) ∧ ¬ (2 : ℤ) ^ (v j + 1) ∣ (a * x j + b)

/-- **(ii) Level-W window.** At `(a,b) = (3,1)` with `x_0 > 0`, on a
level-`W` marginal prefix of `p` blocks:
`x_0 + p 6^{-W}/3 ≤ y_p ≤ x_0 + p 6^{W}/3`, and hence
`6^{-W}(x_0 + p 6^{-W}/3) ≤ x_p ≤ 6^{W}(x_0 + p 6^{W}/3)`. -/
def levelWWindow : Prop :=
  ∀ (x : ℕ → ℤ) (v : ℕ → ℕ), SyrOrbit 3 1 x v → 0 < x 0 →
    ∀ W : ℝ, 0 ≤ W → ∀ p : ℕ, MarginalPrefix W v p →
      ((x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3 ≤ (renorm 3 x v p : ℝ) ∧
        (renorm 3 x v p : ℝ) ≤ (x 0 : ℝ) + p * (6 : ℝ) ^ W / 3) ∧
      ((6 : ℝ) ^ (-W) * ((x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3) ≤ (x p : ℝ) ∧
        (x p : ℝ) ≤ (6 : ℝ) ^ W * ((x 0 : ℝ) + p * (6 : ℝ) ^ W / 3))

/-- **(iii) Budget corollary.** Same scope as (ii):
`sum_{j<p} 1/x_j ≤ sum_{j<p} 1/(6^{-W}(x_0 + j 6^{-W}/3))`. -/
def budgetCorollary : Prop :=
  ∀ (x : ℕ → ℤ) (v : ℕ → ℕ), SyrOrbit 3 1 x v → 0 < x 0 →
    ∀ W : ℝ, 0 ≤ W → ∀ p : ℕ, MarginalPrefix W v p →
      ∑ j ∈ Finset.range p, 1 / (x j : ℝ) ≤
        ∑ j ∈ Finset.range p,
          1 / ((6 : ℝ) ^ (-W) * ((x 0 : ℝ) + j * (6 : ℝ) ^ (-W) / 3))

/-- **Band parenthetical, integer W.** For integer `W = n` the band
membership is an exact rational comparison (`zpow` on `ℚ`). -/
def integerBandRational : Prop :=
  ∀ (r : ℚ) (n : ℕ),
    ((6 : ℝ) ^ (-(n : ℝ)) ≤ (r : ℝ) ∧ (r : ℝ) ≤ (6 : ℝ) ^ (n : ℝ)) ↔
      ((6 : ℚ) ^ (-(n : ℤ)) ≤ r ∧ r ≤ (6 : ℚ) ^ (n : ℤ))

/-- **Band parenthetical, half-integer W.** For `W = m/2` and `0 < r`
(both sides of each comparison positive), band membership is decided
exactly by comparing squares -- an exact rational comparison. -/
def halfIntegerBandSquares : Prop :=
  ∀ (r : ℚ) (m : ℕ), 0 < r →
    (((6 : ℝ) ^ (-((m : ℝ) / 2)) ≤ (r : ℝ) ∧ (r : ℝ) ≤ (6 : ℝ) ^ ((m : ℝ) / 2)) ↔
      ((6 : ℚ) ^ (-(m : ℤ)) ≤ r ^ 2 ∧ r ^ 2 ≤ (6 : ℚ) ^ (m : ℤ)))

/-- **Consequence: marginal forever forces linear divergence.** An
orbit at `(3,1)` with `x_0 > 0` that is level-`W` marginal at every
prefix diverges -- `x_p → ∞` -- at exactly linear rate: the (ii)
display's two-sided linear ramps hold at every `p`. -/
def marginalDivergence : Prop :=
  ∀ (x : ℕ → ℤ) (v : ℕ → ℕ), SyrOrbit 3 1 x v → 0 < x 0 →
    ∀ W : ℝ, 0 ≤ W → (∀ p : ℕ, MarginalPrefix W v p) →
      Filter.Tendsto (fun p : ℕ => (x p : ℝ)) Filter.atTop Filter.atTop ∧
      ∀ p : ℕ,
        (6 : ℝ) ^ (-W) * ((x 0 : ℝ) + p * (6 : ℝ) ^ (-W) / 3) ≤ (x p : ℝ) ∧
        (x p : ℝ) ≤ (6 : ℝ) ^ W * ((x 0 : ℝ) + p * (6 : ℝ) ^ W / 3)

/-- **Consequence: no cycle stays banded.** A periodic orbit at
`(3,1)` with `x_0 > 0` (period `P ≥ 1`) is not level-`W` marginal at
every prefix, for any nonnegative real `W`. -/
def noBandedCycle : Prop :=
  ∀ (x : ℕ → ℤ) (v : ℕ → ℕ), SyrOrbit 3 1 x v → 0 < x 0 →
    ∀ P : ℕ, 1 ≤ P → (∀ j, x (j + P) = x j) →
      ∀ W : ℝ, 0 ≤ W → ¬ ∀ p : ℕ, MarginalPrefix W v p

/-- **L92 (renormalized value identity).** The additive and product
identities of every odd block map, the pinned block valuations, the
level-W linear window and its budget corollary at `(3,1)`, the exact
band-comparison parenthetical, and the two consequences: marginal
forever forces exactly-linear divergence, and no cycle stays banded. -/
def statement : Prop :=
  additiveIdentity ∧ productIdentity ∧ valuationPinned ∧
    levelWWindow ∧ budgetCorollary ∧
    integerBandRational ∧ halfIntegerBandSquares ∧
    marginalDivergence ∧ noBandedCycle

end Collatz.L92
