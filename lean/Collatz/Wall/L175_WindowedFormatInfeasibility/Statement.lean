/-
Collatz/Wall/L175_WindowedFormatInfeasibility/Statement.lean -- the
statement of claim L175 (windowed format infeasibility).

Wiki claim: collatz/theory/wall/format/L175_windowed_format_infeasibility.
Statement field: the setting is the C1 = 0 windowed level-3 format of
L160 (collatz/theory/wall/format/L160_windowed_format_recomputation) -- the
operator `T_q` on nonnegative vectors over the 18 unit classes
U27 = (Z/27)^x, `(T_q u)(a) = sum over window slots p < 40 with 2^p a
live of q^-(64p - 37) times the minimum of u over the mod-27 lift trio
of the child class`, in either sign gauge (shortcut-form sign family,
eps in {+1, -1}). Then:

* THEOREM (`infeasibleAbovePin`): for every rational
  `q ≥ 100663/10^5` there is NO nonzero nonnegative `u` with
  `T_q u ≥ u` componentwise, in BOTH gauges -- the upward closure of
  L160's point pin.
* CONSEQUENCE (i) (`gammaBracket`): with L160's feasibility pin at
  `q = 100662/10^5`, `sup{feasible q}` lies in `[100662, 100663]/10^5`
  and `gamma(C1=0) = 64 log2(sup q)` is two-sided in
  `[0.6092, 0.6102]`.
* CONSEQUENCE (ii) (`budgetBracket`): the additive-budget price
  `(B) = gamma(C1=0) - gamma_w` is UNCONDITIONALLY two-sided in
  `[0.1597, 0.1708]`.
* CONSEQUENCE (iii) (`klSeparation`): the certified ceiling sits
  `≥ 0.001062` below the published Krasikov-Lagarias untruncated
  level-3 value `gamma_3 = 0.6112620`:
  `0.6112620 - 0.6102 = 0.0010620` exactly. The K-L constant is
  literature data, not a certificate of this corpus; the conjunct is
  pure arithmetic on the quoted constant (no semantic claim about the
  K-L value itself is made here).

The card's trailing PROOF SHAPE clause describes the method and is
descriptive/non-propositional -- it is not a statement conjunct (the
recorded ruling is in `Fidelity.lean`).

Rendering notes:

* The card's "no nonzero nonnegative u with T_q u ≥ u" is rendered by
  the (T3R) feasibility predicate `T3RFeasible (-37) q eps`
  (`Windows.lean`): a vector positive ON THE UNIT CLASSES U27 with
  `u ≤ T_q u` componentwise on U27. Off-U27 coordinates never enter
  the operator (the window sums range over live unit classes only),
  and positivity-on-U27 is the nonzero-nonnegative normalization of
  the card's format convention: a nonzero nonnegative fixed-point
  candidate supports a positive one on the relevant classes
  (`Fidelity.lean` pins the junk-value conventions).
* The gauges are quantified as `∀ eps : ℤ, eps = 1 ∨ eps = -1 → …` in
  every part -- the card's "both gauges".
* Card decimals are exact rationals over powers of ten: `0.6092` is
  `6092/10^4`, `0.1708` is `1708/10^4`, `0.001062` is `1062/10^6`,
  `0.6112620` is `6112620/10^7`.
* `gammaZ`/`gammaW` are `64 * logb 2 (sSup feasSet)` over the real
  feasible-rate sets (`Windows.lean`); consequence (i) states the sup
  bracket on `feasSet (-37)` alongside the `gammaZ` bracket, exactly
  as the card's (i) discloses both.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Windows

namespace Collatz.L175

/-! ### The named statement parts -/

/-- **THEOREM (the successor theorem)**: the C1 = 0 windowed level-3
format (`G = -37` booking) admits no feasible vector at ANY rational
`q ≥ 100663/10^5`, in BOTH gauges -- the upward closure of L160's
point pin. -/
def infeasibleAbovePin : Prop :=
  ∀ eps : ℤ, eps = 1 ∨ eps = -1 →
    ∀ q : ℚ, (100663 / 100000 : ℚ) ≤ q → ¬ T3RFeasible (-37) q eps

/-- **CONSEQUENCE (i)**: `sup{feasible q}` is two-sided in
`[100662, 100663]/10^5` (lower endpoint = L160's feasibility pin) and
`gamma(C1=0) = 64 log2(sup q)` is two-sided in `[0.6092, 0.6102]`,
both gauges. -/
def gammaBracket : Prop :=
  ∀ eps : ℤ, eps = 1 ∨ eps = -1 →
    ((100662 : ℝ) / 100000 ≤ sSup (feasSet (-37) eps) ∧
      sSup (feasSet (-37) eps) ≤ (100663 : ℝ) / 100000) ∧
    (6092 : ℝ) / 10 ^ 4 ≤ gammaZ eps ∧ gammaZ eps ≤ (6102 : ℝ) / 10 ^ 4

/-- **CONSEQUENCE (ii)**: the additive-budget price
`(B) = gamma(C1=0) - gamma_w` is UNCONDITIONALLY two-sided in
`[0.1597, 0.1708]`, both gauges. -/
def budgetBracket : Prop :=
  ∀ eps : ℤ, eps = 1 ∨ eps = -1 →
    (1597 : ℝ) / 10 ^ 4 ≤ gammaZ eps - gammaW eps ∧
      gammaZ eps - gammaW eps ≤ (1708 : ℝ) / 10 ^ 4

/-- **CONSEQUENCE (iii)**: the certified ceiling sits `≥ 0.001062`
below the published K-L untruncated level-3 value `0.6112620` --
`gammaZ + 1062/10^6 ≤ 6112620/10^7`, both gauges. The right side is
the six-decimal constant as QUOTED in the literature (data, not a
certificate of this corpus); this part asserts arithmetic about that
number only. -/
def klSeparation : Prop :=
  ∀ eps : ℤ, eps = 1 ∨ eps = -1 →
    gammaZ eps + (1062 : ℝ) / 10 ^ 6 ≤ (6112620 : ℝ) / 10 ^ 7

/-- **L175 (windowed format infeasibility)**: the successor THEOREM
(no feasible vector at any `q ≥ 100663/10^5`, both gauges) with its
consequences -- (i) the sup and `gamma(C1=0)` brackets, (ii) the
unconditional budget bracket, (iii) the K-L separation arithmetic. -/
def statement : Prop :=
  infeasibleAbovePin ∧ gammaBracket ∧ budgetBracket ∧ klSeparation

end Collatz.L175
