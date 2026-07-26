/-
Collatz/SpinePotential/L527_G1TowerKill/Proof.lean -- auxiliary
kernel-proved content for the OPEN claim L527. There is NO `claim`
here: the G1 kill is open, and nothing in this file asserts it.

Two things live here:

1. The OL0 attainment layer for the pd machinery: pd times recur
   beyond every index on every orbit (`exists_isPd_iterate_ge`),
   through the term-shift recurrence and the attained-max facts of
   Statement.lean. This is what makes the H1/H2 horns non-vacuous
   quantifications.
2. The `H1DefectExhibit` namespace: the RETIRED weak H1 horn
   (checkpoint depths merely UNBOUNDED along pd times), the retired
   dichotomy Prop pinned on it, and the kernel-checked tautology that
   forced the horn's repair -- the retired dichotomy is provable from
   the OL0 layer and classical logic alone, never even reading the
   divergence hypothesis, so a G1 kill formalized against the weak
   horn would have registered false progress. Kept as kernel evidence
   for why the live H1 is `PdDepthsTendToInfinity`; consumed by
   nothing.
-/
import Collatz.SpinePotential.L527_G1TowerKill.Statement
import Collatz.SpinePotential.L528_G2PrimeTopDensityKill.Statement

namespace Collatz.L527

/-! ### The OL0 attainment layer -/

/-- Term shift along one `T`-step:
`d3Term x (k+1) = d3Term (T x) k - 2`. -/
theorem d3Term_succ (x k : ℕ) :
    d3Term x (k + 1) = d3Term (collatzT x) k - 2 := by
  rw [d3Term, d3Term, Function.iterate_succ_apply]
  push_cast
  ring

/-- Every term is below the supremum. -/
theorem d3Term_le_d3 (x k : ℕ) : d3Term x k ≤ d3 x :=
  (d3_isGreatest x).2 ⟨k, rfl⟩

/-- The supremum is attained at some index (existential form of
`d3_isGreatest`). -/
theorem exists_d3_eq_d3Term (x : ℕ) : ∃ k, d3 x = d3Term x k := by
  obtain ⟨k, hk⟩ := (d3_isGreatest x).1
  exact ⟨k, hk.symm⟩

/-- `P(x) ≤ D3(x)` -- the `k = 0` floor. -/
theorem pdVal_le_d3 (x : ℕ) : pdVal x ≤ d3 x :=
  d3Term_zero x ▸ d3Term_le_d3 x 0

/-- OL0(a): every attainment index of the `D3` max is a pd time (if
`D3(x) = 3 v_2(T^k(x)+1) - 2k` then `T^k(x)` is pd). -/
theorem isPd_iterate_of_attain {x k : ℕ}
    (h : d3 x = d3Term x k) : IsPd (collatzT^[k] x) := by
  set y := collatzT^[k] x with hy
  refine le_antisymm ?_ (pdVal_le_d3 y)
  -- D3(y) is attained at some j; shift it back to an x-term
  obtain ⟨j, hj⟩ := exists_d3_eq_d3Term y
  have hshift : d3Term x (k + j) = d3Term y j - 2 * k := by
    rw [d3Term, d3Term, hy, ← Function.iterate_add_apply]
    push_cast
    ring_nf
  have hle : d3Term x (k + j) ≤ d3Term x k := h ▸ d3Term_le_d3 x (k + j)
  have hterm : d3Term x k = pdVal y - 2 * k := by
    rw [d3Term, pdVal, hy]
  rw [hj]
  omega

/-- OL0(b): pd times recur beyond every index on every orbit (the
defining max is attained, and its attainment index is pd). -/
theorem exists_isPd_iterate_ge (x s : ℕ) :
    ∃ k, s ≤ k ∧ IsPd (collatzT^[k] x) := by
  obtain ⟨j, hj⟩ := exists_d3_eq_d3Term (collatzT^[s] x)
  refine ⟨s + j, Nat.le_add_right s j, ?_⟩
  have := isPd_iterate_of_attain hj
  rwa [← Function.iterate_add_apply, Nat.add_comm j s] at this

/-- The repaired horns PARTITION classically: H1 is literally not-H2.
Pure quantifier logic -- no orbit fact is consumed (OL0(b) enters
only the non-vacuity remark on the wiki pages). -/
theorem h1_iff_not_h2 (n : ℕ) :
    PdDepthsTendToInfinity n ↔ ¬ L528.BoundedDepthSubsequence n := by
  constructor
  · rintro h1 ⟨V, hV⟩
    obtain ⟨K, hK⟩ := h1 V
    obtain ⟨k, hk, hpd, hle⟩ := hV K
    exact absurd hle (not_le.mpr (hK k hk hpd))
  · intro h2 V
    unfold L528.BoundedDepthSubsequence at h2
    push Not at h2
    exact h2 V

/-! ### The F-AFA-1 defect exhibit (RETIRED forms + the
kernel-checked tautology that forced the H1 repair) -/

namespace H1DefectExhibit

/-- RETIRED (preserved verbatim under this namespace): the shell's
original H1 -- checkpoint depths UNBOUNDED along pd times. Strictly
weaker than prose-H1 (depths TENDING to infinity, now
`Collatz.L527.PdDepthsTendToInfinity`): the depth stream
2, 3, 2, 4, 2, 5, ... satisfies this AND `BoundedDepthSubsequence`
simultaneously, so the horns OVERLAP instead of partitioning. Kept
solely as kernel evidence for `dichotomyStatement_tautology`;
consumed by nothing. -/
def UnboundedCheckpointDepths (n : ℕ) : Prop :=
  ∀ B : ℕ, ∃ k, IsPd (collatzT^[k] n) ∧
    B ≤ padicValNat 2 (collatzT^[k] n + 1)

/-- RETIRED (preserved verbatim): the dichotomy Prop pinned on the
weak horn. -/
def TheoremAFDichotomyStatement : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    UnboundedCheckpointDepths n ∨ L528.BoundedDepthSubsequence n

/-- **The tautology (the repair's evidence):** the retired dichotomy
Prop is provable from OL0(b) + classical logic alone; the proof never
even uses the divergence hypothesis. Formalizing a G1 kill against
the weak horn would therefore have registered false progress -- which
is why the live H1 is `PdDepthsTendToInfinity` and the live branch
structure is the L315 iff. -/
theorem dichotomyStatement_tautology : TheoremAFDichotomyStatement := by
  intro n _ _
  by_cases h : L528.BoundedDepthSubsequence n
  · exact Or.inr h
  · left
    intro B
    unfold L528.BoundedDepthSubsequence at h
    push Not at h
    obtain ⟨K, hK⟩ := h B
    obtain ⟨k, hk, hpd⟩ := exists_isPd_iterate_ge n K
    exact ⟨k, hpd, le_of_lt (hK k hk hpd)⟩

end H1DefectExhibit

end Collatz.L527
