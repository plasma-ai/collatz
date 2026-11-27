/-
Collatz/SpinePotential/L92_RenormalizedValueIdentity/Fidelity.lean --
statement-fidelity suite for claim L92 (renormalized value identity).

Wiki statement (wiki/theory/spine_potential/L92_renormalized_value_identity):
"Let Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, a and b odd,
v(n) = v2(an + b). Along an orbit x_0, x_1, ... write v_j for the
j-th block valuation, e_p = v_0 + ... + v_{p-1} (e_0 = 0), and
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
exactly linear rate; and no cycle stays in any fixed band [map: Syr]"

The restatement pins land each prose object on its named rendering:
the setup's `e_0 = 0` and `R_0 = 1`, the renormalized value's two
spellings, the orbit predicate and the marginal band read literally,
the band edges at `W = 0`, and the statement as exactly the ∧-chain
of the named parts; definition pins run the setup objects on the
fixed orbit of `Syr_{3,1}` at 1 and read the additive identity there
concretely.
-/
import Collatz.SpinePotential.L92_RenormalizedValueIdentity.Proof
import Mathlib.Tactic.NormNum

namespace Collatz.L92

/-! ### The statement is exactly the ∧-chain of the named parts -/

private theorem pin_1 : statement ↔
    (additiveIdentity ∧ productIdentity ∧ valuationPinned ∧
      levelWWindow ∧ budgetCorollary ∧
      integerBandRational ∧ halfIntegerBandSquares ∧
      marginalDivergence ∧ noBandedCycle) := Iff.rfl

/-! ### Setup pins: `e_0 = 0`, `R_0 = 1`, the two spellings of `y` -/

private theorem pin_2 (v : ℕ → ℕ) : eSum v 0 = 0 := rfl

private theorem pin_3 (v : ℕ → ℕ) (p : ℕ) : eSum v (p + 1) = eSum v p + v p :=
  eSum_succ v p

private theorem pin_4 (a : ℤ) (v : ℕ → ℕ) : ratio a v 0 = 1 := ratio_zero a v

private theorem pin_5 (a : ℤ) (v : ℕ → ℕ) (j : ℕ) :
    ratio a v j = (a : ℚ) ^ j / 2 ^ eSum v j := rfl

private theorem pin_6 (a : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) (j : ℕ) :
    renorm a x v j = (x j : ℚ) / ratio a v j := rfl

-- "y_j = x_j/R_j = x_j 2^{e_j}/a^j": the second spelling.
private theorem pin_7 (a : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) (j : ℕ) :
    renorm a x v j = (x j : ℚ) * 2 ^ eSum v j / (a : ℚ) ^ j :=
  renorm_eq a x v j

/-! ### The orbit predicate and the marginal band read literally -/

private theorem pin_8 (a b : ℤ) (x : ℕ → ℤ) (v : ℕ → ℕ) : SyrOrbit a b x v ↔
    ((∀ j, Odd (x j)) ∧ ∀ j, 2 ^ v j * x (j + 1) = a * x j + b) := Iff.rfl

private theorem pin_9 (W : ℝ) (v : ℕ → ℕ) (p : ℕ) : MarginalPrefix W v p ↔
    ∀ j ≤ p, (6 : ℝ) ^ (-W) ≤ (ratio 3 v j : ℝ) ∧
      (ratio 3 v j : ℝ) ≤ (6 : ℝ) ^ W := Iff.rfl

-- At `W = 0` both band edges are the numeral 1.
private theorem pin_10 : (6 : ℝ) ^ (-(0 : ℝ)) = 1 ∧ (6 : ℝ) ^ (0 : ℝ) = 1 := by
  rw [neg_zero, Real.rpow_zero]
  exact ⟨rfl, rfl⟩

/-! ### Definition pins on a concrete orbit -/

-- The fixed orbit of `Syr_{3,1}` at 1: `x ≡ 1`, `v ≡ 2`
-- (3·1 + 1 = 2²·1).
private theorem pin_11 : SyrOrbit 3 1 (fun _ => 1) (fun _ => 2) :=
  ⟨fun _ => ⟨0, by norm_num⟩, fun _ => by norm_num⟩

private theorem pin_12 : ratio 3 (fun _ => 2) 2 = 9 / 16 := by
  norm_num [ratio, eSum, Finset.sum_range_succ, Finset.sum_range_zero]

private theorem pin_13 : renorm 3 (fun _ => 1) (fun _ => 2) 2 = 16 / 9 := by
  norm_num [renorm, ratio, eSum, Finset.sum_range_succ,
    Finset.sum_range_zero]

-- The additive identity read concretely at `p = 2` on that orbit:
-- `y_2 = x_0 + (1/3)(R_0⁻¹ + R_1⁻¹) = 1 + (1/3)(1 + 4/3) = 16/9`,
-- the statement's `(b/a) = 1/3` increment scale at `(3,1)`.
private theorem pin_14 : (1 : ℚ) + 1 / 3 * ((1 : ℚ)⁻¹ + (3 / 4 : ℚ)⁻¹) = 16 / 9 := by
  norm_num

/-! ### Each named part is carried by the claim -/

private theorem pin_15 : additiveIdentity := claim.1
private theorem pin_16 : productIdentity := claim.2.1
private theorem pin_17 : valuationPinned := claim.2.2.1
private theorem pin_18 : levelWWindow := claim.2.2.2.1
private theorem pin_19 : budgetCorollary := claim.2.2.2.2.1
private theorem pin_20 : integerBandRational := claim.2.2.2.2.2.1
private theorem pin_21 : halfIntegerBandSquares := claim.2.2.2.2.2.2.1
private theorem pin_22 : marginalDivergence := claim.2.2.2.2.2.2.2.1
private theorem pin_23 : noBandedCycle := claim.2.2.2.2.2.2.2.2

end Collatz.L92
