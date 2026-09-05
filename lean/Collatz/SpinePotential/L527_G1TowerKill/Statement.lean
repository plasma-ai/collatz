/-
Collatz/SpinePotential/L527_G1TowerKill/Statement.lean -- the
statement of claim L527 (the G1 tower kill). OPEN: statement only, no
claim.

Wiki claim: collatz/theory/spine_potential/L527_g1_tower_kill.
Statement field: with D3(x) = max_{k >= 0} (3 v2(T^k(x)+1) - 2k) (an
attained max), a point x is PRESENT-DOMINATED (pd) iff
D3(x) = 3 v2(x+1) (the defining max is attained at k = 0), and the
checkpoint depth of x is v2(x+1): no divergent positive T-orbit has
its checkpoint depths tending to infinity along pd times -- i.e. for
no divergent orbit does every depth bound V admit an index K past
which every pd time has depth exceeding V. [map: T]

This is the H1 (cascade/tower) horn kill, stated on the horn's
REPAIRED form ("depths TEND to infinity along pd times"): a kill
formalized against the retired weak horn (depths merely UNBOUNDED
along pd times) would silently inflate its kill class -- the retired
form and the kernel-checked tautology that forced the repair are
preserved in this claim's Proof.lean as the `H1DefectExhibit`
namespace.

Rendering notes:

* `d3` is the honest supremum of the term stream
  `d3Term x k = 3 v2(T^k(x)+1) - 2k` over ℤ. The supremum is
  well-defined and ATTAINED: the term set is nonempty (`k = 0`) and
  bounded above by the stopping-rule finiteness lemma
  (`d3Term_le_bound`, certificate 3^3 < 2^5 entering as
  `27^k ≤ 32^k`), so `d3_isGreatest` certifies the "attained max" the
  prose defines -- those facts are proved HERE so a statement auditor
  never needs a proof file to rely on the definitions.
* Everything is total on ℕ (junk values documented: `d3 0 = 0`); the
  statement hypothesizes `1 ≤ n` where the prose domain is Z_{>=1}.
* `DivergentOrbit` is claim L529's shared divergence notion.
-/
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Int.ConditionallyCompleteOrder
import Mathlib.Data.Nat.Log

namespace Collatz.L527

/-! ### The (x+1)-clock growth bound and the stopping-rule
finiteness lemma (what makes the D3 supremum honest) -/

/-- Per-step (x+1)-clock bound: `2(T(y)+1) ≤ 3(y+1)`, with equality
exactly at odd `y` (odd T-steps grow `log2(x+1)` by exactly
`log2 3 − 1`; even steps shrink it). -/
theorem two_mul_collatzT_add_one_le (y : ℕ) :
    2 * (collatzT y + 1) ≤ 3 * (y + 1) := by
  by_cases h : y % 2 = 0
  · rw [collatzT_of_even h]; omega
  · have h1 : y % 2 = 1 := by omega
    rw [collatzT_of_odd h1]; omega

/-- Iterated (x+1)-clock bound: `2^k (T^k(x)+1) ≤ 3^k (x+1)`. -/
theorem two_pow_mul_iterate_add_one_le (x : ℕ) :
    ∀ k : ℕ, 2 ^ k * (collatzT^[k] x + 1) ≤ 3 ^ k * (x + 1) := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Function.iterate_succ_apply', pow_succ, pow_succ]
      calc 2 ^ k * 2 * (collatzT (collatzT^[k] x) + 1)
          = 2 ^ k * (2 * (collatzT (collatzT^[k] x) + 1)) := by ring
        _ ≤ 2 ^ k * (3 * (collatzT^[k] x + 1)) :=
            Nat.mul_le_mul_left _ (two_mul_collatzT_add_one_le _)
        _ = (2 ^ k * (collatzT^[k] x + 1)) * 3 := by ring
        _ ≤ (3 ^ k * (x + 1)) * 3 := Nat.mul_le_mul_right _ ih
        _ = 3 ^ k * 3 * (x + 1) := by ring

/-! ### D3: the orbit terms, the honest max, and its finiteness -/

/-- `P(x) = 3 v_2(x+1)` -- the present value (the `k = 0` term of
`D3`). -/
def pdVal (x : ℕ) : ℤ :=
  3 * (padicValNat 2 (x + 1) : ℤ)

/-- The `k`-th term of the `D3` supremum:
`3 v_2(T^k(x)+1) - 2k`, as an integer. -/
def d3Term (x k : ℕ) : ℤ :=
  3 * (padicValNat 2 (collatzT^[k] x + 1) : ℤ) - 2 * k

/-- The `k = 0` term is `P(x)` itself. -/
theorem d3Term_zero (x : ℕ) : d3Term x 0 = pdVal x := by
  simp [d3Term, pdVal]

