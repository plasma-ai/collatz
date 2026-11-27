/-
Collatz/G2Divergence/L396_CarryDeepSatReduction/Statement.lean -- the
statement of claim L396 (the CARRY depth split, re-scoped).

Wiki claim: wiki/theory/g2_divergence/L396_carry_deep_sat_reduction.
Statement field: Setting as in L325: the CARRY face is the never-cofinally-tame
branch of the G2' working decomposition -- the hypothetical
divergent positive T-orbits that, for every W, have only finitely
many W-tame times. (DEPTH SPLIT): kill(CARRY) <= kill(CARRY-DEEP)
AND kill(CARRY-SAT(D)) over all D: if no hypothetical divergent
T-orbit realizing the CARRY face has unbounded orbit depths
(CARRY-DEEP killed) and, for every depth bound D, none has all
orbit depths <= D (CARRY-SAT(D) killed), then kill(CARRY) holds
-- the split is exhaustive by logic. (F1) RAMP DENSITY: any
CARRY realization, with n1_p = #{j < p : v_j = 1} its ascent
steps among its first p odd points, has n1_p/p > 2 - log2 3 for
all large p; in particular its ascent-step density is
>= 2 - log2 3 cofinally. OPEN (not proved in this tree): (F2)
the deep-entry floor and (F3) the discounted telescope with its
boundary term patched, as forced structure on every CARRY
realization; the survivor-class reading -- the reduction's
windowed survivor R_S is A survivor, not THE survivor, the
run-count windows Q_S and the class {s_2(x+1) <= S} also passing
both fences; and the census correction of the D(sigma) =
1 + R(sigma) law at sigma = 6 (D(6) = 6).

Rendering notes:

* "Setting as in L325" is L325's clause (e) vocabulary, imported: the
  T-orbit of `n` is `collatzT^[k] n`, "divergent positive" is
  `1 ≤ n ∧ TOrbitDiverges n`, and the W-tame times from a base time `s₀`
  are the `k` with `s₀ < k ∧ TClockTame (collatzT^[s₀] n) W (k - s₀)`,
  i.e. `3^{O_k} ≤ 2^{(k - s₀) + W}` with `O_k` the odd steps in
  `[s₀, k)`. `W` ranges over `ℕ`, as in L325.
* A CARRY realization is a pair `(n, s₀)`: the orbit of `n` with base
  time `s₀`, having, for every `W`, only finitely many W-tame times
  (`IsCarryRealization`). Every base time is admitted, so `kill(CARRY)`
  is `¬ ∃ n s₀, IsCarryRealization n s₀` and (F1) is asserted at every
  base time; the face does not depend on the base (the proof's "the base
  time is immaterial").
* "Orbit depths" have no definition on the card; the proof reads them as
  "whatever nonnegative integer depth is attached to each time of an
  orbit". The depth split is therefore stated for every depth assignment
  `depth : ℕ → ℕ → ℕ` (start `n`, T-clock time `k`): CARRY-DEEP is a
  realization with `∀ D, ∃ k, D < depth n k`, CARRY-SAT(D) one with
  `∀ k, depth n k ≤ D`. "The split is exhaustive" is the conjunct that
  every realization is DEEP or SAT(D) for some `D`; the displayed
  reduction `kill(CARRY-DEEP) ∧ ∀ D, kill(CARRY-SAT(D)) → kill(CARRY)`
  is the second conjunct (`depthSplit`).
* In (F1) the odd points are the orbit's odd points `oddPointNat n j`
  (x_0 the first odd value of the orbit of `n`) and `v_j` is
  `oddPointValuation n j`; `n1_p` is `ascentCount n p`. `log2 3` is
  `Real.logb 2 3` and the ratio `n1_p/p` is read in `ℝ`. "For all large
  p" is `∃ p₀, ∀ p ≥ p₀`; "cofinally" is `∀ P, ∃ p ≥ P`.
* The OPEN part ((F2), (F3), the survivor-class reading and the census
  value D(6) = 6) is explicitly not asserted by the card and is not part
  of `statement`.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Statement

namespace Collatz.L396

/-- A CARRY realization based at time `s₀`: a divergent positive T-orbit
of `n` that, for every `W`, has only finitely many W-tame times from the
base time `s₀` (L325(e)'s tameness). -/
def IsCarryRealization (n s₀ : ℕ) : Prop :=
  1 ≤ n ∧ TOrbitDiverges n ∧ ∀ W : ℕ,
    {k : ℕ | s₀ < k ∧ TClockTame (collatzT^[s₀] n) W (k - s₀)}.Finite

/-- CARRY-DEEP for the depth assignment `depth`: a CARRY realization whose
orbit depths are unbounded. -/
def IsCarryDeep (depth : ℕ → ℕ → ℕ) (n s₀ : ℕ) : Prop :=
  IsCarryRealization n s₀ ∧ ∀ D : ℕ, ∃ k : ℕ, D < depth n k

/-- CARRY-SAT(D) for the depth assignment `depth`: a CARRY realization all
of whose orbit depths are `≤ D`. -/
def IsCarrySat (depth : ℕ → ℕ → ℕ) (D n s₀ : ℕ) : Prop :=
  IsCarryRealization n s₀ ∧ ∀ k : ℕ, depth n k ≤ D

/-- (DEPTH SPLIT): for every depth assignment, every CARRY realization is
CARRY-DEEP or CARRY-SAT(D) for some `D`, and so `kill(CARRY-DEEP)` together
with `kill(CARRY-SAT(D))` for every `D` gives `kill(CARRY)`. -/
def depthSplit : Prop :=
  ∀ depth : ℕ → ℕ → ℕ,
    (∀ n s₀ : ℕ, IsCarryRealization n s₀ →
      IsCarryDeep depth n s₀ ∨ ∃ D : ℕ, IsCarrySat depth D n s₀) ∧
    ((¬ ∃ n s₀ : ℕ, IsCarryDeep depth n s₀) →
      (∀ D : ℕ, ¬ ∃ n s₀ : ℕ, IsCarrySat depth D n s₀) →
      ¬ ∃ n s₀ : ℕ, IsCarryRealization n s₀)

/-- `n1_p = #{j < p : v_j = 1}`: the ascent steps among the first `p` odd
points of the orbit of `n`. -/
def ascentCount (n p : ℕ) : ℕ :=
  ((Finset.range p).filter (fun j => oddPointValuation n j = 1)).card

/-- (F1) RAMP DENSITY: every CARRY realization has
`n1_p/p > 2 - log2 3` for all large `p`, and in particular
`n1_p/p ≥ 2 - log2 3` cofinally. -/
def rampDensity : Prop :=
  ∀ n s₀ : ℕ, IsCarryRealization n s₀ →
    (∃ p₀ : ℕ, ∀ p : ℕ, p₀ ≤ p →
      2 - Real.logb 2 3 < (ascentCount n p : ℝ) / p) ∧
    ∀ P : ℕ, ∃ p : ℕ, P ≤ p ∧
      2 - Real.logb 2 3 ≤ (ascentCount n p : ℝ) / p

/-- The full claim: the depth split and (F1) ramp density; the OPEN part is
not asserted. -/
def statement : Prop :=
  depthSplit ∧ rampDensity

end Collatz.L396