/-- **The stopping-rule finiteness lemma**: every `D3` term is
bounded by `log2((x+1)^3)`. The certificate `3^3 < 2^5` enters as
`27^k ≤ 32^k` in the cube step -- the discount rate strictly
dominates T's max log-growth rate, so the term stream is bounded
(and the supremum below is attained). -/
theorem d3Term_le_bound (x k : ℕ) :
    d3Term x k ≤ (Nat.log 2 ((x + 1) ^ 3) : ℤ) := by
  set a : ℕ := padicValNat 2 (collatzT^[k] x + 1) with ha
  -- 2^a divides T^k(x)+1, hence is at most it
  have hdvd : 2 ^ a ≤ collatzT^[k] x + 1 :=
    Nat.le_of_dvd (Nat.succ_pos _) pow_padicValNat_dvd
  -- 2^(a+k) <= 3^k (x+1)
  have h1 : 2 ^ (a + k) ≤ 3 ^ k * (x + 1) := by
    calc 2 ^ (a + k) = 2 ^ a * 2 ^ k := by rw [pow_add]
      _ ≤ (collatzT^[k] x + 1) * 2 ^ k :=
          Nat.mul_le_mul_right _ hdvd
      _ = 2 ^ k * (collatzT^[k] x + 1) := by ring
      _ ≤ 3 ^ k * (x + 1) := two_pow_mul_iterate_add_one_le x k
  -- cube it: 2^(3a+3k) <= 27^k (x+1)^3 <= 32^k (x+1)^3
  have h2 : 2 ^ (3 * a + 3 * k) ≤ 2 ^ (5 * k) * (x + 1) ^ 3 := by
    have he : 3 * a + 3 * k = (a + k) * 3 := by ring
    calc 2 ^ (3 * a + 3 * k)
        = (2 ^ (a + k)) ^ 3 := by rw [he, pow_mul]
      _ ≤ (3 ^ k * (x + 1)) ^ 3 := Nat.pow_le_pow_left h1 3
      _ = 27 ^ k * (x + 1) ^ 3 := by
          rw [mul_pow, pow_right_comm]
          norm_num
      _ ≤ 32 ^ k * (x + 1) ^ 3 :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) k)
      _ = 2 ^ (5 * k) * (x + 1) ^ 3 := by
          rw [pow_mul]
          norm_num
  -- split on the sign of 3a - 2k
  rcases le_or_gt (2 * k) (3 * a) with hcase | hcase
  · -- positive side: cancel 2^(5k) and read off the log bound
    have h3 : 2 ^ (3 * a - 2 * k) * 2 ^ (5 * k) ≤
        (x + 1) ^ 3 * 2 ^ (5 * k) := by
      calc 2 ^ (3 * a - 2 * k) * 2 ^ (5 * k)
          = 2 ^ (3 * a - 2 * k + 5 * k) := by rw [pow_add]
        _ = 2 ^ (3 * a + 3 * k) := by congr 1; omega
        _ ≤ 2 ^ (5 * k) * (x + 1) ^ 3 := h2
        _ = (x + 1) ^ 3 * 2 ^ (5 * k) := by ring
    have h4 : 2 ^ (3 * a - 2 * k) ≤ (x + 1) ^ 3 :=
      Nat.le_of_mul_le_mul_right h3 (Nat.pow_pos (by norm_num))
    have h5 : 3 * a - 2 * k ≤ Nat.log 2 ((x + 1) ^ 3) :=
      (Nat.le_log_iff_pow_le (by norm_num)
        (pow_ne_zero _ (Nat.succ_ne_zero x))).mpr h4
    have : d3Term x k = ((3 * a - 2 * k : ℕ) : ℤ) := by
      rw [d3Term, ← ha]; omega
    rw [this]
    exact_mod_cast h5
  · -- negative side: the term is negative, the bound is not
    have : d3Term x k < 0 := by rw [d3Term, ← ha]; omega
    exact le_trans this.le (Int.natCast_nonneg _)

/-- The `D3` term set of a point (the supremand). -/
def d3TermSet (x : ℕ) : Set ℤ :=
  Set.range (d3Term x)

/-- The term set is nonempty (the `k = 0` term). -/
theorem d3TermSet_nonempty (x : ℕ) : (d3TermSet x).Nonempty :=
  ⟨d3Term x 0, 0, rfl⟩

/-- The term set is bounded above (the stopping-rule finiteness lemma
`d3Term_le_bound`), so the `sSup` in `d3` is honest. -/
theorem d3TermSet_bddAbove (x : ℕ) : BddAbove (d3TermSet x) := by
  refine ⟨(Nat.log 2 ((x + 1) ^ 3) : ℤ), ?_⟩
  rintro y ⟨k, rfl⟩
  exact d3Term_le_bound x k

/-- **D3**: `D3(x) = max_{k >= 0} (3 v_2(T^k(x)+1) - 2k)`, as the
honest supremum of the term set over ℤ (attained -- see
`d3_isGreatest`). -/
noncomputable def d3 (x : ℕ) : ℤ :=
  sSup (d3TermSet x)

/-- The supremum is an attained maximum (nonempty + bounded above in
ℤ): the max defining `D3` is attained, exactly as the prose defines
it. -/
theorem d3_isGreatest (x : ℕ) : IsGreatest (d3TermSet x) (d3 x) :=
  ⟨Int.csSup_mem (d3TermSet_nonempty x) (d3TermSet_bddAbove x),
   fun _ hy => le_csSup (d3TermSet_bddAbove x) hy⟩

/-! ### pd times, checkpoint depths, and the H1 horn -/

/-- **pd-time**: `x` is PRESENT-DOMINATED iff
`D3(x) = P(x) = 3 v_2(x+1)` (the defining max is attained at
`k = 0`); otherwise `x` is future-dominated. -/
def IsPd (x : ℕ) : Prop :=
  d3 x = pdVal x

/-- **H1, the cascade/tower horn** (repaired form): checkpoint depths
`v_2(x_k + 1)` TEND TO INFINITY along pd times -- past some index
every pd time exceeds any given depth bound. -/
def PdDepthsTendToInfinity (n : ℕ) : Prop :=
  ∀ V : ℕ, ∃ K : ℕ, ∀ k, K ≤ k → IsPd (collatzT^[k] n) →
    V < padicValNat 2 (collatzT^[k] n + 1)

/-- **L527 (the G1 tower kill).** No divergent positive orbit
realizes H1: divergence is incompatible with checkpoint depths
tending to infinity along pd times. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ¬ PdDepthsTendToInfinity n

end Collatz.L527
